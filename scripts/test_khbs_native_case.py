"""Offline contracts of the KHBS (kê khai bổ sung lần 1) native case; synthetic, never Windows evidence."""
import base64,copy,datetime,hashlib,importlib.util,json,pathlib,re,tempfile,unittest,urllib.error
import xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).parent
_git_spec=importlib.util.spec_from_file_location('khbs_output_git',pathlib.Path(__file__).with_name('git_test_support.py'));gits=importlib.util.module_from_spec(_git_spec);_git_spec.loader.exec_module(gits);GIT=gits.Git()
def load(name,file):
 spec=importlib.util.spec_from_file_location(name,ROOT/file);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
cases=load('khbs_case_registry','htkk_native_cases.py')
w=load('khbs_web_input','fetch-htkk-web-input.py')
f=load('khbs_web_input_fixtures','test_htkk_web_input.py')
CASE='01GTGT-khbs-zero-to-sale10-M10-2026';CASE2='01GTGT-khbs-sale5-to-sale10-M09-2026';CASE3='01GTGT-khbs-lan2-sale10-M10-2026';CASE4='01GTGT-khbs-annex12-capture-M10-2026';CASE5='01GTGT-khbs-annex12-lan2-changed-M10-2026';WIDE=('01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026');MODE='gtgt-amendment-khbs-inspect'
# Cases 12-15: the quarterly captures (quý 3/2026, lần 1 and lần 2) and the two display-rounding 01-2 captures (lần 1, lần 2).
Q3='01GTGT-khbs-zero-to-sale10-Q3-2026';Q3L2='01GTGT-khbs-lan2-sale10-Q3-2026';ROUND='01GTGT-khbs-annex12-round-M10-2026';ROUND2='01GTGT-khbs-annex12-lan2-round-M10-2026'
# Cases 16-20 (non-gating): bổ sung lần 1 on a lần đầu with 01-2 ([11] changed, a plant added), case 4 on quý 3/2026, and the
# negative display-rounding pair (lần 1 with three plants, lần 2 on its exact file).
LAN1='01GTGT-khbs-annex12-lan1-ct11-M10-2026';LAN1ADD='01GTGT-khbs-annex12-lan1-add-plant-M10-2026';Q3ANNEX='01GTGT-khbs-annex12-capture-Q3-2026';ROUND3='01GTGT-khbs-annex12-round3-M10-2026';NEGROUND='01GTGT-khbs-annex12-lan2-neg-round-M10-2026'
# Cases 21-23 (non-gating, htkk_web issue 422): case 4 on M09/2026 (a late month with 01-2), case 8 on M09/2026 on case 21's file
# (one Muc_I.2 row, ct3b 360), and case 8 on M10/2026 with [40] unchanged (Muc_I.1 [10] 0 with a Muc_I.2 total).
M09CAP='01GTGT-khbs-annex12-capture-M09-2026';M09CT10='01GTGT-khbs-annex12-lan2-ct10-M09-2026';ZEROCT10='01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026'
LATE=(M09CAP,M09CT10,ZEROCT10)
# Case 24 (non-gating, htkk_web issue 422): case 4 with plant 2 in another tỉnh (Bắc Ninh).
OTHERPROV='01GTGT-khbs-annex12-other-province-M10-2026'
# Case 25: negative amounts on 01-1/KHBS (case 1's flow, B1 of purchases only).
NEGATIVE='01GTGT-khbs-negative-zero-to-purchase-M10-2026'
NEW=(Q3,Q3L2,ROUND,ROUND2,LAN1,LAN1ADD,Q3ANNEX,ROUND3,NEGROUND)+LATE+(OTHERPROV,NEGATIVE)
out=load('khbs_native_output_publisher','publish-htkk-khbs-native-output.py')
TODAY=datetime.date(2026,11,20);SOURCE,ARTIFACT,BUILDER_SHA='a'*40,'b'*40,'c'*40
def source(name):return (ROOT/name).read_text(encoding='utf-8')

class Registry(unittest.TestCase):
 def test_one_non_gating_582_case_with_its_own_driver_and_amendment_order(self):
  self.assertEqual(cases.KHBS_CASES,(CASE,CASE2,CASE3,CASE4,CASE5)+WIDE+NEW);c=cases.CASES[CASE];a=cases.ADAPTERS[c['adapterId']]
  self.assertIs(c['releaseGate'],False);self.assertEqual(cases.htkk_version(CASE),'5.8.2');self.assertEqual(cases.driver(CASE),MODE)
  self.assertEqual((a['producer'],a['privacyValidator'],a['menuId'],a['xmlVersion']),('scripts/generate-htkk-web-khbs-reference.mjs','gtgt-khbs-v1','D1','2.8.3'))
  self.assertEqual(c['unit']['amendmentOrder'],1);self.assertEqual(c['unit']['annexes'],[])
  # amendmentOrder 1 is reserved to this adapter; every other case stays a first declaration.
  self.assertTrue(all(x['unit']['amendmentOrder']==0 for id,x in cases.CASES.items() if id not in (CASE,CASE2,CASE3,CASE4,CASE5)+WIDE+NEW+cases.NTNN_KHBS_CASES))
  # Case 3: bổ sung lần 2 (amendmentOrder 2, its own adapter), non-gating, on the same driver.
  c3=cases.CASES[CASE3];self.assertEqual((c3['adapterId'],c3['unit']['amendmentOrder'],c3['unit']['periodValue'],c3['releaseGate']),('01-gtgt-2.8.3-khbs-lan2',2,'10/2026',False));self.assertEqual(cases.driver(CASE3),MODE)
  self.assertEqual(cases.status_context(CASE),'htkk-native/khbs-zero-to-sale10@htkk582')
  # Case 2: non-gating too, M09/2026 (positive late days), same adapter and driver, its own branches and status.
  c2=cases.CASES[CASE2];self.assertIs(c2['releaseGate'],False);self.assertEqual(cases.htkk_version(CASE2),'5.8.2');self.assertEqual(cases.driver(CASE2),MODE)
  self.assertEqual((c2['adapterId'],c2['unit']['periodType'],c2['unit']['periodValue'],c2['unit']['amendmentOrder']),('01-gtgt-2.8.3-khbs','month','09/2026',1))
  self.assertEqual(cases.status_context(CASE2),'htkk-native/khbs-sale5-to-sale10@htkk582')
  self.assertEqual(cases.TRUSTED_ADAPTERS['01-gtgt-2.8.3']['periods']['month'],('10/2026',))
 def test_registry_mode_is_bounded_and_retains_no_raw_output(self):
  registry=json.loads(source('htkk-native-automation-registry.json'));meta=registry['modes'][MODE]
  self.assertEqual((meta['terminalStage'],meta['privateArtifactPolicy'],meta['contextPolicy']),('gtgt-amendment-khbs-inspected','raw-khbs-reexport','htkk-native/case'))
  fields=registry['resultFields']
  for key,field in fields.items():
   if key.startswith('khbs'):self.assertEqual(field['activeModes'],[MODE])
  self.assertEqual(fields['amendmentLifecycleVerified']['activeModes'],[])
  self.assertEqual(fields['khbsOpenMainState']['maximum'],3);self.assertIn(CASE2,fields['webCaseId']['values'])
  # The D1 publisher never takes a KHBS case; only the KHBS publisher retains them, on their own output branches.
  output=load('khbs_native_output','publish-htkk-web-native-output.py');self.assertNotIn(CASE,output.BRANCHES);self.assertNotIn(CASE2,output.BRANCHES)
  self.assertEqual(out.BRANCHES,{CASE:'gtgt-web-native-khbs-zero-to-sale10-output',CASE2:'gtgt-web-native-khbs-sale5-to-sale10-output',CASE3:'gtgt-web-native-khbs-lan2-sale10-output',CASE4:'gtgt-web-native-khbs-annex12-capture-output',CASE5:'gtgt-web-native-khbs-annex12-lan2-changed-output',**{case:'gtgt-web-native-khbs-annex12-lan2-'+case.split('-lan2-')[1][:-len('-M10-2026')]+'-output' for case in WIDE},
   Q3:'gtgt-web-native-khbs-q3-zero-to-sale10-output',Q3L2:'gtgt-web-native-khbs-q3-lan2-sale10-output',ROUND:'gtgt-web-native-khbs-annex12-round-output',ROUND2:'gtgt-web-native-khbs-annex12-lan2-round-output',
   LAN1:'gtgt-web-native-khbs-annex12-lan1-ct11-output',LAN1ADD:'gtgt-web-native-khbs-annex12-lan1-add-plant-output',Q3ANNEX:'gtgt-web-native-khbs-q3-annex12-capture-output',ROUND3:'gtgt-web-native-khbs-annex12-round3-output',NEGROUND:'gtgt-web-native-khbs-annex12-lan2-neg-round-output',
   M09CAP:'gtgt-web-native-khbs-annex12-capture-m09-output',M09CT10:'gtgt-web-native-khbs-annex12-lan2-ct10-m09-output',ZEROCT10:'gtgt-web-native-khbs-annex12-lan2-zero-ct10-output',
   OTHERPROV:'gtgt-web-native-khbs-annex12-other-province-output',NEGATIVE:'gtgt-web-native-khbs-negative-zero-to-purchase-output'})

