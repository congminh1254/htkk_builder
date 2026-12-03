"""Classified one-retry for the infrastructure failures of release 47118461226 (collector 47131334217).

Every record here is a synthetic copy of the shape the readiness logs printed: identifiers, hashes and counts are
placeholders; no real log, token or XML is used. Each positive shape has negative twins: a mismatch, partial output,
retained evidence, a dirty supplier boundary or a second attempt is never retried.
"""
import copy,unittest
import native_preflight_retry as retry
import test_native_preflight_retry as base
SOURCE='a'*40;BUILDER='b'*40;INPUT='c'*40
FRAMEWORK_OK={'format':'htkk-framework-uia-boundary-v1','status':'exited','timedOut':False,'processStopped':True,'exitCode':0,'phase':'complete'}
WEB_FETCH={'format':'htkk-web-reference-input-fetch-status-v1','status':'staged','bytes':1000,'xmlSha256':'d'*64,'sourceCommit':'e'*40}
TRUST_NOISE={'result':'metadata-only','failureCode':None,'trustRequested':False,'ready':False}
PRE_PROBE=[n for n,_ in base.NativePreflightRetry.SELFTEST_RUN_STEPS[:21]]
POST_PROBE=['Publish supplier startup window privately','Retain synthetic common-header reference privately','Retain verified synthetic GTGT export privately',
 'Retain fixed original 01-2 GTGT export privately','Retain fixed original nonzero 01-2 GTGT exports privately',retry.RETAIN,retry.DECLARATION_RETAIN,retry.KHBS_RETAIN,
 'Retain native-first harness sample and report its separate status privately','Report unsuccessful native harness sample after verified cleanup',retry.CASE_STATUS]
def steps(own=None,case_status='success'):
 # Readiness steps as the KHBS runs showed them: only the probe failed, the mode's own retain step ran.
 names=PRE_PROBE+['Queue separate native harness sample status before supplier launch',retry.PROBE]+POST_PROBE+['Post Run actions/checkout@'+'f'*40,'Complete job']
 out=[]
 for i,n in enumerate(names):
  c='success'
  if n=='Queue separate native harness sample status before supplier launch'or n in POST_PROBE:c='skipped'
  if n==retry.PROBE:c='failure'
  if n==own:c='success'
  if n==retry.CASE_STATUS:c=case_status
  out.append({'number':i+1,'name':n,'conclusion':c,'status':'completed'})
 return out
def oracles():
 return {'taxIdOracle':{'status':'matched','cases':30,'matched':30,'mismatches':0,'compilerExitCode':0,'compilerErrorCodes':[],'compilerJobCleanupVerified':True,'oracleExitCode':0,'oracleJobCleanupVerified':True,'originalMethodInvoked':True,'userDataUsed':False},
  'profileAliasOracle':{'status':'matched','cases':12,'matched':12,'mismatches':0,'compilerExitCode':0,'compilerErrorCodes':[],'compilerJobCleanupVerified':True,'oracleExitCode':0,'oracleJobCleanupVerified':True,'originalMethodInvoked':True,'userDataUsed':False},
  'commonHeaderOracle':{'status':'matched','cases':43,'matched':43,'failedCaseIndices':[],'compilerExitCode':0,'compilerErrorCodes':[],'compilerJobCleanupVerified':True,'oracleExitCode':0,'oracleJobCleanupVerified':True,'userDataUsed':False}}
def supplier(mode,version='5.8.2'):
 r={'version':version,'stage':'blocked','guiReferenceAutomationMode':mode,'sourceHashesVerified':True,'originalSourcesUnmodified':True,'officialDistributionFilesVerified':True,
  'msiAuthenticodeValid':True,'nativeHelperJobsStopped':True,'hostOutboundBlocked':True,'originalOutboundBlocked':True,'taxDataUsed':False,'runtimeRoundTrip':False,
  'supplierProcessBoundary':{'status':'stopped-empty-job','cleanupVerified':True,'supplierStopped':True,'rootStopped':True,'jobEmpty':True},
  'referenceHostResult':{'status':'original-starting','mode':'custom-x86-clr2-reference-host','exceptionCategory':'none'},
  'guiAutomationPermitBoundary':dict(retry.PERMIT_UNUSED),'syntheticLogin':None,'guiReferenceAutomation':None,'privateGtgtExportEvidence':None,
  'privateWebNativeOutputEvidence':None,'privateSyntheticLoginDiagnostic':None,'nativeDialogCueCounts':{},
  'applicationEvents':{'status':'no-events','matchedEventCount':0,'providerQueryFailureCount':1},'ownedWindowKinds':{},
  'descendantProcessKinds':{k:0 for k in ('rundll32','WerFault','dllhost','browser','other','HTKK')}}
 r.update(oracles());return r
