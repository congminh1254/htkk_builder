"""One classified retry before tax execution; never retries mismatches or weakens evidence."""
import importlib.util,json,pathlib,re
_oracle_spec=importlib.util.spec_from_file_location('native_retry_oracle',pathlib.Path(__file__).with_name('htkk_oracle.py'));oracle=importlib.util.module_from_spec(_oracle_spec);_oracle_spec.loader.exec_module(oracle)
# Status contexts a retried case may carry: the registry context, or it plus a reviewed non-default oracle suffix.
CONTEXT=re.compile(r'htkk-native/[a-z0-9-]+('+'|'.join(re.escape(oracle.status_context('',v)) for v in oracle.VERSIONS if v!=oracle.DEFAULT)+')?')
BUILDER='congminh1254/htkk_builder';SOURCE='htkk-net/htkk_web'
FRAMEWORK='Check clean Framework UIA assembly readiness'
PROBE='Kiểm tra nguồn và điều kiện Windows'
RETAIN='Retain verified raw native web reexport privately'
CASE_STATUS='Report fixed native-case status privately'
# Declaration families retain through their own step; with nothing staged it succeeds and
# reports exactly 'not-staged' (no original export existed), so only the probe step fails.
DECLARATION_MODE='declaration-web-import-inspect'
DECLARATION_RETAIN='Retain raw native declaration export privately'
DECLARATION_NOT_STAGED={'format':'htkk-declaration-native-output-publication-status-v1','status':'not-staged'}
STARTUP_MODES=('gtgt-web-import-inspect',DECLARATION_MODE)
PROFILE_CLOSE_LIMIT=60
# Valid child phases short of 'complete'; 'invalid'/'unavailable' never qualify.
FRAMEWORK_RUNNING_PHASES=('not-started','client-loading','types-loading','modules-loading','cmdlets','result-writing')
# Exact pre-close progress of the timed-out GUI helper; every other field must still be unprogressed.
PROFILE_SAVED={'status':'timed-out','format':'htkk-gui-reference-automation-v1','mode':'gtgt-web-import-inspect','stage':'waiting-profile-close','failureCategory':'none','runtime':'clr2-x86-custom-reference','sourcePinsVerified':True,'spreadCount':1,'mstBoxesMatched':True,'initialRequiredTextBlank':True,'editingApiAvailable':True,'performedInputCount':7,'originalSaveInvoked':True,'savedHeaderExists':True,'savedHeaderChecksMatched':True,'savedHeaderCheckedFieldCount':8,'saveDialogKind':'success-0002','savedHeaderMismatchMask':0,'profileClosed':False,'realTaxpayerDataUsed':False,'runtimeRoundTrip':False}
DESCRIPTIVE=frozenset(('editorKind','visibleForms','sheetRows','sheetColumns','controlKinds','webCaseId','waitSeconds'))
UNPROGRESSED=(False,0,'','not-observed')
def _exact(value,expected):return all(type(value.get(k))is type(v)and value.get(k)==v for k,v in expected.items())
# The declaration driver checks its synthetic web input file (identity and hashes only, no HTKK step) right after the
# profile Save and before the Close; that check, and nothing else, may have progressed while the owner stayed open.
DECLARATION_PROFILE_INPUT={'webInputVerified':True}
def _profile_close_not_observed(gui,mode='gtgt-web-import-inspect'):
 # The original profile Save succeeded and the original Close was requested (the driver repeats it at
 # most twice), but the retained owner never hid within the fixed budget. No menu, period, sheet, money,
 # export, import or comparison progressed; a mismatch or terminal stage never matches.
 expected=dict(PROFILE_SAVED,mode=mode)
 if mode==DECLARATION_MODE:expected.update(DECLARATION_PROFILE_INPUT)
 if type(gui)is not dict or not _exact(gui,expected):return False
 if type(gui.get('waitSeconds'))is not int or gui['waitSeconds']<PROFILE_CLOSE_LIMIT or type(gui.get('webCaseId'))is not str:return False
 if type(gui.get('periodControls'))is not dict or gui['periodControls']:return False
 if mode==DECLARATION_MODE and any(type(gui.get(k,''))is not str or not re.fullmatch('[0-9a-f]{%d}'%n,gui.get(k,''))for k,n in WEB_INPUT_HASHES.items()):return False
 for k,v in gui.items():
  if k in expected or k in DESCRIPTIVE or k=='periodControls':continue
  if mode==DECLARATION_MODE and k in WEB_INPUT_HASHES:continue
  if type(v)not in (bool,int,str)or not any(type(v)is type(u)and v==u for u in UNPROGRESSED):return False
 return True
# Original export selector never appeared within the fixed GUI budget: the synthetic web
# input was verified and the pre-export money check matched, one original Kết xuất click was
# made, then nothing else happened. No selector, dialog, file, original HTKK message, import,
# re-export or web/XML comparison progressed, so no tax output exists that could mismatch.
EXPORT_PENDING=dict({k:v for k,v in PROFILE_SAVED.items() if k not in ('stage','profileClosed')},stage='gtgt-export-command-invoking',profileClosed=True,
 mainMenuObserved=True,d1MenuClicked=True,gtgtPeriodObserved=True,periodConfirmInvoked=True,gtgtSheetObserved=True,gtgtWorkbookPinsVerified=True,
 gtgtMenuVersionMatched=True,gtgtPeriodModelMatched=True,gtgtSheetNameMatched=True,gtgtDimensionsMatched=True,gtgtIdentityMatched=True,
 gtgtSignatureReady=True,gtgtCaseMoneyMatched=True,gtgtCaseMismatchMask=0,webInputVerified=True,
 webTaxValuesMatched=False,webCreationDateMatchedNativeBaseline=False,webServiceIdentityMatched=False,webTaxLeafCount=0,
 gtgtCt21AfterImportMatched=False,gtgtCt42AfterImportObserved=False,gtgtCt42LockedAfterImport=False,
 exportCommandInvoked=True,exportSchemaPinnedVerified=True,exportDestinationFresh=True,exportSelectorMatched=False,exportButtonInvoked=False,
 exportDialogMatched=False,exportDialogSubmitted=False,exportFileExists=False,exportXmlRootMatched=False,exportSyntheticIdentityMatched=False,
 exportSuccessAcknowledged=False,exportFilenameKeyboardCommitted=False,exportFilenameParentKind='not-observed',exportOriginalPathMatched=False,
 exportOriginalPathKind='not-observed',exportScopedFileCount=0,exportScopedXmlCount=0,exportBytes=0,exportSha256='',
 exportRejectedMessageId=0,importRejectedMessageId=0)
# Pre-export navigation/input state that legitimately varies per synthetic case; every
# other field (roundtrip, import, annex, declaration, amendment, unknown) must be unprogressed.
PRE_EXPORT_PREFIXES=('menu','period','gtgt','web')
def _export_selector_not_observed(gui):
 if type(gui)is not dict or not _exact(gui,EXPORT_PENDING):return False
 if type(gui.get('waitSeconds'))is not int or gui['waitSeconds']<PROFILE_CLOSE_LIMIT or type(gui.get('webCaseId'))is not str:return False
 for k,v in gui.items():
  if k in EXPORT_PENDING or k in DESCRIPTIVE:continue
  if k.startswith(PRE_EXPORT_PREFIXES)and not any(w in k for w in ('AfterImport','Reexport','Mismatch','Rejected')):
   if type(v)in (bool,int,str)or (k=='periodControls'and type(v)is dict):continue
   return False
  if type(v)not in (bool,int,str)or not any(type(v)is type(u)and v==u for u in UNPROGRESSED):return False
 return True
