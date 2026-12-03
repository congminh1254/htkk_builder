"""Write the output refs of collected native cases in batches. Never executes private code or prints API data.

A collected native job (probe input output_retention=collected, the release's candidate cases) validates and
privacy-checks its output exactly as a direct job does, checks that the web repository is private, writes only its
content-addressed output commit (one tree, one parentless commit) and prints a 'committed' record. It posts no
commit status. This collector (native-collect.yml, dispatched by the release) then:

- finds each collected case's run by its exact title (case and oracle) and checks the run's identity: the probe
  workflow on main at this builder commit, dispatched since the release dispatched; should two releases' runs of
  one case appear, only the one whose record names this release's input cohort counts;
- gives a failed first attempt the same one classified pre-tax retry the release gate gives (native_preflight_retry);
- reads the 'committed' record from that run's own readiness log: one record of the case's publisher, for this
  case, source commit and input cohort commit;
- in rounds of at most ROUND_CASES cases, and only while the source commit is still web main (STALE_SOURCE stops
  it), writes one cohort index commit whose parents keep every collected output commit reachable, one append-only
  tag anchoring it (htkk-case-output/<source>/cohort/<commit>, created only after an explicit GET 404), each case's
  unchanged output branch (declaration-web-native-<case>-output[-htkk58x] and the others), the index branch
  htkk-native-output-cohort and one aggregate commit status htkk-native/candidates.

Requests to the web repository per round are fixed (about nine) plus one branch update per case; every run, job and
log read is a builder-repository request. Nothing printed names a path, a value, a token or a remote reply.

Reliability: every builder read (run listing, run, jobs, log) and every web request whose repetition converges (reads,
content-addressed objects, ref writes to one exact sha) gets a few bounded retries on a transient GitHub error (5xx or
a network error; rate-limit refusals wait within a per-poll budget). A failure names only fixed words: the HTTP status,
the stage, the round and the request kind. A rerun of this collector run (run attempt > 1) resumes from the rounds an
earlier attempt wrote, if the index branch still holds this exact cohort's index and its append-only tag anchors it;
a ref that already points at the exact intended commit is accepted, never moved.
"""
import base64,binascii,datetime,importlib.util,json,os,pathlib,re,time,urllib.error,urllib.parse

def module(name,file):
 spec=importlib.util.spec_from_file_location(name,pathlib.Path(__file__).with_name(file));value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value);return value
evidence=module('native_collect_evidence','collect-scoped-evidence.py')
dispatch=evidence.cases
registry=dispatch.case_registry
transport=evidence.retention.transport
preflight=module('native_collect_preflight','native_preflight_retry.py')
oracle=registry.oracle
SOURCE=dispatch.REPO;BUILDER=dispatch.BUILDER
RELEASE='.github/workflows/build.yml'
# The record each publisher prints, by native driver. A driver without a reviewed publisher is never collected.
FORMATS={'gtgt-web-import-inspect':'htkk-web-native-output-publication-status-v1','declaration-web-import-inspect':'htkk-declaration-native-output-publication-status-v1','declaration-amendment-khbs-inspect':'htkk-declaration-native-output-publication-status-v1','gtgt-amendment-khbs-inspect':'htkk-khbs-native-output-publication-status-v1'}
INDEX_BRANCH='htkk-native-output-cohort'
INDEX='index.json'
COHORT='cohort'
NO_LOG=frozenset(('cancelled','skipped')) # Readiness job conclusions that leave no log to read.
POLL=180 # Seconds between run listings (builder requests only).
ROUND_CASES=49 # Output commits per round: with the previous anchor, at most 50 parents on one index commit.
ROUND_SECONDS=1800 # A round is also written once the oldest unwritten output has waited this long.
DEADLINE=20400 # Seconds the collector waits for the collected runs (the job's timeout is 355 minutes).
MAX_PAGES=11
CLOCK_SKEW=datetime.timedelta(seconds=30)
CODES=frozenset(('COLLECT','BUILDER','RELEASE','INPUT','RUN','RECORD','STALE_SOURCE','PRIVATE_REPO','API_SHAPE','AUTH','RATE_LIMIT','HTTP','NETWORK','INTERNAL'))
class CollectError(ValueError):
 def __init__(self,code):
  self.code=code if code in CODES else 'INTERNAL';super().__init__(self.code)
def check(value,code='COLLECT'):
 if not value:raise CollectError(code)
