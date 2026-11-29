"""Synthetic offline parser/transport fixtures, never native execution evidence."""
import base64,copy,datetime,hashlib,importlib.util,json,pathlib,tempfile,unittest,urllib.error
from unittest.mock import patch
import xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('web_input',ROOT/'fetch-htkk-web-input.py');w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
spec=importlib.util.spec_from_file_location('native_parser_fixtures',ROOT/'test_gtgt_export_evidence.py');n=importlib.util.module_from_spec(spec);spec.loader.exec_module(n)
spec=importlib.util.spec_from_file_location('declaration_input_fixtures',ROOT/'declaration_test_support.py');dfx=importlib.util.module_from_spec(spec);spec.loader.exec_module(dfx)
# 01/NTNN KHBS: the reviewed files stay private, so this reader instance is pinned to synthetic in-memory files.
spec=importlib.util.spec_from_file_location('ntnn_khbs_input_fixtures',ROOT/'ntnn_khbs_test_support.py');ntnn_fx=importlib.util.module_from_spec(spec);spec.loader.exec_module(ntnn_fx);ntnn_fx.pin(w.ntnn)
TODAY=datetime.date(2026,10,25)
def web_fixture():
 root=ET.fromstring(n.parser_fixture());ns='{'+w.privacy.NS+'}';service=root.find('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinDVu')
 for child in service:child.text=w.SERVICE[child.tag[len(ns):]]
 root.find('.//'+ns+'ct21').text='0'
 for name in ('ngayLapTKhai','ngayKy'):root.find('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinTKhaiThue/'+ns+'TKhaiThue/'+ns+name).text='2026-10-25'
 return (w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode('utf-8')
def annex_tree(root,case):
 """Synthetic PLuc built from the trusted contract (no application fixture is copied)."""
 ns='{'+w.privacy.NS+'}';spec=w.annex12.CASES.get(case) or w.annex12.VARIANTS[case];pluc=root.find('./'+ns+'HSoKhaiThue/'+ns+'PLuc')
 if pluc is None:pluc=ET.SubElement(root.find('./'+ns+'HSoKhaiThue'),ns+'PLuc')
 for child in list(pluc):pluc.remove(child)
 pluc.text=None;annex=ET.SubElement(pluc,ns+'PLuc_01_2_GTGT')
 for plant in spec['plants']:
  group=ET.SubElement(annex,ns+'TenNhaMay',{'id':plant['id']})
  for name in ('sTT','ten_nhaMay','ma_nhaMay'):ET.SubElement(group,ns+name).text=plant['values'][name]
  for row in plant['rows']:
   location=ET.SubElement(group,ns+'DiaBanPhanBo',{'id':row['id']})
   for name in w.annex12.LOCATION_ORDER:ET.SubElement(location,ns+name).text=row['values'][name] or None
  for name in ('ct10_a','ct11_a','ct12_a'):ET.SubElement(group,ns+name).text=plant['totals'][name]
 ET.SubElement(annex,ns+'ct13').text=spec['ct13'];ET.SubElement(annex,ns+'ct14').text=spec['ct14']
 return root
def annex_fixture(case):
 root=ET.fromstring(web_fixture().decode().replace(w.COMMENT,''));ns='{'+w.privacy.NS+'}'
 for name in ('ngayLapTKhai','ngayKy'):root.find('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinTKhaiThue/'+ns+'TKhaiThue/'+ns+name).text=w.annex12.FIXED_DATE
 for name,value in w.CASE_MONEY[case].items():root.find('.//'+ns+name).text=value
 annex_tree(root,case);ET.register_namespace('',w.privacy.NS)
 return (w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode('utf-8')
def annex10_fixture(case):
 """Synthetic 01-10/GTGT web input built from the trusted contract (no application fixture is copied)."""
 root=ET.fromstring(web_fixture().decode().replace(w.COMMENT,''));ns='{'+w.privacy.NS+'}';spec=w.annex10.CASES[case]
 for name in ('ngayLapTKhai','ngayKy'):root.find('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinTKhaiThue/'+ns+'TKhaiThue/'+ns+name).text=w.annex10.FIXED_DATE
 for name,value in w.CASE_MONEY[case].items():root.find('.//'+ns+name).text=value
 pluc=root.find('./'+ns+'HSoKhaiThue/'+ns+'PLuc')
 if pluc is None:pluc=ET.SubElement(root.find('./'+ns+'HSoKhaiThue'),ns+'PLuc')
 for child in list(pluc):pluc.remove(child)
 pluc.text=None;annex=ET.SubElement(pluc,ns+'PL_NQ142_GTGT')
 for section,rows,leaves,totals,names in (('HH_DV_MuaVaoTrongKy',spec['purchases'],w.annex10.PURCHASE_LEAVES,spec['purchaseTotals'],('tongCongGiaTriHHDVMuaVao','tongCongThueGTGTHHDV')),('HH_DV_BanRaTrongKy',spec['sales'],w.annex10.SALE_LEAVES,spec['saleTotals'],('tongCongGiaTriHHDV','tongCongThueGTGTDuocGiam'))):
  node=ET.SubElement(annex,ns+section)
  for row_id,values in rows:
   row=ET.SubElement(node,ns+'BangKeTenHHDV',{'ID':row_id})
   for name,value in zip(leaves,values):ET.SubElement(row,ns+name).text=value
  for name,value in zip(names,totals):ET.SubElement(node,ns+name).text=value
 ET.SubElement(ET.SubElement(annex,ns+'ChenhLech'),ns+'ct9').text=spec['ct9']
 ET.register_namespace('',w.privacy.NS)
 return (w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode('utf-8')
def annex16_fixture(case):
 """Synthetic 01-6/GTGT (CSSX) web input built from the trusted contract (no application fixture is copied)."""
 root=ET.fromstring(web_fixture().decode().replace(w.COMMENT,''));ns='{'+w.privacy.NS+'}';spec=w.annex16.CASES[case]
 for name in ('ngayLapTKhai','ngayKy'):root.find('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinTKhaiThue/'+ns+'TKhaiThue/'+ns+name).text=w.annex16.FIXED_DATE
 for name,value in w.CASE_MONEY[case].items():root.find('.//'+ns+name).text=value
 pluc=root.find('./'+ns+'HSoKhaiThue/'+ns+'PLuc')
 if pluc is None:pluc=ET.SubElement(root.find('./'+ns+'HSoKhaiThue'),ns+'PLuc')
 for child in list(pluc):pluc.remove(child)
 pluc.text=None;annex=ET.SubElement(pluc,ns+spec.get('node','Pluc_01_6_GTGT_CSSX'))
 for name,value in zip(w.annex16.SECTION_HEAD,spec['head']):ET.SubElement(annex,ns+name).text=value
 for tag,rows,leaves in (('NoiDungBangPhanBo',spec['rows'],w.annex16.ROW_LEAVES),('cong_ct18',spec['provinces'],w.annex16.PROVINCE_LEAVES)):
  for row_id,values in rows:
   row=ET.SubElement(annex,ns+tag,{'id':row_id})
   for name,value in zip(leaves,values):ET.SubElement(row,ns+name).text=value or None
 ct19,ct23,ct20,ct24=spec['totals']
 total=ET.SubElement(annex,ns+'CongCacTinh');ET.SubElement(total,ns+'ct19').text=ct19;ET.SubElement(total,ns+'ct23').text=ct23
 head=ET.SubElement(annex,ns+'SoThuePhaiNop');ET.SubElement(head,ns+'ct20').text=ct20;ET.SubElement(head,ns+'ct24').text=ct24
 ET.register_namespace('',w.privacy.NS)
 return (w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode('utf-8')
def khbs_fixture(case):
 """Synthetic KHBS (bổ sung lần 1) web input built from the trusted contract (no application fixture is copied)."""
 root=ET.fromstring(web_fixture().decode().replace(w.COMMENT,''));ns='{'+w.privacy.NS+'}'
 head=root.find('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinTKhaiThue/'+ns+'TKhaiThue')
 for name in ('ngayLapTKhai','ngayKy'):head.find(ns+name).text=w.khbs.FIXED_DATE
 head.find(ns+'loaiTKhai').text='B';head.find(ns+'soLan').text=w.khbs.CASES[case]['soLan']
 for name,(_,expected) in (w.khbs.CASES[case]['period'] or {}).items():head.find(ns+'KyKKhaiThue/'+ns+name).text=expected
 for name,value in w.CASE_MONEY[case].items():root.find('.//'+ns+name).text=value
 pluc=root.find('./'+ns+'HSoKhaiThue/'+ns+'PLuc')
 if pluc is None:pluc=ET.SubElement(root.find('./'+ns+'HSoKhaiThue'),ns+'PLuc')
 for child in list(pluc):pluc.remove(child)
 pluc.text=None;nodes={}
 # Capture case: the exact two-plant 01-2 annex of its annex web case first, then the two KHBS fragments.
 if w.khbs.annex12_case(case):annex_tree(root,w.khbs.annex12_case(case));pluc=root.find('./'+ns+'HSoKhaiThue/'+ns+'PLuc')
 for path,attributes,text in w.khbs.CASES[case]['rows']:
  parent=nodes[path.rsplit('/',1)[0]] if '/' in path else pluc
  attrib={}
  for item in filter(None,attributes.split(';')):
   key,value=item.split('=',1);attrib['{'+w.khbs.XSI+'}nil' if key=='xsi:nil' else key]=value
  node=ET.SubElement(parent,ns+path.rsplit('/',1)[-1],attrib);node.text=text or None;nodes[path]=node
 ET.register_namespace('',w.privacy.NS);ET.register_namespace('xsi',w.khbs.XSI)
 return (w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode('utf-8')
def case_manifest(body,case,producer_sha='c'*64):
 """Exact manifest shape of the registered producer for one fixed case."""
 if w.declaration.is_case(case):return dfx.declaration_manifest(body,case,producer_sha)
 if w.refusal.is_case(case):
  value=manifest(body);value.update(format=w.CASES[case],caseId=case,producerSha256=producer_sha,htkkVersion=w.case_registry.htkk_version(case),**w.refusal.manifest_fields(case));return value
 value=manifest(body);value.update(format=w.CASES[case],caseId=case,producerSha256=producer_sha)
 if w.ntnn.is_case(case):
  c=w.ntnn.case(case);value.update(w.ntnn.manifest_fields(case),originalBytes=c['original'][0],originalXmlSha256=c['original'][1])
  if c['prior']:value.update(priorBytes=c['prior'][0],priorXmlSha256=c['prior'][1])
 if w.khbs.is_case(case):
  value.update(w.khbs.manifest_fields(case))
  if w.khbs.prior_case(case):prior=sale_fixture(w.khbs.prior_case(case));value.update(priorBytes=len(prior),priorXmlSha256=hashlib.sha256(prior).hexdigest())
 if w.annex10.is_case(case):
  value.update(exporter='lib/htkk-gtgt-annex10-xml.ts',producer=w.ANNEX10_PRODUCER,htkkVersion='5.8.2',nativeBaseSha256=w.ANNEX10_NATIVE_BASE,fullCompatibilityVerified=False,independentXsdPassed=True,nativeAnnexRoundTripVerified=False,expectedMainMoney=w.annex10.money(case),expectedAnnexLeaves=w.annex_manifest_leaves(ET.fromstring(body.decode())))
 if w.annex16.is_case(case):
  value.update(exporter=w.annex16_files(case)[0],producer=w.annex16_files(case)[1],htkkVersion='5.8.2',nativeBaseSha256=w.ANNEX10_NATIVE_BASE,fullCompatibilityVerified=False,independentXsdPassed=True,nativeAnnexRoundTripVerified=False,expectedMainMoney=w.annex16.money(case),expectedAnnexLeaves=w.annex_manifest_leaves(ET.fromstring(body.decode())))
 if w.annex12.is_case(case):
  compared,nodes=w.ANNEX_NATIVE_NODES[case]
  value.update(exporter='lib/htkk-gtgt-annex12-xml.ts',producer=w.ANNEX_PRODUCER,nativeAnnexReferenceSha256=w.ANNEX_NATIVE_REFERENCE,fullCompatibilityVerified=False,independentXsdPassed=True,nativeLeafComparisonPassed=compared,nativeNodesCompared=nodes,nativeAnnexRoundTripVerified=False,expectedAnnexLeaves=w.annex_manifest_leaves(ET.fromstring(body.decode().replace(w.COMMENT,''))))
 return value
def sale_fixture(case="01GTGT-sale10-M10-2026"):
 if w.declaration.is_case(case):return dfx.declaration_fixture(case)
 # An expected-refusal case: the exact app refusal record of its period (htkk_period_refusal_cases.expected_record).
 if w.refusal.is_case(case):return w.refusal.expected_record(case)
 if w.ntnn.is_case(case):return ntnn_fx.synthetic(w.ntnn,case,'web')
 if w.annex12.is_case(case):return annex_fixture(case)
 if w.annex10.is_case(case):return annex10_fixture(case)
 if w.annex16.is_case(case):return annex16_fixture(case)
 if w.khbs.is_case(case):return khbs_fixture(case)
 root=ET.fromstring(web_fixture().decode().replace(w.COMMENT,''));ns='{'+w.privacy.NS+'}'
 for name,value in w.CASE_MONEY[case].items():root.find('.//'+ns+name).text=value
 root.find('.//'+ns+'ct21').text=w.CASE_CHECKBOX[case]
 if case=='01GTGT-zero-Q4-2026':
  for name,(_,expected) in w.PERIOD_FIELDS.items():root.find('.//'+ns+name).text=expected
 return (w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode('utf-8')
def manifest(body):return {'format':'htkk-web-zero-input-v1','sourceRepository':w.REPO,'sourceCommit':'a'*40,'sourceVersion':'0.9.2','caseId':'01GTGT-zero-M10-2026','inputsSynthetic':True,'exporter':'lib/htkk-xml.ts','producerSha256':'c'*64,'xmlSha256':hashlib.sha256(body).hexdigest(),'bytes':len(body)}
def envelope(body,name):return {'type':'file','name':name,'path':name,'encoding':'base64','size':len(body),'content':base64.encodebytes(body).decode(),'sha':hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()}
def fake_fetch(body,metadata=None,info=None):
 calls=[];metadata=manifest(body) if metadata is None else metadata
 def fetch(path,token):
  calls.append((path,token))
  if path=='':return info if info is not None else {'private':True,'full_name':w.REPO}
  if path=='/git/ref/heads/'+w.BRANCH:return {'ref':'refs/heads/'+w.BRANCH,'object':{'type':'commit','sha':'b'*40}}
  if path=='/git/commits/'+'a'*40:return {'sha':'a'*40}
  if path=='/contents/manifest.json?ref='+'b'*40:return envelope(json.dumps(metadata,ensure_ascii=False).encode(),'manifest.json')
  if path=='/contents/01GTGT-web.xml?ref='+'b'*40:return envelope(body,'01GTGT-web.xml')
  raise AssertionError('Unexpected fixed API path')
 return fetch,calls
class PrivacyTests(unittest.TestCase):
 def test_round_half_and_manual_override_exact_cases_accept_only_known_amount_vectors(self):
  for case in ('01GTGT-sale10-half-M10-2026','01GTGT-sale10-manual-M10-2026','01GTGT-sale5-half-M10-2026','01GTGT-sale5-manual-M10-2026'):
   body=sale_fixture(case)
   self.assertTrue(w.validate_web_xml(body,TODAY,case)['privacyValuesVerified'])
   for name,value in w.CASE_MONEY[case].items():
    changed=body.replace(('<'+name+'>'+value+'</'+name+'>').encode(),('<'+name+'>'+str(int(value)+1)+'</'+name+'>').encode())
    with self.subTest(case=case,field=name),self.assertRaises(w.InputError):w.validate_web_xml(changed,TODAY,case)
 def test_new_amount_cases_cannot_be_relabelled_as_each_other(self):
  a='01GTGT-sale10-half-M10-2026';b='01GTGT-sale10-manual-M10-2026'
  for body,case in ((sale_fixture(a),b),(sale_fixture(b),a),(sale_fixture(a),'01GTGT-sale10-M10-2026')):
   with self.assertRaises(w.InputError):w.validate_web_xml(body,TODAY,case)

 def test_five_percent_cases_reject_ten_percent_relabelling_and_unexpected_amounts(self):
  for five,ten in (('01GTGT-sale5-half-M10-2026','01GTGT-sale10-half-M10-2026'),('01GTGT-sale5-manual-M10-2026','01GTGT-sale10-manual-M10-2026')):
   for source,target in ((five,ten),(ten,five)):
    with self.subTest(source=source,target=target),self.assertRaises(w.InputError):w.validate_web_xml(sale_fixture(source),TODAY,target)

 def test_noactivity_checkbox_exact_and_zero_money_cannot_be_relabelled(self):
  for case in ('01GTGT-noactivity-zero-M10-2026','01GTGT-noactivity-reset-sale10-M10-2026'):
   body=sale_fixture(case)
   self.assertTrue(w.validate_web_xml(body,TODAY,case)['privacyValuesVerified'])
   for changed,target in ((body,'01GTGT-zero-M10-2026'),(web_fixture(),case),(body.replace(b'<ct32>0</ct32>',b'<ct32>1</ct32>'),case)):
    with self.subTest(case=case,target=target),self.assertRaises(w.InputError):w.validate_web_xml(changed,TODAY,target)

 def test_remaining_checkbox_cases_require_exact_checkbox_and_credit_vector(self):
  for case in ('01GTGT-noactivity-cancel-sale10-M10-2026','01GTGT-noactivity-uncheck-sale10-M10-2026','01GTGT-noactivity-keep-credit-M10-2026'):
   body=sale_fixture(case);self.assertTrue(w.validate_web_xml(body,TODAY,case)['privacyValuesVerified'])
   root=ET.fromstring(body);ns='{'+w.privacy.NS+'}'
   root.find('.//'+ns+'ct21').text='0' if w.CASE_CHECKBOX[case]=='1' else '1'
   with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml((w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode(),TODAY,case)
  case='01GTGT-noactivity-keep-credit-M10-2026'
  for name in ('ct22','ct41','ct43','ct32'):
   root=ET.fromstring(sale_fixture(case));root.find('.//{'+w.privacy.NS+'}'+name).text='8'
   with self.subTest(field=name),self.assertRaises(w.InputError):w.validate_web_xml((w.PREAMBLE+ET.tostring(root,encoding='unicode')).encode(),TODAY,case)

 def test_quarter_requires_its_exact_period_and_cannot_accept_monthly_input(self):
  case='01GTGT-zero-Q4-2026';body=sale_fixture(case)
  self.assertTrue(w.validate_web_xml(body,TODAY,case)['privacyValuesVerified'])
  for content,target in ((web_fixture(),case),(body,'01GTGT-zero-M10-2026')):
   with self.assertRaises(w.InputError):w.validate_web_xml(content,TODAY,target)
  for name,(baseline,expected) in w.PERIOD_FIELDS.items():
   changed=body.replace(('<'+name+'>'+expected+'</'+name+'>').encode(),('<'+name+'>invalid</'+name+'>').encode())
   with self.subTest(field=name),self.assertRaises(w.InputError):w.validate_web_xml(changed,TODAY,case)

 def setUp(self):self.body=web_fixture()
 def reject(self,body,code):
  with self.assertRaises(w.InputError) as error:w.validate_web_xml(body,TODAY)
  self.assertEqual(error.exception.code,code)
 def test_exact_web_identity_comment_and_zero_case_accepted(self):
  result=w.validate_web_xml(self.body,TODAY);self.assertEqual(result,{'privacyValuesVerified':True,'serviceIdentity':'web-tool','nativeProvenance':False})
 def test_historical_case_is_repeatable_but_created_and_signing_dates_are_fixed(self):
  self.assertTrue(w.validate_web_xml(self.body,datetime.date(2027,10,25))['privacyValuesVerified'])
  for name in ('ngayLapTKhai','ngayKy'):
   old=('<'+name+'>2026-10-25</'+name+'>').encode()
   for date in ('2026-10-24','2026-10-26','2027-10-25'):
    self.reject(self.body.replace(old,('<'+name+'>'+date+'</'+name+'>').encode()),'XML_PRIVACY')
 def test_native_service_impersonation_and_modified_service_rejected(self):
  for name,value in (('maDVu','HTKK'),('ttinNhaCCapDVu','0'*32),('pbanDVu','0.9.3'),('tenDVu','PRIVATE')):
   before=w.SERVICE[name].encode();self.reject(self.body.replace(before,value.encode(),1),'XML_SERVICE')
 def test_other_comment_dtd_entity_pi_or_comment_position_rejected(self):
  pre=w.PREAMBLE.encode();self.assertTrue(self.body.startswith(pre))
  # The earlier draft disclaimer is now refused in its old place too, like any other comment.
  for body in (pre+w.COMMENT.encode()+b'\n'+self.body[len(pre):],pre+b'<!-- PRIVATE -->\n'+self.body[len(pre):],self.body+w.COMMENT.encode(),self.body+b'<!-- extra -->',self.body+b'<!DOCTYPE x>',self.body+b'<?secret raw?>',self.body+b'<!ENTITY x "secret">'):
   self.reject(body,'XML_DECLARATION')
 def test_unknown_attributes_private_taxpayer_and_extra_node_rejected(self):
  self.reject(self.body.replace(b'<HSoKhaiThue id="ID_1"',b'<HSoKhaiThue private="secret" id="ID_1"'),'XML_PRIVACY')
  self.reject(self.body.replace(b'NNT KIEM THU GIA LAP - KHONG NOP',b'PRIVATE CUSTOMER'),'XML_PRIVACY')
  self.reject(self.body.replace(b'</HSoKhaiThue>',b'<extra>PRIVATE</extra></HSoKhaiThue>'),'XML_PRIVACY')
 def test_unused_namespace_cannot_be_lost_during_in_memory_conversion(self):
  self.reject(self.body.replace(b'<HSoThueDTu ',b'<HSoThueDTu xmlns:secret="https://private.invalid/" '),'XML_PRIVACY')
 def test_nonzero_or_wrong_period_not_covered_by_service_adapter(self):
  self.reject(self.body.replace(b'<ct22>0</ct22>',b'<ct22>1</ct22>'),'XML_PRIVACY')
  self.reject(self.body.replace(b'2026-10-01',b'2026-10-02'),'XML_PRIVACY')
 def test_size_and_utf8_rejected(self):
  self.reject(b'x'*(w.MAX_XML+1),'XML_SIZE');self.reject(b'\xff','XML_ENCODING')
class SaleCaseTests(unittest.TestCase):
 def test_sale_case_exact_numbers_allowed_without_changing_original_bytes(self):
  body=sale_fixture();digest=hashlib.sha256(body).hexdigest()
  self.assertTrue(w.validate_web_xml(body,datetime.date(2027,10,25),'01GTGT-sale10-M10-2026')['privacyValuesVerified'])
  self.assertEqual(hashlib.sha256(body).hexdigest(),digest)
 def test_cases_cannot_be_mixed_or_arbitrary_amounts_inserted(self):
  for body,case in ((sale_fixture(),'01GTGT-zero-M10-2026'),(web_fixture(),'01GTGT-sale10-M10-2026'),(sale_fixture().replace(b'<ct40>100000</ct40>',b'<ct40>100001</ct40>'),'01GTGT-sale10-M10-2026'),(sale_fixture().replace(b'<ct42>0</ct42>',b'<ct42>1</ct42>'),'01GTGT-sale10-M10-2026')):
   with self.assertRaises(w.InputError):w.validate_web_xml(body,TODAY,case)
 def test_manifest_case_format_pair_and_requested_case_are_pinned(self):
  body=sale_fixture();metadata=manifest(body);metadata.update(caseId='01GTGT-sale10-M10-2026',format='htkk-web-sale10-input-v1')
  fetch,_=fake_fetch(body,metadata)
  self.assertEqual(w.download('synthetic-token',fetch,TODAY,expected_case='01GTGT-sale10-M10-2026')['01GTGT-web.xml'],body)
  with self.assertRaises(w.InputError):w.download('synthetic-token',fetch,TODAY,expected_case='01GTGT-zero-M10-2026')
  metadata['format']='htkk-web-zero-input-v1'
  with self.assertRaises(w.InputError):w.validate_manifest(json.dumps(metadata).encode())
class ReadAndStageTests(unittest.TestCase):
 def setUp(self):self.body=web_fixture()
 def test_private_download_pins_artifact_commit_checks_source_and_preserves_bytes(self):
  fetch,calls=fake_fetch(self.body);files=w.download('synthetic-token',fetch,TODAY)
  self.assertEqual(files['01GTGT-web.xml'],self.body);self.assertTrue(all(token=='synthetic-token' for _,token in calls));self.assertEqual(calls[0][0],'')
  self.assertTrue(all('?ref='+'b'*40 in path for path,_ in calls if '/contents/' in path));self.assertIn(('/git/commits/'+'a'*40,'synthetic-token'),calls)
  with tempfile.TemporaryDirectory() as temporary:
   destination=w.stage(files,temporary,TODAY);self.assertEqual(set(path.name for path in destination.iterdir()),set(w.NAMES));self.assertEqual((destination/'01GTGT-web.xml').read_bytes(),self.body);self.assertIn(b'<maDVu>CCKK</maDVu>',(destination/'01GTGT-web.xml').read_bytes());self.assertNotIn(b'<!--',(destination/'01GTGT-web.xml').read_bytes());self.assertEqual((destination/'manifest.json').read_bytes(),files['manifest.json'])
 def test_immutable_artifact_commit_does_not_follow_mutable_branch(self):
  fetch,calls=fake_fetch(self.body)
  def pinned(path,token):
   if path=='/git/commits/'+'b'*40:return {'sha':'b'*40}
   return fetch(path,token)
  self.assertEqual(w.download('synthetic-token',pinned,TODAY,artifact_commit='b'*40)['01GTGT-web.xml'],self.body)
  self.assertFalse(any('/git/ref/' in path for path,_ in calls))
  calls.clear()
  with self.assertRaises(w.InputError):w.download('synthetic-token',pinned,TODAY,artifact_commit='bad')
  self.assertEqual(calls,[])
 def test_expected_source_required_shape_before_network_and_matches_manifest(self):
  fetch,calls=fake_fetch(self.body)
  with self.assertRaises(w.InputError):w.download('synthetic-token',fetch,TODAY,expected_source='bad')
  self.assertEqual(calls,[])
  with self.assertRaises(w.InputError):w.download('synthetic-token',fetch,TODAY,expected_source='c'*40)
  self.assertFalse(any('/contents/01GTGT-web.xml' in path for path,_ in calls))
  self.assertEqual(w.download('synthetic-token',fetch,TODAY,expected_source='a'*40)['01GTGT-web.xml'],self.body)
 def test_public_or_wrong_repo_stops_before_reading_files(self):
  for info in ({'private':False,'full_name':w.REPO},{'private':True,'full_name':'other/repo'}):
   fetch,calls=fake_fetch(self.body,info=info)
   with self.assertRaises(w.InputError) as error:w.download('synthetic-token',fetch,TODAY)
   self.assertEqual(error.exception.code,'PRIVATE_REPO');self.assertEqual(len(calls),1)
 def test_manifest_extra_wrong_typed_false_or_invalid_hash_rejected(self):
  for key,value in (('extra','PRIVATE'),('inputsSynthetic',1),('inputsSynthetic',False),('sourceRepository','other/repo'),('sourceCommit','$(bad)'),('producerSha256','a'*63),('bytes',True),('sourceVersion','0.9.3')):
   metadata=manifest(self.body);metadata[key]=value;fetch,calls=fake_fetch(self.body,metadata)
   with self.subTest(key=key,value=value),self.assertRaises(w.InputError) as error:w.download('synthetic-token',fetch,TODAY)
   self.assertEqual(error.exception.code,'MANIFEST')
 def test_manifest_duplicate_keys_rejected(self):
  body=json.dumps(manifest(self.body)).replace('"inputsSynthetic": true','"inputsSynthetic": false,"inputsSynthetic": true').encode()
  with self.assertRaises(w.InputError):w.validate_manifest(body)
 def test_xml_hash_mismatch_rejected(self):
  metadata=manifest(self.body);metadata['xmlSha256']='d'*64;fetch,calls=fake_fetch(self.body,metadata)
  with self.assertRaises(w.InputError) as error:w.download('synthetic-token',fetch,TODAY)
  self.assertEqual(error.exception.code,'HASH')
 def test_unknown_source_commit_rejected(self):
  fetch,calls=fake_fetch(self.body)
  def wrong(path,token):return {'sha':'d'*40} if path.startswith('/git/commits/') else fetch(path,token)
  with self.assertRaises(w.InputError) as error:w.download('synthetic-token',wrong,TODAY)
  self.assertEqual(error.exception.code,'SOURCE_COMMIT')
 def test_bad_content_encoding_blob_hash_file_type_size_and_base64_rejected(self):
  for key,value in (('type','symlink'),('encoding','none'),('sha','d'*40),('size',True),('size',w.MAX_XML+1),('content','not!base64'),('name','wrong.xml'),('path','../01GTGT-web.xml')):
   data=envelope(self.body,'01GTGT-web.xml');data[key]=value
   with self.subTest(key=key),self.assertRaises(w.InputError):w.content_file(data,'01GTGT-web.xml',w.MAX_XML)
 def test_missing_token_no_call_auth_error_no_retry(self):
  fetch,calls=fake_fetch(self.body)
  with self.assertRaises(w.InputError):w.download('',fetch,TODAY)
  self.assertFalse(calls)
  def denied(path,token):calls.append(path);raise urllib.error.HTTPError('https://api.github.com/',403,'SECRET REMOTE MESSAGE',{},None)
  with self.assertRaises(urllib.error.HTTPError) as error:w.download('synthetic-token',denied,TODAY)
  self.assertEqual(len(calls),1);self.assertEqual(w.safe_failure(error.exception)['code'],'AUTH');self.assertNotIn('SECRET',json.dumps(w.safe_failure(error.exception)))
 def test_staging_existing_directory_untouched_and_partial_error_cleaned(self):
  fetch,_=fake_fetch(self.body);files=w.download('synthetic-token',fetch,TODAY)
  with tempfile.TemporaryDirectory() as temporary:
   destination=pathlib.Path(temporary)/'htkk-web-reference-input';destination.mkdir();(destination/'existing').write_text('keep')
   with self.assertRaises(w.InputError):w.stage(files,temporary,TODAY)
   self.assertEqual((destination/'existing').read_text(),'keep')
  with tempfile.TemporaryDirectory() as temporary:
   original=pathlib.Path.open
   def fail_manifest(path,*args,**kwargs):
    if path.name=='manifest.json':raise OSError('PRIVATE PATH')
    return original(path,*args,**kwargs)
   with patch.object(pathlib.Path,'open',fail_manifest),self.assertRaises(OSError):w.stage(files,temporary,TODAY)
   self.assertEqual(list(pathlib.Path(temporary).iterdir()),[])
 def test_api_get_fixed_origin_bearer_and_no_redirect_handler(self):
  seen={}
  class Response:
   status=200
   def __enter__(self):return self
   def __exit__(self,*args):pass
   def read(self,size):seen['bound']=size;return b'{"private":true}'
  class Opener:
   def open(self,request,timeout):seen['request']=request;seen['timeout']=timeout;return Response()
  def build(*handlers):seen['handlers']=handlers;return Opener()
  with patch.object(w.urllib.request,'build_opener',side_effect=build):self.assertEqual(w.api('','synthetic-token'),{'private':True})
  request=seen['request'];self.assertEqual(request.full_url,'https://api.github.com/repos/'+w.REPO);self.assertEqual(request.get_method(),'GET');self.assertIsNone(request.data);self.assertEqual(request.get_header('Authorization'),'Bearer synthetic-token');self.assertEqual(seen['bound'],w.MAX_API+1)
  self.assertIsNone(seen['handlers'][0].redirect_request(None,None,302,'',{},'https://other.invalid/'))
 def test_api_oversize_and_raw_failure_sanitized(self):
  class Response:
   status=200
   def __enter__(self):return self
   def __exit__(self,*args):pass
   def read(self,size):return b'x'*size
  class Opener:
   def open(self,*args,**kwargs):return Response()
  with patch.object(w.urllib.request,'build_opener',return_value=Opener()),self.assertRaises(w.InputError) as error:w.api('','synthetic-token')
  self.assertEqual(error.exception.code,'API_SIZE')
  self.assertNotIn('PRIVATE',json.dumps(w.safe_failure(ValueError('PRIVATE XML PATH TOKEN'))))
if __name__=='__main__':unittest.main()

class NativeImportProducerCaseTests(unittest.TestCase):
 def test_import_export_case_has_its_own_exact_manifest_and_fixed_sale_vector(self):
  case='01GTGT-native-import-sale10-M10-2026';body=sale_fixture(case)
  self.assertEqual(w.CASE_MONEY[case],w.SALE10);self.assertEqual(w.CASE_CHECKBOX[case],'0')
  self.assertTrue(w.validate_web_xml(body,TODAY,case)['privacyValuesVerified'])
  metadata=manifest(body);metadata.update(caseId=case,format='htkk-web-native-import-sale10-input-v1')
  self.assertEqual(w.validate_manifest(json.dumps(metadata).encode())['caseId'],case)
  metadata['format']='htkk-web-sale10-input-v1'
  with self.assertRaises(w.InputError):w.validate_manifest(json.dumps(metadata).encode())
  for name,value in w.SALE10.items():
   changed=body.replace(('<'+name+'>'+value+'</'+name+'>').encode(),('<'+name+'>7</'+name+'>').encode())
   with self.subTest(field=name),self.assertRaises(w.InputError):w.validate_web_xml(changed,TODAY,case)

CASE='01GTGT-zero-M10-2026'
def case_context(body,**changes):
 c=w.case_registry.policy(CASE);a=w.case_registry.ADAPTERS[c['adapterId']];m=manifest(body)
 value={'format':'htkk-case-context-v1','sourceCommit':'a'*40,'requestId':'4242','caseId':CASE,'adapterId':c['adapterId'],'unit':c['unit'],'profilePolicy':a['profilePolicy'],'producerSha256':m['producerSha256'],'xmlSha256':m['xmlSha256'],'planSha256':'d'*64}
 value.update(changes);return value
def context_bytes(value):return (json.dumps(value,sort_keys=True,separators=(',',':'))+'\n').encode()
class CaseContextTests(unittest.TestCase):
 """The probe binds a pinned artifact commit to the release that dispatched it (case-context.json)."""
 def setUp(self):self.body=web_fixture();self.manifest=manifest(self.body);self.expected=w.expected_context('4242','d'*64)
 def code(self,call):
  with self.assertRaises(w.InputError) as raised:call()
  return raised.exception.code
 def verify(self,value,expected=None):return w.verify_case_context(context_bytes(value),self.manifest,CASE,'a'*40,expected or self.expected)
 def test_expected_context_from_inputs(self):
  self.assertEqual(w.expected_context('4242','d'*64),{'requestId':'4242','planSha256':'d'*64})
  self.assertEqual(w.expected_context('4242','none'),{'requestId':'4242','planSha256':None})
  for request,plan in ((None,'d'*64),('','d'*64),('0','d'*64),('42a','d'*64),('4242',None),('4242',''),('4242','D'*64),('4242','d'*63)):
   with self.subTest(request=request,plan=plan):self.assertEqual(self.code(lambda:w.expected_context(request,plan)),'CONTEXT_MISSING')
 def test_matching_context_passes(self):
  self.assertEqual(self.verify(case_context(self.body))['requestId'],'4242')
  self.assertIsNone(self.verify(case_context(self.body,planSha256=None),w.expected_context('4242','none'))['planSha256'])
 def test_each_field_mismatch_has_its_own_code(self):
  other=w.case_registry.CASES['01GTGT-sale10-M10-2026']
  cases=[('CONTEXT_SHAPE',case_context(self.body,format='htkk-case-context-v2')),
   ('CONTEXT_REQUEST',case_context(self.body,requestId='4243')),('CONTEXT_REQUEST',case_context(self.body,requestId=4242)),
   ('CONTEXT_CASE',case_context(self.body,caseId='01GTGT-sale10-M10-2026')),
   ('CONTEXT_ADAPTER',case_context(self.body,adapterId='other-adapter')),('CONTEXT_ADAPTER',case_context(self.body,unit={'annexes':['x']})),('CONTEXT_ADAPTER',case_context(self.body,profilePolicy='other')),
   ('CONTEXT_SOURCE',case_context(self.body,sourceCommit='b'*40)),
   ('CONTEXT_PRODUCER',case_context(self.body,producerSha256='e'*64)),
   ('CONTEXT_XML',case_context(self.body,xmlSha256='e'*64)),
   ('CONTEXT_PLAN',case_context(self.body,planSha256='e'*64)),('CONTEXT_PLAN',case_context(self.body,planSha256=None))]
  extra=case_context(self.body);extra['note']='x';cases.append(('CONTEXT_SHAPE',extra))
  missing=case_context(self.body);del missing['planSha256'];cases.append(('CONTEXT_SHAPE',missing))
  for code,value in cases:
   with self.subTest(code=code,value=value):self.assertEqual(self.code(lambda:self.verify(value)),code)
  # A plan the dispatcher says is absent ('none') must be absent in the context too.
  self.assertEqual(self.code(lambda:self.verify(case_context(self.body),w.expected_context('4242','none'))),'CONTEXT_PLAN')
  for body in (b'',b'not json',b'[]',b'{'+b' '*w.MAX_CONTEXT+b'}'):
   with self.subTest(body=body[:10]):self.assertEqual(self.code(lambda:w.verify_case_context(body,self.manifest,CASE,'a'*40,self.expected)),'CONTEXT_SHAPE')
 def test_failure_report_is_the_code_only(self):
  error=self.code(lambda:self.verify(case_context(self.body,requestId='999999')))
  try:self.verify(case_context(self.body,requestId='999999'))
  except w.InputError as raised:report=json.dumps(w.safe_failure(raised))
  self.assertEqual(error,'CONTEXT_REQUEST');self.assertIn('CONTEXT_REQUEST',report);self.assertNotIn('999999',report);self.assertNotIn('4242',report)
 def pinned(self,context=None,missing=False):
  fetch,calls=fake_fetch(self.body)
  def pinned(path,token):
   if path=='/git/commits/'+'b'*40:return {'sha':'b'*40}
   if path=='/contents/case-context.json?ref='+'b'*40:
    calls.append((path,token))
    if missing:raise urllib.error.HTTPError('https://api.github.com/',404,'PRIVATE',{},None)
    return envelope(context_bytes(context or case_context(self.body)),'case-context.json')
   return fetch(path,token)
  return pinned,calls
 def test_download_checks_the_context_of_the_pinned_commit_and_does_not_stage_it(self):
  fetch,calls=self.pinned()
  files=w.download('synthetic-token',fetch,TODAY,expected_source='a'*40,expected_case=CASE,artifact_commit='b'*40,context=self.expected)
  self.assertEqual(set(files),set(w.names(CASE)));self.assertIn(('/contents/case-context.json?ref='+'b'*40,'synthetic-token'),calls)
  fetch,_=self.pinned(case_context(self.body,requestId='1'))
  self.assertEqual(self.code(lambda:w.download('synthetic-token',fetch,TODAY,expected_source='a'*40,expected_case=CASE,artifact_commit='b'*40,context=self.expected)),'CONTEXT_REQUEST')
  fetch,_=self.pinned(missing=True)
  self.assertEqual(self.code(lambda:w.download('synthetic-token',fetch,TODAY,expected_source='a'*40,expected_case=CASE,artifact_commit='b'*40,context=self.expected)),'CONTEXT_MISSING')
  # Without the pin, source and case the context cannot be bound: refused before any request.
  for kwargs in ({'expected_source':'a'*40,'expected_case':CASE},{'expected_case':CASE,'artifact_commit':'b'*40},{'expected_source':'a'*40,'artifact_commit':'b'*40}):
   fetch,calls=self.pinned()
   with self.subTest(kwargs=kwargs):self.assertEqual(self.code(lambda:w.download('synthetic-token',fetch,TODAY,context=self.expected,**kwargs)),'CONTEXT_MISSING');self.assertEqual(calls,[])
 def test_main_requires_the_release_context_for_a_pinned_case(self):
  import contextlib,io,os
  env={'GITHUB_REPOSITORY':w.BUILDER,'SOURCE_READ_TOKEN':'synthetic-token','EXPECTED_WEB_SOURCE_SHA':'a'*40,'EXPECTED_WEB_CASE_ID':CASE,'WEB_ARTIFACT_COMMIT':'b'*40,'RUNNER_TEMP':'/nonexistent'}
  for extra in ({},{'EXPECTED_WEB_REQUEST_ID':'4242'},{'EXPECTED_WEB_PLAN_SHA256':'d'*64},{'EXPECTED_WEB_REQUEST_ID':'','EXPECTED_WEB_PLAN_SHA256':''}):
   out=io.StringIO()
   with self.subTest(extra=extra),patch.dict(os.environ,{**env,**extra},clear=True),patch.object(w,'api',side_effect=AssertionError('no network')),contextlib.redirect_stdout(out),self.assertRaises(SystemExit):w.main()
   self.assertEqual(json.loads(out.getvalue())['code'],'CONTEXT_MISSING');self.assertNotIn('synthetic-token',out.getvalue())
  # Both present: the context is passed on to the download of the pinned commit.
  seen={}
  def download(token,**kwargs):seen.update(kwargs);raise w.InputError('CONTEXT_REQUEST')
  out=io.StringIO()
  with patch.dict(os.environ,{**env,'EXPECTED_WEB_REQUEST_ID':'4242','EXPECTED_WEB_PLAN_SHA256':'none'},clear=True),patch.object(w,'download',download),contextlib.redirect_stdout(out),self.assertRaises(SystemExit):w.main()
  self.assertEqual(seen['context'],{'requestId':'4242','planSha256':None});self.assertEqual(json.loads(out.getvalue())['code'],'CONTEXT_REQUEST')
  # The manual branch mode (no artifact commit, no dispatcher) is unchanged: no context is required.
  seen.clear();manual={k:v for k,v in env.items() if k!='WEB_ARTIFACT_COMMIT'}
  with patch.dict(os.environ,manual,clear=True),patch.object(w,'download',download),contextlib.redirect_stdout(io.StringIO()),self.assertRaises(SystemExit):w.main()
  self.assertIsNone(seen['context'])
