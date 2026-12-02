"""Counted GitHub REST requests one release makes against the private web repository.

Real publisher, reader, dispatcher, callback-guard, cohort and collector code runs against offline fakes; every
request to the web repository is counted per stage, and the whole release must stay under REQUEST_BUDGET on one
token, for the current registry and for a synthetic 400-case cohort. Also the contracts the lower count rests on:
one verified cohort commit, one verified commit archive per read, the fetch-once digest, create-first append-only
tags, the combined-status guard and the collected retention (a candidate job writes only its output commit; the
native output collector writes the refs of many cases per round).
"""
import contextlib,datetime,hashlib,importlib.util,io,json,math,os,pathlib,subprocess,tarfile,tempfile,unittest,urllib.error
from unittest.mock import patch
from sandbox_test_support import Sandbox

ROOT=pathlib.Path(__file__).resolve().parent
def load(name,file):
 spec=importlib.util.spec_from_file_location(name,ROOT/file);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
fx=load('budget_publisher_fixtures','test_htkk_web_input_publisher.py');p=fx.p;reader=p.reader;gits=fx.gits;registry=reader.case_registry
web_t=load('budget_web_native','test_htkk_web_native_output.py')
khbs_t=load('budget_khbs_native','test_khbs_native_case.py')
decl_t=load('budget_declaration_native','test_declaration_native_cases.py')
d=load('budget_dispatch','dispatch-native-cases.py')
collect=load('budget_collector','collect-native-outputs.py')
report=load('budget_report_case','report-native-case.py')
guard=load('budget_guard','callback_guard.py')
batch=load('budget_batch','native_batch.py')
TOKEN='synthetic-token';SOURCE=fx.SHA;REQUEST='4242'
REQUEST_BUDGET=3000 # One release on one token: 60% of GitHub's 5000-per-hour primary limit, leaving room for retries and other jobs. The collected release (default) must fit 400 cases; the direct rollback only the current registry while it is small.
def http_error(code):return urllib.error.HTTPError('https://api.github.com/',code,'SECRET PRIVATE REMOTE BODY',{},None)

def source_plan():
 rows=[]
 for case,c in registry.CASES.items():
  a=registry.ADAPTERS[c['adapterId']];rows.append({**{k:c[k] for k in ('adapterId','producerCase','unit')},'caseId':case,'producer':a['producer'],'profilePolicy':a['profilePolicy'],'coverageGranted':False,'descriptorFingerprint':'a'*64})
 return {'format':'htkk-case-plan-v1','htkkVersion':'5.8.1','nativeQualified':False,'filingEnabled':False,'nativeCases':rows}
_RELEASE=None
def release():
 """The input publication of one release (with its plan and immutable anchor), recorded once."""
 global _RELEASE
 if _RELEASE is None:
  base,calls,commits=fx.fake_api();plan=source_plan();raw=json.dumps(plan).encode()
  def api(path,token,payload=None,method=None):
   if path.startswith('/contents/data/htkk-case-plan.json?ref='):calls.append((path,token,payload,method));return fx.contents(raw,'htkk-case-plan.json','data/htkk-case-plan.json')
   # The cohort's append-only tag is absent until created (only an explicit GET 404 permits creating it).
   if path.startswith('/git/ref/tags/'):calls.append((path,token,payload,method));raise http_error(404)
   return base(path,token,payload,method)
  result=p.publish(fx.fixtures(),SOURCE,TOKEN,api,request_id=REQUEST,plan=plan,retain_immutable=True)
  tree=base.git.trees[commits[0]['tree']];artifact=result['cases'][0]['artifactCommit']
  _RELEASE=(result,list(calls),tree,artifact,gits.tarball(artifact,tree))
 return _RELEASE

def fetch_case(case,archive_body=None,commit_tree=None):
 """The native job's fetch of one case from the published cohort; returns (files, requests)."""
 result,_,tree,artifact,body=release();requests=[]
 def get(path,token):
  requests.append(path)
  if path=='/git/commits/'+artifact:return {'sha':artifact,'tree':{'sha':commit_tree or gits.tree_id(tree)}}
  if path=='/git/commits/'+SOURCE:return {'sha':SOURCE}
  raise AssertionError('Unexpected fixed API path')
 def archive(commit,token):requests.append('tarball/'+commit);return archive_body or body
 files=reader.download(TOKEN,fetch=get,archive=archive,expected_source=SOURCE,expected_case=case,artifact_commit=artifact,context={'requestId':REQUEST,'planSha256':result['planSha256']},check_private=False,check_source=False)
 return files,requests

def retaining(fetch,source,calls):
 """A publisher fake plus the main ref and the append-only tag (absent until created); every request is recorded."""
 def api(path,token,payload=None,method=None):
  if path=='/git/ref/heads/main' or path.startswith('/git/ref/tags/') or (path=='/git/refs' and payload['ref'].startswith('refs/tags/')):calls.append((path,token,payload,method))
  if path.startswith('/git/ref/tags/'):raise urllib.error.HTTPError('https://api.github.com/',404,'SECRET',{},None)
  if path=='/git/ref/heads/main':return {'ref':'refs/heads/main','object':{'type':'commit','sha':source}}
  if path=='/git/refs' and payload['ref'].startswith('refs/tags/'):return {'ref':payload['ref'],'object':{'type':'commit','sha':payload['sha']}}
  return fetch(path,token,payload,method)
 return api