def _supplier_boundary(r,modes=('gtgt-web-import-inspect',)):
 # The probe report initialises these to null (probe-htkk-windows.ps1); a null or absent one is never this boundary
 # (release 47091671109: X86_REFERENCE_HOST_PREPARATION_FAILED left referenceHostResult null).
 boundary=r.get('supplierProcessBoundary');host=r.get('referenceHostResult')
 if type(boundary)is not dict or type(host)is not dict:return False
 if r.get('guiReferenceAutomationMode')not in modes or r.get('stage')!='blocked':return False
 if host.get('status')!='original-starting':return False
 if any(r.get(k)is not True for k in ('sourceHashesVerified','originalSourcesUnmodified','officialDistributionFilesVerified','msiAuthenticodeValid','nativeHelperJobsStopped','hostOutboundBlocked','originalOutboundBlocked')):return False
 if any(boundary.get(k)is not True for k in ('cleanupVerified','supplierStopped','rootStopped','jobEmpty')):return False
 return r.get('taxDataUsed')is False and r.get('runtimeRoundTrip')is False
# Pre-HTKK Windows process/Job boundary self-tests (probe-htkk-windows.yml, in order). Each
# spawns only its own synthetic fixture processes; they run before the synthetic web XML fetch,
# the supplier download and any HTKK launch, so no web input, tax data or output exists yet.
# Pure contract/policy self-tests (deterministic), the Framework UIA step (its own classified
# categories need its boundary record) and the web-tax comparison step are deliberately excluded.
SELFTEST_STEPS=('Check bounded native process and clean environment','Check bounded compiler diagnostics and complete cleanup',
 'Check bounded oracle Job cleanup and environment','Check supplier Job cleanup and retained identity boundary','Check UIA cleanup and bounded result boundary')
# The only JSON a readiness log may hold this early: the builder unittest step's source-update
# trust-check lines (metadata only, never ready). Any other record (supplier/probe report,
# Framework boundary, retained output, web or tax fields) means it is not this failure.
SELFTEST_NOISE_KEYS=frozenset(('result','failureCode','trustRequested','ready','trustStatus','credentialsSafe'))
def _selftest_noise(x):
 return type(x)is dict and set(x)<=SELFTEST_NOISE_KEYS and type(x.get('result'))is str and x.get('ready')is False and x.get('trustRequested',False)is False and all(v is None or type(v)in (bool,str)for v in x.values())
def _selftest_fixture_failed(job,records):
 # Exactly one readiness step failed and it is a listed self-test; every earlier step succeeded,
 # every later step (fetch, probe, retain, report) was skipped; only the runner's own post
 # steps may run afterwards. Attempt 1 only.
 steps=job.get('steps',[])
 if job.get('run_attempt')!=1 or type(job.get('run_attempt'))is not int or not steps:return False
 numbers=[s.get('number')for s in steps]
 if any(type(n)is not int for n in numbers)or numbers!=sorted(set(numbers)):return False
 failed=[i for i,s in enumerate(steps)if s.get('conclusion')!='success'and s.get('conclusion')!='skipped']
 if len(failed)!=1 or steps[failed[0]].get('conclusion')!='failure'or steps[failed[0]].get('name')not in SELFTEST_STEPS:return False
 i=failed[0]
 if any(s.get('conclusion')!='success'or s.get('status')!='completed'for s in steps[:i]):return False
 later=[s for s in steps[i+1:]if not(s.get('name','').startswith('Post ')or s.get('name')=='Complete job')]
 if any(s.get('conclusion')!='skipped'for s in later):return False
 if any(s.get('conclusion')!='success'for s in steps[i+1:]if s not in later):return False
 names=[s.get('name')for s in later]
 if any(names.count(n)!=1 for n in (PROBE,RETAIN,DECLARATION_RETAIN)):return False
 return all(_selftest_noise(x)for x in records)
# ---- gui-pre-export-timeout: one general, invariant-defined pre-tax timing category ----
# A bounded helper ran out of time before any native export file existed. It is defined by
# invariants instead of an exact stage so new GUI timing shapes need no new category: the helper
# result is 'timed-out' with failureCategory 'none' (the probe only reports 'timed-out' when the
# last valid result was neither matched nor terminal, and every mismatch/rejection stage is
# terminal), no export/output file or hash exists, no original HTKK message or dialog cue was
# seen, no import/re-export/web or declaration comparison progressed, every money or identity
# check that ran matched, and no private evidence was retained. Nothing exists that could
# mismatch, so a rerun can only reproduce the same fully verified evidence path.
REGISTRY=json.loads(pathlib.Path(__file__).with_name('htkk-native-automation-registry.json').read_text(encoding='utf-8'))
FIELDS=REGISTRY['resultFields'];STAGE_CATEGORIES={s['id']:s['category']for s in REGISTRY['stages']}
GUI_TIMEOUT_REQUIRED={'status':'timed-out','failureCategory':'none','format':'htkk-gui-reference-automation-v1','runtime':'clr2-x86-custom-reference',
 'sourcePinsVerified':True,'mstBoxesMatched':True,'initialRequiredTextBlank':True,'editingApiAvailable':True,'spreadCount':1,'performedInputCount':7,
 'originalSaveInvoked':True,'savedHeaderExists':True,'savedHeaderChecksMatched':True,'savedHeaderCheckedFieldCount':8,'saveDialogKind':'success-0002',
 'savedHeaderMismatchMask':0,'profileClosed':True,'mainMenuObserved':True,'webInputVerified':True,'realTaxpayerDataUsed':False,'runtimeRoundTrip':False,
 'exportFileExists':False,'exportBytes':0,'exportSha256':'','exportScopedFileCount':0,'exportScopedXmlCount':0,'exportRejectedMessageId':0,'importRejectedMessageId':0}
# Navigation/identity checks that precede the verified web input in each family.
GUI_TIMEOUT_NAVIGATION={'gtgt-web-import-inspect':('d1MenuClicked','gtgtPeriodObserved','periodConfirmInvoked','gtgtWorkbookPinsVerified','gtgtMenuVersionMatched',
  'gtgtPeriodModelMatched','gtgtSheetObserved','gtgtSheetNameMatched','gtgtDimensionsMatched','gtgtIdentityMatched'),
 DECLARATION_MODE:('declarationMenuClicked',)}
# Stage families that follow the verified web input (never profile lifecycle, menu or period).
GUI_TIMEOUT_STAGE_CATEGORIES={'gtgt-web-import-inspect':('sheet','annex12','export-roundtrip'),DECLARATION_MODE:('declaration',)}
# The only export flags that may have progressed: command, selector, button and dialog, each
# requiring the previous one. Submission, filename, path, file, XML, ack and hashes may not.
PRE_FILE_EXPORT=('exportCommandInvoked','exportSelectorMatched','exportButtonInvoked','exportDialogMatched')
PRE_FILE_EXPORT_PINS=('exportSchemaPinnedVerified','exportDestinationFresh')
WEB_INPUT_HASHES={'webImportInputSha256':64,'webSourceSha':40}
COMPARISON_PREFIXES=('roundtrip','declarationImport','declarationCell','declarationSchema','declarationServiceIdentity','declarationCreationDate','declarationXml',
 'declarationTree','annex12Web','annex12Export','annex12Nonzero','amendment')
COMPARISON_FIELDS=('webTaxValuesMatched','webCreationDateMatchedNativeBaseline','webServiceIdentityMatched','webTaxLeafCount')
# Stage words that mean an original message, a mismatch, an output being written/checked, a
# saved declaration, or a later import/re-export/comparison phase.
GUI_TIMEOUT_STAGE_WORDS=('mismatch','not-matched','unmatched','rejected','not-unique','hidden','missing','unavailable','invalid','not-verified','not-established',
 'preexists','success','inspected','saved','save','writing','validating','import','reexport','roundtrip','amendment','lifecycle')
def _field_ok(k,v):
 spec=FIELDS.get(k)
 if spec is None:return False
 kind=spec['kind']
 if kind=='boolean':return type(v)is bool
 if kind=='integer':return type(v)is int and spec.get('minimum',0)<=v<=spec.get('maximum',v)
 if kind=='hex':return type(v)is str and (v==''or re.fullmatch('[0-9a-f]{%d}'%spec['length'],v)is not None)
 if kind=='string':return type(v)is str and len(v)<=spec.get('maximumLength',4096)
 if kind=='enum':return type(v)is str and (v in spec['values']if 'values'in spec else True)
 if kind=='object':return type(v)is dict and all(type(a)is str and (type(b)is int or(type(b)is dict and all(type(x)is str and type(y)in(bool,int,str)for x,y in b.items())))for a,b in v.items())
 return False
