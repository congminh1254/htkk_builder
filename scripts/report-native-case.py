"""Fixed status callback after the original process has stopped; no XML input."""
import importlib.util,os,pathlib
spec=importlib.util.spec_from_file_location('native_dispatch',pathlib.Path(__file__).with_name('dispatch-native-cases.py'));dispatch=importlib.util.module_from_spec(spec);spec.loader.exec_module(dispatch)
oracle_spec=importlib.util.spec_from_file_location('native_case_oracle',pathlib.Path(__file__).with_name('htkk_oracle.py'));oracle=importlib.util.module_from_spec(oracle_spec);oracle_spec.loader.exec_module(oracle)
guard_spec=importlib.util.spec_from_file_location('native_callback_guard',pathlib.Path(__file__).with_name('callback_guard.py'));guard=importlib.util.module_from_spec(guard_spec);guard_spec.loader.exec_module(guard)
def publish_status(commit,value,environment,budget=None):
 # One shared wall-clock budget bounds every guard read plus the status POST. Re-posting the
 # same commit status is idempotent (the latest status per context wins), so a POST whose
 # response was lost may safely be retried; 401/404/422 and other non-transient errors are not.
 budget=budget or guard.retry.Budget()
 get=lambda repo,path,token:guard.read(repo,path,token,budget)
 if not guard.allowed(commit,value['context'],environment.get('GITHUB_RUN_ID',''),environment.get('GITHUB_RUN_ATTEMPT',''),environment.get('SOURCE_READ_TOKEN')or environment.get('SOURCE_STATUS_TOKEN'),environment.get('GH_TOKEN'),get=get,input_commit=environment.get('WEB_ARTIFACT_COMMIT')):return False
 url='https://api.github.com/repos/'+dispatch.REPO+'/statuses/'+commit;token=environment.get('SOURCE_STATUS_TOKEN')
 guard.retry.call(lambda:dispatch.post(url,token,value),budget,'status post');return True

def payload(case,result,server,run,artifact=None,version=oracle.DEFAULT):
 if case not in dispatch.CASES or result not in ('success','failure','cancelled','skipped') or server!='https://github.com' or not run.isdigit():raise ValueError('STATUS')
 if artifact is not None and not dispatch.sha(artifact):raise ValueError('ARTIFACT')
 value={'state':'success' if result=='success' else 'failure','context':oracle.status_context(dispatch.CONTEXTS[case],version),'description':'Fixed synthetic native case '+('passed' if result=='success' else 'did not pass')+('' if version==oracle.DEFAULT else ' on HTKK '+version),'target_url':server+'/'+dispatch.BUILDER+'/actions/runs/'+run}
 if artifact:value['description']+=' input:'+artifact
 return value
def collected(environment):
 # A collected case (probe input output_retention=collected) has no per-case status; collect-native-outputs.py records it.
 mode=environment.get('NATIVE_OUTPUT_RETENTION') or 'direct'
 if mode not in ('direct','collected'):raise ValueError('RETENTION')
 return mode=='collected'
def main():
 try:
  if os.environ.get('GITHUB_REPOSITORY')!=dispatch.BUILDER:raise ValueError('BUILDER')
  if collected(os.environ):print('Collected native case: no per-case status; the native output collector records its result.');return
  commit=dispatch.sha(os.environ.get('COMMIT_SHA'))
  value=payload(os.environ.get('WEB_CASE_ID'),os.environ.get('PROBE_RESULT'),os.environ.get('GITHUB_SERVER_URL'),os.environ.get('GITHUB_RUN_ID'),os.environ.get('WEB_ARTIFACT_COMMIT')or None,oracle.version(os.environ))
  if not publish_status(commit,value,os.environ):print('Superseded native callback ignored.');return
  print('Fixed native-case status reported privately.')
  # This job itself just posted this run's failure, so the Linux report_failure job (which would post the same failure
  # again) is skipped and the run completes at once: in release 46906118817 that queued job waited 20 minutes for a
  # runner behind the cohort, delaying the gate's classified retry past its deadline. Only a posted failure says so.
  if value['state']=='failure':mark_failure_reported(os.environ)
 except Exception as error:
  print('Native-case callback error class: '+failure_class(error)+'.',flush=True)
  raise SystemExit('Native-case callback failed; no raw response or credential published.')
def mark_failure_reported(environment):
 output=environment.get('GITHUB_OUTPUT')
 if output:
  with open(output,'a',encoding='utf-8')as stream:stream.write('failure_reported=true\n')
def failure_class(error):
 # Value-free: an exception type and HTTP status code only, never a message, URL or body.
 if isinstance(error,guard.retry.Exhausted):return 'retry budget exhausted'
 code=getattr(error,'code',None)
 # A rate-limited refusal whose wait did not fit the budget is named apart from a real 401/403.
 return type(error).__name__+(' '+str(code) if isinstance(code,int) else '')+(' rate limit' if guard.retry.rate_limited(error) else '')
if __name__=='__main__':main()
