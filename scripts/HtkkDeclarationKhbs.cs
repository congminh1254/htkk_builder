// Kê khai bổ sung (KHBS) of 01/NTNN TT80 (I9), 01/NTNN, NCCNN TT89 (Y8), 05/KK-TNCN (L7, Z8) and 01/CNKD (U5) on the declaration driver, mode
// declaration-amendment-khbs-inspect (HTKK 5.8.2, non-gating; KHBS-NATIVE-CASE.md "01/NTNN"). C# 2.0 / CLR2.
// Rounds: 0 = the lần đầu C0 (I9: original "Nhập từ XML" of .web-original.xml; Y8: typed, the original import resets the
// Y8 tables), saved with the original Ghi and closed with the original Đóng; 1..n = the bổ sung, reopened from the original
// menu with Bổ sung, its lần (txtLan) and the fixed ngày lập 13/11/2026 (mskNgayLapKHBS), then imported (I9: .web-prior.xml
// for lần 1 of a lần-2 case, else .web-input.xml) or typed (Y8), summarised with the original "Tổng hợp KHBS"; the last
// round is exported with the original "Kết xuất" (shared declaration export path: readiness gate, selector, pinned KHBS
// schema, whole-tree comparison with the web B file). An intermediate bổ sung is saved and closed like C0. Only original
// buttons, editors and dialogs act; no business method, Cell.Value assignment or authored XML. Bounded fields only.
// 01/CNKD (U5, KieuKHBS "" in the 5.8.2 Menu.xml): frmWinToKhai.LoadButton never shows btnTongHopKHBS for it, so its bổ sung
// rounds skip the summary (HtkkDeclarationCasePlans.KhbsSummary false; step bit 2048 records that the button was not visible),
// and frmHTKKPeriod.UpdatePeriodByVerSion hides the phụ lục list of its Bổ sung period dialog (SelectDeclarationAnnexes: the
// annexes then come from the saved previous version; the imported sheets are checked after the import).
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Reflection;
using System.Text;
using System.Windows.Forms;

