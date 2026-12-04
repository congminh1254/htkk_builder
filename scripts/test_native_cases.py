"""Offline trusted dispatch/callback contracts; no network or native evidence."""
import ast,importlib.util,pathlib,json,re,unittest,urllib.error
from unittest.mock import patch
ROOT=pathlib.Path(__file__).parent
def load(name,file):
 spec=importlib.util.spec_from_file_location(name,ROOT/file);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
d=load('native_dispatch_test','dispatch-native-cases.py');r=load('native_report_test','report-native-case.py')
def document():return {'format':'htkk-web-input-publication-v2','sourceCommit':'a'*40,'requestId':'4242','planSha256':'f'*64,'cases':[{'caseId':case,'artifactCommit':letter*40} for case,letter in zip(d.CASES,('b','c','d','e','f','1','2','3','4','5','6','7','8','9','0','a','b','c','d','e','f','1','2','3','4','5','6','7','8','9','0','a','b','c','d','e','f','1','2','3','4','5','6','7','f','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','1','2','3','1','2','3','4','5','6','7','8','9','a','b','c','9','1','2','3','4','5','6','7','a','b','c','d','e','f','1','2','3','8','9','a','b','c','d','e','f','4','5','6','7','8','9','0','8','9','a','b','1','2','3','4','5','6','7','8','9','0','a','b','c','d','e','f','5','6','7','8','9','a','b','6','7','8','9','a','b','c','d','a','b','c','d','2','4','6','8','3','5','7','9','b','d','f','3','4','5','6','7','8','1','2','3','a','b','c','d','e','f','1','1','3','5','7','9','a','c','e','0','2','3','4','5','6','7','8','9','0','a','b','c','d','2','3','4','5','6','7','8','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','1','2','3','4','b','c','d','e','f','1','2','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','0','1','2','3','a','b','a','b','c','d','e','0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','4','5','6','7','8','9','a','b','c','d','e','f','1','2','3','4','5','6','7','8','9','0','a','b','c','d','e','f','1','2','c','d','e'))]}
import datetime
DECEMBER=datetime.datetime(2026,12,1,0,0,5,tzinfo=datetime.timezone.utc)
NOVEMBER=datetime.datetime(2026,11,30,23,59,59,tzinfo=datetime.timezone.utc)
# W9: the năm 2026 03/TNDN bổ sung cases sign on 04/01/2027 (after the year they amend) and wait for that day.
JANUARY=datetime.datetime(2027,1,4,0,0,5,tzinfo=datetime.timezone.utc)
# W26: 01/DK-TĐKTT (M1) năm 2027: btnDongY_Click opens M1 only from 01/01 to 31/01 of the run day (0633) and for a year not before
# the run day's year (0638), so the cases wait for 01/01/2027.
TDKTT_2027={'01DKTDKTT-vat-Y2027','01DKTDKTT-pit-Y2027','01DKTDKTT-vat-pit-Y2027'}
KHBS_2027={'03TNDN-khbs-increase-Y2026','03TNDN-khbs-annex-values-Y2026','03TNDN-khbs-rate-change-Y2026','03TNDN-khbs-header-industry-Y2026','03TNDN-khbs-annex034-Y2026',
 # W15: 03/TNDN KHBS with one ưu đãi annex 03-3A…03-3D, the same ngày lập 04/01/2027.
 '03TNDN-khbs-annex033a-Y2026','03TNDN-khbs-annex033b-values-Y2026','03TNDN-khbs-annex033c-Y2026','03TNDN-khbs-annex033d-values-Y2026'}