def _must_stay_default(k):
 low=k.lower()
 if 'export'in low and 'beforeexport'not in low and k not in PRE_FILE_EXPORT+PRE_FILE_EXPORT_PINS:return True
 if k.startswith(COMPARISON_PREFIXES)or k in COMPARISON_FIELDS or 'AfterImport'in k or 'Reexport'in k:return True
 if 'mismatch'in low or 'FailureMask'in k or 'RejectedMessageId'in k or 'Cue'in k:return True
 return (FIELDS[k]['kind']=='hex'and k not in WEB_INPUT_HASHES)or k.endswith(('Bytes','FileExists','FileCount','XmlCount'))
# Narrow sibling: the original GTGT export Save dialog was matched (its filename editor sits in
# the verified common-dialog combo) and keyboard focus/typing into that editor could not be
# established (HtkkGtgtExportInspection.TrySubmitOriginalFileDialog throws
# InvalidOperationException -> 'operation-not-established' when focus is lost, the focus gate
# times out, or the typed text does not read back). It fails before the filename is committed
# or Save is pressed, so no file can exist. Only these six generated export filename stages
# qualify: never the import dialog, annex12, declaration, period, sheet or any later stage.
EXPORT_DIALOG_STAGES=tuple(REGISTRY['dynamicStageMappings']['filenameDialog']['export'].values())
EXPORT_DIALOG_FAILURE={'status':'failed','failureCategory':'operation-not-established','exportDialogMatched':True,'exportFilenameKeyboardCommitted':False,'exportDialogSubmitted':False}
EXPORT_DIALOG_EDITOR_KINDS=('combobox','combobox-ex')
def _export_dialog_not_established(gui,mode):
 return mode=='gtgt-web-import-inspect'and _exact(gui,EXPORT_DIALOG_FAILURE)and gui.get('stage')in EXPORT_DIALOG_STAGES and gui.get('exportFilenameParentKind')in EXPORT_DIALOG_EDITOR_KINDS
def _gui_pre_export_timeout(gui,mode):
 if type(gui)is not dict or mode not in GUI_TIMEOUT_NAVIGATION:return False
 dialog=_export_dialog_not_established(gui,mode)
 required=dict(GUI_TIMEOUT_REQUIRED,mode=mode)
 if dialog:required.update(status='failed',failureCategory='operation-not-established')
 if not _exact(gui,required):return False
 # A timeout spent the whole budget; a dialog failure ends early (terminal), at any time.
 if type(gui.get('waitSeconds'))is not int or gui['waitSeconds']<(0 if dialog else PROFILE_CLOSE_LIMIT):return False
 stage=gui.get('stage')
 if type(stage)is not str or STAGE_CATEGORIES.get(stage)not in GUI_TIMEOUT_STAGE_CATEGORIES[mode]or any(w in stage for w in GUI_TIMEOUT_STAGE_WORDS):return False
 for k,v in gui.items():
  if k in ('status','waitSeconds'):continue
  if not _field_ok(k,v):return False # Unknown keys or out-of-contract values never qualify.
  default=FIELDS[k]['default'];active=FIELDS[k].get('activeModes')
  # The editor's parent class is recorded just before the dialog is marked matched.
  if k=='exportFilenameParentKind'and gui.get('exportDialogMatched')is True and v in EXPORT_DIALOG_EDITOR_KINDS:continue
  if (_must_stay_default(k)or(active is not None and mode not in active))and not(type(v)is type(default)and v==default):return False
 if any(gui.get(k)is not True for k in GUI_TIMEOUT_NAVIGATION[mode]):return False
 if any(type(gui.get(k,''))is not str or not re.fullmatch('[0-9a-f]{%d}'%n,gui.get(k,''))for k,n in WEB_INPUT_HASHES.items()):return False
 if type(gui.get('webCaseId'))is not str:return False
 flags=[gui.get(k,False)for k in PRE_FILE_EXPORT]
 if any(type(x)is not bool for x in flags)or any(flags[i]and not flags[i-1]for i in range(1,len(flags))):return False
 if flags[0]and any(gui.get(k)is not True for k in PRE_FILE_EXPORT_PINS):return False
 if stage.startswith(('gtgt-export-','declaration-export-'))and not flags[0]:return False
 if mode=='gtgt-web-import-inspect':
  # Pre-export money check: it ran (and must have matched) before any export command.
  money=gui.get('gtgtCaseMoneyCount',0)
  if (flags[0]or money)and(gui.get('gtgtCaseMoneyMatched')is not True or not money):return False
  if gui.get('periodNoAnnexMatched')is True and any(k.startswith(('annex12','annexSelected'))and gui[k]!=FIELDS[k]['default']for k in gui if k in FIELDS):return False
 return True
# ---- gtgt-reexport-dialog-timeout: the re-export Save dialog timed out after a fully matched first export and import ----
# Run 46956889663 (release 46948893744, gating 01GTGT-noactivity-uncheck-sale10-M10-2026): timed-out at
# gtgt-export-filename-keyboard-selected in the RE-export dialog (the re-export reuses the export dialog stages). The first
# original export file existed and matched (XML root, synthetic identity, pinned schema, original path, one scoped XML, the
# 27 case money values with mismatch mask 0); the original import of it matched (path, sheet, 27 money values, ct42, and
# ct21 when the case checks it) and the re-export command was invoked, which the driver only does after that check passed.
# The re-export dialog was never submitted and no re-export file, comparison or private evidence exists. Every recorded
# mismatch, rejection, failure mask or later comparison refuses the retry. One retry; attempt 2 must pass in full.
REEXPORT_DIALOG_STAGES=EXPORT_DIALOG_STAGES+('gtgt-export-file-dialog-waiting',)
REEXPORT_REQUIRED={'status':'timed-out','failureCategory':'none','format':'htkk-gui-reference-automation-v1','mode':'gtgt-web-import-inspect','runtime':'clr2-x86-custom-reference',
 'sourcePinsVerified':True,'mstBoxesMatched':True,'initialRequiredTextBlank':True,'editingApiAvailable':True,'spreadCount':1,'performedInputCount':7,
 'originalSaveInvoked':True,'savedHeaderExists':True,'savedHeaderChecksMatched':True,'savedHeaderCheckedFieldCount':8,'saveDialogKind':'success-0002',
 'savedHeaderMismatchMask':0,'profileClosed':True,'mainMenuObserved':True,'webInputVerified':True,'realTaxpayerDataUsed':False,'runtimeRoundTrip':False,
 # First export: written to the expected path, original success acknowledged, and matched.
 'exportCommandInvoked':True,'exportSchemaPinnedVerified':True,'exportDestinationFresh':True,'exportFilenameKeyboardCommitted':True,'exportFileExists':True,
 'exportXmlRootMatched':True,'exportSyntheticIdentityMatched':True,'exportSuccessAcknowledged':True,'exportOriginalPathMatched':True,'exportOriginalPathKind':'expected-path',
 'exportScopedFileCount':1,'exportScopedXmlCount':1,'exportRejectedMessageId':0,'importRejectedMessageId':0,
 'gtgtCaseMoneyMatched':True,'gtgtCaseMoneyCount':27,'gtgtCaseMismatchMask':0,
 # Original import round trip matched, then the re-export command (only issued after that check passed).
 'roundtripImportCommandInvoked':True,'roundtripImportDialogMatched':True,'roundtripImportKeyboardCommitted':True,'roundtripImportDialogSubmitted':True,
 'roundtripImportPathMatched':True,'roundtripImportSheetMatched':True,'roundtripImportSucceeded':True,'roundtripImportCheckedMoneyCount':27,
 'gtgtCt42AfterImportObserved':True,'roundtripReexportCommandInvoked':True,
 # Re-export dialog reached (button invoked) but never submitted; nothing re-exported or compared.
 'exportButtonInvoked':True,'exportSelectorMatched':True,'exportDialogSubmitted':False,'roundtripReexportSucceeded':False,'roundtripReexportBytes':0,'roundtripReexportSha256':'',
 'roundtripXmlExactMatched':False,'webTaxValuesMatched':False,'webCreationDateMatchedNativeBaseline':False,'webServiceIdentityMatched':False,'webTaxLeafCount':0}
