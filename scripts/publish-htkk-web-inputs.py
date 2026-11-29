"""Publish every registered fixed synthetic input privately after trusted release checks.

Never executes private code. XML and manifests remain byte-for-byte unchanged;
the public output contains only bounded commit identifiers and fixed case names.
"""
import base64,hashlib,http.client,importlib.util,json,os,pathlib,re,ssl,stat,time,urllib.error,urllib.request

_spec=importlib.util.spec_from_file_location('htkk_web_input_reader',pathlib.Path(__file__).with_name('fetch-htkk-web-input.py'))
reader=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(reader)
REPO=reader.REPO
BUILDER=reader.BUILDER
# One rate-limit module (and so one process budget) shared with the reader transport.
rate=reader.rate
_ref_spec=importlib.util.spec_from_file_location('input_immutable_refs',pathlib.Path(__file__).with_name('immutable_case_refs.py'));immutable_refs=importlib.util.module_from_spec(_ref_spec);_ref_spec.loader.exec_module(immutable_refs)
CASES=tuple((id,c['stagingDirectory'],c['inputBranch'])for id,c in reader.case_registry.CASES.items())
OUTPUT='htkk-web-input-publication.json'
# The cohort's append-only anchor (refs/tags/htkk-case-input/<source>/cohort/<commit>) and its latest-cohort branch.
COHORT='cohort'
COHORT_BRANCH='htkk-web-input-cohort'
PRODUCER='scripts/generate-htkk-web-reference.mjs'
# Each case is bound to the reviewed producer of its trusted adapter.
CASE_PRODUCERS={id:reader.case_registry.ADAPTERS[c['adapterId']]['producer'] for id,c in reader.case_registry.CASES.items()}
MAX_PRODUCER=262144
CODES=frozenset(('AUTH','RATE_LIMIT','HTTP','NETWORK','API_SIZE','API_JSON','API_SHAPE','PRIVATE_REPO','SOURCE_COMMIT','STALE_SOURCE','SOURCE_PRODUCER','SOURCE_VERSION','MANIFEST','HASH','XML_SIZE','XML_ENCODING','XML_DECLARATION','XML_PARSE','XML_SERVICE','XML_PRIVACY','STAGING','BUILDER','IO','INTERNAL'))

class PublicationError(ValueError):
 def __init__(self,code):
  if code not in CODES:raise ValueError('Invalid safe publication code')
  self.code=code;super().__init__(code)

def fail(code):raise PublicationError(code)
def sha(value):
 if not isinstance(value,str) or not re.fullmatch('[0-9a-f]{40}',value):fail('SOURCE_COMMIT')
 return value
# Fixed names of the publication steps. A failure names the step it happened in (and nothing about the remote
# reply), so a rejected publication says which call was refused: e.g. a 422 from tree creation versus a ref write.
STEPS=('inputs','case-plan','repository','source-commit','main-check','producer','package','plan','blob','tree','commit','immutable-ref','branch-read','branch-create','branch-update','result')
def mark_step(error,step):
 # The innermost step wins; only a fixed name is ever attached.
 if step in STEPS and getattr(error,'htkk_step',None) not in STEPS:
  try:error.htkk_step=step
  except Exception:pass
 return error
def safe_failure(error):
 code='INTERNAL';extra={}
 if isinstance(error,PublicationError):code=error.code if error.code in CODES else 'INTERNAL'
 elif isinstance(error,reader.InputError):code=error.code if error.code in CODES else 'INTERNAL'
 elif isinstance(error,urllib.error.HTTPError):
  # A rate-limited 429/403 (headers only) is not an authorization failure; any other 401/403 is.
  code='RATE_LIMIT' if rate.rate_limited(error) else 'AUTH' if error.code in (401,403) else 'HTTP'
  if type(error.code) is int and 100<=error.code<=599:extra['httpStatus']=error.code
 elif isinstance(error,urllib.error.URLError):code='NETWORK'
 elif isinstance(error,OSError):code='IO'
 step=getattr(error,'htkk_step',None)
 if isinstance(step,str) and step in STEPS:extra['step']=step
 return {'format':'htkk-web-input-publication-status-v1','status':'rejected','code':code,**extra}

class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args):return None

