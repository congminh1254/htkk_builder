"""Authenticate one immutable input cohort; statuses are discovery hints, not proof."""
import importlib.util,json,os,pathlib,re,time,urllib.error
_spec=importlib.util.spec_from_file_location('batch_evidence_collector',pathlib.Path(__file__).with_name('collect-scoped-evidence.py'));collector=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(collector)
_transient_spec=importlib.util.spec_from_file_location('native_batch_transient',pathlib.Path(__file__).with_name('callback_retry.py'));transient=importlib.util.module_from_spec(_transient_spec);_transient_spec.loader.exec_module(transient)
_retry_spec=importlib.util.spec_from_file_location('native_preflight_retry',pathlib.Path(__file__).with_name('native_preflight_retry.py'));preflight=importlib.util.module_from_spec(_retry_spec);_retry_spec.loader.exec_module(preflight)
registry=collector.cases.case_registry
SOURCE=collector.SOURCE;BUILDER=collector.BUILDER

# Seconds between cohort polls (each poll: the main ref and the combined-status pages). A native job takes
# five minutes or more, so a 60 s poll adds at most a minute to the gate for a quarter of the requests.
POLL=60
DEADLINE=2400 # Seconds the cohort may take before the release is rejected (NATIVE_TIMEOUT). 20 minutes stopped being enough at 222 cases (release 46680941792: one gating retry was still running); the release job allows 180 minutes.
# A gating case's one classified retry is queued behind every case job already waiting for a runner, so it cannot start
# before the cohort backlog drains. Release 46906118817 (258 cases): the 01GTGT-sale5-half retry was queued at 15:50:56,
# started 16:03:37 when the backlog drained and passed at 16:10:43 (1187 s after it was queued), after the 2400 s deadline
# had rejected the cohort. Release 46961102253 (270 cases): two gating retries queued at 20:57 were still waiting for a
# runner 12 minutes later. While a gating retry is in flight (from the poll that queued it until its run passes, fails or
# the deadline ends), the gate waits until RETRY_WINDOW after the latest such retry was first seen in flight, never less
# than DEADLINE and never more than RETRY_CEILING from the gate's start. The retried run must still pass every check, and
# a failed second attempt is rejected at once. build.yml's job timeout leaves room for RETRY_CEILING and the later steps.
# Release 47034352482 (279 cases): the 01GTGT-zero-Q4 retry was queued at 04:53 and its job got a runner only at 05:35,
# so the 2700 s window ended at 05:38 while it was running. The window is now 75 minutes and the ceiling 110 minutes.
RETRY_WINDOW=4500
RETRY_CEILING=6600
# A cohort poll is only a discovery hint, so a transient GitHub error during one (HTTP 5xx or 429, a 403 that carries
# rate-limit headers, a timeout or a dropped connection) skips that poll instead of rejecting the release: at most
# TRANSIENT_POLLS polls in a row, and always within the deadline. A 403 without rate-limit headers (GitHub's secondary
# rate limit can answer so; it asks for a wait of at least a minute) is skipped at most BARE_FORBIDDEN_POLLS times in a
# row. Any other error, every check failure (NATIVE_BATCH), a failed gating case (NATIVE_FAILED) and the final pinned
# re-verification still reject at once.
TRANSIENT_POLLS=5
BARE_FORBIDDEN_POLLS=2
def check(v):
 if not v:raise ValueError('NATIVE_BATCH')

