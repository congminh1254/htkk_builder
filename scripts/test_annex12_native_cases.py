"""Offline contracts for the two 01-2/GTGT web->HTKK cases and the nonzero export probe.

Every XML here is synthetic and built from the trusted contracts; none is a
captured original export, and passing these tests is never native evidence.
"""
import base64,copy,datetime,hashlib,importlib.util,json,pathlib,re,tempfile,unittest,urllib.error
import xml.etree.ElementTree as ET
from unittest.mock import patch
ROOT=pathlib.Path(__file__).parent
def load(name,file):
 spec=importlib.util.spec_from_file_location(name,ROOT/file);value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value);return value
cases=load('annex_cases_registry','htkk_native_cases.py')
contract=load('annex_cases_contract','htkk_annex12_web_cases.py')
web=load('annex_cases_web_fixture','test_htkk_web_input.py');w=web.w
native_fixture=load('annex_cases_native_fixture','test_htkk_web_native_output.py');n=native_fixture.n
publisher=load('annex_cases_input_publisher','publish-htkk-web-inputs.py')
dispatch=load('annex_cases_dispatch','dispatch-native-cases.py')
batch=load('annex_cases_batch','native_batch.py')
pages=load('annex_cases_pages','validate-pages.py')
nonzero=load('annex_cases_nonzero','publish-htkk-annex12-nonzero-export.py')
zero_export=load('annex_cases_zero_export_fixture','test_annex12_fixed_export.py')
ZERO=contract.ZERO_CASE;TWO=contract.TWO_PLANTS_CASE;ANNEX=(ZERO,TWO)
TODAY=datetime.date(2026,10,27);NS='{'+contract.NS+'}'
def edited(body,edit,preamble=True):
 text=body.decode('utf-8');root=ET.fromstring(text.replace(w.COMMENT,''));edit(root);ET.register_namespace('',contract.NS)
 return ((w.PREAMBLE if preamble else '')+ET.tostring(root,encoding='unicode')).encode('utf-8')

class RegistryContract(unittest.TestCase):
 def test_two_candidate_cases_use_the_annex_product_producer_and_own_status_contexts(self):
  self.assertEqual(cases.ANNEX12_CASES,ANNEX);self.assertEqual(tuple(c for c in cases.CANDIDATE_CASES if c not in cases.DECLARATION_CASES and c not in cases.ANNEX10_CASES and c not in cases.ANNEX16_CASES and c not in cases.KHBS_CASES and c not in cases.NTNN_KHBS_CASES),ANNEX)
  self.assertEqual(len(cases.GATE_CASES),13);self.assertTrue(set(cases.GATE_CASES).isdisjoint(ANNEX))
  for case,producer_case in ((ZERO,'annex12-zero'),(TWO,'annex12-two-plants')):
   c=cases.CASES[case];a=cases.ADAPTERS[c['adapterId']]
   self.assertEqual(c['producerCase'],producer_case);self.assertIs(c['releaseGate'],False)
   self.assertEqual(a['producer'],'scripts/generate-htkk-web-annex12-reference.mjs');self.assertEqual(a['driver'],'gtgt-web-import-inspect');self.assertEqual(a['privacyValidator'],'gtgt-annex12-v1')
   self.assertEqual(c['statusContext'],'htkk-native/'+producer_case);self.assertEqual(dispatch.CONTEXTS[case],c['statusContext'])
   self.assertEqual(c['unit']['annexes'],['01-2/GTGT']);self.assertEqual(c['format'],'htkk-web-'+producer_case+'-input-v1')
  for key in ('stagingDirectory','inputBranch','outputBranch','statusContext'):self.assertEqual(len({c[key] for c in cases.CASES.values()}),len(cases.CASES))
 def test_registry_rejects_untrusted_adapter_producer_or_annex_scope(self):
  raw=json.loads((ROOT/'htkk-native-cases.json').read_text())
  for mutate in (lambda r:r['adapters'][1].update(producer='scripts/other.mjs'),lambda r:r['adapters'][1].update(privacyValidator='gtgt-v1'),lambda r:r['cases'][14]['unit'].update(annexes=[]),lambda r:r['cases'][0]['unit'].update(annexes=['01-2/GTGT']),lambda r:r['cases'][14].update(releaseGate='no'),lambda r:r['cases'][14].pop('releaseGate')):
   value=copy.deepcopy(raw);mutate(value)
   with self.subTest(),tempfile.TemporaryDirectory() as directory,self.assertRaises((ValueError,KeyError)):
    folder=pathlib.Path(directory);(folder/'htkk-native-cases.json').write_text(json.dumps(value));target=folder/'htkk_native_cases.py';target.write_text((ROOT/'htkk_native_cases.py').read_text())
    for name in ('htkk_oracle.py','htkk_case_geography.py','htkk_period_refusal_cases.py','generate-htkk-oracle-baselines.py','htkk-oracle-baselines.json'):(folder/name).write_bytes((ROOT/name).read_bytes())
    spec=importlib.util.spec_from_file_location('mutated_registry',target);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 def plan(self,ids):
  rows=[]
  for case in ids:
   c=cases.CASES[case];a=cases.ADAPTERS[c['adapterId']];rows.append({'caseId':case,'adapterId':c['adapterId'],'producerCase':c['producerCase'],'unit':c['unit'],'producer':a['producer'],'profilePolicy':a['profilePolicy'],'coverageGranted':False,'descriptorFingerprint':'a'*64})
  return {'format':'htkk-case-plan-v1','htkkVersion':'5.8.1','nativeQualified':False,'filingEnabled':False,'nativeCases':rows}
 def test_source_plan_is_the_legacy_gate_set_or_every_case_never_a_partial_set(self):
  self.assertTrue(cases.validate_plan(self.plan(cases.GATE_CASES)));self.assertTrue(cases.validate_plan(self.plan(cases.CASES)))
  for ids in ((*cases.GATE_CASES,ZERO),cases.GATE_CASES[1:],ANNEX):
   with self.subTest(ids=len(ids)),self.assertRaises(ValueError):cases.validate_plan(self.plan(ids))
  bad=self.plan(cases.CASES);bad['nativeCases'][-1]['producer']='scripts/generate-htkk-web-reference.mjs'
  with self.assertRaises(ValueError):cases.validate_plan(bad)
 def test_workflow_choices_powershell_formats_and_build_cleanup_cover_new_cases(self):
  workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text();formats=(ROOT/'HtkkNativeCaseFormats.ps1').read_text();build=(ROOT.parent/'.github/workflows/build.yml').read_text()
  options=re.search(r'web_case_id:\n.*?options: \[([^\]]+)\]',workflow,re.S).group(1)
  self.assertEqual([x.strip() for x in options.split(',')],list(cases.CASES))
  for case in ANNEX:
   self.assertIn("'"+case+"'='"+cases.CASES[case]['format']+"'",formats);self.assertIn('"$RUNNER_TEMP/'+cases.CASES[case]['stagingDirectory']+'"',build)

class CohortContract(unittest.TestCase):
 def test_dispatch_includes_candidates_with_immutable_inputs_but_cohort_and_pages_do_not_wait_for_them(self):
  publication={'format':'htkk-web-input-publication-v2','sourceCommit':'a'*40,'requestId':'4242','planSha256':'f'*64,'cases':[{'caseId':case,'artifactCommit':hashlib.sha1(case.encode()).hexdigest()} for case in dispatch.CASES]}
  calls=[];dispatch.dispatch(dispatch.publication(json.dumps(publication,separators=(',',':')).encode(),'a'*40),'actions','status',lambda *args:calls.append(args))
  sent=[args[2]['inputs'] for args in calls if args[0].endswith('/dispatches')]
  for case in ANNEX:
   inputs=next(item for item in sent if item['web_case_id']==case)
   self.assertEqual(inputs['gui_automation'],'gtgt-web-import-inspect');self.assertEqual(inputs['web_artifact_commit'],hashlib.sha1(case.encode()).hexdigest())
  self.assertEqual(pages.CONTEXTS,tuple(cases.CASES[c]['statusContext'] for c in cases.GATE_CASES))
  import test_caseflow_batch as cohort
  f=cohort.fixture();statuses=f['statuses']+[{'context':cases.CASES[c]['statusContext'],'state':'failure','description':'failed input:'+f['publication']['cases'][-1]['artifactCommit'],'target_url':'https://github.com/x'} for c in ANNEX]
  proof=cohort.batch.discover(f['publication'],cohort.BUILDER,statuses,f['get'],retry=lambda *args:self.fail('Candidate failures never retry or block the cohort'))
  self.assertEqual([item['caseId'] for item in proof['cases']],list(cases.GATE_CASES))