def login_profile():
 return dict(retry.LOGIN_PROFILE,nativeControlKinds={'static':5,'button':4},postLoginWaitSeconds=20,postLoginTimeline=[],runtimeRoundTrip=False)
def khbs_gui(kind='round1-import'):
 # Synthetic copy of the gtgt-amendment-khbs-inspect result at the helper's Poll limit (all registry fields present).
 g={k:copy.deepcopy(v['default'])for k,v in retry.FIELDS.items()}
 g.update(status='failed',format='htkk-gui-reference-automation-v1',mode=retry.GTGT_KHBS_MODE,stage='profile-wait-timeout',failureCategory='none',waitSeconds=73,
  runtime='clr2-x86-custom-reference',sourcePinsVerified=True,editorKind='combo',visibleForms=1,spreadCount=1,sheetRows=75,sheetColumns=22,mstBoxesMatched=True,
  initialRequiredTextBlank=True,editingApiAvailable=True,performedInputCount=7,originalSaveInvoked=True,savedHeaderExists=True,savedHeaderChecksMatched=True,
  savedHeaderCheckedFieldCount=8,saveDialogKind='success-0002',profileClosed=True,mainMenuObserved=True,d1MenuClicked=True,gtgtPeriodObserved=True,menuRowCount=300,
  menuClickCount=2,periodControlCount=100,periodControls={'btnDongY':{'kind':'button','visible':True,'enabled':True}},periodYearMonthMatched=True,periodConfirmInvoked=True,
  gtgtWorkbookPinsVerified=True,gtgtMenuVersionMatched=True,gtgtPeriodModelMatched=True,gtgtSheetObserved=True,gtgtSheetNameMatched=True,gtgtDimensionsMatched=True,
  gtgtIdentityMatched=True,gtgtSignatureReady=True,periodAnnex12Matched=True,annex12SourcePinsMatched=True,annexSelectedCount=1,gtgtSheetCount=11,
  amendmentOpenLoadedSheets=11,amendmentOpenCloseInvoked=True,amendmentOpenPriorClosed=True,amendmentOpenDefaultsMatched=True,amendmentOpenConfirmInvoked=True,
  amendmentPriorSaveInvoked=True,amendmentPriorSaveSuccessAcknowledged=True,amendmentPriorDirtyCleared=True,amendmentPriorFileFresh=True,amendmentPriorFileScopeMatched=True,
  amendmentPriorXmlParsed=True,amendmentPriorFileBytes=10000,amendmentPriorFileSha256='1'*64,amendmentPriorSavedMoneyCount=27,
  roundtripImportCommandInvoked=True,gtgtAutoCalculationReady=True,gtgtBusinessInstanceMatched=True,webInputVerified=True,webImportInputSha256='2'*64,webSourceSha='3'*40,
  webCaseId='01GTGT-khbs-annex12-lan2-round-M10-2026',controlKinds={'form':1,'button':18,'spread':1},khbsDateTyped=True,khbsPeriodMatched=True,khbsImportInvoked=True,khbsOpenMainState=1,khbsRound=1)
 if kind in ('round1-annex','round2-export'):
  # The original import matched and the restored 01-2 head authorities progressed (row 3 of 7, second bounded wait).
  g.update(exportFilenameParentKind='combobox',roundtripImportDialogMatched=True,roundtripImportKeyboardCommitted=True,roundtripImportDialogSubmitted=True,
   roundtripImportPathMatched=True,roundtripImportSucceeded=True,annex12WebImportSheetMatched=True,annex12WebImportGroupCount=3,annex12WebImportRowCount=7,
   annex12WebImportDisplayEmptyMask=264,annex12WebHeadAuthorityRepairCount=11,annex12WebHeadAuthorityFailureMask=2048|(3<<6),annex12WebHeadAuthorityComboMask=1000,
   annex12WebHeadAuthorityListMask=2,khbsImportSucceeded=True,khbsImportPathMatched=True,khbsOriginalMoneyMatched=True,khbsSavedMoneyMatched=True,khbsPriorImportSucceeded=True,khbsOpenMainState=3)
 if kind=='round2-export':
  # Round 2 reached the original KHBS export Save dialog; it was never submitted, so no file exists.
  g.update(khbsRound=2,khbsRound2Opened=True,khbsPriorSummaryAcknowledged=True,khbsPriorSaveAcknowledged=True,khbsPriorFileSaved=True,khbsSummaryInvoked=True,
   khbsSummaryAcknowledged=True,khbsExportInvoked=True,khbsExportSchemaPinnedVerified=True,exportCommandInvoked=True,exportSchemaPinnedVerified=True,
   exportDestinationFresh=True,exportSelectorMatched=True,exportButtonInvoked=True,exportDialogMatched=True,annex12WebHeadAuthorityFailureMask=2048)
 return g
