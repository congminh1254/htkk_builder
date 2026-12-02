"""Contract fixtures only; no wrapper or mocked approval is production evidence."""
import base64,copy,hashlib,importlib.util,json,pathlib,tempfile,unittest
ROOT=pathlib.Path(__file__).parent
def module(name,file):
 spec=importlib.util.spec_from_file_location(name,ROOT/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
c=module('scoped_collector_tests','collect-scoped-evidence.py');p=module('scoped_publisher_tests','publish-scoped-evidence.py');prepare=module('scoped_prepare_tests','prepare-scoped-evidence.py')
SOURCE='a'*40;BUILDER='b'*40
class CollectorTests(unittest.TestCase):
 def test_authentic_run_shape_and_rejected_wrong_attempt_source_workflow_or_conclusion(self):
  run={'id':123,'repository':{'full_name':c.BUILDER},'path':'.github/workflows/probe-htkk-windows.yml','event':'workflow_dispatch','head_branch':'main','head_sha':BUILDER,'run_attempt':1,'status':'completed','conclusion':'success'}
  c.validate_run(run,BUILDER,'123')
  for key,value in (('head_sha','f'*40),('head_branch','fork'),('path','.github/workflows/build.yml'),('run_attempt',0),('run_attempt',True),('status','in_progress'),('conclusion','failure')):
   with self.subTest(key=key),self.assertRaises(ValueError):c.validate_run({**run,key:value},BUILDER,'123')
 def test_multiline_timestamped_logs_and_unrelated_braces(self):
  record={'guiReferenceAutomation':{'value':'braces { } and quotes "'}}
  text='\n'.join('2026-10-29T00:00:00Z '+line for line in json.dumps(record,indent=2).splitlines())
  self.assertEqual(c.records('noise\n'+text),[record])
 def test_github_blob_hash_and_size_checked(self):
  body=b'CONTRACT TEST ONLY';blob={'type':'file','encoding':'base64','content':base64.b64encode(body).decode(),'size':len(body),'sha':hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()}
  self.assertEqual(c.raw(lambda *args:blob,'producer.mjs',SOURCE),body)
  for key,value in (('sha','f'*40),('size',1),('encoding','other')):
   with self.subTest(key=key),self.assertRaises(ValueError):c.raw(lambda *args:{**blob,key:value},'producer.mjs',SOURCE)
 def test_input_files_read_per_case_root_and_cohort_case_directory(self):
  # The cohort input commit (one per release) keeps each case under <caseId>/; a per-case artifact at its root.
  case=c.cases.GATE_CASES[0];other=c.cases.GATE_CASES[1];INPUT='e'*40;TREE='f'*40
  bodies={'manifest.json':b'{"contract":"test"}','01GTGT-web.xml':b'<CONTRACT-TEST-ONLY/>'}
  def blob(body):return {'type':'file','encoding':'base64','content':base64.b64encode(body).decode(),'size':len(body),'sha':hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()}
  def source(entries,files,truncated=False):
   calls=[]
   def get(repo,path):
    self.assertEqual(repo,c.SOURCE);calls.append(path)
    if path=='git/commits/'+INPUT:return {'sha':INPUT,'tree':{'sha':TREE}}
    if path=='git/trees/'+TREE:return {'sha':TREE,'truncated':truncated,'tree':[{'path':name,'type':kind}for name,kind in entries]}
    name,_,ref=path.partition('?ref=');self.assertEqual(ref,INPUT)
    if name.startswith('contents/') and name[9:] in files:return blob(files[name[9:]])
    raise AssertionError('Unexpected path')
   return get,calls
  cohort=[(case,'tree'),(other,'tree')];cohort_files={case+'/'+name:body for name,body in bodies.items()}
  get,calls=source(cohort,cohort_files)
  self.assertEqual(c.input_files(get,INPUT,case),(bodies['manifest.json'],bodies['01GTGT-web.xml']))
  self.assertEqual(calls[2:],['contents/'+case+'/manifest.json?ref='+INPUT,'contents/'+case+'/01GTGT-web.xml?ref='+INPUT])
  root=[('manifest.json','blob'),('01GTGT-web.xml','blob'),('case-context.json','blob')]
  get,calls=source(root,bodies)
  self.assertEqual(c.input_files(get,INPUT,case),(bodies['manifest.json'],bodies['01GTGT-web.xml']))
  for entries,truncated in (([(other,'tree')],False),(cohort,True),(root+[(case,'tree')],False),([('manifest.json','blob')],False),([(case,'blob')],False)):
   with self.subTest(entries=entries,truncated=truncated),self.assertRaises(ValueError):c.input_files(source(entries,{**bodies,**cohort_files},truncated)[0],INPUT,case)
  with self.assertRaises(ValueError):c.input_files(source(cohort,cohort_files)[0],INPUT,'../'+case)
 def test_failure_names_only_stage_and_value_free_error_class(self):
  import urllib.error
  error=urllib.error.HTTPError('https://example.invalid/PRIVATE-PATH',404,'PRIVATE-REASON',{},None)
  self.assertEqual(c.failure_class(error),'HTTPError 404');self.assertEqual(c.failure_class(ValueError('PRIVATE')),'ValueError')
  with tempfile.TemporaryDirectory() as temp,self.assertRaises(ValueError):c.collect(SOURCE,BUILDER,pathlib.Path(temp)/'new',get=lambda *args:{})
  self.assertEqual(c.STAGE['name'],'statuses')
 def test_collection_refuses_existing_workspace_and_cleans_new_partial_failure(self):
  with tempfile.TemporaryDirectory() as temp:
   root=pathlib.Path(temp);existing=root/'existing';existing.mkdir();(existing/'keep').write_text('local work')
   with self.assertRaises(FileExistsError):c.collect(SOURCE,BUILDER,existing,get=lambda *args:{})
   self.assertEqual((existing/'keep').read_text(),'local work')
   new=root/'new'
   with self.assertRaises(ValueError):c.collect(SOURCE,BUILDER,new,get=lambda *args:{})
   self.assertFalse(new.exists())
 def test_cleanup_oracle_and_gui_flags_are_all_required(self):
  oracle=lambda n:{'status':'matched','cases':n,'matched':n,'compilerJobCleanupVerified':True,'oracleJobCleanupVerified':True}
  report={'stage':'synthetic-original-gtgt-web-import-inspected','originalSourcesUnmodified':True,'officialDistributionFilesVerified':True,'mirrorUsed':False,'nativeHelperJobsStopped':True,'uiaHelpersStopped':True,'supplierProcessBoundary':dict.fromkeys(('cleanupVerified','supplierStopped','rootStopped','jobEmpty'),True),'taxIdOracle':oracle(30),'profileAliasOracle':oracle(12),'commonHeaderOracle':oracle(43),'guiReferenceAutomation':{'webSourceSha':SOURCE,'webCaseId':c.cases.CASES[0],'webTaxLeafCount':70,'gtgtCaseMoneyMatched':True,'webTaxValuesMatched':True,'roundtripReexportSucceeded':True,'exportSchemaPinnedVerified':True}}
  c.validate_report(report,SOURCE,c.cases.CASES[0])
  for key in ('cleanupVerified','supplierStopped','rootStopped','jobEmpty'):
   changed=copy.deepcopy(report);changed['supplierProcessBoundary'][key]=False
   with self.subTest(key=key),self.assertRaises(ValueError):c.validate_report(changed,SOURCE,c.cases.CASES[0])
 def test_manual_request_keeps_assessment_code_main_separate_from_historical_producer(self):
  values=prepare.prepare({}, {'source':SOURCE,'builder':BUILDER},get=lambda *args:{'object':{'sha':'c'*40}})
  self.assertEqual(values,{'CODE_SOURCE_SHA':'c'*40,'EVIDENCE_SOURCE_SHA':SOURCE,'NATIVE_BUILDER_SHA':BUILDER})
 def test_auto_request_rejects_failed_or_foreign_pages_workflow(self):
  for run in ({'conclusion':'failure'},{'repository':{'full_name':'fork/repo'}}):
   def get(repo,path):return {'object':{'sha':SOURCE}} if path=='git/ref/heads/main' else run
   with self.assertRaises(ValueError):prepare.prepare({'workflow_run':{'id':12}}, {},get)
 def test_combined_statuses_reads_every_page(self):
  # The cohort has more than 100 contexts: page 1 alone would miss gating statuses.
  contexts=[{'context':'htkk-native/case-'+str(i),'state':'success'}for i in range(107)];calls=[]
  def get(repo,path):
   calls.append(path);page=int(path.rsplit('page=',1)[1]);return {'statuses':contexts[(page-1)*100:page*100]}
  self.assertEqual(c.combined_statuses(get,SOURCE),contexts)
  self.assertEqual(calls,['commits/'+SOURCE+'/status?per_page=100&page=1','commits/'+SOURCE+'/status?per_page=100&page=2'])
  full=[{'context':str(i)}for i in range(100)]
  self.assertEqual(len(c.combined_statuses(lambda repo,path:{'statuses':full if path.endswith('page=1')else[]},SOURCE)),100)
  with self.assertRaises(ValueError):c.combined_statuses(lambda repo,path:{'statuses':full},SOURCE)
  with self.assertRaises(ValueError):c.combined_statuses(lambda repo,path:{'statuses':None},SOURCE)
class PublicationTests(unittest.TestCase):
 def test_private_repo_required_before_any_blob_write(self):
  calls=[]
  def api(path,*args):calls.append(path);return {'private':False,'full_name':c.SOURCE}
  with self.assertRaises(ValueError):p.publish({'assessment.json':b'{}'},SOURCE,'TEST-TOKEN-PLACEHOLDER',api)
  self.assertEqual(calls,[''])
 def test_publisher_checks_git_blob_response_and_uses_only_fixed_private_branch(self):
  calls=[]
  def api(path,token,payload=None,method=None):
   calls.append((path,payload,method))
   if path=='':return {'private':True,'full_name':c.SOURCE}
   if path=='/git/blobs':
    body=base64.b64decode(payload['content']);return {'sha':hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()}
   if path=='/git/trees':return {'sha':'c'*40}
   if path=='/git/commits':return {'sha':'d'*40}
   if path=='/git/ref/heads/'+p.BRANCH:return {'ref':'refs/heads/'+p.BRANCH,'object':{'type':'commit','sha':'e'*40}}
   if path=='/git/refs/heads/'+p.BRANCH:return {'ref':'refs/heads/'+p.BRANCH,'object':{'sha':'d'*40}}
   raise AssertionError('Unexpected path')
  self.assertEqual(p.publish({'assessment.json':b'{}'},SOURCE,'TEST-TOKEN-PLACEHOLDER',api),'d'*40)
  self.assertEqual(calls[-1][0],'/git/refs/heads/gtgt-scoped-evidence-candidates')
 def test_source_execution_is_separated_from_credentials_and_public_artifact_uploads(self):
  workflow=(ROOT.parent/'.github/workflows/evidence.yml').read_text()
  assessment=workflow.split('- name: Assess byte-exact evidence without credentials')[1].split('- name:')[0]
  self.assertNotIn('secrets.',assessment);self.assertNotIn('upload-artifact',workflow)
  runner=(ROOT/'assess-scoped-evidence.py').read_text()
  self.assertIn('start_new_session=True',runner);self.assertIn('os.killpg',runner)
  self.assertNotIn("'GH_TOKEN'",runner);self.assertIn('actions: read',workflow)
if __name__=='__main__':unittest.main()