class NativeCases(unittest.TestCase):
 def test_every_registered_case_and_separate_tokens_pending_before_dispatch(self):
  value=d.publication(json.dumps(document(),separators=(',',':')).encode(),'a'*40);calls=[]
  # On/after every notBefore (2026-12-01, 2027-01-04) all registered cases are dispatched.
  self.assertEqual(d.dispatch(value,'builder-token','source-token',lambda *args:calls.append(args),now=lambda:JANUARY),len(d.CASES))
  self.assertEqual(len(calls),2*len(d.CASES))
  for index,case in enumerate(d.CASES):
   status,dispatch=calls[index*2:index*2+2]
   self.assertEqual(status[0],'https://api.github.com/repos/'+d.REPO+'/statuses/'+'a'*40);self.assertEqual(status[1],'source-token');self.assertEqual(status[2]['context'],d.case_registry.status_context(case));self.assertEqual(status[2]['context'].split('@')[0],d.CONTEXTS[case]);self.assertEqual(status[2]['state'],'pending')
   self.assertEqual(dispatch[1],'builder-token');self.assertEqual(dispatch[2]['inputs']['web_case_id'],case);self.assertEqual(dispatch[2]['inputs']['web_artifact_commit'],document()['cases'][index]['artifactCommit']);self.assertEqual(dispatch[2]['inputs']['web_source_sha'],'a'*40)
 def test_deferred_cases_get_no_dispatch_and_no_status_before_not_before(self):
  # 02/QTT năm 2026: HTKK CheckTuThangDenThang refuses đến tháng 12/2026 before 01/12/2026 (0471, runs 43642303269/43642305532).
  deferred={c for c,v in d.case_registry.CASES.items() if 'notBefore' in v}
  # 01/GTGT TT89 tháng 12/2026: frmHTKKPeriod.CheckPeriod refuses a month after DateTime.Today.Month (0044).
  # 05/QTT năm 2026 (B9, KieuKy 12): the same CheckTuThangDenThang 0471 as 02/QTT.
  self.assertEqual(deferred,{'02QTT-dependants-Y2026','02QTT-refund-transfer-Y2026','01GTGT-TT89-full-M12-2026','01GTGT-TT89-nq204-M12-2026','05QTT-two-employees-Y2026'}|KHBS_2027|TDKTT_2027)
  for case in TDKTT_2027:
   self.assertEqual(d.case_registry.CASES[case]['notBefore'],'2027-01-01');self.assertIs(d.case_registry.CASES[case]['releaseGate'],False)
   self.assertEqual(d.deferred(case,DECEMBER),'2027-01-01');self.assertIsNone(d.deferred(case,JANUARY))
  for case in KHBS_2027:
   self.assertEqual(d.case_registry.CASES[case]['notBefore'],'2027-01-04');self.assertIs(d.case_registry.CASES[case]['releaseGate'],False)
   self.assertEqual(d.deferred(case,DECEMBER),'2027-01-04');self.assertIsNone(d.deferred(case,JANUARY))
  for case in deferred-KHBS_2027-TDKTT_2027:
   self.assertEqual(d.case_registry.CASES[case]['notBefore'],'2026-12-01');self.assertIs(d.case_registry.CASES[case]['releaseGate'],False)
   self.assertEqual(d.deferred(case,NOVEMBER),'2026-12-01');self.assertIsNone(d.deferred(case,DECEMBER))
   # The UTC day decides: 01/12 00:30 in Hà Nội is still 30/11 UTC.
   self.assertEqual(d.deferred(case,datetime.datetime(2026,12,1,0,30,tzinfo=datetime.timezone(datetime.timedelta(hours=7)))),'2026-12-01')
  for case in set(d.CASES)-deferred:self.assertIsNone(d.deferred(case,NOVEMBER))
  value=d.publication(json.dumps(document(),separators=(',',':')).encode(),'a'*40);calls=[];printed=[]
  with patch('builtins.print',lambda *a,**k:printed.append(a[0])):
   count=d.dispatch(value,'builder-token','source-token',lambda *args:calls.append(args),now=lambda:NOVEMBER)
  self.assertEqual(count,len(d.CASES)-len(deferred));self.assertEqual(len(calls),2*count)
  touched={args[2].get('context') for args in calls}|{args[2].get('inputs',{}).get('web_case_id') for args in calls}
  for case in deferred:
   self.assertNotIn(d.context(case),touched);self.assertNotIn(case,touched)
   self.assertIn('Native case '+case+' deferred until '+d.case_registry.CASES[case]['notBefore']+' (HTKK refuses its period before that day); not dispatched, no status.',printed)
  self.assertFalse(any(args[2].get('state')=='success' for args in calls))
 def test_compact_publication_of_every_registered_case_fits_the_dispatch_limit(self):
  # publish-htkk-web-inputs.py save_result writes the publication compactly; dispatch and native_batch refuse a body
  # over PUBLICATION_MAX_BYTES. Fails once the registry outgrows the cap.
  limit=d.case_registry.PUBLICATION_MAX_BYTES;self.assertEqual(limit,131072)
  body=(json.dumps(document(),separators=(',',':'))+'\n').encode('ascii')
  self.assertLessEqual(len(body),limit);self.assertEqual(len(d.publication(body,'a'*40)['cases']),len(d.CASES))
 def test_publication_cap_holds_400_worst_case_entries_and_stays_a_cap(self):
  limit=d.case_registry.PUBLICATION_MAX_BYTES
  # 400 cases, each with a caseId of the registry maximum (100 characters).
  worst={'format':'htkk-web-input-publication-v2','sourceCommit':'a'*40,'requestId':'4242','planSha256':'f'*64,'cases':[{'caseId':('C%03d'%i).ljust(100,'x'),'artifactCommit':'b'*40} for i in range(400)]}
  self.assertLessEqual(len((json.dumps(worst,separators=(',',':'))+'\n').encode('ascii')),limit)
  # One byte over the cap is refused before parsing, by the reader and by main()'s file check.
  body=(json.dumps(document(),separators=(',',':'))+'\n').encode('ascii')
  with self.assertRaises(ValueError):d.publication(body+b' '*(limit+1-len(body)),'a'*40)
  self.assertEqual(len(d.publication(body+b' '*(limit-len(body)),'a'*40)['cases']),len(d.CASES))
 def test_not_before_is_a_reviewed_date_on_candidates_only(self):
  import copy
  base=copy.deepcopy(d.case_registry.CASES['02QTT-dependants-Y2026'])
  for bad in ('2026-12-1','2026-13-01','2026-02-30',20261201,''):
   c=dict(base,notBefore=bad)
   with self.assertRaises(ValueError):d.case_registry.not_before(c)
  with self.assertRaises(ValueError):d.case_registry.not_before(dict(base,releaseGate=True))
  self.assertIsNone(d.case_registry.not_before({k:v for k,v in base.items() if k!='notBefore'}))
  with self.assertRaises(ValueError):d.case_registry.deferred_until('02QTT-dependants-Y2026','2026-11-30')
 def test_dispatch_failure_sets_failure_status_without_retrying_action(self):
  calls=[]
  def send(url,token,payload):
   calls.append((url,payload))
   if '/dispatches' in url:raise RuntimeError('unpublished remote error')
  with self.assertRaises(RuntimeError):d.dispatch(document(),'builder','source',send)
  self.assertEqual(len(calls),3);self.assertEqual(calls[-1][1]['state'],'failure');self.assertEqual(sum('/dispatches' in url for url,_ in calls),1)
 def test_publication_rejects_extra_duplicate_stale_mixed_cases_or_bad_sha(self):
  for mutate in (lambda x:x.update(extra='secret'),lambda x:x.update(sourceCommit='b'*40),lambda x:x['cases'].reverse(),lambda x:x['cases'][0].update(extra='private'),lambda x:x['cases'][0].update(artifactCommit='invalid')):
   value=document();mutate(value)
   with self.assertRaises(ValueError):d.publication(json.dumps(value,separators=(',',':')).encode(),'a'*40)
  with self.assertRaises(ValueError):d.publication(b'{"format":"a","format":"b"}','a'*40)
  with self.assertRaises(ValueError):d.publication(b'x'*16385,'a'*40)
 def test_callback_success_is_only_actual_probe_success_other_outcomes_fail(self):
  for result in ('success','failure','cancelled','skipped'):
   payload=r.payload(d.CASES[0],result,'https://github.com','123')
   self.assertEqual(payload['state'],'success' if result=='success' else 'failure');self.assertEqual(payload['context'],'htkk-native/zero')
  for case,result,server,run in (('private','success','https://github.com','123'),(d.CASES[0],'pending','https://github.com','123'),(d.CASES[0],'success','https://evil.invalid','123'),(d.CASES[0],'success','https://github.com','private')):
   with self.assertRaises(ValueError):r.payload(case,result,server,run)
 def test_authenticated_post_has_no_redirects_or_error_body_logging(self):
  class Response:
   status=204
   def __enter__(self):return self
   def __exit__(self,*args):return False
  class Opener:
   def open(self,request,timeout):
    self_test.assertEqual(request.get_header('Authorization'),'Bearer fake-token');self_test.assertEqual(timeout,30);return Response()
  self_test=self
  with patch.object(d.urllib.request,'build_opener',return_value=Opener()) as build:d.post('https://api.github.com/repos/'+d.BUILDER+'/actions/workflows/probe-htkk-windows.yml/dispatches','fake-token',{})
  self.assertIsInstance(build.call_args.args[0],d.NoRedirect);self.assertIsNone(d.NoRedirect().redirect_request(None,None,None,None,None))
  with self.assertRaises(ValueError):d.post('https://api.github.com/','',{})