class InputPrivacyContract(unittest.TestCase):
 def test_exact_case_inputs_and_manifest_leaves_are_accepted_without_changing_bytes(self):
  for case in ANNEX:
   body=web.annex_fixture(case);raw=bytes(body);manifest=web.case_manifest(body,case)
   checked=w.validate_web_xml(body,case_id=case,manifest=w.validate_manifest(json.dumps(manifest,ensure_ascii=False).encode()))
   self.assertEqual(body,raw);self.assertEqual(checked['annexTaxLeafCount'],contract.tax_leaves(case))
   self.assertEqual(sum(1 for node in ET.fromstring(body.decode().replace(w.COMMENT,'')).iter() if len(node)==0),contract.total_leaves(case))
  self.assertEqual((contract.tax_leaves(ZERO),contract.tax_leaves(TWO)),(108,159))
 def test_relabelled_or_changed_annex_amounts_rows_ids_dates_and_strings_are_rejected(self):
  zero=web.annex_fixture(ZERO);two=web.annex_fixture(TWO)
  def first(tag):return lambda root:root.findall('.//'+NS+tag)[0]
  mutations=[
   (zero,TWO,None),(two,ZERO,None),(web.web_fixture(),ZERO,None),(zero,'01GTGT-zero-M10-2026',None),
   (two,TWO,lambda r:setattr(r.findall('.//'+NS+'ct12')[1],'text','6')),
   (two,TWO,lambda r:setattr(r.findall('.//'+NS+'ct10_a')[0],'text','8')),
   (two,TWO,lambda r:setattr(r.findall('.//'+NS+'ct11')[0],'text','33.34')),
   (two,TWO,lambda r:setattr(r.find('.//'+NS+'ct13'),'text','11')),
   (two,TWO,lambda r:r.findall('.//'+NS+'TenNhaMay')[1].set('id','ID_3')),
   (two,TWO,lambda r:r.findall('.//'+NS+'DiaBanPhanBo')[4].set('id','ID_9')),
   (two,TWO,lambda r:r.findall('.//'+NS+'TenNhaMay')[1].remove(r.findall('.//'+NS+'DiaBanPhanBo')[4])),
   (zero,ZERO,lambda r:setattr(r.find('.//'+NS+'ten_nhaMay'),'text','CONG TY THAT')),
   (zero,ZERO,lambda r:setattr(r.find('.//'+NS+'ma_nhaMay'),'text','0101234567')),
   (zero,ZERO,lambda r:setattr(r.find('.//'+NS+'ct05'),'text','NGUOI THAT')),
   (zero,ZERO,lambda r:setattr(r.find('.//'+NS+'ngayKy'),'text','2026-10-25')),
   (zero,ZERO,lambda r:setattr(r.find('.//'+NS+'ct40'),'text','1')),
   (zero,ZERO,lambda r:r.find('.//'+NS+'TenNhaMay').set('extra','x')),
  ]
  for body,case,mutate in mutations:
   candidate=edited(body,mutate) if mutate else body
   with self.subTest(case=case,mutated=mutate is not None),self.assertRaises(w.InputError):w.validate_web_xml(candidate,case_id=case)
 def test_manifest_shape_counters_and_recomputed_leaves_are_exact(self):
  body=web.annex_fixture(TWO);good=web.case_manifest(body,TWO)
  for key,value in (('nativeNodesCompared',131),('nativeLeafComparisonPassed',True),('exporter','lib/htkk-xml.ts'),('producer','scripts/x.mjs'),('fullCompatibilityVerified',True),('expectedAnnexLeaves','x'),('extra',1)):
   bad={**good,key:value}
   with self.subTest(key=key),self.assertRaises(w.InputError):
    manifest=w.validate_manifest(json.dumps(bad).encode());w.validate_web_xml(body,case_id=TWO,manifest=manifest)
  bad=copy.deepcopy(good);bad['expectedAnnexLeaves'][3][1]='OTHER'
  with self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=TWO,manifest=w.validate_manifest(json.dumps(bad).encode()))
  zero=web.case_manifest(web.annex_fixture(ZERO),ZERO)
  with self.assertRaises(w.InputError):w.validate_manifest(json.dumps({**zero,'caseId':TWO,'format':cases.CASES[TWO]['format']}).encode())
 def test_each_producer_is_hash_bound_separately_before_writes(self):
  self.assertEqual(publisher.CASE_PRODUCERS[ZERO],'scripts/generate-htkk-web-annex12-reference.mjs');self.assertEqual(publisher.CASE_PRODUCERS['01GTGT-zero-M10-2026'],publisher.PRODUCER)
  import test_htkk_web_input_publisher as fixtures
  # The 01/NTNN KHBS inputs are synthetic files pinned into each reader instance (ntnn_khbs_test_support.py).
  fixtures.f.ntnn_fx.pin(publisher.reader.ntnn)
  inputs=fixtures.fixtures();index=list(cases.CASES).index(ZERO);item=inputs[index];metadata=dict(item[3]);metadata['producerSha256']=hashlib.sha256(fixtures.PRODUCER).hexdigest()
  files=dict(item[2]);files['manifest.json']=(json.dumps(metadata,ensure_ascii=False)+'\n').encode();inputs[index]=(item[0],item[1],files,metadata)
  fetch,calls,_=fixtures.fake_api()
  with self.assertRaises(publisher.PublicationError):publisher.publish(inputs,fixtures.SHA,'synthetic-token',fetch)
  self.assertFalse(any(path in ('/git/blobs','/git/refs') for path,_,_,_ in calls))

class NativeOutputContract(unittest.TestCase):
 def test_reexports_require_exact_case_annex_and_fixed_signing_date(self):
  for case in ANNEX:
   web_body,native,_,_=native_fixture.fixture(case)
   self.assertTrue(n.validate_native(native,case,native_fixture.TODAY)['privacyValuesVerified'])
   self.assertEqual(n.compare_tax(web_body,native,case)['checkedTaxLeafCount'],contract.tax_leaves(case))
   with self.assertRaises(n.OutputError):n.compare_tax(web_body,native)
   with self.assertRaises(n.OutputError):n.validate_native(native_fixture.changed(native,'ngayKy','2026-10-25'),case,native_fixture.TODAY)
  zero=native_fixture.fixture(ZERO)[1];two=native_fixture.fixture(TWO)[1]
  with self.assertRaises(n.OutputError):n.validate_native(zero,TWO,native_fixture.TODAY)
  with self.assertRaises(n.OutputError):n.validate_native(two,ZERO,native_fixture.TODAY)
  # The UI baseline of both cases is the proven one-plant zero annex.
  # Two-plant baseline: proven zero annex with the sale10 main vector (Header!B66).
  self.assertTrue(n.validate_native(native_fixture.two_plant_baseline(),TWO,native_fixture.TODAY,initial=True,aligned=True)['privacyValuesVerified'])
  with self.assertRaises(n.OutputError):n.validate_native(zero,TWO,native_fixture.TODAY,initial=True,aligned=True)
  with self.assertRaises(n.OutputError):n.validate_native(two,TWO,native_fixture.TODAY,initial=True,aligned=True)
 def test_only_the_two_plant_case_may_differ_from_its_baseline(self):
  self.assertEqual([case for case in cases.CASES if not n.baseline_matches_input(case)],[TWO,*cases.ANNEX10_CASES,*cases.ANNEX16_CASES])
  probe=(ROOT/'probe-htkk-windows.ps1').read_text()
  # The 01-10 baseline is the zero main declaration without the annex (HTKK refuses an attached empty 01-10).
  self.assertIn("(-not $gui.roundtripXmlExactMatched -and $gui.webCaseId -cne '"+TWO+"' -and $gui.webCaseId -cne '"+cases.ANNEX10_CASES[0]+"'"+''.join(" -and $gui.webCaseId -cne '"+c+"'" for c in cases.ANNEX16_CASES)+")",probe)
  self.assertIn("webTaxCheckedLeafCount=[int]$gui.webTaxLeafCount;",probe)
  self.assertIn("$gui.webTaxLeafCount -ne $(if($gui.webCaseId -ceq '"+cases.ANNEX10_CASES[0]+"'){88}elseif($gui.webCaseId -cin @("+','.join("'"+c+"'" for c in cases.ANNEX16_CASES)+")){131}elseif($gui.webCaseId -ceq '"+TWO+"'){159}elseif($gui.webCaseId -ceq '"+ZERO+"'){108}else{70})",probe)
  for line in probe.splitlines():
   if '$gui.webCaseId -cnotin @(' in line:
    for case in ANNEX:self.assertIn("'"+case+"'",line)
   # Edit counts: the zero annex and the 01-10 case (zero main baseline, data only from the import) make no main
   # edit; the two-plant case one J48 sale edit.
   marker="elseif($env:EXPECTED_WEB_CASE_ID -cnotin @('01GTGT-zero-M10-2026','01GTGT-zero-Q4-2026',"
   if marker in line:edits=line.split(marker)[1].split('){1}')[0];self.assertEqual(edits,"'"+ZERO+"','"+cases.ANNEX10_CASES[0]+"',"+','.join("'"+c+"'" for c in cases.ANNEX16_CASES)+")")