REEXPORT_FIRST_EXPORT_HASHES={'exportSha256':64}
def _reexport_dialog_timeout(gui):
 if type(gui)is not dict or not _exact(gui,REEXPORT_REQUIRED):return False
 if gui.get('stage')not in REEXPORT_DIALOG_STAGES or type(gui.get('stage'))is not str:return False
 if type(gui.get('waitSeconds'))is not int or gui['waitSeconds']<PROFILE_CLOSE_LIMIT or type(gui.get('webCaseId'))is not str:return False
 if type(gui.get('exportBytes'))is not int or gui['exportBytes']<1:return False
 if any(type(gui.get(k,''))is not str or not re.fullmatch('[0-9a-f]{%d}'%n,gui.get(k,''))for k,n in dict(WEB_INPUT_HASHES,**REEXPORT_FIRST_EXPORT_HASHES).items()):return False
 # The dialog-matched flag needs its editor class; a waiting stage has neither.
 if gui.get('exportDialogMatched')is True:
  if gui.get('exportFilenameParentKind')not in EXPORT_DIALOG_EDITOR_KINDS:return False
 elif gui.get('exportDialogMatched')is not False or gui['stage']!='gtgt-export-file-dialog-waiting':return False
 # ct21 cases: the imported ct21 must match too.
 if gui.get('gtgtCt21CaseMatched')is True and gui.get('gtgtCt21AfterImportMatched')is not True:return False
 for k,v in gui.items():
  if k in ('status','waitSeconds'):continue
  if not _field_ok(k,v):return False # Unknown keys or out-of-contract values never qualify.
  if k in REEXPORT_REQUIRED or k in WEB_INPUT_HASHES or k in REEXPORT_FIRST_EXPORT_HASHES or k in ('exportBytes','exportDialogMatched','exportFilenameParentKind'):continue
  default=FIELDS[k]['default'];active=FIELDS[k].get('activeModes');low=k.lower()
  later=k.startswith(('roundtripReexport','declaration','amendment','khbs','annex12Web','annex12Export','annex12Nonzero'))or 'Reexport'in k
  flagged='mismatch'in low or 'FailureMask'in k or 'RejectedMessageId'in k or 'Cue'in k
  if (later or flagged or(active is not None and 'gtgt-web-import-inspect'not in active))and not(type(v)is type(default)and v==default):return False
 return True
# Pre-GUI equivalent: one bounded original-DLL oracle helper (compile or run) timed out before
# login, permit, web input or GUI; no oracle case ran, and every other oracle matched or also
# only timed out (a mismatch is never retried).
ORACLES=(('taxIdOracle','TAX_ID_ORACLE_NOT_VERIFIED'),('profileAliasOracle','PROFILE_ALIAS_ORACLE_NOT_VERIFIED'),('commonHeaderOracle','COMMON_HEADER_ORACLE_NOT_VERIFIED'))
ORACLE_TIMEOUTS=('compile-timeout','oracle-timeout')
def _oracle_clean(o):
 return type(o)is dict and o.get('mismatches',0)==0 and type(o.get('mismatches',0))is int and o.get('failedCaseIndices',[])==[] and o.get('userDataUsed')is False and o.get('compilerJobCleanupVerified')is True and o.get('oracleJobCleanupVerified')is True
def _oracle_helper_timeout(r):
 states=[r.get(k)for k,_ in ORACLES]
 if not all(_oracle_clean(o)and o.get('status')in ('matched',)+ORACLE_TIMEOUTS for o in states):return False
 first=[i for i,o in enumerate(states)if o['status']!='matched']
 if not first or r.get('blockedReason')!=ORACLES[first[0]][1]:return False
 for o in (states[i]for i in first):
  if o.get('cases',0)!=0 or o.get('matched',0)!=0 or o.get('originalMethodInvoked',False)is not False or o.get('compilerErrorCodes',[])!=[]:return False
  if o.get('oracleExitCode')is not None or(o['status']=='compile-timeout'and o.get('compilerExitCode')is not None)or(o['status']=='oracle-timeout'and o.get('compilerExitCode')!=0):return False
 return r.get('syntheticLogin')is None and 'syntheticLogin'in r and 'guiReferenceAutomation'in r and r['guiReferenceAutomation']is None
EVIDENCE_STEP_PREFIXES=('Retain ','Publish ')
def _no_retained_evidence(steps,own,conclusion):
 # Every other retain/publish step after the probe was skipped; only the mode's own retain step
 # ran, with the fixed no-output conclusion. No step was cancelled or otherwise unknown.
 names=[s.get('name')for s in steps]
 if names.count(PROBE)!=1 or names.count(own)!=1 or names.index(own)<names.index(PROBE):return False
 if any(s.get('conclusion')not in ('success','skipped','failure')for s in steps):return False
 for s in steps[names.index(PROBE)+1:]:
  if s.get('name')==own:
   if s.get('conclusion')!=conclusion:return False
  elif str(s.get('name')).startswith(EVIDENCE_STEP_PREFIXES)and s.get('conclusion')!='skipped':return False
 return True
def _declaration_status(records):return any(x.get('format')==DECLARATION_NOT_STAGED['format']for x in records)
def _pre_export_report(r,mode):
 return all(k in r and r[k]is None for k in ('privateGtgtExportEvidence','privateWebNativeOutputEvidence'))and r.get('nativeDialogCueCounts',{})=={} and r.get('taxDataUsed')is False and _supplier_boundary(r,(mode,))
def _gui_pre_export_branch(r,mode,permit,login):
 if not _pre_export_report(r,mode):return False
 if r.get('blockedReason')=='GUI_REFERENCE_AUTOMATION_NOT_VERIFIED':
  if not _exact(permit,{'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':True,'absentAfterCleanup':False}):return False
  if type(login)is not dict or not _exact(login,dict(LOGIN,status='synthetic-profile-window-observed',profileWindowObserved=True,newIdClicked=True,nextOwnedWindowObserved=True,profileMainCaptionMatched=True,profileSaveCloseMatched=True)):return False
  return _gui_pre_export_timeout(r.get('guiReferenceAutomation'),mode)and r['guiReferenceAutomation'].get('mode')==r.get('guiReferenceAutomationMode')
 if any(r.get('blockedReason')==reason for _,reason in ORACLES):
  return _exact(permit,{'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':False,'absentAfterCleanup':True})and _oracle_helper_timeout(r)
 return False
# Pre-login startup flake (run 42293586893, also 42250602039): the clean HTKK root stayed alive
# at original-starting with only hidden windows until the bounded startup wait ran out. No login,
# UIA scan, permit, GUI automation, web input, tax data or export existed; all oracles matched.
STARTUP_WAIT_FLOOR=45
STARTUP_REPORT={'processStarted':True,'processAliveAfterWait':True,'windowObserved':False,'rootAppWindowObserved':False,'mainWindowHandlePresent':False,
 'appVisibleWindowCount':0,'childProcessCount':0,'childVisibleWindowCount':0,'preexistingHtkkProcessCount':0,
 'loginReady':False,'uiaStatus':'not-probed','registrationNonzeroExitCount':0,'registrationUnverifiedExitCount':0,'registrationPostFailureCount':0,
 'registrationAcknowledgementLimitReached':False,'syntheticLoginRequested':True,'nativeDialogCueCounts':{}}