def run(records,steps_,collected=True,report_failure='skipped'):
 jobs={'total_count':2,'jobs':[{'name':'readiness','id':456,'conclusion':'failure','run_attempt':1,'steps':steps_},{'name':'report_failure','conclusion':report_failure}]}
 return jobs,records
def khbs_helper(kind='round1-import'):
 r=supplier(retry.GTGT_KHBS_MODE);r.update(blockedReason='GUI_REFERENCE_AUTOMATION_NOT_VERIFIED',guiAutomationPermitBoundary=dict(retry.PERMIT_ISSUED),syntheticLogin=login_profile(),guiReferenceAutomation=khbs_gui(kind))
 return run([TRUST_NOISE,FRAMEWORK_OK,WEB_FETCH,r,dict(retry.KHBS_NOT_STAGED)],steps(retry.KHBS_RETAIN))
def declaration_khbs(reason):
 r=supplier(retry.DECLARATION_KHBS_MODE);r['blockedReason']=reason
 if reason=='SYNTHETIC_LOGIN_NOT_VERIFIED':
  r['syntheticLogin']=dict(retry.LOGIN_NO_PROFILE,nextOwnedWindowObserved=True,newIdClicked=True,profileRecognition='not-verified',postLoginWaitSeconds=60,
   postLoginDeadlineSeconds=60,referenceAutomationStageAtLoginFailure='profile-controls-not-yet-unique')
 if reason=='TAX_ID_ORACLE_NOT_VERIFIED':
  # Run 47130933841 shape: oracle-timeout (compiled, the bounded run timed out); run 47130427451: compile-timeout of two oracles.
  r['taxIdOracle']={'status':'oracle-timeout','cases':0,'matched':0,'mismatches':0,'runtime':'unknown','compilerExitCode':0,'compilerErrorCodes':[],'compilerJobCleanupVerified':True,
   'oracleExitCode':None,'oracleJobCleanupVerified':True,'dllHashVerified':True,'originalMethodInvoked':False,'fullRoundTrip':False,'userDataUsed':False}
 return run([TRUST_NOISE,FRAMEWORK_OK,WEB_FETCH,r,dict(retry.DECLARATION_NOT_STAGED)],steps(retry.DECLARATION_RETAIN))
def startup_no_windows():
 # Run 47130572065 shape (declaration-web-import-inspect, gating): no root window and no hidden window at all in 90 s.
 r=supplier(retry.DECLARATION_MODE,'5.8.4')
 r.update(blockedReason='STARTUP_WINDOW_NOT_OBSERVED',processStarted=True,processAliveAfterWait=True,windowObserved=False,rootAppWindowObserved=False,mainWindowHandlePresent=False,
  startupContext='no-app-windows-on-current-desktop',appVisibleWindowCount=0,appHiddenWindowCount=0,childHiddenWindowCount=0,allVisibleWindowCount=10,childProcessCount=0,
  childVisibleWindowCount=0,preexistingHtkkProcessCount=0,loginReady=False,uiaStatus='not-probed',registrationNonzeroExitCount=0,registrationUnverifiedExitCount=0,
  registrationPostFailureCount=0,registrationAcknowledgementLimitReached=False,registrationDialogPosts=1,registrationExitCodes=[0],syntheticLoginRequested=True,
  startupWaitSeconds=90,startupLimitSeconds=90)
 return run([TRUST_NOISE,FRAMEWORK_OK,WEB_FETCH,r,dict(retry.DECLARATION_NOT_STAGED)],steps(retry.DECLARATION_RETAIN))
def connect(mode=retry.DECLARATION_KHBS_MODE):
 # Run 47131172334 shape: the pinned supplier download could not connect; nothing installed or launched.
 r={'version':'5.8.2','stage':'blocked','blockedReason':'SOURCE_DOWNLOAD_CONNECT','guiReferenceAutomationMode':mode,'sourceHashesVerified':False,'originalSourcesUnmodified':None,
  'officialDistributionFilesVerified':False,'msiAuthenticodeValid':False,'nativeHelperJobsStopped':True,'hostOutboundBlocked':False,'originalOutboundBlocked':False,
  'installExitCode':None,'processStarted':False,'referenceHostPreparation':None,'referenceHostResult':None,'taxDataUsed':False,'runtimeRoundTrip':False,
  'supplierProcessBoundary':dict(retry.SOURCE_NOT_LAUNCHED),'guiAutomationPermitBoundary':dict(retry.PERMIT_NOT_REACHED),'syntheticLogin':None,'guiReferenceAutomation':None,
  'privateGtgtExportEvidence':None,'privateWebNativeOutputEvidence':None,'nativeDialogCueCounts':{},'taxIdOracle':None,'profileAliasOracle':None,'commonHeaderOracle':None,
  'sourceDownloads':[{'format':'htkk-pinned-download-status-v1','status':'failed','failureCategory':'connect','httpStatus':None,'attemptCount':1,
   'attempts':[{'attempt':1,'category':'connect','httpStatus':None,'retryable':False}],'hashVerified':False,'partialFileRemoved':True,'timeoutSeconds':120,'maximumAttempts':2}]}
 return run([TRUST_NOISE,FRAMEWORK_OK,WEB_FETCH,r],steps(None,case_status='skipped'))