class NativeDriverContract(unittest.TestCase):
 def source(self,name):return (ROOT/name).read_text(encoding='utf-8')
 def test_native_key_follows_the_hashed_content_not_the_baseline(self):
  # WinDoWorkExportXML keys ttinNhaCCapDVu on HSoKhaiThue without TTinDVu, so the two-plant
  # reexport (baseline = one-plant zero annex) carries another key than its baseline (run
  # 42310299991). Keys must be equal exactly when that content is equal; tax leaves stay exact.
  compare=self.source('HtkkWebTaxComparison.cs')
  self.assertIn('(provider==baselineProvider)!=(HashedContent(baseline)==HashedContent(output))',compare)
  self.assertIn('foreach(string name in new string[]{"maDVu","tenDVu","pbanDVu"})',compare)
  self.assertIn('Regex.IsMatch(baselineProvider,"^[A-F0-9]{32}$")',compare)
  self.assertIn("*[local-name()='TTinChung']/*[local-name()='TTinDVu']",compare)
  self.assertIn('return NativeIdentity(baseline,output)&&CreationDateMatchesNativeBaseline(baseline,output)&&Equal(input.DocumentElement,output.DocumentElement,"HSoThueDTu",ref taxLeaves)&&taxLeaves==expectedTaxLeaves;',compare)
  tests=self.source('Test-HtkkWebTaxComparison.ps1')
  self.assertIn("FEDCBA9876543210FEDCBA9876543210')) $true",tests);self.assertIn('Assert-Comparison $changed $false',tests)
 def test_comparison_counts_and_dates_are_fixed_per_case(self):
  compare=self.source('HtkkWebTaxComparison.cs');reference=self.source('HtkkWebInputReference.cs');export=self.source('HtkkGtgtExportInspection.cs')
  self.assertIn('if(expectedTaxLeaves!=70&&expectedTaxLeaves!=88&&expectedTaxLeaves!=131&&expectedTaxLeaves!=108&&expectedTaxLeaves!=159)return false;',compare)
  self.assertIn('public static bool Compare(XmlDocument input,XmlDocument baseline,XmlDocument output,out int taxLeaves){return Compare(input,baseline,output,70,out taxLeaves);}',compare)
  self.assertIn('private int WebTaxLeafTarget(){return Annex16WebCaseId()?131:Annex10WebCaseId()?88:!Annex12WebCaseId()?70:webCaseId==Annex12WebTwoPlantsCaseId?159:108;}',reference)
  self.assertIn('HtkkWebTaxComparison.Compare(input,baseline,output,WebTaxLeafTarget(),out webTaxLeafCount)',export)
  # Only creation date and the four service identity leaves keep native rules.
  self.assertIn('return path==DatePath||input.InnerText==output.InnerText;',compare)
 def test_driver_builds_the_proven_baseline_imports_with_original_control_and_never_writes_cells(self):
  sheet=self.source('HtkkGtgtPeriodAndSheet.cs');annex=self.source('HtkkGtgtAnnex12ExportInspection.cs');roundtrip=self.source('HtkkGtgtRoundtripInspection.cs')
  self.assertIn('||Annex12WebCase();}',sheet);self.assertIn('if(matched&&Annex12WebCase()){',sheet)
  branch=sheet[sheet.index('if(matched&&Annex12WebCase()){'):sheet.index('if(matched&&Annex12InspectionMode()){InspectOriginalAnnex12(grid);return;}')]
  self.assertLess(branch.index('EditOriginalSigningDate(grid,sheet)'),branch.index('InspectOriginalAnnex12(grid)'))
  self.assertIn('bool annexMatched=!Annex12WebCase()||InspectOriginalImportedAnnex12(grids[0]);',roundtrip)
  self.assertIn('Named(roundtripOwner,"cmdImportXML")',roundtrip)
  inspect=annex[annex.index(' private bool InspectOriginalImportedAnnex12('):annex.index(' private void RestoreImportedAnnex12HeadAuthorities(')]
  for forbidden in ('SetValue','set_Value','SetPublic','SendKeys','PerformClick','"Formula"','InsertTable'):self.assertNotIn(forbidden,inspect)
  for term in ('"TablePath"','"DataLocationTemplateRowStart"','Annex12CellLocked(annex,parent,20)','Annex12CellLocked(annex,row,20)','"9999999997-001","99997"','33.33m,66.67m','50m,25m,25m'):self.assertIn(term,inspect)
  self.assertIn('if(Annex12WebCase())ValidateOriginalAnnex12WebExport(roundtripPhase=="not-started");',self.source('HtkkGtgtExportInspection.cs'))
  self.assertIn('if(!Annex12SaleMain()&&(!gtgtZero||gtgtEmptyMoney!=0||webCaseEditCount!=0))throw new InvalidOperationException();',branch)
  self.assertLess(branch.index('PrepareAnnex12SaleMain(grid,sheet)'),branch.index('EditOriginalSigningDate(grid,sheet)'))
  # Main money vector: zero annex keeps 27 zeros; the two-plant case and the nonzero probe carry sale10.
  self.assertIn('webCaseId!=Annex12WebZeroCaseId&&(!NoActivityCase()||CancelCt21Case()))||mode=="gtgt-annex12-export-nonzero"',sheet)
 def test_success_predicate_requires_annex_baseline_import_and_both_schema_checks(self):
  probe=(ROOT/'probe-htkk-windows.ps1').read_text()
  line=next(x for x in probe.splitlines() if "if($GuiAutomation -eq 'gtgt-web-import-inspect' -and $env:EXPECTED_WEB_CASE_ID -cin @('"+ZERO+"','"+TWO+"')){$matched=" in x)
  for term in ('annex12InputActionCount -eq 14','annex12WebBaselineSchemaVerified','annex12WebReexportSchemaVerified','annex12WebImportSheetMatched','annex12WebImportGroupCount -eq $(if($env:EXPECTED_WEB_CASE_ID -ceq','annex12RowInsertActionCount -eq 1','annex12ExportMainZeroMatched'):self.assertIn(term,line)
  self.assertIn("-and $lastGui.webTaxLeafCount -eq $(if($env:EXPECTED_WEB_CASE_ID -ceq '"+cases.ANNEX10_CASES[0]+"'){88}elseif($env:EXPECTED_WEB_CASE_ID -cin @("+','.join("'"+c+"'" for c in cases.ANNEX16_CASES)+")){131}elseif($env:EXPECTED_WEB_CASE_ID -ceq '"+TWO+"'){159}elseif($env:EXPECTED_WEB_CASE_ID -ceq '"+ZERO+"'){108}else{70})",probe)
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())['resultFields']
  self.assertEqual(registry['webTaxLeafCount']['maximum'],159);values=registry['webCaseId']['values'];self.assertEqual(values[values.index(ANNEX[0]):values.index(ANNEX[0])+2],list(ANNEX))
  # The KHBS annex capture case (gtgt-amendment-khbs-inspect) reuses the import check and the head-CQT restoration.
  for key in ('annex12WebBaselineSchemaVerified','annex12WebReexportSchemaVerified'):self.assertEqual(registry[key]['activeModes'],['gtgt-web-import-inspect'])
  for key in ('annex12WebImportSheetMatched','annex12WebImportGroupCount','annex12WebImportRowCount'):self.assertEqual(registry[key]['activeModes'],['gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect'])
  csharp=(ROOT/'HtkkWebInputReference.cs').read_text(encoding='utf-8')
  for case in ANNEX:self.assertIn('"'+case+'"',csharp)

def snapshot(name):
 parent,first,second=(1,'50.00','50.00') if 'p1-50' in name else (7,'33.33','66.67')
 def edit(root):
  for name,value in nonzero.SALE10.items():root.find('.//'+NS+name).text=value
  root.find('.//'+NS+'ct10_a').text=str(parent);rows=root.findall('.//'+NS+'DiaBanPhanBo')
  rows[0].find(NS+'ct11').text=first;rows[1].find(NS+'ct11').text=second
  rows[0].find(NS+'ct12').text='0.5' if parent==1 else '2.3331';rows[1].find(NS+'ct12').text='0.5' if parent==1 else '4.6669'
  root.find('.//'+NS+'ct13').text=str(parent);root.find('.//'+NS+'ct14').text=str(parent)
 return zero_export.edited(zero_export.fixture(),edit)