def publications():
 """One retained output per publisher used by a release: (publisher module, native, provenance, inputs, fake, today)."""
 web,native,manifest,provenance=web_t.fixture();inputs={'01GTGT-web.xml':web,'manifest.json':json.dumps(manifest,ensure_ascii=False).encode()}
 fetch,calls=web_t.fake_api(web,manifest);yield web_t.n,native,provenance,inputs,fetch,calls,web_t.TODAY,web_t.n.oracle.DEFAULT
 case=khbs_t.CASE;web=khbs_t.f.sale_fixture(case);manifest=khbs_t.f.case_manifest(web,case);native=khbs_t.native_of(web)
 inputs={reader.xml_name(case):web,'manifest.json':json.dumps(manifest,ensure_ascii=False).encode()}
 fetch,calls=khbs_t.NativeOutput.fake_api(None,web,manifest);yield khbs_t.out,native,khbs_t.NativeOutput.provenance(None,web,native,case),inputs,fetch,calls,khbs_t.TODAY,'5.8.2'
 case=decl_t.CASES[0];web=decl_t.dfx.declaration_fixture(case);manifest=decl_t.dfx.declaration_manifest(web,case,source=decl_t.SOURCE);native=decl_t.export_day_of(decl_t.native_of(web,case),case)
 inputs={reader.xml_name(case):web,'manifest.json':json.dumps(manifest,ensure_ascii=False).encode()}
 fetch,calls=decl_t.NativeOutput.fake_api(None,web,manifest);yield decl_t.out,native,decl_t.NativeOutput.provenance(None,web,native,case),inputs,fetch,calls,decl_t.TODAY,decl_t.out.oracle.DEFAULT

def combined(contexts,per_page=100):
 """A combined-status reader over these contexts; records every page read."""
 pages=[]
 def get(repo,path,token=None):
  if path=='git/ref/heads/main':pages.append(path);return {'object':{'sha':SOURCE}}
  if path.startswith('actions/runs/'):return {'run_attempt':1}
  page=int(path.rsplit('page=',1)[1]);pages.append(path)
  return {'statuses':contexts[(page-1)*per_page:page*per_page],'total_count':len(contexts)}
 return get,pages

class GitIds(unittest.TestCase):
 def test_local_git_ids_match_git(self):
  # Ids computed by git itself (git init; git add; git rev-parse HEAD^{tree} and HEAD:a-b), including a
  # directory sorting before a same-named file ('c' versus 'c.txt') and CRLF/UTF-8 bytes.
  files={'a-b/m.json':b'x\r\n\xc3\xa9','a-b/z.xml':b'y','c/case-context.json':b'q','c.txt':b'w'}
  self.assertEqual(reader.files_tree_sha(files),'72a17234538d403bd298a26b2e8004fd29f1bc36')
  self.assertEqual(p.flat_tree_sha({'m.json':b'x\r\n\xc3\xa9','z.xml':b'y'}),'ab92eda19940b1f9e03f3d11fde332c8ad07a382')
  self.assertEqual(gits.tree_id(files),'72a17234538d403bd298a26b2e8004fd29f1bc36')
  box=Sandbox.for_test(self);directory=box.root/'repo';directory.mkdir()
  try:
   for path,body in files.items():(directory/path).parent.mkdir(parents=True,exist_ok=True);(directory/path).write_bytes(body)
   def git(*args):
    command=['git','-c','core.autocrlf=false',*args];box.check_git(command,cwd=directory)
    return subprocess.run(command,cwd=directory,check=True,capture_output=True,text=True).stdout.strip()
   git('init','-q');git('add','-A');tree=git('write-tree')
  except (OSError,subprocess.CalledProcessError):self.skipTest('git unavailable')
  self.assertEqual(tree,reader.files_tree_sha(files))