def supplier_of(records):return next(x for x in records if 'supplierProcessBoundary'in x)
def classify(jobs,records,version=None,collected=True):
 return retry.classify(jobs,records,version or supplier_of(records)['version'],collected=collected)

class KhbsHelperLimitTimeout(unittest.TestCase):
 def test_three_real_shapes_get_one_retry(self):
  for kind in ('round1-import','round1-annex','round2-export'):
   self.assertEqual(classify(*khbs_helper(kind)),'gtgt-khbs-helper-limit-timeout',kind)
   # A direct (gating) case whose own case-status step posted the failure qualifies the same way.
   self.assertEqual(classify(*khbs_helper(kind),collected=False),'gtgt-khbs-helper-limit-timeout',kind)
 def test_any_comparison_mismatch_output_or_message_is_never_retried(self):
  gui_mutations={
   'compared-matched':dict(khbsExportSucceeded=True,khbsTreeMatched=True,khbsLeafCount=400,khbsExportBytes=9000,khbsExportSha256='4'*64,stage='gtgt-amendment-khbs-inspected',status='matched'),
   'compared-mismatch':dict(khbsExportSucceeded=True,khbsTreeMatched=False,khbsLeafCount=400,khbsMismatchMask=4,khbsFirstDifferenceOrdinal=213,khbsExportBytes=9000,khbsExportSha256='4'*64),
   'not-matched-stage':dict(stage='gtgt-amendment-khbs-not-matched'),'mismatch-mask-only':dict(khbsMismatchMask=1),'leaf-count':dict(khbsLeafCount=1),
   'export-succeeded':dict(khbsExportSucceeded=True),'export-file':dict(exportFileExists=True,exportBytes=9000,exportSha256='4'*64,exportScopedFileCount=1,exportScopedXmlCount=1),
   'export-submitted':dict(exportDialogSubmitted=True),'export-ack':dict(exportSuccessAcknowledged=True),'khbs-bytes':dict(khbsExportBytes=1),'khbs-sha':dict(khbsExportSha256='4'*64),
   'import-rejected':dict(khbsImportMessageId=16,stage='gtgt-amendment-khbs-import-rejected'),'summary-rejected':dict(khbsSummaryMessageId=7),'export-rejected':dict(khbsExportMessageId=16,exportRejectedMessageId=16),
   'prior-save-rejected':dict(khbsPriorSaveMessageId=3),'post-save-timeout':dict(khbsPostSaveWaitMask=64,stage='gtgt-amendment-khbs-post-save-timeout'),
   'case-mismatch':dict(gtgtCaseMismatchMask=2),'header-mismatch':dict(savedHeaderMismatchMask=1),'web-compared':dict(webTaxValuesMatched=True,webTaxLeafCount=70),
   'reexport':dict(roundtripReexportSucceeded=True,roundtripReexportBytes=9000),'head-select-threw':dict(annex12WebHeadAuthorityFailureMask=2048|512),
   'head-combo-threw':dict(annex12WebHeadAuthorityFailureMask=1024),'head-unmet':dict(annex12WebHeadAuthorityFailureMask=2048|3),
   'exception':dict(failureCategory='operation-not-established'),'other-stage':dict(stage='gtgt-amendment-khbs-import-waiting'),'probe-timeout':dict(status='timed-out'),
   'short-wait':dict(waitSeconds=30),'unknown-field':dict(futureComparisonMatched=True),'other-mode-field':dict(declarationTreeMatched=True),
   'prior-unchecked':dict(amendmentPriorFileScopeMatched=False),'prior-bytes-without-file':dict(amendmentPriorFileSha256='',amendmentPriorFileBytes=10),
   'profile-not-closed':dict(profileClosed=False),'navigation':dict(gtgtIdentityMatched=False),'web-input':dict(webInputVerified=False),'web-hash':dict(webImportInputSha256='x'),
   'real-data':dict(realTaxpayerDataUsed=True),'mode':dict(mode='gtgt-web-import-inspect'),'stray-hex':dict(annex12ExportSha256='5'*64)}
  for name,update in gui_mutations.items():
   for kind in ('round1-annex','round2-export'):
    jobs,records=khbs_helper(kind);supplier_of(records)['guiReferenceAutomation'].update(copy.deepcopy(update))
    self.assertIsNone(classify(jobs,records),kind+':'+name)
 def test_export_chain_must_be_ordered_and_pinned(self):
  for name,update in {'dialog-without-button':dict(exportButtonInvoked=False),'command-without-khbs':dict(khbsExportInvoked=False),
    'khbs-without-command':dict(exportCommandInvoked=False,exportSelectorMatched=False,exportButtonInvoked=False,exportDialogMatched=False),
    'schema-unpinned':dict(khbsExportSchemaPinnedVerified=False),'destination':dict(exportDestinationFresh=False)}.items():
   jobs,records=khbs_helper('round2-export');supplier_of(records)['guiReferenceAutomation'].update(update)
   self.assertIsNone(classify(jobs,records),name)
 def test_report_steps_and_publication_must_show_nothing_retained(self):
  cases=('published','extra-web-files','declaration-status','missing-status','retain-failed','other-retain-ran','boundary','permit-unused','login','tax-data',
   'private-export','dialog-cue','roundtrip','declaration-mode','second-step-failed','host')
  for name in cases:
   jobs,records=khbs_helper('round2-export');r=supplier_of(records);s=jobs['jobs'][0]['steps']
   if name=='published':records[-1]={'format':retry.KHBS_NOT_STAGED['format'],'status':'published'}
   if name=='extra-web-files':records.append({'format':retry.WEB_PUBLICATION,'status':'rejected','code':'FILES'})
   if name=='declaration-status':records.append(dict(retry.DECLARATION_NOT_STAGED))
   if name=='missing-status':records.pop()
   if name=='retain-failed':next(x for x in s if x['name']==retry.KHBS_RETAIN)['conclusion']='failure'
   if name=='other-retain-ran':next(x for x in s if x['name']=='Retain verified synthetic GTGT export privately')['conclusion']='success'
   if name=='boundary':r['supplierProcessBoundary']['jobEmpty']=False
   if name=='permit-unused':r['guiAutomationPermitBoundary']=dict(retry.PERMIT_UNUSED)
   if name=='login':r['syntheticLogin']['profileSaveCloseMatched']=False
   if name=='tax-data':r['taxDataUsed']=True
   if name=='private-export':r['privateGtgtExportEvidence']={'bytes':1}
   if name=='dialog-cue':r['nativeDialogCueCounts']={'error':1}
   if name=='roundtrip':r['runtimeRoundTrip']=True
   if name=='declaration-mode':r['guiReferenceAutomationMode']=retry.DECLARATION_KHBS_MODE
   if name=='second-step-failed':next(x for x in s if x['name']==retry.FRAMEWORK)['conclusion']='failure'
   if name=='host':r['referenceHostResult']['status']='original-exited'
   self.assertIsNone(classify(jobs,records),name)