BUILDER_SHA='9'*40
import datetime,http.client
START=datetime.datetime(2026,11,6,10,0,0,tzinfo=datetime.timezone.utc)
def http_error(code):return urllib.error.HTTPError('https://api.github.com/x',code,'unpublished',{},None)
def probe_run(case,created='2026-11-06T10:00:01Z',**extra):
 run={'id':4242,'path':d.PROBE,'event':'workflow_dispatch','head_branch':'main','head_sha':BUILDER_SHA,'repository':{'full_name':d.BUILDER},'created_at':created,'display_title':d.run_title(case)}
 run.update(extra);return run
class NativeDispatchRetry(unittest.TestCase):
 """Bounded, duplicate-safe retry of the non-idempotent workflow_dispatch POST."""
 def harness(self,failures,runs=lambda case:[],cases=1):
  value=document();value['cases']=value['cases'][:cases];calls=[];queries=[];sleeps=[];failures=list(failures)
  def send(url,token,payload):
   calls.append((url,payload))
   if '/dispatches' in url and failures:
    error=failures.pop(0)
    if error is not None:raise error
  def get(url,token):
   self.assertEqual(token,'builder');queries.append(url)
   listed=runs(value['cases'][0]['caseId'])
   if isinstance(listed,Exception):raise listed
   return {'total_count':len(listed),'workflow_runs':listed}
  return value,send,get,calls,queries,sleeps
 def run_dispatch(self,value,send,get,sleeps):
  with patch('builtins.print'):d.dispatch(value,'builder','source',send,builder=BUILDER_SHA,get=get,sleep=sleeps.append,now=lambda:START)
 def dispatches(self,calls):return sum('/dispatches' in url for url,_ in calls)
 def test_transient_failure_then_success_redispatches_only_after_absence_check(self):
  for error in (urllib.error.URLError('reset'),TimeoutError(),http.client.RemoteDisconnected('closed'),ConnectionResetError(),http_error(502),http_error(503)):
   value,send,get,calls,queries,sleeps=self.harness([error,None])
   self.run_dispatch(value,send,get,sleeps)
   self.assertEqual(self.dispatches(calls),2);self.assertEqual(len(queries),1);self.assertEqual(sleeps,[2])
   self.assertEqual([p['state'] for u,p in calls if '/statuses/' in u],['pending'])
   query=d.urllib.parse.parse_qs(d.urllib.parse.urlsplit(queries[0]).query)
   self.assertEqual(query,{'event':['workflow_dispatch'],'branch':['main'],'head_sha':[BUILDER_SHA],'created':['>=2026-11-06T09:59:30Z'],'per_page':['100']})
   self.assertTrue(queries[0].startswith('https://api.github.com/repos/'+d.BUILDER+'/actions/workflows/probe-htkk-windows.yml/runs?'))
 def test_two_retries_with_backoff_then_success(self):
  value,send,get,calls,queries,sleeps=self.harness([http_error(500),http_error(504),None])
  self.run_dispatch(value,send,get,sleeps)
  self.assertEqual(self.dispatches(calls),3);self.assertEqual(sleeps,[2,5]);self.assertEqual(len(queries),2)
 def test_existing_run_for_same_case_prevents_redispatch(self):
  value,send,get,calls,queries,sleeps=self.harness([http_error(502)],runs=lambda case:[probe_run(d.CASES[2]),probe_run(case)],cases=2)
  self.run_dispatch(value,send,get,sleeps)
  # First case is not re-sent; the second case still dispatches exactly once.
  self.assertEqual(self.dispatches(calls),2);self.assertEqual(len(queries),1)
  self.assertEqual([p['inputs']['web_case_id'] for u,p in calls if '/dispatches' in u],[d.CASES[0],d.CASES[1]])
  self.assertEqual([p['state'] for u,p in calls if '/statuses/' in u],['pending','pending'])
 def test_runs_of_other_cases_old_runs_or_foreign_identity_do_not_count(self):
  case=d.CASES[0]
  for run in (probe_run(d.CASES[1]),probe_run(case,created='2026-11-06T09:59:00Z'),probe_run(case,head_sha='8'*40),probe_run(case,path='.github/workflows/build.yml'),probe_run(case,event='push'),probe_run(case,head_branch='feature')):
   self.assertIs(d.created(case,BUILDER_SHA,START,'t',lambda url,token:{'total_count':1,'workflow_runs':[run]}),False)
  self.assertIs(d.created(case,BUILDER_SHA,START,'t',lambda url,token:{'total_count':1,'workflow_runs':[probe_run(case)]}),True)
 def test_ambiguous_or_unverifiable_listing_fails_closed_without_redispatch(self):
  case=d.CASES[0]
  for listing in ([probe_run(case,display_title='Kiểm tra điều kiện chạy HTKK Windows')],[probe_run(case,display_title=None)],[probe_run(case,created='bad')]):
   self.assertIsNone(d.created(case,BUILDER_SHA,START,'t',lambda url,token:{'total_count':1,'workflow_runs':listing}))
  self.assertIsNone(d.created(case,BUILDER_SHA,START,'t',lambda url,token:{'total_count':101,'workflow_runs':[]}))
  for runs in (lambda case:[probe_run(case,display_title='untitled')],lambda case:urllib.error.URLError('down')):
   value,send,get,calls,queries,sleeps=self.harness([http_error(503),None],runs=runs)
   with self.assertRaises(urllib.error.HTTPError):self.run_dispatch(value,send,get,sleeps)
   self.assertEqual(self.dispatches(calls),1);self.assertEqual(calls[-1][1]['state'],'failure')
 def test_client_errors_are_never_retried(self):
  for code in (400,401,403,404,409,422):
   value,send,get,calls,queries,sleeps=self.harness([http_error(code),None])
   with self.assertRaises(urllib.error.HTTPError):self.run_dispatch(value,send,get,sleeps)
   self.assertEqual(self.dispatches(calls),1);self.assertEqual(queries,[]);self.assertEqual(sleeps,[]);self.assertEqual(calls[-1][1]['state'],'failure')
  for error in (ValueError('HTTP'),RuntimeError('x'),http_error(501)):self.assertFalse(d.transient(error))
 def test_persistent_failure_is_bounded_and_keeps_safe_exit(self):
  value,send,get,calls,queries,sleeps=self.harness([http_error(502)]*10)
  with self.assertRaises(urllib.error.HTTPError):self.run_dispatch(value,send,get,sleeps)
  self.assertEqual(self.dispatches(calls),3);self.assertEqual(sleeps,[2,5]);self.assertEqual(len(queries),2);self.assertEqual(calls[-1][1]['state'],'failure')
  path=ROOT/'_absent_runner_temp'
  env={'GITHUB_REPOSITORY':d.BUILDER,'RUNNER_TEMP':str(path),'COMMIT_SHA':'a'*40,'GITHUB_SHA':BUILDER_SHA,'GITHUB_RUN_ID':'4242','BUILDER_ACTIONS_TOKEN':'secret-actions','SOURCE_STATUS_TOKEN':'secret-status'}
  import io,contextlib,os,tempfile
  def fail_dispatch(url,token,payload):
   if '/dispatches' in url:raise http_error(503)
  with tempfile.TemporaryDirectory() as temp:
   (pathlib.Path(temp)/'htkk-web-input-publication.json').write_text(json.dumps(document(),separators=(',',':')));env['RUNNER_TEMP']=temp;out=io.StringIO()
   with patch.dict(os.environ,env),patch.object(d,'post',side_effect=fail_dispatch) as posted,patch.object(d,'get_json',return_value={'total_count':0,'workflow_runs':[]}) as listed,patch.object(d.time,'sleep'),contextlib.redirect_stdout(out):
    with self.assertRaises(SystemExit) as raised:d.main()
   self.assertEqual(str(raised.exception),'Native-case dispatch failed; no raw response, input, path or credential published.')
   self.assertEqual(sum('/dispatches' in c.args[0] for c in posted.call_args_list),3);self.assertEqual(posted.call_args_list[-1].args[2]['state'],'failure');self.assertEqual(listed.call_count,2)
   self.assertNotIn('secret',out.getvalue());self.assertNotIn('a'*40,out.getvalue())
 def test_status_posts_retry_blindly_but_bounded(self):
  value=document();value['cases']=value['cases'][:1];calls=[];errors=[urllib.error.URLError('x'),http_error(500)];sleeps=[]
  def send(url,token,payload):
   calls.append(url)
   if '/statuses/' in url and errors:raise errors.pop(0)
  with patch('builtins.print'):d.dispatch(value,'builder','source',send,builder=BUILDER_SHA,get=lambda *a:self.fail('no run lookup'),sleep=sleeps.append,now=lambda:START)
  self.assertEqual(sleeps,[2,5]);self.assertEqual(sum('/statuses/' in u for u in calls),3);self.assertEqual(sum('/dispatches' in u for u in calls),1)
 def test_probe_run_name_matches_dispatcher_identity(self):
  text=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  # The default oracle keeps the exact title the dispatcher matches; only 5.8.2 adds a suffix, so a
  # 5.8.2 run is never mistaken for a default-cohort run.
  self.assertIn("\nrun-name: HTKK native case ${{ inputs.web_case_id }} (${{ inputs.gui_automation }})${{ inputs.htkk_version == '5.8.2' && ' [HTKK 5.8.2]' || inputs.htkk_version == '5.8.3' && ' [HTKK 5.8.3]' || inputs.htkk_version == '5.8.4' && ' [HTKK 5.8.4]' || inputs.htkk_version == '5.8.5' && ' [HTKK 5.8.5]' || '' }}\n",text)
  self.assertEqual(d.run_title(d.CASES[0]),'HTKK native case '+d.CASES[0]+' ('+d.case_registry.ADAPTERS[d.case_registry.CASES[d.CASES[0]]['adapterId']]['driver']+')')