class CohortRoundTrip(unittest.TestCase):
 def test_every_case_is_read_back_from_the_one_cohort_with_its_context(self):
  result,_,tree,artifact,_=release()
  self.assertEqual({c['artifactCommit'] for c in result['cases']},{artifact})
  for case,_,files,_ in fx.fixtures():
   with self.subTest(case=case):
    read,requests=fetch_case(case)
    self.assertEqual(read,files);self.assertEqual(requests,['/git/commits/'+artifact,'tarball/'+artifact])
 def test_archive_must_be_the_pinned_commit_byte_for_byte(self):
  result,_,tree,artifact,body=release();case=fx.fixtures()[0][0]
  wrong_commit=gits.tarball(('e' if artifact[0]!='e' else 'f')*40,tree)
  altered=dict(tree);name=case+'/manifest.json';altered[name]=altered[name]+b' '
  for archive_body,commit_tree,code in ((wrong_commit,None,'SOURCE_COMMIT'),(gits.tarball(artifact,altered),None,'HASH'),(body,'e'*40,'HASH'),
    (gits.tarball(artifact,tree,extra=(('htkk-net-htkk_web-'+artifact[:7]+'/.gitattributes',b'* text=auto'),)),None,'API_SHAPE'),
    (gits.tarball(artifact,tree,extra=(('htkk-net-htkk_web-'+artifact[:7]+'/link',None,tarfile.SYMTYPE),)),None,'API_SHAPE'),
    (gits.tarball(artifact,tree,extra=(('other-root/x',b'x'),)),None,'API_SHAPE'),(b'not an archive',None,'API_SHAPE')):
   with self.subTest(code=code),self.assertRaises(reader.InputError) as error:fetch_case(case,archive_body,commit_tree)
   self.assertEqual(error.exception.code,code)
  executable=io.BytesIO()
  with tarfile.open(fileobj=executable,mode='w:gz',format=tarfile.PAX_FORMAT,pax_headers={'comment':artifact}) as archive:
   for name,body_ in (('r/',None),('r/x',b'x')):
    info=tarfile.TarInfo(name);info.type=tarfile.DIRTYPE if body_ is None else tarfile.REGTYPE;info.mode=0o775
    if body_ is None:archive.addfile(info)
    else:info.size=1;archive.addfile(info,io.BytesIO(body_))
  with self.assertRaises(reader.InputError) as error:reader.archive_tree(executable.getvalue(),artifact,reader.files_tree_sha({'x':b'x'}))
  self.assertEqual(error.exception.code,'API_SHAPE')
 def test_case_directory_must_hold_exactly_its_files_and_context(self):
  result,_,tree,artifact,_=release();case=fx.fixtures()[0][0]
  for change,code in ((lambda t:t.update({case+'/unexpected.xml':b'x'}),'API_SHAPE'),(lambda t:t.pop(case+'/case-context.json'),'CONTEXT_MISSING'),(lambda t:t.pop(case+'/manifest.json'),'API_SHAPE'),(lambda t:t.update({case+'/deeper/x':b'x'}),'API_SHAPE')):
   altered=dict(tree);change(altered)
   with self.subTest(code=code),self.assertRaises(reader.InputError) as error:fetch_case(case,gits.tarball(artifact,altered),gits.tree_id(altered))
   self.assertEqual(error.exception.code,code)
  context=json.loads(tree[case+'/case-context.json']);context['requestId']='1';altered=dict(tree);altered[case+'/case-context.json']=(json.dumps(context,sort_keys=True,separators=(',',':'))+'\n').encode()
  with self.assertRaises(reader.InputError) as error:fetch_case(case,gits.tarball(artifact,altered),gits.tree_id(altered))
  self.assertEqual(error.exception.code,'CONTEXT_REQUEST')
 def test_a_per_case_root_artifact_is_still_read(self):
  case,_,files,_=fx.fixtures()[0];artifact='d'*40;requests=[]
  def get(path,token):
   requests.append(path)
   if path=='/git/commits/'+artifact:return {'sha':artifact,'tree':{'sha':gits.tree_id(files)}}
   if path=='/git/commits/'+SOURCE:return {'sha':SOURCE}
   raise AssertionError('Unexpected fixed API path')
  read=reader.download(TOKEN,fetch=get,archive=lambda commit,token:gits.tarball(artifact,files),expected_source=SOURCE,expected_case=case,artifact_commit=artifact,check_private=False)
  self.assertEqual(read,files)

class ArchiveTransport(unittest.TestCase):
 class Response:
  def __init__(self,status,body=b''):self.status=status;self.body=body
  def read(self,limit=-1):return self.body
  def __enter__(self):return self
  def __exit__(self,*args):return False
 def redirect(self,location):
  return urllib.error.HTTPError('https://api.github.com/x',302,'Found',{'Location':location},io.BytesIO(b''))
 def test_one_api_request_then_an_uncredentialed_codeload_download(self):
  requests=[]
  class Opener:
   def __init__(self,steps):self.steps=steps
   def open(self,request,timeout=None):
    requests.append((request.full_url,request.get_header('Authorization')));step=self.steps.pop(0)
    if isinstance(step,BaseException):raise step
    return step
  steps=[self.redirect('https://codeload.github.com/htkk-net/htkk_web/legacy.tar.gz/'+'d'*40+'?token=SECRET'),self.Response(200,b'archive')]
  with patch.object(reader.urllib.request,'build_opener',return_value=Opener(steps)):self.assertEqual(reader.fetch_archive('d'*40,TOKEN),b'archive')
  self.assertEqual(requests[0],('https://api.github.com/repos/'+reader.REPO+'/tarball/'+'d'*40,'Bearer '+TOKEN))
  self.assertEqual(requests[1][1],None);self.assertTrue(requests[1][0].startswith('https://codeload.github.com/'))
  for location in ('https://evil.example/x','http://codeload.github.com/x','https://user:pw@codeload.github.com/x','https://codeload.github.com:8443/x',''):
   with self.subTest(location=location),patch.object(reader.urllib.request,'build_opener',return_value=Opener([self.redirect(location)])),self.assertRaises(reader.InputError) as error:reader.fetch_archive('d'*40,TOKEN)
   self.assertEqual(error.exception.code,'API_SHAPE')
  with patch.object(reader.urllib.request,'build_opener',return_value=Opener([http_error(403)])),self.assertRaises(urllib.error.HTTPError) as error:reader.fetch_archive('d'*40,TOKEN)
  self.assertEqual(reader.safe_failure(error.exception)['code'],'AUTH')
  with patch.object(reader.urllib.request,'build_opener',return_value=Opener([self.redirect('https://codeload.github.com/x'),self.Response(200,b'x'*(reader.MAX_ARCHIVE+1))])),self.assertRaises(reader.InputError) as error:reader.fetch_archive('d'*40,TOKEN)
  self.assertEqual(error.exception.code,'API_SIZE')