class DeclarationKhbsPreLogin(unittest.TestCase):
 def test_login_and_oracle_shapes_get_one_retry(self):
  self.assertEqual(classify(*declaration_khbs('SYNTHETIC_LOGIN_NOT_VERIFIED')),'synthetic-profile-startup-not-observed')
  self.assertEqual(classify(*declaration_khbs('TAX_ID_ORACLE_NOT_VERIFIED')),'gui-pre-export-timeout')
  jobs,records=declaration_khbs('TAX_ID_ORACLE_NOT_VERIFIED');r=supplier_of(records);r['version']='5.8.5'
  r['taxIdOracle'].update(status='compile-timeout',compilerExitCode=None)
  r['profileAliasOracle']={'status':'compile-timeout','cases':0,'matched':0,'mismatches':0,'compilerExitCode':None,'compilerErrorCodes':[],'compilerJobCleanupVerified':True,
   'oracleExitCode':None,'oracleJobCleanupVerified':True,'originalMethodInvoked':False,'userDataUsed':False}
  self.assertEqual(classify(jobs,records),'gui-pre-export-timeout')
 def test_same_pre_login_shapes_in_the_gtgt_khbs_family(self):
  for reason,expected in (('SYNTHETIC_LOGIN_NOT_VERIFIED','synthetic-profile-startup-not-observed'),('TAX_ID_ORACLE_NOT_VERIFIED','gui-pre-export-timeout')):
   jobs,records=declaration_khbs(reason);supplier_of(records)['guiReferenceAutomationMode']=retry.GTGT_KHBS_MODE
   records[-1]=dict(retry.KHBS_NOT_STAGED)
   for s in jobs['jobs'][0]['steps']:
    if s['name']==retry.DECLARATION_RETAIN:s['conclusion']='skipped'
    if s['name']==retry.KHBS_RETAIN:s['conclusion']='success'
   self.assertEqual(classify(jobs,records),expected,reason)
   # The other family's status record never stands in for this family's.
   records[-1]=dict(retry.DECLARATION_NOT_STAGED);self.assertIsNone(classify(jobs,records),reason)
 def test_login_progress_permit_or_gui_refuses(self):
  for name in ('profile-seen','permit','gui','stage','login-visible','diagnostic-evidence','declaration-published','cleanup'):
   jobs,records=declaration_khbs('SYNTHETIC_LOGIN_NOT_VERIFIED');r=supplier_of(records);login=r['syntheticLogin']
   if name=='profile-seen':login.update(profileWindowObserved=True,status='synthetic-profile-window-observed')
   if name=='permit':r['guiAutomationPermitBoundary']=dict(retry.PERMIT_ISSUED)
   if name=='gui':r['guiReferenceAutomation']=khbs_gui()
   if name=='stage':login['referenceAutomationStageAtLoginFailure']='waiting-for-profile-save-permit'
   if name=='login-visible':login['loginHidden']=False
   if name=='diagnostic-evidence':r['privateWebNativeOutputEvidence']={}
   if name=='declaration-published':records[-1]={'format':retry.DECLARATION_NOT_STAGED['format'],'status':'published'}
   if name=='cleanup':r['supplierProcessBoundary']['cleanupVerified']=False
   self.assertIsNone(classify(jobs,records),name)
 def test_oracle_mismatch_or_progress_refuses(self):
  for name in ('mismatch','cases-ran','method-invoked','other-mismatch','failed-case','cleanup','login','permit','gui'):
   jobs,records=declaration_khbs('TAX_ID_ORACLE_NOT_VERIFIED');r=supplier_of(records);o=r['taxIdOracle']
   if name=='mismatch':o.update(status='mismatch',mismatches=2)
   if name=='cases-ran':o['cases']=30
   if name=='method-invoked':o['originalMethodInvoked']=True
   if name=='other-mismatch':r['profileAliasOracle']['mismatches']=1
   if name=='failed-case':r['commonHeaderOracle']['failedCaseIndices']=[4]
   if name=='cleanup':o['oracleJobCleanupVerified']=False
   if name=='login':r['syntheticLogin']=dict(retry.LOGIN_NO_PROFILE)
   if name=='permit':r['guiAutomationPermitBoundary']=dict(retry.PERMIT_ISSUED)
   if name=='gui':r['guiReferenceAutomation']=khbs_gui()
   self.assertIsNone(classify(jobs,records),name)
 def test_real_declaration_khbs_mismatch_is_never_retried(self):
  # Shape of the declaration-export-not-matched / declaration-import-tick-not-matched runs of the same release.
  for stage,update in (('declaration-export-not-matched',dict(declarationTreeMatched=False,declarationTreeMismatchMask=32,declarationTreeFirstMismatchOrdinal=2)),
    ('declaration-import-tick-not-matched',dict(declarationTickMismatchMask=16))):
   jobs,records=declaration_khbs('GUI_REFERENCE_AUTOMATION_NOT_VERIFIED');r=supplier_of(records)
   r.update(guiAutomationPermitBoundary=dict(retry.PERMIT_ISSUED),syntheticLogin=login_profile())
   g={k:copy.deepcopy(v['default'])for k,v in retry.FIELDS.items()}
   g.update(status='failed',stage=stage,failureCategory='none',mode=retry.DECLARATION_KHBS_MODE,waitSeconds=200,**update)
   r['guiReferenceAutomation']=g
   self.assertIsNone(classify(jobs,records),stage);self.assertIsNone(classify(jobs,records,collected=False),stage)

