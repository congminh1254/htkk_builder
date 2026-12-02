# Strictly reconstructs a bounded allowlisted result; never exposes raw own/original output.
function Get-HtkkSafeGuiReferenceResult {
 [CmdletBinding()]
 param([Parameter(Mandatory=$true)][string]$ResultPath,[ValidateSet('inspect','profile-save','gtgt-inspect','gtgt-sheet-inspect','gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect','gtgt-annex12-inspect','gtgt-annex12-row-inspect','gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-export-inspect','gtgt-roundtrip-inspect','gtgt-web-import-inspect','declaration-web-import-inspect','declaration-amendment-khbs-inspect')][string]$ExpectedMode)
 $invalid=[ordered]@{status='unavailable';mode=$ExpectedMode;stage='result-unavailable';runtimeRoundTrip=$false}
 try {
  if(-not(Test-Path -LiteralPath $ResultPath -PathType Leaf)){return $invalid}
  $file=Get-Item -LiteralPath $ResultPath
  if($file.Attributes -band [IO.FileAttributes]::ReparsePoint -or $file.Length -gt 16384 -or $file.Length -lt 2){$invalid.status='invalid';$invalid.stage='result-invalid';return $invalid}
  $value=Get-Content -LiteralPath $ResultPath -Raw -Encoding UTF8 | ConvertFrom-Json -AsHashtable
  $keys=@('annex12NumericTextSnapshots','annex12NumericTypeSnapshots','annex12NumericDoubleBits','annex12NumericActionCount','annex12NumericCaseCount','annex12NumericSnapshots','amendmentOpenLoadedSheets','amendmentOpenCloseInvoked','amendmentOpenPriorClosed','amendmentOpenDefaultsMatched','amendmentOpenConfirmInvoked','amendmentOpenPeriodMatched','amendmentOpenSourcesMatched','amendmentOpenKhbsSheetsObserved','amendmentOpenPriorUnchanged','amendmentOpenKhbsRows','amendmentOpenKhbsColumns','amendmentOpenExplanationRows','amendmentOpenExplanationColumns','annex12ExportMainZeroMatched','annex12ExportShapeMatched','annex12ExportSchemaVerified','annex12NonzeroEditsMatched','annex12NonzeroSecondShapeMatched','annex12NonzeroSecondSchemaVerified','annex12NonzeroExportCount','annex12NonzeroSecondExportBytes','annex12NonzeroSecondExportSha256','annex12WebImportSheetMatched','annex12WebBaselineSchemaVerified','annex12WebReexportSchemaVerified','annex12WebImportGroupCount','annex12WebImportRowCount','annex12WebImportDisplayEmptyMask','annex12WebHeadAuthorityRestored','annex12WebHeadAuthorityRepairCount','annex12WebHeadAuthorityFailureMask','annex12WebHeadAuthorityComboMask','annex12WebHeadAuthorityListMask','annex10ImportSheetObserved','annex10ImportSheetActive','annex10ImportPurchaseRows','annex10ImportSaleRows','annex10NegativeDisplayMask','annex16HeadOfficeRepairCount','annex16HeadOfficeFailureMask','annex12InputReadOnlyIdentityMatched','annex12InputIdentityMatched','annex12InputTypesMatched','annex12InputGeographyMatched','annex12InputTaxAuthoritiesMatched','annex12InputPercentagesMatched','annex12InputZeroTaxMatched','annex12InputActionCount','amendmentPriorSaveInvoked','amendmentPriorSaveSuccessAcknowledged','amendmentPriorDirtyCleared','amendmentPriorFileFresh','amendmentPriorFileScopeMatched','amendmentPriorXmlParsed','amendmentPriorMoneyZero','amendmentPriorSavedMoneyZero','amendmentLifecycleVerified','amendmentPriorFileBytes','amendmentPriorFileSha256','amendmentPriorSavedMoneyCount','format','mode','stage','failureCategory','editorKind','runtime','sourcePinsVerified','visibleForms','spreadCount','sheetRows','sheetColumns','mstBoxesMatched','initialRequiredTextBlank','editingApiAvailable','performedInputCount','originalSaveInvoked','savedHeaderExists','savedHeaderChecksMatched','savedHeaderCheckedFieldCount','saveDialogKind','savedHeaderMismatchMask','profileClosed','mainMenuObserved','d1MenuClicked','gtgtPeriodObserved','menuRowCount','menuClickCount','periodControlCount','periodControls','periodYearMonthMatched','periodFirstDeclarationMatched','periodActivityMatched','periodGeographyMatched','periodNoAnnexMatched','periodConfirmInvoked','gtgtWorkbookPinsVerified','gtgtMenuVersionMatched','gtgtPeriodModelMatched','gtgtSheetObserved','gtgtSheetNameMatched','gtgtDimensionsMatched','gtgtIdentityMatched','gtgtCt21Ready','gtgtCt21CaseMatched','gtgtCt21ConfirmationMatched','gtgtCt21LocksMatched','gtgtCt21BeforeExportMatched','gtgtCt21AfterImportMatched','gtgtCt21UncheckMatched','gtgtSignatureReady','gtgtMonetaryZero','periodAnnex12Matched','annex12SourcePinsMatched','annex12SheetObserved','annex12StructureMatched','annex12GroupMetadataMatched','annex12SttMatched','annex12LocksMatched','annex12SelectionActionCount','annex12SheetRows','annex12SheetColumns','annex12NumericCount','annex12NumericEmptyMask','annex12NumericNonzeroMask','annex12GroupCount','annex12FirstGroupId','annex12FirstGroupRows','annex12RowTabClickInvoked','annex12F5Visible','annex12F5Invoked','annex12RowBeforeMatched','annex12RowAfterMatched','annex12RowSttMatched','annex12RowLocksMatched','annex12RowBeforeRows','annex12RowAfterRows','annex12RowBeforeGroupRows','annex12RowAfterGroupRows','annex12RowAfterGroupId','annex12RowInsertActionCount','annexSelectedCount','gtgtSheetRows','gtgtSheetColumns','gtgtSheetCount','gtgtEmptyMonetaryCount','exportCommandInvoked','exportSelectorMatched','exportButtonInvoked','exportDialogMatched','exportDestinationFresh','exportDialogSubmitted','exportFileExists','exportXmlRootMatched','exportSyntheticIdentityMatched','exportSuccessAcknowledged','exportSchemaPinnedVerified','exportFilenameKeyboardCommitted','exportFilenameParentKind','exportOriginalPathMatched','exportOriginalPathKind','exportScopedFileCount','exportScopedXmlCount','exportBytes','exportSha256','exportRejectedMessageId','importRejectedMessageId','roundtripImportCommandInvoked','roundtripImportDialogMatched','roundtripImportKeyboardCommitted','roundtripImportDialogSubmitted','roundtripImportPathMatched','roundtripImportSheetMatched','roundtripImportSucceeded','roundtripReexportCommandInvoked','roundtripReexportSucceeded','roundtripXmlExactMatched','roundtripImportCheckedMoneyCount','roundtripReexportBytes','roundtripReexportSha256','gtgtCt42BeforeExportObserved','gtgtCt42LockedBeforeExport','gtgtCt42AfterImportObserved','gtgtCt42LockedAfterImport','gtgtAutoCalculationReady','gtgtBusinessInstanceMatched','gtgtCaseMoneyMatched','gtgtCt42Locked','webTaxValuesMatched','webCreationDateMatchedNativeBaseline','webServiceIdentityMatched','webInputVerified','webImportInputSha256','webSourceSha','webTaxLeafCount','webCaseId','webCaseEditCount','gtgtCaseMoneyCount','gtgtCaseMismatchMask','gtgtCaseNonzeroMask','declarationMenuClicked','declarationPeriodObserved','declarationPeriodMatched','declarationAnnexMatched','declarationSheetObserved','declarationIdentityMatched','declarationSourcePinsMatched','declarationImportSheetMatched','declarationSchemaValid','declarationServiceIdentityMatched','declarationCreationDateValid','declarationTreeMatched','declarationPeriodRefusalTextMatched','declarationPeriodRejectedMessageId','declarationPeriodInfoMessageId','declarationAnnexSelectedCount','declarationSheetCount','declarationCellCheckCount','declarationCellMismatchMask','declarationCellLockedMask','declarationCellZeroMask','declarationXmlCheckCount','declarationXmlMismatchMask','declarationTreeMismatchMask','declarationTreeLeafCount','declarationInvalidSheetMask','declarationInvalidCellCount','declarationInvalidCell1','declarationInvalidCell2','declarationInvalidCell3','declarationInvalidCell4','declarationEntryMethodPinsMatched','declarationEntryCatalogueMatched','declarationEntryChoiceMatched','declarationEntryLocksMatched','declarationEntryRowsMatched','declarationEntryValuesMatched','declarationEntrySignerMatched','declarationEntrySigningDateLocked','declarationEntrySheetMatched','declarationEntryPlannedCount','declarationEntryActionCount','declarationEntryFailureCode','declarationEntryMethodPinMask','declarationEntryLockBeforeMask','declarationEntryLockAfterMask','declarationEntryLockFinalMask','declarationEntryRowsBefore','declarationEntryRowsAfter','declarationEntryRowInsertCount','declarationEntryMismatchMask','declarationEntryLockedMask','declarationEntryCellTypeMismatchMask','declarationEntryCombo1Mask','declarationEntryCombo2Mask','declarationEntryDateTextMask','declarationTickMethodPinsMatched','declarationTickEditsMatched','declarationTickTicksMatched','declarationTickReadbackMatched','declarationTickPlannedCount','declarationTickActionCount','declarationTickFailureCode','declarationTickMethodPinMask','declarationTickMismatchMask','declarationTickReadbackMask','declarationTickComboMask','declarationTickComboListCount','declarationTickComboOpenMask','declarationTickEntryMask','declarationTickEntryStartOffset','declarationTickEntryKeyOffset','declarationTickLockShape','declarationTickRefreshMask','declarationTickRefreshRowOffset','declarationTickGuardMask','declarationTickListSelectMask','declarationTreeAttributeMask','declarationTreeTextMismatchCount','declarationTreeFirstMismatchOrdinal','declarationTreeFirstMismatchKind','declarationTreeMismatch1','declarationTreeMismatch2','declarationTreeMismatch3','declarationTreeMismatch4','declarationTreeFirstTextShape','declarationUiWaitMask','declarationUiWaitSeconds','declarationUiForegroundKind','declarationUiVisibleForms','declarationUiStallSeconds','declarationAnnexListMask','declarationAnnexListRows','declarationAnnexListTickedBefore','declarationAnnexListLockedBefore','declarationAnnexListTickedAfter','declarationAnnexListActions','declarationPeriodShapeMask','declarationPeriodGeographyMask','controlKinds','realTaxpayerDataUsed','runtimeRoundTrip','webSigningDateEdited','webSigningDateReady','webSigningDateLocked','webSigningDateCellKind','annex12LifecycleMatched','annex12LifecycleActionCount','annex12LifecycleEditCount','annex12LifecycleObservedMask','khbsDateTyped','khbsPeriodMatched','khbsImportInvoked','khbsImportSucceeded','khbsImportPathMatched','khbsSummaryInvoked','khbsSummaryAcknowledged','khbsExportInvoked','khbsExportSchemaPinnedVerified','khbsExportSucceeded','khbsIdentityMatched','khbsCreationDateValid','khbsTreeMatched','khbsOriginalMoneyMatched','khbsSavedMoneyMatched','khbsDirtyAfterSave','khbsDiscardPromptAnswered','khbsPriorImportSucceeded','khbsPriorSummaryAcknowledged','khbsPriorSaveAcknowledged','khbsPriorFileSaved','khbsRound2Opened','khbsImportMessageId','khbsSummaryMessageId','khbsExportMessageId','khbsLeafCount','khbsMismatchMask','khbsFirstDifferenceOrdinal','khbsExportBytes','khbsOpenMainState','khbsPostSaveWaitMask','khbsRound','khbsPriorSaveMessageId','khbsExportSha256','declarationKhbsPromptAnswered','declarationKhbsRound','declarationKhbsStepMask','declarationKhbsMessageId','declarationKhbsEntryShape','declarationKhbsEntryLengths','declarationAnnex12ImportPathMask','declarationAnnex12TableShape','declarationAnnex12HeaderMask','declarationAnnex12CellZeroMask','declarationAnnex12TotalMask','declarationKhbsAnnexStateMask')
  if($value -isnot [Collections.IDictionary] -or $value.Count -ne $keys.Count){throw 'invalid'}
  foreach($key in $keys){if(@($value.Keys) -cnotcontains $key){throw 'invalid'}}
  $stages=@('gtgt-export-filename-focus-waiting','gtgt-export-filename-focus-timeout','gtgt-export-filename-keyboard-focused','gtgt-export-filename-keyboard-selected','gtgt-export-filename-keyboard-typed','gtgt-import-filename-focus-waiting','gtgt-import-filename-focus-timeout','gtgt-import-filename-keyboard-focused','gtgt-import-filename-keyboard-selected','gtgt-import-filename-keyboard-typed','gtgt-annex12-numeric-format-checking','gtgt-annex12-numeric-editor-ready','gtgt-annex12-numeric-committed','gtgt-annex12-numeric-value-mismatch','gtgt-annex12-numeric-editing','gtgt-annex12-numeric-observing','gtgt-annex12-numeric-inspected','gtgt-amendment-open-owner-waiting','gtgt-amendment-open-grid-waiting','gtgt-amendment-open-ready-waiting','gtgt-amendment-open-workbook-waiting','gtgt-amendment-open-main-waiting','gtgt-amendment-prior-close-waiting','gtgt-amendment-defaults-selecting','gtgt-amendment-open-confirm-invoking','gtgt-amendment-open-inspected','gtgt-amendment-open-khbs-observing','gtgt-amendment-open-sheet-waiting','gtgt-amendment-prior-close-invoking','gtgt-amendment-prior-closed','gtgt-annex12-export-main-checked','gtgt-annex12-export-validating','gtgt-annex12-export-inspected','gtgt-annex12-nonzero-editing','gtgt-annex12-nonzero-reexport-invoking','gtgt-annex12-export-nonzero-inspected','gtgt-annex12-web-import-checking','gtgt-annex12-web-schema-validating','gtgt-amendment-save-modal-observed','gtgt-amendment-save-modal-content-checking','gtgt-amendment-save-modal-button-checking','gtgt-amendment-save-modal-matched','gtgt-amendment-prior-file-enumerating','gtgt-amendment-prior-file-missing','gtgt-amendment-prior-file-not-unique','gtgt-amendment-prior-file-size-checking','gtgt-amendment-prior-file-parsing','gtgt-amendment-prior-money-checking','gtgt-annex12-input-editing','gtgt-annex12-input-inspected','gtgt-annex12-tab-clicking','gtgt-annex12-f5-invoking','gtgt-annex12-row-inspected','not-started','gtgt-annex12-inspected','gtgt-annex12-sheet-metadata','gtgt-annex12-table-metadata','gtgt-annex12-row-metadata','source-or-runtime-not-matched','fixture-preexists','waiting-for-profile','initialization-unavailable','profile-wait-timeout','profile-controls-not-yet-unique','profile-dimensions-unmatched','fresh-synthetic-profile-not-established','profile-inspected','editing-api-unavailable','profile-province-code-unmatched','profile-ward-code-unmatched','profile-taxhead-code-unmatched','profile-taxlocal-code-unmatched','waiting-for-profile-save-permit','edit-name','edit-province','edit-ward','edit-address','edit-signer','edit-tax-authority-head','edit-tax-authority-local','original-save-invoking','success-modal-acknowledged','original-profile-saved-verified','original-profile-save-not-verified','profile-close-invoking','waiting-profile-close-ready','waiting-profile-close','gtgt-profile-owner-not-matched','waiting-main-menu','gtgt-profile-preconditions-not-matched','gtgt-menu-spread-not-yet-unique','gtgt-menu-id-not-unique','gtgt-menu-target-hidden','gtgt-menu-click-101','gtgt-menu-click-101_1','gtgt-menu-click-D1','waiting-gtgt-period','gtgt-period-inspected','gtgt-period-configuring','gtgt-period-province-selecting','gtgt-period-ward-selecting','gtgt-period-taxhead-selecting','gtgt-period-taxlocal-selecting','gtgt-period-activity-selecting','gtgt-period-inputs-not-matched','gtgt-period-confirm-invoking','waiting-gtgt-sheet','gtgt-sheet-inspected','gtgt-original-declaration-save-invoking','gtgt-original-declaration-save-success','gtgt-original-declaration-saved-inspected','gtgt-sheet-contract-not-matched','gtgt-export-command-invoking','gtgt-export-original-message-rejected','gtgt-export-file-dialog-waiting','gtgt-export-original-writing','gtgt-export-filename-keyboard-editing','gtgt-export-success-file-checking','gtgt-export-inspected','gtgt-import-ready-waiting','gtgt-import-file-dialog-waiting','gtgt-import-filename-keyboard-editing','gtgt-import-original-reading','gtgt-import-original-message-rejected','gtgt-import-success-sheet-checking','gtgt-reexport-ready-waiting','gtgt-reexport-command-invoking','gtgt-roundtrip-inspected','gtgt-web-input-checking','gtgt-web-import-ready-waiting','gtgt-web-import-inspected','gtgt-case-editing','gtgt-noactivity-checkbox-activating','gtgt-noactivity-confirming','gtgt-noactivity-checkbox-unchecking','gtgt-annex12-lifecycle-inspecting','declaration-profile-preconditions-not-matched','declaration-menu-waiting','declaration-menu-click','declaration-menu-id-not-unique','declaration-menu-target-hidden','declaration-period-waiting','declaration-period-configuring','declaration-period-annex-selecting','declaration-period-inputs-not-matched','declaration-period-annex-list-not-matched','declaration-period-confirm-invoking','declaration-sheet-waiting','declaration-period-original-message-rejected','declaration-period-refusal-not-observed','declaration-sheet-contract-not-matched','declaration-web-input-checking','declaration-import-ready-waiting','declaration-import-command-invoking','declaration-import-original-message-rejected','declaration-import-sheet-checking','declaration-import-sheet-not-matched','declaration-export-ready-waiting','declaration-export-command-invoking','declaration-export-file-dialog-waiting','declaration-export-original-message-rejected','declaration-export-validating','declaration-export-not-matched','declaration-web-import-inspected','declaration-entry-ready-waiting','declaration-entry-pins-checking','declaration-entry-choice-invoking','declaration-entry-rows-inserting','declaration-entry-editing','declaration-entry-sheet-checking','declaration-entry-not-matched','declaration-original-entry-exported','declaration-import-tick-ready-waiting','declaration-import-tick-pins-checking','declaration-import-tick-editing','declaration-import-tick-invoking','declaration-import-tick-readback-checking','declaration-import-tick-not-matched','declaration-import-tick-exported','gtgt-amendment-khbs-date-typing','gtgt-amendment-khbs-import-invoking','gtgt-amendment-khbs-import-waiting','gtgt-amendment-khbs-import-rejected','gtgt-amendment-khbs-summary-waiting','gtgt-amendment-khbs-summary-invoking','gtgt-amendment-khbs-summary-result-waiting','gtgt-amendment-khbs-summary-rejected','gtgt-amendment-khbs-export-waiting','gtgt-amendment-khbs-export-invoking','gtgt-amendment-khbs-export-rejected','gtgt-amendment-khbs-comparing','gtgt-amendment-khbs-not-matched','gtgt-amendment-khbs-post-save-waiting','gtgt-amendment-khbs-discard-prompt-waiting','gtgt-amendment-khbs-post-save-timeout','gtgt-amendment-khbs-prior-saving','gtgt-amendment-khbs-prior-save-rejected','gtgt-amendment-khbs-prior-closing','gtgt-amendment-khbs-round2-opening','gtgt-amendment-khbs-inspected','declaration-khbs-saving','declaration-khbs-closing','declaration-khbs-reopening','declaration-khbs-summary-waiting','declaration-khbs-step-rejected','declaration-khbs-timeout','declaration-khbs-inspected')
  # BEGIN GENERATED RESULT CONTRACT - do not edit
  if($value['annex12NumericTextSnapshots'] -isnot [string] -or $value['annex12NumericTextSnapshots'].Length -gt 4096){throw 'invalid'}
  if($value['annex12NumericTypeSnapshots'] -isnot [string] -or $value['annex12NumericTypeSnapshots'].Length -gt 4096){throw 'invalid'}
  if($value['annex12NumericDoubleBits'] -isnot [string] -or $value['annex12NumericDoubleBits'].Length -gt 4096){throw 'invalid'}
  if(($value['annex12NumericActionCount'] -isnot [int] -and $value['annex12NumericActionCount'] -isnot [long]) -or $value['annex12NumericActionCount'] -lt 0 -or $value['annex12NumericActionCount'] -gt 5){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-numeric-inspect','gtgt-annex12-export-nonzero')) -and $value['annex12NumericActionCount'] -cne 0){throw 'invalid'}
  if(($value['annex12NumericCaseCount'] -isnot [int] -and $value['annex12NumericCaseCount'] -isnot [long]) -or $value['annex12NumericCaseCount'] -lt 0 -or $value['annex12NumericCaseCount'] -gt 3){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-numeric-inspect')) -and $value['annex12NumericCaseCount'] -cne 0){throw 'invalid'}
  if($value['annex12NumericSnapshots'] -isnot [string] -or $value['annex12NumericSnapshots'].Length -gt 4096){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-numeric-inspect')) -and $value['annex12NumericSnapshots'] -cne ''){throw 'invalid'}
  if(($value['amendmentOpenLoadedSheets'] -isnot [int] -and $value['amendmentOpenLoadedSheets'] -isnot [long]) -or $value['amendmentOpenLoadedSheets'] -lt 0 -or $value['amendmentOpenLoadedSheets'] -gt 32){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenLoadedSheets'] -cne 0){throw 'invalid'}
  if($value['amendmentOpenCloseInvoked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenCloseInvoked'] -cne $false){throw 'invalid'}
  if($value['amendmentOpenPriorClosed'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenPriorClosed'] -cne $false){throw 'invalid'}
  if($value['amendmentOpenDefaultsMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenDefaultsMatched'] -cne $false){throw 'invalid'}
  if($value['amendmentOpenConfirmInvoked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenConfirmInvoked'] -cne $false){throw 'invalid'}
  if($value['amendmentOpenPeriodMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenPeriodMatched'] -cne $false){throw 'invalid'}
  if($value['amendmentOpenSourcesMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenSourcesMatched'] -cne $false){throw 'invalid'}
  if($value['amendmentOpenKhbsSheetsObserved'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenKhbsSheetsObserved'] -cne $false){throw 'invalid'}
  if($value['amendmentOpenPriorUnchanged'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenPriorUnchanged'] -cne $false){throw 'invalid'}
  if(($value['amendmentOpenKhbsRows'] -isnot [int] -and $value['amendmentOpenKhbsRows'] -isnot [long]) -or $value['amendmentOpenKhbsRows'] -lt 0 -or $value['amendmentOpenKhbsRows'] -gt 10000){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenKhbsRows'] -cne 0){throw 'invalid'}
  if(($value['amendmentOpenKhbsColumns'] -isnot [int] -and $value['amendmentOpenKhbsColumns'] -isnot [long]) -or $value['amendmentOpenKhbsColumns'] -lt 0 -or $value['amendmentOpenKhbsColumns'] -gt 512){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenKhbsColumns'] -cne 0){throw 'invalid'}
  if(($value['amendmentOpenExplanationRows'] -isnot [int] -and $value['amendmentOpenExplanationRows'] -isnot [long]) -or $value['amendmentOpenExplanationRows'] -lt 0 -or $value['amendmentOpenExplanationRows'] -gt 10000){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenExplanationRows'] -cne 0){throw 'invalid'}
  if(($value['amendmentOpenExplanationColumns'] -isnot [int] -and $value['amendmentOpenExplanationColumns'] -isnot [long]) -or $value['amendmentOpenExplanationColumns'] -lt 0 -or $value['amendmentOpenExplanationColumns'] -gt 512){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentOpenExplanationColumns'] -cne 0){throw 'invalid'}
  if($value['annex12ExportMainZeroMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12ExportMainZeroMatched'] -cne $false){throw 'invalid'}
  if($value['annex12ExportShapeMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero')) -and $value['annex12ExportShapeMatched'] -cne $false){throw 'invalid'}
  if($value['annex12ExportSchemaVerified'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero')) -and $value['annex12ExportSchemaVerified'] -cne $false){throw 'invalid'}
  if($value['annex12NonzeroEditsMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-nonzero')) -and $value['annex12NonzeroEditsMatched'] -cne $false){throw 'invalid'}
  if($value['annex12NonzeroSecondShapeMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-nonzero')) -and $value['annex12NonzeroSecondShapeMatched'] -cne $false){throw 'invalid'}
  if($value['annex12NonzeroSecondSchemaVerified'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-nonzero')) -and $value['annex12NonzeroSecondSchemaVerified'] -cne $false){throw 'invalid'}
  if(($value['annex12NonzeroExportCount'] -isnot [int] -and $value['annex12NonzeroExportCount'] -isnot [long]) -or $value['annex12NonzeroExportCount'] -lt 0 -or $value['annex12NonzeroExportCount'] -gt 2){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-nonzero')) -and $value['annex12NonzeroExportCount'] -cne 0){throw 'invalid'}
  if(($value['annex12NonzeroSecondExportBytes'] -isnot [int] -and $value['annex12NonzeroSecondExportBytes'] -isnot [long]) -or $value['annex12NonzeroSecondExportBytes'] -lt 0 -or $value['annex12NonzeroSecondExportBytes'] -gt 262144){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-nonzero')) -and $value['annex12NonzeroSecondExportBytes'] -cne 0){throw 'invalid'}
  if($value['annex12NonzeroSecondExportSha256'] -isnot [string] -or ($value['annex12NonzeroSecondExportSha256'] -cne '' -and $value['annex12NonzeroSecondExportSha256'] -cnotmatch '\A[0-9a-f]{64}\z')){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-export-nonzero')) -and $value['annex12NonzeroSecondExportSha256'] -cne ''){throw 'invalid'}
  if($value['annex12WebImportSheetMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebImportSheetMatched'] -cne $false){throw 'invalid'}
  if($value['annex12WebBaselineSchemaVerified'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex12WebBaselineSchemaVerified'] -cne $false){throw 'invalid'}
  if($value['annex12WebReexportSchemaVerified'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex12WebReexportSchemaVerified'] -cne $false){throw 'invalid'}
  if(($value['annex12WebImportGroupCount'] -isnot [int] -and $value['annex12WebImportGroupCount'] -isnot [long]) -or $value['annex12WebImportGroupCount'] -lt 0 -or $value['annex12WebImportGroupCount'] -gt 3){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebImportGroupCount'] -cne 0){throw 'invalid'}
  if(($value['annex12WebImportRowCount'] -isnot [int] -and $value['annex12WebImportRowCount'] -isnot [long]) -or $value['annex12WebImportRowCount'] -lt 0 -or $value['annex12WebImportRowCount'] -gt 10){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebImportRowCount'] -cne 0){throw 'invalid'}
  if(($value['annex12WebImportDisplayEmptyMask'] -isnot [int] -and $value['annex12WebImportDisplayEmptyMask'] -isnot [long]) -or $value['annex12WebImportDisplayEmptyMask'] -lt 0 -or $value['annex12WebImportDisplayEmptyMask'] -gt 33554431){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebImportDisplayEmptyMask'] -cne 0){throw 'invalid'}
  if($value['annex12WebHeadAuthorityRestored'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebHeadAuthorityRestored'] -cne $false){throw 'invalid'}
  if(($value['annex12WebHeadAuthorityRepairCount'] -isnot [int] -and $value['annex12WebHeadAuthorityRepairCount'] -isnot [long]) -or $value['annex12WebHeadAuthorityRepairCount'] -lt 0 -or $value['annex12WebHeadAuthorityRepairCount'] -gt 28){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebHeadAuthorityRepairCount'] -cne 0){throw 'invalid'}
  if(($value['annex12WebHeadAuthorityFailureMask'] -isnot [int] -and $value['annex12WebHeadAuthorityFailureMask'] -isnot [long]) -or $value['annex12WebHeadAuthorityFailureMask'] -lt 0 -or $value['annex12WebHeadAuthorityFailureMask'] -gt 4095){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebHeadAuthorityFailureMask'] -cne 0){throw 'invalid'}
  if(($value['annex12WebHeadAuthorityComboMask'] -isnot [int] -and $value['annex12WebHeadAuthorityComboMask'] -isnot [long]) -or $value['annex12WebHeadAuthorityComboMask'] -lt 0 -or $value['annex12WebHeadAuthorityComboMask'] -gt 2047){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebHeadAuthorityComboMask'] -cne 0){throw 'invalid'}
  if(($value['annex12WebHeadAuthorityListMask'] -isnot [int] -and $value['annex12WebHeadAuthorityListMask'] -isnot [long]) -or $value['annex12WebHeadAuthorityListMask'] -lt 0 -or $value['annex12WebHeadAuthorityListMask'] -gt 511){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect','gtgt-amendment-khbs-inspect','declaration-amendment-khbs-inspect')) -and $value['annex12WebHeadAuthorityListMask'] -cne 0){throw 'invalid'}
  if($value['annex10ImportSheetObserved'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex10ImportSheetObserved'] -cne $false){throw 'invalid'}
  if($value['annex10ImportSheetActive'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex10ImportSheetActive'] -cne $false){throw 'invalid'}
  if(($value['annex10ImportPurchaseRows'] -isnot [int] -and $value['annex10ImportPurchaseRows'] -isnot [long]) -or $value['annex10ImportPurchaseRows'] -lt 0 -or $value['annex10ImportPurchaseRows'] -gt 10){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex10ImportPurchaseRows'] -cne 0){throw 'invalid'}
  if(($value['annex10ImportSaleRows'] -isnot [int] -and $value['annex10ImportSaleRows'] -isnot [long]) -or $value['annex10ImportSaleRows'] -lt 0 -or $value['annex10ImportSaleRows'] -gt 10){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex10ImportSaleRows'] -cne 0){throw 'invalid'}
  if(($value['annex10NegativeDisplayMask'] -isnot [int] -and $value['annex10NegativeDisplayMask'] -isnot [long]) -or $value['annex10NegativeDisplayMask'] -lt 0 -or $value['annex10NegativeDisplayMask'] -gt 15){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex10NegativeDisplayMask'] -cne 0){throw 'invalid'}
  if(($value['annex16HeadOfficeRepairCount'] -isnot [int] -and $value['annex16HeadOfficeRepairCount'] -isnot [long]) -or $value['annex16HeadOfficeRepairCount'] -lt 0 -or $value['annex16HeadOfficeRepairCount'] -gt 64){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex16HeadOfficeRepairCount'] -cne 0){throw 'invalid'}
  if(($value['annex16HeadOfficeFailureMask'] -isnot [int] -and $value['annex16HeadOfficeFailureMask'] -isnot [long]) -or $value['annex16HeadOfficeFailureMask'] -lt 0 -or $value['annex16HeadOfficeFailureMask'] -gt 2097151){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['annex16HeadOfficeFailureMask'] -cne 0){throw 'invalid'}
  if($value['annex12InputReadOnlyIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputReadOnlyIdentityMatched'] -cne $false){throw 'invalid'}
  if($value['annex12InputIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputIdentityMatched'] -cne $false){throw 'invalid'}
  if($value['annex12InputTypesMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputTypesMatched'] -cne $false){throw 'invalid'}
  if($value['annex12InputGeographyMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputGeographyMatched'] -cne $false){throw 'invalid'}
  if($value['annex12InputTaxAuthoritiesMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputTaxAuthoritiesMatched'] -cne $false){throw 'invalid'}
  if($value['annex12InputPercentagesMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputPercentagesMatched'] -cne $false){throw 'invalid'}
  if($value['annex12InputZeroTaxMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputZeroTaxMatched'] -cne $false){throw 'invalid'}
  if(($value['annex12InputActionCount'] -isnot [int] -and $value['annex12InputActionCount'] -isnot [long]) -or $value['annex12InputActionCount'] -lt 0 -or $value['annex12InputActionCount'] -gt 14){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-web-import-inspect')) -and $value['annex12InputActionCount'] -cne 0){throw 'invalid'}
  if($value['amendmentPriorSaveInvoked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorSaveInvoked'] -cne $false){throw 'invalid'}
  if($value['amendmentPriorSaveSuccessAcknowledged'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorSaveSuccessAcknowledged'] -cne $false){throw 'invalid'}
  if($value['amendmentPriorDirtyCleared'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorDirtyCleared'] -cne $false){throw 'invalid'}
  if($value['amendmentPriorFileFresh'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorFileFresh'] -cne $false){throw 'invalid'}
  if($value['amendmentPriorFileScopeMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorFileScopeMatched'] -cne $false){throw 'invalid'}
  if($value['amendmentPriorXmlParsed'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorXmlParsed'] -cne $false){throw 'invalid'}
  if($value['amendmentPriorMoneyZero'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorMoneyZero'] -cne $false){throw 'invalid'}
  if($value['amendmentPriorSavedMoneyZero'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorSavedMoneyZero'] -cne $false){throw 'invalid'}
  if($value['amendmentLifecycleVerified'] -isnot [bool]){throw 'invalid'}
  if(($true) -and $value['amendmentLifecycleVerified'] -cne $false){throw 'invalid'}
  if(($value['amendmentPriorFileBytes'] -isnot [int] -and $value['amendmentPriorFileBytes'] -isnot [long]) -or $value['amendmentPriorFileBytes'] -lt 0 -or $value['amendmentPriorFileBytes'] -gt 262144){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorFileBytes'] -cne 0){throw 'invalid'}
  if($value['amendmentPriorFileSha256'] -isnot [string] -or ($value['amendmentPriorFileSha256'] -cne '' -and $value['amendmentPriorFileSha256'] -cnotmatch '\A[0-9a-f]{64}\z')){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorFileSha256'] -cne ''){throw 'invalid'}
  if(($value['amendmentPriorSavedMoneyCount'] -isnot [int] -and $value['amendmentPriorSavedMoneyCount'] -isnot [long]) -or $value['amendmentPriorSavedMoneyCount'] -lt 0 -or $value['amendmentPriorSavedMoneyCount'] -gt 27){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect')) -and $value['amendmentPriorSavedMoneyCount'] -cne 0){throw 'invalid'}
  if($value['format'] -isnot [string] -or $value['format'] -cnotin @('htkk-gui-reference-automation-v1')){throw 'invalid'}
  if($value['mode'] -isnot [string] -or $value['mode'] -cnotin @('inspect','profile-save','gtgt-inspect','gtgt-sheet-inspect','gtgt-amendment-inspect','gtgt-amendment-open-inspect','gtgt-amendment-khbs-inspect','gtgt-annex12-inspect','gtgt-annex12-row-inspect','gtgt-annex12-input-inspect','gtgt-annex12-numeric-inspect','gtgt-annex12-export-inspect','gtgt-annex12-export-nonzero','gtgt-export-inspect','gtgt-roundtrip-inspect','gtgt-web-import-inspect','declaration-web-import-inspect','declaration-amendment-khbs-inspect')){throw 'invalid'}
  if($value['stage'] -isnot [string] -or $value['stage'] -cnotin @('gtgt-export-filename-focus-waiting','gtgt-export-filename-focus-timeout','gtgt-export-filename-keyboard-focused','gtgt-export-filename-keyboard-selected','gtgt-export-filename-keyboard-typed','gtgt-import-filename-focus-waiting','gtgt-import-filename-focus-timeout','gtgt-import-filename-keyboard-focused','gtgt-import-filename-keyboard-selected','gtgt-import-filename-keyboard-typed','gtgt-annex12-numeric-format-checking','gtgt-annex12-numeric-editor-ready','gtgt-annex12-numeric-committed','gtgt-annex12-numeric-value-mismatch','gtgt-annex12-numeric-editing','gtgt-annex12-numeric-observing','gtgt-annex12-numeric-inspected','gtgt-amendment-open-owner-waiting','gtgt-amendment-open-grid-waiting','gtgt-amendment-open-ready-waiting','gtgt-amendment-open-workbook-waiting','gtgt-amendment-open-main-waiting','gtgt-amendment-prior-close-waiting','gtgt-amendment-defaults-selecting','gtgt-amendment-open-confirm-invoking','gtgt-amendment-open-inspected','gtgt-amendment-open-khbs-observing','gtgt-amendment-open-sheet-waiting','gtgt-amendment-prior-close-invoking','gtgt-amendment-prior-closed','gtgt-annex12-export-main-checked','gtgt-annex12-export-validating','gtgt-annex12-export-inspected','gtgt-annex12-nonzero-editing','gtgt-annex12-nonzero-reexport-invoking','gtgt-annex12-export-nonzero-inspected','gtgt-annex12-web-import-checking','gtgt-annex12-web-schema-validating','gtgt-amendment-save-modal-observed','gtgt-amendment-save-modal-content-checking','gtgt-amendment-save-modal-button-checking','gtgt-amendment-save-modal-matched','gtgt-amendment-prior-file-enumerating','gtgt-amendment-prior-file-missing','gtgt-amendment-prior-file-not-unique','gtgt-amendment-prior-file-size-checking','gtgt-amendment-prior-file-parsing','gtgt-amendment-prior-money-checking','gtgt-annex12-input-editing','gtgt-annex12-input-inspected','gtgt-annex12-tab-clicking','gtgt-annex12-f5-invoking','gtgt-annex12-row-inspected','not-started','gtgt-annex12-inspected','gtgt-annex12-sheet-metadata','gtgt-annex12-table-metadata','gtgt-annex12-row-metadata','source-or-runtime-not-matched','fixture-preexists','waiting-for-profile','initialization-unavailable','profile-wait-timeout','profile-controls-not-yet-unique','profile-dimensions-unmatched','fresh-synthetic-profile-not-established','profile-inspected','editing-api-unavailable','profile-province-code-unmatched','profile-ward-code-unmatched','profile-taxhead-code-unmatched','profile-taxlocal-code-unmatched','waiting-for-profile-save-permit','edit-name','edit-province','edit-ward','edit-address','edit-signer','edit-tax-authority-head','edit-tax-authority-local','original-save-invoking','success-modal-acknowledged','original-profile-saved-verified','original-profile-save-not-verified','profile-close-invoking','waiting-profile-close-ready','waiting-profile-close','gtgt-profile-owner-not-matched','waiting-main-menu','gtgt-profile-preconditions-not-matched','gtgt-menu-spread-not-yet-unique','gtgt-menu-id-not-unique','gtgt-menu-target-hidden','gtgt-menu-click-101','gtgt-menu-click-101_1','gtgt-menu-click-D1','waiting-gtgt-period','gtgt-period-inspected','gtgt-period-configuring','gtgt-period-province-selecting','gtgt-period-ward-selecting','gtgt-period-taxhead-selecting','gtgt-period-taxlocal-selecting','gtgt-period-activity-selecting','gtgt-period-inputs-not-matched','gtgt-period-confirm-invoking','waiting-gtgt-sheet','gtgt-sheet-inspected','gtgt-original-declaration-save-invoking','gtgt-original-declaration-save-success','gtgt-original-declaration-saved-inspected','gtgt-sheet-contract-not-matched','gtgt-export-command-invoking','gtgt-export-original-message-rejected','gtgt-export-file-dialog-waiting','gtgt-export-original-writing','gtgt-export-filename-keyboard-editing','gtgt-export-success-file-checking','gtgt-export-inspected','gtgt-import-ready-waiting','gtgt-import-file-dialog-waiting','gtgt-import-filename-keyboard-editing','gtgt-import-original-reading','gtgt-import-original-message-rejected','gtgt-import-success-sheet-checking','gtgt-reexport-ready-waiting','gtgt-reexport-command-invoking','gtgt-roundtrip-inspected','gtgt-web-input-checking','gtgt-web-import-ready-waiting','gtgt-web-import-inspected','gtgt-case-editing','gtgt-noactivity-checkbox-activating','gtgt-noactivity-confirming','gtgt-noactivity-checkbox-unchecking','gtgt-annex12-lifecycle-inspecting','declaration-profile-preconditions-not-matched','declaration-menu-waiting','declaration-menu-click','declaration-menu-id-not-unique','declaration-menu-target-hidden','declaration-period-waiting','declaration-period-configuring','declaration-period-annex-selecting','declaration-period-inputs-not-matched','declaration-period-annex-list-not-matched','declaration-period-confirm-invoking','declaration-sheet-waiting','declaration-period-original-message-rejected','declaration-period-refusal-not-observed','declaration-sheet-contract-not-matched','declaration-web-input-checking','declaration-import-ready-waiting','declaration-import-command-invoking','declaration-import-original-message-rejected','declaration-import-sheet-checking','declaration-import-sheet-not-matched','declaration-export-ready-waiting','declaration-export-command-invoking','declaration-export-file-dialog-waiting','declaration-export-original-message-rejected','declaration-export-validating','declaration-export-not-matched','declaration-web-import-inspected','declaration-entry-ready-waiting','declaration-entry-pins-checking','declaration-entry-choice-invoking','declaration-entry-rows-inserting','declaration-entry-editing','declaration-entry-sheet-checking','declaration-entry-not-matched','declaration-original-entry-exported','declaration-import-tick-ready-waiting','declaration-import-tick-pins-checking','declaration-import-tick-editing','declaration-import-tick-invoking','declaration-import-tick-readback-checking','declaration-import-tick-not-matched','declaration-import-tick-exported','gtgt-amendment-khbs-date-typing','gtgt-amendment-khbs-import-invoking','gtgt-amendment-khbs-import-waiting','gtgt-amendment-khbs-import-rejected','gtgt-amendment-khbs-summary-waiting','gtgt-amendment-khbs-summary-invoking','gtgt-amendment-khbs-summary-result-waiting','gtgt-amendment-khbs-summary-rejected','gtgt-amendment-khbs-export-waiting','gtgt-amendment-khbs-export-invoking','gtgt-amendment-khbs-export-rejected','gtgt-amendment-khbs-comparing','gtgt-amendment-khbs-not-matched','gtgt-amendment-khbs-post-save-waiting','gtgt-amendment-khbs-discard-prompt-waiting','gtgt-amendment-khbs-post-save-timeout','gtgt-amendment-khbs-prior-saving','gtgt-amendment-khbs-prior-save-rejected','gtgt-amendment-khbs-prior-closing','gtgt-amendment-khbs-round2-opening','gtgt-amendment-khbs-inspected','declaration-khbs-saving','declaration-khbs-closing','declaration-khbs-reopening','declaration-khbs-summary-waiting','declaration-khbs-step-rejected','declaration-khbs-timeout','declaration-khbs-inspected')){throw 'invalid'}
  if($value['failureCategory'] -isnot [string] -or $value['failureCategory'] -cnotin @('none','reflection-invocation','operation-not-established','argument','com','io','other-standard')){throw 'invalid'}
  if($value['editorKind'] -isnot [string] -or $value['editorKind'] -cnotin @('not-started','combo','text-box','other-control')){throw 'invalid'}
  if($value['runtime'] -isnot [string] -or $value['runtime'] -cnotin @('clr2-x86-custom-reference')){throw 'invalid'}
  if($value['sourcePinsVerified'] -isnot [bool]){throw 'invalid'}
  if(($value['visibleForms'] -isnot [int] -and $value['visibleForms'] -isnot [long]) -or $value['visibleForms'] -lt 0 -or $value['visibleForms'] -gt 64){throw 'invalid'}
  if(($value['spreadCount'] -isnot [int] -and $value['spreadCount'] -isnot [long]) -or $value['spreadCount'] -lt 0 -or $value['spreadCount'] -gt 512){throw 'invalid'}
  if(($value['sheetRows'] -isnot [int] -and $value['sheetRows'] -isnot [long]) -or $value['sheetRows'] -lt 0 -or $value['sheetRows'] -gt 10000){throw 'invalid'}
  if(($value['sheetColumns'] -isnot [int] -and $value['sheetColumns'] -isnot [long]) -or $value['sheetColumns'] -lt 0 -or $value['sheetColumns'] -gt 10000){throw 'invalid'}
  if($value['mstBoxesMatched'] -isnot [bool]){throw 'invalid'}
  if($value['initialRequiredTextBlank'] -isnot [bool]){throw 'invalid'}
  if($value['editingApiAvailable'] -isnot [bool]){throw 'invalid'}
  if(($value['performedInputCount'] -isnot [int] -and $value['performedInputCount'] -isnot [long]) -or $value['performedInputCount'] -lt 0 -or $value['performedInputCount'] -gt 7){throw 'invalid'}
  if($value['originalSaveInvoked'] -isnot [bool]){throw 'invalid'}
  if($value['savedHeaderExists'] -isnot [bool]){throw 'invalid'}
  if($value['savedHeaderChecksMatched'] -isnot [bool]){throw 'invalid'}
  if(($value['savedHeaderCheckedFieldCount'] -isnot [int] -and $value['savedHeaderCheckedFieldCount'] -isnot [long]) -or $value['savedHeaderCheckedFieldCount'] -lt 0 -or $value['savedHeaderCheckedFieldCount'] -gt 8){throw 'invalid'}
  if($value['saveDialogKind'] -isnot [string] -or $value['saveDialogKind'] -cnotin @('not-observed','success-0002','invalid-0015','other-original-message')){throw 'invalid'}
  if(($value['savedHeaderMismatchMask'] -isnot [int] -and $value['savedHeaderMismatchMask'] -isnot [long]) -or $value['savedHeaderMismatchMask'] -lt 0 -or $value['savedHeaderMismatchMask'] -gt 255){throw 'invalid'}
  if($value['profileClosed'] -isnot [bool]){throw 'invalid'}
  if($value['mainMenuObserved'] -isnot [bool]){throw 'invalid'}
  if($value['d1MenuClicked'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtPeriodObserved'] -isnot [bool]){throw 'invalid'}
  if(($value['menuRowCount'] -isnot [int] -and $value['menuRowCount'] -isnot [long]) -or $value['menuRowCount'] -lt 0 -or $value['menuRowCount'] -gt 2048){throw 'invalid'}
  if(($value['menuClickCount'] -isnot [int] -and $value['menuClickCount'] -isnot [long]) -or $value['menuClickCount'] -lt 0 -or $value['menuClickCount'] -gt $(if($ExpectedMode -ceq 'gtgt-amendment-open-inspect'){6}else{$(if($ExpectedMode -ceq 'gtgt-amendment-khbs-inspect'){9}else{$(if($ExpectedMode -ceq 'declaration-amendment-khbs-inspect'){9}else{3})})})){throw 'invalid'}
  if(($value['periodControlCount'] -isnot [int] -and $value['periodControlCount'] -isnot [long]) -or $value['periodControlCount'] -lt 0 -or $value['periodControlCount'] -gt 512){throw 'invalid'}
  if($value['periodControls'] -isnot [Collections.IDictionary]){throw 'invalid'}
  if($value['periodYearMonthMatched'] -isnot [bool]){throw 'invalid'}
  if($value['periodFirstDeclarationMatched'] -isnot [bool]){throw 'invalid'}
  if($value['periodActivityMatched'] -isnot [bool]){throw 'invalid'}
  if($value['periodGeographyMatched'] -isnot [bool]){throw 'invalid'}
  if($value['periodNoAnnexMatched'] -isnot [bool]){throw 'invalid'}
  if($value['periodConfirmInvoked'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtWorkbookPinsVerified'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtMenuVersionMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtPeriodModelMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtSheetObserved'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtSheetNameMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtDimensionsMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt21Ready'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt21CaseMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt21ConfirmationMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt21LocksMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt21BeforeExportMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt21AfterImportMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt21UncheckMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtSignatureReady'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtMonetaryZero'] -isnot [bool]){throw 'invalid'}
  if($value['periodAnnex12Matched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12SourcePinsMatched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12SheetObserved'] -isnot [bool]){throw 'invalid'}
  if($value['annex12StructureMatched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12GroupMetadataMatched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12SttMatched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12LocksMatched'] -isnot [bool]){throw 'invalid'}
  if(($value['annex12SelectionActionCount'] -isnot [int] -and $value['annex12SelectionActionCount'] -isnot [long]) -or $value['annex12SelectionActionCount'] -lt 0 -or $value['annex12SelectionActionCount'] -gt 1){throw 'invalid'}
  if(($value['annex12SheetRows'] -isnot [int] -and $value['annex12SheetRows'] -isnot [long]) -or $value['annex12SheetRows'] -lt 0 -or $value['annex12SheetRows'] -gt 10000){throw 'invalid'}
  if(($value['annex12SheetColumns'] -isnot [int] -and $value['annex12SheetColumns'] -isnot [long]) -or $value['annex12SheetColumns'] -lt 0 -or $value['annex12SheetColumns'] -gt 512){throw 'invalid'}
  if(($value['annex12NumericCount'] -isnot [int] -and $value['annex12NumericCount'] -isnot [long]) -or $value['annex12NumericCount'] -lt 0 -or $value['annex12NumericCount'] -gt 8){throw 'invalid'}
  if(($value['annex12NumericEmptyMask'] -isnot [int] -and $value['annex12NumericEmptyMask'] -isnot [long]) -or $value['annex12NumericEmptyMask'] -lt 0 -or $value['annex12NumericEmptyMask'] -gt 255){throw 'invalid'}
  if(($value['annex12NumericNonzeroMask'] -isnot [int] -and $value['annex12NumericNonzeroMask'] -isnot [long]) -or $value['annex12NumericNonzeroMask'] -lt 0 -or $value['annex12NumericNonzeroMask'] -gt 255){throw 'invalid'}
  if(($value['annex12GroupCount'] -isnot [int] -and $value['annex12GroupCount'] -isnot [long]) -or $value['annex12GroupCount'] -lt 0 -or $value['annex12GroupCount'] -gt 512){throw 'invalid'}
  if(($value['annex12FirstGroupId'] -isnot [int] -and $value['annex12FirstGroupId'] -isnot [long]) -or $value['annex12FirstGroupId'] -lt 0 -or $value['annex12FirstGroupId'] -gt 10000){throw 'invalid'}
  if(($value['annex12FirstGroupRows'] -isnot [int] -and $value['annex12FirstGroupRows'] -isnot [long]) -or $value['annex12FirstGroupRows'] -lt 0 -or $value['annex12FirstGroupRows'] -gt 10000){throw 'invalid'}
  if($value['annex12RowTabClickInvoked'] -isnot [bool]){throw 'invalid'}
  if($value['annex12F5Visible'] -isnot [bool]){throw 'invalid'}
  if($value['annex12F5Invoked'] -isnot [bool]){throw 'invalid'}
  if($value['annex12RowBeforeMatched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12RowAfterMatched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12RowSttMatched'] -isnot [bool]){throw 'invalid'}
  if($value['annex12RowLocksMatched'] -isnot [bool]){throw 'invalid'}
  if(($value['annex12RowBeforeRows'] -isnot [int] -and $value['annex12RowBeforeRows'] -isnot [long]) -or $value['annex12RowBeforeRows'] -lt 0 -or $value['annex12RowBeforeRows'] -gt 10000){throw 'invalid'}
  if(($value['annex12RowAfterRows'] -isnot [int] -and $value['annex12RowAfterRows'] -isnot [long]) -or $value['annex12RowAfterRows'] -lt 0 -or $value['annex12RowAfterRows'] -gt 10000){throw 'invalid'}
  if(($value['annex12RowBeforeGroupRows'] -isnot [int] -and $value['annex12RowBeforeGroupRows'] -isnot [long]) -or $value['annex12RowBeforeGroupRows'] -lt 0 -or $value['annex12RowBeforeGroupRows'] -gt 10000){throw 'invalid'}
  if(($value['annex12RowAfterGroupRows'] -isnot [int] -and $value['annex12RowAfterGroupRows'] -isnot [long]) -or $value['annex12RowAfterGroupRows'] -lt 0 -or $value['annex12RowAfterGroupRows'] -gt 10000){throw 'invalid'}
  if(($value['annex12RowAfterGroupId'] -isnot [int] -and $value['annex12RowAfterGroupId'] -isnot [long]) -or $value['annex12RowAfterGroupId'] -lt 0 -or $value['annex12RowAfterGroupId'] -gt 10000){throw 'invalid'}
  if(($value['annex12RowInsertActionCount'] -isnot [int] -and $value['annex12RowInsertActionCount'] -isnot [long]) -or $value['annex12RowInsertActionCount'] -lt 0 -or $value['annex12RowInsertActionCount'] -gt 1){throw 'invalid'}
  if(($value['annexSelectedCount'] -isnot [int] -and $value['annexSelectedCount'] -isnot [long]) -or $value['annexSelectedCount'] -lt 0 -or $value['annexSelectedCount'] -gt 512){throw 'invalid'}
  if(($value['gtgtSheetRows'] -isnot [int] -and $value['gtgtSheetRows'] -isnot [long]) -or $value['gtgtSheetRows'] -lt 0 -or $value['gtgtSheetRows'] -gt 10000){throw 'invalid'}
  if(($value['gtgtSheetColumns'] -isnot [int] -and $value['gtgtSheetColumns'] -isnot [long]) -or $value['gtgtSheetColumns'] -lt 0 -or $value['gtgtSheetColumns'] -gt 10000){throw 'invalid'}
  if(($value['gtgtSheetCount'] -isnot [int] -and $value['gtgtSheetCount'] -isnot [long]) -or $value['gtgtSheetCount'] -lt 0 -or $value['gtgtSheetCount'] -gt 32){throw 'invalid'}
  if(($value['gtgtEmptyMonetaryCount'] -isnot [int] -and $value['gtgtEmptyMonetaryCount'] -isnot [long]) -or $value['gtgtEmptyMonetaryCount'] -lt 0 -or $value['gtgtEmptyMonetaryCount'] -gt 27){throw 'invalid'}
  if($value['exportCommandInvoked'] -isnot [bool]){throw 'invalid'}
  if($value['exportSelectorMatched'] -isnot [bool]){throw 'invalid'}
  if($value['exportButtonInvoked'] -isnot [bool]){throw 'invalid'}
  if($value['exportDialogMatched'] -isnot [bool]){throw 'invalid'}
  if($value['exportDestinationFresh'] -isnot [bool]){throw 'invalid'}
  if($value['exportDialogSubmitted'] -isnot [bool]){throw 'invalid'}
  if($value['exportFileExists'] -isnot [bool]){throw 'invalid'}
  if($value['exportXmlRootMatched'] -isnot [bool]){throw 'invalid'}
  if($value['exportSyntheticIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if($value['exportSuccessAcknowledged'] -isnot [bool]){throw 'invalid'}
  if($value['exportSchemaPinnedVerified'] -isnot [bool]){throw 'invalid'}
  if($value['exportFilenameKeyboardCommitted'] -isnot [bool]){throw 'invalid'}
  if($value['exportFilenameParentKind'] -isnot [string] -or $value['exportFilenameParentKind'] -cnotin @('not-observed','combobox','combobox-ex','other')){throw 'invalid'}
  if($value['exportOriginalPathMatched'] -isnot [bool]){throw 'invalid'}
  if($value['exportOriginalPathKind'] -isnot [string] -or $value['exportOriginalPathKind'] -cnotin @('not-observed','empty','expected-path','expected-double-extension','same-directory-other-name','other-directory')){throw 'invalid'}
  if(($value['exportScopedFileCount'] -isnot [int] -and $value['exportScopedFileCount'] -isnot [long]) -or $value['exportScopedFileCount'] -lt 0 -or $value['exportScopedFileCount'] -gt 32){throw 'invalid'}
  if(($value['exportScopedXmlCount'] -isnot [int] -and $value['exportScopedXmlCount'] -isnot [long]) -or $value['exportScopedXmlCount'] -lt 0 -or $value['exportScopedXmlCount'] -gt 32){throw 'invalid'}
  if(($value['exportBytes'] -isnot [int] -and $value['exportBytes'] -isnot [long]) -or $value['exportBytes'] -lt 0 -or $value['exportBytes'] -gt 262144){throw 'invalid'}
  if($value['exportSha256'] -isnot [string] -or ($value['exportSha256'] -cne '' -and $value['exportSha256'] -cnotmatch '\A[0-9a-f]{64}\z')){throw 'invalid'}
  if(($value['exportRejectedMessageId'] -isnot [int] -and $value['exportRejectedMessageId'] -isnot [long]) -or $value['exportRejectedMessageId'] -lt 0 -or $value['exportRejectedMessageId'] -gt 9999){throw 'invalid'}
  if(($value['importRejectedMessageId'] -isnot [int] -and $value['importRejectedMessageId'] -isnot [long]) -or $value['importRejectedMessageId'] -lt 0 -or $value['importRejectedMessageId'] -gt 9999){throw 'invalid'}
  if($value['roundtripImportCommandInvoked'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripImportDialogMatched'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripImportKeyboardCommitted'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripImportDialogSubmitted'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripImportPathMatched'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripImportSheetMatched'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripImportSucceeded'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripReexportCommandInvoked'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripReexportSucceeded'] -isnot [bool]){throw 'invalid'}
  if($value['roundtripXmlExactMatched'] -isnot [bool]){throw 'invalid'}
  if(($value['roundtripImportCheckedMoneyCount'] -isnot [int] -and $value['roundtripImportCheckedMoneyCount'] -isnot [long]) -or $value['roundtripImportCheckedMoneyCount'] -lt 0 -or $value['roundtripImportCheckedMoneyCount'] -gt 27){throw 'invalid'}
  if(($value['roundtripReexportBytes'] -isnot [int] -and $value['roundtripReexportBytes'] -isnot [long]) -or $value['roundtripReexportBytes'] -lt 0 -or $value['roundtripReexportBytes'] -gt 262144){throw 'invalid'}
  if($value['roundtripReexportSha256'] -isnot [string] -or ($value['roundtripReexportSha256'] -cne '' -and $value['roundtripReexportSha256'] -cnotmatch '\A[0-9a-f]{64}\z')){throw 'invalid'}
  if($value['gtgtCt42BeforeExportObserved'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt42LockedBeforeExport'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt42AfterImportObserved'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt42LockedAfterImport'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtAutoCalculationReady'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtBusinessInstanceMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCaseMoneyMatched'] -isnot [bool]){throw 'invalid'}
  if($value['gtgtCt42Locked'] -isnot [bool]){throw 'invalid'}
  if($value['webTaxValuesMatched'] -isnot [bool]){throw 'invalid'}
  if($value['webCreationDateMatchedNativeBaseline'] -isnot [bool]){throw 'invalid'}
  if($value['webServiceIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if($value['webInputVerified'] -isnot [bool]){throw 'invalid'}
  if($value['webImportInputSha256'] -isnot [string] -or ($value['webImportInputSha256'] -cne '' -and $value['webImportInputSha256'] -cnotmatch '\A[0-9a-f]{64}\z')){throw 'invalid'}
  if($value['webSourceSha'] -isnot [string] -or ($value['webSourceSha'] -cne '' -and $value['webSourceSha'] -cnotmatch '\A[0-9a-f]{40}\z')){throw 'invalid'}
  if(($value['webTaxLeafCount'] -isnot [int] -and $value['webTaxLeafCount'] -isnot [long]) -or $value['webTaxLeafCount'] -lt 0 -or $value['webTaxLeafCount'] -gt 159){throw 'invalid'}
  if($value['webCaseId'] -isnot [string] -or $value['webCaseId'] -cnotin @('01GTGT-zero-M10-2026','01GTGT-sale10-M10-2026','01GTGT-sale10-half-M10-2026','01GTGT-sale10-manual-M10-2026','01GTGT-sale5-half-M10-2026','01GTGT-sale5-manual-M10-2026','01GTGT-noactivity-zero-M10-2026','01GTGT-noactivity-reset-sale10-M10-2026','01GTGT-noactivity-cancel-sale10-M10-2026','01GTGT-noactivity-uncheck-sale10-M10-2026','01GTGT-noactivity-keep-credit-M10-2026','01GTGT-zero-Q4-2026','01GTGT-native-import-sale10-M10-2026','01GTGT-annex12-zero-two-locations-M10-2026','01GTGT-annex12-two-plants-nonzero-M10-2026','03TNDN-profit20-Y2025','BCTC133-B01a-basic-Y2025','BCTC200-LT-basic-Y2025','05KK-withheld-Q3-2026','05KK-TT89-withheld-Q4-2026','05QTT-two-employees-Y2025','01CNKD-TT50-revenue-two-groups-Q3-2026','01CNKD-TT50-310-pl01-three-groups-Q3-2026','01CNKD-TT50-310-pl03-two-groups-Q3-2026','02QTT-dependants-Y2025','01NTNN-two-contractors-M09-2026','03NTNN-no-rate-M10-2026','01NTNN-NCCNN-entry-M10-2026','04NTNN-TT80-one-subcontractor-2026','04NTNN-TT89-one-subcontractor-2026','02NTNN-TT89-two-annexes-2026','02NTNN-TT80-two-annexes-2026','01NTNN-occurrence-D20-09-2026','01NTNN-NCCNN-occurrence-D20-10-2026','03NTNN-occurrence-D20-10-2026','01GTGT-annex10-nq204-M10-2026','01GTGT-annex16-cssx-formula-M10-2026','01GTGT-annex16-cssx-ratio-M10-2026','01GTGT-annex16-dvvt-M10-2026','03TNDN-rate15-Y2025','03TNDN-rate17-Y2025','01GTGT-khbs-zero-to-sale10-M10-2026','01GTGT-khbs-sale5-to-sale10-M09-2026','01GTGT-khbs-lan2-sale10-M10-2026','01GTGT-khbs-annex12-capture-M10-2026','01GTGT-khbs-annex12-lan2-changed-M10-2026','01GTGT-khbs-annex12-lan2-add-plant-M10-2026','01GTGT-khbs-annex12-lan2-remove-plant-M10-2026','01GTGT-khbs-annex12-lan2-two-places-M10-2026','01GTGT-khbs-annex12-lan2-ct10-M10-2026','01GTGT-khbs-annex12-lan2-equal-rows-M10-2026','01GTGT-khbs-annex12-lan2-display-same-M10-2026','01GTGT-khbs-zero-to-sale10-Q3-2026','01GTGT-khbs-lan2-sale10-Q3-2026','01GTGT-khbs-annex12-round-M10-2026','01GTGT-khbs-annex12-lan2-round-M10-2026','01GTGT-khbs-annex12-lan1-ct11-M10-2026','01GTGT-khbs-annex12-lan1-add-plant-M10-2026','01GTGT-khbs-annex12-capture-Q3-2026','01GTGT-khbs-annex12-round3-M10-2026','01GTGT-khbs-annex12-lan2-neg-round-M10-2026','01GTGT-khbs-annex12-capture-M09-2026','01GTGT-khbs-annex12-lan2-ct10-M09-2026','01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026','01GTGT-khbs-annex12-other-province-M10-2026','05KK-PBT-two-provinces-Q3-2026','05KK-TT89-PBT-two-provinces-Q4-2026','02QTT-refund-transfer-Y2025','02QTT-dependants-Y2026','02QTT-refund-transfer-Y2026','01TTS-individual-one-contract-Y2025','01TTS-individual-two-contracts-Y2025','01TTS-organization-two-individuals-Q3-2026','01TTS-organization-monthly-M10-2026','01TTS-declared-changed-Y2025','01TTS-organization-declared-M10-2026','01TTS-partial-months-Y2025','01TTS-organization-partial-month-M10-2026','01TTS-mixed-declared-first-Y2025','01TTS-organization-declared-Q4-2026','01TTS-organization-partial-months-Q4-2026','01TCKT-hop-tac-kd-two-individuals-Q4-2026','01TCKT-bds-three-lessors-M10-2026','01TCKT-bds-occurrence-D15-10-2026','01TCKT-310-hop-tac-kd-two-individuals-Q4-2026','01TCKT-310-bds-three-lessors-M10-2026','01TCKT-310-bds-occurrence-D15-10-2026','01TCKT-310-pl-nq43-hop-tac-kd-Q4-2026','01TCKT-310-bds-other-province-M10-2026','01TCKT-310-rates-midpoint-Q4-2026','01TCKT-310-rate-half-percent-Q4-2026','04GTGT-TT80-one-group-M09-2026','04GTGT-TT80-quarter-Q3-2026','04GTGT-TT80-four-groups-rounding-M08-2026','04GTGT-TT80-reduction-annex-Q2-2026','04GTGT-TT89-one-group-M10-2026','04GTGT-TT89-quarter-Q4-2026','04GTGT-TT89-four-groups-rounding-M10-2026','04GTGT-TT89-reduction-annex-M10-2026','01GTGT-TT89-zero-M10-2026','01GTGT-TT89-sale10-M10-2026','01GTGT-TT89-quarter-Q4-2026','01GTGT-TT89-no-activity-M11-2026','01GTGT-TT89-full-M12-2026','01GTGT-TT89-nq204-M12-2026','01GTGT-TT89-full-M10-2026','01GTGT-TT89-nq204-M10-2026','01NTNN-khbs-grossup-lan1-M09-2026','01NTNN-khbs-lan2-M09-2026','01NTNN-khbs-decrease-M09-2026','01NTNN-NCCNN-khbs-part1-M10-2026','01NTNN-NCCNN-khbs-part2-M10-2026','01NTNN-NCCNN-khbs-lan2-M10-2026','01NTNN-NCCNN-khbs-part1-nodate-M10-2026','01NTNN-NCCNN-khbs-part2-nodate-M10-2026','05KK-khbs-increase-Q3-2026','05KK-khbs-lan2-Q3-2026','05KK-khbs-decrease-Q3-2026','05KK-TT89-khbs-increase-Q4-2026','05KK-PBT-khbs-Q3-2026','05KK-khbs-increase-M03-2026','05KK-PBT-nomst-khbs-Q3-2026','01CNKD-khbs-increase-Q3-2026','01CNKD-khbs-decrease-Q3-2026','01CNKD-khbs-lan2-Q3-2026','01CNKD-PL01-khbs-Q3-2026','02QTT-khbs-increase-Y2025','02QTT-khbs-lan2-Y2025','02QTT-khbs-decrease-Y2025','02QTT-khbs-refund-Y2025','05QTT-khbs-increase-Y2025','05QTT-khbs-lan2-Y2025','05QTT-khbs-decrease-Y2025','05QTT-khbs-add-employee-Y2025','05QTT-khbs-remove-employee-Y2025','05QTT-khbs-replace-employee-Y2025','05QTT-khbs-authorise-Y2025','05QTT-khbs-lan2-add-employee-Y2025','05QTT-khbs-dependants-Y2025','05QTT-khbs-add-annex-05-2-Y2025','05QTT-khbs-header-Y2025','02QTT-khbs-add-dependant-Y2025','02QTT-khbs-remove-dependant-Y2025','02QTT-khbs-add-annex-Y2025','02QTT-khbs-remove-annex-Y2025','02QTT-khbs-header-Y2025','03TNDN-khbs-increase-Y2025','03TNDN-khbs-lan2-Y2025','03TNDN-khbs-decrease-Y2025','03TNDN-khbs-rate15-Y2025','03NTNN-khbs-increase-M09-2026','03NTNN-khbs-lan2-M09-2026','03NTNN-khbs-decrease-M09-2026','02NTNN-TT89-two-annexes-to-07-10-2026','04NTNN-TT89-one-subcontractor-to-07-10-2026','01NTNN-NCCNN-entry-part-II1-M10-2026','01NTNN-NCCNN-entry-part-II2-M10-2026','02NTNN-TT80-two-annexes-to-06-10-2026','04NTNN-TT80-one-subcontractor-to-06-10-2026','02NTNN-TT89-two-annexes-from-01-06-2026','04NTNN-TT89-one-subcontractor-from-01-06-2026','01TCKT-310-khbs-hop-tac-kd-Q4-2026','01TCKT-310-khbs-lan2-hop-tac-kd-Q4-2026','01TCKT-310-khbs-decrease-hop-tac-kd-Q4-2026','01TCKT-310-khbs-bds-M10-2026','01GTGT-TT89-khbs-increase-M10-2026','01GTGT-TT89-khbs-decrease-M10-2026','01GTGT-TT89-khbs-lan2-increase-M10-2026','01GTGT-TT89-khbs-lan2-decrease-M10-2026','01GTGT-TT89-khbs-increase-Q4-2026','01GTGT-TT89-khbs-lan2-increase-Q4-2026','01GTGT-TT89-khbs-other-province-M10-2026','01GTGT-khbs-negative-zero-to-purchase-M10-2026','03TNDN-khbs-negative-Y2025','01NTNN-NCCNN-khbs-part2-585-M10-2026','01NTNN-NCCNN-khbs-part2-tncn-585-M10-2026','01NTNN-NCCNN-khbs-part1-future-contract-M10-2026','01NTNN-NCCNN-entry-future-contract-M10-2026','01GTGT-TT89-pl016-cssx-M10-2026','01GTGT-TT89-pl016-cssx-ratio-M10-2026','01GTGT-TT89-pl016-dtvt-M10-2026','01GTGT-TT89-other-province-M10-2026','01GTGT-TT89-pl018-5pct-M10-2026','01GTGT-TT89-pl018-xk-M10-2026','01GTGT-TT89-pl018-gt-M10-2026','01GTGT-TT89-pl012-M10-2026','BCTC99-LT-basic-Y2026','BCTC99-LT-direct-Y2026','BCTC99-LT-capital-Y2026','01GTGT-TT89-khbs-nq204-increase-M10-2026','01GTGT-TT89-khbs-nq204-Q4-2026','01GTGT-TT89-khbs-nq204-add-annex-M10-2026','01GTGT-khbs-annex10-increase-M10-2026','01GTGT-khbs-annex10-Q3-2026','01GTGT-khbs-add-annex10-M10-2026','01CNKD-annex13-khbs-Q3-2026','01CNKD-khbs-increase-M10-2026','01CNKD-PL03-khbs-Q3-2026','03TNDN-profit20-Y2026','03TNDN-rate15-Y2026','BCTC133-B01a-basic-Y2026','BCTC200-LT-basic-Y2026','05QTT-two-employees-Y2026','01GTGT-TT80-refused-M01-2027','01GTGT-TT80-refused-Q1-2027','02NTNN-TT80-refused-to-07-10-2026','04NTNN-TT89-refused-to-06-10-2026','05QTT-dissolution-M06-2026','04GTGT-TT89-khbs-increase-M10-2026','04GTGT-TT89-khbs-decrease-M10-2026','04GTGT-TT89-khbs-lan2-increase-M10-2026','04GTGT-TT89-khbs-increase-Q4-2026','04GTGT-TT89-khbs-annex-M10-2026','04GTGT-TT80-khbs-increase-M09-2026','04GTGT-TT80-khbs-decrease-Q3-2026','01GTGT-TT89-khbs-ct21-on-to-sale-M10-2026','01GTGT-TT89-khbs-nq204-only-M10-2026','01GTGT-TT89-khbs-other-province-change-M10-2026','01GTGT-TT89-khbs-refund-recovery-M10-2026','01GTGT-TT89-khbs-pl018-5pct-M10-2026','01GTGT-TT89-khbs-pl018-xk-M10-2026','01GTGT-TT89-khbs-pl018-gt-M10-2026','01GTGT-TT89-khbs-pl018-lan2-M10-2026','01GTGT-TT89-khbs-pl018-add-annex-M10-2026','01GTGT-TT89-khbs-pl012-only-M10-2026','01GTGT-TT89-khbs-pl012-increase-M10-2026','01GTGT-TT89-khbs-pl012-lan2-M10-2026','01GTGT-TT89-khbs-pl012-Q4-2026','01GTGT-TT89-khbs-pl012-add-annex-M10-2026','01GTGT-TT89-khbs-pl012-move-location-M10-2026','01GTGT-TT89-khbs-pl012-nq204-M10-2026','01GTGT-TT89-khbs-pl016-cssx-M10-2026','01GTGT-TT89-khbs-pl016-cssx-row-M10-2026','01GTGT-TT89-khbs-pl016-cssx-ratio-M10-2026','01GTGT-TT89-khbs-pl016-dtvt-M10-2026','01GTGT-TT89-khbs-pl016-add-annex-M10-2026','01GTGT-khbs-ct21-on-to-sale-M10-2026','01GTGT-khbs-annex12-remove-M10-2026','01GTGT-khbs-annex12-only-M10-2026','01NTNN-NCCNN-khbs-add-row-M10-2026','01NTNN-khbs-remove-row-M09-2026','01NTNN-NCCNN-khbs-rekey-contract-M10-2026','01NTNN-khbs-rekey-date-M09-2026','01NTNN-NCCNN-khbs-occurrence-D15-10-2026','03NTNN-khbs-add-row-M09-2026','01TCKT-310-khbs-add-row-hop-tac-kd-Q4-2026','01TCKT-310-khbs-remove-row-hop-tac-kd-Q4-2026','01TCKT-310-khbs-table-only-hop-tac-kd-Q4-2026','01TCKT-310-khbs-occurrence-D15-10-2026','05KK-PBT-khbs-add-row-Q3-2026','05KK-PBT-khbs-add-annex-Q3-2026','05KK-TT89-PBT-khbs-Q4-2026','05KK-PBT-khbs-only-Q3-2026','01NTNN-khbs-occurrence-D20-09-2026','03NTNN-khbs-rekey-rate-M09-2026','03NTNN-khbs-rekey-contract-M09-2026','03NTNN-khbs-occurrence-D20-10-2026','03TNDN-annex034-one-country-Y2026','03TNDN-annex034-two-countries-Y2026','03TNDN-annex034-capped-Y2026','03TNDN-annex038-two-sites-Y2026','03TNDN-annex038-head-office-Y2026','03TNDN-annex038-rounding-Y2026','03TNDN-annex033a-cung-tinh-Y2026','03TNDN-annex033a-khac-tinh-Y2026','03TNDN-khbs-increase-Y2026','03TNDN-khbs-annex-values-Y2026','03TNDN-khbs-rate-change-Y2026','03TNDN-khbs-header-industry-Y2026','03TNDN-khbs-annex034-Y2026')){throw 'invalid'}
  if(($value['webCaseEditCount'] -isnot [int] -and $value['webCaseEditCount'] -isnot [long]) -or $value['webCaseEditCount'] -lt 0 -or $value['webCaseEditCount'] -gt 3){throw 'invalid'}
  if(($value['gtgtCaseMoneyCount'] -isnot [int] -and $value['gtgtCaseMoneyCount'] -isnot [long]) -or $value['gtgtCaseMoneyCount'] -lt 0 -or $value['gtgtCaseMoneyCount'] -gt 27){throw 'invalid'}
  if(($value['gtgtCaseMismatchMask'] -isnot [int] -and $value['gtgtCaseMismatchMask'] -isnot [long]) -or $value['gtgtCaseMismatchMask'] -lt 0 -or $value['gtgtCaseMismatchMask'] -gt 134217727){throw 'invalid'}
  if(($value['gtgtCaseNonzeroMask'] -isnot [int] -and $value['gtgtCaseNonzeroMask'] -isnot [long]) -or $value['gtgtCaseNonzeroMask'] -lt 0 -or $value['gtgtCaseNonzeroMask'] -gt 134217727){throw 'invalid'}
  if($value['declarationMenuClicked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationMenuClicked'] -cne $false){throw 'invalid'}
  if($value['declarationPeriodObserved'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationPeriodObserved'] -cne $false){throw 'invalid'}
  if($value['declarationPeriodMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationPeriodMatched'] -cne $false){throw 'invalid'}
  if($value['declarationAnnexMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexMatched'] -cne $false){throw 'invalid'}
  if($value['declarationSheetObserved'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationSheetObserved'] -cne $false){throw 'invalid'}
  if($value['declarationIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationIdentityMatched'] -cne $false){throw 'invalid'}
  if($value['declarationSourcePinsMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationSourcePinsMatched'] -cne $false){throw 'invalid'}
  if($value['declarationImportSheetMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationImportSheetMatched'] -cne $false){throw 'invalid'}
  if($value['declarationSchemaValid'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationSchemaValid'] -cne $false){throw 'invalid'}
  if($value['declarationServiceIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationServiceIdentityMatched'] -cne $false){throw 'invalid'}
  if($value['declarationCreationDateValid'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationCreationDateValid'] -cne $false){throw 'invalid'}
  if($value['declarationTreeMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeMatched'] -cne $false){throw 'invalid'}
  if($value['declarationPeriodRefusalTextMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationPeriodRefusalTextMatched'] -cne $false){throw 'invalid'}
  if(($value['declarationPeriodRejectedMessageId'] -isnot [int] -and $value['declarationPeriodRejectedMessageId'] -isnot [long]) -or $value['declarationPeriodRejectedMessageId'] -lt 0 -or $value['declarationPeriodRejectedMessageId'] -gt 9999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationPeriodRejectedMessageId'] -cne 0){throw 'invalid'}
  if(($value['declarationPeriodInfoMessageId'] -isnot [int] -and $value['declarationPeriodInfoMessageId'] -isnot [long]) -or $value['declarationPeriodInfoMessageId'] -lt 0 -or $value['declarationPeriodInfoMessageId'] -gt 699){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationPeriodInfoMessageId'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnexSelectedCount'] -isnot [int] -and $value['declarationAnnexSelectedCount'] -isnot [long]) -or $value['declarationAnnexSelectedCount'] -lt 0 -or $value['declarationAnnexSelectedCount'] -gt 16){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexSelectedCount'] -cne 0){throw 'invalid'}
  if(($value['declarationSheetCount'] -isnot [int] -and $value['declarationSheetCount'] -isnot [long]) -or $value['declarationSheetCount'] -lt 0 -or $value['declarationSheetCount'] -gt 64){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationSheetCount'] -cne 0){throw 'invalid'}
  if(($value['declarationCellCheckCount'] -isnot [int] -and $value['declarationCellCheckCount'] -isnot [long]) -or $value['declarationCellCheckCount'] -lt 0 -or $value['declarationCellCheckCount'] -gt 24){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationCellCheckCount'] -cne 0){throw 'invalid'}
  if(($value['declarationCellMismatchMask'] -isnot [int] -and $value['declarationCellMismatchMask'] -isnot [long]) -or $value['declarationCellMismatchMask'] -lt 0 -or $value['declarationCellMismatchMask'] -gt 16777215){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationCellMismatchMask'] -cne 0){throw 'invalid'}
  if(($value['declarationCellLockedMask'] -isnot [int] -and $value['declarationCellLockedMask'] -isnot [long]) -or $value['declarationCellLockedMask'] -lt 0 -or $value['declarationCellLockedMask'] -gt 16777215){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationCellLockedMask'] -cne 0){throw 'invalid'}
  if(($value['declarationCellZeroMask'] -isnot [int] -and $value['declarationCellZeroMask'] -isnot [long]) -or $value['declarationCellZeroMask'] -lt 0 -or $value['declarationCellZeroMask'] -gt 16777215){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationCellZeroMask'] -cne 0){throw 'invalid'}
  if(($value['declarationXmlCheckCount'] -isnot [int] -and $value['declarationXmlCheckCount'] -isnot [long]) -or $value['declarationXmlCheckCount'] -lt 0 -or $value['declarationXmlCheckCount'] -gt 24){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationXmlCheckCount'] -cne 0){throw 'invalid'}
  if(($value['declarationXmlMismatchMask'] -isnot [int] -and $value['declarationXmlMismatchMask'] -isnot [long]) -or $value['declarationXmlMismatchMask'] -lt 0 -or $value['declarationXmlMismatchMask'] -gt 16777215){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationXmlMismatchMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeMismatchMask'] -isnot [int] -and $value['declarationTreeMismatchMask'] -isnot [long]) -or $value['declarationTreeMismatchMask'] -lt 0 -or $value['declarationTreeMismatchMask'] -gt 63){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeMismatchMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeLeafCount'] -isnot [int] -and $value['declarationTreeLeafCount'] -isnot [long]) -or $value['declarationTreeLeafCount'] -lt 0 -or $value['declarationTreeLeafCount'] -gt 4096){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeLeafCount'] -cne 0){throw 'invalid'}
  if(($value['declarationInvalidSheetMask'] -isnot [int] -and $value['declarationInvalidSheetMask'] -isnot [long]) -or $value['declarationInvalidSheetMask'] -lt 0 -or $value['declarationInvalidSheetMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationInvalidSheetMask'] -cne 0){throw 'invalid'}
  if(($value['declarationInvalidCellCount'] -isnot [int] -and $value['declarationInvalidCellCount'] -isnot [long]) -or $value['declarationInvalidCellCount'] -lt 0 -or $value['declarationInvalidCellCount'] -gt 4096){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationInvalidCellCount'] -cne 0){throw 'invalid'}
  if(($value['declarationInvalidCell1'] -isnot [int] -and $value['declarationInvalidCell1'] -isnot [long]) -or $value['declarationInvalidCell1'] -lt 0 -or $value['declarationInvalidCell1'] -gt 16999999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationInvalidCell1'] -cne 0){throw 'invalid'}
  if(($value['declarationInvalidCell2'] -isnot [int] -and $value['declarationInvalidCell2'] -isnot [long]) -or $value['declarationInvalidCell2'] -lt 0 -or $value['declarationInvalidCell2'] -gt 16999999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationInvalidCell2'] -cne 0){throw 'invalid'}
  if(($value['declarationInvalidCell3'] -isnot [int] -and $value['declarationInvalidCell3'] -isnot [long]) -or $value['declarationInvalidCell3'] -lt 0 -or $value['declarationInvalidCell3'] -gt 16999999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationInvalidCell3'] -cne 0){throw 'invalid'}
  if(($value['declarationInvalidCell4'] -isnot [int] -and $value['declarationInvalidCell4'] -isnot [long]) -or $value['declarationInvalidCell4'] -lt 0 -or $value['declarationInvalidCell4'] -gt 16999999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationInvalidCell4'] -cne 0){throw 'invalid'}
  if($value['declarationEntryMethodPinsMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryMethodPinsMatched'] -cne $false){throw 'invalid'}
  if($value['declarationEntryCatalogueMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryCatalogueMatched'] -cne $false){throw 'invalid'}
  if($value['declarationEntryChoiceMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryChoiceMatched'] -cne $false){throw 'invalid'}
  if($value['declarationEntryLocksMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryLocksMatched'] -cne $false){throw 'invalid'}
  if($value['declarationEntryRowsMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryRowsMatched'] -cne $false){throw 'invalid'}
  if($value['declarationEntryValuesMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryValuesMatched'] -cne $false){throw 'invalid'}
  if($value['declarationEntrySignerMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntrySignerMatched'] -cne $false){throw 'invalid'}
  if($value['declarationEntrySigningDateLocked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntrySigningDateLocked'] -cne $false){throw 'invalid'}
  if($value['declarationEntrySheetMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntrySheetMatched'] -cne $false){throw 'invalid'}
  if(($value['declarationEntryPlannedCount'] -isnot [int] -and $value['declarationEntryPlannedCount'] -isnot [long]) -or $value['declarationEntryPlannedCount'] -lt 0 -or $value['declarationEntryPlannedCount'] -gt 30){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryPlannedCount'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryActionCount'] -isnot [int] -and $value['declarationEntryActionCount'] -isnot [long]) -or $value['declarationEntryActionCount'] -lt 0 -or $value['declarationEntryActionCount'] -gt 30){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryActionCount'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryFailureCode'] -isnot [int] -and $value['declarationEntryFailureCode'] -isnot [long]) -or $value['declarationEntryFailureCode'] -lt 0 -or $value['declarationEntryFailureCode'] -gt 31){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryFailureCode'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryMethodPinMask'] -isnot [int] -and $value['declarationEntryMethodPinMask'] -isnot [long]) -or $value['declarationEntryMethodPinMask'] -lt 0 -or $value['declarationEntryMethodPinMask'] -gt 1073741823){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryMethodPinMask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryLockBeforeMask'] -isnot [int] -and $value['declarationEntryLockBeforeMask'] -isnot [long]) -or $value['declarationEntryLockBeforeMask'] -lt 0 -or $value['declarationEntryLockBeforeMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryLockBeforeMask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryLockAfterMask'] -isnot [int] -and $value['declarationEntryLockAfterMask'] -isnot [long]) -or $value['declarationEntryLockAfterMask'] -lt 0 -or $value['declarationEntryLockAfterMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryLockAfterMask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryLockFinalMask'] -isnot [int] -and $value['declarationEntryLockFinalMask'] -isnot [long]) -or $value['declarationEntryLockFinalMask'] -lt 0 -or $value['declarationEntryLockFinalMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryLockFinalMask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryRowsBefore'] -isnot [int] -and $value['declarationEntryRowsBefore'] -isnot [long]) -or $value['declarationEntryRowsBefore'] -lt 0 -or $value['declarationEntryRowsBefore'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryRowsBefore'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryRowsAfter'] -isnot [int] -and $value['declarationEntryRowsAfter'] -isnot [long]) -or $value['declarationEntryRowsAfter'] -lt 0 -or $value['declarationEntryRowsAfter'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryRowsAfter'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryRowInsertCount'] -isnot [int] -and $value['declarationEntryRowInsertCount'] -isnot [long]) -or $value['declarationEntryRowInsertCount'] -lt 0 -or $value['declarationEntryRowInsertCount'] -gt 4){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryRowInsertCount'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryMismatchMask'] -isnot [int] -and $value['declarationEntryMismatchMask'] -isnot [long]) -or $value['declarationEntryMismatchMask'] -lt 0 -or $value['declarationEntryMismatchMask'] -gt 1073741823){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryMismatchMask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryLockedMask'] -isnot [int] -and $value['declarationEntryLockedMask'] -isnot [long]) -or $value['declarationEntryLockedMask'] -lt 0 -or $value['declarationEntryLockedMask'] -gt 1073741823){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryLockedMask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryCellTypeMismatchMask'] -isnot [int] -and $value['declarationEntryCellTypeMismatchMask'] -isnot [long]) -or $value['declarationEntryCellTypeMismatchMask'] -lt 0 -or $value['declarationEntryCellTypeMismatchMask'] -gt 1073741823){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryCellTypeMismatchMask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryCombo1Mask'] -isnot [int] -and $value['declarationEntryCombo1Mask'] -isnot [long]) -or $value['declarationEntryCombo1Mask'] -lt 0 -or $value['declarationEntryCombo1Mask'] -gt 2047){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryCombo1Mask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryCombo2Mask'] -isnot [int] -and $value['declarationEntryCombo2Mask'] -isnot [long]) -or $value['declarationEntryCombo2Mask'] -lt 0 -or $value['declarationEntryCombo2Mask'] -gt 2047){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryCombo2Mask'] -cne 0){throw 'invalid'}
  if(($value['declarationEntryDateTextMask'] -isnot [int] -and $value['declarationEntryDateTextMask'] -isnot [long]) -or $value['declarationEntryDateTextMask'] -lt 0 -or $value['declarationEntryDateTextMask'] -gt 1073741823){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationEntryDateTextMask'] -cne 0){throw 'invalid'}
  if($value['declarationTickMethodPinsMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickMethodPinsMatched'] -cne $false){throw 'invalid'}
  if($value['declarationTickEditsMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickEditsMatched'] -cne $false){throw 'invalid'}
  if($value['declarationTickTicksMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickTicksMatched'] -cne $false){throw 'invalid'}
  if($value['declarationTickReadbackMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickReadbackMatched'] -cne $false){throw 'invalid'}
  if(($value['declarationTickPlannedCount'] -isnot [int] -and $value['declarationTickPlannedCount'] -isnot [long]) -or $value['declarationTickPlannedCount'] -lt 0 -or $value['declarationTickPlannedCount'] -gt 8){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickPlannedCount'] -cne 0){throw 'invalid'}
  if(($value['declarationTickActionCount'] -isnot [int] -and $value['declarationTickActionCount'] -isnot [long]) -or $value['declarationTickActionCount'] -lt 0 -or $value['declarationTickActionCount'] -gt 8){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickActionCount'] -cne 0){throw 'invalid'}
  if(($value['declarationTickFailureCode'] -isnot [int] -and $value['declarationTickFailureCode'] -isnot [long]) -or $value['declarationTickFailureCode'] -lt 0 -or $value['declarationTickFailureCode'] -gt 31){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickFailureCode'] -cne 0){throw 'invalid'}
  if(($value['declarationTickMethodPinMask'] -isnot [int] -and $value['declarationTickMethodPinMask'] -isnot [long]) -or $value['declarationTickMethodPinMask'] -lt 0 -or $value['declarationTickMethodPinMask'] -gt 1073741823){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickMethodPinMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickMismatchMask'] -isnot [int] -and $value['declarationTickMismatchMask'] -isnot [long]) -or $value['declarationTickMismatchMask'] -lt 0 -or $value['declarationTickMismatchMask'] -gt 255){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickMismatchMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickReadbackMask'] -isnot [int] -and $value['declarationTickReadbackMask'] -isnot [long]) -or $value['declarationTickReadbackMask'] -lt 0 -or $value['declarationTickReadbackMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickReadbackMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickComboMask'] -isnot [int] -and $value['declarationTickComboMask'] -isnot [long]) -or $value['declarationTickComboMask'] -lt 0 -or $value['declarationTickComboMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickComboMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickComboListCount'] -isnot [int] -and $value['declarationTickComboListCount'] -isnot [long]) -or $value['declarationTickComboListCount'] -lt 0 -or $value['declarationTickComboListCount'] -gt 4096){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickComboListCount'] -cne 0){throw 'invalid'}
  if(($value['declarationTickComboOpenMask'] -isnot [int] -and $value['declarationTickComboOpenMask'] -isnot [long]) -or $value['declarationTickComboOpenMask'] -lt 0 -or $value['declarationTickComboOpenMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickComboOpenMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickEntryMask'] -isnot [int] -and $value['declarationTickEntryMask'] -isnot [long]) -or $value['declarationTickEntryMask'] -lt 0 -or $value['declarationTickEntryMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickEntryMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickEntryStartOffset'] -isnot [int] -and $value['declarationTickEntryStartOffset'] -isnot [long]) -or $value['declarationTickEntryStartOffset'] -lt 0 -or $value['declarationTickEntryStartOffset'] -gt 255){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickEntryStartOffset'] -cne 0){throw 'invalid'}
  if(($value['declarationTickEntryKeyOffset'] -isnot [int] -and $value['declarationTickEntryKeyOffset'] -isnot [long]) -or $value['declarationTickEntryKeyOffset'] -lt 0 -or $value['declarationTickEntryKeyOffset'] -gt 255){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickEntryKeyOffset'] -cne 0){throw 'invalid'}
  if(($value['declarationTickLockShape'] -isnot [int] -and $value['declarationTickLockShape'] -isnot [long]) -or $value['declarationTickLockShape'] -lt 0 -or $value['declarationTickLockShape'] -gt 255){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickLockShape'] -cne 0){throw 'invalid'}
  if(($value['declarationTickRefreshMask'] -isnot [int] -and $value['declarationTickRefreshMask'] -isnot [long]) -or $value['declarationTickRefreshMask'] -lt 0 -or $value['declarationTickRefreshMask'] -gt 1023){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickRefreshMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickRefreshRowOffset'] -isnot [int] -and $value['declarationTickRefreshRowOffset'] -isnot [long]) -or $value['declarationTickRefreshRowOffset'] -lt 0 -or $value['declarationTickRefreshRowOffset'] -gt 1023){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickRefreshRowOffset'] -cne 0){throw 'invalid'}
  if(($value['declarationTickGuardMask'] -isnot [int] -and $value['declarationTickGuardMask'] -isnot [long]) -or $value['declarationTickGuardMask'] -lt 0 -or $value['declarationTickGuardMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickGuardMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTickListSelectMask'] -isnot [int] -and $value['declarationTickListSelectMask'] -isnot [long]) -or $value['declarationTickListSelectMask'] -lt 0 -or $value['declarationTickListSelectMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTickListSelectMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeAttributeMask'] -isnot [int] -and $value['declarationTreeAttributeMask'] -isnot [long]) -or $value['declarationTreeAttributeMask'] -lt 0 -or $value['declarationTreeAttributeMask'] -gt 7){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeAttributeMask'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeTextMismatchCount'] -isnot [int] -and $value['declarationTreeTextMismatchCount'] -isnot [long]) -or $value['declarationTreeTextMismatchCount'] -lt 0 -or $value['declarationTreeTextMismatchCount'] -gt 4096){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeTextMismatchCount'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeFirstMismatchOrdinal'] -isnot [int] -and $value['declarationTreeFirstMismatchOrdinal'] -isnot [long]) -or $value['declarationTreeFirstMismatchOrdinal'] -lt 0 -or $value['declarationTreeFirstMismatchOrdinal'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeFirstMismatchOrdinal'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeFirstMismatchKind'] -isnot [int] -and $value['declarationTreeFirstMismatchKind'] -isnot [long]) -or $value['declarationTreeFirstMismatchKind'] -lt 0 -or $value['declarationTreeFirstMismatchKind'] -gt 7){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeFirstMismatchKind'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeMismatch1'] -isnot [int] -and $value['declarationTreeMismatch1'] -isnot [long]) -or $value['declarationTreeMismatch1'] -lt 0 -or $value['declarationTreeMismatch1'] -gt 6553599){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeMismatch1'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeMismatch2'] -isnot [int] -and $value['declarationTreeMismatch2'] -isnot [long]) -or $value['declarationTreeMismatch2'] -lt 0 -or $value['declarationTreeMismatch2'] -gt 6553599){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeMismatch2'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeMismatch3'] -isnot [int] -and $value['declarationTreeMismatch3'] -isnot [long]) -or $value['declarationTreeMismatch3'] -lt 0 -or $value['declarationTreeMismatch3'] -gt 6553599){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeMismatch3'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeMismatch4'] -isnot [int] -and $value['declarationTreeMismatch4'] -isnot [long]) -or $value['declarationTreeMismatch4'] -lt 0 -or $value['declarationTreeMismatch4'] -gt 6553599){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeMismatch4'] -cne 0){throw 'invalid'}
  if(($value['declarationTreeFirstTextShape'] -isnot [int] -and $value['declarationTreeFirstTextShape'] -isnot [long]) -or $value['declarationTreeFirstTextShape'] -lt 0 -or $value['declarationTreeFirstTextShape'] -gt 16383){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationTreeFirstTextShape'] -cne 0){throw 'invalid'}
  if(($value['declarationUiWaitMask'] -isnot [int] -and $value['declarationUiWaitMask'] -isnot [long]) -or $value['declarationUiWaitMask'] -lt 0 -or $value['declarationUiWaitMask'] -gt 4095){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationUiWaitMask'] -cne 0){throw 'invalid'}
  if(($value['declarationUiWaitSeconds'] -isnot [int] -and $value['declarationUiWaitSeconds'] -isnot [long]) -or $value['declarationUiWaitSeconds'] -lt 0 -or $value['declarationUiWaitSeconds'] -gt 255){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationUiWaitSeconds'] -cne 0){throw 'invalid'}
  if(($value['declarationUiForegroundKind'] -isnot [int] -and $value['declarationUiForegroundKind'] -isnot [long]) -or $value['declarationUiForegroundKind'] -lt 0 -or $value['declarationUiForegroundKind'] -gt 8){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationUiForegroundKind'] -cne 0){throw 'invalid'}
  if(($value['declarationUiVisibleForms'] -isnot [int] -and $value['declarationUiVisibleForms'] -isnot [long]) -or $value['declarationUiVisibleForms'] -lt 0 -or $value['declarationUiVisibleForms'] -gt 64){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationUiVisibleForms'] -cne 0){throw 'invalid'}
  if(($value['declarationUiStallSeconds'] -isnot [int] -and $value['declarationUiStallSeconds'] -isnot [long]) -or $value['declarationUiStallSeconds'] -lt 0 -or $value['declarationUiStallSeconds'] -gt 255){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationUiStallSeconds'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnexListMask'] -isnot [int] -and $value['declarationAnnexListMask'] -isnot [long]) -or $value['declarationAnnexListMask'] -lt 0 -or $value['declarationAnnexListMask'] -gt 8191){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexListMask'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnexListRows'] -isnot [int] -and $value['declarationAnnexListRows'] -isnot [long]) -or $value['declarationAnnexListRows'] -lt 0 -or $value['declarationAnnexListRows'] -gt 512){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexListRows'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnexListTickedBefore'] -isnot [int] -and $value['declarationAnnexListTickedBefore'] -isnot [long]) -or $value['declarationAnnexListTickedBefore'] -lt 0 -or $value['declarationAnnexListTickedBefore'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexListTickedBefore'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnexListLockedBefore'] -isnot [int] -and $value['declarationAnnexListLockedBefore'] -isnot [long]) -or $value['declarationAnnexListLockedBefore'] -lt 0 -or $value['declarationAnnexListLockedBefore'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexListLockedBefore'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnexListTickedAfter'] -isnot [int] -and $value['declarationAnnexListTickedAfter'] -isnot [long]) -or $value['declarationAnnexListTickedAfter'] -lt 0 -or $value['declarationAnnexListTickedAfter'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexListTickedAfter'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnexListActions'] -isnot [int] -and $value['declarationAnnexListActions'] -isnot [long]) -or $value['declarationAnnexListActions'] -lt 0 -or $value['declarationAnnexListActions'] -gt 16){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnexListActions'] -cne 0){throw 'invalid'}
  if(($value['declarationPeriodShapeMask'] -isnot [int] -and $value['declarationPeriodShapeMask'] -isnot [long]) -or $value['declarationPeriodShapeMask'] -lt 0 -or $value['declarationPeriodShapeMask'] -gt 32767){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationPeriodShapeMask'] -cne 0){throw 'invalid'}
  if(($value['declarationPeriodGeographyMask'] -isnot [int] -and $value['declarationPeriodGeographyMask'] -isnot [long]) -or $value['declarationPeriodGeographyMask'] -lt 0 -or $value['declarationPeriodGeographyMask'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationPeriodGeographyMask'] -cne 0){throw 'invalid'}
  if($value['controlKinds'] -isnot [Collections.IDictionary]){throw 'invalid'}
  if($value['realTaxpayerDataUsed'] -isnot [bool]){throw 'invalid'}
  if(($true) -and $value['realTaxpayerDataUsed'] -cne $false){throw 'invalid'}
  if($value['runtimeRoundTrip'] -isnot [bool]){throw 'invalid'}
  if(($true) -and $value['runtimeRoundTrip'] -cne $false){throw 'invalid'}
  if($value['webSigningDateEdited'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['webSigningDateEdited'] -cne $false){throw 'invalid'}
  if($value['webSigningDateReady'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['webSigningDateReady'] -cne $false){throw 'invalid'}
  if($value['webSigningDateLocked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['webSigningDateLocked'] -cne $false){throw 'invalid'}
  if(($value['webSigningDateCellKind'] -isnot [int] -and $value['webSigningDateCellKind'] -isnot [long]) -or $value['webSigningDateCellKind'] -lt 0 -or $value['webSigningDateCellKind'] -gt 4){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-web-import-inspect')) -and $value['webSigningDateCellKind'] -cne 0){throw 'invalid'}
  if($value['annex12LifecycleMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-row-inspect')) -and $value['annex12LifecycleMatched'] -cne $false){throw 'invalid'}
  if(($value['annex12LifecycleActionCount'] -isnot [int] -and $value['annex12LifecycleActionCount'] -isnot [long]) -or $value['annex12LifecycleActionCount'] -lt 0 -or $value['annex12LifecycleActionCount'] -gt 9){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-row-inspect')) -and $value['annex12LifecycleActionCount'] -cne 0){throw 'invalid'}
  if(($value['annex12LifecycleEditCount'] -isnot [int] -and $value['annex12LifecycleEditCount'] -isnot [long]) -or $value['annex12LifecycleEditCount'] -lt 0 -or $value['annex12LifecycleEditCount'] -gt 1){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-row-inspect')) -and $value['annex12LifecycleEditCount'] -cne 0){throw 'invalid'}
  if(($value['annex12LifecycleObservedMask'] -isnot [int] -and $value['annex12LifecycleObservedMask'] -isnot [long]) -or $value['annex12LifecycleObservedMask'] -lt 0 -or $value['annex12LifecycleObservedMask'] -gt 1023){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-annex12-row-inspect')) -and $value['annex12LifecycleObservedMask'] -cne 0){throw 'invalid'}
  if($value['khbsDateTyped'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsDateTyped'] -cne $false){throw 'invalid'}
  if($value['khbsPeriodMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsPeriodMatched'] -cne $false){throw 'invalid'}
  if($value['khbsImportInvoked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsImportInvoked'] -cne $false){throw 'invalid'}
  if($value['khbsImportSucceeded'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsImportSucceeded'] -cne $false){throw 'invalid'}
  if($value['khbsImportPathMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsImportPathMatched'] -cne $false){throw 'invalid'}
  if($value['khbsSummaryInvoked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsSummaryInvoked'] -cne $false){throw 'invalid'}
  if($value['khbsSummaryAcknowledged'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsSummaryAcknowledged'] -cne $false){throw 'invalid'}
  if($value['khbsExportInvoked'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsExportInvoked'] -cne $false){throw 'invalid'}
  if($value['khbsExportSchemaPinnedVerified'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsExportSchemaPinnedVerified'] -cne $false){throw 'invalid'}
  if($value['khbsExportSucceeded'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsExportSucceeded'] -cne $false){throw 'invalid'}
  if($value['khbsIdentityMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsIdentityMatched'] -cne $false){throw 'invalid'}
  if($value['khbsCreationDateValid'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsCreationDateValid'] -cne $false){throw 'invalid'}
  if($value['khbsTreeMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsTreeMatched'] -cne $false){throw 'invalid'}
  if($value['khbsOriginalMoneyMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsOriginalMoneyMatched'] -cne $false){throw 'invalid'}
  if($value['khbsSavedMoneyMatched'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsSavedMoneyMatched'] -cne $false){throw 'invalid'}
  if($value['khbsDirtyAfterSave'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsDirtyAfterSave'] -cne $false){throw 'invalid'}
  if($value['khbsDiscardPromptAnswered'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsDiscardPromptAnswered'] -cne $false){throw 'invalid'}
  if($value['khbsPriorImportSucceeded'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsPriorImportSucceeded'] -cne $false){throw 'invalid'}
  if($value['khbsPriorSummaryAcknowledged'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsPriorSummaryAcknowledged'] -cne $false){throw 'invalid'}
  if($value['khbsPriorSaveAcknowledged'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsPriorSaveAcknowledged'] -cne $false){throw 'invalid'}
  if($value['khbsPriorFileSaved'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsPriorFileSaved'] -cne $false){throw 'invalid'}
  if($value['khbsRound2Opened'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsRound2Opened'] -cne $false){throw 'invalid'}
  if(($value['khbsImportMessageId'] -isnot [int] -and $value['khbsImportMessageId'] -isnot [long]) -or $value['khbsImportMessageId'] -lt 0 -or $value['khbsImportMessageId'] -gt 9999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsImportMessageId'] -cne 0){throw 'invalid'}
  if(($value['khbsSummaryMessageId'] -isnot [int] -and $value['khbsSummaryMessageId'] -isnot [long]) -or $value['khbsSummaryMessageId'] -lt 0 -or $value['khbsSummaryMessageId'] -gt 9999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsSummaryMessageId'] -cne 0){throw 'invalid'}
  if(($value['khbsExportMessageId'] -isnot [int] -and $value['khbsExportMessageId'] -isnot [long]) -or $value['khbsExportMessageId'] -lt 0 -or $value['khbsExportMessageId'] -gt 9999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsExportMessageId'] -cne 0){throw 'invalid'}
  if(($value['khbsLeafCount'] -isnot [int] -and $value['khbsLeafCount'] -isnot [long]) -or $value['khbsLeafCount'] -lt 0 -or $value['khbsLeafCount'] -gt 4096){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsLeafCount'] -cne 0){throw 'invalid'}
  if(($value['khbsMismatchMask'] -isnot [int] -and $value['khbsMismatchMask'] -isnot [long]) -or $value['khbsMismatchMask'] -lt 0 -or $value['khbsMismatchMask'] -gt 255){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsMismatchMask'] -cne 0){throw 'invalid'}
  if(($value['khbsFirstDifferenceOrdinal'] -isnot [int] -and $value['khbsFirstDifferenceOrdinal'] -isnot [long]) -or $value['khbsFirstDifferenceOrdinal'] -lt 0 -or $value['khbsFirstDifferenceOrdinal'] -gt 4096){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsFirstDifferenceOrdinal'] -cne 0){throw 'invalid'}
  if(($value['khbsExportBytes'] -isnot [int] -and $value['khbsExportBytes'] -isnot [long]) -or $value['khbsExportBytes'] -lt 0 -or $value['khbsExportBytes'] -gt 262144){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsExportBytes'] -cne 0){throw 'invalid'}
  if(($value['khbsOpenMainState'] -isnot [int] -and $value['khbsOpenMainState'] -isnot [long]) -or $value['khbsOpenMainState'] -lt 0 -or $value['khbsOpenMainState'] -gt 3){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsOpenMainState'] -cne 0){throw 'invalid'}
  if(($value['khbsPostSaveWaitMask'] -isnot [int] -and $value['khbsPostSaveWaitMask'] -isnot [long]) -or $value['khbsPostSaveWaitMask'] -lt 0 -or $value['khbsPostSaveWaitMask'] -gt 127){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsPostSaveWaitMask'] -cne 0){throw 'invalid'}
  if(($value['khbsRound'] -isnot [int] -and $value['khbsRound'] -isnot [long]) -or $value['khbsRound'] -lt 0 -or $value['khbsRound'] -gt 2){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsRound'] -cne 0){throw 'invalid'}
  if(($value['khbsPriorSaveMessageId'] -isnot [int] -and $value['khbsPriorSaveMessageId'] -isnot [long]) -or $value['khbsPriorSaveMessageId'] -lt 0 -or $value['khbsPriorSaveMessageId'] -gt 9999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsPriorSaveMessageId'] -cne 0){throw 'invalid'}
  if($value['khbsExportSha256'] -isnot [string] -or ($value['khbsExportSha256'] -cne '' -and $value['khbsExportSha256'] -cnotmatch '\A[0-9a-f]{64}\z')){throw 'invalid'}
  if(($ExpectedMode -cnotin @('gtgt-amendment-khbs-inspect')) -and $value['khbsExportSha256'] -cne ''){throw 'invalid'}
  if($value['declarationKhbsPromptAnswered'] -isnot [bool]){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-amendment-khbs-inspect')) -and $value['declarationKhbsPromptAnswered'] -cne $false){throw 'invalid'}
  if(($value['declarationKhbsRound'] -isnot [int] -and $value['declarationKhbsRound'] -isnot [long]) -or $value['declarationKhbsRound'] -lt 0 -or $value['declarationKhbsRound'] -gt 2){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-amendment-khbs-inspect')) -and $value['declarationKhbsRound'] -cne 0){throw 'invalid'}
  if(($value['declarationKhbsStepMask'] -isnot [int] -and $value['declarationKhbsStepMask'] -isnot [long]) -or $value['declarationKhbsStepMask'] -lt 0 -or $value['declarationKhbsStepMask'] -gt 4095){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-amendment-khbs-inspect')) -and $value['declarationKhbsStepMask'] -cne 0){throw 'invalid'}
  if(($value['declarationKhbsMessageId'] -isnot [int] -and $value['declarationKhbsMessageId'] -isnot [long]) -or $value['declarationKhbsMessageId'] -lt 0 -or $value['declarationKhbsMessageId'] -gt 9999){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-amendment-khbs-inspect')) -and $value['declarationKhbsMessageId'] -cne 0){throw 'invalid'}
  if(($value['declarationKhbsEntryShape'] -isnot [int] -and $value['declarationKhbsEntryShape'] -isnot [long]) -or $value['declarationKhbsEntryShape'] -lt 0 -or $value['declarationKhbsEntryShape'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-amendment-khbs-inspect')) -and $value['declarationKhbsEntryShape'] -cne 0){throw 'invalid'}
  if(($value['declarationKhbsEntryLengths'] -isnot [int] -and $value['declarationKhbsEntryLengths'] -isnot [long]) -or $value['declarationKhbsEntryLengths'] -lt 0 -or $value['declarationKhbsEntryLengths'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-amendment-khbs-inspect')) -and $value['declarationKhbsEntryLengths'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnex12ImportPathMask'] -isnot [int] -and $value['declarationAnnex12ImportPathMask'] -isnot [long]) -or $value['declarationAnnex12ImportPathMask'] -lt 0 -or $value['declarationAnnex12ImportPathMask'] -gt 63){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnex12ImportPathMask'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnex12TableShape'] -isnot [int] -and $value['declarationAnnex12TableShape'] -isnot [long]) -or $value['declarationAnnex12TableShape'] -lt 0 -or $value['declarationAnnex12TableShape'] -gt 65535){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnex12TableShape'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnex12HeaderMask'] -isnot [int] -and $value['declarationAnnex12HeaderMask'] -isnot [long]) -or $value['declarationAnnex12HeaderMask'] -lt 0 -or $value['declarationAnnex12HeaderMask'] -gt 4095){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnex12HeaderMask'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnex12CellZeroMask'] -isnot [int] -and $value['declarationAnnex12CellZeroMask'] -isnot [long]) -or $value['declarationAnnex12CellZeroMask'] -lt 0 -or $value['declarationAnnex12CellZeroMask'] -gt 16777215){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnex12CellZeroMask'] -cne 0){throw 'invalid'}
  if(($value['declarationAnnex12TotalMask'] -isnot [int] -and $value['declarationAnnex12TotalMask'] -isnot [long]) -or $value['declarationAnnex12TotalMask'] -lt 0 -or $value['declarationAnnex12TotalMask'] -gt 8191){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-web-import-inspect','declaration-amendment-khbs-inspect')) -and $value['declarationAnnex12TotalMask'] -cne 0){throw 'invalid'}
  if(($value['declarationKhbsAnnexStateMask'] -isnot [int] -and $value['declarationKhbsAnnexStateMask'] -isnot [long]) -or $value['declarationKhbsAnnexStateMask'] -lt 0 -or $value['declarationKhbsAnnexStateMask'] -gt 1023){throw 'invalid'}
  if(($ExpectedMode -cnotin @('declaration-amendment-khbs-inspect')) -and $value['declarationKhbsAnnexStateMask'] -cne 0){throw 'invalid'}
  if($value.mode -cne $ExpectedMode){throw 'invalid'}
  # END GENERATED RESULT CONTRACT
  if($value.annex12NumericSnapshots -isnot [string] -or $value.annex12NumericSnapshots.Length -gt 4096){throw 'invalid'}
  if($value.annex12NumericSnapshots -cne ''){
   $parts=$value.annex12NumericSnapshots.Split(';')
   if($parts.Count -ne $value.annex12NumericCaseCount -or $parts.Count -gt 3){throw 'invalid'}
   foreach($part in $parts){$numbers=$part.Split(',');if($numbers.Count -ne 12){throw 'invalid'};foreach($number in $numbers){if($number -cnotmatch '^(?:0|[1-9][0-9]{0,14})(?:\.[0-9]{1,20})?$'){throw 'invalid'};if([decimal]$number -gt 999999999999999){throw 'invalid'}}}
  }elseif($value.annex12NumericCaseCount -ne 0){throw 'invalid'}
  foreach($field in @('annex12NumericTextSnapshots','annex12NumericTypeSnapshots','annex12NumericDoubleBits')){if($value[$field] -isnot [string] -or $value[$field].Length -gt 4096){throw 'invalid'};if($value.annex12NumericCaseCount -eq 0 -and $value[$field] -cne ''){throw 'invalid'}}
  if($value.annex12NumericCaseCount -gt 0){
   $displayCases=$value.annex12NumericTextSnapshots.Split(';');$typeCases=$value.annex12NumericTypeSnapshots.Split(';');$bitCases=$value.annex12NumericDoubleBits.Split(';')
   if($displayCases.Count -ne $value.annex12NumericCaseCount -or $typeCases.Count -ne $displayCases.Count -or $bitCases.Count -ne $displayCases.Count){throw 'invalid'}
   for($caseIndex=0;$caseIndex -lt $displayCases.Count;$caseIndex++){
    $displays=$displayCases[$caseIndex].Split('|');$types=$typeCases[$caseIndex].Split('|');$bits=$bitCases[$caseIndex].Split('|')
    if($displays.Count -ne 12 -or $types.Count -ne 12 -or $bits.Count -ne 12){throw 'invalid'}
    for($cellIndex=0;$cellIndex -lt 12;$cellIndex++){
     if($displays[$cellIndex] -cnotmatch '\A[0-9,.() -]{0,64}\z' -or $types[$cellIndex] -cnotin @('double','decimal','single','integer','other')){throw 'invalid'}
     if($types[$cellIndex] -ceq 'double'){if($bits[$cellIndex] -cnotmatch '\A[0-9A-F]{16}\z'){throw 'invalid'}}elseif($bits[$cellIndex] -cne ''){throw 'invalid'}
    }
   }
  }
  if($value.amendmentOpenKhbsSheetsObserved -and ($value.amendmentOpenLoadedSheets -lt 3 -or $value.amendmentOpenKhbsRows -lt 1 -or $value.amendmentOpenKhbsColumns -lt 1 -or $value.amendmentOpenExplanationRows -lt 1 -or $value.amendmentOpenExplanationColumns -lt 1 -or -not $value.amendmentOpenSourcesMatched -or -not $value.amendmentOpenPeriodMatched)){throw 'invalid'}
  if($value.amendmentPriorFileFresh -and ($value.amendmentPriorFileBytes -lt 2 -or $value.amendmentPriorFileSha256.Length -ne 64 -or -not $value.amendmentPriorFileScopeMatched -or -not $value.amendmentPriorXmlParsed)){throw 'invalid'}
  if($value.webInputVerified -and ($value.webImportInputSha256.Length -ne 64 -or $value.webSourceSha.Length -ne 40)){throw 'invalid'}
  $kindKeys=@('form','button','combo','text','spread','other')
  if($value.controlKinds -isnot [Collections.IDictionary] -or $value.controlKinds.Count -ne $kindKeys.Count){throw 'invalid'}
  $safeKinds=[ordered]@{}
  foreach($key in $kindKeys){if(@($value.controlKinds.Keys) -cnotcontains $key -or ($value.controlKinds[$key] -isnot [int] -and $value.controlKinds[$key] -isnot [long]) -or $value.controlKinds[$key] -lt 0 -or $value.controlKinds[$key] -gt 512){throw 'invalid'};$safeKinds[$key]=[int]$value.controlKinds[$key]}
  $allowedPeriodNames=@('chkTkhaiThang','chkTKQuy','OptTKThang','OptChinhthuc','OptBosung','mskYear','mskMonth','cbbQuy','btnDongY','cmdClose','axfpsPhuLuc','cboNganhKD','chkChonPhuLucKeKhaiAll','cboCQTCuc','cboCQTChiCuc','cboTinh','cboXa')
  if($value.periodControls -isnot [Collections.IDictionary] -or $value.periodControls.Count -gt $allowedPeriodNames.Count){throw 'invalid'}
  $safePeriod=[ordered]@{}
  foreach($name in $value.periodControls.Keys){
   if($name -isnot [string] -or $name -cnotin $allowedPeriodNames){throw 'invalid'}
   $description=$value.periodControls[$name];$descriptionKeys=@('kind','visible','enabled','checkedAvailable','checked')
   if($description -isnot [Collections.IDictionary] -or $description.Count -ne 5){throw 'invalid'}
   foreach($key in $descriptionKeys){if(@($description.Keys) -cnotcontains $key){throw 'invalid'}}
   if($description.kind -isnot [string] -or $description.kind -cnotin @('spread','radio','check','masked-text','text','combo','button','other')){throw 'invalid'}
   foreach($key in @('visible','enabled','checkedAvailable','checked')){if($description[$key] -isnot [bool]){throw 'invalid'}}
   if($description.checkedAvailable -ne ($description.kind -in @('radio','check')) -or (-not $description.checkedAvailable -and $description.checked)){throw 'invalid'}
   $safePeriod[$name]=[ordered]@{kind=$description.kind;visible=$description.visible;enabled=$description.enabled;checkedAvailable=$description.checkedAvailable;checked=$description.checked}
  }
  $safe=[ordered]@{status='valid'}
  foreach($key in $keys){if($key -eq 'controlKinds'){$safe[$key]=$safeKinds}elseif($key -eq 'periodControls'){$safe[$key]=$safePeriod}else{$safe[$key]=$value[$key]}}
  return $safe
 }catch{$invalid.status='invalid';$invalid.stage='result-invalid';return $invalid}
}