# Declaration profile-close flake (release 46906118817: runs 46913831482, 46914303257, 46914567640; earlier 46813760037):
# Save 0002 and all 8 header checks matched, the original Close was requested, the owner stayed open to the 120 s
# limit. The permit was issued and is still present before owned-file deletion; nothing was staged or retained.
def _declaration_profile_close(r,permit,login):
 if r.get('blockedReason')!='GUI_REFERENCE_AUTOMATION_NOT_VERIFIED' or r.get('guiReferenceAutomationMode')!=DECLARATION_MODE:return False
 if not _exact(permit,{'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':True,'absentAfterCleanup':False}):return False
 if type(login)is not dict or not _exact(login,dict(LOGIN,status='synthetic-profile-window-observed',profileWindowObserved=True,newIdClicked=True,nextOwnedWindowObserved=True,profileMainCaptionMatched=True,profileSaveCloseMatched=True)):return False
 return _pre_export_report(r,DECLARATION_MODE)and _profile_close_not_observed(r.get('guiReferenceAutomation'),DECLARATION_MODE)
def _pre_login_clean(r,mode,permit):
 # Shared pre-login evidence: no permit, login, GUI automation, export/output evidence, crash
 # event, dialog cue or unexpected process/window kind; all oracles matched; clean supplier.
 if not _exact(permit,{'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':False,'absentAfterCleanup':True}):return False
 if any(k not in r or r[k]is not None for k in ('syntheticLogin','guiReferenceAutomation','privateGtgtExportEvidence','privateWebNativeOutputEvidence','privateSyntheticLoginDiagnostic')):return False
 if not all(_oracle_clean(r.get(k))and r[k].get('status')=='matched' for k,_ in ORACLES):return False
 events=r.get('applicationEvents')
 if type(events)is not dict or events.get('matchedEventCount')!=0 or type(events.get('matchedEventCount'))is not int:return False
 # Only (hidden) WinForms windows of the root may exist; no dialog or other window kind.
 owned=r.get('ownedWindowKinds')
 if type(owned)is not dict or set(owned)-{'winforms'} or any(type(v)is not int or v<0 for v in owned.values()):return False
 kinds=r.get('descendantProcessKinds')
 if type(kinds)is not dict or any(type(v)is not int or v!=0 for v in kinds.values()):return False
 return _supplier_boundary(r,(mode,))
# Second startup shape (run 47130572065, release 47118461226, gating 01GTGT-TT89-sale10-M10-2026, declaration family): the
# registration child came and went (one acknowledged dialog, exit 0, no child left), but the root never created any window
# in the 90 s wait: startupContext 'no-app-windows-on-current-desktop' (probe-htkk-windows.ps1 picks it only when other
# windows are visible on the desktop and neither the root nor a child has a hidden window). Everything else is the same
# pre-login evidence as the hidden-window shape.
def _startup_context_ok(r):
 counts=[r.get(k)for k in ('appHiddenWindowCount','childHiddenWindowCount','allVisibleWindowCount')]
 if r.get('startupContext')=='only-hidden-app-windows':return type(counts[0])is int and counts[0]>=1
 if r.get('startupContext')=='no-app-windows-on-current-desktop':
  return all(type(c)is int for c in counts)and counts[0]==0 and counts[1]==0 and counts[2]>=1
 return False
def _startup_window_not_observed(r,mode,permit):
 if r.get('blockedReason')!='STARTUP_WINDOW_NOT_OBSERVED' or not _exact(r,STARTUP_REPORT):return False
 if type(r.get('startupWaitSeconds'))is not int or r['startupWaitSeconds']<STARTUP_WAIT_FLOOR:return False
 if not _startup_context_ok(r):return False
 return _pre_login_clean(r,mode,permit)
# Login-not-ready flake (run 42310240317 attempt 2, 01GTGT-zero-M10-2026): the first visible root
# window appeared at 27 s while the original UI thread was still busy, so the bounded UIA login
# scan timed out (or, after rescans, still saw no ready login form). No login was attempted.
LOGIN_NOT_READY_REPORT={'processStarted':True,'processAliveAfterWait':True,'windowObserved':True,'rootAppWindowObserved':True,'startupContext':'visible-app-or-child-window',
 'childProcessCount':0,'childVisibleWindowCount':0,'preexistingHtkkProcessCount':0,'loginReady':False,'registrationNonzeroExitCount':0,'registrationUnverifiedExitCount':0,
 'registrationPostFailureCount':0,'registrationAcknowledgementLimitReached':False,'syntheticLoginRequested':True,'nativeDialogCueCounts':{},'uiaHelpersStopped':True,
 'uiaProviderProcessMismatchCount':0,'uiaHelperParseErrorCount':0}
LOGIN_NOT_READY_UIA=(('uia-timeout','helper-timeout'),('scanned','none'),('bounded-partial','none'))
def _login_not_ready(r,mode,permit):
 if r.get('blockedReason')!='SYNTHETIC_LOGIN_NOT_READY' or not _exact(r,LOGIN_NOT_READY_REPORT):return False
 if (r.get('uiaStatus'),r.get('uiaHelperFailureCategory'))not in LOGIN_NOT_READY_UIA or any(type(r.get(k))is not str for k in ('uiaStatus','uiaHelperFailureCategory')):return False
 if type(r.get('appVisibleWindowCount'))is not int or r['appVisibleWindowCount']<1 or type(r.get('startupWaitSeconds'))is not int:return False
 return _pre_login_clean(r,mode,permit)
LOGIN={'fixtureDirectoryPreexisting':False,'fixtureDirectoryCreated':True,'syntheticIdentifierOnly':True,'realTaxpayerDataUsed':False,'inputVerified':True,'loginClicked':True,'loginHidden':True,'runtimeRoundTrip':False}
PERMIT_KEYS={'uniquePathVerified','initiallyAbsent','authorizationAttempted','absentAfterCleanup'}
PERMIT_UNUSED={'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':False,'absentAfterCleanup':True}
PERMIT_ISSUED={'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':True,'absentAfterCleanup':False}
LOGIN_PROFILE=dict(LOGIN,status='synthetic-profile-window-observed',profileWindowObserved=True,newIdClicked=True,nextOwnedWindowObserved=True,profileMainCaptionMatched=True,profileSaveCloseMatched=True)
LOGIN_NO_PROFILE=dict(LOGIN,status='next-window-not-yet-identified',profileWindowObserved=False)
WEB_PUBLICATION='htkk-web-native-output-publication-status-v1'
# ---- KHBS families (release 47118461226, collector 47131334217) ----
# Both KHBS modes retain through their own step. With nothing staged it succeeds and prints exactly one 'not-staged'
# record (publish-htkk-declaration-native-output.py / publish-htkk-khbs-native-output.py), so only the probe step fails.
DECLARATION_KHBS_MODE='declaration-amendment-khbs-inspect'
GTGT_KHBS_MODE='gtgt-amendment-khbs-inspect'
KHBS_RETAIN='Retain raw native KHBS export privately'
KHBS_NOT_STAGED={'format':'htkk-khbs-native-output-publication-status-v1','status':'not-staged'}
KHBS_FAMILY={DECLARATION_KHBS_MODE:(DECLARATION_RETAIN,DECLARATION_NOT_STAGED),GTGT_KHBS_MODE:(KHBS_RETAIN,KHBS_NOT_STAGED)}
PUBLICATION_FORMATS=(WEB_PUBLICATION,DECLARATION_NOT_STAGED['format'],KHBS_NOT_STAGED['format'])
# Helper stages a login can stop at before any permit: the profile was not (uniquely) recognised yet.
LOGIN_FAILURE_STAGES=('not-started','waiting-for-profile','profile-controls-not-yet-unique')
# gtgt-khbs-helper-limit-timeout. Runs 47130316724, 47130307422, 47130276145 (01GTGT-khbs-annex12-lan1-add-plant,
# -lan2-round, -lan2-ct10): the GUI helper's own Poll limit (120 s for this mode, HtkkGuiReferenceAutomation.Poll) ran out
# while it was still driving HTKK. Poll then sets the terminal stage 'profile-wait-timeout' with failureCategory 'none'
# (an exception, a rejected message or a comparison sets another stage or category). The three runs stopped at different
# points: the KHBS import of round 1, the restored 01-2 annex of round 1, and the round-2 export Save dialog. In all of
# them the profile was saved and closed, the prior was saved and its money checks matched, and no KHBS export file existed:
# khbsExportSucceeded, the KHBS tree comparison (khbsTreeMatched, khbsLeafCount, khbsMismatchMask) and every
# original-message id are still at their defaults. Nothing exists that could match or mismatch the web.
KHBS_TIMEOUT_REQUIRED=dict({k:v for k,v in GUI_TIMEOUT_REQUIRED.items() if k!='status'},status='failed',stage='profile-wait-timeout',mode=GTGT_KHBS_MODE,
 exportDialogSubmitted=False,exportFilenameKeyboardCommitted=False,exportXmlRootMatched=False,exportSyntheticIdentityMatched=False,exportSuccessAcknowledged=False,
 exportOriginalPathMatched=False,khbsExportSucceeded=False,khbsIdentityMatched=False,khbsCreationDateValid=False,khbsTreeMatched=False,khbsLeafCount=0,
 khbsMismatchMask=0,khbsFirstDifferenceOrdinal=0,khbsExportBytes=0,khbsExportSha256='',khbsImportMessageId=0,khbsSummaryMessageId=0,khbsExportMessageId=0,
 khbsPriorSaveMessageId=0,khbsPostSaveWaitMask=0,webTaxValuesMatched=False,webCreationDateMatchedNativeBaseline=False,webServiceIdentityMatched=False,webTaxLeafCount=0)