class StartupWithoutAnyWindow(unittest.TestCase):
 def test_real_shape_gets_one_retry_also_when_gating(self):
  self.assertEqual(classify(*startup_no_windows()),'startup-window-not-observed')
  self.assertEqual(classify(*startup_no_windows(),collected=False),'startup-window-not-observed')
 def test_inconsistent_or_progressed_shapes_refuse(self):
  for name,update in {'hidden-root':dict(appHiddenWindowCount=1),'hidden-child':dict(childHiddenWindowCount=2),'empty-desktop':dict(allVisibleWindowCount=0),
    'context':dict(startupContext='session-zero'),'short':dict(startupWaitSeconds=30),'window':dict(windowObserved=True),'child-left':dict(childProcessCount=1),
    'registration-failed':dict(registrationNonzeroExitCount=1),'login':dict(syntheticLogin=dict(retry.LOGIN_NO_PROFILE)),'events':dict(applicationEvents={'matchedEventCount':1}),
    'werfault':dict(descendantProcessKinds={'WerFault':1}),'dialog':dict(ownedWindowKinds={'dialog':1}),'permit':dict(guiAutomationPermitBoundary=dict(retry.PERMIT_ISSUED)),
    'missing-count':dict(childHiddenWindowCount=None)}.items():
   jobs,records=startup_no_windows();supplier_of(records).update(copy.deepcopy(update))
   self.assertIsNone(classify(jobs,records),name)