def sha(value,code='COLLECT'):check(isinstance(value,str) and re.fullmatch('[0-9a-f]{40}',value),code);return value
# Value-free diagnostics: where a failure happened, by fixed names only (never a path, body, value or token).
STAGES=('request','release','input-anchor','resume','poll','read','round','final-round','final-check','status')
REQUESTS=('run-list','run','run-jobs','job-log','rerun','status','repository','blob','tree','commit','main-check','input-anchor','tag-read','tag-create','branch-read','branch-update','branch-create','index-read','commit-read','tree-read','index-file','other')
class Where:
 """The stage, round and request kind in progress; the collector is sequential, so the last one named is the failing one."""
 def __init__(self):self.stage='request';self.round=None;self.request=None
 def at(self,stage,round_no=None):self.stage=stage;self.round=round_no;self.request=None
 def fields(self):
  value={}
  if self.stage in STAGES:value['stage']=self.stage
  if type(self.round) is int and 0<self.round<=1000:value['round']=self.round
  if self.request in REQUESTS:value['request']=self.request
  return value
def http_status(error):
 code=getattr(error,'code',None) if isinstance(error,urllib.error.HTTPError) else None
 return code if type(code) is int and 100<=code<=599 else None
def safe_failure(error,where=None):
 if isinstance(error,CollectError):code=error.code
 elif isinstance(error,transport.PublicationError) and error.code in CODES:code=error.code
 else:
  code=transport.safe_failure(error)['code']
  code=code if code in CODES else 'INTERNAL'
 failure={'format':'htkk-native-output-collection-status-v1','status':'superseded' if code=='STALE_SOURCE' else 'rejected','code':code}
 if http_status(error) is not None:failure['httpStatus']=http_status(error)
 if where is not None:failure.update(where.fields())
 if getattr(error,'htkk_request',None) in REQUESTS:failure['request']=error.htkk_request
 return failure

def builder_kind(path):
 if re.fullmatch(r'actions/workflows/[a-z-]+\.yml/runs\?.*',path):return 'run-list'
 if re.fullmatch(r'actions/runs/\d+/attempts/\d+/jobs\?.*',path):return 'run-jobs'
 if re.fullmatch(r'actions/jobs/\d+/logs',path):return 'job-log'
 if re.fullmatch(r'actions/runs/\d+',path):return 'run'
 return 'other'
def web_kind(path,payload=None,method=None):
 verb=method or ('GET' if payload is None else 'POST')
 if path=='':return 'repository'
 if path in ('/git/blobs','/git/trees','/git/commits'):return path[len('/git/'):-1]
 if path.startswith('/git/commits/'):return 'commit-read'
 if path.startswith('/git/trees/'):return 'tree-read'
 if path.startswith('/contents/'):return 'index-file'
 if path=='/git/ref/heads/main':return 'main-check'
 if path=='/git/ref/heads/'+INDEX_BRANCH and verb=='GET':return 'index-read'
 if path.startswith('/git/ref/tags/htkk-case-input/'):return 'input-anchor'
 if path.startswith('/git/ref/tags/'):return 'tag-read'
 if path.startswith('/git/ref/heads/'):return 'branch-read'
 if path.startswith('/git/refs/heads/') and verb=='PATCH':return 'branch-update'
 if path=='/git/refs' and isinstance(payload,dict) and isinstance(payload.get('ref'),str):return 'tag-create' if payload['ref'].startswith('refs/tags/') else 'branch-create'
 return 'other'
def send_kind(url):return 'status' if '/statuses/' in url else 'rerun' if url.endswith('/rerun-failed-jobs') else 'other'

# Bounded retries of transient GitHub errors, on requests whose repetition is safe. The web transport already retries
# each such request twice within seconds; these waits ride out a longer GitHub incident (about a minute in all).
RETRY_DELAYS=(5,15,40)
TRANSIENT_HTTP=frozenset((500,502,503,504))
# A web request is repeated only if it converges: a read, a content-addressed object, a forced ref update to one exact
# sha, or a ref create, whose repetition can only meet a ref that must then point at exactly the intended sha.
WEB_RETRY=frozenset(('repository','blob','tree','commit','main-check','input-anchor','tag-read','tag-create','branch-read','branch-update','branch-create','index-read','commit-read','tree-read','index-file'))
def transient(error,kind):
 if isinstance(error,urllib.error.HTTPError):
  # A job's log can briefly read 404 right after the job completed; any other 4xx is final.
  return error.code in TRANSIENT_HTTP or (kind=='job-log' and error.code==404)
 return transport.transient(error)