NAMES=tuple(nonzero.SNAPSHOTS)

class NonzeroExportProbeContract(unittest.TestCase):
 def test_mode_is_separate_registered_and_uses_only_original_numeric_edits(self):
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())
  mode=registry['modes']['gtgt-annex12-export-nonzero']
  self.assertEqual((mode['terminalStage'],mode['privateArtifactPolicy'],mode['contextPolicy'],mode['permit']),('gtgt-annex12-export-nonzero-inspected','raw-annex12-nonzero-export','none','profile-save'))
  numeric=(ROOT/'HtkkGtgtAnnex12NumericInspection.cs').read_text(encoding='utf-8');annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  self.assertIn('!(mode=="gtgt-annex12-export-nonzero"&&index<=3)',numeric)
  block=annex[annex.index(' private void ContinueOriginalAnnex12Nonzero('):annex.index(' private static bool Annex12CellLocked(')]
  self.assertIn('EditAnnex12Numeric(grid,annex,1);EditAnnex12Numeric(grid,annex,2);EditAnnex12Numeric(grid,annex,3);',block)
  self.assertIn('Named(roundtripOwner,"cmdExport")',block);self.assertIn('"01GTGT-p7.xml"',block)
  for forbidden in ('set_Value','SetPublic(','"Formula"','InsertTable','WriteAllText','XmlWriter'):self.assertNotIn(forbidden,block)
  # The only reflection write is the public vendor sheet selection, never a cell or model value.
  self.assertEqual(block.count('SetValue('),1);self.assertIn('active.SetValue(grid,found,null)',block)
  self.assertIn('EditAnnex12Numeric(grid,annex,0);',annex[annex.index(' private void StartOriginalAnnex12Export('):annex.index(' private sealed class Annex12PinnedSchemaResolver')])
  for key in ('annex12NonzeroEditsMatched','annex12NonzeroSecondShapeMatched','annex12NonzeroSecondSchemaVerified','annex12NonzeroExportCount','annex12NonzeroSecondExportBytes','annex12NonzeroSecondExportSha256'):
   self.assertEqual(registry['resultFields'][key]['activeModes'],['gtgt-annex12-export-nonzero'])
  self.assertEqual(registry['resultFields']['annex12NumericActionCount']['activeModes'],['gtgt-annex12-numeric-inspect','gtgt-annex12-export-nonzero'])
 def test_workflow_publishes_only_after_success_stop_and_credential_gate(self):
  workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  step=workflow[workflow.index('      - name: Retain fixed original nonzero 01-2 GTGT exports privately'):]
  step=step[:step.index('      - name: Retain verified raw native web reexport privately')]
  for term in ("steps.native_probe.outcome == 'success'","steps.native_probe.outputs.credentials_safe == 'true'","steps.native_probe.outputs.supplier_stopped == 'true'","inputs.gui_automation == 'gtgt-annex12-export-nonzero'",'python ./scripts/publish-htkk-annex12-nonzero-export.py'):self.assertIn(term,step)
  self.assertNotIn('upload-artifact',workflow)
  stage=(ROOT/'stage-htkk-annex12-nonzero-export.py').read_text()
  for token in ('SOURCE_PUBLISH_TOKEN','SOURCE_READ_TOKEN','GH_TOKEN'):self.assertNotIn(token,stage)
  probe=(ROOT/'probe-htkk-windows.ps1').read_text();self.assertIn("& python (Join-Path $PSScriptRoot 'stage-htkk-annex12-nonzero-export.py')",probe)
 def test_inputs_are_exact_but_calculated_amounts_only_bounded_by_the_parent(self):
  for name in NAMES:
   body=snapshot(name);result=nonzero.validate_snapshot(body,name,zero_export.TODAY);self.assertEqual(result['sha256'],hashlib.sha256(body).hexdigest())
   self.assertIs(result['fullCompatibilityVerified'],False)
  bad=[(NAMES[0],'ct12','1.5'),(NAMES[1],'ct12','7.0001'),(NAMES[1],'ct11','33.34'),(NAMES[0],'ct10_a','7'),(NAMES[1],'ct13','8'),(NAMES[0],'ct40','1'),(NAMES[0],'ma_nhaMay','0101234567'),(NAMES[1],'ct12','-1'),(NAMES[1],'ct12','1e1')]
  for name,tag,value in bad:
   body=zero_export.edited(snapshot(name),lambda root,tag=tag,value=value:setattr(root.findall('.//'+NS+tag)[0],'text',value))
   with self.subTest(name=name,tag=tag,value=value),self.assertRaises((nonzero.cases.AnnexWebContractError,nonzero.fixed.AnnexContractError)):nonzero.validate_snapshot(body,name,zero_export.TODAY)
  with self.assertRaises(nonzero.cases.AnnexWebContractError):nonzero.validate_snapshot(snapshot(NAMES[0]),NAMES[1],zero_export.TODAY)
 def gui(self,bodies):
  return {**dict.fromkeys(nonzero.GUI_FLAGS,True),'status':'matched','mode':'gtgt-annex12-export-nonzero','stage':'gtgt-annex12-export-nonzero-inspected','failureCategory':'none','webInputVerified':False,'roundtripImportCommandInvoked':False,'realTaxpayerDataUsed':False,'runtimeRoundTrip':False,'annexSelectedCount':1,'annex12InputActionCount':14,'annex12NumericActionCount':4,'annex12NonzeroExportCount':2,'annex12GroupCount':1,'annex12RowAfterGroupRows':2,'annex12RowAfterRows':67,'gtgtCaseMoneyCount':27,'gtgtCaseMismatchMask':0,'gtgtCaseNonzeroMask':nonzero.SALE10_NONZERO_MASK,'webCaseEditCount':1,'exportSha256':hashlib.sha256(bodies[NAMES[0]]).hexdigest(),'exportBytes':len(bodies[NAMES[0]]),'annex12NonzeroSecondExportSha256':hashlib.sha256(bodies[NAMES[1]]).hexdigest(),'annex12NonzeroSecondExportBytes':len(bodies[NAMES[1]])}
 def layout(self,root,bodies):
  installed=root/'installed';temporary=root/'temp';temporary.mkdir();folder=installed/nonzero.ORIGINAL_DIRECTORY;folder.mkdir(parents=True)
  for name,original in nonzero.SNAPSHOTS.items():(folder/original).write_bytes(bodies[name])
  pin=installed/'pinned.bin';pin.write_bytes(b'pinned');return installed,temporary,{'pinned.bin':hashlib.sha256(b'pinned').hexdigest()}
 def test_stage_preserves_raw_bytes_then_publishes_privately_with_bounded_results(self):
  bodies={name:snapshot(name) for name in NAMES}
  with tempfile.TemporaryDirectory() as tmp:
   installed,temporary,pins=self.layout(pathlib.Path(tmp),bodies)
   with patch.object(nonzero,'PINS',pins):
    result=nonzero.stage_original(installed,self.gui(bodies),True,True,temporary,'123','a'*40,'1',zero_export.TODAY)
    staged,metadata,checks=nonzero.read_evidence(temporary/nonzero.DIRECTORY,'123','a'*40,'1',zero_export.TODAY)
    self.assertEqual(staged,bodies);self.assertTrue(result['rawBytesPreserved']);self.assertEqual(set(checks),set(NAMES))
    calls=[]
    def fetch(path,token,payload=None,method=None):
     calls.append((path,payload,method))
     if path=='':return {'private':True,'full_name':nonzero.REPO}
     if path=='/git/blobs':body=base64.b64decode(payload['content']);return {'sha':hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()}
     if path=='/git/trees':return {'sha':'b'*40}
     if path=='/git/commits':return {'sha':'c'*40}
     if path=='/git/ref/heads/'+nonzero.BRANCH:raise urllib.error.HTTPError('https://api.github.com',404,'PRIVATE',{},None)
     if path=='/git/refs':return {'ref':payload['ref'],'object':{'type':'commit','sha':payload['sha']}}
     raise AssertionError('Unexpected fixed API path')
    published=nonzero.publish(staged,metadata,'synthetic-token',fetch,zero_export.TODAY)
   blobs=[base64.b64decode(payload['content']) for path,payload,_ in calls if path=='/git/blobs']
   self.assertEqual(blobs[:2],[bodies[NAMES[0]],bodies[NAMES[1]]]);self.assertFalse(any(method=='PATCH' for _,_,method in calls))
   text=json.dumps(published);self.assertNotIn('NHA MAY',text);self.assertNotIn('synthetic-token',text);self.assertEqual(published['snapshotCount'],2)
   manifest=json.loads(blobs[2]);self.assertLessEqual(len(blobs[2]),16384);self.assertIs(manifest['fullCompatibilityVerified'],False);self.assertIs(manifest['webEnginePredictionCompared'],False)
 def test_unverified_gui_public_repo_or_hash_change_stop_before_retention(self):
  bodies={name:snapshot(name) for name in NAMES}
  for change in ({'annex12NonzeroSecondSchemaVerified':False},{'annex12NonzeroExportCount':1},{'annex12NumericActionCount':5},{'roundtripImportCommandInvoked':True},{'mode':'gtgt-annex12-export-inspect'}):
   with self.subTest(change=change),patch.object(nonzero.transport,'safe_read') as read,self.assertRaises(nonzero.NonzeroPublicationError):nonzero.stage_original('/unread',{**self.gui(bodies),**change},True,True,'/unread','123','a'*40,'1')
   read.assert_not_called()
  with tempfile.TemporaryDirectory() as tmp:
   installed,temporary,pins=self.layout(pathlib.Path(tmp),bodies);gui=self.gui(bodies);gui['exportSha256']='0'*64
   with patch.object(nonzero,'PINS',pins),self.assertRaises(nonzero.NonzeroPublicationError):nonzero.stage_original(installed,gui,True,True,temporary,'123','a'*40,'1',zero_export.TODAY)
   self.assertFalse((temporary/nonzero.DIRECTORY).exists())
   with patch.object(nonzero,'PINS',pins):
    nonzero.stage_original(installed,self.gui(bodies),True,True,temporary,'123','a'*40,'1',zero_export.TODAY);staged,metadata,_=nonzero.read_evidence(temporary/nonzero.DIRECTORY,'123','a'*40,'1',zero_export.TODAY)
    with self.assertRaises(nonzero.NonzeroPublicationError):nonzero.publish(staged,metadata,'synthetic-token',lambda path,token,payload=None,method=None:{'private':False,'full_name':nonzero.REPO},zero_export.TODAY)
  failure=nonzero.safe_failure(nonzero.cases.AnnexWebContractError('VALUE','row/value'));self.assertEqual(failure['code'],'XML_CONTRACT')
  self.assertEqual(nonzero.contract_diagnostic(nonzero.cases.AnnexWebContractError('VALUE','row/value')),{'contractCode':'VALUE','contractFieldId':5})