class SourceDownloadConnect(unittest.TestCase):
 def test_real_shape_gets_one_retry_for_any_mode(self):
  for mode in (retry.DECLARATION_KHBS_MODE,retry.GTGT_KHBS_MODE,'gtgt-web-import-inspect',retry.DECLARATION_MODE):
   self.assertEqual(classify(*connect(mode)),'source-download-connect',mode)
  # A direct case: report_failure posted the failure.
  jobs,records=connect();jobs['jobs'][1]['conclusion']='success'
  self.assertEqual(classify(jobs,records,collected=False),'source-download-connect')
  # Without a failure on record (direct case, both callbacks skipped) nothing is classified.
  self.assertIsNone(classify(*connect(),collected=False))
 def test_earlier_verified_download_may_precede_the_failed_one(self):
  jobs,records=connect();r=supplier_of(records)
  r['sourceDownloads'].insert(0,{'format':'htkk-pinned-download-status-v1','status':'verified','failureCategory':'none','httpStatus':None,'attemptCount':1,
   'attempts':[{'attempt':1,'category':'none','httpStatus':None,'retryable':False}],'hashVerified':True,'partialFileRemoved':True,'timeoutSeconds':120,'maximumAttempts':2})
  self.assertEqual(classify(jobs,records),'source-download-connect')
 def test_other_download_failures_or_any_launch_refuse(self):
  mutations={'hash':lambda r:r['sourceDownloads'][0].update(failureCategory='hash'),'http':lambda r:r['sourceDownloads'][0].update(failureCategory='http',httpStatus=404),
   'partial-file':lambda r:r['sourceDownloads'][0].update(partialFileRemoved=False),'hash-verified':lambda r:r['sourceDownloads'][0].update(hashVerified=True),
   'attempt-category':lambda r:r['sourceDownloads'][0]['attempts'][0].update(category='timeout'),'attempt-count':lambda r:r['sourceDownloads'][0].update(attemptCount=2),
   'no-download':lambda r:r.update(sourceDownloads=[]),'cleanup':lambda r:r['supplierProcessBoundary'].update(cleanupVerified=False),
   'launched':lambda r:r['supplierProcessBoundary'].update(status='stopped-empty-job'),'started':lambda r:r.update(processStarted=True),
   'host':lambda r:r.update(referenceHostResult={'status':'original-starting'}),'oracle':lambda r:r.update(oracles()),'install':lambda r:r.update(installExitCode=0),
   'permit':lambda r:r['guiAutomationPermitBoundary'].update(uniquePathVerified=True),'gui':lambda r:r.update(guiReferenceAutomation=khbs_gui()),
   'tax':lambda r:r.update(taxDataUsed=True),'evidence':lambda r:r.update(privateGtgtExportEvidence={}),'reason':lambda r:r.update(blockedReason='SOURCE_DOWNLOAD_TIMEOUT'),
   'helpers':lambda r:r.update(nativeHelperJobsStopped=False),'mode':lambda r:r.update(guiReferenceAutomationMode='unknown-mode')}
  for name,mutate in mutations.items():
   jobs,records=connect();mutate(supplier_of(records));self.assertIsNone(classify(jobs,records),name)
  for name in ('retain-ran','publication','framework-failed','cancelled'):
   jobs,records=connect();s=jobs['jobs'][0]['steps']
   if name=='retain-ran':next(x for x in s if x['name']==retry.DECLARATION_RETAIN)['conclusion']='success'
   if name=='publication':records.append(dict(retry.DECLARATION_NOT_STAGED))
   if name=='framework-failed':next(x for x in s if x['name']==retry.FRAMEWORK)['conclusion']='failure'
   if name=='cancelled':next(x for x in s if x['name']=='Fetch fixed synthetic web XML privately')['conclusion']='cancelled'
   self.assertIsNone(classify(jobs,records),name)