# Hex values that may exist: the verified web input, and the prior HTKK saved for the amendment (its checks must have matched).
KHBS_TIMEOUT_HASHES=('webImportInputSha256','webSourceSha','amendmentPriorFileSha256')
KHBS_PRIOR_CHECKS=('amendmentPriorSaveInvoked','amendmentPriorSaveSuccessAcknowledged','amendmentPriorFileFresh','amendmentPriorFileScopeMatched','amendmentPriorXmlParsed')
# annex12WebHeadAuthorityFailureMask is a progress register: bits 6-8 hold the row being restored and 2048 records the
# bounded second wait; 512, 1024 and bits 0-5 are only set just before an exception (HtkkGtgtAnnex12ExportInspection.cs).
ANNEX12_HEAD_PROGRESS_BITS=2048|448
def _khbs_helper_limit_timeout(gui):
 if type(gui)is not dict or not _exact(gui,KHBS_TIMEOUT_REQUIRED):return False
 if type(gui.get('waitSeconds'))is not int or gui['waitSeconds']<PROFILE_CLOSE_LIMIT or type(gui.get('webCaseId'))is not str:return False
 if any(gui.get(k)is not True for k in GUI_TIMEOUT_NAVIGATION['gtgt-web-import-inspect']):return False
 if any(type(gui.get(k,''))is not str or not re.fullmatch('[0-9a-f]{%d}'%n,gui.get(k,''))for k,n in WEB_INPUT_HASHES.items()):return False
 for k,v in gui.items():
  if k in ('status','waitSeconds'):continue
  if not _field_ok(k,v):return False # Unknown keys or out-of-contract values never qualify.
  default=FIELDS[k]['default'];active=FIELDS[k].get('activeModes');low=k.lower();unchanged=type(v)is type(default)and v==default
  if k=='annex12WebHeadAuthorityFailureMask':
   if v&~ANNEX12_HEAD_PROGRESS_BITS:return False
   continue
  if k=='exportFilenameParentKind'and(gui.get('exportDialogMatched')is True or gui.get('roundtripImportDialogMatched')is True)and v in EXPORT_DIALOG_EDITOR_KINDS:continue
  flagged='mismatch'in low or 'messageid'in low or 'FailureMask'in k or 'Cue'in k
  later=k.startswith(('roundtripReexport','roundtripXml','declaration'))or 'Reexport'in k or k in COMPARISON_FIELDS
  output=(FIELDS[k]['kind']=='hex'and k not in KHBS_TIMEOUT_HASHES)or(k.endswith(('Bytes','FileExists','FileCount','XmlCount'))and k!='amendmentPriorFileBytes')
  if (flagged or later or output or(active is not None and GTGT_KHBS_MODE not in active))and not unchanged:return False
 # Export flags: command, selector, button and dialog, each requiring the previous one; the KHBS export command is the
 # only command that sets them in this mode, after its schema pin was verified.
 flags=[gui.get(k,False)for k in PRE_FILE_EXPORT]
 if any(type(x)is not bool for x in flags)or any(flags[i]and not flags[i-1]for i in range(1,len(flags))):return False
 if flags[0]!=gui.get('khbsExportInvoked')or(flags[0]and any(gui.get(k)is not True for k in PRE_FILE_EXPORT_PINS+('khbsExportSchemaPinnedVerified',))):return False
 # A saved prior must have passed its checks; without one nothing about it may be recorded.
 if gui.get('amendmentPriorFileSha256'):
  if any(gui.get(k)is not True for k in KHBS_PRIOR_CHECKS)or type(gui.get('amendmentPriorFileBytes'))is not int or gui['amendmentPriorFileBytes']<1:return False
 elif gui.get('amendmentPriorFileBytes')!=0:return False
 return True
def _khbs_family(steps,records,r,mode,permit,login):
 own,not_staged=KHBS_FAMILY[mode]
 if not _supplier_boundary(r,(mode,))or type(permit)is not dict or set(permit)!=PERMIT_KEYS:return None
 if not _no_retained_evidence(steps,own,'success'):return None
 published=[x for x in records if x.get('format')in PUBLICATION_FORMATS]
 if published!=[not_staged]or set(published[0])!=set(not_staged):return None
 if any(k not in r or r[k]is not None for k in ('privateGtgtExportEvidence','privateWebNativeOutputEvidence'))or r.get('nativeDialogCueCounts')!={}:return None
 reason=r.get('blockedReason')
 if any(reason==x for _,x in ORACLES):
  return 'gui-pre-export-timeout'if _exact(permit,PERMIT_UNUSED)and _oracle_helper_timeout(r)else None
 if reason=='STARTUP_WINDOW_NOT_OBSERVED':return 'startup-window-not-observed'if _startup_window_not_observed(r,mode,permit)else None
 if reason=='SYNTHETIC_LOGIN_NOT_READY':return 'synthetic-login-not-ready'if _login_not_ready(r,mode,permit)else None
 if reason=='SYNTHETIC_LOGIN_NOT_VERIFIED':
  # Run 47130392837 (01NTNN-NCCNN-khbs-part1-M10-2026): login hidden, the next owned window was seen but never became the
  # recognised profile in the 60 s post-login wait; no permit, no GUI result, nothing staged.
  if type(login)is not dict or not _exact(login,LOGIN_NO_PROFILE)or r.get('guiReferenceAutomation')is not None or not _exact(permit,PERMIT_UNUSED):return None
  if login.get('referenceAutomationStageAtLoginFailure',LOGIN_FAILURE_STAGES[0])not in LOGIN_FAILURE_STAGES:return None
  return 'synthetic-profile-startup-not-observed'
 if reason=='GUI_REFERENCE_AUTOMATION_NOT_VERIFIED'and mode==GTGT_KHBS_MODE:
  if not _exact(permit,PERMIT_ISSUED)or type(login)is not dict or not _exact(login,LOGIN_PROFILE)or r.get('taxDataUsed')is not False:return None
  return 'gtgt-khbs-helper-limit-timeout'if _khbs_helper_limit_timeout(r.get('guiReferenceAutomation'))else None
 return None