class FetchOnce(unittest.TestCase):
 def staged(self,directory,files):
  folder=pathlib.Path(directory)/p.STAGED_INPUT;folder.mkdir()
  for name,body in files.items():(folder/name).write_bytes(body)
  return folder
 def test_retention_accepts_only_the_staged_files_its_fetch_step_verified(self):
  case,_,files,_=fx.fixtures()[0];artifact='d'*40;digest=reader.input_digest(files,artifact,case)
  with tempfile.TemporaryDirectory() as directory:
   folder=self.staged(directory,files);self.assertEqual(p.staged_inputs(directory,case,artifact,digest,SOURCE),files)
   for other in ('e'*40,):
    with self.assertRaises(p.PublicationError) as error:p.staged_inputs(directory,case,other,digest,SOURCE)
    self.assertEqual(error.exception.code,'HASH')
   name=reader.xml_name(case);(folder/name).write_bytes(files[name]+b' ')
   with self.assertRaises(p.PublicationError) as error:p.staged_inputs(directory,case,artifact,digest,SOURCE)
   self.assertEqual(error.exception.code,'HASH')
   (folder/name).write_bytes(files[name]);(folder/'extra.xml').write_bytes(b'x')
   with self.assertRaises(p.PublicationError) as error:p.staged_inputs(directory,case,artifact,digest,SOURCE)
   self.assertEqual(error.exception.code,'STAGING')
   for bad in ('','0'*63,'z'*64):
    with self.assertRaises(p.PublicationError):p.staged_inputs(directory,case,artifact,bad,SOURCE)
  with patch.dict(os.environ,{'WEB_INPUT_DIGEST':''}):self.assertIsNone(p.job_inputs({'caseId':case,'artifactCommit':artifact,'sourceCommit':SOURCE}))
 def test_fetch_step_writes_the_digest_of_what_it_staged(self):
  case,_,files,_=fx.fixtures()[0];artifact='d'*40
  with tempfile.TemporaryDirectory() as directory:
   output=pathlib.Path(directory)/'output';output.write_text('')
   env={'GITHUB_REPOSITORY':reader.BUILDER,'SOURCE_READ_TOKEN':TOKEN,'EXPECTED_WEB_SOURCE_SHA':SOURCE,'EXPECTED_WEB_CASE_ID':case,'WEB_ARTIFACT_COMMIT':artifact,'EXPECTED_WEB_REQUEST_ID':REQUEST,'EXPECTED_WEB_PLAN_SHA256':'none','RUNNER_TEMP':directory,'GITHUB_OUTPUT':str(output)}
   with patch.dict(os.environ,env,clear=True),patch.object(reader,'download',return_value=files) as download,contextlib.redirect_stdout(io.StringIO()):reader.main()
   self.assertEqual(output.read_text(),'input_digest='+reader.input_digest(files,artifact,case)+'\n')
   # The pinned fetch writes nothing: privacy and main == source are checked by the step that writes.
   self.assertIs(download.call_args.kwargs['check_private'],False);self.assertIs(download.call_args.kwargs['check_source'],False)
  workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  self.assertIn('- name: Fetch fixed synthetic web XML privately\n        id: web_input\n',workflow)
  for script in ('publish-htkk-web-native-output.py','publish-htkk-declaration-native-output.py','publish-htkk-khbs-native-output.py'):
   step=workflow.split('run: python ./scripts/'+script,1)[0].rsplit('- name:',1)[1]
   self.assertIn('WEB_INPUT_DIGEST: ${{ steps.web_input.outputs.input_digest }}',step,script)
 def test_retention_checks_privacy_and_source_before_any_write(self):
  for module,native,provenance,inputs,fetch,calls,today,version in publications():
   with self.subTest(publisher=module.__name__):
    for info in ({'private':False,'full_name':p.REPO},{'private':True,'full_name':'other/repo'}):
     def answer(path,token,payload=None,method=None,info=info):
      if path=='':calls.append((path,token,payload,method));return info
      return retaining(fetch,provenance['sourceCommit'],calls)(path,token,payload,method)
     del calls[:]
     with self.assertRaises(Exception) as error:module.publish(native,provenance,TOKEN,answer,today,retain_immutable=True,version=version,inputs=inputs)
     self.assertEqual(module.safe_failure(error.exception)['code'],'PRIVATE_REPO');self.assertEqual(len(calls),1)
    del calls[:]
    with self.assertRaises(Exception) as error:module.publish(native,provenance,TOKEN,retaining(fetch,'f'*40,calls),today,retain_immutable=True,version=version,inputs=inputs)
    self.assertEqual(module.safe_failure(error.exception)['code'],'STALE_SOURCE');self.assertFalse(any(path.startswith('/git/refs') for path,*_ in calls))
    altered=dict(inputs);name=next(n for n in inputs if n!='manifest.json');altered[name]=inputs[name]+b' '
    del calls[:]
    with self.assertRaises(Exception) as error:module.publish(native,provenance,TOKEN,retaining(fetch,provenance['sourceCommit'],calls),today,retain_immutable=True,version=version,inputs=altered)
    self.assertEqual(module.safe_failure(error.exception)['code'],'HASH');self.assertFalse(any(path in ('/git/trees','/git/commits') or path.startswith('/git/refs') for path,*_ in calls))