class NativeWorkflowCredentials(unittest.TestCase):
 def test_parallel_web_cases_skip_shared_references_but_keep_scoped_raw_and_status(self):
  # Exercise the workflow conditions, including their process/credential gates.
  # This verifies the real publication routing rather than a duplicated helper.
  text=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  conditions=dict(re.findall(r"      - name: ([^\n]+)\n        if: ([^\n]+)",text))
  def enabled(name,mode,install=True,safe='true',stopped='true',artifact='a'*40):
   expression=conditions[name].replace('always()','True').replace('&&',' and ').replace('||',' or ')
   values={'inputs.install_and_probe':install,'inputs.gui_automation':mode,'steps.native_probe.outputs.credentials_safe':safe,'steps.native_probe.outputs.supplier_stopped':stopped,'inputs.web_artifact_commit':artifact}
   for key,value in values.items():expression=expression.replace(key,repr(value))
   parsed=ast.parse(expression,mode='eval')
   for node in ast.walk(parsed):
    self.assertIsInstance(node,(ast.Expression,ast.BoolOp,ast.And,ast.Or,ast.Compare,ast.Eq,ast.NotEq,ast.Constant))
   return eval(compile(parsed,'<fixed workflow condition>','eval'),{'__builtins__':{}},{})
  shared=('Publish supplier startup window privately','Retain synthetic common-header reference privately')
  raw='Retain verified raw native web reexport privately';status='Report fixed native-case status privately'
  declaration_raw='Retain raw native declaration export privately'
  for mode in ('none','profile-save','gtgt-export-inspect','gtgt-web-import-inspect','declaration-web-import-inspect'):
   web=mode=='gtgt-web-import-inspect';declaration=mode=='declaration-web-import-inspect'
   for name in shared:self.assertEqual(enabled(name,mode),not web and not declaration)
   self.assertEqual(enabled(raw,mode),web);self.assertEqual(enabled(status,mode),web or declaration);self.assertEqual(enabled(declaration_raw,mode),declaration)
   for name in (*shared,raw,status,declaration_raw):
    self.assertFalse(enabled(name,mode,install=False));self.assertFalse(enabled(name,mode,safe='false'))
  self.assertFalse(enabled(raw,'gtgt-web-import-inspect',stopped='false'))
  self.assertFalse(enabled(raw,'gtgt-web-import-inspect',artifact=''))