# ---- source-download-connect ----
# Run 47131172334 (03NTNN-khbs-add-row-M09-2026): the pinned supplier download failed to connect (category 'connect',
# not retryable inside the job, e.g. ConnectFailure or ConnectionRefused), its partial file was removed, and the probe
# stopped with SOURCE_DOWNLOAD_CONNECT before installing or launching anything: no supplier process, reference host,
# oracle, login, permit or GUI; every retain step was skipped and no publication record exists.
SOURCE_NOT_LAUNCHED={'status':'not-launched','cleanupVerified':True,'supplierStopped':False,'rootStopped':False,'jobEmpty':False}
PERMIT_NOT_REACHED={'uniquePathVerified':False,'initiallyAbsent':False,'authorizationAttempted':False,'absentAfterCleanup':False}
def _download_ok(d,last):
 if type(d)is not dict or d.get('format')!='htkk-pinned-download-status-v1'or type(d.get('attempts'))is not list:return False
 if not last:return d.get('status')=='verified'and d.get('hashVerified')is True and d.get('failureCategory')=='none'
 n=d.get('attemptCount');limit=d.get('maximumAttempts')
 if type(n)is not int or type(limit)is not int or not 1<=n<=limit or len(d['attempts'])!=n:return False
 if any(type(a)is not dict or a.get('category')!='connect'or a.get('httpStatus')is not None for a in d['attempts']):return False
 return _exact(d,{'status':'failed','failureCategory':'connect','hashVerified':False,'partialFileRemoved':True})and d.get('httpStatus')is None
def _source_download_connect(steps,records,r,failed):
 if failed!={PROBE}or r.get('stage')!='blocked'or r.get('guiReferenceAutomationMode')not in REGISTRY['modes']:return False
 names=[s.get('name')for s in steps]
 if names.count(PROBE)!=1:return False
 for s in steps[names.index(PROBE)+1:]:
  if s.get('name')==CASE_STATUS:ok=s.get('conclusion')in ('success','skipped')
  elif str(s.get('name')).startswith('Post ')or s.get('name')=='Complete job':ok=s.get('conclusion')=='success'
  else:ok=s.get('conclusion')=='skipped'
  if not ok:return False
 if any(s.get('conclusion')not in ('success','skipped')for s in steps[:names.index(PROBE)]):return False
 if any(x.get('format')in PUBLICATION_FORMATS for x in records):return False
 if type(r.get('supplierProcessBoundary'))is not dict or not _exact(r['supplierProcessBoundary'],SOURCE_NOT_LAUNCHED):return False
 if type(r.get('guiAutomationPermitBoundary'))is not dict or not _exact(r['guiAutomationPermitBoundary'],PERMIT_NOT_REACHED):return False
 downloads=r.get('sourceDownloads')
 if type(downloads)is not list or not downloads or not all(_download_ok(d,i==len(downloads)-1)for i,d in enumerate(downloads)):return False
 absent=('referenceHostResult','referenceHostPreparation','syntheticLogin','guiReferenceAutomation','privateGtgtExportEvidence','privateWebNativeOutputEvidence','installExitCode')+tuple(k for k,_ in ORACLES)
 if any(k not in r or r[k]is not None for k in absent):return False
 return _exact(r,{'blockedReason':'SOURCE_DOWNLOAD_CONNECT','processStarted':False,'sourceHashesVerified':False,'taxDataUsed':False,'runtimeRoundTrip':False,'nativeHelperJobsStopped':True,'nativeDialogCueCounts':{}})
def _failure_callback_done(jobs,ready,collected):
 # The run's failure is on record: the Linux report_failure job posted it, or that job was skipped by design:
 # a collected case has no per-case status (the workflow never runs report_failure for it; the collector records
 # the run), and a direct case is skipped only when the readiness job's own case-status step already posted this
 # run's failure (failure_reported), so that step must have succeeded after the probe step failed. Any other skip,
 # a failed or cancelled callback, or an extra job never qualifies.
 callbacks=[j for j in jobs.get('jobs',[])if j.get('name')=='report_failure']
 if len(jobs.get('jobs',[]))!=2 or len(callbacks)!=1:return False
 if callbacks[0].get('conclusion')=='success':return True
 if callbacks[0].get('conclusion')!='skipped':return False
 if collected:return True
 steps=ready.get('steps',[]);reported=[s for s in steps if s.get('name')==CASE_STATUS]
 return len(reported)==1 and reported[0].get('conclusion')=='success'and any(s.get('name')==PROBE and s.get('conclusion')=='failure'for s in steps)