# A secondary rate limit can answer 403 without Retry-After or X-RateLimit-Remaining (GitHub: then wait at least a
# minute). Such a bare 403 on a repeatable request waits once, FORBIDDEN_WAIT seconds; a second 403 fails as AUTH.
FORBIDDEN_WAIT=60
def bare_forbidden(error):return isinstance(error,urllib.error.HTTPError) and error.code==403 and not dispatch.rate.rate_limited(error)
def retrying(call,kind,where,sleep,log,retry):
 attempt=0;forbidden=False
 while True:
  where.request=kind
  try:return call()
  except Exception as error:
   stage=where.stage if where.stage in STAGES else 'unknown'
   if retry and not forbidden and bare_forbidden(error):
    forbidden=True;error.close()
    log('GitHub API refusal (HTTP 403, possibly a secondary rate limit) at stage '+stage+', request '+kind+'; one bounded retry after '+str(FORBIDDEN_WAIT)+' s.',flush=True)
    sleep(FORBIDDEN_WAIT);continue
   if not retry or attempt>=len(RETRY_DELAYS) or not transient(error,kind):raise
   status=http_status(error)
   log('Transient GitHub API error ('+('HTTP '+str(status) if status is not None else 'network')+') at stage '+stage+', request '+kind+'; bounded retry '+str(attempt+1)+' of '+str(len(RETRY_DELAYS))+'.',flush=True)
   if isinstance(error,urllib.error.HTTPError):error.close()
  sleep(RETRY_DELAYS[attempt]);attempt+=1
def reliable_get(get,where,sleep,log):
 """Builder reads (GET only): retried on a transient error and named by request kind."""
 def read(repo,path):
  kind=builder_kind(path) if repo==BUILDER else 'other'
  return retrying(lambda:get(repo,path),kind,where,sleep,log,True)
 return read
def reliable_fetch(fetch,where,sleep,log):
 """Web requests: named by kind; retried only where repetition converges (WEB_RETRY)."""
 def request(path,token,payload=None,method=None):
  kind=web_kind(path,payload,method)
  return retrying(lambda:fetch(path,token,payload,method) if method is not None else fetch(path,token,payload) if payload is not None else fetch(path,token),kind,where,sleep,log,kind in WEB_RETRY)
 return request
def named_send(send,where):
 """Status and rerun POSTs are named, not retried here: the status delivery has its own bounded retry, and a rerun
 request is not idempotent."""
 def post(url,token,payload):where.request=send_kind(url);return send(url,token,payload)
 return post
def fresh_rate_budgets():
 # Rate-limit waits are bounded per poll, not per process: the collector polls for up to 340 minutes.
 dispatch.rate.reset_process_budget();transport.rate.reset_process_budget()
check(set(FORMATS)==set(registry.DRIVERS),'INTERNAL')

def collected_cases(dispatched_at):
 """The cases the release dispatched as collected: every candidate not deferred on the dispatch day (registry order)."""
 return tuple(case for case in registry.CANDIDATE_CASES if dispatch.deferred(case,dispatched_at) is None)
def branch(case):return oracle.output_branch(registry.CASES[case]['outputBranch'],registry.htkk_version(case))

def list_runs(get,builder,since):
 """Every probe run dispatched on main at this builder commit since the release dispatched (all pages)."""
 runs=[]
 for page in range(1,MAX_PAGES+1):
  query=urllib.parse.urlencode({'event':'workflow_dispatch','branch':'main','head_sha':builder,'created':'>='+since.strftime('%Y-%m-%dT%H:%M:%SZ'),'per_page':'100','page':str(page)})
  body=get(BUILDER,'actions/workflows/probe-htkk-windows.yml/runs?'+query)
  check(type(body) is dict and type(body.get('workflow_runs')) is list and type(body.get('total_count')) is int,'RUN')
  runs+=body['workflow_runs']
  if len(body['workflow_runs'])<100 or len(runs)>=body['total_count']:return runs
 raise CollectError('RUN')
def by_case(runs,cases,builder):
 """Every run of each collected case since the release dispatched, matched by its exact title (run_title)."""
 titles={dispatch.run_title(case):case for case in cases};found={}
 for run in runs:
  check(type(run) is dict,'RUN')
  if run.get('path')!=dispatch.PROBE or run.get('event')!='workflow_dispatch' or run.get('head_branch')!='main' or run.get('head_sha')!=builder or run.get('repository',{}).get('full_name')!=BUILDER:continue
  case=titles.get(run.get('display_title'))
  if case is None:continue
  check(type(run.get('id')) is int and run['id']>0 and type(run.get('run_attempt')) is int and run['run_attempt']>=1,'RUN')
  found.setdefault(case,{})[run['id']]=run
 return {case:[runs_[key] for key in sorted(runs_)] for case,runs_ in found.items()}