def verify_case(case,source,builder,input_commit,run_id,get=collector.api):
 collector.sha(source);collector.sha(builder);collector.sha(input_commit);check(re.fullmatch('[1-9][0-9]*',str(run_id)))
 run=get(BUILDER,'actions/runs/'+str(run_id))
 if run.get('status')in ('queued','pending','in_progress','waiting','requested'):return None
 collector.validate_run(run,builder,str(run_id))
 jobs=get(BUILDER,'actions/runs/'+str(run_id)+'/attempts/'+str(run['run_attempt'])+'/jobs?per_page=100')
 check(type(jobs.get('jobs'))is list and jobs.get('total_count')==len(jobs['jobs']))
 check(all(j.get('conclusion')in ('success','skipped')for j in jobs['jobs']))
 ready=[j for j in jobs['jobs']if j.get('name')=='readiness'];check(len(ready)==1 and ready[0]['conclusion']=='success')
 records=collector.records(get(BUILDER,'actions/jobs/'+str(ready[0]['id'])+'/logs'))
 reports=[r for r in records if 'guiReferenceAutomation'in r];check(len(reports)==1);gui=collector.validate_report(reports[0],source,case)
 publications=[r for r in records if r.get('format')=='htkk-web-native-output-publication-status-v1'and r.get('status')=='published'and r.get('caseId')==case and r.get('sourceCommit')==source];check(len(publications)==1)
 artifact=collector.sha(publications[0].get('artifactCommit'));retained=json.loads(collector.raw(get,'manifest.json',artifact));p=retained.get('provenance',{})
 check(retained.get('format')=='htkk-web-native-output-reference-v3'and p.get('sourceCommit')==source and p.get('builderCommit')==builder and p.get('runId')==str(run_id)and p.get('runAttempt')==run['run_attempt']and p.get('caseId')==case)
 # A stale callback from a different release cannot qualify the new cohort.
 if retained.get('input',{}).get('artifactCommit')!=input_commit:return None
 check(p.get('originalProcessStopped')is True and p.get('originalSourcesUnmodified')is True)
 check(gui.get('roundtripXmlExactMatched')is True and gui.get('webSigningDateEdited')is True and gui.get('webSigningDateReady')is True and gui.get('webSigningDateLocked')is False and gui.get('webSigningDateCellKind')==4)
 check(retained.get('files',{}).get('01GTGT-initial.xml',{}).get('sha256')==gui.get('exportSha256')and retained.get('files',{}).get('01GTGT-native.xml',{}).get('sha256')==gui.get('roundtripReexportSha256')==publications[0].get('nativeOutputSha256'))
 return {'caseId':case,'runId':str(run_id),'runAttempt':run['run_attempt'],'inputCommit':input_commit,'nativeCommit':artifact}

def status_fields(status):
 check(isinstance(status,dict)and isinstance(status.get('context'),str))
 value=dict(status)
 for key in ('state','description','target_url'):
  if value.get(key)is None:value[key]=''
  check(isinstance(value[key],str))
 return value

def discover(publication,builder,statuses,get=collector.api,retry=None,retrying=None,retried_runs=frozenset()):
 # retrying (optional set): gets the context of every gating case that is pending only because its classified retry
 # is queued or running: the poll that queued it (retry() is true), and later polls while its status is the pending
 # retry status naming a run this gate re-ran itself (retried_runs).
 # GitHub returns null (not an absent key) for a status without a description or target URL, for example the pending
 # 'queued' status posted at dispatch (release 46981116020 crashed with TypeError on its first poll); null reads as ''.
 source=publication['sourceCommit'];latest={v['context']:v for v in (status_fields(s)for s in reversed(statuses))};result=[];seen=set();ready=[];pending=False
 for item in publication['cases']:
  case=item['caseId'];check(case in registry.CASES)
  # A case's own oracle context ('@htkk582' for a 5.8.2 case; the registry context for the default).
  context=registry.status_context(case)
  # Candidate cases report their own status but never gate this cohort. A failed candidate
  # gets the same classified, at-most-one, pre-tax-only retry; its outcome (or any error
  # while classifying it) never makes the cohort pending, failed or ready.
  if not registry.CASES[case]['releaseGate']:
   status=latest.get(context,{})
   if retry is not None and status.get('state')in ('failure','error')and 'input:'+item['artifactCommit']in status.get('description',''):
    try:retry(status,context,source,builder,item['artifactCommit'])
    except Exception:pass
   continue
  status=latest.get(context,{})
  if status.get('state')in ('failure','error'):
   if 'input:'+item['artifactCommit']in status.get('description',''):
    if retry is not None and retry(status,context,source,builder,item['artifactCommit']):
     pending=True
     if retrying is not None:retrying.add(context)
     continue
    raise ValueError('NATIVE_FAILED')
   pending=True;continue
  if status.get('state')!='success':
   pending=True
   rerun=re.fullmatch(r'https://github\.com/congminh1254/htkk_builder/actions/runs/([1-9][0-9]*)',status.get('target_url',''))
   if retrying is not None and status.get('state')=='pending'and rerun and rerun[1]in retried_runs and 'input:'+item['artifactCommit']in status.get('description',''):retrying.add(context)
   continue
  match=re.fullmatch(r'https://github\.com/congminh1254/htkk_builder/actions/runs/([1-9][0-9]*)',status.get('target_url',''));check(match and match[1]not in seen);seen.add(match[1])
  ready.append((case,item['artifactCommit'],match[1]))
 # Do not repeatedly download completed logs/artifacts while another case is pending.
 if pending:return None
 for _,_,run_id in ready:
  run=get(BUILDER,'actions/runs/'+run_id)
  if run.get('status')in ('queued','pending','in_progress','waiting','requested'):return None
  collector.validate_run(run,builder,run_id)
 for case,input_commit,run_id in ready:
  proof=verify_case(case,source,builder,input_commit,run_id,get)
  if proof is None:return None
  result.append(proof)
 return {'format':'htkk-native-batch-v1','sourceCommit':source,'builderCommit':builder,'cases':result,'qualificationGranted':False}