# Bounded publication-transport retry. This never retries a native run, a
# validation result (PublicationError: HASH, API_SHAPE, XML_*, ...) or a 4xx other
# than a rate-limit refusal (429, or 403 with Retry-After / X-RateLimit-Remaining: 0),
# which waits within the process budget of github_rate_limit.py.
RETRY_DELAYS=(2,5)
TRANSIENT_HTTP=frozenset((500,502,503,504))
CONTENT_ADDRESSED=frozenset(('/git/blobs','/git/trees','/git/commits'))
def transient(error):
 if isinstance(error,urllib.error.HTTPError):return error.code in TRANSIENT_HTTP
 if isinstance(error,urllib.error.URLError):return not isinstance(error.reason,ssl.SSLCertVerificationError)
 if isinstance(error,ssl.SSLCertVerificationError):return False
 return isinstance(error,(OSError,http.client.IncompleteRead,http.client.BadStatusLine))
def retry_kind(path,payload,method):
 verb=method or ('GET' if payload is None else 'POST')
 if verb=='GET' and payload is None:return 'idempotent'
 if verb=='POST' and path in CONTENT_ADDRESSED:return 'idempotent'
 # A forced PATCH to one exact target sha converges to the same ref state.
 if verb=='PATCH' and path.startswith('/git/refs/') and isinstance(payload,dict) and isinstance(payload.get('sha'),str) and re.fullmatch('[0-9a-f]{40}',payload['sha']):return 'idempotent'
 if verb=='POST' and path=='/git/refs' and isinstance(payload,dict) and isinstance(payload.get('ref'),str) and payload['ref'].startswith('refs/') and isinstance(payload.get('sha'),str) and re.fullmatch('[0-9a-f]{40}',payload['sha']):return 'ref_create'
 return None
def created_by_ambiguous_attempt(payload,token):
 # A prior ref-create attempt may have succeeded before the transport failed.
 # Accept only an existing commit ref pointing exactly at the intended sha.
 existing=api('/git/ref/'+payload['ref'][len('refs/'):],token)
 if isinstance(existing,dict) and existing.get('ref')==payload['ref'] and isinstance(existing.get('object'),dict) and existing['object'].get('type')=='commit' and existing['object'].get('sha')==payload['sha']:return existing
 return None
def api(path,token,payload=None,method=None):
 kind=retry_kind(path,payload,method);ambiguous=False;attempt=0
 while True:
  try:return api_once(path,token,payload,method)
  except PublicationError:raise
  except Exception as error:
   if kind=='ref_create' and ambiguous and isinstance(error,urllib.error.HTTPError) and error.code==422:
    existing=created_by_ambiguous_attempt(payload,token)
    if existing is not None:return existing
    raise
   # A rate-limit refusal waits within the process budget. Only requests whose repetition converges
   # (retry_kind) are retried; any other write fails as RATE_LIMIT at once. GitHub refuses a
   # rate-limited request before acting on it, but a ref create is still treated as ambiguous, so a
   # later 422 adopts only a ref pointing exactly at the intended sha.
   if kind is not None and rate.rate_limited(error):
    if not rate.process_budget().wait(error):raise
    ambiguous=True;error.close();continue
   if kind is None or attempt>=len(RETRY_DELAYS) or not transient(error):raise
   ambiguous=True
   if isinstance(error,urllib.error.HTTPError):error.close()
  time.sleep(RETRY_DELAYS[attempt]);attempt+=1

def api_once(path,token,payload=None,method=None):
 if not isinstance(token,str) or not token:fail('AUTH')
 request=urllib.request.Request('https://api.github.com/repos/'+REPO+path,data=None if payload is None else json.dumps(payload,separators=(',',':')).encode('utf-8'),method=method or ('GET' if payload is None else 'POST'),headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','Content-Type':'application/json','Accept-Encoding':'identity','User-Agent':'HTKK-Private-Synthetic-Input-Publisher/1.0'})
 with urllib.request.build_opener(NoRedirect()).open(request,timeout=30) as response:
  expected=200 if payload is None or method=='PATCH' else 201
  if response.status!=expected:fail('HTTP')
  body=response.read(reader.MAX_API+1)
 if len(body)>reader.MAX_API:fail('API_SIZE')
 return reader.json_object(body,'API_JSON')

def unsafe_path(path):
 # Reject POSIX symlinks and Windows junction/reparse paths, including ancestors.
 for part in (path,*path.parents):
  try:info=part.lstat()
  except FileNotFoundError:continue
  if stat.S_ISLNK(info.st_mode) or getattr(info,'st_file_attributes',0)&getattr(stat,'FILE_ATTRIBUTE_REPARSE_POINT',1024):return True
 return False

def safe_read(path,maximum):
 if unsafe_path(path):fail('STAGING')
 before=path.stat()
 if not stat.S_ISREG(before.st_mode) or not 0<before.st_size<=maximum:fail('STAGING')
 flags=os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0)
 with os.fdopen(os.open(path,flags),'rb') as stream:
  actual=os.fstat(stream.fileno())
  if (before.st_dev,before.st_ino,before.st_size)!=(actual.st_dev,actual.st_ino,actual.st_size):fail('STAGING')
  body=stream.read(maximum+1)
  after=os.fstat(stream.fileno())
 if len(body)!=before.st_size or len(body)>maximum or (actual.st_size,actual.st_mtime_ns)!=(after.st_size,after.st_mtime_ns) or unsafe_path(path):fail('STAGING')
 return body