class NativeManifestFormatRouting(unittest.TestCase):
 def test_powershell_staging_routes_every_fixed_case_to_its_exact_manifest(self):
  reader=load('native_manifest_reader_test','fetch-htkk-web-input.py')
  script=(ROOT/'probe-htkk-windows.ps1').read_text()
  table=re.search(r'\$HtkkNativeCaseFormats=@\{(.*?)\n\}',(ROOT/'HtkkNativeCaseFormats.ps1').read_text(),re.S)
  self.assertIn("HtkkNativeCaseFormats.ps1",script)
  self.assertIsNotNone(table)
  pairs=re.findall(r"'([^']+)'='([^']+)'",table.group(1))
  self.assertEqual(len(pairs),len(reader.CASES))
  self.assertEqual(dict(pairs),reader.CASES)
  self.assertIn('$expectedFormat=$expectedFormats[$env:EXPECTED_WEB_CASE_ID]',script)

class NativeEditorCountBoundary(unittest.TestCase):
 def test_powershell_negative_fixture_exceeds_accepted_editor_count(self):
  boundary=(ROOT/'Get-HtkkSafeGuiReferenceResult.ps1').read_text()
  fixtures=(ROOT/'Test-HtkkSafeGuiReferenceResult.ps1').read_text()
  maximum=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())['resultFields']['webCaseEditCount']['maximum']
  self.assertIn("$value['webCaseEditCount'] -gt "+str(maximum),boundary)
  rejected=int(re.search(r"@\{key='webCaseEditCount';value=(\d+)\}",fixtures).group(1))
  self.assertEqual(rejected,maximum+1)