def verify_pinned(batch,source,builder,get=collector.api):
 check(type(batch)is dict and batch.get('format')=='htkk-native-batch-v1'and batch.get('sourceCommit')==source and batch.get('builderCommit')==builder and batch.get('qualificationGranted')is False)
 cases=batch.get('cases');check(type(cases)is list and [c.get('caseId')for c in cases]==list(registry.GATE_CASES))
 check(len({c.get('runId')for c in cases})==len(cases))
 for proof in cases:check(verify_case(proof['caseId'],source,builder,proof['inputCommit'],proof['runId'],get)==proof)
 return True

def expired(now,start,queued):
 # queued: monotonic time each gating retry now in flight was first seen in flight (empty: none in flight).
 if not queued:return now-start>=DEADLINE
 return now-start>=min(RETRY_CEILING,max(DEADLINE,max(queued.values())-start+RETRY_WINDOW))

def transient_class(error):
 # Value-free: a fixed label, or None for an error that must reject.
 label=transient.classify(error)
 if label is not None:return label
 if isinstance(error,urllib.error.HTTPError)and error.code==403:return 'HTTP 403'
 return None

def failure_class(error):
 # Value-free: a fixed gate code, or the exception type and HTTP status only (never a message, URL or body).
 if isinstance(error,ValueError)and len(error.args)==1 and error.args[0]in ('NATIVE_TIMEOUT','NATIVE_FAILED','NATIVE_BATCH','STATUS_PAGES'):return error.args[0]
 code=getattr(error,'code',None)
 return type(error).__name__+(' HTTP '+str(code) if isinstance(code,int) else '')

def main():
 temp=pathlib.Path(os.environ['RUNNER_TEMP']);publication=collector.cases.publication((temp/'htkk-web-input-publication.json').read_bytes(),os.environ['COMMIT_SHA']);start=time.monotonic()
 retried=set();declined=set()
 def retry(status,context,source,builder,artifact):
  # A run already classified as not retryable is not re-read every poll (candidate cases keep
  # their failure status while the gating cohort is awaited).
  key=status.get('target_url','')
  if key in declined:return False
  result=preflight.recover(status,context,source,builder,artifact,collector.api,collector.records,collector.cases.post,os.environ.get('BUILDER_ACTIONS_TOKEN'),os.environ.get('SOURCE_STATUS_TOKEN'),retried)
  if result is False:declined.add(key)
  return result
 queued={};skipped=0;forbidden=0;retrying=set()
 while True:
  try:
   check(collector.api(SOURCE,'git/ref/heads/main')['object']['sha']==publication['sourceCommit'])
   statuses=collector.combined_statuses(collector.api,publication['sourceCommit']);polled=set()
   batch=discover(publication,os.environ['GITHUB_SHA'],statuses,retry=retry,retrying=polled,retried_runs=frozenset(re.sub(r'.*/','',str(r))for r in retried))
   retrying=polled;skipped=0;forbidden=0
  except Exception as error:
   label=transient_class(error)
   if label is None or skipped>=TRANSIENT_POLLS or(label=='HTTP 403'and forbidden>=BARE_FORBIDDEN_POLLS):raise
   skipped+=1;forbidden=forbidden+1 if label=='HTTP 403'else 0;batch=None
   if isinstance(error,urllib.error.HTTPError):error.close()
   print('Transient GitHub API error ('+label+') during a cohort poll; poll skipped ('+str(skipped)+' of at most '+str(TRANSIENT_POLLS)+' in a row).',flush=True)
  if batch is not None:break
  now=time.monotonic()
  for context in retrying:queued.setdefault(context,now)
  if expired(now,start,{c:queued[c] for c in retrying}):raise ValueError('NATIVE_TIMEOUT')
  print('Waiting for the exact immutable native input cohort.',flush=True);time.sleep(POLL)
 check(collector.api(SOURCE,'git/ref/heads/main')['object']['sha']==publication['sourceCommit'])
 with (temp/'htkk-native-batch-verification.json').open('x')as stream:stream.write(json.dumps(batch,separators=(',',':'))+'\n')
 print('Whole native cohort authenticated; qualification remains disabled.')
if __name__=='__main__':
 try:main()
 except Exception as error:
  print('Native cohort rejection class: '+failure_class(error)+'.',flush=True)
  raise SystemExit('Native cohort rejected; private evidence and credentials suppressed.')