def read_inputs(runner_temp,source_commit):
 sha(source_commit);parent=pathlib.Path(runner_temp)
 if unsafe_path(parent) or not parent.is_dir():fail('STAGING')
 result=[]
 for case,directory,branch in CASES:
  folder=parent/directory
  names=reader.names(case)
  if unsafe_path(folder) or not folder.is_dir() or set(p.name for p in folder.iterdir())!=set(names):fail('STAGING')
  files={name:safe_read(folder/name,reader.MAX_XML if name.endswith('.xml') else reader.MAX_MANIFEST) for name in names}
  manifest=reader.validate_manifest(files['manifest.json'])
  if manifest['caseId']!=case:fail('MANIFEST')
  if manifest['sourceCommit']!=source_commit:fail('SOURCE_COMMIT')
  body=files[reader.xml_name(case)]
  if len(body)!=manifest['bytes'] or hashlib.sha256(body).hexdigest()!=manifest['xmlSha256']:fail('HASH')
  reader.validate_web_xml(body,case_id=case,manifest=manifest)
  reader.validate_prior(files,manifest)
  result.append((case,branch,files,manifest))
 for producer in set(CASE_PRODUCERS.values()):
  if len({item[3]['producerSha256'] for item in result if CASE_PRODUCERS[item[0]]==producer})!=1:fail('SOURCE_PRODUCER')
 return result

# Git object ids computed locally (reader), so a written tree is verified byte for byte by its id alone.
git_blob_sha=reader.git_blob_sha;git_tree_sha=reader.git_tree_sha
def flat_tree_sha(files):return git_tree_sha([('100644',name,git_blob_sha(body)) for name,body in files.items()])
def _entry(fetch,token,path,body,inline,at):
 if inline:
  # Inline content is written as UTF-8 text; any other bytes go through a verified blob.
  try:return {'path':path,'mode':'100644','type':'blob','content':body.decode('utf-8')}
  except UnicodeDecodeError:pass
 at('blob');blob=fetch('/git/blobs',token,{'content':base64.b64encode(body).decode('ascii'),'encoding':'base64'})
 if not isinstance(blob,dict) or blob.get('sha')!=git_blob_sha(body):fail('HASH')
 return {'path':path,'mode':'100644','type':'blob','sha':blob['sha']}
def create_tree(fetch,token,files,expected,base=None,at=None):
 """Write files ({path: bytes}, over base) in one tree request; the result must have the expected id.

 Should the server ever store inline text differently, the same tree is written once more from verified
 blobs; a tree that still differs is rejected (HASH)."""
 sha(expected);at=at or (lambda step:None)
 for inline in (True,False):
  entries=[_entry(fetch,token,path,body,inline,at) for path,body in files.items()]
  payload={'tree':entries}
  if base is not None:payload['base_tree']=base
  at('tree');tree=fetch('/git/trees',token,payload)
  if not isinstance(tree,dict):fail('API_SHAPE')
  if tree.get('sha')==expected:return expected
  if not any('content' in entry for entry in entries):break
 fail('HASH')