class NativeImportDispatchIdentity(unittest.TestCase):
 def test_import_case_never_reuses_direct_sale_context_or_artifact_branch(self):
  reader=load('native_import_identity_reader','fetch-htkk-web-input.py')
  publisher=load('native_import_identity_publisher','publish-htkk-web-inputs.py')
  output=load('native_import_identity_output','publish-htkk-web-native-output.py')
  case='01GTGT-native-import-sale10-M10-2026';sale='01GTGT-sale10-M10-2026'
  self.assertIn(case,d.CASES);self.assertEqual(d.CONTEXTS[case],'htkk-native/native-import-sale10');self.assertNotEqual(d.CONTEXTS[case],d.CONTEXTS[sale])
  self.assertEqual(reader.CASES[case],'htkk-web-native-import-sale10-input-v1')
  cases={entry[0]:entry[1:] for entry in publisher.CASES}
  self.assertEqual(cases[case],('htkk-web-reference-native-import-sale10-input','gtgt-web-reference-native-import-sale10-input'))
  self.assertNotEqual(cases[case],cases[sale]);self.assertNotEqual(output.BRANCHES[case],output.BRANCHES[sale])
  self.assertEqual(len(d.CASES),len(set(d.CASES)));self.assertEqual(set(cases),set(d.CASES));# The KHBS amendment driver retains no raw native output yet (case status from the in-harness comparison only).
  self.assertEqual(set(output.BRANCHES),set(d.CASES)-set(reader.case_registry.DECLARATION_CASES)-set(reader.case_registry.KHBS_CASES)-set(reader.case_registry.NTNN_KHBS_CASES))