class CombinedStatusGuard(unittest.TestCase):
 def test_latest_status_of_the_context_is_found_on_either_page(self):
  contexts=[{'context':'other/'+str(i),'state':'success'} for i in range(159)]
  for index,pages in ((0,1),(99,1),(100,2),(158,2)):
   listing=[dict(c) for c in contexts];listing[index]={'context':'htkk-native/zero','state':'pending','description':'queued input:'+'c'*40}
   get,read=combined(listing)
   with self.subTest(index=index):
    self.assertFalse(guard.allowed(SOURCE,'htkk-native/zero','5','1',TOKEN,TOKEN,get=get,input_commit='d'*40))
    self.assertEqual(len(read),1+pages)
  get,read=combined(contexts);self.assertTrue(guard.allowed(SOURCE,'htkk-native/zero','5','1',TOKEN,TOKEN,get=get));self.assertEqual(len(read),1+2)
  for body in ([],{'statuses':None},None):
   with self.subTest(body=body),self.assertRaises(ValueError):
    guard.allowed(SOURCE,'htkk-native/zero','5','1',TOKEN,TOKEN,get=lambda repo,path,token,body=body:{'object':{'sha':SOURCE}} if path=='git/ref/heads/main' else {'run_attempt':1} if path.startswith('actions/') else body)