def write_flat_tree(fetch,token,files):return create_tree(fetch,token,files,flat_tree_sha(files))
INLINE_CHUNK=1_000_000 # Inline content per tree request; a larger cohort is written in several requests over base_tree.
def write_cohort_tree(fetch,token,cohort,at=None):
 """The cohort tree: each (case, files) under <case>/. Every request's result is checked against its local id."""
 subtrees=[];base=None;pending={};size=0
 def flush():
  nonlocal base,pending,size
  if pending:base=create_tree(fetch,token,pending,git_tree_sha(subtrees),base,at);pending={};size=0
 for case,files in cohort:
  if not re.fullmatch('[A-Za-z0-9-]{1,100}',case):fail('STAGING')
  total=sum(len(body) for body in files.values())
  if pending and size+total>INLINE_CHUNK:flush()
  subtrees.append(('40000',case,flat_tree_sha(files)))
  pending.update({case+'/'+name:body for name,body in files.items()});size+=total
 flush()
 return base

STAGED_INPUT='htkk-web-reference-input'
def staged_inputs(runner_temp,case,artifact_commit,digest,source_commit):
 """The job's staged input files, accepted only if they still match the digest its fetch step recorded."""
 if not isinstance(digest,str) or not re.fullmatch('[0-9a-f]{64}',digest):fail('HASH')
 if case not in reader.CASES:fail('STAGING')
 folder=pathlib.Path(runner_temp)/STAGED_INPUT;names=reader.names(case)
 if unsafe_path(folder) or not folder.is_dir() or set(p.name for p in folder.iterdir())!=set(names):fail('STAGING')
 files={name:safe_read(folder/name,reader.MAX_XML if name.endswith('.xml') else reader.MAX_MANIFEST) for name in names}
 if reader.input_digest(files,artifact_commit,case)!=digest:fail('HASH')
 return reader.verify_files(files,source_commit,case)
def archive(commit,token):return reader.fetch_archive(commit,token)
def job_inputs(metadata):
 """In a native job: the staged inputs checked against WEB_INPUT_DIGEST (the fetch step's output), or None
 when no digest was passed, so the retention downloads the pinned artifact itself."""
 digest=os.environ.get('WEB_INPUT_DIGEST')
 if not digest:return None
 return staged_inputs(os.environ['RUNNER_TEMP'],metadata['caseId'],metadata['artifactCommit'],digest,metadata['sourceCommit'])
def case_inputs(token,fetch,production,source_commit,case,artifact_commit,inputs=None,retain_immutable=False):
 """The verified input files of one retained output: the job's staged copy (staged_inputs) when given, else one
 download of the pinned artifact. The private-repository check is made either way; the source commit is
 read here unless the caller checks main == source before any ref write (retain_immutable)."""
 if inputs is None:
  # The default transport reads one verified commit archive; an injected fetch keeps the per-file reads.
  return reader.download(token,fetch=lambda path,read_token:fetch(path,read_token),archive=archive if production else None,expected_source=source_commit,expected_case=case,artifact_commit=artifact_commit)
 info=fetch('',token)
 if not isinstance(info,dict) or info.get('private') is not True or info.get('full_name')!=REPO:fail('PRIVATE_REPO')
 files=reader.verify_files(inputs,source_commit,case)
 if not retain_immutable:
  value=fetch('/git/commits/'+source_commit,token)
  if not isinstance(value,dict) or value.get('sha')!=source_commit:fail('SOURCE_COMMIT')
 return files

# Output retention of a native job (probe input output_retention): 'direct' writes the output commit, its append-only
# tag and its branch from the job; 'collected' writes only the content-addressed output commit, and the native output
# collector (collect-native-outputs.py) checks main == source and writes the refs of many cases at once.
RETENTION_MODES=('direct','collected')
def collected(environment):
 mode=environment.get('NATIVE_OUTPUT_RETENTION') or 'direct'
 if mode not in RETENTION_MODES:fail('STAGING')
 return mode=='collected'

def assert_current(fetch,token,source_commit):
 current=fetch('/git/ref/heads/main',token)
 if not isinstance(current,dict) or current.get('ref')!='refs/heads/main' or not isinstance(current.get('object'),dict) or current['object'].get('type')!='commit':fail('API_SHAPE')
 if sha(current['object'].get('sha'))!=source_commit:fail('STALE_SOURCE')

def publish(inputs,source_commit,token,fetch=None,request_id=None,plan=None,retain_immutable=False):
 step=['inputs']
 def at(name):step[0]=name
 try:return _publish(inputs,source_commit,token,fetch,request_id,plan,retain_immutable,at)
 except Exception as error:raise mark_step(error,step[0])