def read(case,run,source,input_commit,get):
 """(kind, entry) of one completed run, from the 'committed' record in its own readiness log: 'ours' (this cohort's
 output), 'none' (no output: the result alone is recorded), 'foreign' (another cohort's output or a direct run),
 or (None, None) while its jobs are still finishing."""
 attempt=run['run_attempt']
 jobs=get(BUILDER,'actions/runs/'+str(run['id'])+'/attempts/'+str(attempt)+'/jobs?per_page=100')
 check(type(jobs) is dict and type(jobs.get('jobs')) is list and jobs.get('total_count')==len(jobs['jobs']),'RUN')
 ready=[job for job in jobs['jobs'] if type(job) is dict and job.get('name')=='readiness'];check(len(ready)==1 and type(ready[0].get('id')) is int,'RUN')
 if ready[0].get('status')!='completed':return None,None
 conclusion=run.get('conclusion');check(isinstance(conclusion,str),'RUN')
 entry={'caseId':case,'runId':str(run['id']),'runAttempt':attempt,'conclusion':conclusion,'retained':False}
 # A cancelled or skipped readiness job has no log (GitHub answers 404 for good; run 47190829313) and so no verifiable
 # 'committed' record: its result alone is recorded, as for any run without an output. It is final: nothing reruns it.
 if ready[0].get('conclusion') in NO_LOG:return 'none',entry
 records=[r for r in evidence.records(get(BUILDER,'actions/jobs/'+str(ready[0]['id'])+'/logs')) if r.get('format')==FORMATS[registry.driver(case)]]
 # A collected job never writes a ref itself: a 'published' record is a direct run (another release, or manual).
 if any(r.get('status')=='published' for r in records):return 'foreign',None
 committed=[r for r in records if r.get('status')=='committed']
 if not committed:return 'none',entry
 check(len(committed)==1,'RECORD');record=committed[0]
 check(record.get('caseId')==case and record.get('sourceCommit')==source,'RECORD')
 if record.get('inputCommit')!=input_commit:return 'foreign',None
 sha(record.get('artifactCommit'),'RECORD');sha(record.get('treeSha'),'RECORD')
 check(isinstance(record.get('nativeOutputSha256'),str) and re.fullmatch('[0-9a-f]{64}',record['nativeOutputSha256']) and type(record.get('bytes')) is int and 0<record['bytes']<=transport.reader.MAX_XML,'RECORD')
 entry.update(retained=True,outputCommit=record['artifactCommit'],outputTree=record['treeSha'],nativeOutputSha256=record['nativeOutputSha256'],branch=branch(case))
 if type(record.get('allTaxValuesMatched')) is bool:entry['allTaxValuesMatched']=record['allTaxValuesMatched']
 return 'ours',entry

def outcome(case,runs,source,input_commit,get,retry=None):
 """None while the case is not final (its run is still running, or its one classified retry is queued); else its entry."""
 if len(runs)==1:
  run=runs[0]
  if run.get('status')!='completed':return None
  if run.get('conclusion')!='success' and retry is not None and retry(case,run):return None
  kind,entry=read(case,run,source,input_commit,get)
  if kind=='foreign':return {'caseId':case,'conclusion':'foreign','retained':False}
  return entry
 # Two releases' runs of one case (or a manual one) on this builder commit: only the run that committed this
 # cohort's output counts; with none of them, the case is ambiguous and nothing is written.
 ours=[];running=False
 for run in runs:
  if run.get('status')!='completed':running=True;continue
  kind,entry=read(case,run,source,input_commit,get)
  if kind is None:running=True
  elif kind=='ours':ours.append(entry)
 if len(ours)==1:return ours[0]
 if running and not ours:return None
 return {'caseId':case,'conclusion':'ambiguous','retained':False}

def point(fetch,token,name,commit):
 """Force one branch to a commit: one PATCH; a 422 creates it only after an explicit GET 404.

 A refused write (409/422) is accepted only when a fresh read shows the branch already at exactly this commit (an
 earlier attempt of this collector, or a concurrent identical write); a branch elsewhere is never guessed at."""
 sha(commit);ref='refs/heads/'+name
 def current():
  try:value=fetch('/git/ref/heads/'+name,token)
  except urllib.error.HTTPError as missing:
   if missing.code!=404:raise
   missing.close();return None
  check(isinstance(value,dict) and value.get('ref')==ref and isinstance(value.get('object'),dict) and value['object'].get('type')=='commit','API_SHAPE')
  return value
 try:updated=fetch('/git/refs/heads/'+name,token,{'sha':commit,'force':True},'PATCH')
 except urllib.error.HTTPError as error:
  if error.code not in (409,422):raise
  error.close();existing=current()
  if existing is None:
   if error.code!=422:raise error
   try:updated=fetch('/git/refs',token,{'ref':ref,'sha':commit})
   except urllib.error.HTTPError as conflict:
    if conflict.code not in (409,422):raise
    conflict.close();updated=current()
    if updated is None or updated['object'].get('sha')!=commit:raise CollectError('API_SHAPE')
  elif existing['object'].get('sha')==commit:updated=existing
  elif error.code==409:raise error
  else:raise CollectError('API_SHAPE') # The branch exists, yet the update was refused: never guess.
 check(isinstance(updated,dict) and updated.get('ref')==ref and isinstance(updated.get('object'),dict) and updated['object'].get('type')=='commit' and updated['object'].get('sha')==commit,'API_SHAPE')