class OriginalMessageDiagnosticContract(unittest.TestCase):
 """Run 42155339676 stopped at gtgt-export-original-message-rejected right after the
 original Kết xuất click (selector never shown) with parent 1 at 50/50. The text was
 deliberately not published; these fields report only its pinned catalogue ID."""
 def test_rejected_original_messages_report_only_a_bounded_catalogue_id(self):
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())['resultFields']
  for key in ('exportRejectedMessageId','importRejectedMessageId'):
   self.assertEqual({k:registry[key][k] for k in ('kind','default','minimum','maximum')},{'kind':'integer','default':0,'minimum':0,'maximum':9999});self.assertNotIn('activeModes',registry[key])
  export=(ROOT/'HtkkGtgtExportInspection.cs').read_text(encoding='utf-8');roundtrip=(ROOT/'HtkkGtgtRoundtripInspection.cs').read_text(encoding='utf-8');start=(ROOT/'HtkkGuiReferenceAutomation.cs').read_text(encoding='utf-8')
  self.assertIn('{exportRejectedMessageId=OriginalMessageCatalogueId(labels[0].Text);SetStage(HtkkAutomationStage.GtgtExportOriginalMessageRejected);',export)
  self.assertIn('{importRejectedMessageId=OriginalMessageCatalogueId(labels[0].Text);SetStage(',roundtrip)
  block=export[export.index(' private int OriginalMessageCatalogueId('):export.index(' private static string EscapeSendKeys(')]
  # The catalogue pin is the selected oracle's Message.xml; the default stays the reviewed 5.8.1 file.
  pin='HtkkOracleBaseline.File("Project/Message.xml")'
  self.assertIn(pin,block);self.assertIn('Path.Combine(project,"Message.xml")',start+block);self.assertIn(pin,start)
  self.assertEqual(json.loads((ROOT/'htkk-oracle-baselines.json').read_text(encoding='utf-8'))['versions']['5.8.1']['files']['Project/Message.xml'],'586fa399b2996c84eadfa5fbad74dfdeb0d1e349e27cee355a22f92e14474606')
  for term in ('settings.ProhibitDtd=true','settings.XmlResolver=null','/Message/Infor[@ID and @Msg]','node.Attributes["Msg"].Value.Trim()==wanted','return 9999;','value>9998'):self.assertIn(term,block)
  for forbidden in ('Record()','Contains(','StartsWith(','IndexOf('):self.assertNotIn(forbidden,block)
  # Release 222 (05/QTT import: 9999): a multi-line catalogue message (0437) reaches the original
  # label with CR/LF/tabs; exact match first, then whitespace-folded equality (never a substring).
  self.assertIn('return found!=9999?found:folded;',block);self.assertIn('FoldMessageWhitespace(node.Attributes["Msg"].Value)==loose',block)
  fold=block[block.index(' private static string FoldMessageWhitespace('):]
  self.assertIn('Char.IsWhiteSpace(character)',fold)
  # The message text never enters the public JSON; only the numeric ID does.
  json_block=export[export.index(' private string ExportJson('):export.index(' private static void FindExportSelectors(')]
  self.assertIn('"exportRejectedMessageId"+q+":"+exportRejectedMessageId',json_block);self.assertNotIn('labels',json_block)

 def test_import_display_mask_is_observation_only_and_bounded(self):
  """Runs 42156474982/42156478348: import and annex checks passed, then the
  original reexport was rejected. Blank display cells are recorded, never typed."""
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())['resultFields']['annex12WebImportDisplayEmptyMask']
  self.assertEqual((registry['maximum'],registry['activeModes']),(33554431,['gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect']))
  annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  block=annex[annex.index(' private bool InspectOriginalImportedAnnex12('):]
  self.assertIn('int[] display=new int[]{2,12,16,17,18};',block);self.assertIn('annex12WebImportDisplayEmptyMask|=1<<(ordinal*5+k)',block);self.assertIn('ordinal<5',block)
  self.assertIn('annex12WebImportDisplayEmptyMask=0;',block)


class Header66RuleContract(unittest.TestCase):
 """Run 42173347454: exportRejectedMessageId=16 (frmWinToKhai.cmdExport_Click shows 0016
 when a tab is pink). Pinned 01_GTGT_TT80_283.xls Header!B66 is the only workbook check
 that depends on the edited parent tax: 01_2!AJ7 (=T46, ct13) must not exceed 01!L59 ([40])."""
 def test_plant_tax_cases_enter_the_sale10_main_vector_through_the_original_editor(self):
  sheet=(ROOT/'HtkkGtgtPeriodAndSheet.cs').read_text(encoding='utf-8');annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  self.assertIn('private bool Annex12SaleMain(){return mode=="gtgt-annex12-export-nonzero"||(mode=="gtgt-web-import-inspect"&&webInputVerified&&webCaseId==Annex12WebTwoPlantsCaseId);}',sheet)
  block=sheet[sheet.index(' private bool PrepareAnnex12SaleMain('):sheet.index(' private void InspectOriginalAnnex12(Control grid){')]
  self.assertIn('EditOriginalGtgtCase(grid,sheet,47,9,"1000000",HtkkAutomationStage.GtgtCaseEditing)',block)
  for forbidden in ('SetValue','set_Value','SetPublic','"Formula"'):self.assertNotIn(forbidden,block)
  self.assertIn('if(mode=="gtgt-annex12-export-nonzero")fixedInput=webCaseEditCount==0&&row==47&&column==9&&value=="1000000";',sheet)
  probe=sheet[sheet.index('if(matched&&mode=="gtgt-annex12-export-nonzero"){'):]
  self.assertLess(probe.index('PrepareAnnex12SaleMain(grid,sheet)'),probe.index('InspectOriginalAnnex12(grid)'))
  # Mask of the 27 main money cells carrying the sale10 vector (ct27/28/32/33/34/35/36/40a/40).
  order=('ct22','ct23','ct24','ct23a','ct24a','ct25','ct26','ct27','ct28','ct29','ct30','ct31','ct32','ct33','ct32a','ct34','ct35','ct36','ct37','ct38','ct39a','ct40a','ct40b','ct40','ct41','ct42','ct43')
  mask=sum(1<<order.index(name) for name in nonzero.SALE10);self.assertEqual(mask,10727808);self.assertEqual(nonzero.SALE10_NONZERO_MASK,mask)
  self.assertEqual(nonzero.SALE10,w.SALE10);self.assertEqual(w.CASE_MONEY[TWO],w.SALE10);self.assertEqual(w.CASE_MONEY[ZERO],{})
  self.assertIn('gtgtCaseNonzeroMask==10727808',annex)
  ps=(ROOT/'probe-htkk-windows.ps1').read_text()
  self.assertIn('$lastGui.gtgtCaseNonzeroMask -eq 10727808 -and $lastGui.webCaseEditCount -eq 1',ps)
  self.assertIn("($lastGui.gtgtMonetaryZero -or $GuiAutomation -eq 'gtgt-annex12-export-nonzero')",ps)
 def test_plant_tax_never_exceeds_main_ct40_in_any_fixed_contract(self):
  self.assertLessEqual(int(contract.CASES[TWO]['ct13']),int(w.CASE_MONEY[TWO]['ct40']))
  self.assertLessEqual(max(v['parent'] for v in nonzero.VARIANTS.values()),int(nonzero.SALE10['ct40']))
  self.assertEqual(int(contract.CASES[ZERO]['ct13']),0)
  # Snapshots whose main sheet lost the sale vector are refused before retention.
  bare=zero_export.edited(snapshot(NAMES[0]),lambda root:setattr(root.find('.//'+NS+'ct40'),'text','0'))
  with self.assertRaises(nonzero.cases.AnnexWebContractError):nonzero.validate_snapshot(bare,NAMES[0],zero_export.TODAY)