def _publish(inputs,source_commit,token,fetch,request_id,plan,retain_immutable,at):
 sha(source_commit)
 if not isinstance(token,str) or not token:fail('AUTH')
 # Require callers to use the validated fixed-case order and unchanged bytes.
 if not isinstance(inputs,list) or len(inputs)!=len(CASES):fail('STAGING')
 for item,(case,_,branch) in zip(inputs,CASES):
  if not isinstance(item,tuple) or len(item)!=4 or item[0]!=case or item[1]!=branch or set(item[2])!=set(reader.names(case)):fail('STAGING')
  manifest=reader.validate_manifest(item[2]['manifest.json'])
  if manifest!=item[3] or manifest['sourceCommit']!=source_commit or manifest['caseId']!=case:fail('MANIFEST')
  body=item[2][reader.xml_name(case)]
  if len(body)!=manifest['bytes'] or hashlib.sha256(body).hexdigest()!=manifest['xmlSha256']:fail('HASH')
  reader.validate_web_xml(body,case_id=case,manifest=manifest)
  reader.validate_prior(item[2],manifest)
 if request_id is not None and (not isinstance(request_id,str)or not re.fullmatch('[1-9][0-9]*',request_id)):fail('MANIFEST')
 if plan is not None:reader.case_registry.validate_plan(plan)
 fetch=fetch or api
 at('repository');info=fetch('',token)
 if not isinstance(info,dict) or info.get('private') is not True or info.get('full_name')!=REPO:fail('PRIVATE_REPO')
 at('source-commit');source=fetch('/git/commits/'+source_commit,token)
 if not isinstance(source,dict) or source.get('sha')!=source_commit:fail('SOURCE_COMMIT')
 at('main-check');assert_current(fetch,token,source_commit)
 query='?ref='+source_commit
 # ContentsAPI path is nested; reader deliberately accepts only root paths.
 producer_hashes={};at('producer')
 for path in sorted(set(CASE_PRODUCERS.values())):
  envelope=fetch('/contents/'+path+query,token)
  if not isinstance(envelope,dict) or envelope.get('path')!=path:fail('SOURCE_PRODUCER')
  name=path.rsplit('/',1)[-1];normalized=dict(envelope);normalized['path']=name
  producer_hashes[path]=hashlib.sha256(reader.content_file(normalized,name,MAX_PRODUCER)).hexdigest()
 at('package');package=reader.content_file(fetch('/contents/package.json'+query,token),'package.json',reader.MAX_MANIFEST)
 metadata=reader.json_object(package,'API_JSON')
 if any(item[3]['producerSha256']!=producer_hashes[CASE_PRODUCERS[item[0]]] for item in inputs):fail('SOURCE_PRODUCER')
 if any(metadata.get('version')!=item[3]['sourceVersion'] for item in inputs):fail('SOURCE_VERSION')
 plan_sha=None
 if plan is not None:
  at('plan');envelope=fetch('/contents/data/htkk-case-plan.json'+query,token)
  if not isinstance(envelope,dict)or envelope.get('path')!='data/htkk-case-plan.json':fail('SOURCE_PRODUCER')
  normalized=dict(envelope);normalized['path']='htkk-case-plan.json';raw_plan=reader.content_file(normalized,'htkk-case-plan.json',2_000_000)
  if reader.json_object(raw_plan,'MANIFEST')!=plan:fail('MANIFEST')
  plan_sha=hashlib.sha256(raw_plan).hexdigest()

 # The whole cohort is ONE orphan commit: every case's unchanged files under its own directory <caseId>/,
 # written inline in a few tree requests (no blob request per file) and verified against the locally
 # computed git tree id. One append-only tag anchors the cohort; one branch names the latest cohort.
 cohort=[]
 for case,branch,files,manifest in inputs:
  published=dict(files)
  if request_id is not None:
   c=reader.case_registry.policy(case);a=reader.case_registry.ADAPTERS[c['adapterId']]
   context={'format':'htkk-case-context-v1','sourceCommit':source_commit,'requestId':request_id,'caseId':case,'adapterId':c['adapterId'],'unit':c['unit'],'profilePolicy':a['profilePolicy'],'producerSha256':producer_hashes[CASE_PRODUCERS[case]],'xmlSha256':manifest['xmlSha256'],'planSha256':plan_sha}
   published['case-context.json']=(json.dumps(context,sort_keys=True,separators=(',',':'))+'\n').encode()
  cohort.append((case,published))
 at('tree');tree_sha=write_cohort_tree(fetch,token,cohort,at)
 at('commit');commit=fetch('/git/commits',token,{'message':'Synthetic web reference input cohort '+source_commit,'tree':tree_sha,'parents':[]})
 if not isinstance(commit,dict):fail('API_SHAPE')
 artifact=sha(commit.get('sha'))
 at('main-check');assert_current(fetch,token,source_commit)
 at('immutable-ref')
 if retain_immutable:immutable_refs.retain(fetch,token,'input',source_commit,COHORT,artifact)
 # GitHub PATCH of a missing ref can return 422. Only an explicit GET 404
 # establishes absence; never reinterpret a failed mutation as permission to
 # create a ref or retry authorization/validation errors.
 missing=False;at('branch-read')
 try:existing=fetch('/git/ref/heads/'+COHORT_BRANCH,token)
 except urllib.error.HTTPError as error:
  if error.code!=404:raise
  missing=True
 if missing:
  at('branch-create');updated=fetch('/git/refs',token,{'ref':'refs/heads/'+COHORT_BRANCH,'sha':artifact})
 else:
  if not isinstance(existing,dict) or existing.get('ref')!='refs/heads/'+COHORT_BRANCH or not isinstance(existing.get('object'),dict) or existing['object'].get('type')!='commit':fail('API_SHAPE')
  sha(existing['object'].get('sha'))
  at('branch-update');updated=fetch('/git/refs/heads/'+COHORT_BRANCH,token,{'sha':artifact,'force':True},'PATCH')
 if not isinstance(updated,dict) or updated.get('ref')!='refs/heads/'+COHORT_BRANCH or not isinstance(updated.get('object'),dict) or updated['object'].get('type')!='commit' or updated['object'].get('sha')!=artifact:fail('API_SHAPE')
 cases=[{'caseId':case,'artifactCommit':artifact} for case,_ in cohort]
 at('main-check');assert_current(fetch,token,source_commit)
 # requestId and planSha256 are what every case-context.json carries; the dispatcher passes them to each native run,
 # which checks its case context against them (fetch-htkk-web-input.py verify_case_context).
 return {'format':'htkk-web-input-publication-v2','sourceCommit':source_commit,'requestId':request_id,'planSha256':plan_sha,'cases':cases}