class ReleaseBudget(unittest.TestCase):
 """Every web-repository request of one release, by stage, on the code as it runs."""
 def counts(self):
  result,calls,_,_,_=release();counts={'input publication':len(calls)}
  # Dispatch: one pending status per dispatched case (the workflow dispatch is a builder-repository request).
  sent=[]
  value=dict(result)
  d.dispatch(value,'actions','status',send=lambda url,token,payload:sent.append(url),builder='c'*40,get=lambda url,token:{'total_count':0,'workflow_runs':[]},sleep=lambda s:None,now=lambda:datetime.datetime(2027,1,4,tzinfo=datetime.timezone.utc))
  counts['dispatch']=sum(url.startswith('https://api.github.com/repos/'+d.REPO+'/') for url in sent);counts['dispatched']=sum('/dispatches' in url for url in sent)
  # Per native job: the fetch, the retention of its output and its status callback.
  counts['job fetch']={len(fetch_case(case)[1]) for case,_,_,_ in fx.fixtures()}
  publish=set()
  for module,native,provenance,inputs,fetch,calls_,today,version in publications():
   del calls_[:];module.publish(native,provenance,TOKEN,retaining(fetch,provenance['sourceCommit'],calls_),today,retain_immutable=True,version=version,inputs=inputs)
   publish.add(tuple('/git/ref/tags/<tag>' if path.startswith('/git/ref/tags/') else path if not path.startswith('/git/ref/heads/') or path.endswith('/main') else '/git/ref/heads/<branch>' for path,*_ in calls_))
  counts['job retention']=publish
  contexts=[{'context':'other/'+str(i),'state':'success'} for i in range(len(registry.CASES)+3)]
  get,read=combined(contexts);guard.allowed(SOURCE,'htkk-native/zero','5','1',TOKEN,TOKEN,get=get)
  counts['job callback']=len(read)+1 # guard reads of the web repository, then the status POST
  # Cohort gate: each poll reads the main ref and every combined-status page; then one main check and one
  # retained manifest per gating case.
  pages=[];batch.collector.combined_statuses(lambda repo,path:pages.append(path) or {'statuses':contexts[(len(pages)-1)*100:len(pages)*100]},SOURCE)
  counts['gate poll']=1+len(pages);counts['gate polls']=math.ceil(max(batch.DEADLINE,batch.RETRY_DEADLINE)/batch.POLL)+1
  counts['gate verify']=1+len(registry.GATE_CASES)
  return counts
 def test_direct_rollback_release_fits_or_collected_is_default(self):
  c=self.counts()
  self.assertEqual(c['dispatched'],len(registry.CASES));self.assertEqual(c['dispatch'],len(registry.CASES))
  self.assertEqual(c['job fetch'],{2}) # pinned commit, commit archive
  self.assertEqual({len(sequence) for sequence in c['job retention']},{8})
  for sequence in c['job retention']:self.assertEqual(sequence[:6],('','/git/trees','/git/commits','/git/ref/heads/main','/git/ref/tags/<tag>','/git/refs'))
  # Web reads: the main ref, then every combined-status page up to the first short one (len(CASES)+3 contexts; the run is a
  # builder read); then the status POST. 4 while the registry stays under 197 cases, 5 from there to 296.
  self.assertEqual(c['job callback'],1+((len(registry.CASES)+3)//100+1)+1)
  producers=len(set(p.CASE_PRODUCERS.values()))
  # repository, source commit, main, producers, package, plan; at most 3 cohort trees; commit; main; tag read and create; branch read and write; main.
  self.assertLessEqual(c['input publication'],5+producers+3+1+1+2+2+1)
  job=max(c['job fetch'])+8+c['job callback']
  total=c['input publication']+c['dispatch']+len(registry.CASES)*job+c['gate poll']*c['gate polls']+c['gate verify']
  # This is the direct release (every job writes its own refs and status), now only the rollback behind
  # NATIVE_CANDIDATE_RETENTION=direct. It must fit while the registry is small enough; beyond that the
  # collected release (CollectedRelease below) is what runs, so the default mode must stay 'collected'.
  if total<REQUEST_BUDGET:return
  source=(pathlib.Path(__file__).resolve().parent/'dispatch-native-cases.py').read_text(encoding='utf-8')
  self.assertIn("mode=os.environ.get('NATIVE_CANDIDATE_RETENTION') or 'collected'",source,c)

def collecting(fetch,calls):
 """A publisher fake for a collected job: commits answer with their tree and parents; no ref may be read or written."""
 def api(path,token,payload=None,method=None):
  if path.startswith('/git/ref') or path.startswith('/statuses/'):raise AssertionError('A collected job writes no ref or status')
  value=fetch(path,token,payload,method)
  if path=='/git/commits':value=dict(value,tree={'sha':payload['tree']},parents=[{'sha':sha} for sha in payload['parents']])
  return value
 return api

class CollectedRetention(unittest.TestCase):
 """A collected (candidate) job: the same validation, then only the private check, one tree and one commit."""
 def test_collected_job_writes_only_its_output_commit_after_the_privacy_check(self):
  for module,native,provenance,inputs,fetch,calls,today,version in publications():
   with self.subTest(publisher=module.__name__):
    del calls[:];record=module.publish(native,provenance,TOKEN,collecting(fetch,calls),today,retain_immutable=True,version=version,inputs=inputs,defer_refs=True)
    self.assertEqual([path for path,*_ in calls],['','/git/trees','/git/commits'])
    tree=calls[2][2]['tree'];self.assertEqual(calls[2][2]['parents'],[])
    self.assertEqual(record['status'],'committed');self.assertEqual(record['treeSha'],tree);self.assertEqual(record['inputCommit'],provenance['artifactCommit'])
    # Every other field is the direct record's, for the same output commit.
    del calls[:];direct=module.publish(native,provenance,TOKEN,retaining(fetch,provenance['sourceCommit'],calls),today,retain_immutable=True,version=version,inputs=inputs)
    self.assertEqual({k:v for k,v in record.items() if k not in ('status','treeSha','inputCommit')},{k:v for k,v in direct.items() if k!='status'})
    self.assertEqual(direct['status'],'published')
 def test_collected_job_keeps_every_check_before_its_writes(self):
  for module,native,provenance,inputs,fetch,calls,today,version in publications():
   with self.subTest(publisher=module.__name__):
    def answer(path,token,payload=None,method=None):
     if path=='':calls.append((path,token,payload,method));return {'private':False,'full_name':p.REPO}
     return collecting(fetch,calls)(path,token,payload,method)
    del calls[:]
    with self.assertRaises(Exception) as error:module.publish(native,provenance,TOKEN,answer,today,retain_immutable=True,version=version,inputs=inputs,defer_refs=True)
    self.assertEqual(module.safe_failure(error.exception)['code'],'PRIVATE_REPO');self.assertEqual(len(calls),1)
    altered=dict(inputs);name=next(n for n in inputs if n!='manifest.json');altered[name]=inputs[name]+b' ';del calls[:]
    with self.assertRaises(Exception) as error:module.publish(native,provenance,TOKEN,collecting(fetch,calls),today,retain_immutable=True,version=version,inputs=altered,defer_refs=True)
    self.assertEqual(module.safe_failure(error.exception)['code'],'HASH');self.assertFalse(any(path in ('/git/trees','/git/commits') for path,*_ in calls))
    # Deferred refs need the collector's main == source check: never without retain_immutable.
    del calls[:]
    with self.assertRaises(Exception) as error:module.publish(native,provenance,TOKEN,collecting(fetch,calls),today,retain_immutable=False,version=version,inputs=inputs,defer_refs=True)
    self.assertEqual(module.safe_failure(error.exception)['code'],'PROVENANCE');self.assertEqual(calls,[])
    # The commit the collector will anchor must be exactly the parentless commit of the written tree.
    for change in ({'parents':[{'sha':'f'*40}]},{'tree':{'sha':'f'*40}},{'tree':None}):
     def odd(path,token,payload=None,method=None,change=change):
      value=collecting(fetch,calls)(path,token,payload,method)
      return dict(value,**change) if path=='/git/commits' else value
     with self.subTest(change=change),self.assertRaises(Exception) as error:module.publish(native,provenance,TOKEN,odd,today,retain_immutable=True,version=version,inputs=inputs,defer_refs=True)
     self.assertEqual(module.safe_failure(error.exception)['code'],'API_SHAPE')
 def test_job_mode_comes_from_the_probe_input(self):
  workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  for script in ('publish-htkk-web-native-output.py','publish-htkk-declaration-native-output.py','publish-htkk-khbs-native-output.py'):
   self.assertIn('defer_refs=transport.collected(os.environ)',(ROOT/script).read_text(),script)
   step=workflow.split('run: python ./scripts/'+script,1)[0].rsplit('- name:',1)[1]
   self.assertIn('NATIVE_OUTPUT_RETENTION: ${{ inputs.output_retention }}',step,script)

GATE=len(registry.GATE_CASES)
EXTRA_CONTEXTS=3 # htkk-builder, htkk-native/candidates and the native harness sample, besides the gating cases
SYNTHETIC=400
# After every notBefore (2026-12-01; 2027-01-04 for the W9 năm 2026 03/TNDN bổ sung cases).
DECEMBER=datetime.datetime(2027,1,4,tzinfo=datetime.timezone.utc)
class Anything:
 """A web fake for collector rounds over synthetic cases: every request is recorded and answered."""
 def __init__(self):self.calls=[];self.n=0
 def __call__(self,path,token,payload=None,method=None):
  self.calls.append(path)
  if path=='':return {'private':True,'full_name':collect.SOURCE}
  if path=='/git/trees':return web_t.GIT.tree(payload)
  if path=='/git/commits':self.n+=1;return {'sha':'%040x'%self.n,'tree':{'sha':payload['tree']},'parents':[{'sha':sha} for sha in payload['parents']]}
  if path=='/git/ref/heads/main':return {'ref':'refs/heads/main','object':{'type':'commit','sha':SOURCE}}
  if path.startswith('/git/ref/tags/'):raise http_error(404)
  if path=='/git/refs' or path.startswith('/git/refs/heads/'):
   ref=payload.get('ref') or 'refs/heads/'+path[len('/git/refs/heads/'):]
   return {'ref':ref,'object':{'type':'commit','sha':payload['sha']}}
  raise AssertionError('Unexpected path '+path)

def print_counts(total,c,whole):
 if os.environ.get('HTKK_PRINT_BUDGET'):print(json.dumps({'cases':total,'total':whole,**c},sort_keys=True))
class CollectedReleaseBudget(unittest.TestCase):
 """The release as it runs now: gating cases direct, candidates collected; per stage, for the registry and 400 cases."""
 def stages(self,total):
  result,calls,tree,artifact,_=release();collected=total-GATE;self.assertGreater(collected,0)
  counts={}
  # Input publication: measured for the registry; a larger cohort only adds inline tree requests (INLINE_CHUNK each).
  trees=sum(path=='/git/trees' for path,*_ in calls);size=sum(len(body) for body in tree.values())
  counts['input publication']=len(calls) if total==len(registry.CASES) else len(calls)-trees+math.ceil(size*total/len(registry.CASES)/p.INLINE_CHUNK)+1
  # Dispatch: the real dispatcher over `total` cases (the synthetic ones repeat registered candidates).
  cases=list(result['cases'])+[{'caseId':registry.CANDIDATE_CASES[i%len(registry.CANDIDATE_CASES)],'artifactCommit':artifact} for i in range(total-len(registry.CASES))]
  sent=[];d.dispatch(dict(result,cases=cases),'actions','status',send=lambda url,token,payload:sent.append(url),now=lambda:DECEMBER,collected=frozenset(registry.CANDIDATE_CASES))
  counts['dispatch']=sum(url.startswith('https://api.github.com/repos/'+d.REPO+'/') for url in sent)
  counts['dispatch (builder)']=sum(url.startswith('https://api.github.com/repos/'+d.BUILDER+'/') for url in sent)
  self.assertEqual(counts['dispatch'],GATE+1);self.assertEqual(counts['dispatch (builder)'],total+1)
  # Per native job: the fetch (both kinds), then the retention and callback of its kind.
  counts['job fetch']=max(len(fetch_case(case)[1]) for case,_,_,_ in fx.fixtures())
  direct=set();kept=set()
  for module,native,provenance,inputs,fetch,calls_,today,version in publications():
   del calls_[:];module.publish(native,provenance,TOKEN,retaining(fetch,provenance['sourceCommit'],calls_),today,retain_immutable=True,version=version,inputs=inputs);direct.add(len(calls_))
   del calls_[:];module.publish(native,provenance,TOKEN,collecting(fetch,calls_),today,retain_immutable=True,version=version,inputs=inputs,defer_refs=True);kept.add(len(calls_))
  self.assertEqual((direct,kept),({8},{3}));counts['gate job retention']=8;counts['collected job retention']=3
  contexts=[{'context':'other/'+str(i),'state':'success'} for i in range(GATE+EXTRA_CONTEXTS)]
  get,read=combined(contexts);guard.allowed(SOURCE,'htkk-native/zero','5','1',TOKEN,TOKEN,get=get)
  counts['gate job callback']=len(read)+1
  posted=[]
  env={'GITHUB_REPOSITORY':d.BUILDER,'NATIVE_OUTPUT_RETENTION':'collected','COMMIT_SHA':SOURCE,'WEB_CASE_ID':registry.CANDIDATE_CASES[0],'PROBE_RESULT':'success','GITHUB_SERVER_URL':'https://github.com','GITHUB_RUN_ID':'5'}
  with patch.dict(os.environ,env,clear=True),patch.object(report,'publish_status',lambda *a,**k:posted.append(a)),patch('builtins.print'):report.main()
  counts['collected job callback']=len(posted)
  # Release gate: polls read the main ref and the combined-status pages (only the gating contexts and a few others now).
  pages=[];batch.collector.combined_statuses(lambda repo,path:pages.append(path) or {'statuses':contexts[(len(pages)-1)*100:len(pages)*100]},SOURCE)
  counts['gate poll']=1+len(pages);counts['gate polls']=math.ceil(max(batch.DEADLINE,batch.RETRY_DEADLINE)/batch.POLL)+1;counts['gate verify']=1+GATE
  # Collector: rounds of at most ROUND_CASES output commits. Worst case: every count-full round, one round per
  # ROUND_SECONDS until the deadline, and a final index round; each round also updates the aggregate status.
  web=Anything();entries=[{'caseId':'SYN-%03d'%i,'runId':str(10+i),'runAttempt':1,'conclusion':'success','retained':True,'outputCommit':'%040x'%(0xf000+i),'outputTree':'f'*40,'nativeOutputSha256':'e'*64,'branch':'synthetic-%03d-output'%i} for i in range(collected)]
  cohort={'sourceCommit':SOURCE,'requestId':REQUEST,'inputCommit':'d'*40,'builderCommit':'c'*40,'planSha256':None,'collectorRunId':'9'}
  previous=None;rounds=0
  for start in range(0,collected,collect.ROUND_CASES):
   batch_=entries[start:start+collect.ROUND_CASES];rounds+=1;previous=collect.write_round(web,TOKEN,cohort,rounds,batch_,previous,entries[:start+len(batch_)])
  per_round=len(web.calls)-collected # one branch update per case
  fixed=per_round//rounds;self.assertEqual(per_round,fixed*rounds) # the same fixed requests every round
  before=len(web.calls);collect.write_round(web,TOKEN,cohort,rounds+1,[],previous,entries);self.assertEqual(len(web.calls)-before,fixed) # a round without new outputs: the same fixed requests
  counts['collector round']=fixed+1 # plus its aggregate status
  counts['collector rounds']=math.ceil(collected/collect.ROUND_CASES)+math.ceil(collect.DEADLINE/collect.ROUND_SECONDS)+1
  counts['collector per case']=1;counts['collector fixed']=3 # the input anchor read, the final main check and the final status
  counts['gate cases']=GATE;counts['collected cases']=collected
  return counts
 def total(self,c):
  gate=c['gate cases']*(c['job fetch']+c['gate job retention']+c['gate job callback'])
  kept=c['collected cases']*(c['job fetch']+c['collected job retention']+c['collected job callback']+c['collector per case'])
  return c['input publication']+c['dispatch']+gate+kept+c['gate poll']*c['gate polls']+c['gate verify']+c['collector round']*c['collector rounds']+c['collector fixed']
 def test_registry_and_400_case_releases_fit_the_request_budget(self):
  for total in (len(registry.CASES),SYNTHETIC):
   with self.subTest(cases=total):
    c=self.stages(total)
    self.assertEqual(c['job fetch'],2);self.assertEqual(c['gate job callback'],3);self.assertEqual(c['collected job callback'],0)
    self.assertEqual(c['gate poll'],2);self.assertEqual(c['collector round'],8)
    # A collected case costs at most six web requests: its fetch, private check, tree, commit and one branch update.
    self.assertLessEqual(c['job fetch']+c['collected job retention']+c['collected job callback']+c['collector per case'],6)
    self.assertLess(self.total(c),REQUEST_BUDGET,c)
    print_counts(total,c,self.total(c))
  # The direct release of the whole registry (every job writing its own refs and status) would not fit 400 cases.
  direct=ReleaseBudget().counts();per_case=max(direct['job fetch'])+8+4
  self.assertGreater(30+SYNTHETIC+SYNTHETIC*(per_case+3),REQUEST_BUDGET)
 def test_builder_token_stays_under_its_hourly_limit(self):
  # GITHUB_TOKEN: 1000 REST requests per hour per repository. The dispatch burst (one workflow dispatch per case
  # and the collector), then per hour: run listings every POLL seconds (100 runs a page) and two reads (jobs, log)
  # per completed case, at most 20 concurrent Windows jobs of at least ten minutes each.
  listing=math.ceil(SYNTHETIC/100)*math.ceil(3600/collect.POLL);completed=20*6
  self.assertLess(SYNTHETIC+1+listing+2*completed,1000)

if __name__=='__main__':unittest.main()