class ImportedHeadAuthorityContract(unittest.TestCase):
 """Runs 42182681228 (zero) and 42182684607 (two plants): import matched, then reexport refused
 with 0016. annex12WebImportDisplayEmptyMask 264 / 8659208 = bit 3 of every child, i.e. R
 (pathCucThue, head-CQT display) blank after the ORIGINAL import. Header row 83 of the pinned
 workbook requires R44 ("Chỉ tiêu bắt buộc nhập"); R is not an XML leaf."""
 def test_masks_decode_to_the_head_authority_column_of_every_child(self):
  display=(2,12,16,17,18)
  for mask,rows in ((264,2),(8659208,5)):
   bits=[i for i in range(25) if mask>>i&1]
   self.assertEqual(bits,[r*5+display.index(17) for r in range(rows)])
  workbook_rule="A83={01_2!R44:R44}'cbo' | B83={IF(TRIM(01_2!R44:R44)=\"\",0.0,1.0)}"
  self.assertIn('R44',workbook_rule)
 def test_restoration_uses_original_combo_editor_only_and_precedes_the_reexport(self):
  annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8');roundtrip=(ROOT/'HtkkGtgtRoundtripInspection.cs').read_text(encoding='utf-8')
  block=annex[annex.index(' private void RestoreImportedAnnex12HeadAuthorities('):]
  # The only key is the single navigation Left of EnterImportedAnnex12HeadByKey (release 216).
  keyed=block[block.index(' private void EnterImportedAnnex12HeadByKey('):block.index(' // Opens and closes the original percentage editor')]
  self.assertEqual(keyed.count('SendKeys'),1);self.assertIn('SendKeys.SendWait("{LEFT}")',keyed)
  block=block.replace(keyed,'')
  # The head CQT (R) and the local CQT (S) are those the case data pins for the row's fixed synthetic ward (Annex12Places: the
  # proven ward and the KHBS two-places variant's second ward keep "Thuế Thành phố Hà Nội"/10100; KHBS case 24's Bắc Ninh ward).
  self.assertIn('SelectImportedAnnex12Combo(grid,annex,row,17,head)',block)
  self.assertIn('string ward=Annex12ExpectedWard(ordinal),cqt=Annex12WardCqtName(ward),head=Annex12WardHeadName(ward),headCode=Annex12WardHeadCode(ward);',block);self.assertIn('SelectImportedAnnex12Combo(grid,annex,row,18,cqt)',block)
  names=annex[annex.index(' private static string[] Annex12Place('):annex.index(' private string Annex12ExpectedWard(')]
  for accessor in ('Annex12WardProvinceCode(string ward){return Annex12Place(ward)[1];}','Annex12WardHeadCode(string ward){return Annex12Place(ward)[2];}','Annex12WardHeadName(string ward){return Annex12Place(ward)[3];}',
                   'Annex12WardCqtCode(string ward){return Annex12Place(ward)[4];}','Annex12WardCqtName(string ward){return Annex12Place(ward)[5];}','throw new InvalidOperationException();'):self.assertIn(accessor,names)
  self.assertIn('new string[]{Annex12FixedWard,"101","10100","Thuế Thành phố Hà Nội","10129","Thuế cơ sở 16 Thành phố Hà Nội"},',annex)
  self.assertIn('new string[]{Annex12SecondWard,"101","10100","Thuế Thành phố Hà Nội","10131","Thuế cơ sở 25 Thành phố Hà Nội"},',annex)
  self.assertIn('private const string Annex12FixedWard="10129087",Annex12SecondWard="10131091";',annex)
  self.assertIn('SetPublic(vendor,"SelectedIndex",selected)',block);self.assertIn('FindVendorCombo(editor,0)',block)
  # Only the vendor combo index and the public sheet selection are set; never a cell value or code.
  for forbidden in ('set_Value','"Value",','"Text",','"Formula"','InsertTable','SendKeys'):self.assertNotIn(forbidden,block)
  self.assertEqual(block.count('SetValue('),1);self.assertIn('active.SetValue(grid,found,null)',block)
  self.assertIn('if((column!=17&&column!=18)',block)
  for code in ('CellText(annex,row,17)!=Annex12WardHeadName(ward)','CellText(annex,row,35)!=Annex12WardHeadCode(ward)','CellText(annex,row,36)!=Annex12WardCqtCode(ward)','CellText(annex,row,33)!=Annex12WardProvinceCode(ward)','CellText(annex,row,42)!=ward','string ward=Annex12ExpectedWard(ordinal);'):self.assertIn(code,block)
  phase=roundtrip[roundtrip.index('if(roundtripPhase=="waiting-reexport-ready"){'):]
  self.assertLess(phase.index('RestoreImportedAnnex12HeadAuthorities()'),phase.index('Named(roundtripOwner,"cmdExport")'))
  self.assertIn('if(!annex12WebHeadAuthorityRestored&&ordinal<5',annex)
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())['resultFields']
  # Release 227: a child takes at most four original combo picks (R, S, the neighbour/head re-pick
  # of R, S again; the driver bounds it at 4*seen). The zero case restored both children with 8
  # picks and matched every tax value but the gate allowed 2*rows (run 42302287921); the two-plants
  # case needs up to 20 and its 11th pick made the result unreadable at maximum 10 (run 42302292502).
  # At most four repairs a row (C# repairCount>4*seen) and seven rows (Annex12MaxRestoredRows: KHBS add-plant B2, 2+3+2).
  self.assertEqual((registry['annex12WebHeadAuthorityRepairCount']['maximum'],registry['annex12WebHeadAuthorityRepairCount']['activeModes']),(28,['gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect']))
  # Seven children at most (Annex12MaxRestoredRows, the KHBS add-plant B2: 2+3+2), four picks each.
  self.assertIn('if(ordinal>=Annex12MaxRestoredRows)throw new InvalidOperationException();',annex);self.assertIn('private const int Annex12MaxRestoredRows=7;',annex);self.assertEqual(registry['annex12WebHeadAuthorityRepairCount']['maximum'],4*7)
  probe=(ROOT/'probe-htkk-windows.ps1').read_text()
  self.assertIn('-and $lastGui.annex12WebHeadAuthorityRestored -and $lastGui.annex12WebHeadAuthorityRepairCount -ge $lastGui.annex12WebImportRowCount -and $lastGui.annex12WebHeadAuthorityRepairCount -le (4*$lastGui.annex12WebImportRowCount)',probe)
  self.assertIn("'annex12WebImportSheetMatched','annex12WebHeadAuthorityRestored')",probe)
  self.assertIn("-and ($lastGui.annex12WebHeadAuthorityFailureMask -band 2047) -eq 0",probe)
 def test_restoration_leaves_each_cell_before_reading_original_codes(self):
  """Runs 42206910531 (zero) and 42206915586 (two plants): RepairCount 2, Restored false in both,
  i.e. the run stopped right after the second original combo action of the first child. The
  restoration now moves to S before reading it and to the child's percentage before reading the
  hidden codes, waits (bounded), and reports which check was unmet."""
  annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  block=annex[annex.index(' private void RestoreImportedAnnex12HeadAuthorities('):]
  loop=block[:block.index(' private void SelectImportedAnnex12Combo(')]
  order=[loop.index(x) for x in ('SelectImportedAnnex12Head(grid,annex,row,head,headCode);','MoveImportedAnnex12Cell(grid,annex,row,18);','SelectImportedAnnex12Combo(grid,annex,row,18,','MoveImportedAnnex12Cell(grid,annex,row,20);','WaitImportedAnnex12HeadAuthority(annex,row,ordinal,1.0)','PassImportedAnnex12Percentage(grid,annex,row)')]
  self.assertEqual(order,sorted(order))
  self.assertIn('annex12WebHeadAuthorityFailureMask&=2048;annex12WebHeadAuthorityRestored=true;',loop)
  move=block[block.index(' private void MoveImportedAnnex12Cell('):block.index(' private void PassImportedAnnex12Percentage(')]
  self.assertIn('if((column!=18&&column!=20)',move);self.assertIn('Annex12CellLocked(annex,row,column)',move)
  passing=block[block.index(' private void PassImportedAnnex12Percentage('):]
  # The percentage editor is opened and closed with no key; its original value must be unchanged.
  for forbidden in ('SendKeys','SetPublic','set_Value','"Text",'):self.assertNotIn(forbidden,passing)
  self.assertIn('!=before',passing)
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())['resultFields']
  self.assertEqual((registry['annex12WebHeadAuthorityFailureMask']['maximum'],registry['annex12WebHeadAuthorityFailureMask']['activeModes']),(4095,['gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect']))

 def test_unmet_head_code_reconfirms_the_same_original_r_entry_once(self):
  """Release 213 (both annex cases, mask 2116): AJ stayed empty on the first child. Original
  frmWinToKhai.cellChange writes AJ only from the ActiveCell row and winFpSpread_ComboCloseUp skips
  it while R is still empty, so the driver re-opens R's list and confirms the same entry once (a
  user action, no cell write), then S, and records the bounded combo shape."""
  annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  loop=annex[annex.index(' private void RestoreImportedAnnex12HeadAuthorities('):annex.index(' private void SelectImportedAnnex12Combo(')]
  retry=loop[loop.index('if((unmet&4)!=0&&CellText(annex,row,17)==head){'):loop.index('if(unmet!=0){annex12WebHeadAuthorityFailureMask|=unmet;')]
  order=[retry.index(x) for x in ('ImportedAnnex12ComboShape(annex,row,17,','SelectImportedAnnex12Combo(grid,annex,row,17,','MoveImportedAnnex12Cell(grid,annex,row,18);','MoveImportedAnnex12Cell(grid,annex,row,20);','WaitImportedAnnex12HeadAuthority(annex,row,ordinal,2.0)')]
  self.assertEqual(order,sorted(order))
  for forbidden in ('set_Value','"Text",','SendKeys','Cell.Value'):self.assertNotIn(forbidden,retry)
  shape=annex[annex.index(' private int ImportedAnnex12ComboShape('):annex.index(' private int ImportedAnnex12HeadAuthorityUnmet(')]
  for forbidden in ('SetPublic','set_','Invoke('):self.assertNotIn(forbidden,shape)
  self.assertIn('annex12WebHeadAuthorityRepairCount>4*seen',loop)
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())['resultFields']
  self.assertEqual(registry['annex12WebHeadAuthorityComboMask'],{'kind':'integer','default':0,'minimum':0,'maximum':2047,'activeModes':['gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect']})

 def test_combo_shape_107_enters_r_by_a_real_key_before_the_single_reconfirm(self):
  """Release 216 r1371 (two plants): failure mask 2116 unchanged, combo mask 107 =
  1|2|8|32|64: ComboBoxCellType with items, R's text is an item, R's row active, re-confirm done;
  NOT 4 (ItemData aligned), NOT 16 (code 10100 at the text), NOT 128 (AJ after retry). Original
  cellChange (Controltype 8) reads the code through GeneralFunctions.GetDMFromCombobox, which keys
  the list by ItemData; only winFpSpread_EnterCell (Controltype 8) installs a dictionary list with
  ItemData (InsertCombobox(dictionary): Items=Values, ItemData=Keys). A programmatic
  SetActiveCell does not raise EnterCell, so R is entered with one real Left key from S."""
  bits=[i for i in range(11) if 107>>i&1];self.assertEqual(bits,[0,1,3,5,6])
  annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  loop=annex[annex.index(' private void RestoreImportedAnnex12HeadAuthorities('):annex.index(' private void SelectImportedAnnex12Combo(')]
  retry=loop[loop.index('if((unmet&4)!=0&&CellText(annex,row,17)==head){'):loop.index('if(unmet!=0){annex12WebHeadAuthorityFailureMask|=unmet;')]
  order=[retry.index(x) for x in ('ImportedAnnex12ComboShape(annex,row,17,','EnterImportedAnnex12HeadByKey(grid,annex,row);','annex12WebHeadAuthorityComboMask|=256','SelectImportedAnnex12Combo(grid,annex,row,17,','annex12WebHeadAuthorityComboMask|=64','annex12WebHeadAuthorityComboMask|=128')]
  self.assertEqual(order,sorted(order))
  for bit in ('|=512;','|=1024;'):self.assertIn('annex12WebHeadAuthorityComboMask'+bit,retry)
  keyed=annex[annex.index(' private void EnterImportedAnnex12HeadByKey('):annex.index(' // Opens and closes the original percentage editor')]
  # Navigation only: from S (not editing, owner foreground), one Left, R text unchanged, no writes.
  self.assertLess(keyed.index('MoveImportedAnnex12Cell(grid,annex,row,18);'),keyed.index('SendKeys.SendWait("{LEFT}")'))
  for needed in ('Get(grid,"EditingControl")!=null','Annex12CellLocked(annex,row,17)','!=17','CellText(annex,row,17)!=before','OriginalMessageVisible()'):self.assertIn(needed,keyed)
  for forbidden in ('SetPublic','set_Value','"Value"','"Text",','"Formula"','StartCellEditing','SetActiveCell'):self.assertNotIn(forbidden,keyed)
  ps=(ROOT/'Get-HtkkSafeGuiReferenceResult.ps1').read_text()
  self.assertIn("$value['annex12WebHeadAuthorityComboMask'] -gt 2047",ps)

 def test_combo_mask_1899_picks_a_neighbour_entry_before_the_head_cqt_again(self):
  """Release 222 (both annex cases): combo mask 1899 = 107|256|512|1024 (keyed entry installed
  ItemData with code 10100), still not 128. Original cellChange/ComboSelChange return early when the
  text equals selectValueOld[row+col] (D1 is not one of the exempt menus 91/79/G1/G4/71/01), so the
  same-entry re-confirm is a no-op. The driver now picks the neighbouring entry of the same original
  list and then the head CQT again: two real user selections, no cell write."""
  self.assertEqual([i for i in range(11) if 1899>>i&1],[0,1,3,5,6,8,9,10])
  annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  loop=annex[annex.index(' private void RestoreImportedAnnex12HeadAuthorities('):annex.index(' private void SelectImportedAnnex12NeighbourEntry(')]
  retry=loop[loop.index('if((unmet&4)!=0&&CellText(annex,row,17)==head){'):loop.index('if(unmet!=0){annex12WebHeadAuthorityFailureMask|=unmet;')]
  order=[retry.index(x) for x in ('EnterImportedAnnex12HeadByKey(grid,annex,row);','SelectImportedAnnex12NeighbourEntry(grid,annex,row,17,head,headCode);','SelectImportedAnnex12Combo(grid,annex,row,17,head,headCode);','annex12WebHeadAuthorityComboMask|=64','MoveImportedAnnex12Cell(grid,annex,row,18);','annex12WebHeadAuthorityComboMask|=128')]
  self.assertEqual(order,sorted(order))
  helper=annex[annex.index(' private void SelectImportedAnnex12NeighbourEntry('):annex.index(' private void SelectImportedAnnex12Combo(')]
  self.assertIn('SelectImportedAnnex12Combo(grid,annex,row,column,neighbour);',helper)
  for needed in ('new int[]{at-step,at+step}','column!=17','Array.LastIndexOf(items,value)!=at','neighbour==value','!String.IsNullOrEmpty(entry)&&entry!=value'):self.assertIn(needed,helper)
  for forbidden in ('SetPublic','set_Value','"Value"','"Text",','"Formula"','SendKeys','Invoke('):self.assertNotIn(forbidden,helper)

 def test_failure_mask_2624_skips_the_blank_first_entry_of_the_head_cqt_list(self):
  """Releases 224/225 (both annex cases): failure mask 2624 = 2048|512|64 (row ordinal 1, the
  neighbour/re-pick step threw), combo mask 1835 = 43|256|512|1024 (the keyed entry held code 10100).
  The R list is GeneralFunctions.loadCqtCapCucTheoDiaBanXa: Add("","") first, then the ward's head
  CQT, then 82500/82700, so the entry before the head CQT is blank. The helper now picks the nearest
  non-empty entry (here the one after), still only through the original list."""
  self.assertEqual(2624,2048|512|(0+1)<<6);self.assertEqual(1835,43|256|512|1024)
  annex=(ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  helper=annex[annex.index(' private void SelectImportedAnnex12NeighbourEntry('):annex.index(' private void SelectImportedAnnex12Combo(')]
  self.assertNotIn('items[at>0?at-1:at+1]',helper)
  # Simulate the helper's choice on the original list shape.
  def pick(items,value):
   at=items.index(value)
   for step in range(1,len(items)):
    for c in (at-step,at+step):
     if 0<=c<len(items) and items[c] and items[c]!=value and items.count(items[c])==1:return items[c]
  self.assertEqual(pick(['','HEAD','DNL','TMDT'],'HEAD'),'DNL')
  self.assertEqual(pick(['A','HEAD',''],'HEAD'),'A')
  self.assertIsNone(pick(['','HEAD'],'HEAD'))

class DuplicateHeadCqtText(unittest.TestCase):
 """Run 44122393792 (KHBS case 24, plant 2 in Bắc Ninh): stage gtgt-annex12-web-import-checking, failure mask 2752 =
 2048|512|(2+1)<<6: rows 1-2 (Hà Nội) were restored, the FIRST R pick of row 3 (the first Bắc Ninh row) threw. The combo mask 2027
 carries 64|128 of row 2's completed re-pick, so row 3 never reached its retry; the import itself matched (AH 221, AJ 22100, AK
 22117 re-read; display-empty mask 8659208 = R blank on every row, as in the Hà Nội cases). The public catalogue lists the head
 CQTs of every merged tỉnh twice (22100 and 22300 are both "Thuế thành phố Bắc Ninh"); "Thuế Thành phố Hà Nội" once. The
 vendor pick refuses a text listed twice, so the driver now picks such a text by its ItemData code."""
 def annex(self):return (ROOT/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
 def test_masks_of_the_run_decode_to_the_first_pick_of_the_first_bac_ninh_row(self):
  mask=2752;self.assertEqual((mask&63,(mask>>6)&7,bool(mask&512),bool(mask&1024),bool(mask&2048)),(0,3,True,False,True))
  self.assertEqual([i for i in range(11) if 2027>>i&1],[0,1,3,5,6,7,8,9,10])  # 64 and 128: an earlier row's retry completed
  self.assertEqual([[8659208>>(o*5+k)&1 for k in range(5)] for o in range(5)],[[0,0,0,1,0]]*5)  # only R blank, every row
 def test_unique_text_keeps_the_old_pick_and_a_repeated_text_is_picked_by_code(self):
  annex=self.annex()
  restore=annex[annex.index(' private void RestoreImportedAnnex12HeadAuthorities('):annex.index(' // Picks the nearest other non-empty entry')]
  self.assertIn('try{SelectImportedAnnex12Head(grid,annex,row,head,headCode);}catch{annex12WebHeadAuthorityFailureMask|=512;Record();throw;}',restore)
  self.assertIn('SelectImportedAnnex12NeighbourEntry(grid,annex,row,17,head,headCode);SelectImportedAnnex12Combo(grid,annex,row,17,head,headCode);',restore)
  head=annex[annex.index(' private void SelectImportedAnnex12Head('):annex.index(' // ``code`` (head CQT only)')]
  # Listed once (every Hà Nội row): the earlier pick, unchanged and first.
  self.assertLess(head.index('if(count==1){SelectImportedAnnex12Combo(grid,annex,row,17,head);return;}'),head.index('EnterImportedAnnex12HeadByKey(grid,annex,row);'))
  order=[head.index(x) for x in ('EnterImportedAnnex12HeadByKey(grid,annex,row);','|=16;','|=32;','|=128;','if(keyed==1){SelectImportedAnnex12Combo(grid,annex,row,17,head);return;}','throw new InvalidOperationException();','|=256;Record();SelectImportedAnnex12Combo(grid,annex,row,17,head,headCode);')]
  self.assertEqual(order,sorted(order))
  for forbidden in ('SetPublic','set_Value','"Value"','"Text",','"Formula"','SendKeys','SetActiveCell'):self.assertNotIn(forbidden,head)
  combo=annex[annex.index(' private void SelectImportedAnnex12Combo(Control grid,object annex,int row,int column,string value,string code){'):annex.index(' // Read-only shape of the original combo cell')]
  for needed in ('if(matches>1){','if(code==null||column!=17||items==null||items.Length!=count)throw new InvalidOperationException();','selected=Annex12CodedIndex(items,Get(type,"ItemData") as string[],value,code);','chosen.ToString()!=value'):self.assertIn(needed,combo)
  self.assertIn('private void SelectImportedAnnex12Combo(Control grid,object annex,int row,int column,string value){SelectImportedAnnex12Combo(grid,annex,row,column,value,null);}',annex)
  # The local CQT (S) keeps the old single-text rule.
  self.assertIn('SelectImportedAnnex12Combo(grid,annex,row,18,cqt);',restore);self.assertNotIn('row,18,cqt,',restore)
 def test_code_rule_on_catalogue_shaped_lists(self):
  """Python mirror of Annex12CodedIndex and of the old vendor rule on the public catalogue's head names."""
  def coded(items,data,value,code):
   if items is None or data is None or len(data)!=len(items) or not code:return -1
   found=[i for i,(t,c) in enumerate(zip(items,data)) if t==value and c==code];return found[0] if len(found)==1 else -1
  def old(items,value):
   at=[i for i,t in enumerate(items) if t==value];return at[0] if len(at)==1 else None
  hn=['','Thuế Thành phố Hà Nội','Chi cục Thuế doanh nghiệp lớn','Chi cục Thuế Thương mại điện tử']
  self.assertEqual(old(hn,hn[1]),1)
  bn=['','Thuế thành phố Bắc Ninh','Thuế thành phố Bắc Ninh','Chi cục Thuế doanh nghiệp lớn'];codes=['','22100','22300','82500']
  self.assertIsNone(old(bn,bn[1]))
  self.assertEqual((coded(bn,codes,bn[1],'22100'),coded(bn,codes,bn[1],'22300'),coded(bn,codes,bn[1],'22700'),coded(bn,codes[:3],bn[1],'22100'),coded(bn,None,bn[1],'22100')),(1,2,-1,-1,-1))
  annex=self.annex()
  self.assertIn('for(int index=0;index<items.Length;index++)if(items[index]==value&&data[index]==code){if(found>=0)return -1;found=index;}',annex)
  self.assertIn('if(items==null||data==null||data.Length!=items.Length||String.IsNullOrEmpty(code))return -1;',annex)
 def test_list_mask_is_a_bounded_reported_result(self):
  registry=json.loads((ROOT/'htkk-native-automation-registry.json').read_text())
  self.assertEqual(registry['resultFields']['annex12WebHeadAuthorityListMask'],{'kind':'integer','default':0,'minimum':0,'maximum':511,'activeModes':['gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect']})
  ps=(ROOT/'Get-HtkkSafeGuiReferenceResult.ps1').read_text()
  self.assertIn("$value['annex12WebHeadAuthorityListMask'] -gt 511",ps)
  self.assertIn("-and $value['annex12WebHeadAuthorityListMask'] -cne 0){throw 'invalid'}",ps)
  annex=self.annex()
  self.assertIn('"annex12WebHeadAuthorityComboMask","annex12WebHeadAuthorityListMask"};',annex);self.assertIn('annex12WebHeadAuthorityComboMask,annex12WebHeadAuthorityListMask};',annex)
  self.assertEqual((ROOT/'HtkkGtgtAmendmentKhbsInspection.cs').read_text(encoding='utf-8').count('annex12WebHeadAuthorityListMask=0;'),2)
  self.assertEqual(1|2|4|8|16|32|64|128|256,511)

if __name__=='__main__':unittest.main()