class CaseContextDispatch(unittest.TestCase):
 """The publication carries the release's request id and plan sha256; every dispatch passes both to the probe."""
 def body(self,**changes):value=dict(document(),**changes);return json.dumps(value,separators=(',',':')).encode()
 def test_publication_requires_request_id_and_plan(self):
  self.assertEqual(d.publication(self.body(planSha256=None),'a'*40)['planSha256'],None)
  for changes in ({'format':'htkk-web-input-publication-v1'},{'requestId':None},{'requestId':4242},{'requestId':'0'},{'requestId':'42x'},{'planSha256':'none'},{'planSha256':'F'*64},{'planSha256':'f'*63}):
   with self.subTest(changes=changes),self.assertRaises(ValueError):d.publication(self.body(**changes),'a'*40)
  v1=document();del v1['requestId'];del v1['planSha256'];v1['format']='htkk-web-input-publication-v1'
  with self.assertRaises(ValueError):d.publication(json.dumps(v1).encode(),'a'*40)
 def test_every_dispatch_carries_the_context_and_only_declared_inputs(self):
  workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  block=workflow.split('  workflow_dispatch:\n    inputs:\n',1)[1].split('\npermissions:',1)[0]
  declared=set(re.findall(r'^      ([a-z0-9_]+):$',block,re.M))
  # GitHub: at most 25 top-level workflow_dispatch inputs (and 65,535 characters of payload).
  self.assertLessEqual(len(declared),25);self.assertTrue({'web_request_id','web_plan_sha256'}<=declared)
  for plan,sent in (('f'*64,'f'*64),(None,'none')):
   calls=[];value=d.publication(self.body(planSha256=plan),'a'*40)
   d.dispatch(value,'builder','source',lambda *args:calls.append(args),now=lambda:JANUARY)
   bodies=[args[2] for args in calls if args[0].endswith('/dispatches')];self.assertEqual(len(bodies),len(d.CASES))
   for body in bodies:
    with self.subTest(case=body['inputs']['web_case_id'],plan=plan):
     self.assertLessEqual(set(body['inputs']),declared);self.assertLessEqual(len(json.dumps(body['inputs'])),65535)
     self.assertEqual((body['inputs']['web_request_id'],body['inputs']['web_plan_sha256']),('4242',sent))
 def test_main_refuses_a_publication_of_another_run(self):
  import contextlib,io,os,tempfile
  with tempfile.TemporaryDirectory() as temp:
   (pathlib.Path(temp)/'htkk-web-input-publication.json').write_bytes(self.body())
   env={'GITHUB_REPOSITORY':d.BUILDER,'RUNNER_TEMP':temp,'COMMIT_SHA':'a'*40,'GITHUB_SHA':BUILDER_SHA,'GITHUB_RUN_ID':'4243','BUILDER_ACTIONS_TOKEN':'x','SOURCE_STATUS_TOKEN':'y'}
   with patch.dict(os.environ,env),patch.object(d,'post',side_effect=AssertionError('no post')),contextlib.redirect_stdout(io.StringIO()),self.assertRaises(SystemExit):d.main()