class OneRetryThroughRecover(unittest.TestCase):
 # Each new category is queued once on attempt 1; a failed attempt 2 is final.
 def harness(self,jobs,records):
  run={'id':123,'repository':{'full_name':retry.BUILDER},'path':'.github/workflows/probe-htkk-windows.yml','event':'workflow_dispatch','head_branch':'main','head_sha':BUILDER,
   'run_attempt':1,'status':'completed','conclusion':'failure'}
  status={'state':'failure','description':'failed input:'+INPUT,'target_url':'https://github.com/congminh1254/htkk_builder/actions/runs/123'};calls=[];state=set()
  def get(repo,path):return records if path.endswith('/logs')else jobs if '/jobs?'in path else run
  def recover():return retry.recover(status,'htkk-native/synthetic',SOURCE,BUILDER,INPUT,get,lambda x:x,lambda *a:calls.append(a),'actions-placeholder',None,state,report=False)
  return run,calls,recover
 def test_each_category_retries_once_and_attempt_two_is_final(self):
  for name,(jobs,records) in {'khbs-helper':khbs_helper('round2-export'),'khbs-login':declaration_khbs('SYNTHETIC_LOGIN_NOT_VERIFIED'),
    'khbs-oracle':declaration_khbs('TAX_ID_ORACLE_NOT_VERIFIED'),'connect':connect()}.items():
   for x in records:
    if 'supplierProcessBoundary'in x:x['version']='5.8.1' # the default oracle of an unsuffixed context
   jobs['total_count']=len(jobs['jobs'])
   run,calls,recover=self.harness(jobs,records)
   self.assertTrue(recover(),name);self.assertEqual(len(calls),1,name);self.assertIn('/rerun-failed-jobs',calls[0][0])
   self.assertTrue(recover(),name);self.assertEqual(len(calls),1,name)
   run.update(run_attempt=2,status='completed',conclusion='failure');self.assertFalse(recover(),name);self.assertEqual(len(calls),1,name)
   # A fresh gate seeing attempt 2 failed never re-runs it either.
   run2,calls2,recover2=self.harness(jobs,records);run2.update(run_attempt=2);self.assertFalse(recover2(),name);self.assertEqual(calls2,[],name)
 def test_mismatch_shape_is_not_queued(self):
  jobs,records=khbs_helper('round2-export')
  for x in records:
   if 'supplierProcessBoundary'in x:x['version']='5.8.1';x['guiReferenceAutomation'].update(khbsExportSucceeded=True,khbsMismatchMask=4,khbsLeafCount=400,khbsExportBytes=9000,khbsExportSha256='4'*64)
  run,calls,recover=self.harness(jobs,records);self.assertFalse(recover());self.assertEqual(calls,[])

class ContractsMatchTheDriver(unittest.TestCase):
 def test_poll_limit_sets_profile_wait_timeout_and_khbs_names_exist(self):
  import pathlib
  root=pathlib.Path(__file__).parent
  poll=(root/'HtkkGuiReferenceAutomation.cs').read_text(encoding='utf-8')
  self.assertIn('if(!finished){SetStage(HtkkAutomationStage.ProfileWaitTimeout);finished=true;',poll)
  khbs=(root/'HtkkGtgtAmendmentKhbsInspection.cs').read_text(encoding='utf-8')
  self.assertIn('khbsTreeMatched=HtkkWebTaxComparison.CompareKhbs(',khbs)
  self.assertIn('khbsExportSucceeded=true;khbsExportBytes=exportBytes;khbsExportSha256=exportSha256;',khbs)
  annex=(root/'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
  self.assertIn('annex12WebHeadAuthorityFailureMask=(annex12WebHeadAuthorityFailureMask&2048)|((ordinal+1)<<6);',annex)
  self.assertIn('private const int Annex12MaxRestoredRows=7;',annex)
  for k in retry.KHBS_TIMEOUT_REQUIRED:
   if k not in ('status',):self.assertIn(k,retry.FIELDS,k)
  wf=(root.parent/'.github/workflows/probe-htkk-windows.yml').read_text(encoding='utf-8')
  for name in (retry.KHBS_RETAIN,retry.DECLARATION_RETAIN,retry.CASE_STATUS,retry.PROBE):self.assertIn('- name: '+name+'\n',wf)
  probe=(root/'probe-htkk-windows.ps1').read_text(encoding='utf-8')
  self.assertIn("else { 'no-app-windows-on-current-desktop' }",probe)
  self.assertIn("'connect' {'SOURCE_DOWNLOAD_CONNECT'}",probe)
  khbs_pub=(root/'publish-htkk-khbs-native-output.py').read_text(encoding='utf-8')
  self.assertIn("{'format':'htkk-khbs-native-output-publication-status-v1','status':'not-staged'}",khbs_pub)

if __name__=='__main__':unittest.main()