public sealed partial class HtkkGuiReferenceAutomation {
 // declarationKhbsStepMask bits: 1 C0 input done, 2 C0 saved, 4 C0 closed, 8 a bổ sung round opened, 16 its input done,
 // 32 Tổng hợp KHBS acknowledged, 64 intermediate bổ sung saved, 128 it was closed, 256 the 0013 prompt answered Không,
 // 512 the last round opened, 1024 the export written, 2048 a round without "Tổng hợp KHBS" (U5) found btnTongHopKHBS not shown.
 private int declarationKhbsRound=0,declarationKhbsTarget=0,declarationKhbsStepMask=0,declarationKhbsMessageId=0;
 // First text entry of a bổ sung round that did not take (runs 43698793633, 43698796274: Y8 round 1 entry 0, code 12). Value-free:
 // declarationKhbsEntryShape bits 1 cell empty before, 2 cell = planned before, 4 trimmed cell = planned before, 8 editor text =
 // cell text when the editor opened, 16 editor = planned after typing, 32 editor ends with planned, 64 editor starts with the
 // cell's previous text, 128 editor empty after, 256 editor kept focus, 512 the foreground window is this process, 1024 the
 // editor is a TextBoxBase, 2048 recorded, 4096 the editor holds the planned text without its first character, 8192 without
 // its last, 16384 the first character was typed again (DeclarationKhbsFirstKeyRepair), 32768 the editor then held the
 // planned text. declarationKhbsEntryLengths: low byte = length after the first typing (≤ 255); high byte = the priming
 // bits (DeclarationKhbsPrime) and the repair outcome (DeclarationKhbsFirstKeyRepair); up to c741595 the high byte held the
 // length before (0 in every Y8 run) and then the three attempt outcomes. Run 43705699385 (part1): 2825, 30 of 31 characters.
 private int declarationKhbsEntryShape=0,declarationKhbsEntryLengths=0;
 // 01CNKD-annex13-khbs-Q3-2026 (run 46309326942, HTKK 5.8.2): the annex was ticked in the bổ sung period dialog and the B file
 // imported, yet the export had no PLuc at all (tree mask 32, child count of HSoKhaiThue; every other leaf matched).
 // WinDoWorkEvent.WinDoWorkExportXML writes sheet i >= 1 only when SheetInfos[i] exists and WinSettings.DicSheet has its SheetName,
 // and removes an empty PLuc; WinFnProcess.OpenToKhai builds DicSheet of a U5 (KieuKHBS "") bổ sung from GetPhuLucDaKeKhai (the
 // annexes with saved data files) plus, only when pnVT2_PhuLucKeKhai is visible, the newly ticked ones (GetPhuLucThemMoi).
 // Value-free, after the bổ sung input of a plan with annexes, for its FIRST annex label: declarationKhbsAnnexStateMask bits
 // 1 recorded, 2 DicSheet readable, 4 DicSheet has the annex, 8 its DicSheet value is 1, 16 it is 2, 32 a SheetInfos entry
 // has that SheetName, 64 its CoDuLieu is true, 128 the spread sheet of that index exists, 256 it is visible, 512 a read failed.
 private int declarationKhbsAnnexStateMask=0;
 private void ObserveDeclarationKhbsAnnexState(){
  HtkkDeclarationCasePlan plan=declarationPlan;if(plan==null||plan.Annexes.Length==0||declarationKhbsRound<1)return;
  int mask=1;string label=plan.Annexes[0].Split('|')[0];
  try{
   System.Collections.IDictionary sheets=Global("DicSheet") as System.Collections.IDictionary;
   if(sheets!=null){mask|=2;if(sheets.Contains(label)){mask|=4;int value=Convert.ToInt32(sheets[label],CultureInfo.InvariantCulture);if(value==1)mask|=8;else if(value==2)mask|=16;}}
   System.Collections.IList infos=Annex12Property(Global("ToKhaiInfo"),"SheetInfos") as System.Collections.IList;
   int found=-1;
   if(infos!=null&&infos.Count<=32)for(int index=0;index<infos.Count;index++){if(infos[index]!=null&&Convert.ToString(Annex12Property(infos[index],"SheetName"),CultureInfo.InvariantCulture)==label){found=index;break;}}
   if(found>=0){mask|=32;if(Convert.ToBoolean(Annex12Property(infos[found],"CoDuLieu"),CultureInfo.InvariantCulture))mask|=64;
    List<Control> grids=new List<Control>();int nodes=0;GatherSpreads(roundtripOwner,grids,ref nodes);
    if(grids.Count==1){object views=Get(grids[0],"Sheets");int count=Convert.ToInt32(Get(views,"Count"),CultureInfo.InvariantCulture);PropertyInfo item=views.GetType().GetProperty("Item",new Type[]{typeof(int)});
     if(item!=null&&found<count&&count<=64){mask|=128;if(Convert.ToBoolean(Get(item.GetValue(views,new object[]{found}),"Visible"),CultureInfo.InvariantCulture))mask|=256;}}}
  }catch(Exception){mask|=512;}
  declarationKhbsAnnexStateMask=mask;
 }
 private bool declarationKhbsPromptAnswered=false;
 private string webOriginalPath="",webOriginalSha256="",webPriorFilePath="",webPriorFileSha256="";
 private Stopwatch declarationKhbsClock=null;
 // Profile Ghi of a KHBS run (cohort 1a6f600: four of five cases never saw the original success message, the fifth stopped
 // after it): every 2 s while the original save has not been acknowledged, the shared bounded wait fields record the seconds
 // since the click, the visible own forms and the foreground kind (declarationUiForegroundKind codes; 3 = an original
 // message, 4 = another own managed form, 5 = an own native #32770 dialog). Observation only; nothing is clicked here.
 private Stopwatch declarationKhbsSaveClock=null;private int declarationKhbsSaveRecorded=-1;
 private void ObserveDeclarationKhbsProfileSave(){
  if(!DeclarationKhbsMode())return;
  if(declarationKhbsSaveClock==null)declarationKhbsSaveClock=Stopwatch.StartNew();
  int seconds=Math.Min(255,(int)declarationKhbsSaveClock.Elapsed.TotalSeconds);
  if(seconds<2||seconds/2==declarationKhbsSaveRecorded)return;declarationKhbsSaveRecorded=seconds/2;
  int kind=NativeForegroundKind();
  if(kind==6){Form form=Control.FromHandle(GetForegroundWindow()) as Form;if(form!=null)kind=form.GetType().FullName=="TAX.HTKK.Utilities.Control.frmMessage"?3:4;}
  declarationUiWaitSeconds=seconds;declarationUiVisibleForms=VisibleFormCount();declarationUiForegroundKind=kind;Record();
 }
 private bool DeclarationKhbsMode(){return modeEnum==HtkkAutomationMode.DeclarationAmendmentKhbsInspect;}
 private string DeclarationKhbsJson(){
  string q=((char)34).ToString();StringBuilder json=new StringBuilder();
  json.Append(","+q+"declarationKhbsPromptAnswered"+q+":"+Bool(declarationKhbsPromptAnswered));
  string[] names=new string[]{"declarationKhbsRound","declarationKhbsStepMask","declarationKhbsMessageId","declarationKhbsEntryShape","declarationKhbsEntryLengths","declarationKhbsAnnexStateMask"};
  int[] counts=new int[]{declarationKhbsRound,declarationKhbsStepMask,declarationKhbsMessageId,declarationKhbsEntryShape,declarationKhbsEntryLengths,declarationKhbsAnnexStateMask};
  for(int index=0;index<names.Length;index++)json.Append(","+q+names[index]+q+":"+counts[index].ToString(CultureInfo.InvariantCulture));
  return json.ToString();
 }
 // Own private staged sidecars: the lần đầu file always, the previous bổ sung for a lần-2 case (fetch-htkk-web-input.py).
 private void VerifyDeclarationKhbsInputs(string host){
  declarationKhbsTarget=HtkkDeclarationCasePlans.KhbsSoLan(webCaseId);if(declarationKhbsTarget<1||declarationKhbsTarget>2)throw new InvalidOperationException();
  webOriginalPath=host+".web-original.xml";webOriginalSha256=ReadOwnHexSidecar(host+".web-original.sha256",64);ReadBoundedOriginalXml(webOriginalPath);if(Hash(webOriginalPath)!=webOriginalSha256)throw new InvalidOperationException();
  if(declarationKhbsTarget==2){webPriorFilePath=host+".web-prior.xml";webPriorFileSha256=ReadOwnHexSidecar(host+".web-prior.sha256",64);ReadBoundedOriginalXml(webPriorFilePath);if(Hash(webPriorFilePath)!=webPriorFileSha256)throw new InvalidOperationException();}
 }
 private string DeclarationImportPath(){if(!DeclarationKhbsMode())return webInputPath;return declarationKhbsRound==0?webOriginalPath:declarationKhbsRound<declarationKhbsTarget?webPriorFilePath:webInputPath;}
 private string DeclarationImportHash(){if(!DeclarationKhbsMode())return webImportInputSha256;return declarationKhbsRound==0?webOriginalSha256:declarationKhbsRound<declarationKhbsTarget?webPriorFileSha256:webImportInputSha256;}
 // Bổ sung rounds of the original period dialog (frmHTKKPeriod.CheckPeriodKhbs needs the saved previous file, 0107/0296).
 private bool ConfigureDeclarationKhbsPeriod(Control period){
  SetCheck(Named(period,"OptBosung"),true);
  string lan=declarationKhbsRound.ToString(CultureInfo.InvariantCulture);
  if(ReadableNamed(period,"txtLan").Text.Trim()!=lan)SetText(period,"txtLan",lan);
  // The case's ngày lập KHBS (13/11/2026, or 04/01/2027 for the W9 năm 2026 03/TNDN cases: HtkkDeclarationCasePlans.KhbsDateText).
  string date=HtkkDeclarationCasePlans.KhbsDateText(webCaseId);
  SetText(period,"mskNgayLapKHBS",date);
  return CheckValue(Named(period,"OptBosung"))&&!CheckValue(ReadableNamed(period,"OptChinhthuc"))&&ReadableNamed(period,"txtLan").Text.Trim()==lan&&HtkkDeclarationCasePlans.KhbsDateMatches(webCaseId,ReadableNamed(period,"mskNgayLapKHBS").Text);
 }
 private void DeclarationKhbsStop(HtkkAutomationStage stage){DeclarationTerminal(stage);}
 private bool DeclarationKhbsTimedOut(double seconds){
  if(declarationKhbsClock==null)declarationKhbsClock=Stopwatch.StartNew();
  if(declarationKhbsClock.Elapsed.TotalSeconds<seconds)return false;
  DeclarationKhbsStop(HtkkAutomationStage.DeclarationKhbsTimeout);return true;
 }
 // The round's input (import or entry) and the sheet checks passed.
 // D1 W2 cases whose imported file carries phụ lục 01-2/GTGT (round 0 of both, round 1 of the annex-only case): HTKK's import leaves the
 // CQT cấp Cục combos of 01-2 empty (no XML leaf), so cmdSave answered 0015 "Thông tin kê khai sai, có muốn ghi lại không?" (release
 // 46631906629, runs 46636852843 / 46636856010). The restoration of the D1 annex cases (RestoreImportedAnnex12HeadAuthorities) is run first.
 private bool DeclarationAnnex12RestoreRound(){return DeclarationKhbsMode()&&webInputVerified&&HtkkDeclarationCasePlans.KhbsAnnex12RestoreRound(webCaseId,declarationKhbsRound);}
 private bool DeclarationKhbsAnnex12Case(){return DeclarationKhbsMode()&&webInputVerified&&Array.IndexOf(HtkkDeclarationCasePlans.KhbsAnnex12RestoreCaseIds,webCaseId)>=0;}
 private void DeclarationKhbsInputDone(){
  declarationKhbsStepMask|=declarationKhbsRound==0?1:16;declarationKhbsClock=null;ObserveDeclarationKhbsAnnexState();
  if(DeclarationAnnex12RestoreRound()&&!annex12WebHeadAuthorityRestored){declarationPhase="khbs-annex12-restore";Record();return;}
  if(declarationKhbsRound>0&&!HtkkDeclarationCasePlans.KhbsSummary(webCaseId)){
   // No original summary for this form: observe the button only, then go on as after an acknowledged summary.
   Control[] summary=roundtripOwner.Controls.Find("btnTongHopKHBS",true);
   if(summary.Length==0||summary.Length==1&&!summary[0].Visible)declarationKhbsStepMask|=2048;
   if(declarationKhbsRound<declarationKhbsTarget){declarationPhase="khbs-save-ready";SetStage(HtkkAutomationStage.DeclarationKhbsSaving);}
   else{declarationPhase="export-start";SetStage(HtkkAutomationStage.DeclarationExportReadyWaiting);}
   Record();return;
  }
  declarationPhase=declarationKhbsRound==0?"khbs-save-ready":"khbs-summary-ready";SetStage(declarationKhbsRound==0?HtkkAutomationStage.DeclarationKhbsSaving:HtkkAutomationStage.DeclarationKhbsSummaryWaiting);Record();
 }
 private void DeclarationKhbsExported(bool matched){
  declarationKhbsStepMask|=1024;
  DeclarationTerminal(matched?HtkkAutomationStage.DeclarationKhbsInspected:HtkkAutomationStage.DeclarationExportNotMatched);
 }
 private void DeclarationKhbsClick(string name,string text,string next,HtkkAutomationStage stage){
  Button button=Named(roundtripOwner,name) as Button;
  if(button==null||button.FindForm()!=roundtripOwner||!button.Visible||!button.Enabled||button.Text.Replace("&",String.Empty).Trim()!=text)throw new InvalidOperationException();
  declarationPhase=next;declarationKhbsClock=null;SetStage(stage);Record();
  roundtripOwner.BeginInvoke(new MethodInvoker(delegate{try{button.PerformClick();}catch(Exception error){Failure(error);}}));
 }
 private void ContinueDeclarationKhbs(){
  if(!DeclarationKhbsMode())throw new InvalidOperationException();
  string text;Form message;
  if(declarationPhase=="khbs-annex12-restore"){
   if(!OriginalRoundtripOwnerReady())return;
   List<Control> grids=new List<Control>();int visited=0;GatherSpreads(roundtripOwner,grids,ref visited);if(grids.Count!=1)throw new InvalidOperationException();
   if(!InspectOriginalImportedAnnex12(grids[0])){DeclarationKhbsTimedOut(10);return;}
   declarationKhbsClock=null;RestoreImportedAnnex12HeadAuthorities();if(!annex12WebHeadAuthorityRestored)throw new InvalidOperationException();
   DeclarationKhbsInputDone();return;
  }
  if(declarationPhase=="khbs-save-ready"){if(!OriginalRoundtripOwnerReady())return;DeclarationKhbsClick("cmdSave","Ghi","khbs-save-result",HtkkAutomationStage.DeclarationKhbsSaving);return;}
  if(declarationPhase=="khbs-save-result"){
   message=KhbsMessage(out text);if(message==null){DeclarationKhbsTimedOut(60);return;}
   if(text!="Đã ghi dữ liệu thành công!"){declarationKhbsMessageId=OriginalMessageCatalogueId(text);DeclarationKhbsStop(HtkkAutomationStage.DeclarationKhbsStepRejected);return;}
   declarationKhbsStepMask|=declarationKhbsRound==0?2:64;declarationPhase="khbs-close-ready";declarationKhbsClock=Stopwatch.StartNew();SetStage(HtkkAutomationStage.DeclarationKhbsClosing);Record();CloseKhbsMessage(message);return;
  }
  if(declarationPhase=="khbs-close-ready"){
   // cmdSave_Click clears isDataChanged after the message; a grid event may set it again (D1 run 43367487266): 2 s settle,
   // then the original Đóng, whose 0013 prompt is answered Không (the file was just saved).
   if(!OriginalRoundtripOwnerReady()||declarationKhbsClock.Elapsed.TotalSeconds<2){if(declarationKhbsClock.Elapsed.TotalSeconds>=30)DeclarationKhbsStop(HtkkAutomationStage.DeclarationKhbsTimeout);return;}
   DeclarationKhbsClick("cmdExit","Đóng","khbs-closing",HtkkAutomationStage.DeclarationKhbsClosing);return;
  }
  if(declarationPhase=="khbs-closing"){
   message=KhbsMessage(out text);
   if(message!=null){
    if(declarationKhbsPromptAnswered||text!="Có muốn ghi lại thông tin thay đổi không?"){declarationKhbsMessageId=OriginalMessageCatalogueId(text);DeclarationKhbsStop(HtkkAutomationStage.DeclarationKhbsStepRejected);return;}
    Control[] buttons=message.Controls.Find("btn_2",true);Button no=buttons.Length==1?buttons[0] as Button:null;
    if(no==null||CountVisibleButtons(message)!=3||!no.Visible||!no.Enabled||no.Text.Replace("&",String.Empty).Trim()!="Không")throw new InvalidOperationException();
    declarationKhbsPromptAnswered=true;declarationKhbsStepMask|=256;Record();no.PerformClick();return;
   }
   if(roundtripOwner.IsDisposed||!roundtripOwner.Visible){BeginDeclarationKhbsRound();return;}
   DeclarationKhbsTimedOut(60);return;
  }
  if(declarationPhase=="khbs-summary-ready"){if(!OriginalRoundtripOwnerReady())return;DeclarationKhbsClick("btnTongHopKHBS","Tổng hợp KHBS","khbs-summary-result",HtkkAutomationStage.DeclarationKhbsSummaryWaiting);return;}
  if(declarationPhase=="khbs-summary-result"){
   message=KhbsMessage(out text);if(message==null){DeclarationKhbsTimedOut(60);return;}
   if(text!="Tổng hợp dữ liệu lên KHBS thành công"){declarationKhbsMessageId=OriginalMessageCatalogueId(text);DeclarationKhbsStop(HtkkAutomationStage.DeclarationKhbsStepRejected);return;}
   declarationKhbsStepMask|=32;
   if(declarationKhbsRound<declarationKhbsTarget){declarationPhase="khbs-save-ready";SetStage(HtkkAutomationStage.DeclarationKhbsSaving);}
   else{declarationPhase="export-start";SetStage(HtkkAutomationStage.DeclarationExportReadyWaiting);}
   Record();CloseKhbsMessage(message);return;
  }
  throw new InvalidOperationException();
 }
 // A bổ sung round's sheet opens with the values HTKK loaded from the saved previous version (runs 43686717364 and
 // 43686719047: Y8 round 1 failed at entry 0, code 12, because the planned text was typed into a cell that already held it).
 // A planned cell that already holds exactly its planned value is left as HTKK loaded it and counted; any other cell is typed
 // as in C0. Read only: nothing is clicked, typed or assigned here.
 private bool DeclarationKhbsEntryHeld(object sheet,object cell,string kind,string[] parts,int row,int column){
  if(!DeclarationKhbsMode()||declarationKhbsRound==0)return false;
  if(kind=="text")return CellText(sheet,row,column)==parts[2];
  if(kind=="number")return DeclarationEntryNumber(cell,parts[2]);
  if(kind=="date"||kind=="date-optional")return DeclarationEntryDate(cell,parts[2]);
  if(kind=="combo"){int[] code=DeclarationEntryCell(parts[5]);return CellText(sheet,row,column)==parts[4]&&CellText(sheet,code[0],code[1])==parts[6];}
  return false;
 }
 // In a bổ sung round HTKK's freshly opened editor drops the FIRST typed character (runs 43727202330/43727204841: shape
 // 23305 = first character missing, and a select-all retype dropped it again). When the editor holds the typed text without
 // its first character, the caret goes to the start ({HOME}) and that one character is typed there, by the same keyboard path;
 // the editor must then hold exactly the typed text. Returns false only after a failure was already recorded.
 // Runs 43742154547/43742157400: the high byte 0x33 showed {HOME} + the first character produced another text (the caret does
 // not go to the start of this editor) and a select-all retype with the first character doubled kept both: only the FIRST
 // key typed into the freshly opened editor of a bổ sung round is lost. So each bổ sung entry first types one space by the
 // value's own keyboard path and erases it with BACKSPACE (if the space was the lost key, BACKSPACE meets an empty editor); the
 // editor must be empty again before the value is typed. High byte of declarationKhbsEntryLengths: 4 the space was lost,
 // 8 the space landed and was erased, 16 the editor was not empty after (the entry then fails with code 12 as before).
 private bool DeclarationKhbsPrime(Control grid,Control editor,bool unicode){
  DeclarationKhbsSettle();
  if(!DeclarationEntryGuard(grid)||!editor.ContainsFocus){DeclarationEntryFail(10);return false;}
  string start=editor.Text??String.Empty;
  if(unicode){if(!TypeDeclarationEntryUnicode(grid,editor," ")){DeclarationEntryFail(10);return false;}}else SendKeys.SendWait(" ");
  Stopwatch clock=Stopwatch.StartNew();while(editor.Text==start&&clock.Elapsed.TotalSeconds<0.5){Application.DoEvents();System.Threading.Thread.Sleep(10);}
  int bit=editor.Text==start?4:8;
  if(bit==8){SendKeys.SendWait("{BACKSPACE}");clock=Stopwatch.StartNew();while(editor.Text!=start&&clock.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}}
  if(editor.Text!=start)bit|=16;
  declarationKhbsEntryLengths|=bit<<8;DeclarationKhbsSettle();
  return true;
 }
 // Fallback when the value still lacks its first character: select the editor's text with the keyboard and type the value
 // once more (high byte bits 1 took, 2 still without the first character, 3 other).
 private bool DeclarationKhbsFirstKeyRepair(Control grid,Control editor,string typed,string before,string opened){
  Stopwatch clock=Stopwatch.StartNew();while(editor.Text!=typed&&clock.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}
  if(editor.Text==typed||typed.Length<2||editor.Text!=typed.Substring(1))return true;
  ObserveDeclarationKhbsEntry(before,opened,editor,typed);declarationKhbsEntryShape|=16384;
  if(!DeclarationEntryGuard(grid)||!editor.ContainsFocus){DeclarationEntryFail(10);return false;}
  SendKeys.SendWait("^a");SendKeys.SendWait("{END}+{HOME}");DeclarationKhbsSettle();
  if(DeclarationEntryAscii(typed))SendKeys.SendWait(EscapeSendKeys(typed));else if(!TypeDeclarationEntryUnicode(grid,editor,typed)){DeclarationEntryFail(10);return false;}
  clock=Stopwatch.StartNew();while(editor.Text!=typed&&clock.Elapsed.TotalSeconds<2){Application.DoEvents();System.Threading.Thread.Sleep(10);}
  int outcome=String.Equals(editor.Text,typed,StringComparison.Ordinal)?1:editor.Text==typed.Substring(1)?2:3;
  declarationKhbsEntryLengths=(declarationKhbsEntryLengths&~(3<<8))|(outcome<<8);
  if(outcome==1)declarationKhbsEntryShape|=32768;
  return true;
 }
 private static void DeclarationKhbsSettle(){for(int turn=0;turn<5;turn++){Application.DoEvents();System.Threading.Thread.Sleep(20);}}
 private void ObserveDeclarationKhbsEntry(string before,string opened,Control editor,string value){
  if(!DeclarationKhbsMode()||declarationKhbsRound==0||(declarationKhbsEntryShape&2048)!=0)return;
  string after=editor.Text??String.Empty;before=before??String.Empty;opened=opened??String.Empty;int shape=2048;
  if(before.Length==0)shape|=1;if(before==value)shape|=2;if(before.Trim()==value)shape|=4;if(opened==before)shape|=8;
  if(after==value)shape|=16;if(after.EndsWith(value,StringComparison.Ordinal))shape|=32;if(before.Length>0&&after.StartsWith(before,StringComparison.Ordinal))shape|=64;
  if(after.Length==0)shape|=128;if(editor.ContainsFocus)shape|=256;int kind=NativeForegroundKind();if(kind!=7&&kind!=8)shape|=512;if(editor is TextBoxBase)shape|=1024;
  if(value.Length>1&&after==value.Substring(1))shape|=4096;if(value.Length>1&&after==value.Substring(0,value.Length-1))shape|=8192;
  declarationKhbsEntryShape=shape;declarationKhbsEntryLengths=(declarationKhbsEntryLengths&0xFF00)|Math.Min(255,after.Length);
 }
 // The saved round is closed: the original menu, period dialog (Bổ sung) and sheet steps run again for the next round.
 private void BeginDeclarationKhbsRound(){
  if(declarationKhbsRound>=declarationKhbsTarget)throw new InvalidOperationException();
  declarationKhbsStepMask|=declarationKhbsRound==0?4:128;exportWatcher.Stop();declarationKhbsRound++;declarationKhbsPromptAnswered=false;declarationKhbsClock=null;
  if(declarationKhbsRound==declarationKhbsTarget)declarationKhbsStepMask|=512;else declarationKhbsStepMask|=8;
  roundtripImportCommandInvoked=false;roundtripImportDialogMatched=false;roundtripImportKeyboardCommitted=false;roundtripImportDialogSubmitted=false;roundtripImportPathMatched=false;roundtripImportSucceeded=false;
  // The 01-2 restoration of a D1 W2 case runs again on the next round's import (DeclarationAnnex12RestoreRound).
  annex12WebImportSheetMatched=false;annex12WebHeadAuthorityRestored=false;annex12WebHeadAuthorityRepairCount=0;annex12WebHeadAuthorityFailureMask=0;
  declarationImportClickReturned=false;declarationImportSheetMatched=false;declarationSheetObserved=false;declarationPeriodObserved=false;declarationPeriodMatched=false;declarationAnnexMatched=false;declarationClock=null;
  // Each round's period dialog shows the Y7 notice 0699 again (HtkkDeclarationCasePlans.PeriodInfoMessageAccepted).
  declarationPeriodInfoClosed=false;
  declarationEntryActionCount=0;declarationEntryComboCount=0;declarationEntryMismatchMask=0;declarationEntryLockedMask=0;declarationEntryCellTypeMismatchMask=0;declarationEntryRowInsertCount=0;
  // A 05-1/PBT round (KhbsImportTick) chooses its Thuế tỉnh/CCT again after each import: the tick state starts afresh.
  declarationTickClock=null;declarationTickMethodPinsMatched=false;declarationTickEditsMatched=false;declarationTickTicksMatched=false;declarationTickReadbackMatched=false;
  declarationTickPlannedCount=0;declarationTickActionCount=0;declarationTickMethodPinMask=0;declarationTickReadbackMask=0;declarationTickComboMask=0;declarationTickComboListCount=0;declarationTickComboOpenMask=0;declarationTickEntryMask=0;declarationTickEntryStartOffset=0;declarationTickEntryKeyOffset=0;declarationTickLockShape=0;declarationTickRefreshMask=0;declarationTickRefreshRowOffset=0;declarationTickListSelectMask=0;declarationTickGuardMask=0;declarationTickPreviousListDropped=false;
  declarationFlowStarted=false;declarationPhase="not-started";navigationPhase="decl-main-menu-again";menuStep=0;
  SetStage(HtkkAutomationStage.DeclarationKhbsReopening);Record();
 }
}