def classify(jobs,records,version=None,collected=False):
 # version: the oracle of the retried run (default 5.8.1); its supplier report must carry exactly that version.
 # collected: the run is a collected (candidate) case, whose report_failure job never runs.
 version=oracle.DEFAULT if version is None else version
 ready=[j for j in jobs.get('jobs',[])if j.get('name')=='readiness']
 if len(ready)!=1 or ready[0].get('conclusion')!='failure':return None
 if not _failure_callback_done(jobs,ready[0],collected):return None
 steps=ready[0].get('steps',[]);failed={s.get('name')for s in steps if s.get('conclusion')=='failure'}
 if failed&set(SELFTEST_STEPS):
  return 'windows-selftest-fixture-failed'if _selftest_fixture_failed(ready[0],records)else None
 if failed=={FRAMEWORK} and any(s.get('name')==PROBE and s.get('conclusion')=='skipped'for s in steps):
  bounds=[r for r in records if r.get('format')=='htkk-framework-uia-boundary-v1']
  if len(bounds)==1 and _exact(bounds[0],{'status':'process-timeout','timedOut':True,'processStopped':True,'exitCode':None}):
   # The Framework readiness child runs before HTKK, web input or any tax data exists.
   if _exact(bounds[0],{'phase':'complete'}):return 'framework-uia-exit-timeout'
   if bounds[0].get('phase')in FRAMEWORK_RUNNING_PHASES and type(bounds[0].get('phase'))is str:return 'framework-uia-process-timeout'
 suppliers=[r for r in records if r.get('version')==version and 'supplierProcessBoundary'in r]
 if len(suppliers)!=1:return None
 r=suppliers[0];login=r.get('syntheticLogin',{});permit=r.get('guiAutomationPermitBoundary',{})
 if r.get('blockedReason')=='SOURCE_DOWNLOAD_CONNECT':
  return 'source-download-connect'if _source_download_connect(steps,records,r,failed)else None
 if failed=={PROBE} and r.get('guiReferenceAutomationMode')in KHBS_FAMILY:
  return _khbs_family(steps,records,r,r['guiReferenceAutomationMode'],permit,login)
 if failed=={PROBE} and r.get('guiReferenceAutomationMode')==DECLARATION_MODE:
  if type(permit)is not dict or set(permit)!=PERMIT_KEYS or not _supplier_boundary(r,(DECLARATION_MODE,)):return None
  if not any(s.get('name')==DECLARATION_RETAIN and s.get('conclusion')=='success'for s in steps):return None
  declared=[x for x in records if x.get('format')==DECLARATION_NOT_STAGED['format']]
  if len(declared)!=1 or not _exact(declared[0],DECLARATION_NOT_STAGED) or set(declared[0])!=set(DECLARATION_NOT_STAGED):return None
  if r.get('blockedReason')=='STARTUP_WINDOW_NOT_OBSERVED':
   if not _no_retained_evidence(steps,DECLARATION_RETAIN,'success')or any(x.get('format')=='htkk-web-native-output-publication-status-v1'for x in records):return None
   return 'startup-window-not-observed'if _startup_window_not_observed(r,DECLARATION_MODE,permit)else None
  if r.get('blockedReason')=='SYNTHETIC_LOGIN_NOT_READY':
   if not _no_retained_evidence(steps,DECLARATION_RETAIN,'success')or any(x.get('format')=='htkk-web-native-output-publication-status-v1'for x in records):return None
   return 'synthetic-login-not-ready'if _login_not_ready(r,DECLARATION_MODE,permit)else None
  if r.get('blockedReason')!='SYNTHETIC_LOGIN_NOT_VERIFIED':
   if not _no_retained_evidence(steps,DECLARATION_RETAIN,'success')or any(x.get('format')=='htkk-web-native-output-publication-status-v1'for x in records):return None
   if _declaration_profile_close(r,permit,login):return 'synthetic-profile-close-not-observed'
   return 'gui-pre-export-timeout'if _gui_pre_export_branch(r,DECLARATION_MODE,permit,login if type(login)is dict else None)else None
  # Declaration startup flake: HTKK never reached its main window (original-starting), the
  # synthetic login saw no profile window, no permit was issued, nothing was staged.
  if type(login)is not dict:return None
  if r.get('blockedReason')!='SYNTHETIC_LOGIN_NOT_VERIFIED' or r.get('guiReferenceAutomation')is not None:return None
  if not _exact(permit,{'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':False,'absentAfterCleanup':True}):return None
  if not _exact(login,dict(LOGIN,status='next-window-not-yet-identified',profileWindowObserved=False)):return None
  return 'synthetic-profile-startup-not-observed'
 if failed!={PROBE,RETAIN}:return None
 if type(permit)is not dict or set(permit)!=PERMIT_KEYS or not _supplier_boundary(r):return None
 if any(r.get('blockedReason')==reason for _,reason in ORACLES):
  retained=[x for x in records if x.get('format')=='htkk-web-native-output-publication-status-v1']
  if retained!=[{'format':'htkk-web-native-output-publication-status-v1','status':'rejected','code':'FILES'}]or not _no_retained_evidence(steps,RETAIN,'failure')or _declaration_status(records):return None
  return 'gui-pre-export-timeout'if _gui_pre_export_branch(r,'gtgt-web-import-inspect',permit,None)else None
 if r.get('blockedReason')=='STARTUP_WINDOW_NOT_OBSERVED':
  retained=[x for x in records if x.get('format')=='htkk-web-native-output-publication-status-v1']
  if retained!=[{'format':'htkk-web-native-output-publication-status-v1','status':'rejected','code':'FILES'}]or not _no_retained_evidence(steps,RETAIN,'failure')or _declaration_status(records):return None
  return 'startup-window-not-observed'if _startup_window_not_observed(r,'gtgt-web-import-inspect',permit)else None
 if r.get('blockedReason')=='SYNTHETIC_LOGIN_NOT_READY':
  retained=[x for x in records if x.get('format')=='htkk-web-native-output-publication-status-v1']
  if retained!=[{'format':'htkk-web-native-output-publication-status-v1','status':'rejected','code':'FILES'}]or not _no_retained_evidence(steps,RETAIN,'failure')or _declaration_status(records):return None
  return 'synthetic-login-not-ready'if _login_not_ready(r,'gtgt-web-import-inspect',permit)else None
 if type(login)is not dict:return None
 if r.get('blockedReason')=='SYNTHETIC_LOGIN_NOT_VERIFIED':
  if not _exact(permit,{'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':False,'absentAfterCleanup':True}):return None
  if r.get('guiReferenceAutomation')is not None:return None
  if not _exact(login,dict(LOGIN,status='next-window-not-yet-identified',profileWindowObserved=False)):return None
  return 'synthetic-profile-startup-not-observed'
 if r.get('blockedReason')=='GUI_REFERENCE_AUTOMATION_NOT_VERIFIED':
  # The permit was issued (only the synthetic profile may be saved); it is still on disk
  # when checked before owned-file deletion, so absentAfterCleanup is false by design.
  if not _exact(permit,{'uniquePathVerified':True,'initiallyAbsent':True,'authorizationAttempted':True,'absentAfterCleanup':False}):return None
  if not _exact(login,dict(LOGIN,status='synthetic-profile-window-observed',profileWindowObserved=True,newIdClicked=True,nextOwnedWindowObserved=True,profileMainCaptionMatched=True,profileSaveCloseMatched=True)):return None
  retained=[x for x in records if x.get('format')=='htkk-web-native-output-publication-status-v1']
  if retained!=[{'format':'htkk-web-native-output-publication-status-v1','status':'rejected','code':'FILES'}]:return None
  gui=r.get('guiReferenceAutomation')
  if _profile_close_not_observed(gui):return 'synthetic-profile-close-not-observed'
  # No native dialog cue and no retained private export/output evidence may exist.
  if any(k not in r or r[k]is not None for k in ('privateGtgtExportEvidence','privateWebNativeOutputEvidence'))or r.get('nativeDialogCueCounts')!={}:return None
  if _export_selector_not_observed(gui):return 'gtgt-export-selector-not-observed'
  if _no_retained_evidence(steps,RETAIN,'failure')and not _declaration_status(records)and _gui_pre_export_branch(r,'gtgt-web-import-inspect',permit,login):return 'gui-pre-export-timeout'
  if _no_retained_evidence(steps,RETAIN,'failure')and not _declaration_status(records)and _pre_export_report(r,'gtgt-web-import-inspect')and _reexport_dialog_timeout(r.get('guiReferenceAutomation')):return 'gtgt-reexport-dialog-timeout'
  return None
 return None

def recover(status,case,source,builder,input_commit,get,records,send,actions_token,status_token,retried,report=True):
 # report=False: a collected case (collect-native-outputs.py) has no per-case commit status; the collector records
 # the retry in its cohort index instead, so no status token is needed or used.
 if not actions_token or (report and not status_token):return False
 if status.get('state')not in ('failure','error')or not CONTEXT.fullmatch(case):return False
 if not re.fullmatch('[a-f0-9]{40}',source)or not re.fullmatch('[a-f0-9]{40}',builder)or not re.fullmatch('[a-f0-9]{40}',input_commit):return False
 # A null description or target URL (GitHub's JSON for an unset field) never matches.
 if not isinstance(status.get('description'),str)or 'input:'+input_commit not in status['description']:return False
 if not isinstance(status.get('target_url'),str):return False
 match=re.fullmatch(r'https://github\.com/congminh1254/htkk_builder/actions/runs/([1-9][0-9]*)',status['target_url'])
 if not match:return False
 rid=match[1];run=get(BUILDER,'actions/runs/'+rid)
 if run.get('id')!=int(rid)or run.get('repository',{}).get('full_name')!=BUILDER or run.get('path')!='.github/workflows/probe-htkk-windows.yml'or run.get('event')!='workflow_dispatch'or run.get('head_branch')!='main'or run.get('head_sha')!=builder:return False
 if type(run.get('run_attempt'))is not int or run['run_attempt']not in (1,2):return False
 # A failure callback can precede final job cleanup; wait for complete evidence.
 if run.get('status')in ('queued','pending','in_progress','waiting','requested'):return True
 if run.get('status')=='completed'and run.get('conclusion')=='success':return True
 if rid in retried:
  return run.get('run_attempt')in (1,2)and (run.get('run_attempt')==1 or run.get('status')!='completed'or run.get('conclusion')=='success')
 if run.get('run_attempt')!=1 or run.get('status')!='completed'or run.get('conclusion')!='failure':return False
 jobs=get(BUILDER,'actions/runs/'+rid+'/attempts/1/jobs?per_page=100')
 if jobs.get('total_count')!=len(jobs.get('jobs',[])):return False
 ready=[j for j in jobs.get('jobs',[])if j.get('name')=='readiness']
 # Only a failed readiness job can be classified (classify); a cancelled or skipped one has no log to fetch.
 if len(ready)!=1 or ready[0].get('conclusion')!='failure':return False
 # The context suffix names the run's oracle (CONTEXT admits only reviewed suffixes).
 version=next((v for v in oracle.VERSIONS if v!=oracle.DEFAULT and case.endswith(oracle.status_context('',v))),oracle.DEFAULT)
 reason=classify(jobs,records(get(BUILDER,'actions/jobs/'+str(ready[0]['id'])+'/logs')),version,collected=not report)
 if reason is None:return False
 send('https://api.github.com/repos/'+BUILDER+'/actions/runs/'+rid+'/rerun-failed-jobs',actions_token,{})
 retried.add(rid) # Prevent duplicate POSTs during eventual-consistency delays.
 if report:send('https://api.github.com/repos/'+SOURCE+'/statuses/'+source,status_token,{'state':'pending','context':case,'target_url':status['target_url'],'description':'One classified pre-tax retry input:'+input_commit})
 print('One classified pre-tax retry queued ('+reason+'); whole evidence verification remains required.',flush=True)
 return True