def round_message(cohort,round_no):return 'Private native output cohort '+cohort['sourceCommit']+' request '+cohort['requestId']+' round '+str(round_no)
ENTRY_KEYS=frozenset(('caseId','runId','runAttempt','conclusion','retained','outputCommit','outputTree','nativeOutputSha256','branch'))
def resume(fetch,token,cohort,cases):
 """On a rerun of this collector run: (previous anchor, round, retained entries by case, listed cases) of the rounds an
 earlier attempt wrote, or (None, 0, {}, []) to start afresh.

 Resumes only when the index branch's commit is this cohort's index commit (its message, its one-file tree whose
 index.json names exactly this cohort, verified by its git ids) and its append-only tag anchors it. Anything else
 starts afresh, which rewrites the same refs to the same commits."""
 fresh=(None,0,{},[])
 try:ref=fetch('/git/ref/heads/'+INDEX_BRANCH,token)
 except urllib.error.HTTPError as error:
  if error.code!=404:raise
  error.close();return fresh
 check(isinstance(ref,dict) and ref.get('ref')=='refs/heads/'+INDEX_BRANCH and isinstance(ref.get('object'),dict) and ref['object'].get('type')=='commit','API_SHAPE')
 anchor=sha(ref['object'].get('sha'),'API_SHAPE')
 commit=fetch('/git/commits/'+anchor,token)
 check(isinstance(commit,dict) and commit.get('sha')==anchor and isinstance(commit.get('tree'),dict) and isinstance(commit.get('parents'),list) and isinstance(commit.get('message'),str),'API_SHAPE')
 prefix=round_message(cohort,'');round_text=commit['message'][len(prefix):]
 if not commit['message'].startswith(prefix) or not re.fullmatch('[1-9][0-9]{0,3}',round_text):return fresh
 value=fetch('/contents/'+INDEX+'?ref='+anchor,token)
 check(isinstance(value,dict) and value.get('type')=='file' and value.get('encoding')=='base64' and isinstance(value.get('content'),str),'API_SHAPE')
 try:body=base64.b64decode(''.join(value['content'].split()),validate=True)
 except (binascii.Error,ValueError):raise CollectError('API_SHAPE') from None
 check(value.get('sha')==transport.git_blob_sha(body) and commit['tree'].get('sha')==transport.flat_tree_sha({INDEX:body}),'API_SHAPE')
 try:index=json.loads(body.decode('ascii'))
 except (UnicodeDecodeError,ValueError):raise CollectError('API_SHAPE') from None
 check(isinstance(index,dict),'API_SHAPE')
 if index.get('format')!='htkk-native-output-cohort-v1' or any(index.get(key)!=item for key,item in cohort.items()) or index.get('round')!=int(round_text):return fresh
 previous=index.get('previous');check(previous is None or isinstance(previous,str) and re.fullmatch('[0-9a-f]{40}',previous),'API_SHAPE')
 listed=index.get('cases');check(isinstance(listed,list),'API_SHAPE')
 order={case:i for i,case in enumerate(cases)};entries={};positions=[]
 for entry in listed:
  check(isinstance(entry,dict) and entry.get('caseId') in order and entry['caseId'] not in positions and type(entry.get('retained')) is bool and isinstance(entry.get('conclusion'),str),'API_SHAPE')
  case=entry['caseId'];positions.append(case)
  if not entry['retained']:continue
  check(set(entry)-{'allTaxValuesMatched'}==ENTRY_KEYS and type(entry.get('allTaxValuesMatched',False)) is bool and entry['branch']==branch(case) and isinstance(entry['runId'],str) and re.fullmatch('[1-9][0-9]{0,19}',entry['runId']) and type(entry['runAttempt']) is int and entry['runAttempt']>=1 and isinstance(entry['nativeOutputSha256'],str) and re.fullmatch('[0-9a-f]{64}',entry['nativeOutputSha256']),'API_SHAPE')
  sha(entry['outputCommit'],'API_SHAPE');sha(entry['outputTree'],'API_SHAPE');entries[case]=entry
 check(positions==sorted(positions,key=order.get),'API_SHAPE')
 # The latest index commit's parents: the previous index commit, then only outputs this index retains.
 parents=[p.get('sha') if isinstance(p,dict) else None for p in commit['parents']];outputs={e['outputCommit'] for e in entries.values()}
 check((parents[:1]==[previous] if previous else True) and set(parents[1 if previous else 0:])<=outputs,'API_SHAPE')
 try:tag=fetch('/git/ref/tags/htkk-case-output/'+cohort['sourceCommit']+'/'+COHORT+'/'+anchor,token)
 except urllib.error.HTTPError as error:
  if error.code!=404:raise
  error.close();return fresh
 check(isinstance(tag,dict) and tag.get('ref')=='refs/tags/htkk-case-output/'+cohort['sourceCommit']+'/'+COHORT+'/'+anchor and isinstance(tag.get('object'),dict) and tag['object'].get('type')=='commit' and tag['object'].get('sha')==anchor,'API_SHAPE')
 return anchor,int(round_text),entries,listed