def save_result(result,runner_temp):
 parent=pathlib.Path(runner_temp);path=parent/OUTPUT
 if unsafe_path(parent) or not parent.is_dir() or path.exists() or path.is_symlink():fail('STAGING')
 body=(json.dumps(result,separators=(',',':'))+'\n').encode('ascii')
 # The readers (dispatch-native-cases.py, native_batch.py) refuse a larger file: fail here, before any dispatch.
 if len(body)>reader.case_registry.PUBLICATION_MAX_BYTES:fail('STAGING')
 # Fresh exclusive fixed-path write; a failed run never leaves usable metadata.
 created=False
 try:
  with path.open('xb') as stream:
   created=True;stream.write(body)
 except Exception:
  if created:path.unlink(missing_ok=True)
  raise

def main():
 try:
  if os.environ.get('GITHUB_REPOSITORY')!=BUILDER:fail('BUILDER')
  source=sha(os.environ.get('COMMIT_SHA'));token=os.environ.get('SOURCE_PUBLISH_TOKEN') or os.environ.get('SOURCE_READ_TOKEN')
  if not token:fail('AUTH')
  runner_temp=os.environ['RUNNER_TEMP']
  try:inputs=read_inputs(runner_temp,source)
  except Exception as error:raise mark_step(error,'inputs')
  plan_path=pathlib.Path(runner_temp)/'htkk-source-case-plan.json'
  try:plan=reader.json_object(safe_read(plan_path,2_000_000),'MANIFEST')if plan_path.exists()else None
  except Exception as error:raise mark_step(error,'case-plan')
  result=publish(inputs,source,token,request_id=os.environ['GITHUB_RUN_ID'],plan=plan,retain_immutable=True)
  try:save_result(result,runner_temp)
  except Exception as error:raise mark_step(error,'result')
  print(json.dumps({'format':'htkk-web-input-publication-status-v1','status':'published','sourceCommit':source,'caseCount':len(result['cases'])},separators=(',',':')))
 except Exception as error:
  print(json.dumps(safe_failure(error),separators=(',',':')))
  raise SystemExit('Synthetic input publication failed; no XML, paths, credentials or raw remote error published.')

if __name__=='__main__':main()