class SecondCase(unittest.TestCase):
 """Case 2: non-zero C0, a decrease at 5% (negative chênh lệch), M09/2026 with 24 late days."""
 def setUp(self):self.body=f.sale_fixture(CASE2);self.manifest=f.case_manifest(self.body,CASE2)
 def test_exact_fixed_input_with_late_interest_and_negative_rows(self):
  result=w.validate_web_xml(self.body,case_id=CASE2,manifest=self.manifest);self.assertEqual(result['amendmentTaxLeafCount'],296)
  text=self.body.decode()
  for fragment in ('<ct3a_2>24</ct3a_2>','<ct3b>1440</ct3b>','<ct06>-2000000</ct06>','<ct06>-100000</ct06>','<tongCong_ct10>200000</tongCong_ct10>','<kyKKhai>09/2026</kyKKhai>','<kyKKhaiDenNgay>30/09/2026</kyKKhaiDenNgay>'):self.assertIn(fragment,text)
  self.assertEqual(w.khbs.manifest_fields(CASE2)['expected']['ct3a_2'],'24');self.assertEqual(w.khbs.money(CASE2)['ct40'],'400000')
 def test_period_interest_rows_and_money_are_pinned(self):
  for before,after in (('<ct3a_2>24</ct3a_2>','<ct3a_2>23</ct3a_2>'),('<ct3b>1440</ct3b>','<ct3b>1441</ct3b>'),('<ct06>-2000000</ct06>','<ct06>2000000</ct06>'),
                       ('<kyKKhai>09/2026</kyKKhai>','<kyKKhai>10/2026</kyKKhai>'),('<kyKKhaiTuNgay>01/09/2026</kyKKhaiTuNgay>','<kyKKhaiTuNgay>01/10/2026</kyKKhaiTuNgay>'),('<ct32>4000000</ct32>','<ct32>1000000</ct32>')):
   text=self.body.decode();self.assertIn(before,text,before)
   for count in (1,text.count(before)):
    with self.subTest(before=before,count=count),self.assertRaises(w.InputError):w.validate_web_xml(text.replace(before,after,count).encode(),case_id=CASE2,manifest=self.manifest)
  # The M09 header only projects for this case; the cases cannot be swapped.
  with self.assertRaises(w.InputError):w.validate_web_xml(self.body,case_id=CASE)
  with self.assertRaises(w.InputError):w.validate_web_xml(f.sale_fixture(CASE),case_id=CASE2)
 def test_driver_types_the_fixed_c0_and_checks_it_on_the_sheet_and_in_the_saved_file(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs')
  self.assertIn('private const string KhbsSale5WebCaseId="01GTGT-khbs-sale5-to-sale10-M09-2026";',text);self.assertIn('KhbsSale5LeafTarget=296',text)
  self.assertIn('new decimal[]{0,0,0,0,0,0,0,3000000,200000,0,2000000,100000,1000000,100000,0,3000000,200000,200000,0,0,0,200000,0,200000,0,0,0}',text)
  self.assertIn('EditOriginalGtgtCase(grid,sheet,46,9,"2000000",HtkkAutomationStage.GtgtCaseEditing)',text);self.assertIn('EditOriginalGtgtCase(grid,sheet,47,9,"1000000",HtkkAutomationStage.GtgtCaseEditing)',text)
  self.assertIn('private string PeriodMonth(){return KhbsNonzeroOriginal()||KhbsAnnexM09Case()?"09":"10";}',text)
  sheet=source('HtkkGtgtPeriodAndSheet.cs')
  self.assertIn('if(KhbsMode())fixedInput=KhbsNonzeroOriginal()&&column==9&&((webCaseEditCount==0&&row==46&&value=="2000000")||(webCaseEditCount==1&&row==47&&value=="1000000"));',sheet)
  self.assertIn('if(matched&&AmendmentInspectionMode()){if(amendmentPriorSaveInvoked)return;if(KhbsNonzeroOriginal()&&!PrepareKhbsOriginal(forms[0],grid,sheet))return;if(KhbsLan1ExistingCase()){PrepareKhbsOriginalImport(forms[0],grid,sheet);return;}StartOriginalAmendmentPriorSave(forms[0],grid,sheet);return;}',sheet)
  self.assertIn('SetText(period,"mskMonth",PeriodMonth())',sheet);self.assertNotIn('SetText(period,"mskMonth","10")',sheet)
  prior=source('HtkkGtgtAmendmentInspection.cs')
  self.assertIn('!(KhbsTypedOrImportedOriginal()?khbsOriginalMoneyMatched:gtgtZero)',prior);self.assertIn('if(!PriorSavedMoneyExpected()||amendmentPriorSavedMoneyCount!=27)throw new InvalidOperationException();',prior)
  opened=source('HtkkGtgtAmendmentOpenInspection.cs')
  self.assertIn('==(QuarterPeriod()?PeriodQuarter():PeriodMonth())&&',opened);self.assertIn('if(mainState==0||(!KhbsNonzeroOriginal()&&!(KhbsLan2Case()&&khbsRound==2)&&!KhbsLan1ExistingCase()&&mainState!=1)',opened)
  # The month and the saved-file name change only for case 2; every other driver keeps M10/2026.
  self.assertNotIn('"Thang"),CultureInfo.InvariantCulture)=="10"',opened+sheet)

class PostSave(unittest.TestCase):
 """Run 43367487266: case 2 saved the exact non-zero C0 and then waited at gtgt-original-declaration-save-success."""
 def test_post_save_wait_is_bounded_diagnosed_and_ends_with_its_own_terminal(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs');registry=json.loads(source('htkk-native-automation-registry.json'))
  self.assertIn('int mask=(amendmentPriorOwner.Visible?0:1)|(amendmentPriorOwner.Enabled?0:2)|(amendmentPriorGrid.Visible?0:4)|(amendmentPriorGrid.Enabled?0:8)|(OriginalMessageVisible()?16:0)|((bool)dirty.GetValue(amendmentPriorOwner)?32:0);',text)
  self.assertIn('if(khbsPostSaveClock.Elapsed.TotalSeconds>=30){finished=true;SetStage(HtkkAutomationStage.GtgtAmendmentKhbsPostSaveTimeout);',text)
  self.assertEqual(registry['resultFields']['khbsPostSaveWaitMask']['maximum'],127)
  for key in ('khbsPostSaveWaitMask','khbsDirtyAfterSave','khbsDiscardPromptAnswered'):self.assertEqual(registry['resultFields'][key]['activeModes'],[MODE])
  self.assertIn('gtgt-amendment-khbs-post-save-timeout',{s['id'] for s in registry['stages']})
  self.assertIn("'gtgt-amendment-khbs-post-save-timeout'",source('generate-native-automation-registry.py'))
  self.assertIn('if(KhbsMode()&&!KhbsPostSaveReady())return;',source('HtkkGtgtAmendmentInspection.cs'))
 def test_only_case_two_may_close_through_the_original_discard_prompt(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs')
  # Dirty alone (mask 32), stable for 2 s, the exact C0 vector still on the sheet, and only for the non-zero C0 case.
  # Cases 16-17 (the imported C0, its sale10 vector) take the same bounded path.
  self.assertIn('if(mask==32&&KhbsTypedOrImportedOriginal()&&khbsPostSaveClock.Elapsed.TotalSeconds>=2){',text)
  self.assertIn('if(gtgtEmptyMoney!=0||!KhbsOriginalVectorMatched(amendmentPriorSheet))throw new InvalidOperationException();',text)
  self.assertIn('private bool KhbsTypedOrImportedOriginal(){return KhbsNonzeroOriginal()||KhbsLan1ExistingCase();}',text)
  self.assertIn('private bool KhbsOriginalVectorMatched(object sheet){return KhbsNonzeroOriginal()?KhbsOriginalVector(sheet):KhbsLan1ExistingCase()&&KhbsB1Vector(sheet);}',text)
  # Pinned 0013 text and the style-6 "Không" button (cmd_No); no other answer is possible.
  self.assertIn('text!="Có muốn ghi lại thông tin thay đổi không?"||buttons.Length!=1||CountVisibleButtons(message)!=3',text)
  self.assertIn('no.Text.Replace("&",String.Empty).Trim()!="Không"',text);self.assertNotIn('"btn_1"',text);self.assertNotIn('"btn_3"',text)
  opened=source('HtkkGtgtAmendmentOpenInspection.cs')
  self.assertIn('System.Windows.Forms.Timer prompt=khbsDirtyAfterSave?StartKhbsDiscardPromptWatcher():null;',opened)
  self.assertIn('((bool)dirty.GetValue(amendmentPriorOwner)&&!khbsDirtyAfterSave)',opened)
  # The probe accepts the path for case 2 only; case 1 still needs the cleared flag and no dirty path.
  line=next(l for l in source('probe-htkk-windows.ps1').splitlines() if "if($GuiAutomation -eq 'gtgt-amendment-khbs-inspect'){$matched=" in l)
  self.assertIn("{$lastGui.amendmentPriorDirtyCleared -or ($lastGui.khbsDirtyAfterSave -and $lastGui.khbsPostSaveWaitMask -eq 32)}else{$lastGui.amendmentPriorDirtyCleared -and -not $lastGui.khbsDirtyAfterSave}",line)
  # The reopened B1 still requires the C0 file unchanged (same hash as at the save).
  self.assertIn('amendmentOpenPriorUnchanged=amendmentPriorFileFresh&&PriorSavedMoneyExpected()&&',opened)

class SheetWatcherAfterSave(unittest.TestCase):
 """Runs 43367487266 and 43369672859: after the case-2 Ghi the still-ticking sheet watcher re-entered PrepareKhbsOriginal,
 whose guard throws once Ghi was invoked (failureCategory operation-not-established, stage left at save-success)."""
 def test_sheet_watcher_returns_before_any_c0_step_once_ghi_was_invoked(self):
  sheet=source('HtkkGtgtPeriodAndSheet.cs');line=next(l for l in sheet.splitlines() if 'if(matched&&AmendmentInspectionMode()){' in l)
  self.assertLess(line.index('if(amendmentPriorSaveInvoked)return;'),line.index('PrepareKhbsOriginal('))
  self.assertLess(line.index('if(amendmentPriorSaveInvoked)return;'),line.index('StartOriginalAmendmentPriorSave('))
  # The guard itself stays fail-closed for any other caller.
  self.assertIn('if(!KhbsNonzeroOriginal()||amendmentPriorSaveInvoked)throw new InvalidOperationException();',source('HtkkGtgtAmendmentKhbsInspection.cs'))
 def test_success_message_wait_is_bounded_with_its_own_mask_bit(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs');prior=source('HtkkGtgtAmendmentInspection.cs')
  self.assertIn('if(amendmentPriorSaveSuccessAcknowledged||khbsSaveClock.Elapsed.TotalSeconds<60)return true;',text)
  self.assertIn('khbsPostSaveWaitMask|=64;finished=true;SetStage(HtkkAutomationStage.GtgtAmendmentKhbsPostSaveTimeout);',text)
  observe=prior.split('private void ObserveOriginalAmendmentPriorSave(){',1)[1]
  self.assertLess(observe.index('if(KhbsMode()&&!KhbsSaveWaitBounded())return;'),observe.index('foreach(Form form in Application.OpenForms)'))

class Lan2(unittest.TestCase):
 """Case 3: bổ sung lần 2 on the saved bổ sung lần 1 (previous-version web file staged as 01GTGT-prior.xml)."""
 def setUp(self):self.body=f.sale_fixture(CASE3);self.manifest=f.case_manifest(self.body,CASE3);self.prior=f.sale_fixture(CASE)
 def test_input_prior_and_manifest_are_exact(self):
  self.assertEqual(w.names(CASE3),('01GTGT-web.xml','01GTGT-prior.xml','manifest.json'));self.assertEqual(w.names(CASE),('01GTGT-web.xml','manifest.json'))
  self.assertEqual(w.validate_web_xml(self.body,case_id=CASE3,manifest=self.manifest)['amendmentTaxLeafCount'],270)
  self.assertIn('<soLan>2</soLan>',self.body.decode());self.assertEqual(self.manifest['priorCaseId'],CASE)
  files={'01GTGT-web.xml':self.body,'01GTGT-prior.xml':self.prior,'manifest.json':(json.dumps(self.manifest)+'\n').encode()}
  self.assertIsNotNone(w.validate_prior(files,w.validate_manifest(files['manifest.json'])))
  for broken in (self.prior+b' ',f.sale_fixture(CASE2)):
   with self.subTest(size=len(broken)),self.assertRaises(w.InputError):w.validate_prior(dict(files,**{'01GTGT-prior.xml':broken}),self.manifest)
  bad=copy.deepcopy(self.manifest);bad['priorCaseId']=CASE2
  with self.assertRaises(w.InputError):w.validate_manifest(json.dumps(bad).encode())
  # lần 1 files cannot claim soLan 2, and the lần 2 file cannot be relabelled as lần 1.
  with self.assertRaises(w.InputError):w.validate_web_xml(self.body.replace(b'<soLan>2</soLan>',b'<soLan>1</soLan>'),case_id=CASE3,manifest=self.manifest)
  with self.assertRaises(w.InputError):w.validate_web_xml(self.body,case_id=CASE)
  with tempfile.TemporaryDirectory() as temp:
   staged=w.stage(files,temp);self.assertEqual(sorted(p.name for p in staged.iterdir()),['01GTGT-prior.xml','01GTGT-web.xml','manifest.json'])
  with tempfile.TemporaryDirectory() as temp,self.assertRaises(w.InputError):w.stage({k:v for k,v in files.items() if k!='01GTGT-prior.xml'},temp)
 def test_driver_saves_b1_and_reopens_b2_through_original_controls(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs')
  for fragment in ('KhbsPriorB1MonthFileName="bs1_01_GTGT_TT80_CQTQL10129_00_102026_283.xml"','Button save=Named(khbsOwner,"cmdSave") as Button;','"Đã ghi dữ liệu thành công!"',
                   'Button close=Named(khbsOwner,"cmdExit") as Button;','SetText(period,"txtLan","2")','private string KhbsImportPath(){return KhbsImportingPrior()?webPriorPath:webInputPath;}',
                   'if(KhbsImportingPrior()){khbsPriorSummaryAcknowledged=true;khbsPhase="prior-save-ready";','navigationPhase="waiting-main-menu";menuStep=0;SetStage(HtkkAutomationStage.GtgtAmendmentKhbsRound2Opening);',
                   'string saved=khbsPriorFileSha256;InspectKhbsPriorSavedFile();if(khbsPriorFileSha256!=saved)throw new InvalidOperationException();'):self.assertIn(fragment,text)
  self.assertIn('new decimal[]{0,0,0,0,0,0,0,1000000,100000,0,0,0,1000000,100000,0,1000000,100000,100000,0,0,0,100000,0,100000,0,0,0}',text)
  opened=source('HtkkGtgtAmendmentOpenInspection.cs');self.assertNotIn('SetText(',opened)
  self.assertIn('==khbsRound.ToString(CultureInfo.InvariantCulture)&&(KhbsMode()',opened);self.assertIn('(KhbsLan2Case()&&khbsRound==2||KhbsLan1ExistingCase())&&KhbsB1Vector(sheet)?3:0',opened)
  web=source('HtkkWebInputReference.cs');self.assertIn('webPriorPath=host+".web-prior.xml";webPriorSha256=ReadOwnHexSidecar(host+".web-prior.sha256",64);',web)
  self.assertIn('private string RoundtripInputHash(){return KhbsMode()?KhbsImportHash():',web)
  registry=json.loads(source('htkk-native-automation-registry.json'));self.assertEqual(registry['resultFields']['menuClickCount']['modeMaximums'][MODE],9)
  probe=source('probe-htkk-windows.ps1');line=next(l for l in probe.splitlines() if "if($GuiAutomation -eq 'gtgt-amendment-khbs-inspect'){$matched=" in l)
  self.assertIn("{$lastGui.khbsRound -eq 2 -and $lastGui.khbsRound2Opened -and $lastGui.khbsPriorImportSucceeded -and $lastGui.khbsPriorSummaryAcknowledged -and $lastGui.khbsPriorSaveAcknowledged -and $lastGui.khbsPriorFileSaved",line)
  self.assertIn("$priorPath=$hostFull+'.web-prior.xml'",probe);self.assertIn("$manifest.priorCaseId -cne $expectedPriorCase",probe)
  self.assertIn("$expectedPriorCase=if($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-lan2-changed-M10-2026','01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026')){'01GTGT-khbs-annex12-capture-M10-2026'}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-ct10-M09-2026'){'01GTGT-khbs-annex12-capture-M09-2026'}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-round-M10-2026'){'01GTGT-khbs-annex12-round-M10-2026'}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-neg-round-M10-2026'){'01GTGT-khbs-annex12-round3-M10-2026'}elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-lan1-ct11-M10-2026','01GTGT-khbs-annex12-lan1-add-plant-M10-2026')){'01GTGT-annex12-two-plants-nonzero-M10-2026'}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-lan2-sale10-Q3-2026'){'01GTGT-khbs-zero-to-sale10-Q3-2026'}else{'01GTGT-khbs-zero-to-sale10-M10-2026'}",probe)

class Annex12Capture(unittest.TestCase):
 """Case 4: oracle capture of HTKK's KHBS annex handling (C0 without annex, B1 adds the proven two-plant 01-2 annex)."""
 def setUp(self):self.body=f.sale_fixture(CASE4);self.manifest=f.case_manifest(self.body,CASE4)
 def test_registry_input_and_exact_annex_contract(self):
  c=cases.CASES[CASE4];self.assertEqual((c['adapterId'],c['unit']['annexes'],c['unit']['amendmentOrder'],c['releaseGate']),('01-gtgt-2.8.3-khbs-annex12',['01-2/GTGT'],1,False))
  self.assertEqual(w.khbs.annex12_case(CASE4),'01GTGT-annex12-two-plants-nonzero-M10-2026');self.assertIsNone(w.khbs.annex12_case(CASE))
  self.assertEqual(w.validate_web_xml(self.body,case_id=CASE4,manifest=self.manifest)['amendmentTaxLeafCount'],504)
  text=self.body.decode();self.assertLess(text.index('<PLuc_01_2_GTGT>'),text.index('<PL01_KHBS>'))
  for before,after in (('NHA MAY GIA LAP 2 - KHONG NOP','PRIVATE PLANT'),('<ct11>66.67</ct11>','<ct11>66.68</ct11>'),('<ct3>100000</ct3>','<ct3>100001</ct3>')):
   self.assertIn(before,text,before)
   with self.subTest(before=before),self.assertRaises(w.InputError):w.validate_web_xml(text.replace(before,after,1).encode(),case_id=CASE4,manifest=self.manifest)
  # The KHBS-only cases never accept an annex, and the capture file is not case 1's.
  with self.assertRaises(w.InputError):w.validate_web_xml(self.body,case_id=CASE)
  with self.assertRaises(w.InputError):w.validate_web_xml(f.sale_fixture(CASE),case_id=CASE4)
 def test_driver_selects_the_annex_restores_the_head_cqt_then_summarises(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs')
  for fragment in ('private const string KhbsAnnex12CaptureCaseId="01GTGT-khbs-annex12-capture-M10-2026";','KhbsAnnex12CaptureLeafTarget=504','khbsPhase=KhbsAnnexCase()?"annex-restore":"summary-ready";',
                   'if(!InspectOriginalImportedAnnex12(grids[0]))','RestoreImportedAnnex12HeadAuthorities();\n    if(!annex12WebHeadAuthorityRestored)throw new InvalidOperationException();'.replace('\\n','\n')):self.assertIn(fragment,text)
  self.assertIn('else if(Annex12InspectionMode()||KhbsAnnexCase()&&AmendmentReopening()||KhbsLan1ExistingCase()&&!AmendmentReopening())SelectOriginalAnnex12(annex,annexSheet);',source('HtkkGtgtPeriodAndSheet.cs'))
  self.assertIn('!(KhbsAnnexCase()?periodAnnex12Matched&&annexSelected==1:periodNoAnnexMatched&&annexSelected==0)',source('HtkkGtgtAmendmentOpenInspection.cs'))
  self.assertIn('bool two=Annex12WebTwoPlantsCase()||KhbsAnnexCase()||DeclarationKhbsAnnex12Case();',source('HtkkGtgtAnnex12ExportInspection.cs'))
  probe=source('probe-htkk-windows.ps1');line=next(l for l in probe.splitlines() if "if($GuiAutomation -eq 'gtgt-amendment-khbs-inspect'){$matched=" in l)
  self.assertIn("{$lastGui.annexSelectedCount -eq 1 -and $lastGui.annex12WebImportSheetMatched -and $lastGui.annex12WebHeadAuthorityRestored}else{-not $lastGui.annex12WebHeadAuthorityRestored}",line)
  # The common period predicate takes the annex period for this case only (run 43437157891 matched the whole tree but was
  # refused on periodNoAnnexMatched); every other KHBS case still requires the no-annex period.
  period=next(l for l in probe.splitlines() if "'gtgt-amendment-khbs-inspected'" in l and 'periodNoAnnexMatched' in l)
  self.assertIn("elseif($GuiAutomation -eq 'gtgt-amendment-khbs-inspect' -and $env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-capture-M10-2026','01GTGT-khbs-annex12-lan2-changed-M10-2026','01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026','01GTGT-khbs-annex12-round-M10-2026','01GTGT-khbs-annex12-lan2-round-M10-2026','01GTGT-khbs-annex12-lan1-ct11-M10-2026','01GTGT-khbs-annex12-lan1-add-plant-M10-2026','01GTGT-khbs-annex12-capture-Q3-2026','01GTGT-khbs-annex12-round3-M10-2026','01GTGT-khbs-annex12-lan2-neg-round-M10-2026','01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026','01GTGT-khbs-annex12-other-province-M10-2026')){$lastGui.periodAnnex12Matched -and -not $lastGui.periodNoAnnexMatched}else{$lastGui.periodNoAnnexMatched})",period)
  self.assertEqual((period.count('01GTGT-khbs-annex12-capture-M10-2026'),period.count('01GTGT-khbs-annex12-lan2-changed-M10-2026')),(1,1))
 def test_capture_output_is_retained_with_catalogue_and_joined_key_texts_only(self):
  web=self.body;native=native_of(web)
  # HTKK's annex group texts: a stripped catalogue caption and a ' - ' joined row key of input values are retainable;
  extra=native.replace(b'<ct3_ten>H\xc3\xa0ng h\xc3\xb3a, d\xe1\xbb\x8bch v\xe1\xbb\xa5 b\xc3\xa1n ra ch\xe1\xbb\x8bu thu\xe1\xba\xbf gi\xc3\xa1 tr\xe1\xbb\x8b gia t\xc4\x83ng - Gi\xc3\xa1 tr\xe1\xbb\x8b HHDV</ct3_ten>','<ct3_ten>Số thuế phải nộp [12]=[11]x [10]</ct3_ten>'.encode(),1)
  extra=extra.replace(b'<ct3_2_ten />',('<ct3_2_ten>NHA MAY GIA LAP 2 - KHONG NOP - 99997 - Phường Sơn Tây - Thành phố Hà Nội</ct3_2_ten>').encode(),1)
  self.assertNotEqual(extra,native)
  self.assertTrue(out.validate_native(extra,web,CASE4,TODAY,'5.8.2')['privacyValuesVerified'])
  # ... but not for another case, and never an unknown piece.
  with self.assertRaises(out.OutputError):out.validate_native(extra,f.sale_fixture(CASE),CASE,TODAY,'5.8.2')
  with self.assertRaises(out.OutputError):out.validate_native(extra.replace('Phường Sơn Tây'.encode(),b'PRIVATE WARD',1),web,CASE4,TODAY,'5.8.2')
  # An expected mismatch is still published, with its bounded comparison.
  fetch,calls=self.fake_api(web,self.manifest) if False else NativeOutput.fake_api(NativeOutput(),web,self.manifest)
  status=out.publish(extra,NativeOutput.provenance(NativeOutput(),web,extra,CASE4,False,32,504,1),'token',fetch,TODAY,version='5.8.2')
  self.assertEqual((status['status'],status['allTaxValuesMatched']),('published',False))

class Annex12Lan2Changed(unittest.TestCase):
 """Case 5: oracle capture of a CHANGED allocation in bổ sung lần 2 (prior = case 4's B1, B2 moves plant 1's [11] to 40/60)."""
 def setUp(self):self.body=f.sale_fixture(CASE5);self.manifest=f.case_manifest(self.body,CASE5)
 def test_registry_prior_and_exact_variant_annex_contract(self):
  c=cases.CASES[CASE5];self.assertEqual((c['adapterId'],c['unit']['annexes'],c['unit']['amendmentOrder'],c['releaseGate'],cases.case_version(c)),('01-gtgt-2.8.3-khbs-annex12-lan2',['01-2/GTGT'],2,False,'5.8.2'))
  self.assertEqual((w.khbs.prior_case(CASE5),w.khbs.annex12_case(CASE5),w.khbs.tax_leaves(CASE5)),(CASE4,'01GTGT-annex12-two-plants-changed-khbs-lan2',465))
  # The changed annex is a variant only a KHBS case carries, never a native annex case of its own.
  self.assertFalse(w.annex12.is_case('01GTGT-annex12-two-plants-changed-khbs-lan2'));self.assertNotIn('01GTGT-annex12-two-plants-changed-khbs-lan2',cases.ANNEX12_CASES)
  self.assertEqual(w.validate_web_xml(self.body,case_id=CASE5,manifest=self.manifest)['amendmentTaxLeafCount'],465)
  text=self.body.decode();self.assertIn('<soLan>2</soLan>',text);self.assertLess(text.index('<PLuc_01_2_GTGT>'),text.index('<PL01_KHBS>'))
  for before,after in (('<ct11>40.00</ct11>','<ct11>33.33</ct11>'),('<ct11>60.00</ct11>','<ct11>66.67</ct11>'),('<ct32>1500000</ct32>','<ct32>1000000</ct32>')):
   self.assertIn(before,text,before)
   with self.subTest(before=before),self.assertRaises(w.InputError):w.validate_web_xml(text.replace(before,after,1).encode(),case_id=CASE5,manifest=self.manifest)
  # Neither the capture B1 nor the unchanged annex is accepted as the B2, and the B2 is not the capture case.
  with self.assertRaises(w.InputError):w.validate_web_xml(f.sale_fixture(CASE4),case_id=CASE5)
  with self.assertRaises(w.InputError):w.validate_web_xml(self.body,case_id=CASE4)
 def test_driver_runs_the_lan2_flow_with_the_annex_in_both_rounds(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs')
  for fragment in ('private const string KhbsAnnex12Lan2CaseId="01GTGT-khbs-annex12-lan2-changed-M10-2026";','private const int KhbsAnnex12Lan2LeafTarget=465;',
                   'private bool KhbsLan2Case(){return KhbsMode()&&webInputVerified&&KhbsLan2CaseId(webCaseId);}','private static bool KhbsLan2CaseId(string id){return id==KhbsLan2WebCaseId||id==KhbsAnnex12Lan2CaseId||KhbsAnnexWideCaseId(id)||id==KhbsQ3Lan2WebCaseId||id==KhbsAnnex12Lan2RoundCaseId||id==KhbsAnnex12Lan2NegRoundCaseId;}',
                   'private bool KhbsAnnexCase(){return KhbsMode()&&webInputVerified&&(webCaseId==KhbsAnnex12CaptureCaseId||webCaseId==KhbsAnnex12Lan2CaseId||KhbsAnnexWideCaseId(webCaseId)||webCaseId==KhbsAnnex12RoundCaseId||webCaseId==KhbsAnnex12Lan2RoundCaseId||KhbsLan1ExistingCaseId(webCaseId)||webCaseId==KhbsAnnex12Q3CaptureCaseId||webCaseId==KhbsAnnex12Round3CaseId||webCaseId==KhbsAnnex12Lan2NegRoundCaseId||webCaseId==KhbsAnnex12CaptureM09CaseId||webCaseId==KhbsAnnex12OtherProvinceCaseId);}',
                   'return KhbsAnnexLan2Case()&&khbsRound==2||webCaseId==KhbsAnnex12Lan1Ct11CaseId&&!khbsC0Import?new decimal[]{40m,60m}:new decimal[]{33.33m,66.67m};',
                   'if(KhbsAnnexLan2Case()){annex12SelectionActionCount=0;annexSelected=0;periodAnnex12Matched=false;annex12WebImportSheetMatched=false;annex12WebHeadAuthorityRestored=false;',
                   'id==KhbsAnnex12Lan2CaseId?KhbsAnnex12Lan2LeafTarget:KhbsAnnexWideCaseId(id)?KhbsAnnexWideLeafTarget(id):id==KhbsQ3WebCaseId?KhbsQ3LeafTarget:id==KhbsQ3Lan2WebCaseId?KhbsQ3Lan2LeafTarget:id==KhbsAnnex12RoundCaseId?KhbsAnnex12RoundLeafTarget:id==KhbsAnnex12Lan2RoundCaseId?KhbsAnnex12Lan2RoundLeafTarget:id==KhbsAnnex12Lan1Ct11CaseId?KhbsAnnex12Lan1Ct11LeafTarget:id==KhbsAnnex12Lan1AddPlantCaseId?KhbsAnnex12Lan1AddPlantLeafTarget:id==KhbsAnnex12Q3CaptureCaseId?KhbsAnnex12Q3CaptureLeafTarget:id==KhbsAnnex12Round3CaseId?KhbsAnnex12Round3LeafTarget:id==KhbsAnnex12Lan2NegRoundCaseId?KhbsAnnex12Lan2NegRoundLeafTarget:id==KhbsAnnex12CaptureM09CaseId?KhbsAnnex12CaptureM09LeafTarget:id==KhbsAnnex12OtherProvinceCaseId?KhbsAnnex12OtherProvinceLeafTarget:id==KhbsNegativeWebCaseId?KhbsNegativeLeafTarget:KhbsLeafTarget','CompareKhbs(input,output,KhbsCaseLeafTarget(webCaseId),'):self.assertIn(fragment,text)
  self.assertIn('new decimal[][]{KhbsAnnexCase()?KhbsAnnexFirstPlantPercentages():DeclarationKhbsAnnex12Case()?HtkkDeclarationCasePlans.KhbsAnnex12FirstPlantPercentages(webCaseId,declarationKhbsRound):new decimal[]{33.33m,66.67m},new decimal[]{50m,25m,25m}}',source('HtkkGtgtAnnex12ExportInspection.cs'))
  period=source('HtkkGtgtPeriodAndSheet.cs')
  self.assertIn('if((KhbsAnnexLan2Case()&&khbsRound==2||KhbsLan1ExistingCase())&&AmendmentReopening()&&annexSelected==1&&OriginalAnnex12RowSelected(annexSheet)){periodAnnex12Matched=true;periodNoAnnexMatched=false;Record();}',period)
  web=source('HtkkWebInputReference.cs');self.assertIn('if(KhbsMode()&&(KhbsLan2CaseId(webCaseId)||KhbsLan1ExistingCaseId(webCaseId))){',web)
  probe=source('probe-htkk-windows.ps1');line=next(l for l in probe.splitlines() if "if($GuiAutomation -eq 'gtgt-amendment-khbs-inspect'){$matched=" in l)
  for fragment in ("elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-changed-M10-2026'){465}",
                   "$(if($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-lan2-sale10-M10-2026','01GTGT-khbs-annex12-lan2-changed-M10-2026','01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026','01GTGT-khbs-lan2-sale10-Q3-2026','01GTGT-khbs-annex12-lan2-round-M10-2026','01GTGT-khbs-annex12-lan2-neg-round-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026')){$lastGui.khbsRound -eq 2",
                   "$(if($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-capture-M10-2026','01GTGT-khbs-annex12-lan2-changed-M10-2026','01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026','01GTGT-khbs-annex12-round-M10-2026','01GTGT-khbs-annex12-lan2-round-M10-2026','01GTGT-khbs-annex12-lan1-ct11-M10-2026','01GTGT-khbs-annex12-lan1-add-plant-M10-2026','01GTGT-khbs-annex12-capture-Q3-2026','01GTGT-khbs-annex12-round3-M10-2026','01GTGT-khbs-annex12-lan2-neg-round-M10-2026','01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026','01GTGT-khbs-annex12-other-province-M10-2026')){$lastGui.annexSelectedCount -eq 1"):self.assertIn(fragment,line)
  self.assertIn("elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-changed-M10-2026'){210}",probe)

class Annex12Wide(unittest.TestCase):
 """Cases 6-11: oracle captures of the WIDER annex scope in bổ sung lần 2 (prior = case 4's B1; B2 = an annex variant: plant 3
 added, plant 2 removed, plant 2's rows 2-3 at a second place, plant 2's [10] 3 -> 4). The web fragments are htkk_web's static
 reading, so a mismatch is possible; the raw export is retained."""
 SPEC={WIDE[0]:('01GTGT-annex12-add-plant-khbs-lan2',527,'<ma_nhaMay>99996</ma_nhaMay>','<ma_nhaMay>99995</ma_nhaMay>'),
       WIDE[1]:('01GTGT-annex12-remove-plant-khbs-lan2',362,'<ct13>7</ct13>','<ct13>10</ct13>'),
       WIDE[2]:('01GTGT-annex12-two-places-khbs-lan2',478,'<ma_xa>10131091</ma_xa>','<ma_xa>10129087</ma_xa>'),
       WIDE[3]:('01GTGT-annex12-ct10-khbs-lan2',452,'<ct10_a>4</ct10_a>','<ct10_a>3</ct10_a>'),
       WIDE[4]:('01GTGT-annex12-equal-rows-khbs-lan2',424,'<ct13>10</ct13>','<ct13>11</ct13>'),
       WIDE[5]:('01GTGT-annex12-display-same-khbs-lan2',465,'<ct11>35.00</ct11>','<ct11>33.33</ct11>')}
 def test_registry_prior_and_exact_variant_annex_contract(self):
  self.assertEqual(set(self.SPEC),set(WIDE))
  for case,(variant,leaves,marker,other) in self.SPEC.items():
   with self.subTest(case=case):
    c=cases.CASES[case];self.assertEqual((c['adapterId'],c['unit']['annexes'],c['unit']['amendmentOrder'],c['releaseGate'],cases.case_version(c)),('01-gtgt-2.8.3-khbs-annex12-lan2',['01-2/GTGT'],2,False,'5.8.2'))
    self.assertEqual((w.khbs.prior_case(case),w.khbs.annex12_case(case),w.khbs.tax_leaves(case)),(CASE4,variant,leaves))
    self.assertFalse(w.annex12.is_case(variant));self.assertNotIn(variant,cases.ANNEX12_CASES)
    body=f.sale_fixture(case);manifest=f.case_manifest(body,case);text=body.decode()
    self.assertEqual(w.validate_web_xml(body,case_id=case,manifest=manifest)['amendmentTaxLeafCount'],leaves)
    self.assertIn('<soLan>2</soLan>',text);self.assertLess(text.index('<PLuc_01_2_GTGT>'),text.index('<PL01_KHBS>'))
    for before,after in ((marker,other),('<ct32>1500000</ct32>','<ct32>1000000</ct32>')):
     self.assertIn(before,text,before)
     with self.assertRaises(w.InputError):w.validate_web_xml(text.replace(before,after,1).encode(),case_id=case,manifest=manifest)
    # Neither the capture B1 nor case 5's B2 is accepted for this case, and this B2 is not case 5's.
    with self.assertRaises(w.InputError):w.validate_web_xml(f.sale_fixture(CASE4),case_id=case)
    with self.assertRaises(w.InputError):w.validate_web_xml(f.sale_fixture(CASE5),case_id=case)
    with self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=CASE5)
 def test_driver_expects_each_variant_in_round_2_and_the_capture_b1_in_round_1(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs')
  for case,(variant,leaves,marker,other) in self.SPEC.items():self.assertIn('="'+case+'";',text);self.assertIn('LeafTarget='+str(leaves)+';',text)
  for fragment in ('private static bool KhbsAnnexWideCaseId(string id){return id==KhbsAnnex12AddPlantCaseId||id==KhbsAnnex12RemovePlantCaseId||id==KhbsAnnex12TwoPlacesCaseId||KhbsCt10AnnexCaseId(id)||id==KhbsAnnex12EqualRowsCaseId||id==KhbsAnnex12DisplaySameCaseId;}',
                   'private bool KhbsAnnexLan2Case(){return KhbsMode()&&webInputVerified&&(webCaseId==KhbsAnnex12Lan2CaseId||KhbsAnnexWideCaseId(webCaseId)||webCaseId==KhbsAnnex12Lan2RoundCaseId||webCaseId==KhbsAnnex12Lan2NegRoundCaseId);}'):self.assertIn(fragment,text)
  annex=source('HtkkGtgtAnnex12ExportInspection.cs')
  self.assertIn('if(KhbsAnnexLan2Case()&&khbsRound==2&&KhbsAnnexWideCaseId(webCaseId)||webCaseId==KhbsAnnex12Lan1AddPlantCaseId&&!khbsC0Import)KhbsAnnexWideRound2(out names,out codes,out parents,out percentages,out types,out wards);',annex)
  body=annex[annex.index(' private void KhbsAnnexWideRound2('):]
  body=body[:body.index('\n }\n')]
  for fragment in ('codes=new string[]{"9999999997-001","99997","99996"};parents=new decimal[]{7m,3m,5m};percentages=new decimal[][]{p1,p2,new decimal[]{60m,40m}}',
                   'names=new string[]{n1};codes=new string[]{"9999999997-001"};parents=new decimal[]{7m};percentages=new decimal[][]{p1}',
                   'wards=new string[][]{new string[]{w,w},new string[]{w,v,v}}','parents=new decimal[]{7m,4m}','throw new InvalidOperationException();'):self.assertIn(fragment,body)
  # Seven imported rows at most (2+3+2); the restore loop and the inspection share the bound.
  self.assertIn('private const int Annex12MaxRestoredRows=7;',annex);self.assertIn('if(ordinal>=Annex12MaxRestoredRows)throw new InvalidOperationException();',annex)
  self.assertIn('if(expectedWards.Count>Annex12MaxRestoredRows)return false;',annex)
  probe=source('probe-htkk-windows.ps1')
  self.assertIn("$(if($env:EXPECTED_WEB_CASE_ID -cin @("+",".join("'"+c+"'" for c in (LAN1,LAN1ADD)+WIDE+(ROUND2,NEGROUND,M09CT10,ZEROCT10))+")){240}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-changed-M10-2026'){210}",probe)
  for case,(variant,leaves,marker,other) in self.SPEC.items():self.assertIn("elseif($env:EXPECTED_WEB_CASE_ID -ceq '"+case+"'){"+str(leaves)+"}",probe)

class QuarterAndRoundCaptures(unittest.TestCase):
 """Cases 12-15 (non-gating captures): quý 3/2026 lần 1 and lần 2 (14 late days from the HTKK quarterly due date 30/10/2026),
 and the 01-2 display-rounding pair (lần 1 adding the annex, lần 2 on its exact file)."""
 SPEC={Q3:('01-gtgt-2.8.3-khbs','quarter','3/2026',1,None,None,270),Q3L2:('01-gtgt-2.8.3-khbs-lan2','quarter','3/2026',2,Q3,None,270),
       ROUND:('01-gtgt-2.8.3-khbs-annex12','month','10/2026',1,None,'01GTGT-annex12-round-khbs',463),ROUND2:('01-gtgt-2.8.3-khbs-annex12-lan2','month','10/2026',2,ROUND,'01GTGT-annex12-round-khbs-lan2',388)}
 def test_registry_contract_prior_and_exact_inputs(self):
  self.assertEqual(cases.TRUSTED_ADAPTERS['01-gtgt-2.8.3-khbs']['periods'],{'month':('10/2026','09/2026'),'quarter':('3/2026',)})
  self.assertEqual(cases.TRUSTED_ADAPTERS['01-gtgt-2.8.3-khbs-lan2']['periods'],{'month':('10/2026',),'quarter':('3/2026',)})
  for case,(adapter,kind,value,order,prior,variant,leaves) in self.SPEC.items():
   with self.subTest(case=case):
    c=cases.CASES[case];self.assertEqual((c['adapterId'],c['unit']['periodType'],c['unit']['periodValue'],c['unit']['amendmentOrder'],c['releaseGate'],cases.case_version(c),cases.driver(case)),(adapter,kind,value,order,False,'5.8.2',MODE))
    self.assertEqual((w.khbs.prior_case(case),w.khbs.annex12_case(case),w.khbs.tax_leaves(case)),(prior,variant,leaves))
    if variant:self.assertFalse(w.annex12.is_case(variant));self.assertIn(variant,w.annex12.VARIANTS)
    body=f.sale_fixture(case);manifest=f.case_manifest(body,case)
    self.assertEqual(w.validate_web_xml(body,case_id=case,manifest=manifest)['amendmentTaxLeafCount'],leaves)
    self.assertEqual(w.names(case),('01GTGT-web.xml','01GTGT-prior.xml','manifest.json') if prior else ('01GTGT-web.xml','manifest.json'))
    if prior:
     files={'01GTGT-web.xml':body,'01GTGT-prior.xml':f.sale_fixture(prior),'manifest.json':(json.dumps(manifest)+'\n').encode()}
     self.assertIsNotNone(w.validate_prior(files,w.validate_manifest(files['manifest.json'])))
     with self.assertRaises(w.InputError):w.validate_prior(dict(files,**{'01GTGT-prior.xml':f.sale_fixture(CASE if case==Q3L2 else CASE4)}),manifest)
  # The quarterly files carry Q 3/2026 in the main header and both fragments; the late fields are 14 days and 0,03%/day.
  q3=f.sale_fixture(Q3).decode();q3l2=f.sale_fixture(Q3L2).decode()
  for text,interest in ((q3,'420'),(q3l2,'210')):
   self.assertEqual(text.count('<kieuKy>Q</kieuKy><kyKKhai>3/2026</kyKKhai><kyKKhaiTuNgay>01/07/2026</kyKKhaiTuNgay><kyKKhaiDenNgay>30/09/2026</kyKKhaiDenNgay>'),3)
   self.assertIn('<ct3a_2>14</ct3a_2><ct3b>'+interest+'</ct3b>',text)
  self.assertEqual((w.khbs.manifest_fields(Q3)['expected']['ct3b'],w.khbs.manifest_fields(Q3L2)['expected']['ct3b']),('420','210'))
  # A monthly file is not a quarterly case's input, nor the reverse; the quarter cannot be relabelled.
  for body,case in ((f.sale_fixture(CASE),Q3),(f.sale_fixture(Q3),CASE),(f.sale_fixture(CASE3),Q3L2),(f.sale_fixture(Q3L2),CASE3),(q3.replace('<kyKKhai>3/2026</kyKKhai>','<kyKKhai>4/2026</kyKKhai>',1).encode(),Q3)):
   with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=case)
  # The display-rounding files: the B1 annex rows [12] 1,5/2,5 written "2"/"3"; neither annex is another case's.
  round1=f.sale_fixture(ROUND).decode();round2=f.sale_fixture(ROUND2).decode()
  self.assertEqual(round1.count('<ct11>50.00</ct11><ct12>3</ct12>'),2);self.assertIn('<ct10_a>5</ct10_a>',round1);self.assertIn('<ct10_a>8</ct10_a>',round2)
  for body,case in ((f.sale_fixture(CASE4),ROUND),(f.sale_fixture(ROUND),CASE4),(f.sale_fixture(ROUND2),CASE5),(f.sale_fixture(WIDE[1]),ROUND2)):
   with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=case)
 def test_driver_selects_the_quarter_and_the_quarterly_saved_file_names(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs');prior=source('HtkkGtgtAmendmentInspection.cs');sheet=source('HtkkGtgtPeriodAndSheet.cs');opened=source('HtkkGtgtAmendmentOpenInspection.cs');web=source('HtkkWebInputReference.cs')
  for fragment in ('private const string KhbsQ3WebCaseId="01GTGT-khbs-zero-to-sale10-Q3-2026",KhbsQ3Lan2WebCaseId="01GTGT-khbs-lan2-sale10-Q3-2026";','private const int KhbsQ3LeafTarget=270,KhbsQ3Lan2LeafTarget=270;',
                   'KhbsPriorB1Q3FileName="bs1_01_GTGT_TT80_CQTQL10129_00_Q032026_283.xml"','private string KhbsPriorB1FileName(){return KhbsQuarterCase()?KhbsPriorB1Q3FileName:KhbsAnnexM09Case()?KhbsPriorB1M09FileName:KhbsPriorB1MonthFileName;}',
                   'private bool QuarterPeriod(){return QuarterCase()||KhbsQuarterCase();}','private string PeriodQuarter(){return KhbsQuarterCase()?"3":"4";}'):self.assertIn(fragment,text)
  self.assertIn('OriginalPriorQ3FileName="01_GTGT_TT80_CQTQL10129_00_Q032026_283.xml"',prior);self.assertIn('KhbsQuarterCase()?OriginalPriorQ3FileName:OriginalPriorFileName',prior)
  self.assertIn('SetCheck(Named(period,QuarterPeriod()?"chkTKQuy":"chkTkhaiThang"),true);',sheet);self.assertIn('int index=quarter.FindStringExact(PeriodQuarter());',sheet)
  self.assertIn('==(QuarterPeriod()?"Q":"M")&&',sheet);self.assertIn('==(QuarterPeriod()?"Q":"M")&&Convert.ToString(Get(period,QuarterPeriod()?"Quy":"Thang"),CultureInfo.InvariantCulture)==(QuarterPeriod()?PeriodQuarter():PeriodMonth())&&',opened)
  self.assertIn('private bool QuarterCase(){return webCaseId=="01GTGT-zero-Q4-2026";}',sheet)
  self.assertIn('KyKKhaiThue/kyKKhai")!=(webCaseId==KhbsQ3Lan2WebCaseId?"3/2026":KhbsAnnexM09CaseId(webCaseId)?"09/2026":"10/2026"))',web)
 def test_driver_expects_the_round_annexes_in_each_round(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs');annex=source('HtkkGtgtAnnex12ExportInspection.cs')
  self.assertIn('private const int KhbsAnnex12RoundLeafTarget=463,KhbsAnnex12Lan2RoundLeafTarget=388;',text)
  self.assertIn('if(KhbsAnnexRoundCase())KhbsAnnexRound(out names,out codes,out parents,out percentages,out types,out wards);',annex)
  body=annex[annex.index(' private void KhbsAnnexRound('):];body=body[:body.index('\n }\n')]
  self.assertIn('parents=new decimal[]{8m};percentages=new decimal[][]{half}',body);self.assertIn('parents=new decimal[]{3m,5m};percentages=new decimal[][]{half,half}',body);self.assertIn('if(khbsRound!=1)throw new InvalidOperationException();',body)
  probe=source('probe-htkk-windows.ps1')
  for fragment in ("elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-round-M10-2026'){463}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-round-M10-2026'){388}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan1-ct11-M10-2026'){465}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan1-add-plant-M10-2026'){527}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-capture-Q3-2026'){504}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-round3-M10-2026'){564}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-neg-round-M10-2026'){427}elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-other-province-M10-2026')){504}elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026')){452}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-negative-zero-to-purchase-M10-2026'){231}else{270}",
                   "elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-round-M10-2026'){'01GTGT-khbs-annex12-round-M10-2026'}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-neg-round-M10-2026'){'01GTGT-khbs-annex12-round3-M10-2026'}elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-lan1-ct11-M10-2026','01GTGT-khbs-annex12-lan1-add-plant-M10-2026')){'01GTGT-annex12-two-plants-nonzero-M10-2026'}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-lan2-sale10-Q3-2026'){'01GTGT-khbs-zero-to-sale10-Q3-2026'}else{'01GTGT-khbs-zero-to-sale10-M10-2026'}",
                   "'01GTGT-khbs-lan2-sale10-Q3-2026','01GTGT-khbs-annex12-round-M10-2026','01GTGT-khbs-annex12-capture-Q3-2026','01GTGT-khbs-annex12-round3-M10-2026','01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-other-province-M10-2026')){175}else{150})"):self.assertIn(fragment,probe)
 def test_quarterly_and_round_exports_are_retained_like_the_other_cases(self):
  for case,state in ((Q3L2,3),(ROUND2,3)):
   with self.subTest(case=case):
    web=f.sale_fixture(case);manifest=f.case_manifest(web,case);prior=f.sale_fixture(w.khbs.prior_case(case));native=native_of(web);fetch,calls=NativeOutput.fake_api(None,web,manifest,prior)
    status=out.publish(native,NativeOutput.provenance(None,web,native,case,leaves=w.khbs.tax_leaves(case),state=state),'token',fetch,TODAY,version='5.8.2')
    self.assertEqual((status['status'],status['allTaxValuesMatched'],status['harnessAgreement']),('published',True,True))
    ref=next(c for c in calls if c[0]=='/git/refs');self.assertEqual(ref[2]['ref'],'refs/heads/'+out.oracle.output_branch(out.BRANCHES[case],'5.8.2'))

class Lan1ExistingQuarterAnnexAndNegativeRound(unittest.TestCase):
 """Cases 16-20 (non-gating): bổ sung lần 1 when the lần đầu already has 01-2 (C0 imports the proven annex web case's own file,
 restores it and saves it with Ghi), case 4 on quý 3/2026, and the negative ct06/ct7 display pair (three plants, then lần 2)."""
 TWO='01GTGT-annex12-two-plants-nonzero-M10-2026'
 SPEC={LAN1:('01-gtgt-2.8.3-khbs-annex12','month','10/2026',1,TWO,'01GTGT-annex12-two-plants-changed-khbs-lan2',465),
       LAN1ADD:('01-gtgt-2.8.3-khbs-annex12','month','10/2026',1,TWO,'01GTGT-annex12-add-plant-khbs-lan2',527),
       Q3ANNEX:('01-gtgt-2.8.3-khbs-annex12','quarter','3/2026',1,None,TWO,504),
       ROUND3:('01-gtgt-2.8.3-khbs-annex12','month','10/2026',1,None,'01GTGT-annex12-round3-khbs',564),
       NEGROUND:('01-gtgt-2.8.3-khbs-annex12-lan2','month','10/2026',2,ROUND3,'01GTGT-annex12-neg-round-khbs-lan2',427)}
 def test_registry_contract_prior_and_exact_inputs(self):
  self.assertEqual(cases.TRUSTED_ADAPTERS['01-gtgt-2.8.3-khbs-annex12']['periods'],{'month':('10/2026','09/2026'),'quarter':('3/2026',)})
  for case,(adapter,kind,value,order,prior,variant,leaves) in self.SPEC.items():
   with self.subTest(case=case):
    c=cases.CASES[case];self.assertEqual((c['adapterId'],c['unit']['periodType'],c['unit']['periodValue'],c['unit']['amendmentOrder'],c['releaseGate'],cases.case_version(c),cases.driver(case)),(adapter,kind,value,order,False,'5.8.2',MODE))
    self.assertEqual((w.khbs.prior_case(case),w.khbs.annex12_case(case),w.khbs.tax_leaves(case)),(prior,variant,leaves))
    body=f.sale_fixture(case);manifest=f.case_manifest(body,case)
    self.assertEqual(w.validate_web_xml(body,case_id=case,manifest=manifest)['amendmentTaxLeafCount'],leaves)
    self.assertEqual(w.names(case),('01GTGT-web.xml','01GTGT-prior.xml','manifest.json') if prior else ('01GTGT-web.xml','manifest.json'))
    if prior:
     files={'01GTGT-web.xml':body,'01GTGT-prior.xml':f.sale_fixture(prior),'manifest.json':(json.dumps(manifest)+'\n').encode()}
     self.assertIsNotNone(w.validate_prior(files,w.validate_manifest(files['manifest.json'])))
     # The previous version is exactly its own case's file: a KHBS file, another annex or the B1 itself is refused.
     for other in (CASE4,ROUND,case):
      with self.assertRaises(w.InputError):w.validate_prior(dict(files,**{'01GTGT-prior.xml':f.sale_fixture(other)}),manifest)
  # Cases 16-17 carry the fragments of cases 5-6 with soLan 1 (htkk_web's static reading: lần 1 reads the lần đầu as lần N
  # reads bs<N-1>_); their files are not cases 5-6's, nor the reverse.
  for lan1,lan2 in ((LAN1,CASE5),(LAN1ADD,WIDE[0])):
   self.assertEqual([(p,a,'1' if p.endswith('/soLan') else t) for p,a,t in w.khbs.CASES[lan1]['rows']],[(p,a,'1' if p.endswith('/soLan') else t) for p,a,t in w.khbs.CASES[lan2]['rows']])
   self.assertEqual(w.khbs.manifest_fields(lan1)['priorCaseId'],self.TWO)
   for body,case in ((f.sale_fixture(lan2),lan1),(f.sale_fixture(lan1),lan2)):
    with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=case)
  # Case 18: quý 3/2026 in the three headers, 14 late days and, as HTKK wrote in run 43642289420, ct3b 0 with two Muc_I.2 rows.
  q3=f.sale_fixture(Q3ANNEX).decode()
  self.assertEqual(q3.count('<kieuKy>Q</kieuKy><kyKKhai>3/2026</kyKKhai><kyKKhaiTuNgay>01/07/2026</kyKKhaiTuNgay><kyKKhaiDenNgay>30/09/2026</kyKKhaiDenNgay>'),3)
  self.assertIn('<ct3a_2>14</ct3a_2><ct3b>0</ct3b>',q3);self.assertEqual(w.khbs.manifest_fields(Q3ANNEX)['expected']['ct3b'],'0')
  for body,case in ((f.sale_fixture(CASE4),Q3ANNEX),(f.sale_fixture(Q3ANNEX),CASE4),(f.sale_fixture(Q3),Q3ANNEX)):
   with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=case)
  # Cases 19-20: [12] 3,5/4,5/3,5 written "4"/"5"/"4"; lần 2 writes −0,5 as "0" (twice), −4,5 and −3,5 as "-4".
  r3=f.sale_fixture(ROUND3).decode();neg=f.sale_fixture(NEGROUND).decode()
  self.assertEqual((r3.count('<ct11>50.00</ct11><ct12>4</ct12>'),r3.count('<ct11>50.00</ct11><ct12>5</ct12>')),(4,2));self.assertIn('<ct10_a>9</ct10_a>',r3);self.assertIn('<ct10_a>6</ct10_a>',neg)
  rows=[t for p,a,t in w.khbs.CASES[NEGROUND]['rows'] if p.endswith('/CTietHSo/ChiTiet/ct06')]
  self.assertEqual(rows[-4:],['0','0','-4','-4'])
  self.assertIn(('PL01_1_KHBS/Muc_A/DSachHSo/TongCong/tongCong_7','','49991'),w.khbs.CASES[NEGROUND]['rows'])
  for body,case in ((f.sale_fixture(ROUND),ROUND3),(f.sale_fixture(ROUND3),ROUND),(f.sale_fixture(ROUND2),NEGROUND),(f.sale_fixture(NEGROUND),ROUND2)):
   with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=case)
  self.assertEqual(w.annex12.VARIANTS['01GTGT-annex12-round3-khbs']['groupRows'],(2,2,2));self.assertFalse(w.annex12.is_case('01GTGT-annex12-round3-khbs'))
 def test_driver_imports_saves_the_annexed_c0_then_runs_case_4s_b1(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs');prior=source('HtkkGtgtAmendmentInspection.cs');sheet=source('HtkkGtgtPeriodAndSheet.cs');opened=source('HtkkGtgtAmendmentOpenInspection.cs');web=source('HtkkWebInputReference.cs');annex=source('HtkkGtgtAnnex12ExportInspection.cs')
  for fragment in ('private static bool KhbsLan1ExistingCaseId(string id){return id==KhbsAnnex12Lan1Ct11CaseId||id==KhbsAnnex12Lan1AddPlantCaseId;}',
                   'private const int KhbsAnnex12Lan1Ct11LeafTarget=465,KhbsAnnex12Lan1AddPlantLeafTarget=527;','private const int KhbsAnnex12Q3CaptureLeafTarget=504,KhbsAnnex12Round3LeafTarget=564,KhbsAnnex12Lan2NegRoundLeafTarget=427;',
                   'private bool KhbsImportingPrior(){return KhbsLan2Case()&&khbsRound==1||khbsC0Import;}',
                   'if(khbsPhase.StartsWith("c0-",StringComparison.Ordinal)){ContinueOriginalKhbsC0();return;}',
                   'Button import=Named(khbsOwner,"cmdImportXML") as Button;','if(text!="Nhập dữ liệu từ XML thành công."){khbsImportMessageId=OriginalMessageCatalogueId(text);KhbsStop(HtkkAutomationStage.GtgtAmendmentKhbsImportRejected);return;}',
                   'String.Equals(Path.GetFullPath(actual),Path.GetFullPath(webPriorPath),StringComparison.OrdinalIgnoreCase)','if(Convert.ToString(Get(Global("TTPeriodInfo"),"LoaiToKhai"),CultureInfo.InvariantCulture)!="C")throw new InvalidOperationException();',
                   'khbsPhase="c0-annex-restoring";RestoreImportedAnnex12HeadAuthorities();','InspectMoneyZero(main);khbsOriginalMoneyMatched=gtgtEmptyMoney==0&&KhbsB1Vector(main);',
                   'Record();StartOriginalAmendmentPriorSave(khbsOwner,grid,main);return;',
                   'if(!gtgtZero||gtgtEmptyMoney!=0||webCaseEditCount!=0||!periodAnnex12Matched||annexSelected!=1||Hash(webPriorPath)!=webPriorSha256)throw new InvalidOperationException();'):self.assertIn(fragment,text)
  c0=text[text.index(' private void ContinueOriginalKhbsC0(){'):text.index(' private bool khbsDateTyped=')]
  for forbidden in ('SetValue(','SendKeys','File.Write','"cmdExport"','"btnTongHopKHBS"'):self.assertNotIn(forbidden,c0)
  # The imported C0's sale10 vector is checked on the sheet, after Ghi and in the saved file, as case 2's typed vector is.
  self.assertIn('private decimal[] KhbsOriginalExpectedVector(){return KhbsNonzeroOriginal()?KhbsSale5Original:KhbsLan1ExistingCase()?KhbsSale10B1:null;}',text)
  self.assertIn('saved!=expectedVector[index]))khbsSavedMoneyMatched=false;',prior)
  self.assertIn('if(khbsC0Started)return;',sheet);self.assertIn('if(KhbsLan1ExistingCase()){PrepareKhbsOriginalImport(forms[0],grid,sheet);return;}',sheet)
  self.assertIn('!(Annex12InspectionMode()||KhbsLan1ExistingCase()?periodAnnex12Matched:periodNoAnnexMatched)',sheet)
  self.assertIn('if(KhbsLan1ExistingCase()){annex12SelectionActionCount=0;annexSelected=0;periodAnnex12Matched=false;}',opened)
  self.assertIn('FixedWebLeaf(prior,"TTinChung/TTinTKhaiThue/TKhaiThue/loaiTKhai")!=(first?"C":"B")||FixedWebLeaf(prior,"TTinChung/TTinTKhaiThue/TKhaiThue/soLan")!=(first?"0":"1")',web)
  body=annex[annex.index(' private void KhbsAnnexRound('):];body=body[:body.index('\n }\n')]
  self.assertIn('parents=new decimal[]{7m,9m,7m};percentages=new decimal[][]{half,half,half}',body);self.assertIn('parents=new decimal[]{6m};percentages=new decimal[][]{half}',body)
  probe=source('probe-htkk-windows.ps1');line=next(l for l in probe.splitlines() if "if($GuiAutomation -eq 'gtgt-amendment-khbs-inspect'){$matched=" in l)
  for fragment in ("elseif($env:EXPECTED_WEB_CASE_ID -cin @('"+LAN1+"','"+LAN1ADD+"')){$lastGui.khbsOriginalMoneyMatched -and $lastGui.khbsSavedMoneyMatched -and -not $lastGui.amendmentPriorMoneyZero -and -not $lastGui.amendmentPriorSavedMoneyZero -and $lastGui.khbsOpenMainState -in @(1,3) -and $lastGui.webCaseEditCount -eq 0}",
                   "$(if($env:EXPECTED_WEB_CASE_ID -cin @('"+LAN1+"','"+LAN1ADD+"')){$lastGui.khbsPriorImportSucceeded -and -not $lastGui.khbsPriorSummaryAcknowledged -and -not $lastGui.khbsPriorSaveAcknowledged -and -not $lastGui.khbsPriorFileSaved}else{-not $lastGui.khbsPriorImportSucceeded})",
                   "-and $(if($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-sale5-to-sale10-M09-2026','"+LAN1+"','"+LAN1ADD+"')){$lastGui.amendmentPriorDirtyCleared -or"):self.assertIn(fragment,line)
  for case,(adapter,kind,value,order,prior_case,variant,leaves) in self.SPEC.items():self.assertIn("elseif($env:EXPECTED_WEB_CASE_ID -ceq '"+case+"'){"+str(leaves)+"}",line)
 def test_exports_are_retained_like_the_other_cases(self):
  for case,state in ((LAN1,3),(NEGROUND,3),(Q3ANNEX,1)):
   with self.subTest(case=case):
    web=f.sale_fixture(case);manifest=f.case_manifest(web,case);prior=f.sale_fixture(w.khbs.prior_case(case)) if w.khbs.prior_case(case) else None;native=native_of(web);fetch,calls=NativeOutput.fake_api(None,web,manifest,prior)
    status=out.publish(native,NativeOutput.provenance(None,web,native,case,leaves=w.khbs.tax_leaves(case),state=state),'token',fetch,TODAY,version='5.8.2')
    self.assertEqual((status['status'],status['allTaxValuesMatched'],status['harnessAgreement']),('published',True,True))

class LateMonthAndZeroCt10(unittest.TestCase):
 """Cases 21-23 (non-gating, htkk_web issue 422): a late MONTH with 01-2 (case 4 on M09/2026, then case 8 on M09/2026 on its exact
 file) and Muc_I.1 [10] 0 with a Muc_I.2 total (case 8 on M10/2026 with [40] unchanged). Same flows and annexes as cases 4 and 8."""
 SPEC={M09CAP:('01-gtgt-2.8.3-khbs-annex12','09/2026',1,None,'01GTGT-annex12-two-plants-nonzero-M10-2026',504),
       M09CT10:('01-gtgt-2.8.3-khbs-annex12-lan2','09/2026',2,M09CAP,'01GTGT-annex12-ct10-khbs-lan2',452),
       ZEROCT10:('01-gtgt-2.8.3-khbs-annex12-lan2','10/2026',2,CASE4,'01GTGT-annex12-ct10-khbs-lan2',452)}
 def test_registry_contract_prior_and_exact_inputs(self):
  self.assertEqual(cases.TRUSTED_ADAPTERS['01-gtgt-2.8.3-khbs-annex12-lan2']['periods'],{'month':('10/2026','09/2026')})
  for case,(adapter,value,order,prior,variant,leaves) in self.SPEC.items():
   with self.subTest(case=case):
    c=cases.CASES[case];self.assertEqual((c['adapterId'],c['unit']['periodType'],c['unit']['periodValue'],c['unit']['amendmentOrder'],c['releaseGate'],cases.case_version(c),cases.driver(case)),(adapter,'month',value,order,False,'5.8.2',MODE))
    self.assertEqual((w.khbs.prior_case(case),w.khbs.annex12_case(case),w.khbs.tax_leaves(case)),(prior,variant,leaves))
    body=f.sale_fixture(case);manifest=f.case_manifest(body,case)
    self.assertEqual(w.validate_web_xml(body,case_id=case,manifest=manifest)['amendmentTaxLeafCount'],leaves)
    self.assertEqual(w.names(case),('01GTGT-web.xml','01GTGT-prior.xml','manifest.json') if prior else ('01GTGT-web.xml','manifest.json'))
    if prior:
     files={'01GTGT-web.xml':body,'01GTGT-prior.xml':f.sale_fixture(prior),'manifest.json':(json.dumps(manifest)+'\n').encode()}
     self.assertIsNotNone(w.validate_prior(files,w.validate_manifest(files['manifest.json'])))
     # Case 22's previous version is case 21's file, not case 4's (the M10 B1); case 23's is case 4's, not case 21's.
     for other in ((CASE4,) if case==M09CT10 else (M09CAP,))+(case,):
      with self.assertRaises(w.InputError):w.validate_prior(dict(files,**{'01GTGT-prior.xml':f.sale_fixture(other)}),manifest)
  # Case 21 is case 4 on M09/2026: same fragments except the period of both headers and the 24 late days (ct3b 0, two Muc_I.2 rows).
  m09=f.sale_fixture(M09CAP).decode()
  self.assertEqual(m09.count('<kyKKhai>09/2026</kyKKhai><kyKKhaiTuNgay>01/09/2026</kyKKhaiTuNgay><kyKKhaiDenNgay>30/09/2026</kyKKhaiDenNgay>'),3)
  self.assertIn('<ct3a_1>2026-11-13</ct3a_1><ct3a_2>24</ct3a_2><ct3b>0</ct3b>',m09)
  period={'09/2026':'10/2026','01/09/2026':'01/10/2026','30/09/2026':'31/10/2026'}
  def as_m10(rows):return [(p,a,'0' if p.endswith('/Muc_3/ct3a_2') else period.get(t,t)) for p,a,t in rows]
  self.assertEqual(as_m10(w.khbs.CASES[M09CAP]['rows']),list(w.khbs.CASES[CASE4]['rows']))
  # Case 22: one Muc_I.2 row, so HTKK's AA38 reads the days cell: ct3b 0,03% x 24 x 50.000 = 360; otherwise case 8 on M09.
  self.assertIn('<ct3a_2>24</ct3a_2><ct3b>360</ct3b>',f.sale_fixture(M09CT10).decode())
  self.assertEqual([(p,a,t) for p,a,t in as_m10(w.khbs.CASES[M09CT10]['rows']) if not p.endswith('/Muc_3/ct3b')],[r for r in w.khbs.CASES[WIDE[3]]['rows'] if not r[0].endswith('/Muc_3/ct3b')])
  self.assertEqual((w.khbs.manifest_fields(M09CT10)['expected']['ct3b'],w.khbs.manifest_fields(M09CT10)['priorCaseId']),('360',M09CAP))
  # Case 23: [10] 0 with Muc_I.2 +1, and the date is still written (0 days, ct3b 0); the main sheet keeps [40] at 100.000.
  zero=f.sale_fixture(ZEROCT10).decode()
  for fragment in ('<tongCong_ct10>0</tongCong_ct10>','<tongCong_ct11>1</tongCong_ct11>','<ct3a_1>2026-11-13</ct3a_1><ct3a_2>0</ct3a_2><ct3b>0</ct3b>','<ct40>100000</ct40>','<ct25>100000</ct25>'):self.assertIn(fragment,zero)
  self.assertEqual(w.khbs.money(ZEROCT10)['ct40'],'100000');self.assertEqual(w.khbs.manifest_fields(ZEROCT10)['expected']['rows'],['[23]','[24]','[25]','[27]','[28]','[32]','[33]','[34]','[35]'])
  for body,case in ((f.sale_fixture(CASE4),M09CAP),(f.sale_fixture(M09CAP),CASE4),(f.sale_fixture(WIDE[3]),M09CT10),(f.sale_fixture(WIDE[3]),ZEROCT10),(f.sale_fixture(ZEROCT10),WIDE[3])):
   with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml(body,case_id=case)
 def test_driver_runs_cases_4_and_8_on_their_month_and_files(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs');prior=source('HtkkGtgtAmendmentInspection.cs');web=source('HtkkWebInputReference.cs');annex=source('HtkkGtgtAnnex12ExportInspection.cs')
  for fragment in ('private static bool KhbsCt10AnnexCaseId(string id){return id==KhbsAnnex12Ct10CaseId||id==KhbsAnnex12Lan2Ct10M09CaseId||id==KhbsAnnex12Lan2ZeroCt10CaseId;}',
                   'private static bool KhbsAnnexM09CaseId(string id){return id==KhbsAnnex12CaptureM09CaseId||id==KhbsAnnex12Lan2Ct10M09CaseId;}',
                   'private const int KhbsAnnex12CaptureM09LeafTarget=504,KhbsAnnex12Lan2Ct10M09LeafTarget=452,KhbsAnnex12Lan2ZeroCt10LeafTarget=452;',
                   'private string PeriodMonth(){return KhbsNonzeroOriginal()||KhbsAnnexM09Case()?"09":"10";}',
                   'KhbsPriorB1M09FileName="bs1_01_GTGT_TT80_CQTQL10129_00_092026_283.xml";',
                   'private string KhbsPriorB1FileName(){return KhbsQuarterCase()?KhbsPriorB1Q3FileName:KhbsAnnexM09Case()?KhbsPriorB1M09FileName:KhbsPriorB1MonthFileName;}'):self.assertIn(fragment,text)
  self.assertIn('private string PriorFileName(){return KhbsNonzeroOriginal()||KhbsAnnexM09Case()?OriginalPriorM09FileName:',prior)
  self.assertIn('KhbsAnnexM09CaseId(webCaseId)?"09/2026":"10/2026"',web);self.assertIn('if(KhbsCt10AnnexCaseId(webCaseId)){names=new string[]{n1,n2};',annex)
  for case in LATE:
   with self.subTest(case=case):self.assertTrue(text.count(case)==1)
  probe=source('probe-htkk-windows.ps1')
  self.assertIn("elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-ct10-M09-2026'){'01GTGT-khbs-annex12-capture-M09-2026'}",probe)
  self.assertIn("elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-other-province-M10-2026')){504}elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026')){452}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-negative-zero-to-purchase-M10-2026'){231}else{270}",probe)

class OtherProvince(unittest.TestCase):
 """Case 24 (non-gating, htkk_web issue 422): case 4's flow with plant 2 (99997, all three rows) in ANOTHER tỉnh. The imported
 head CQT is restored from the case data of the row's ward (Annex12Places), so the Bắc Ninh rows get "Thuế thành phố Bắc Ninh"
 while every earlier case keeps its Hà Nội texts and codes."""
 BN={'ma_xa':'22117047','ten_xa':'Phường Việt Yên','ct08_tinh_ma':'221','ct08_tinh_ten':'Thành phố Bắc Ninh','ct09_cqt_ma':'22117','ct09_cqt_ten':'Thuế cơ sở 2 thành phố Bắc Ninh'}
 def test_registry_contract_and_exact_input(self):
  c=cases.CASES[OTHERPROV]
  self.assertEqual((c['adapterId'],c['producerCase'],c['unit']['periodType'],c['unit']['periodValue'],c['unit']['amendmentOrder'],c['unit']['annexes'],c['releaseGate'],cases.case_version(c),cases.driver(OTHERPROV)),
                   ('01-gtgt-2.8.3-khbs-annex12','khbs-annex12-other-province','month','10/2026',1,['01-2/GTGT'],False,'5.8.2',MODE))
  self.assertEqual((w.khbs.prior_case(OTHERPROV),w.khbs.annex12_case(OTHERPROV),w.khbs.tax_leaves(OTHERPROV),w.khbs.open_main_states(OTHERPROV)),(None,'01GTGT-annex12-other-province-khbs',504,(1,)))
  self.assertEqual(w.khbs.manifest_fields(OTHERPROV),{**w.khbs.manifest_fields(CASE4)});self.assertEqual(w.khbs.money(OTHERPROV),w.khbs.money(CASE4))
  body=f.sale_fixture(OTHERPROV);manifest=f.case_manifest(body,OTHERPROV)
  self.assertEqual(w.validate_web_xml(body,case_id=OTHERPROV,manifest=manifest)['amendmentTaxLeafCount'],504)
  self.assertEqual(w.names(OTHERPROV),('01GTGT-web.xml','manifest.json'))
  # Case 4's file is not this case's, nor the reverse.
  for other,case in ((f.sale_fixture(CASE4),OTHERPROV),(body,CASE4)):
   with self.subTest(case=case),self.assertRaises(w.InputError):w.validate_web_xml(other,case_id=case)
 def test_fragments_are_case_4s_with_plant_2_at_the_bac_ninh_place(self):
  hn={'ma_xa':'10129087','ten_xa':'Phường Sơn Tây','ct08_tinh_ma':'101','ct08_tinh_ten':'Thành phố Hà Nội','ct09_cqt_ma':'10129','ct09_cqt_ten':'Thuế cơ sở 16 Thành phố Hà Nội'}
  texts={hn[k]:v for k,v in self.BN.items()};texts['99997 - Phường Sơn Tây - Thành phố Hà Nội - Thuế cơ sở 16 Thành phố Hà Nội']='99997 - Phường Việt Yên - Thành phố Bắc Ninh - Thuế cơ sở 2 thành phố Bắc Ninh'
  mine,case4=list(w.khbs.CASES[OTHERPROV]['rows']),list(w.khbs.CASES[CASE4]['rows'])
  self.assertEqual(len(mine),len(case4));changed=[(a,b) for a,b in zip(case4,mine) if a!=b]
  self.assertTrue(changed)
  for a,b in changed:
   with self.subTest(path=a[0]):self.assertEqual((b[0],b[1],b[2]),(a[0],a[1],texts[a[2]]))
  # Only plant 2's Muc_I.2 row and its 01-1/KHBS keys move: the Muc_I.2 of plant 1 keeps the Hà Nội place.
  muc=[r for r in mine if '/Muc_2/' in r[0] and r[0].endswith(('/ct05_ma','/ct06_ma'))]
  self.assertEqual([r[2] for r in muc],['101','10129','221','22117'])
 def test_annex_variant_is_the_two_plant_annex_with_plant_2_in_bac_ninh(self):
  variant=w.annex12.VARIANTS['01GTGT-annex12-other-province-khbs'];base=w.annex12.CASES['01GTGT-annex12-two-plants-nonzero-M10-2026']
  self.assertFalse(w.annex12.is_case('01GTGT-annex12-other-province-khbs'))
  self.assertEqual(variant['plants'][0],base['plants'][0])
  for row,proven in zip(variant['plants'][1]['rows'],base['plants'][1]['rows']):
   self.assertEqual(row['values'],{**proven['values'],**self.BN})
  self.assertEqual({k:v for k,v in variant.items() if k!='plants'},{k:v for k,v in base.items() if k!='plants'})
  text=f.sale_fixture(OTHERPROV).decode()
  self.assertEqual(text.count('<ma_xa>22117047</ma_xa>'),3);self.assertEqual(text.count('<ma_xa>10129087</ma_xa>'),2)
 def test_driver_restores_the_head_cqt_of_each_rows_own_ward(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs');annex=source('HtkkGtgtAnnex12ExportInspection.cs')
  for fragment in ('private const string KhbsAnnex12OtherProvinceCaseId="01GTGT-khbs-annex12-other-province-M10-2026";','private const int KhbsAnnex12OtherProvinceLeafTarget=504;',
                   '||webCaseId==KhbsAnnex12CaptureM09CaseId||webCaseId==KhbsAnnex12OtherProvinceCaseId);}','id==KhbsAnnex12OtherProvinceCaseId?KhbsAnnex12OtherProvinceLeafTarget:id==KhbsNegativeWebCaseId?KhbsNegativeLeafTarget:KhbsLeafTarget;}'):self.assertIn(fragment,text)
  self.assertEqual(text.count(OTHERPROV),1)
  # Not a lần-2, M09, quarter or wide case: case 4's single round on M10/2026.
  for helper in ('private static bool KhbsLan2CaseId(','private static bool KhbsAnnexM09CaseId(','private bool KhbsQuarterCase(','private static bool KhbsAnnexWideCaseId('):
   line=next(l for l in text.splitlines() if helper in l);self.assertNotIn('OtherProvince',line)
  self.assertIn('if(webCaseId==KhbsAnnex12OtherProvinceCaseId){string w=Annex12FixedWard,b=Annex12OtherProvinceWard;wards=new string[][]{new string[]{w,w},new string[]{b,b,b}};}',annex)
  # The case data of each fixed ward, public HTKK 5.8.2 catalogue texts; the Hà Nội rows are the earlier fixed values.
  places=re.findall(r'new string\[\]\{(Annex12\w+),"(\d+)","(\d+)","([^"]+)","(\d+)","([^"]+)"\}',annex)
  self.assertEqual(places,[('Annex12FixedWard','101','10100','Thuế Thành phố Hà Nội','10129','Thuế cơ sở 16 Thành phố Hà Nội'),
                           ('Annex12SecondWard','101','10100','Thuế Thành phố Hà Nội','10131','Thuế cơ sở 25 Thành phố Hà Nội'),
                           ('Annex12OtherProvinceWard','221','22100','Thuế thành phố Bắc Ninh','22117','Thuế cơ sở 2 thành phố Bắc Ninh')])
  wards=dict(re.findall(r'(Annex12\w*Ward)="(\d{8})"',annex))
  self.assertEqual(wards,{'Annex12FixedWard':'10129087','Annex12SecondWard':'10131091','Annex12OtherProvinceWard':'22117047'})
  for name,province,head,_,local,_ in places:
   ward=wards[name]
   with self.subTest(ward=ward):self.assertEqual((province,head,local[:3]),(ward[:3],ward[:3]+'00',ward[:3]))
  # Each place matches the 01-2 location of the web input exactly (ct08 tỉnh code, ct09 CQT code and text).
  for location in (w.annex12.FIXED_LOCATION,w.annex12.SECOND_LOCATION,w.annex12.OTHER_PROVINCE_LOCATION):
   place=next(p for p in places if wards[p[0]]==location['ma_xa'])
   self.assertEqual((place[1],place[4],place[5]),(location['ct08_tinh_ma'],location['ct09_cqt_ma'],location['ct09_cqt_ten']))
  restore=annex[annex.index(' private void RestoreImportedAnnex12HeadAuthorities('):annex.index(' private void SelectImportedAnnex12NeighbourEntry(')]
  self.assertIn('string ward=Annex12ExpectedWard(ordinal),cqt=Annex12WardCqtName(ward),head=Annex12WardHeadName(ward),headCode=Annex12WardHeadCode(ward);',restore)
  self.assertNotIn('Hà Nội"',restore);self.assertNotIn('"10100"',restore)
  unmet=annex[annex.index(' private int ImportedAnnex12HeadAuthorityUnmet('):annex.index(' private int WaitImportedAnnex12HeadAuthority(')]
  for fragment in ('CellText(annex,row,17)!=Annex12WardHeadName(ward))unmet|=1;','CellText(annex,row,35)!=Annex12WardHeadCode(ward))unmet|=4;','CellText(annex,row,33)!=Annex12WardProvinceCode(ward))unmet|=16;'):self.assertIn(fragment,unmet)
  inspect=annex[annex.index(' private bool InspectOriginalImportedAnnex12('):annex.index(' private void RestoreImportedAnnex12HeadAuthorities(')]
  self.assertIn('CellText(annex,row,33)!=Annex12WardProvinceCode(wards[i][j])||CellText(annex,row,42)!=wards[i][j]||CellText(annex,row,35)!=Annex12WardHeadCode(wards[i][j])||CellText(annex,row,36)!=Annex12WardCqtCode(wards[i][j])',inspect)
  # An unknown ward still fails closed.
  self.assertIn('private static string[] Annex12Place(string ward){foreach(string[] place in Annex12Places)if(place[0]==ward)return place;throw new InvalidOperationException();}',annex)
 def test_export_is_retained_like_case_4(self):
  web=f.sale_fixture(OTHERPROV);manifest=f.case_manifest(web,OTHERPROV);native=native_of(web);fetch,calls=NativeOutput.fake_api(None,web,manifest,None)
  status=out.publish(native,NativeOutput.provenance(None,web,native,OTHERPROV,leaves=504,state=1),'token',fetch,TODAY,version='5.8.2')
  self.assertEqual((status['status'],status['allTaxValuesMatched'],status['harnessAgreement']),('published',True,True))
  ref=next(c for c in calls if c[0]=='/git/refs');self.assertEqual(ref[2]['ref'],'refs/heads/gtgt-web-native-khbs-annex12-other-province-output-htkk582')

class InputValidator(unittest.TestCase):
 def setUp(self):self.body=f.sale_fixture(CASE);self.manifest=f.case_manifest(self.body,CASE)
 def test_exact_fixed_input_and_manifest_accepted(self):
  self.assertEqual(w.validate_manifest((json.dumps(self.manifest)+'\n').encode())['caseId'],CASE)
  result=w.validate_web_xml(self.body,case_id=CASE,manifest=self.manifest);self.assertEqual(result['amendmentTaxLeafCount'],270);self.assertIs(result['nativeProvenance'],False)
 def test_any_fragment_header_or_money_change_rejected(self):
  for before,after in (('<ct3>100000</ct3>','<ct3>100001</ct3>'),('<loaiTKhai>B</loaiTKhai>','<loaiTKhai>C</loaiTKhai>'),('<soLan>1</soLan>','<soLan>2</soLan>'),
                       ('<ct04>0</ct04>','<ct04>1</ct04>'),('<ma_HSo>0026</ma_HSo>','<ma_HSo>0027</ma_HSo>'),('<ct3a_1>2026-11-13</ct3a_1>','<ct3a_1>2026-11-14</ct3a_1>'),
                       ('<ct32>1000000</ct32>','<ct32>1000001</ct32>'),('id="ID_9"','id="ID_10"'),('<ct8 />','<ct8>LY DO</ct8>')):
   text=self.body.decode()
   self.assertIn(before,text,before)
   with self.subTest(before=before),self.assertRaises(w.InputError):w.validate_web_xml(text.replace(before,after,1).encode(),case_id=CASE,manifest=self.manifest)
 def test_case_cannot_be_relabelled_and_manifest_is_pinned(self):
  with self.assertRaises(w.InputError):w.validate_web_xml(self.body,case_id='01GTGT-sale10-M10-2026')
  for key,value in (('soLan',2),('ngayLapKHBS','2026-11-14'),('htkkVersion','5.8.1'),('exporter','lib/htkk-xml.ts')):
   bad=copy.deepcopy(self.manifest);bad[key]=value
   with self.subTest(key=key),self.assertRaises(w.InputError):w.validate_manifest(json.dumps(bad).encode())

class Driver(unittest.TestCase):
 def test_driver_uses_only_original_controls_and_bounded_diagnostics(self):
  text=source('HtkkGtgtAmendmentKhbsInspection.cs')
  for original in ('"cmdImportXML"','"btnTongHopKHBS"','"cmdExport"','"radKetXuatXML"','"Nhập dữ liệu từ XML thành công."','"Tổng hợp dữ liệu lên KHBS thành công"','"Kết xuất tờ khai xml thành công."','TrySubmitOriginalFileDialog','OriginalMessageCatalogueId','HtkkWebTaxComparison.CompareKhbs','"mskNgayLapKHBS"','"13/11/2026"','KhbsLeafTarget=270'):
   self.assertIn(original,text)
  for forbidden in ('File.Write','.SetValue(','GetMethod(','InnerText=','InnerXml='):self.assertNotIn(forbidden,text)
  self.assertEqual(w.khbs.tax_leaves(CASE),270)
 def test_mode_is_routed_through_the_proven_b1_steps(self):
  self.assertIn('||KhbsMode();}',source('HtkkGtgtAmendmentOpenInspection.cs'));self.assertIn('if(KhbsMode()){khbsPeriodMatched=',source('HtkkGtgtAmendmentOpenInspection.cs'))
  self.assertIn('if(mode=="gtgt-amendment-open-inspect"||KhbsMode()){CloseOriginalPriorForAmendment();return;}',source('HtkkGtgtAmendmentInspection.cs'))
  self.assertIn('if(KhbsCaseId(webCaseId)!=KhbsMode())throw new InvalidOperationException();',source('HtkkWebInputReference.cs'))
  self.assertIn('|| mode == HtkkAutomationMode.GtgtAmendmentKhbsInspect',source('HtkkGtgtReferenceNavigation.cs'))
 def test_probe_and_workflow_require_the_whole_tree_and_report_status(self):
  probe=source('probe-htkk-windows.ps1');workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text(encoding='utf-8')
  line=next(l for l in probe.splitlines() if "if($GuiAutomation -eq 'gtgt-amendment-khbs-inspect'){$matched=" in l)
  for flag in ('khbsTreeMatched',"khbsLeafCount -eq $(if($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-sale5-to-sale10-M09-2026'){296}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-capture-M10-2026'){504}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-changed-M10-2026'){465}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-add-plant-M10-2026'){527}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-remove-plant-M10-2026'){362}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-two-places-M10-2026'){478}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-ct10-M10-2026'){452}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-equal-rows-M10-2026'){424}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-display-same-M10-2026'){465}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-round-M10-2026'){463}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-round-M10-2026'){388}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan1-ct11-M10-2026'){465}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan1-add-plant-M10-2026'){527}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-capture-Q3-2026'){504}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-round3-M10-2026'){564}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-annex12-lan2-neg-round-M10-2026'){427}elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-other-province-M10-2026')){504}elseif($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026')){452}elseif($env:EXPECTED_WEB_CASE_ID -ceq '01GTGT-khbs-negative-zero-to-purchase-M10-2026'){231}else{270})",'khbsMismatchMask -eq 0','khbsFirstDifferenceOrdinal -eq 0','khbsSummaryAcknowledged','khbsImportPathMatched','khbsExportSchemaPinnedVerified','-not $lastGui.amendmentLifecycleVerified',
               '$lastGui.khbsOriginalMoneyMatched -and $lastGui.khbsSavedMoneyMatched -and -not $lastGui.amendmentPriorSavedMoneyZero -and $lastGui.khbsOpenMainState -in @(1,2) -and $lastGui.webCaseEditCount -eq 2',
               "$lastGui.amendmentPriorMoneyZero -and $lastGui.amendmentPriorSavedMoneyZero -and -not $lastGui.khbsOriginalMoneyMatched -and -not $lastGui.khbsSavedMoneyMatched -and $lastGui.khbsOpenMainState -eq $(if($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-lan2-sale10-M10-2026','01GTGT-khbs-annex12-lan2-changed-M10-2026','01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026','01GTGT-khbs-lan2-sale10-Q3-2026','01GTGT-khbs-annex12-lan2-round-M10-2026','01GTGT-khbs-annex12-lan2-neg-round-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026')){3}else{1}) -and $lastGui.webCaseEditCount -eq 0"):self.assertIn(flag,line)
  self.assertIn("if(($GuiAutomation -eq 'gtgt-amendment-khbs-inspect') -ne ($env:EXPECTED_WEB_CASE_ID -cin @('01GTGT-khbs-zero-to-sale10-M10-2026','01GTGT-khbs-sale5-to-sale10-M09-2026','01GTGT-khbs-lan2-sale10-M10-2026','01GTGT-khbs-annex12-capture-M10-2026','01GTGT-khbs-annex12-lan2-changed-M10-2026','01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026','01GTGT-khbs-zero-to-sale10-Q3-2026','01GTGT-khbs-lan2-sale10-Q3-2026','01GTGT-khbs-annex12-round-M10-2026','01GTGT-khbs-annex12-lan2-round-M10-2026','01GTGT-khbs-annex12-lan1-ct11-M10-2026','01GTGT-khbs-annex12-lan1-add-plant-M10-2026','01GTGT-khbs-annex12-capture-Q3-2026','01GTGT-khbs-annex12-round3-M10-2026','01GTGT-khbs-annex12-lan2-neg-round-M10-2026','01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026','01GTGT-khbs-annex12-other-province-M10-2026','01GTGT-khbs-negative-zero-to-purchase-M10-2026'))){throw 'WEB_REFERENCE_INPUT_INVALID'}",probe)
  self.assertEqual(workflow.count("inputs.gui_automation == 'gtgt-amendment-khbs-inspect'"),4)
  self.assertIn("'01GTGT-khbs-zero-to-sale10-M10-2026'='htkk-web-khbs-zero-to-sale10-input-v1'",source('HtkkNativeCaseFormats.ps1'))
  self.assertIn("'01GTGT-khbs-sale5-to-sale10-M09-2026'='htkk-web-khbs-sale5-to-sale10-input-v1'",source('HtkkNativeCaseFormats.ps1'))
  self.assertIn("'01GTGT-khbs-lan2-sale10-M10-2026'='htkk-web-khbs-lan2-sale10-input-v1'",source('HtkkNativeCaseFormats.ps1'))
 def test_raw_export_is_staged_on_match_and_mismatch_and_published_by_its_own_step(self):
  probe=source('probe-htkk-windows.ps1');workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text(encoding='utf-8')
  self.assertIn("if($GuiAutomation -eq 'gtgt-amendment-khbs-inspect' -and $null -ne $report.guiReferenceAutomation -and $report.guiReferenceAutomation.stage -cin @('gtgt-amendment-khbs-inspected','gtgt-amendment-khbs-not-matched')) {",probe)
  for text in ("format='htkk-khbs-native-output-staging-v1'","'DataFiles/9999999997/reference-khbs-output/01GTGT-khbs.xml'","(Join-Path $khbsEvidence 'khbs-native.xml')","Assert-Hash $khbsOriginal $gui.khbsExportSha256","$report.privateKhbsNativeOutputEvidence=@{status='staged'"):self.assertIn(text,probe)
  step=workflow.split('- name: Retain raw native KHBS export privately',1)[1].split('- name:',1)[0]
  self.assertIn("inputs.gui_automation == 'gtgt-amendment-khbs-inspect' && inputs.web_artifact_commit != ''",step);self.assertIn('run: python ./scripts/publish-htkk-khbs-native-output.py',step)
  self.assertNotIn("steps.native_probe.outcome == 'success'",step)

def native_of(web,created='2026-11-20',provider='A'*32):
 """In-memory native-shaped copy of the web input: HTKK service identity, BOM, current creation date."""
 text=web.decode('utf-8')
 for name,value in (('maDVu','HTKK'),('tenDVu','HỖ TRỢ KÊ KHAI THUẾ'),('pbanDVu','5.8.2'),('ttinNhaCCapDVu',provider)):text=re.sub('<'+name+'>[^<]*</'+name+'>','<'+name+'>'+value+'</'+name+'>',text,count=1)
 text=re.sub('<ngayLapTKhai>[^<]*<','<ngayLapTKhai>'+created+'<',text,count=1)
 return ('\ufeff'+text).encode('utf-8')

class NativeOutput(unittest.TestCase):
 def provenance(self,web,native,case,matched=True,mask=0,leaves=270,first=0,state=1):
  return {'format':'htkk-khbs-native-output-staging-v1','builderRepository':out.BUILDER,'builderCommit':BUILDER_SHA,'runId':'123','runAttempt':1,'sourceRepository':out.REPO,'sourceCommit':SOURCE,'sourceVersion':'5.8.2','runtimeHost':'clr2-x86-reference','caseId':case,'artifactCommit':ARTIFACT,
          'inputsSynthetic':True,'originalProcessStopped':True,'originalSourcesUnmodified':True,'inputMode':'khbs-c0-save-b1-import-summary-reexport','originalImportSucceeded':True,'originalSummarySucceeded':True,'originalExportSucceeded':True,'originalExporterValidatedSchema':True,
          'webImportInputSha256':hashlib.sha256(web).hexdigest(),'originalOutputSha256':hashlib.sha256(native).hexdigest(),'originalOutputBytes':len(native),'harnessTreeMatched':matched,'harnessMismatchMask':mask,'harnessLeafCount':leaves,'harnessFirstDifferenceOrdinal':first,'harnessOpenMainState':state,'harnessIdentityMatched':True,'harnessCreationDateValid':True,
          'creationDateRule':'native-export-current-date','fullRoundTrip':False}
 def fake_api(self,web,manifest,prior=None):
  calls=[]
  def envelope(body,name):return {'type':'file','name':name,'path':name,'encoding':'base64','size':len(body),'content':base64.encodebytes(body).decode(),'sha':hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()}
  def fetch(path,token,payload=None,method=None):
   calls.append((path,token,payload,method))
   if path=='':return {'private':True,'full_name':out.REPO}
   if path in ('/git/commits/'+SOURCE,'/git/commits/'+ARTIFACT):return {'sha':path.rsplit('/',1)[1]}
   if path=='/contents/manifest.json?ref='+ARTIFACT:return envelope(json.dumps(manifest,ensure_ascii=False).encode(),'manifest.json')
   if path=='/contents/01GTGT-web.xml?ref='+ARTIFACT:return envelope(web,'01GTGT-web.xml')
   if prior is not None and path=='/contents/01GTGT-prior.xml?ref='+ARTIFACT:return envelope(prior,'01GTGT-prior.xml')
   if path=='/git/blobs':return GIT.blob(payload)
   if path=='/git/trees':return GIT.tree(payload)
   if path=='/git/commits':return {'sha':'e'*40}
   if path.startswith('/git/ref/heads/'):raise urllib.error.HTTPError('https://api.github.com/',404,'SECRET',{},None)
   if path=='/git/refs':return {'ref':payload['ref'],'object':{'type':'commit','sha':payload['sha']}}
   raise AssertionError('Unexpected fixed API path')
  return fetch,calls
 def test_matching_native_export_is_retained_byte_exact_with_an_independent_comparison(self):
  for case,leaves in ((CASE,270),(CASE2,296)):
   web=f.sale_fixture(case);manifest=f.case_manifest(web,case);native=native_of(web);fetch,calls=self.fake_api(web,manifest)
   status=out.publish(native,self.provenance(web,native,case,leaves=leaves),'token',fetch,TODAY,version='5.8.2')
   self.assertEqual((status['status'],status['allTaxValuesMatched'],status['mismatchSectionMask'],status['firstDifferenceOrdinal'],status['harnessAgreement']),('published',True,0,0,True))
   blobs=gits.written(gits.tree_payloads(calls));self.assertEqual(blobs[0],native)
   stored=json.loads(blobs[1]);self.assertEqual(stored['comparison']['checkedTaxLeafCount'],leaves);self.assertEqual(stored['files'],{'khbs-native.xml':{'sha256':hashlib.sha256(native).hexdigest(),'bytes':len(native)}})
   self.assertIs(stored['qualificationGranted'],False)
   ref=next(c for c in calls if c[0]=='/git/refs');self.assertEqual(ref[2]['ref'],'refs/heads/'+out.oracle.output_branch(out.BRANCHES[case],'5.8.2'))
   self.assertEqual(calls[0][0],'')  # the private input is downloaded before any upload
 def test_lan2_provenance_carries_its_round_2_main_state_and_publishes_with_the_prior_file(self):
  """Run 43402236959: the lần-2 export matched (270 leaves) but retention was refused as PROVENANCE, because the B2 sheet
  opens on the saved B1 (khbsOpenMainState 3) and the publisher only accepted 0..2. Each case accepts exactly its own states."""
  self.assertEqual({case:w.khbs.open_main_states(case) for case in w.khbs.CASES},{CASE:(1,),CASE2:(1,2),CASE3:(1,3),CASE4:(1,),CASE5:(1,3),**{case:(1,3) for case in WIDE},Q3:(1,),Q3L2:(1,3),ROUND:(1,),ROUND2:(1,3),LAN1:(1,3),LAN1ADD:(1,3),Q3ANNEX:(1,),ROUND3:(1,),NEGROUND:(1,3),M09CAP:(1,),M09CT10:(1,3),ZEROCT10:(1,3),OTHERPROV:(1,),NEGATIVE:(1,)})
  web=f.sale_fixture(CASE3);manifest=f.case_manifest(web,CASE3);prior=f.sale_fixture(CASE);native=native_of(web);fetch,calls=self.fake_api(web,manifest,prior)
  status=out.publish(native,self.provenance(web,native,CASE3,state=3),'token',fetch,TODAY,version='5.8.2')
  self.assertEqual((status['status'],status['allTaxValuesMatched'],status['harnessAgreement']),('published',True,True))
  self.assertIn('/contents/01GTGT-prior.xml?ref='+ARTIFACT,[c[0] for c in calls])
  ref=next(c for c in calls if c[0]=='/git/refs');self.assertEqual(ref[2]['ref'],'refs/heads/gtgt-web-native-khbs-lan2-sale10-output-htkk582')
  for case,state in ((CASE,3),(CASE,2),(CASE2,3),(CASE3,2),(CASE3,0),(CASE3,4)):
   body=f.sale_fixture(case);n=native_of(body)
   with self.subTest(case=case,state=state),self.assertRaises(out.OutputError) as error:
    out.validate_provenance(json.dumps(self.provenance(body,n,case,state=state)).encode(),n,'123',BUILDER_SHA,SOURCE,case,ARTIFACT,'1','5.8.2')
   self.assertEqual(error.exception.code,'PROVENANCE')
  for case,state in ((CASE,1),(CASE2,2),(CASE3,3),(CASE3,1)):
   body=f.sale_fixture(case);n=native_of(body)
   self.assertEqual(out.validate_provenance(json.dumps(self.provenance(body,n,case,state=state)).encode(),n,'123',BUILDER_SHA,SOURCE,case,ARTIFACT,'1','5.8.2')['harnessOpenMainState'],state)
 def test_mismatching_native_export_is_still_retained_and_the_disagreement_is_bounded(self):
  web=f.sale_fixture(CASE2);manifest=f.case_manifest(web,CASE2);native=native_of(web).replace(b'<ct3a_2>24</ct3a_2>',b'<ct3a_2>23</ct3a_2>',1).replace(b'<ct3b>1440</ct3b>',b'<ct3b>1380</ct3b>',1)
  fetch,calls=self.fake_api(web,manifest);comparison=out.compare_tree(web,native,CASE2)
  self.assertEqual((comparison['allTaxValuesMatched'],comparison['mismatchSectionMask'],len(comparison['mismatchLeafOrdinals'])),(False,16,2))
  status=out.publish(native,self.provenance(web,native,CASE2,False,16,296,comparison['firstDifferenceOrdinal']),'token',fetch,TODAY,version='5.8.2')
  self.assertEqual((status['status'],status['allTaxValuesMatched'],status['mismatchSectionMask'],status['harnessAgreement']),('published',False,16,True))
  self.assertNotIn('1380',json.dumps(status));self.assertNotIn('23<',json.dumps(status))
 def test_native_privacy_identity_date_and_texts_are_checked_against_the_case_input(self):
  web=f.sale_fixture(CASE2);native=native_of(web)
  self.assertTrue(out.validate_native(native,web,CASE2,TODAY,'5.8.2')['privacyValuesVerified'])
  for body,code,rule in ((native.replace(b'<maDVu>HTKK<',b'<maDVu>CCKK<',1),'NATIVE_IDENTITY',None),(native_of(web,provider='a'*32),'NATIVE_IDENTITY',None),(native_of(web,'2026-11-01'),'NATIVE_DATE',None),
                         (native.replace(b'<ct2_ten>Thu',b'<ct2_ten>PRIVATE CUSTOMER Thu',1),'XML_PRIVACY','PRIVACY'),(native.replace(b'<mst>9999999997<',b'<mst>0101234567<',1),'XML_PRIVACY','IDENTITY'),
                         (native.replace(b'id="ID_1"',b'id="SECRET"',1),'XML_PRIVACY','ATTRIBUTES'),(native.replace(b'<ct3b>1440</ct3b>',b'<ct3b>1440<!-- x --></ct3b>',1),'XML_DECLARATION',None)):
   self.assertNotEqual(body,native)
   with self.subTest(code=code,rule=rule),self.assertRaises(out.OutputError) as error:out.validate_native(body,web,CASE2,TODAY,'5.8.2')
   status=out.safe_failure(error.exception);self.assertEqual(status['code'],code)
   if rule:self.assertEqual(status['nativeRule'],rule)
   for secret in ('PRIVATE','0101234567','SECRET'):self.assertNotIn(secret,json.dumps(status))
  # Numbers HTKK computes differently stay retainable (bounded shapes); unknown text never does.
  self.assertTrue(out.validate_native(native.replace(b'<ct3b>1440</ct3b>',b'<ct3b>-1.440</ct3b>',1),web,CASE2,TODAY,'5.8.2')['privacyValuesVerified'])
 def test_provenance_is_exact_and_the_staging_reader_takes_only_the_two_names(self):
  web=f.sale_fixture(CASE);native=native_of(web);value=self.provenance(web,native,CASE)
  for key,bad in (('caseId','01GTGT-sale10-M10-2026'),('harnessMismatchMask',256),('inputMode','web-xml-import-reexport'),('originalOutputBytes',1),('fullRoundTrip',True)):
   broken=dict(value);broken[key]=bad
   with self.subTest(key=key),self.assertRaises(out.OutputError):out.validate_provenance(json.dumps(broken).encode(),native,'123',BUILDER_SHA,SOURCE,CASE if key!='caseId' else bad,ARTIFACT,'1','5.8.2')
  with tempfile.TemporaryDirectory() as temp:
   directory=pathlib.Path(temp)/out.DIRECTORY;directory.mkdir();(directory/'khbs-native.xml').write_bytes(native);(directory/'provenance.json').write_text(json.dumps(value))
   got,metadata=out.read_evidence(directory,'123',BUILDER_SHA,SOURCE,CASE,ARTIFACT,'1','5.8.2');self.assertEqual(got,native);self.assertEqual(metadata['caseId'],CASE)
   (directory/'extra.txt').write_text('x')
   with self.assertRaises(out.OutputError):out.read_evidence(directory,'123',BUILDER_SHA,SOURCE,CASE,ARTIFACT,'1','5.8.2')

if __name__=='__main__':unittest.main()