class MissingOutputs(CollectError):
 """Output commits of a round that the web repository does not serve as the job recorded them; no ref was written."""
 def __init__(self,entries):self.entries=entries;super().__init__('API_SHAPE')
def output_readable(fetch,token,entry):
 """True when the output commit is the parentless commit of the recorded tree and that tree itself can be read.

 Release 46798391310: 14 output commits existed, but their trees (the record's treeSha) read 404 or 422, so every
 index commit with one of them as a parent failed with 404. Only 404 and 422 count as unreadable; any other error
 stops the collector as before."""
 try:
  commit=fetch('/git/commits/'+entry['outputCommit'],token)
  if not isinstance(commit,dict) or commit.get('sha')!=entry['outputCommit'] or not isinstance(commit.get('tree'),dict) or commit['tree'].get('sha')!=entry['outputTree'] or commit.get('parents')!=[]:return False
  tree=fetch('/git/trees/'+entry['outputTree'],token)
  return isinstance(tree,dict) and tree.get('sha')==entry['outputTree'] and isinstance(tree.get('tree'),list) and bool(tree['tree'])
 except urllib.error.HTTPError as error:
  if error.code not in (404,422):raise
  error.close();return False

def write_round(fetch,token,cohort,round_no,entries,previous,index_cases):
 """One round of web writes: the private check, the index commit (parents: the previous index commit and this round's
 output commits), main == source, the append-only tag, the case branches and the index branch."""
 check(len(entries)<=ROUND_CASES and all(e['retained'] for e in entries),'INTERNAL')
 info=fetch('',token)
 if not isinstance(info,dict) or info.get('private') is not True or info.get('full_name')!=SOURCE:raise CollectError('PRIVATE_REPO')
 index={'format':'htkk-native-output-cohort-v1',**cohort,'round':round_no,'previous':previous,'cases':index_cases}
 files={INDEX:(json.dumps(index,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')}
 tree=transport.create_tree(fetch,token,files,transport.flat_tree_sha(files))
 parents=([previous] if previous else [])+[e['outputCommit'] for e in entries]
 try:commit=fetch('/git/commits',token,{'message':round_message(cohort,round_no),'tree':tree,'parents':parents})
 except urllib.error.HTTPError as error:
  # GitHub refuses a commit whose parent it cannot fully read (404). Before any ref is written, find the round's
  # output commits that are not readable as written; the caller records those cases as not collected.
  if error.code not in (404,422):raise
  unreadable=[e for e in entries if not output_readable(fetch,token,e)]
  if not unreadable:
   error.htkk_request='commit' # The refused request, not the last probe, names the failure.
   raise
  error.close();raise MissingOutputs(unreadable) from None
 check(isinstance(commit,dict) and isinstance(commit.get('tree'),dict) and commit['tree'].get('sha')==tree and isinstance(commit.get('parents'),list) and [p.get('sha') if isinstance(p,dict) else None for p in commit['parents']]==parents,'API_SHAPE')
 anchor=sha(commit.get('sha'),'API_SHAPE')
 # Outputs are retained only while their source commit is web main: checked before the first ref write.
 transport.assert_current(fetch,token,cohort['sourceCommit'])
 transport.immutable_refs.retain(fetch,token,'output',cohort['sourceCommit'],COHORT,anchor)
 for entry in entries:point(fetch,token,entry['branch'],entry['outputCommit'])
 point(fetch,token,INDEX_BRANCH,anchor)
 return anchor

def summary(state,cases,anchor):
 final=[state[c] for c in cases if state[c] is not None]
 kept=sum(1 for e in final if e.get('retained'));failed=sum(1 for e in final if e['conclusion']!='success');pending=len(cases)-len(final)
 description=str(kept)+'/'+str(len(cases))+' kept, '+str(failed)+' failed, '+str(pending)+' pending'+('' if anchor is None else '; cohort '+anchor[:12])
 passed=pending==0 and all(e['conclusion']=='success' and e.get('retained') for e in final)
 return description,passed

def collect(cohort,dispatched_at,token,status_token,actions_token,collector_url,get=evidence.api,fetch=transport.api,send=dispatch.post,sleep=time.sleep,clock=time.monotonic,log=print,where=None,resume_rounds=False):
 source=sha(cohort['sourceCommit']);builder=sha(cohort['builderCommit']);input_commit=sha(cohort['inputCommit']);request_id=dispatch.exact_request(cohort['requestId'])
 cases=collected_cases(dispatched_at);since=(dispatched_at-CLOCK_SKEW).astimezone(datetime.timezone.utc)
 where=where if where is not None else Where()
 get=reliable_get(get,where,sleep,log);fetch=reliable_fetch(fetch,where,sleep,log);send=named_send(send,where)
 status_url='https://api.github.com/repos/'+SOURCE+'/statuses/'+source;budget=dispatch.rate.Budget(sleep=sleep)
 def report(state,description):
  stage,round_no=where.stage,where.round;where.at('status',round_no)
  dispatch.deliver(send,status_url,status_token,{'state':state,'context':dispatch.COLLECTED_CONTEXT,'description':description[:140],'target_url':collector_url},sleep,budget=budget)
  where.at(stage,round_no)
 state={case:None for case in cases};unwritten=[];written=set();previous=None;round_no=0;recorded=[];deadline=clock()+DEADLINE;waiting_since=None;retried=set();declined=set()
 if resume_rounds:
  # A rerun of this collector run: the rounds an earlier attempt wrote stay written (resume()).
  where.at('resume');previous,round_no,kept,recorded=resume(fetch,token,cohort,cases)
  for case,entry in kept.items():state[case]=entry;written.add(case)
  if previous is not None:log(json.dumps({'format':'htkk-native-output-collection-status-v1','status':'resumed','round':round_no,'written':len(written)},separators=(',',':')),flush=True)
 def retry(case,run,memo):
  # The one classified pre-tax retry of a failed first attempt; no per-case status (report=False).
  key=run['id']
  if run.get('run_attempt')!=1 or run.get('conclusion')!='failure' or key in declined:return False
  status={'state':'failure','description':'input:'+input_commit,'target_url':'https://github.com/'+BUILDER+'/actions/runs/'+str(key)}
  result=preflight.recover(status,registry.status_context(case),source,builder,input_commit,memo,evidence.records,send,actions_token,None,retried,report=False)
  if result is False:declined.add(key)
  return result
 def index_cases():
  return [state[c] for c in cases if state[c] is not None and (not state[c]['retained'] or c in written)]
 while True:
  cache={};fresh_rate_budgets()
  def memo(repo,path):
   if (repo,path) not in cache:cache[repo,path]=get(repo,path)
   return cache[repo,path]
  where.at('poll');runs=by_case(list_runs(memo,builder,since),cases,builder)
  where.at('read')
  for case in cases:
   if state[case] is not None or case not in runs:continue
   # A record that fails its checks rejects that case alone (nothing of it is written); any other error stops.
   try:entry=outcome(case,runs[case],source,input_commit,memo,lambda c,r:retry(c,r,memo))
   except CollectError as error:
    if error.code!='RECORD':raise
    entry={'caseId':case,'conclusion':'rejected','retained':False}
   if entry is None:continue
   state[case]=entry
   if entry['retained']:unwritten.append(entry);waiting_since=waiting_since if waiting_since is not None else clock()
  done=all(state[c] is not None for c in cases);expired=clock()>=deadline
  while unwritten and (len(unwritten)>=ROUND_CASES or done or expired or clock()-waiting_since>=ROUND_SECONDS):
   batch=unwritten[:ROUND_CASES];del unwritten[:ROUND_CASES];round_no+=1;written.update(e['caseId'] for e in batch)
   where.at('round',round_no)
   try:listed=index_cases();previous=write_round(fetch,token,cohort,round_no,batch,previous,listed)
   except MissingOutputs as missing:
    # Recorded as not collected (no branch is written for them); the round is written once more without them.
    # A second refusal stops the collector as before.
    for entry in missing.entries:
     state[entry['caseId']]={'caseId':entry['caseId'],'conclusion':'not-collected','retained':False};written.discard(entry['caseId'])
    batch=[e for e in batch if e not in missing.entries]
    log(json.dumps({'format':'htkk-native-output-collection-status-v1','status':'outputs-unreadable','round':round_no,'cases':len(missing.entries)},separators=(',',':')),flush=True)
    listed=index_cases();previous=write_round(fetch,token,cohort,round_no,batch,previous,listed)
   recorded=listed;waiting_since=clock() if unwritten else None
   description,_=summary(state,cases,previous)
   if not (done or expired) or unwritten:report('pending',description)
   log(json.dumps({'format':'htkk-native-output-collection-status-v1','status':'round','round':round_no,'written':len(batch)},separators=(',',':')),flush=True)
  if done or expired:
   if expired:
    for case in cases:
     if state[case] is None:state[case]={'caseId':case,'conclusion':'not-collected','retained':False}
   # The final index records every result, also those without an output (failed, ambiguous, not collected).
   listed=index_cases()
   if listed!=recorded:round_no+=1;where.at('final-round',round_no);previous=write_round(fetch,token,cohort,round_no,[],previous,listed);recorded=listed
   # As the per-case callback guard does: no status once the source commit is no longer web main.
   where.at('final-check');transport.assert_current(fetch,token,source)
   description,passed=summary(state,cases,previous);report('success' if passed else 'failure',description)
   return {'format':'htkk-native-output-collection-status-v1','status':'complete','cases':len(cases),'retained':len(written),'rounds':round_no,'anchor':previous}
  sleep(POLL)

def release_run(get,request_id,builder):
 run=get(BUILDER,'actions/runs/'+request_id)
 check(type(run) is dict and run.get('id')==int(request_id) and run.get('path')==RELEASE and run.get('event')=='workflow_dispatch' and run.get('head_branch')=='main' and run.get('head_sha')==builder and run.get('repository',{}).get('full_name')==BUILDER,'RELEASE')
 return run
def input_anchor(fetch,token,source,input_commit):
 """The input cohort is the one the release anchored: its append-only tag must point at exactly this commit."""
 value=fetch('/git/ref/tags/htkk-case-input/'+source+'/'+COHORT+'/'+input_commit,token)
 check(isinstance(value,dict) and value.get('ref')=='refs/tags/htkk-case-input/'+source+'/'+COHORT+'/'+input_commit and isinstance(value.get('object'),dict) and value['object'].get('type')=='commit' and value['object'].get('sha')==input_commit,'INPUT')

def request_from(environment):
 check(environment.get('GITHUB_REPOSITORY')==BUILDER and environment.get('GITHUB_REF')=='refs/heads/main','BUILDER')
 source=sha(environment.get('COMMIT_SHA'),'RELEASE');builder=sha(environment.get('GITHUB_SHA'),'BUILDER');input_commit=sha(environment.get('INPUT_COMMIT'),'INPUT')
 try:request_id=dispatch.exact_request(environment.get('REQUEST_ID'))
 except ValueError:raise CollectError('RELEASE') from None
 plan=environment.get('PLAN_SHA256');check(plan=='none' or isinstance(plan,str) and re.fullmatch('[0-9a-f]{64}',plan),'RELEASE')
 try:dispatched_at=datetime.datetime.strptime(environment.get('DISPATCHED_AT') or '','%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc)
 except ValueError:raise CollectError('RELEASE') from None
 run=environment.get('GITHUB_RUN_ID','');check(re.fullmatch('[1-9][0-9]{0,19}',run),'BUILDER')
 cohort={'sourceCommit':source,'requestId':request_id,'inputCommit':input_commit,'builderCommit':builder,'planSha256':None if plan=='none' else plan,'collectorRunId':run}
 return cohort,dispatched_at,'https://github.com/'+BUILDER+'/actions/runs/'+run

def run_attempt(environment):
 value=environment.get('GITHUB_RUN_ATTEMPT') or '1';check(re.fullmatch('[1-9][0-9]{0,3}',value),'BUILDER');return int(value)

def main():
 where=Where()
 try:
  cohort,dispatched_at,url=request_from(os.environ);attempt=run_attempt(os.environ)
  token=os.environ.get('SOURCE_PUBLISH_TOKEN') or os.environ.get('SOURCE_READ_TOKEN')
  check(token and os.environ.get('SOURCE_STATUS_TOKEN') and os.environ.get('BUILDER_ACTIONS_TOKEN') and os.environ.get('GH_TOKEN'),'AUTH')
  log=print;sleep=time.sleep
  where.at('release');release=release_run(reliable_get(evidence.api,where,sleep,log),cohort['requestId'],cohort['builderCommit'])
  check(datetime.datetime.strptime(release.get('created_at',''),'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc)<=dispatched_at<=datetime.datetime.now(datetime.timezone.utc)+CLOCK_SKEW,'RELEASE')
  where.at('input-anchor');input_anchor(reliable_fetch(transport.api,where,sleep,log),token,cohort['sourceCommit'],cohort['inputCommit'])
  print(json.dumps(collect(cohort,dispatched_at,token,os.environ.get('SOURCE_STATUS_TOKEN'),os.environ.get('BUILDER_ACTIONS_TOKEN'),url,where=where,resume_rounds=attempt>1),separators=(',',':')))
 except Exception as error:
  failure=safe_failure(error,where);print(json.dumps(failure,separators=(',',':')))
  # A moved web main ends collection by design: outputs are retained only while their source commit is main.
  if failure['status']=='superseded':return
  raise SystemExit('Native output collection failed; no XML, path, credential or raw remote error published.')
if __name__=='__main__':main()
