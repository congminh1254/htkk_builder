"""Offline publication contracts; synthetic fixtures are not Windows evidence."""
import base64,copy,hashlib,importlib.util,json,pathlib,tempfile,unittest,urllib.error
from unittest.mock import patch

ROOT=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('web_publisher',ROOT/'publish-htkk-web-inputs.py');p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
spec=importlib.util.spec_from_file_location('web_input_fixtures',ROOT/'test_htkk_web_input.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
spec=importlib.util.spec_from_file_location('publisher_git_support',ROOT/'git_test_support.py');gits=importlib.util.module_from_spec(spec);spec.loader.exec_module(gits)
# 01/NTNN KHBS: the publisher's own reader instance is pinned to the same synthetic in-memory files.
f.ntnn_fx.pin(p.reader.ntnn)
SHA='a'*40
# One distinct fake orphan commit per registered case (21 = 15 GTGT + 6 declaration).
COMMIT_LETTERS=('d','e','f','1','2','3','4','5','6','7','8','9','a','b','0','c','2','3','4','5','6','7','8','9','a','b','c','d','e','f','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f','1','2','3','4','5','6','7','8','3','4','5','6','9','a','b','c','1','2','3','4','5','6','7','d','b','c','e','1','2','4','6','d','7','8','9','a','b','c','d','e','7','8','9','a','b','c','d','b','c','d','e','1','2','3','4','5','6','7','8','9','6','7','8','1','2','3','4','5','6','7','8','9','a','b','6','7','8','9','a','b','c','d','6','7','8','9','2','4','6','8','3','5','7','9','b','d','f','3','4','7')
PRODUCER=b'// Fixed synthetic test producer, never executed.\n'
ANNEX_PRODUCER=b'// Fixed synthetic annex test producer, never executed.\n'
ANNEX10_PRODUCER=b'// Fixed synthetic 01-10 annex test producer, never executed.\n'
ANNEX16_PRODUCER=b'// Fixed synthetic 01-6 (CSSX) annex test producer, never executed.\n'
ANNEX16_DVVT_PRODUCER=b'// Fixed synthetic 01-6 (DTVT) annex test producer, never executed.\n'
KHBS_PRODUCER=b'// Fixed synthetic KHBS test producer, never executed.\n'
NTNN_KHBS_PRODUCER=b'// Fixed synthetic 01/NTNN KHBS test producer, never executed.\n'
KK05_KHBS_PRODUCER=b'// Fixed synthetic 05/KK-TNCN KHBS test producer, never executed.\n'
CNKD_KHBS_PRODUCER=b'// Fixed synthetic 01/CNKD KHBS test producer, never executed.\n'
QTT02_KHBS_PRODUCER=b'// Fixed synthetic 02/QTT-TNCN KHBS test producer, never executed.\n'
QTT05_KHBS_PRODUCER=b'// Fixed synthetic 05/QTT-TNCN KHBS test producer, never executed.\n'
TNDN03_KHBS_PRODUCER=b'// Fixed synthetic 03/TNDN KHBS test producer, never executed.\n'
NTNN03_KHBS_PRODUCER=b'// Fixed synthetic 03/NTNN KHBS test producer, never executed.\n'
TCKT01_KHBS_PRODUCER=b'// Fixed synthetic 01/TCKT KHBS test producer, never executed.\n'
GTGT01_TT89_KHBS_PRODUCER=b'// Fixed synthetic 01/GTGT TT89 KHBS test producer, never executed.\n'
GTGT01_KHBS_ANNEX10_PRODUCER=b'// Fixed synthetic 01/GTGT 01-10 KHBS test producer, never executed.\n'
GTGT01_KHBS_W2_PRODUCER=b'// Fixed synthetic 01/GTGT W2 KHBS test producer, never executed.\n'
GTGT04_KHBS_PRODUCER=b'// Fixed synthetic 04/GTGT KHBS test producer, never executed.\n'
NTNN_QT_KHBS_PRODUCER=b'// Fixed synthetic 02/NTNN, 04/NTNN KHBS test producer, never executed.\n'
TTS01_KHBS_PRODUCER=b'// Fixed synthetic 01/TTS KHBS test producer, never executed.\n'
DECLARATION_PRODUCER=f.dfx.PRODUCER
REFUSAL_PRODUCER=b'// Fixed synthetic period-refusal test producer, never executed.\n'
PRODUCERS={p.PRODUCER:PRODUCER,'scripts/generate-htkk-web-annex12-reference.mjs':ANNEX_PRODUCER,'scripts/generate-htkk-web-annex10-reference.mjs':ANNEX10_PRODUCER,'scripts/generate-htkk-web-annex16-cssx-reference.mjs':ANNEX16_PRODUCER,'scripts/generate-htkk-web-annex16-dvvt-reference.mjs':ANNEX16_DVVT_PRODUCER,'scripts/generate-htkk-web-khbs-reference.mjs':KHBS_PRODUCER,'scripts/generate-htkk-declaration-reference.mjs':DECLARATION_PRODUCER,'scripts/generate-htkk-web-ntnn-khbs-reference.mjs':NTNN_KHBS_PRODUCER,'scripts/generate-htkk-web-kk05-khbs-reference.mjs':KK05_KHBS_PRODUCER,'scripts/generate-htkk-web-cnkd-khbs-reference.mjs':CNKD_KHBS_PRODUCER,'scripts/generate-htkk-web-qtt02-khbs-reference.mjs':QTT02_KHBS_PRODUCER,'scripts/generate-htkk-web-qtt05-khbs-reference.mjs':QTT05_KHBS_PRODUCER,'scripts/generate-htkk-web-tndn03-khbs-reference.mjs':TNDN03_KHBS_PRODUCER,'scripts/generate-htkk-web-ntnn03-khbs-reference.mjs':NTNN03_KHBS_PRODUCER,'scripts/generate-htkk-web-tckt01-khbs-reference.mjs':TCKT01_KHBS_PRODUCER,'scripts/generate-htkk-web-gtgt01-tt89-khbs-reference.mjs':GTGT01_TT89_KHBS_PRODUCER,'scripts/generate-htkk-web-gtgt01-khbs-annex10-reference.mjs':GTGT01_KHBS_ANNEX10_PRODUCER,'scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs':GTGT01_KHBS_W2_PRODUCER,'scripts/generate-htkk-web-gtgt04-khbs-reference.mjs':GTGT04_KHBS_PRODUCER,'scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs':NTNN_QT_KHBS_PRODUCER,'scripts/generate-htkk-web-tts01-khbs-reference.mjs':TTS01_KHBS_PRODUCER,'scripts/generate-htkk-period-refusal-reference.mjs':REFUSAL_PRODUCER}

def fixtures():
 result=[]
 for case,_,branch in p.CASES:
  body=f.web_fixture() if case=='01GTGT-zero-M10-2026' else f.sale_fixture(case)
  metadata=f.case_manifest(body,case,hashlib.sha256(PRODUCERS[p.CASE_PRODUCERS[case]]).hexdigest())
  files={p.reader.xml_name(case):body,'manifest.json':(json.dumps(metadata,ensure_ascii=False)+'\n').encode()}
  if p.reader.khbs.is_case(case) and p.reader.khbs.prior_case(case):files[p.reader.khbs.PRIOR_NAME]=f.sale_fixture(p.reader.khbs.prior_case(case))
  if p.reader.ntnn.is_case(case):files.update(f.ntnn_fx.files(p.reader.ntnn,case))
  files={name:files[name] for name in p.reader.names(case)}
  result.append((case,branch,files,metadata))
 return result

def contents(body,name,path=None):
 result=f.envelope(body,name)
 if path is not None:result['path']=path
 return result

def fake_api(info=None,main=SHA,existing=True,inline=lambda body:body):
 calls=[];commits=[];git=gits.Git()
 letters=COMMIT_LETTERS
 def fetch(path,token,payload=None,method=None):
  calls.append((path,token,payload,method))
  if path=='':return info if info is not None else {'private':True,'full_name':p.REPO}
  if path=='/git/commits/'+SHA:return {'sha':SHA}
  if path=='/git/ref/heads/main':return {'ref':'refs/heads/main','object':{'type':'commit','sha':main}}
  if path=='/contents/'+p.PRODUCER+'?ref='+SHA:return contents(PRODUCER,'generate-htkk-web-reference.mjs',p.PRODUCER)
  if path=='/contents/scripts/generate-htkk-web-annex12-reference.mjs?ref='+SHA:return contents(ANNEX_PRODUCER,'generate-htkk-web-annex12-reference.mjs','scripts/generate-htkk-web-annex12-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-annex10-reference.mjs?ref='+SHA:return contents(ANNEX10_PRODUCER,'generate-htkk-web-annex10-reference.mjs','scripts/generate-htkk-web-annex10-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-annex16-cssx-reference.mjs?ref='+SHA:return contents(ANNEX16_PRODUCER,'generate-htkk-web-annex16-cssx-reference.mjs','scripts/generate-htkk-web-annex16-cssx-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-annex16-dvvt-reference.mjs?ref='+SHA:return contents(ANNEX16_DVVT_PRODUCER,'generate-htkk-web-annex16-dvvt-reference.mjs','scripts/generate-htkk-web-annex16-dvvt-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-khbs-reference.mjs?ref='+SHA:return contents(KHBS_PRODUCER,'generate-htkk-web-khbs-reference.mjs','scripts/generate-htkk-web-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-declaration-reference.mjs?ref='+SHA:return contents(DECLARATION_PRODUCER,'generate-htkk-declaration-reference.mjs','scripts/generate-htkk-declaration-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-ntnn-khbs-reference.mjs?ref='+SHA:return contents(NTNN_KHBS_PRODUCER,'generate-htkk-web-ntnn-khbs-reference.mjs','scripts/generate-htkk-web-ntnn-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-kk05-khbs-reference.mjs?ref='+SHA:return contents(KK05_KHBS_PRODUCER,'generate-htkk-web-kk05-khbs-reference.mjs','scripts/generate-htkk-web-kk05-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-cnkd-khbs-reference.mjs?ref='+SHA:return contents(CNKD_KHBS_PRODUCER,'generate-htkk-web-cnkd-khbs-reference.mjs','scripts/generate-htkk-web-cnkd-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-qtt02-khbs-reference.mjs?ref='+SHA:return contents(QTT02_KHBS_PRODUCER,'generate-htkk-web-qtt02-khbs-reference.mjs','scripts/generate-htkk-web-qtt02-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-qtt05-khbs-reference.mjs?ref='+SHA:return contents(QTT05_KHBS_PRODUCER,'generate-htkk-web-qtt05-khbs-reference.mjs','scripts/generate-htkk-web-qtt05-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-tndn03-khbs-reference.mjs?ref='+SHA:return contents(TNDN03_KHBS_PRODUCER,'generate-htkk-web-tndn03-khbs-reference.mjs','scripts/generate-htkk-web-tndn03-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-ntnn03-khbs-reference.mjs?ref='+SHA:return contents(NTNN03_KHBS_PRODUCER,'generate-htkk-web-ntnn03-khbs-reference.mjs','scripts/generate-htkk-web-ntnn03-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-tckt01-khbs-reference.mjs?ref='+SHA:return contents(TCKT01_KHBS_PRODUCER,'generate-htkk-web-tckt01-khbs-reference.mjs','scripts/generate-htkk-web-tckt01-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-gtgt01-tt89-khbs-reference.mjs?ref='+SHA:return contents(GTGT01_TT89_KHBS_PRODUCER,'generate-htkk-web-gtgt01-tt89-khbs-reference.mjs','scripts/generate-htkk-web-gtgt01-tt89-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-gtgt01-khbs-annex10-reference.mjs?ref='+SHA:return contents(GTGT01_KHBS_ANNEX10_PRODUCER,'generate-htkk-web-gtgt01-khbs-annex10-reference.mjs','scripts/generate-htkk-web-gtgt01-khbs-annex10-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs?ref='+SHA:return contents(GTGT01_KHBS_W2_PRODUCER,'generate-htkk-web-gtgt01-khbs-w2-reference.mjs','scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-gtgt04-khbs-reference.mjs?ref='+SHA:return contents(GTGT04_KHBS_PRODUCER,'generate-htkk-web-gtgt04-khbs-reference.mjs','scripts/generate-htkk-web-gtgt04-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs?ref='+SHA:return contents(NTNN_QT_KHBS_PRODUCER,'generate-htkk-web-ntnn-qt-khbs-reference.mjs','scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-web-tts01-khbs-reference.mjs?ref='+SHA:return contents(TTS01_KHBS_PRODUCER,'generate-htkk-web-tts01-khbs-reference.mjs','scripts/generate-htkk-web-tts01-khbs-reference.mjs')
  if path=='/contents/scripts/generate-htkk-period-refusal-reference.mjs?ref='+SHA:return contents(REFUSAL_PRODUCER,'generate-htkk-period-refusal-reference.mjs','scripts/generate-htkk-period-refusal-reference.mjs')
  if path=='/contents/package.json?ref='+SHA:return contents(b'{"version":"0.9.2"}','package.json')
  if path=='/git/blobs':return git.blob(payload)
  # Trees get the id git would give them (an independent model); inline() is how the server stores inline text.
  if path=='/git/trees':return git.tree(payload,inline)
  if path=='/git/commits':
   self_sha=letters[len(commits)]*40;commits.append(payload);return {'sha':self_sha}
  if path.startswith('/git/ref/heads/'):
   if not existing:raise urllib.error.HTTPError('https://api.github.com/',404,'PRIVATE REMOTE TEXT',{},None)
   return {'ref':'refs/heads/'+path.rsplit('/',1)[1],'object':{'type':'commit','sha':'f'*40}}
  if path.startswith('/git/refs/heads/'):
   if not existing:raise AssertionError('Missing branch must be created after GET 404; never PATCH')
   return {'ref':'refs/heads/'+path.rsplit('/',1)[1],'object':{'type':'commit','sha':payload['sha']}}
  if path=='/git/refs':return {'ref':payload['ref'],'object':{'type':'commit','sha':payload['sha']}}
  raise AssertionError('Unexpected fixed GitHub path')
 fetch.git=git
 return fetch,calls,commits
def cohort_files(inputs,request_id=None):
 return {case+'/'+name:body for case,_,files,_ in inputs for name,body in files.items()}

def write_staged(parent,inputs=None):
 for (_,directory,_),item in zip(p.CASES,inputs or fixtures()):
  folder=pathlib.Path(parent)/directory;folder.mkdir()
  for name,body in item[2].items():(folder/name).write_bytes(body)

class StagingTests(unittest.TestCase):
 def test_both_fixed_cases_preserved_and_revalidated(self):
  with tempfile.TemporaryDirectory() as temporary:
   write_staged(temporary);result=p.read_inputs(temporary,SHA)
   self.assertEqual(result,fixtures());self.assertIn(b'<ct32>1000000</ct32>',result[1][2]['01GTGT-web.xml'])
 def test_missing_extra_or_swapped_case_file_rejected(self):
  for mutation in ('missing','extra','wrongcase'):
   with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as temporary:
    write_staged(temporary);folder=pathlib.Path(temporary)/p.CASES[0][1]
    if mutation=='missing':(folder/'01GTGT-web.xml').unlink()
    elif mutation=='extra':(folder/'PRIVATE.txt').write_text('secret')
    else:(folder/'manifest.json').write_bytes(fixtures()[1][2]['manifest.json'])
    with self.assertRaises((p.PublicationError,p.reader.InputError)):p.read_inputs(temporary,SHA)
 def test_hash_source_producer_and_privacy_rejected(self):
  for mutation in ('hash','source','producer','private'):
   with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as temporary:
    inputs=copy.deepcopy(fixtures());case,branch,files,metadata=inputs[0]
    if mutation=='hash':metadata['xmlSha256']='f'*64
    elif mutation=='source':metadata['sourceCommit']='b'*40
    elif mutation=='producer':metadata['producerSha256']='f'*64
    else:
     files['01GTGT-web.xml']=files['01GTGT-web.xml'].replace(b'NNT KIEM THU GIA LAP - KHONG NOP',b'PRIVATE CUSTOMER')
     metadata['bytes']=len(files['01GTGT-web.xml']);metadata['xmlSha256']=hashlib.sha256(files['01GTGT-web.xml']).hexdigest()
    files['manifest.json']=json.dumps(metadata).encode();write_staged(temporary,inputs)
    with self.assertRaises((p.PublicationError,p.reader.InputError)):p.read_inputs(temporary,SHA)
 def test_oversize_xml_and_manifest_rejected(self):
  for name,maximum in (('01GTGT-web.xml',p.reader.MAX_XML),('manifest.json',p.reader.MAX_MANIFEST)):
   with self.subTest(name=name),tempfile.TemporaryDirectory() as temporary:
    write_staged(temporary);(pathlib.Path(temporary)/p.CASES[0][1]/name).write_bytes(b'x'*(maximum+1))
    with self.assertRaises(p.PublicationError):p.read_inputs(temporary,SHA)
 def test_symlink_file_folder_and_ancestor_rejected(self):
  for kind in ('file','folder','ancestor'):
   with self.subTest(kind=kind),tempfile.TemporaryDirectory() as temporary:
    root=pathlib.Path(temporary);real=root/'real';real.mkdir();write_staged(real)
    if kind=='file':
     item=real/p.CASES[0][1]/'01GTGT-web.xml';target=root/'target';item.rename(target);item.symlink_to(target)
    elif kind=='folder':
     item=real/p.CASES[0][1];target=root/'target';item.rename(target);item.symlink_to(target,target_is_directory=True)
    else:
     alias=root/'alias';alias.symlink_to(real,target_is_directory=True);real=alias
    with self.assertRaises(p.PublicationError):p.read_inputs(real,SHA)

class PublicationTests(unittest.TestCase):
 def test_orphan_private_publication_preserves_bytes_and_metadata_only_result(self):
  inputs=fixtures();fetch,calls,commits=fake_api();result=p.publish(inputs,SHA,'synthetic-token',fetch)
  # One orphan cohort commit: every case reports it, and its tree is exactly every case's unchanged files under <caseId>/.
  self.assertEqual(result,{'format':'htkk-web-input-publication-v2','sourceCommit':SHA,'requestId':None,'planSha256':None,'cases':[{'caseId':case[0],'artifactCommit':COMMIT_LETTERS[0]*40} for case in p.CASES]})
  self.assertEqual(len(commits),1);self.assertEqual(commits[0]['parents'],[]);self.assertTrue(all(token=='synthetic-token' for _,token,_,_ in calls))
  self.assertEqual(fetch.git.trees[commits[0]['tree']],cohort_files(inputs))
  self.assertEqual(commits[0]['tree'],gits.tree_id(cohort_files(inputs)))
  # Written inline: no blob request, and every tree request is one of few.
  self.assertFalse(any(path=='/git/blobs' for path,_,_,_ in calls));self.assertLessEqual(sum(path=='/git/trees' for path,_,_,_ in calls),3)
  patches=[(path,payload) for path,_,payload,method in calls if method=='PATCH']
  self.assertEqual([path for path,_ in patches],['/git/refs/heads/'+p.COHORT_BRANCH]);self.assertTrue(all(payload['force'] is True and payload['sha']==COMMIT_LETTERS[0]*40 for _,payload in patches))
  self.assertNotIn('synthetic-token',json.dumps(result));self.assertNotIn('xml',json.dumps(result))
 def test_missing_branches_created_only_after_404(self):
  fetch,calls,_=fake_api(existing=False);p.publish(fixtures(),SHA,'synthetic-token',fetch)
  self.assertEqual([body for path,_,body,_ in calls if path=='/git/refs'],[{'ref':'refs/heads/'+p.COHORT_BRANCH,'sha':COMMIT_LETTERS[0]*40}])
  self.assertFalse(any(method=='PATCH' for _,_,_,method in calls))
  get_index=next(i for i,(path,_,_,_) in enumerate(calls) if path=='/git/ref/heads/'+p.COHORT_BRANCH)
  post_index=next(i for i,(path,_,body,_) in enumerate(calls) if path=='/git/refs' and body['ref']=='refs/heads/'+p.COHORT_BRANCH)
  self.assertLess(get_index,post_index)
 def test_get_ref_auth_or_validation_error_never_creates_or_patches(self):
  for code in (401,403,422,500):
   fetch,calls,_=fake_api()
   def denied(path,token,payload=None,method=None):
    if path=='/git/ref/heads/'+p.COHORT_BRANCH:
     calls.append((path,token,payload,method));raise urllib.error.HTTPError('https://api.github.com/',code,'PRIVATE REMOTE TEXT',{},None)
    return fetch(path,token,payload,method)
   with self.subTest(code=code),self.assertRaises(urllib.error.HTTPError):p.publish(fixtures(),SHA,'synthetic-token',denied)
   self.assertFalse(any(path=='/git/refs' or method=='PATCH' for path,_,_,method in calls))
 def test_failed_patch_never_falls_back_to_create_or_retries(self):
  for code in (401,403,404,422,500):
   fetch,calls,_=fake_api()
   def denied(path,token,payload=None,method=None):
    if method=='PATCH':
     calls.append((path,token,payload,method));raise urllib.error.HTTPError('https://api.github.com/',code,'PRIVATE REMOTE TEXT',{},None)
    return fetch(path,token,payload,method)
   with self.subTest(code=code),self.assertRaises(urllib.error.HTTPError):p.publish(fixtures(),SHA,'synthetic-token',denied)
   self.assertEqual(len([1 for _,_,_,method in calls if method=='PATCH']),1)
   self.assertFalse(any(path=='/git/refs' for path,_,_,_ in calls))
 def test_malformed_existing_ref_rejected_without_mutation(self):
  for value in (None,{'ref':'refs/heads/main','object':{'type':'commit','sha':'f'*40}},{'ref':'refs/heads/'+p.COHORT_BRANCH,'object':{'type':'tag','sha':'f'*40}},{'ref':'refs/heads/'+p.COHORT_BRANCH,'object':{'type':'commit','sha':'invalid'}}):
   fetch,calls,_=fake_api()
   def malformed(path,token,payload=None,method=None):
    if path=='/git/ref/heads/'+p.COHORT_BRANCH:return value
    return fetch(path,token,payload,method)
   with self.subTest(value=value),self.assertRaises(p.PublicationError):p.publish(fixtures(),SHA,'synthetic-token',malformed)
   self.assertFalse(any(path=='/git/refs' or method=='PATCH' for path,_,_,method in calls))
 def test_private_identity_checked_before_any_source_or_write(self):
  for info in ({'private':False,'full_name':p.REPO},{'private':True,'full_name':'other/repo'}):
   fetch,calls,_=fake_api(info=info)
   with self.assertRaises(p.PublicationError) as error:p.publish(fixtures(),SHA,'synthetic-token',fetch)
   self.assertEqual(error.exception.code,'PRIVATE_REPO');self.assertEqual(len(calls),1)
 def test_stale_source_fails_before_writes(self):
  fetch,calls,_=fake_api(main='b'*40)
  with self.assertRaises(p.PublicationError) as error:p.publish(fixtures(),SHA,'synthetic-token',fetch)
  self.assertEqual(error.exception.code,'STALE_SOURCE');self.assertFalse(any(payload is not None for _,_,payload,_ in calls))
 def test_new_main_during_publish_prevents_branch_update_and_result(self):
  fetch,calls,_=fake_api();checks=0
  def moving(path,token,payload=None,method=None):
   nonlocal checks
   if path=='/git/ref/heads/main':
    checks+=1
    if checks>1:return {'ref':'refs/heads/main','object':{'type':'commit','sha':'b'*40}}
   return fetch(path,token,payload,method)
  with self.assertRaises(p.PublicationError) as error:p.publish(fixtures(),SHA,'synthetic-token',moving)
  self.assertEqual(error.exception.code,'STALE_SOURCE');self.assertFalse(any(method=='PATCH' for _,_,_,method in calls))
 def test_producer_source_hash_and_package_version_verified_before_writes(self):
  for mutation in ('producer','version','path','source'):
   fetch,calls,_=fake_api()
   def altered(path,token,payload=None,method=None):
    if mutation=='producer' and path.startswith('/contents/scripts/'):return contents(b'other producer','generate-htkk-web-reference.mjs',p.PRODUCER)
    if mutation=='version' and path.startswith('/contents/package.json'):return contents(b'{"version":"0.0.1"}','package.json')
    if mutation=='path' and path.startswith('/contents/scripts/'):return contents(PRODUCER,'generate-htkk-web-reference.mjs','other/path')
    if mutation=='source' and path=='/git/commits/'+SHA:return {'sha':'b'*40}
    return fetch(path,token,payload,method)
   with self.subTest(mutation=mutation),self.assertRaises(p.PublicationError):p.publish(fixtures(),SHA,'synthetic-token',altered)
   self.assertFalse(any(payload is not None for _,_,payload,_ in calls))
 def test_wrong_case_or_changed_xml_rejected_before_network(self):
  for mutation in ('case','hash'):
   inputs=copy.deepcopy(fixtures());fetch,calls,_=fake_api()
   if mutation=='case':inputs.reverse()
   else:inputs[0][2]['01GTGT-web.xml']+=b'PRIVATE'
   with self.subTest(mutation=mutation),self.assertRaises((p.PublicationError,p.reader.InputError)):p.publish(inputs,SHA,'synthetic-token',fetch)
   self.assertFalse(calls)
 def test_blob_identity_and_ref_response_rejected(self):
  # 'tree': a tree whose id differs from the local id of the cohort; 'blob': inline text stored differently,
  # then a blob whose id differs from the bytes sent; 'ref': a ref answer for another ref.
  for mutation in ('tree','blob','ref'):
   fetch,calls,_=fake_api(inline=(lambda body:body+b' ') if mutation=='blob' else (lambda body:body))
   def altered(path,token,payload=None,method=None):
    if mutation=='tree' and path=='/git/trees':return {'sha':'f'*40}
    if mutation=='blob' and path=='/git/blobs':return {'sha':'f'*40}
    if mutation=='ref' and path.startswith('/git/refs/heads/'):return {'ref':'refs/heads/main','object':{'type':'commit','sha':'d'*40}}
    return fetch(path,token,payload,method)
   with self.subTest(mutation=mutation),self.assertRaises(p.PublicationError) as error:p.publish(fixtures(),SHA,'synthetic-token',altered)
   if mutation!='ref':self.assertEqual(error.exception.code,'HASH');self.assertFalse(any(path.startswith('/git/refs') for path,_,_,_ in calls))
 def test_inline_text_stored_differently_is_rewritten_from_verified_blobs(self):
  inputs=fixtures();fetch,calls,commits=fake_api(inline=lambda body:body.replace(b'\n',b'\r\n'))
  result=p.publish(inputs,SHA,'synthetic-token',fetch)
  self.assertEqual(fetch.git.trees[commits[0]['tree']],cohort_files(inputs));self.assertEqual({c['artifactCommit'] for c in result['cases']},{COMMIT_LETTERS[0]*40})
  blobs=[base64.b64decode(payload['content']) for path,_,payload,_ in calls if path=='/git/blobs']
  self.assertEqual(sorted(blobs),sorted(cohort_files(inputs).values()))
 def test_auth_http_failures_not_retried_and_remote_text_not_exposed(self):
  for code in (401,403,422,500):
   calls=[]
   def denied(*args):calls.append(args);raise urllib.error.HTTPError('https://api.github.com/',code,'SECRET PRIVATE REMOTE BODY',{},None)
   with self.subTest(code=code),self.assertRaises(urllib.error.HTTPError) as error:p.publish(fixtures(),SHA,'synthetic-token',denied)
   self.assertEqual(len(calls),1);report=json.dumps(p.safe_failure(error.exception));self.assertNotIn('SECRET',report);self.assertNotIn('synthetic-token',report)
 def test_no_redirect_and_api_bounded_response(self):
  self.assertIsNone(p.NoRedirect().redirect_request(None,None,None,None,None,None))
  class Response:
   status=200
   def __enter__(self):return self
   def __exit__(self,*args):pass
   def read(self,size):self.size=size;return b'x'*(p.reader.MAX_API+1)
  response=Response()
  class Opener:
   def open(self,request,timeout):
    self.request=request;self.timeout=timeout;return response
  opener=Opener()
  with patch.object(p.urllib.request,'build_opener',return_value=opener) as constructor:
   with self.assertRaises(p.PublicationError) as error:p.api('', 'synthetic-token')
  self.assertEqual(error.exception.code,'API_SIZE');self.assertIsInstance(constructor.call_args.args[0],p.NoRedirect);self.assertEqual(response.size,p.reader.MAX_API+1)
  self.assertEqual(opener.request.full_url,'https://api.github.com/repos/'+p.REPO);self.assertEqual(opener.request.get_header('Authorization'),'Bearer synthetic-token')
 def test_result_fresh_fixed_path_and_no_overwrite(self):
  fetch,_,_=fake_api();result=p.publish(fixtures(),SHA,'synthetic-token',fetch)
  with tempfile.TemporaryDirectory() as temporary:
   p.save_result(result,temporary);path=pathlib.Path(temporary)/p.OUTPUT
   self.assertEqual(json.loads(path.read_bytes()),result)
   with self.assertRaises(p.PublicationError):p.save_result(result,temporary)
   self.assertEqual(json.loads(path.read_bytes()),result)
 def test_result_over_the_dispatch_cap_is_refused_before_writing(self):
  fetch,_,_=fake_api();result=p.publish(fixtures(),SHA,'synthetic-token',fetch)
  size=len(json.dumps(result,separators=(',',':')))+1
  with tempfile.TemporaryDirectory() as temporary,patch.object(p.reader.case_registry,'PUBLICATION_MAX_BYTES',size-1):
   with self.assertRaises(p.PublicationError) as error:p.save_result(result,temporary)
   self.assertEqual(error.exception.code,'STAGING');self.assertFalse((pathlib.Path(temporary)/p.OUTPUT).exists())
  with tempfile.TemporaryDirectory() as temporary,patch.object(p.reader.case_registry,'PUBLICATION_MAX_BYTES',size):
   p.save_result(result,temporary);self.assertEqual(len((pathlib.Path(temporary)/p.OUTPUT).read_bytes()),size)

class ContextInPublicationTests(unittest.TestCase):
 def test_publication_carries_exactly_the_request_id_and_plan_of_every_case_context(self):
  fetch,calls,commits=fake_api();result=p.publish(fixtures(),SHA,'synthetic-token',fetch,request_id='4242')
  self.assertEqual((result['format'],result['requestId'],result['planSha256']),('htkk-web-input-publication-v2','4242',None))
  tree=fetch.git.trees[commits[0]['tree']]
  contexts=[json.loads(tree[case+'/case-context.json']) for case,_,_ in p.CASES]
  self.assertEqual([c['caseId'] for c in contexts],[case for case,_,_ in p.CASES]);self.assertTrue(all(c['sourceCommit']==SHA for c in contexts))
  self.assertEqual(set(tree),set(cohort_files(fixtures()))|{case+'/case-context.json' for case,_,_ in p.CASES})
  self.assertTrue(all((c['requestId'],c['planSha256'])==(result['requestId'],result['planSha256']) for c in contexts))

class FailureStepTests(unittest.TestCase):
 """A rejected publication names the fixed step that failed, never the remote text, a path or a token."""
 def failing_at(self,match,error,**fake):
  fetch,calls,_=fake_api(**fake)
  def failing(path,token,payload=None,method=None):
   if match(path,payload,method):calls.append((path,token,payload,method));raise error
   return fetch(path,token,payload,method)
  with self.assertRaises(Exception) as raised:p.publish(fixtures(),SHA,'synthetic-token',failing)
  return raised.exception,calls
 def test_each_remote_step_is_named(self):
  def tree_or_commit(path):return lambda q,b,m:q==path
  cases={
   'repository':lambda q,b,m:q=='',
   'source-commit':lambda q,b,m:q=='/git/commits/'+SHA,
   'producer':lambda q,b,m:q.startswith('/contents/scripts/'),
   'package':lambda q,b,m:q.startswith('/contents/package.json'),
   'blob':lambda q,b,m:q=='/git/blobs',
   'tree':tree_or_commit('/git/trees'),
   'commit':tree_or_commit('/git/commits'),
   'branch-read':lambda q,b,m:q=='/git/ref/heads/'+p.COHORT_BRANCH,
   'branch-update':lambda q,b,m:m=='PATCH',
  }
  for step,match in cases.items():
   with self.subTest(step=step):
    # A blob is only written when inline text was stored differently: that server behaviour reaches the blob step.
    error,_=self.failing_at(match,urllib.error.HTTPError('https://api.github.com/repos/x/y/git/trees',422,'SECRET PRIVATE REMOTE BODY /tmp/x.xml',{},None),**({'inline':lambda body:body+b' '} if step=='blob' else {}))
    report=p.safe_failure(error)
    self.assertEqual(report,{'format':'htkk-web-input-publication-status-v1','status':'rejected','code':'HTTP','httpStatus':422,'step':step})
    text=json.dumps(report);self.assertNotIn('SECRET',text);self.assertNotIn('synthetic-token',text);self.assertNotIn('/',text);self.assertNotIn('xml',text)
 def test_branch_create_and_main_check_named(self):
  fetch,calls,_=fake_api(existing=False)
  def failing(path,token,payload=None,method=None):
   if path=='/git/refs':raise urllib.error.HTTPError('https://api.github.com/',422,'SECRET',{},None)
   return fetch(path,token,payload,method)
  with self.assertRaises(urllib.error.HTTPError) as raised:p.publish(fixtures(),SHA,'synthetic-token',failing)
  self.assertEqual(p.safe_failure(raised.exception)['step'],'branch-create')
  fetch,_,_=fake_api(main='b'*40)
  with self.assertRaises(p.PublicationError) as raised:p.publish(fixtures(),SHA,'synthetic-token',fetch)
  self.assertEqual(p.safe_failure(raised.exception),{'format':'htkk-web-input-publication-status-v1','status':'rejected','code':'STALE_SOURCE','step':'main-check'})
 def test_immutable_ref_step_named(self):
  fetch,_,_=fake_api()
  def failing(path,token,payload=None,method=None):
   if path.startswith('/git/ref/tags/'):raise urllib.error.HTTPError('https://api.github.com/',422,'SECRET',{},None)
   return fetch(path,token,payload,method)
  with self.assertRaises(urllib.error.HTTPError) as raised:p.publish(fixtures(),SHA,'synthetic-token',failing,retain_immutable=True)
  self.assertEqual(p.safe_failure(raised.exception)['step'],'immutable-ref')
 def test_only_fixed_step_names_are_reported(self):
  error=urllib.error.HTTPError('https://api.github.com/',422,'SECRET',{},None);error.htkk_step='/tmp/private.xml'
  self.assertNotIn('step',p.safe_failure(error))
  self.assertEqual(p.mark_step(ValueError('x'),'not-a-step').__dict__.get('htkk_step'),None)
  inner=p.mark_step(ValueError('x'),'tree');p.mark_step(inner,'inputs');self.assertEqual(inner.htkk_step,'tree')
 def test_main_prints_the_step_and_nothing_private(self):
  import io,contextlib,os
  with tempfile.TemporaryDirectory() as temporary:
   env={'GITHUB_REPOSITORY':p.BUILDER,'COMMIT_SHA':SHA,'SOURCE_PUBLISH_TOKEN':'synthetic-token','RUNNER_TEMP':temporary,'GITHUB_RUN_ID':'1'}
   out=io.StringIO()
   with patch.dict(os.environ,env),contextlib.redirect_stdout(out),self.assertRaises(SystemExit):p.main()
  report=json.loads(out.getvalue().strip().splitlines()[-1])
  self.assertEqual(report['step'],'inputs');self.assertNotIn(temporary,out.getvalue());self.assertNotIn('synthetic-token',out.getvalue())

if __name__=='__main__':unittest.main()
