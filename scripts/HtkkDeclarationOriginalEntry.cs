// Native-case mode original-entry-export of the declaration driver (C# 2.0 / CLR2).
// Used when the original "Nhập từ XML" cannot keep a form's data (Y8: AutoBindData_0 -> LockUnlock
// resets the three tables, release 238). After the shared menu/period/sheet steps the driver
// types the FIXED values of HtkkDeclarationCasePlans.Entry into HTKK's own grid: the part choice
// through the original checkbox (SPACE -> ButtonClicked -> ButtonClick_0), rows through the real
// F5 key (frmWinToKhai.ProcessCmdKey), every value through the original cell editor ("^a", value,
// "{TAB}"), the catalogue cell through the original drop-down by keyboard. Computed cells are only
// READ. Then the shared original export, pinned XSD and whole-tree comparison run unchanged.
// Never: Cell.Value/Text assignment, combo SelectedIndex assignment, business helper calls,
// authored totals, binary patches. Diagnostics are flags, counts, masks and codes, never values.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Security.Cryptography;
using System.Text;
using System.Windows.Forms;

public sealed partial class HtkkGuiReferenceAutomation {
 private HtkkDeclarationEntryPlan declarationEntryPlan=null;
 private bool declarationEntryBusy=false;
 private Stopwatch declarationEntryClock=null;
 private bool declarationEntryMethodPinsMatched=false,declarationEntryCatalogueMatched=false,declarationEntryChoiceMatched=false,declarationEntryLocksMatched=false,declarationEntryRowsMatched=false,declarationEntryValuesMatched=false,declarationEntrySignerMatched=false,declarationEntrySigningDateLocked=false,declarationEntrySheetMatched=false;
 private int declarationEntryPlannedCount=0,declarationEntryActionCount=0,declarationEntryFailureCode=0,declarationEntryMethodPinMask=0,declarationEntryLockBeforeMask=0,declarationEntryLockAfterMask=0,declarationEntryLockFinalMask=0;
 private int declarationEntryRowsBefore=0,declarationEntryRowsAfter=0,declarationEntryRowInsertCount=0,declarationEntryMismatchMask=0,declarationEntryLockedMask=0,declarationEntryCellTypeMismatchMask=0,declarationEntryCombo1Mask=0,declarationEntryCombo2Mask=0,declarationEntryDateTextMask=0;
 private int declarationEntryComboCount=0;

 // Failure codes (declarationEntryFailureCode), value-free:
 //  1 method pin   2 catalogue pin   3 choice cell not an open unticked checkbox   4 choice not applied
 //  5 lock pattern after the choice   6 table metadata   7 rows/F5   8 entry cell locked
 //  9 entry cell type   10 foreground/focus guard   11 editor   12 typed text not in editor
 //  13 read-back   14 combo list   15 combo keyboard selection   16 combo code (CellChange)
 //  17 original message   18 active cell/editor lost during combo keys   20 computed cells / final locks
 private string DeclarationEntryJson(){
  string q=((char)34).ToString();StringBuilder json=new StringBuilder();
  string[] names=new string[]{"declarationEntryMethodPinsMatched","declarationEntryCatalogueMatched","declarationEntryChoiceMatched","declarationEntryLocksMatched","declarationEntryRowsMatched","declarationEntryValuesMatched","declarationEntrySignerMatched","declarationEntrySigningDateLocked","declarationEntrySheetMatched"};
  bool[] values=new bool[]{declarationEntryMethodPinsMatched,declarationEntryCatalogueMatched,declarationEntryChoiceMatched,declarationEntryLocksMatched,declarationEntryRowsMatched,declarationEntryValuesMatched,declarationEntrySignerMatched,declarationEntrySigningDateLocked,declarationEntrySheetMatched};
  for(int index=0;index<names.Length;index++)json.Append(","+q+names[index]+q+":"+Bool(values[index]));
  names=new string[]{"declarationEntryPlannedCount","declarationEntryActionCount","declarationEntryFailureCode","declarationEntryMethodPinMask","declarationEntryLockBeforeMask","declarationEntryLockAfterMask","declarationEntryLockFinalMask","declarationEntryRowsBefore","declarationEntryRowsAfter","declarationEntryRowInsertCount","declarationEntryMismatchMask","declarationEntryLockedMask","declarationEntryCellTypeMismatchMask","declarationEntryCombo1Mask","declarationEntryCombo2Mask","declarationEntryDateTextMask"};
  int[] counts=new int[]{declarationEntryPlannedCount,declarationEntryActionCount,declarationEntryFailureCode,declarationEntryMethodPinMask,declarationEntryLockBeforeMask,declarationEntryLockAfterMask,declarationEntryLockFinalMask,declarationEntryRowsBefore,declarationEntryRowsAfter,declarationEntryRowInsertCount,declarationEntryMismatchMask,declarationEntryLockedMask,declarationEntryCellTypeMismatchMask,declarationEntryCombo1Mask,declarationEntryCombo2Mask,declarationEntryDateTextMask};
  for(int index=0;index<names.Length;index++)json.Append(","+q+names[index]+q+":"+counts[index].ToString(CultureInfo.InvariantCulture));
  return json.ToString();
 }
 private bool DeclarationEntryCase(){return declarationPlan!=null&&(HtkkDeclarationCasePlans.Entry(declarationPlan.CaseId)!=null||HtkkDeclarationCasePlans.KhbsEntry(declarationPlan.CaseId,0)!=null);}
 private void DeclarationEntryFail(int code){if(declarationEntryFailureCode==0)declarationEntryFailureCode=code;DeclarationTerminal(HtkkAutomationStage.DeclarationEntryNotMatched);}

 // ---- Owner, grid and table observation (read only) ----
 private object DeclarationEntrySheet(out Control grid){
  List<Control> grids=new List<Control>();int visited=0;GatherSpreads(roundtripOwner,grids,ref visited);if(grids.Count!=1)throw new InvalidOperationException();
  grid=grids[0];object sheet=DeclarationSheet(grid,"01");if(sheet==null||Get(grid,"ActiveSheet")!=sheet||Convert.ToInt32(Get(grid,"ActiveSheetIndex"))!=0)throw new InvalidOperationException();
  object business=Global("InstanceClass");if(business==null||business.GetType().FullName!="TAX.HTKK.Business."+declarationPlan.BusinessClass||!Convert.ToBoolean(Get(sheet,"AutoCalculation")))throw new InvalidOperationException();
  return sheet;
 }
 private bool DeclarationEntryGuard(Control grid){
  Form owner=grid.FindForm();uint pid;GetWindowThreadProcessId(GetForegroundWindow(),out pid);
  return owner==roundtripOwner&&owner.GetType().FullName=="HTKK.frmWinToKhai"&&owner.Visible&&owner.Enabled&&grid.Visible&&grid.Enabled&&grid.ContainsFocus&&pid==(uint)Process.GetCurrentProcess().Id&&!OriginalMessageVisible();
 }
 private static int[] DeclarationEntryCell(string a1){int row,column;if(!ParseA1(a1,out row,out column))throw new InvalidOperationException();return new int[]{row,column};}
 private System.Collections.IList DeclarationEntryTables(){
  System.Collections.IList infos=Get(Global("ToKhaiInfo"),"SheetInfos") as System.Collections.IList;if(infos==null||infos.Count<1||infos.Count>32)throw new InvalidOperationException();
  System.Collections.IList tables=Get(infos[0],"Tables") as System.Collections.IList;if(tables==null||tables.Count!=declarationEntryPlan.Tables.Length)return null;
  for(int index=0;index<tables.Count;index++)if(Convert.ToString(Get(tables[index],"TableName"),CultureInfo.InvariantCulture)!=declarationEntryPlan.Tables[index].Split('|')[0])return null;
  return tables;
 }
 private static int DeclarationEntryRowCount(object table){System.Collections.IList rows=Get(table,"RowsValues") as System.Collections.IList;if(rows==null||rows.Count>64)throw new InvalidOperationException();return rows.Count;}
 private static int DeclarationEntryStart(object table){return Convert.ToInt32(Get(Get(table,"Location"),"DataLocationTemplateRowStart"));}
 // Per table t: bit t = every getCols cell of every row locked; bit 4+t = mixed.
 private int DeclarationEntryLockMask(object sheet){
  System.Collections.IList tables=DeclarationEntryTables();if(tables==null)return 0xFF00;int mask=0;
  for(int t=0;t<tables.Count;t++){
   int start=DeclarationEntryStart(tables[t])-1,rows=DeclarationEntryRowCount(tables[t]),locked=0,open=0;
   for(int r=0;r<rows;r++)foreach(string letters in declarationEntryPlan.LockColumns){int[] cell=DeclarationEntryCell(letters+(start+r+1).ToString(CultureInfo.InvariantCulture));if(Convert.ToBoolean(Get(Cell(sheet,cell[0],cell[1]),"Locked")))locked++;else open++;}
   if(open==0&&locked>0)mask|=1<<t;else if(locked>0)mask|=1<<(4+t);
  }
  return mask;
 }
 private int DeclarationEntryExpectedLocks(){int mask=0;for(int t=0;t<declarationEntryPlan.Tables.Length;t++)if(declarationEntryPlan.Tables[t].Split('|')[3]=="1")mask|=1<<t;return mask;}
 private static void DeclarationEntrySelect(Control grid,object sheet,int row,int column){
  grid.Focus();sheet.GetType().GetMethod("SetActiveCell",new Type[]{typeof(int),typeof(int)}).Invoke(sheet,new object[]{row,column});
  MethodInfo show=grid.GetType().GetMethod("ShowActiveCell",BindingFlags.Public|BindingFlags.Instance);if(show==null)throw new InvalidOperationException();ParameterInfo[] parameters=show.GetParameters();
  if(parameters.Length!=2||parameters[0].ParameterType.FullName!="FarPoint.Win.Spread.VerticalPosition"||parameters[1].ParameterType.FullName!="FarPoint.Win.Spread.HorizontalPosition")throw new InvalidOperationException();
  show.Invoke(grid,new object[]{Enum.Parse(parameters[0].ParameterType,"Center"),Enum.Parse(parameters[1].ParameterType,"Center")});Application.DoEvents();
 }
 private static bool DeclarationEntryActive(object sheet,int row,int column){return Convert.ToInt32(Get(sheet,"ActiveRowIndex"))==row&&Convert.ToInt32(Get(sheet,"ActiveColumnIndex"))==column;}
 private static string DeclarationEntryCellKind(object cell){object type=Get(cell,"CellType");return type==null?String.Empty:type.GetType().FullName;}

 // ---- Step 1: method-body and catalogue pins (read-only reflection over the loaded originals) ----
 private static string DeclarationEntrySha256(byte[] bytes){using(SHA256 hash=SHA256.Create()){StringBuilder value=new StringBuilder();foreach(byte b in hash.ComputeHash(bytes))value.Append(b.ToString("x2",CultureInfo.InvariantCulture));return value.ToString();}}
 // Bit i = pin i (asm|type|method|token|IL bytes|IL-code SHA-256) does not resolve to the reviewed loaded body.
 private static int DeclarationMethodPinMask(string[] pins){
  object business=Global("InstanceClass");if(business==null)throw new InvalidOperationException();
  Assembly businessAssembly=business.GetType().Assembly,exe=OriginalAssembly();int mask=0;
  for(int index=0;index<pins.Length;index++){
   string[] pin=pins[index].Split('|');bool matched=false;
   try{
    Module module=(pin[0]=="B"?businessAssembly:exe).ManifestModule;MethodBase method=module.ResolveMethod(Int32.Parse(pin[3].Substring(2),NumberStyles.HexNumber,CultureInfo.InvariantCulture));
    MethodBody body=method==null?null:method.GetMethodBody();byte[] il=body==null?null:body.GetILAsByteArray();
    matched=method!=null&&method.Name==pin[2]&&method.DeclaringType!=null&&method.DeclaringType.Name==pin[1]&&il!=null&&il.Length.ToString(CultureInfo.InvariantCulture)==pin[4]&&DeclarationEntrySha256(il)==pin[5];
   }catch(ArgumentException){matched=false;}
   if(!matched)mask|=1<<index;
  }
  return mask;
 }
 private void VerifyDeclarationEntryPins(){
  SetStage(HtkkAutomationStage.DeclarationEntryPinsChecking);declarationEntryPlannedCount=declarationEntryPlan.Entries.Length;Record();
  declarationEntryMethodPinMask=DeclarationMethodPinMask(declarationEntryPlan.MethodPins);
  declarationEntryMethodPinsMatched=declarationEntryMethodPinMask==0;
  declarationEntryCatalogueMatched=Hash(Path.Combine(Path.GetDirectoryName(project),declarationEntryPlan.CatalogueFile))==declarationEntryPlan.CatalogueSha256;Record();
  if(!declarationEntryMethodPinsMatched){DeclarationEntryFail(1);return;}
  if(!declarationEntryCatalogueMatched){DeclarationEntryFail(2);return;}
 }

 // ---- Step 2: part choice through the original checkbox, BEFORE any row value ----
 private void ChooseDeclarationEntryPart(){
  Control grid;object sheet=DeclarationEntrySheet(out grid);SetStage(HtkkAutomationStage.DeclarationEntryChoiceInvoking);Record();
  int[] choice=DeclarationEntryCell(declarationEntryPlan.ChoiceCell),exclusive=DeclarationEntryCell(declarationEntryPlan.ExclusiveCell);
  object cell=Cell(sheet,choice[0],choice[1]);
  // Kê khai bổ sung, B rounds: the B sheet opens on the saved lần đầu, whose part choice may already hold; it is kept, never toggled.
  if(DeclarationKhbsMode()&&declarationKhbsRound>0&&Selected(Get(cell,"Value"))&&!Selected(Get(Cell(sheet,exclusive[0],exclusive[1]),"Value"))){declarationEntryChoiceMatched=true;declarationEntryLockBeforeMask=DeclarationEntryLockMask(sheet);declarationEntryLockAfterMask=declarationEntryLockBeforeMask;declarationEntryLocksMatched=declarationEntryLockAfterMask==DeclarationEntryExpectedLocks();Record();if(!declarationEntryLocksMatched)DeclarationEntryFail(5);return;}
  if(DeclarationEntryCellKind(cell)!="FarPoint.Win.Spread.CellType.CheckBoxCellType"||DeclarationEntryCellKind(Cell(sheet,exclusive[0],exclusive[1]))!="FarPoint.Win.Spread.CellType.CheckBoxCellType"||Convert.ToBoolean(Get(cell,"Locked"))||Selected(Get(cell,"Value"))||!RowVisible(sheet,choice[0])){DeclarationEntryFail(3);return;}
  if(DeclarationEntryTables()==null){DeclarationEntryFail(6);return;}
  declarationEntryLockBeforeMask=DeclarationEntryLockMask(sheet);
  DeclarationEntrySelect(grid,sheet,choice[0],choice[1]);
  if(!DeclarationEntryActive(sheet,choice[0],choice[1])||!DeclarationEntryGuard(grid)){DeclarationEntryFail(10);return;}
  // SPACE on the active checkbox raises FpSpread.ButtonClicked -> frmWinToKhai.winFpSpread_ButtonClicked
  // -> WinDoWorkEvent.ButtonClick -> Ntnn01TT89Nckt309.ButtonClick_0(idxRow 7, idxCol 12).
  SendKeys.SendWait(" ");int expected=DeclarationEntryExpectedLocks();Stopwatch clock=Stopwatch.StartNew();
  do{
   if(OriginalMessageVisible()){DeclarationEntryFail(17);return;}
   declarationEntryChoiceMatched=Selected(Get(Cell(sheet,choice[0],choice[1]),"Value"))&&!Selected(Get(Cell(sheet,exclusive[0],exclusive[1]),"Value"));
   declarationEntryLockAfterMask=DeclarationEntryLockMask(sheet);declarationEntryLocksMatched=declarationEntryLockAfterMask==expected;
   if(declarationEntryChoiceMatched&&declarationEntryLocksMatched)break;
   Application.DoEvents();System.Threading.Thread.Sleep(10);
  }while(clock.Elapsed.TotalSeconds<3);
  Record();
  if(!declarationEntryChoiceMatched){DeclarationEntryFail(4);return;}
  if(!declarationEntryLocksMatched){DeclarationEntryFail(5);return;}
 }

 // ---- Step 3: rows through the real F5 key (ProcessCmdKey), at most four, one per UI turn ----
 private static int DeclarationEntryEncodeRows(System.Collections.IList tables){int value=0;for(int t=0;t<tables.Count&&t<4;t++)value|=Math.Min(DeclarationEntryRowCount(tables[t]),15)<<(4*t);return value;}
 private bool InsertDeclarationEntryRows(){
  Control grid;object sheet=DeclarationEntrySheet(out grid);SetStage(HtkkAutomationStage.DeclarationEntryRowsInserting);
  System.Collections.IList tables=DeclarationEntryTables();if(tables==null){DeclarationEntryFail(6);return false;}
  if(declarationEntryRowInsertCount==0)declarationEntryRowsBefore=DeclarationEntryEncodeRows(tables);Record();
  for(int t=0;t<tables.Count;t++){
   int required=Int32.Parse(declarationEntryPlan.Tables[t].Split('|')[2],CultureInfo.InvariantCulture),count=DeclarationEntryRowCount(tables[t]);
   if(count>required||count<1){DeclarationEntryFail(7);return false;}
   if(count==required)continue;
   if(declarationEntryRowInsertCount>=4){DeclarationEntryFail(7);return false;}
   int row=DeclarationEntryStart(tables[t])-1+count-1;int[] first=DeclarationEntryCell(declarationEntryPlan.LockColumns[0]+(row+1).ToString(CultureInfo.InvariantCulture));
   if(Convert.ToBoolean(Get(Cell(sheet,first[0],first[1]),"Locked"))){DeclarationEntryFail(7);return false;}
   DeclarationEntrySelect(grid,sheet,first[0],first[1]);Control[] panel=roundtripOwner.Controls.Find("pnF5",true);
   if(panel.Length!=1||!panel[0].Visible||!panel[0].Enabled||!DeclarationEntryActive(sheet,first[0],first[1])||!DeclarationEntryGuard(grid)){DeclarationEntryFail(10);return false;}
   // REAL F5 through frmWinToKhai.ProcessCmdKey; never a direct row insert or a row/DTO write.
   declarationEntryRowInsertCount++;Record();SendKeys.SendWait("{F5}");Stopwatch clock=Stopwatch.StartNew();
   while(DeclarationEntryRowCount(tables[t])!=count+1&&clock.Elapsed.TotalSeconds<2){if(OriginalMessageVisible()){DeclarationEntryFail(17);return false;}Application.DoEvents();System.Threading.Thread.Sleep(10);}
   if(DeclarationEntryRowCount(tables[t])!=count+1){DeclarationEntryFail(7);return false;}
   return false;
  }
  for(int t=0;t<tables.Count;t++)if(DeclarationEntryStart(tables[t])!=Int32.Parse(declarationEntryPlan.Tables[t].Split('|')[1],CultureInfo.InvariantCulture)){DeclarationEntryFail(6);return false;}
  declarationEntryRowsAfter=DeclarationEntryEncodeRows(tables);declarationEntryRowsMatched=true;Record();return true;
 }

 // ---- Step 4: one fixed value per UI turn through the original editor ----
 [StructLayout(LayoutKind.Explicit,Size=28)]
 private struct DeclarationEntryKeyInput {
  [FieldOffset(0)] public uint Type;
  [FieldOffset(4)] public ushort Vk;
  [FieldOffset(6)] public ushort Scan;
  [FieldOffset(8)] public uint Flags;
  [FieldOffset(12)] public uint Time;
  [FieldOffset(16)] public IntPtr Extra;
 }
 [DllImport("user32.dll",EntryPoint="SendInput",SetLastError=true)] private static extern uint DeclarationEntrySendInput(uint count,[In] DeclarationEntryKeyInput[] inputs,int size);
 private static bool DeclarationEntryAscii(string value){foreach(char character in value)if(character<32||character>126)return false;return true;}
 // Non-ASCII text (e.g. "GIẢ LẬP") as real keyboard input: KEYEVENTF_UNICODE key down/up per character
 // to the focused original editor (x86 INPUT layout, 28 bytes). ASCII text keeps the proven SendKeys path.
 private bool TypeDeclarationEntryUnicode(Control grid,Control editor,string value){
  if(IntPtr.Size!=4||Marshal.SizeOf(typeof(DeclarationEntryKeyInput))!=28)throw new InvalidOperationException();
  foreach(char character in value){
   if(!DeclarationEntryGuard(grid)||!editor.ContainsFocus)return false;
   DeclarationEntryKeyInput[] inputs=new DeclarationEntryKeyInput[2];
   inputs[0].Type=1;inputs[0].Scan=character;inputs[0].Flags=0x0004;inputs[1].Type=1;inputs[1].Scan=character;inputs[1].Flags=0x0004|0x0002;
   if(DeclarationEntrySendInput(2,inputs,28)!=2)throw new InvalidOperationException();Application.DoEvents();
  }
  return true;
 }
 private static bool DeclarationEntryDate(object cell,string expected){
  DateTime wanted=DateTime.ParseExact(expected,"dd/MM/yyyy",CultureInfo.InvariantCulture);object value=Get(cell,"Value");DateTime date;
  if(value is DateTime)return ((DateTime)value).Date==wanted.Date;
  string text=Convert.ToString(value,CultureInfo.InvariantCulture);
  return DateTime.TryParseExact(text,new string[]{"dd/MM/yyyy","d/M/yyyy","yyyy-MM-dd","ddMMyyyy"},CultureInfo.InvariantCulture,DateTimeStyles.None,out date)&&date.Date==wanted.Date;
 }
 private static bool DeclarationEntryNumber(object cell,string expected){decimal actual,wanted;return Decimal.TryParse(Convert.ToString(Get(cell,"Value"),CultureInfo.InvariantCulture),NumberStyles.Float,CultureInfo.InvariantCulture,out actual)&&Decimal.TryParse(expected,NumberStyles.Number,CultureInfo.InvariantCulture,out wanted)&&actual==wanted;}
 private void EditDeclarationEntry(int index){
  if(index!=declarationEntryActionCount||index<0||index>=declarationEntryPlan.Entries.Length||index>29)throw new InvalidOperationException();
  Control grid;object sheet=DeclarationEntrySheet(out grid);SetStage(HtkkAutomationStage.DeclarationEntryEditing);Record();
  string[] parts=declarationEntryPlan.Entries[index].Split('|');string kind=parts[0];int[] at=DeclarationEntryCell(parts[1]);int row=at[0],column=at[1];
  if(row>=Convert.ToInt32(Get(sheet,"RowCount"))||column>=Convert.ToInt32(Get(sheet,"ColumnCount"))){DeclarationEntryFail(6);return;}
  object cell=Cell(sheet,row,column);bool locked=Convert.ToBoolean(Get(cell,"Locked"));string type=DeclarationEntryCellKind(cell);
  if(kind=="date-optional"&&locked){declarationEntrySigningDateLocked=true;declarationEntryActionCount++;Record();return;}
  if(locked){declarationEntryLockedMask|=1<<index;DeclarationEntryFail(8);return;}
  // Controltype 14 is WinSpreadProcess.InsertDateCell (MaskCellType "00/00/0000", typed ddMMyyyy like the
  // D1 signing date); a general/text date cell is typed dd/MM/yyyy and reported in declarationEntryDateTextMask.
  bool dateMask=type=="FarPoint.Win.Spread.CellType.MaskCellType"&&Convert.ToString(Get(Get(cell,"CellType"),"Mask"),CultureInfo.InvariantCulture)=="00/00/0000";
  bool dateText=type=="FarPoint.Win.Spread.CellType.GeneralCellType"||type=="FarPoint.Win.Spread.CellType.TextCellType";
  if((kind=="date"||kind=="date-optional")&&!dateMask&&dateText)declarationEntryDateTextMask|=1<<index;
  bool typeMatched=kind=="combo"?type=="FarPoint.Win.Spread.CellType.ComboBoxCellType":kind=="date"||kind=="date-optional"?dateMask||dateText:
   type!="FarPoint.Win.Spread.CellType.ComboBoxCellType"&&type!="FarPoint.Win.Spread.CellType.CheckBoxCellType"&&type!="FarPoint.Win.Spread.CellType.ButtonCellType"&&type!="FarPoint.Win.Spread.CellType.MaskCellType";
  if(!typeMatched){declarationEntryCellTypeMismatchMask|=1<<index;DeclarationEntryFail(9);return;}
  if(DeclarationKhbsEntryHeld(sheet,cell,kind,parts,row,column)){declarationEntryActionCount++;Record();return;}
  DeclarationEntrySelect(grid,sheet,row,column);
  if(!DeclarationEntryActive(sheet,row,column)||!DeclarationEntryGuard(grid)){DeclarationEntryFail(10);return;}
  Control editor=HtkkNativeUiHarness.BeginCellEdit(grid,sheet,row,column,true);
  if(editor==null||!editor.Visible||!editor.Enabled){DeclarationEntryFail(11);return;}
  editor.Focus();if(!editor.ContainsFocus||!DeclarationEntryGuard(grid)){DeclarationEntryFail(10);return;}
  if(kind=="combo"){EditDeclarationEntryCombo(grid,sheet,editor,index,parts,row,column);return;}
  editorKind=editor is TextBoxBase?"text-box":"other-control";
  string khbsBefore=CellText(sheet,row,column),khbsOpened=editor.Text;
  SendKeys.SendWait("^a");
  // A bổ sung round's cell can hold the previous version's value: also select it with the keyboard before typing over it.
  bool khbsRound=DeclarationKhbsMode()&&declarationKhbsRound>0;
  if(khbsRound&&khbsBefore.Length>0)SendKeys.SendWait("{END}+{HOME}");
  string value=parts[2];
  if(kind=="text"){
   // Bổ sung round: let the just-opened editor settle before the first key (runs 43705699385/43705701482: one character of
   // the planned text was missing, cell empty, editor focused, own foreground).
   if(khbsRound&&!DeclarationKhbsPrime(grid,editor,!DeclarationEntryAscii(value)))return;
   if(DeclarationEntryAscii(value))SendKeys.SendWait(EscapeSendKeys(value));else if(!TypeDeclarationEntryUnicode(grid,editor,value)){DeclarationEntryFail(10);return;}
   Stopwatch clock=Stopwatch.StartNew();while(editor.Text!=value&&clock.Elapsed.TotalSeconds<2){Application.DoEvents();System.Threading.Thread.Sleep(10);}
   if(khbsRound&&!DeclarationKhbsFirstKeyRepair(grid,editor,value,khbsBefore,khbsOpened))return;
   if(editor.Text!=value){ObserveDeclarationKhbsEntry(khbsBefore,khbsOpened,editor,value);declarationEntryMismatchMask|=1<<index;DeclarationEntryFail(12);return;}
  }else if(kind=="number"){if(khbsRound&&!DeclarationKhbsPrime(grid,editor,false))return;SendKeys.SendWait(value);if(khbsRound&&!DeclarationKhbsFirstKeyRepair(grid,editor,value,khbsBefore,khbsOpened))return;}
  else if(dateMask)SendKeys.SendWait(DateTime.ParseExact(value,"dd/MM/yyyy",CultureInfo.InvariantCulture).ToString("ddMMyyyy",CultureInfo.InvariantCulture));
  else{if(khbsRound&&!DeclarationKhbsPrime(grid,editor,false))return;SendKeys.SendWait(value);if(khbsRound&&!DeclarationKhbsFirstKeyRepair(grid,editor,value,khbsBefore,khbsOpened))return;}
  if(!DeclarationEntryGuard(grid)||!editor.ContainsFocus){DeclarationEntryFail(10);return;}
  SendKeys.SendWait("{TAB}");HtkkNativeUiHarness.CommitCellEdit(grid);Application.DoEvents();
  if(OriginalMessageVisible()){DeclarationEntryFail(17);return;}
  cell=Cell(sheet,row,column);
  bool matched=kind=="text"?CellText(sheet,row,column)==value:kind=="number"?DeclarationEntryNumber(cell,value):DeclarationEntryDate(cell,value);
  if(!matched){declarationEntryMismatchMask|=1<<index;DeclarationEntryFail(13);return;}
  declarationEntryActionCount++;Record();
 }
 // Combo bits: 1 FpCombo editor, 2 list item at plan index is the plan name, 4 no earlier item starts
 // with the search key, 8 initial selection empty, 16 search key moved the selection, 32 selection =
 // plan index after the key, 64 fallback ENTER (list) used, 128 list dropped, 256 selection = plan
 // index after the fallback arrows, 512 committed name, 1024 CellChange wrote the plan code.
 private void EditDeclarationEntryCombo(Control grid,object sheet,Control editor,int index,string[] parts,int row,int column){
  int planned=Int32.Parse(parts[2],CultureInfo.InvariantCulture);string key=parts[3],name=parts[4],code=parts[6];int[] codeCell=DeclarationEntryCell(parts[5]);int mask=0;
  if(declarationEntryComboCount>1||key.Length!=1||!DeclarationEntryAscii(key))throw new InvalidOperationException();
  int ordinal=declarationEntryComboCount++;
  Control vendor=FindVendorCombo(editor,0);
  if(vendor!=null){
   mask|=1;editorKind="combo";object list=Get(vendor,"List");System.Collections.IList sequence=list as System.Collections.IList;int count=sequence!=null?sequence.Count:Convert.ToInt32(Get(list,"Count"));
   PropertyInfo item=list.GetType().GetProperty("Item",new Type[]{typeof(int)});if(count<1||count>4096||(item==null&&sequence==null))throw new InvalidOperationException();
   bool earlier=false;
   for(int offset=0;offset<count&&offset<=planned;offset++){
    object entry=sequence!=null?sequence[offset]:item.GetValue(list,new object[]{offset});string text=entry==null?String.Empty:entry.ToString();
    if(offset==planned&&text==name)mask|=2;
    if(offset<planned&&text.Length>0&&Char.ToUpperInvariant(text[0])==Char.ToUpperInvariant(key[0]))earlier=true;
   }
   if(!earlier)mask|=4;
  }
  if((mask&7)!=7){DeclarationEntryComboMask(ordinal,mask);DeclarationEntryFail(14);return;}
  int before=Convert.ToInt32(Get(vendor,"SelectedIndex"));if(before==-1)mask|=8;
  // Original FpCombo AutoSearch: the leading character of the item name, typed into the editor.
  SendKeys.SendWait(key);Stopwatch clock=Stopwatch.StartNew();
  while(Convert.ToInt32(Get(vendor,"SelectedIndex"))==before&&clock.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}
  int after=Convert.ToInt32(Get(vendor,"SelectedIndex"));if(after!=before)mask|=16;if(after==planned)mask|=32;
  if(after!=planned){
   if(after!=before||OriginalMessageVisible()){DeclarationEntryComboMask(ordinal,mask);DeclarationEntryFail(15);return;}
   // Fallback, still keyboard only: ENTER shows the original list (FpCombo.OnKeyDown), DOWN moves
   // one item per key. Stops at the first key that does not advance or that leaves the cell.
   mask|=64;SendKeys.SendWait("{ENTER}");Application.DoEvents();
   if(!DeclarationEntryActive(sheet,row,column)||Get(grid,"EditingControl")==null||!DeclarationEntryGuard(grid)){DeclarationEntryComboMask(ordinal,mask);DeclarationEntryFail(18);return;}
   if(Convert.ToBoolean(Get(vendor,"DroppedDown")))mask|=128;
   for(int step=Convert.ToInt32(Get(vendor,"SelectedIndex"))+1;step<=planned;step++){
    SendKeys.SendWait("{DOWN}");clock=Stopwatch.StartNew();
    while(Convert.ToInt32(Get(vendor,"SelectedIndex"))!=step&&clock.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}
    if(Convert.ToInt32(Get(vendor,"SelectedIndex"))!=step||!DeclarationEntryActive(sheet,row,column)||Get(grid,"EditingControl")==null){DeclarationEntryComboMask(ordinal,mask);DeclarationEntryFail(15);return;}
   }
   if(Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned){DeclarationEntryComboMask(ordinal,mask);DeclarationEntryFail(15);return;}
   mask|=256;
  }
  if(!DeclarationEntryGuard(grid)){DeclarationEntryComboMask(ordinal,mask);DeclarationEntryFail(10);return;}
  SendKeys.SendWait("{TAB}");HtkkNativeUiHarness.CommitCellEdit(grid);Application.DoEvents();
  if(OriginalMessageVisible()){DeclarationEntryComboMask(ordinal,mask);DeclarationEntryFail(17);return;}
  // frmWinToKhai.winFpSpread_CellChange (control 87) writes the catalogue key into the SelectedValue cell.
  clock=Stopwatch.StartNew();while(CellText(sheet,codeCell[0],codeCell[1])!=code&&clock.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}
  if(CellText(sheet,row,column)==name)mask|=512;if(CellText(sheet,codeCell[0],codeCell[1])==code)mask|=1024;
  DeclarationEntryComboMask(ordinal,mask);
  if((mask&512)==0){declarationEntryMismatchMask|=1<<index;DeclarationEntryFail(13);return;}
  if((mask&1024)==0){declarationEntryMismatchMask|=1<<index;DeclarationEntryFail(16);return;}
  declarationEntryActionCount++;Record();
 }
 private void DeclarationEntryComboMask(int ordinal,int mask){if(ordinal==0)declarationEntryCombo1Mask=mask;else declarationEntryCombo2Mask=mask;Record();}

 // ---- Step 5: read the HTKK-computed cells (row taxes, table totals) and the final locks ----
 private bool InspectDeclarationEntrySheet(){
  Control grid;object sheet=DeclarationEntrySheet(out grid);SetStage(HtkkAutomationStage.DeclarationEntrySheetChecking);
  declarationEntrySheetMatched=InspectDeclarationGrid();declarationEntryLockFinalMask=DeclarationEntryLockMask(sheet);
  int[] signer=DeclarationEntryCell(declarationEntryPlan.SignerCell);declarationEntrySignerMatched=CellText(sheet,signer[0],signer[1])==FakeSigner;
  Record();return declarationEntrySheetMatched&&declarationEntryLockFinalMask==DeclarationEntryExpectedLocks();
 }

 // ---- Phase driver (one action per UI timer turn; nested pumping cannot re-enter) ----
 private void ContinueDeclarationEntry(){
  if(!OriginalRoundtripOwnerReady())return;
  if(declarationEntryPlan==null||!DeclarationEntryCase())throw new InvalidOperationException();
  declarationEntryBusy=true;
  try{
   if(declarationPhase=="entry-ready"){VerifyDeclarationEntryPins();if(!finished)declarationPhase="entry-choice";return;}
   if(declarationPhase=="entry-choice"){ChooseDeclarationEntryPart();if(!finished)declarationPhase="entry-rows";return;}
   if(declarationPhase=="entry-rows"){if(InsertDeclarationEntryRows()&&!finished)declarationPhase="entry-values";return;}
   if(declarationPhase=="entry-values"){
    EditDeclarationEntry(declarationEntryActionCount);if(finished)return;
    if(declarationEntryActionCount==declarationEntryPlannedCount){declarationEntryValuesMatched=declarationEntryMismatchMask==0&&declarationEntryLockedMask==0&&declarationEntryCellTypeMismatchMask==0;declarationPhase="entry-inspect";declarationEntryClock=Stopwatch.StartNew();Record();}
    return;
   }
   if(declarationPhase=="entry-inspect"){
    bool matched=InspectDeclarationEntrySheet();
    // Original recalculation may settle on a later UI turn; bounded wait.
    if(!matched&&declarationEntryClock.Elapsed.TotalSeconds<3)return;
    if(!matched){DeclarationEntryFail(20);return;}
    if(DeclarationKhbsMode()){DeclarationKhbsInputDone();return;}
    declarationPhase="export-start";SetStage(HtkkAutomationStage.DeclarationExportReadyWaiting);Record();return;
   }
   throw new InvalidOperationException();
  }finally{declarationEntryBusy=false;}
 }

 // The vendor's public tab rectangle of sheet `index` (FpSpread.GetSheetTabRectangle, read only; the 01-2/GTGT driver
 // uses the same geometry). Used by the 05-1/PBT combo edits to click the original sheet tab.
 private static object DeclarationSheetTabRectangle(Control grid,int index){
  MethodInfo geometry=grid.GetType().GetMethod("GetSheetTabRectangle",new Type[]{typeof(int)});if(geometry==null||!geometry.IsPublic)throw new InvalidOperationException();
  return geometry.Invoke(grid,new object[]{index});
 }

 // The public rectangle of item `index` of a ListBox (ListBox.GetItemRectangle, read only), as a boxed System.Drawing.Rectangle.
 // Used by the Z3 PL 01-1 combo edit to click the planned item of the open popup list.
 private static object DeclarationListItemRectangle(ListBox box,int index){
  MethodInfo geometry=typeof(ListBox).GetMethod("GetItemRectangle",new Type[]{typeof(int)});if(geometry==null||!geometry.IsPublic)throw new InvalidOperationException();
  return geometry.Invoke(box,new object[]{index});
 }

 // The real mouse cursor put on client point (x, y) of a control, as a user moves the mouse there, and read back (bounded).
 // FarPoint's popup message filter (PopupWindowHelperMessageFilter.PreFilterMessage) tests Cursor.Position, not the message's
 // point, on every mouse-button message while a list is open. Returns false when the cursor did not arrive there.
 [StructLayout(LayoutKind.Sequential)] private struct DeclarationScreenPoint { public int X; public int Y; }
 [DllImport("user32.dll",EntryPoint="ClientToScreen")] private static extern bool DeclarationClientToScreen(IntPtr window,ref DeclarationScreenPoint point);
 [DllImport("user32.dll",EntryPoint="SetCursorPos")] private static extern bool DeclarationSetCursorPos(int x,int y);
 [DllImport("user32.dll",EntryPoint="GetCursorPos")] private static extern bool DeclarationGetCursorPos(out DeclarationScreenPoint point);
 private static bool DeclarationPlaceCursor(Control control,int x,int y){
  DeclarationScreenPoint target=new DeclarationScreenPoint();target.X=x;target.Y=y;
  if(!DeclarationClientToScreen(control.Handle,ref target)||!DeclarationSetCursorPos(target.X,target.Y))return false;
  Stopwatch clock=Stopwatch.StartNew();DeclarationScreenPoint now;
  while(clock.Elapsed.TotalSeconds<1){Application.DoEvents();if(DeclarationGetCursorPos(out now)&&now.X==target.X&&now.Y==target.Y)return true;System.Threading.Thread.Sleep(10);}
  return false;
 }

 // Items/ItemData/Editable of a ComboBoxCellType cell (read only; 05-1/PBT combo edits). ItemData present for every item
 // marks the list winFpSpread_EnterCell builds with codes (GeneralFunctions.InsertCombobox, dictionary overload).
 private static void DeclarationComboCellItems(object cell,out string[] items,out string[] data,ref int mask){
  object type=Get(cell,"CellType");items=Get(type,"Items") as string[];data=Get(type,"ItemData") as string[];
  if(Convert.ToBoolean(Get(type,"Editable")))mask|=4;
  if(items!=null&&data!=null&&items.Length>0&&data.Length==items.Length)mask|=8;
 }
 // Whether a sheet column is shown (read only); the 05-1/PBT key entry starts from a visible neighbour of the combo cell.
 private static bool DeclarationColumnVisible(object sheet,int column){
  object columns=Get(sheet,"Columns");PropertyInfo item=columns.GetType().GetProperty("Item",new Type[]{typeof(int)});if(item==null)throw new InvalidOperationException();
  object entry=item.GetValue(columns,new object[]{column});return Convert.ToBoolean(Get(entry,"Visible"))&&Convert.ToSingle(Get(entry,"Width"),CultureInfo.InvariantCulture)>0;
 }
 // Columns a cell spans (read only; FarPoint Cell.ColumnSpan, 1 for an unmerged cell). Runs 46792374059 / 46792379405 (03-8/TNDN V33,
 // code 21, entry mask 1613, key offset 126): V33 spans V:Z, so its right neighbour W lies inside the merge; LEFT from W left the
 // span and landed on T (T:U). The key entry starts from the first cell after the span instead.
 private static int DeclarationCellSpan(object sheet,int row,int column){return Math.Max(1,Convert.ToInt32(Get(Cell(sheet,row,column),"ColumnSpan")));}
 // Locked state of one cell (read only; 05-1/PBT key-entry diagnostics).
 private static bool DeclarationCellLocked(object sheet,int row,int column){return Convert.ToBoolean(Get(Cell(sheet,row,column),"Locked"));}
 private static bool DeclarationCellListHasCodes(object sheet,int row,int column){
  object cell=Cell(sheet,row,column);if(DeclarationEntryCellKind(cell)!="FarPoint.Win.Spread.CellType.ComboBoxCellType")return false;
  int mask=0;string[] items,data;DeclarationComboCellItems(cell,out items,out data,ref mask);return (mask&8)!=0;
 }
 private static bool DeclarationSameItems(string[] left,string[] right){
  if(left==null||right==null||left.Length!=right.Length)return false;for(int i=0;i<left.Length;i++)if(left[i]!=right[i])return false;return true;
 }
 // The item texts of the original FpCombo editor list (read only), as the original-entry combo reads them.
 private static string[] DeclarationComboEditorItems(Control vendor){
  object list=Get(vendor,"List");System.Collections.IList sequence=list as System.Collections.IList;int count=sequence!=null?sequence.Count:Convert.ToInt32(Get(list,"Count"));
  PropertyInfo item=list.GetType().GetProperty("Item",new Type[]{typeof(int)});if(count<0||count>4096||(item==null&&sequence==null))throw new InvalidOperationException();
  string[] texts=new string[count];
  for(int i=0;i<count;i++){object entry=sequence!=null?sequence[i]:item.GetValue(list,new object[]{i});texts[i]=entry==null?String.Empty:entry.ToString();}
  return texts;
 }

 // ==== Native-case mode web-xml-import-tick-reexport (U5 3.1.0): original actions AFTER the original import ====
 // The web XML is imported as in every import case; then HtkkDeclarationCasePlans.ImportTick types its fixed edits
 // through the original editor and ticks its checkbox cells with SPACE (FpSpread.ButtonClicked -> ButtonClick_0),
 // one action per UI turn, so HTKK itself rebuilds what the XML cannot carry (PL 01 and CD of the NQ 43 reduction).
 // Then the shared sheet checks, original export, pinned XSD and whole-tree comparison run unchanged.
 // Never: Cell.Value/Text assignment, business helper calls, authored totals. Diagnostics are flags, counts, masks.
 private HtkkDeclarationTickPlan declarationTickPlan=null;
 private Stopwatch declarationTickClock=null;
 private bool declarationTickMethodPinsMatched=false,declarationTickEditsMatched=false,declarationTickTicksMatched=false,declarationTickReadbackMatched=false;
 private int declarationTickPlannedCount=0,declarationTickActionCount=0,declarationTickFailureCode=0,declarationTickMethodPinMask=0,declarationTickMismatchMask=0,declarationTickReadbackMask=0,declarationTickComboMask=0,declarationTickComboListCount=0,declarationTickComboOpenMask=0,declarationTickEntryMask=0,declarationTickEntryStartOffset=0,declarationTickEntryKeyOffset=0,declarationTickLockShape=0,declarationTickRefreshMask=0,declarationTickRefreshRowOffset=0,declarationTickGuardMask=0,declarationTickListSelectMask=0;
 private bool declarationTickPreviousListDropped=false;
 // Failure codes (declarationTickFailureCode), value-free:
 //  1 method pin   3 tick cell not a CheckBoxCellType   7 tick cell locked   12 tick cell already ticked   14 tick row hidden
 //  4 tick not applied   5 ticks/clear cells changed afterwards
 //  6 sheet metadata   8 edit cell locked   9 edit cell type   10 foreground/focus guard   11 editor   13 edit read-back
 //  16 combo code cell not written   17 original message   19 sheet of a combo edit not activated by its tab click
 //  20 sheet tab of a combo edit not inside the grid client area   14 combo list without the planned item
 //  15 combo keyboard selection did not reach the item   18 cell/editor lost during the combo keys
 //  21 the arrow key from the neighbour cell did not make the combo cell active (or changed its text)
 //  22 open catalogue list: no single visible popup ListBox with the editor's items, the planned item not fully inside it,
 //     or the real cursor could not be put on it
 // declarationTickComboMask (last combo edit, value-free): 1 FpCombo editor found, 2 planned name exactly once in the editor
 // list, 4 cell ComboBoxCellType Editable, 8 cell ItemData present for every item (the list winFpSpread_EnterCell builds
 // with codes; the template list of fpSpFormatTableCell has none), 16 keys moved the selection, 32 selection = item before
 // TAB, 64 ENTER dropped the list, 128 cell shows the name after commit, 256 code cell holds the code, 512 ItemData of the
 // item is the planned code, 1024 cell text empty after commit, 2048 editor text was the name before TAB, 4096 the cell
 // was entered by one real arrow key from its neighbour (clear when the previous TAB left it active, entry bit 32768), 8192 the planned name is in the editor list more than once.
 // Bits 4 and 8 are read after the key entry.
 // declarationTickComboListCount: items in the editor list of the last combo edit.
 // declarationTickEntryMask (key entry of the last combo edit, value-free): 1 right neighbour used, 2 left neighbour used,
 // 4 neighbour active before the key, 8 grid had the focus before the key, 16 target cell locked, 32 neighbour cell locked,
 // 64 active row unchanged after the key, 128 active column = target, 256 active column = neighbour (key did not move),
 // 512 active column elsewhere, 1024 editor open after the key (FpSpread.EditModePermanent, set by
 // WinSpreadProcess.WinSetupSpread), 2048 target text changed, 4096 original message, 8192 editor list differs from the
 // cell's list (edit restarted), 16384 target cell list has item codes after the key (built by winFpSpread_EnterCell),
 // 32768 the target was already the active cell with its row list (reached by the previous edit's TAB): no key sent.
 // declarationTickEntryStartOffset / declarationTickEntryKeyOffset: 128 + (active column - target column), clamped to 1..255,
 // when the combo edit starts / right after the arrow key (0 = not reached); the active row is reported by bit 64.
 // declarationTickLockShape (value-free, set when a tick cell is locked, code 7): 1 CE (thuế TNCN của dòng) > 0, 2 U ([15]) > 0,
 // 4 L ([11]) > 0, 8 the cell is ticked, 16 a bổ sung round (KHBS mode, round > 0), 128 recorded. CnkdHkd01TT50Nckt310.lockUnLockA_TK
 // sets AJ.Locked = !(CE > 0) for every row (AutoBindData_0, ButtonClick_0); 01CNKD-PL01-khbs-Q3-2026 run 43733544586 stopped there
 // in its bổ sung round (mismatch 16 = AJ291).
 // declarationTickRefreshMask (value-free; 01/CNKD PL 01 bổ sung, HtkkDeclarationCasePlans.KhbsTickRefresh): a tick cell found locked
 // in a bổ sung round although its CE > 0 (stale lock of lockUnLockA_TK) gets ONE refresh: the original SPACE on the planned
 // refresh checkbox (AJ of the empty TMĐT row). frmWinToKhai.winFpSpread_ButtonClicked -> WinDoWorkEvent.ButtonClick ->
 // CnkdHkd01TT50Nckt310.ButtonClick_0 runs lockUnLockA_TK first (AJ.Locked = !(CE > 0) for the rows of table_1), then clears and
 // locks the clicked AJ because its CE is 0; that row is not in table_1, so daySangPLGiamThue does not run for it. (The "Thêm phụ
 // lục" route does not reach AutoBindData_0: frmWinSelectPhuLuc.btnDongY_Click only processes newly ticked annex sheets.)
 // Bits: 1 attempted, 2 refresh cell is a CheckBoxCellType, 4 it was unlocked, 8 it was unticked, 16 SPACE sent, 32 refresh cell
 // unticked again afterwards, 64 the target tick cell unlocked afterwards, 128 an original message appeared, 256 recorded, 512 the
 // refresh cell was found by the scan (declarationTickRefreshRowOffset = its row minus the target row, value-free).
 // declarationTickGuardMask (value-free; the foreground/focus guard at the start of each combo edit, after the key entry or the
 // entry-32768 shortcut). Runs 44036861361 .. 44137145483 (Z3 PL 01-1): E30 passed, E31 stopped there every time with code 10
 // (entry mask 32768 without 16384: the guard failed before the cell list was read). Bits 1..2048 and 16384 describe the last
 // check: 1 owner is not the declaration window, 2 owner hidden or disabled, 4 grid hidden or disabled, 8 grid without focus,
 // 16 foreground window outside this process, 32 original message, 64 Form.ActiveForm is the owner, 128 the focused window is
 // a managed control of the owner outside the grid, 256 no managed control of this thread has the focus (GetFocus), 512 the grid
 // has an EditingControl, 1024 its FpCombo reports DroppedDown, 2048 the previous combo edit's FpCombo still reported
 // DroppedDown after its commit (E30: list-closed bit 32768 of declarationTickComboOpenMask was clear), 16384 recorded.
 // Sticky over the edits: 32768 the guard failed, 4096 the grid was focused once (grid.Focus(), as DeclarationEntrySelect does
 // before every other edit; only when the sole failing part is the grid focus and the owner is the active form), 8192 the
 // whole guard held after that.
 // declarationTickMismatchMask: bit = action index (edits first, then ticks). declarationTickReadbackMask: bits 0-7
 // readback cell i differs (diagnostic only), bits 8-11 tick i no longer ticked, bits 12-15 clear cell i ticked.
 private string DeclarationTickJson(){
  string q=((char)34).ToString();StringBuilder json=new StringBuilder();
  string[] names=new string[]{"declarationTickMethodPinsMatched","declarationTickEditsMatched","declarationTickTicksMatched","declarationTickReadbackMatched"};
  bool[] values=new bool[]{declarationTickMethodPinsMatched,declarationTickEditsMatched,declarationTickTicksMatched,declarationTickReadbackMatched};
  for(int index=0;index<names.Length;index++)json.Append(","+q+names[index]+q+":"+Bool(values[index]));
  names=new string[]{"declarationTickPlannedCount","declarationTickActionCount","declarationTickFailureCode","declarationTickMethodPinMask","declarationTickMismatchMask","declarationTickReadbackMask","declarationTickComboMask","declarationTickComboListCount","declarationTickComboOpenMask","declarationTickEntryMask","declarationTickEntryStartOffset","declarationTickEntryKeyOffset","declarationTickLockShape","declarationTickRefreshMask","declarationTickRefreshRowOffset","declarationTickGuardMask","declarationTickListSelectMask"};
  int[] counts=new int[]{declarationTickPlannedCount,declarationTickActionCount,declarationTickFailureCode,declarationTickMethodPinMask,declarationTickMismatchMask,declarationTickReadbackMask,declarationTickComboMask,declarationTickComboListCount,declarationTickComboOpenMask,declarationTickEntryMask,declarationTickEntryStartOffset,declarationTickEntryKeyOffset,declarationTickLockShape,declarationTickRefreshMask,declarationTickRefreshRowOffset,declarationTickGuardMask,declarationTickListSelectMask};
  for(int index=0;index<names.Length;index++)json.Append(","+q+names[index]+q+":"+counts[index].ToString(CultureInfo.InvariantCulture));
  return json.ToString();
 }
 private void RefreshDeclarationTickLocks(Control grid,object sheet,string column,int[] target){
  // Run 43758208221: the fixed cell AJ341 was not a checkbox (mask 265): the TMĐT table moves down with the rows of table_1. The
  // refresh cell is now found: the first cell of the planned column below the target that is a visible, unlocked, unticked
  // CheckBoxCellType whose row has CE <= 0 and is not a planned tick or clear cell (ButtonClick_0 then clears and locks it again).
  int mask=256|1;declarationTickRefreshMask=mask;Record();
  int rows=Convert.ToInt32(Get(sheet,"RowCount")),col=DeclarationEntryCell(column+"1")[1],found=-1;
  for(int row=target[0]+1;row<rows&&row<=target[0]+600&&found<0;row++){
   string a1=column+(row+1).ToString(CultureInfo.InvariantCulture);bool planned=false;
   foreach(string c in declarationTickPlan.Ticks)if(c==a1)planned=true;foreach(string c in declarationTickPlan.Unticked)if(c==a1)planned=true;
   if(planned||!RowVisible(sheet,row))continue;
   object candidate=Cell(sheet,row,col);
   if(DeclarationEntryCellKind(candidate)!="FarPoint.Win.Spread.CellType.CheckBoxCellType"||Convert.ToBoolean(Get(candidate,"Locked"))||Selected(Get(candidate,"Value")))continue;
   if(DeclarationTickPositive(sheet,"CE"+(row+1).ToString(CultureInfo.InvariantCulture)))continue;
   found=row;
  }
  if(found<0){declarationTickRefreshMask=mask;Record();return;}
  mask|=2|4|8|512;declarationTickRefreshRowOffset=Math.Min(1023,found-target[0]);int[] at=new int[]{found,col};
  declarationTickRefreshMask=mask;Record();
  DeclarationEntrySelect(grid,sheet,at[0],at[1]);
  if(!DeclarationEntryActive(sheet,at[0],at[1])||!DeclarationEntryGuard(grid)){DeclarationTickFail(10);return;}
  SendKeys.SendWait(" ");mask|=16;Stopwatch clock=Stopwatch.StartNew();
  do{
   if(OriginalMessageVisible()){mask|=128;declarationTickRefreshMask=mask;DeclarationTickFail(17);return;}
   if(!Convert.ToBoolean(Get(Cell(sheet,target[0],target[1]),"Locked")))break;
   Application.DoEvents();System.Threading.Thread.Sleep(10);
  }while(clock.Elapsed.TotalSeconds<3);
  if(!Selected(Get(Cell(sheet,at[0],at[1]),"Value")))mask|=32;if(!Convert.ToBoolean(Get(Cell(sheet,target[0],target[1]),"Locked")))mask|=64;
  declarationTickRefreshMask=mask;Record();
 }
 private bool DeclarationTickPositive(object sheet,string a1){int[] at=DeclarationEntryCell(a1);double value;return Double.TryParse(Convert.ToString(Get(Cell(sheet,at[0],at[1]),"Value"),CultureInfo.InvariantCulture),NumberStyles.Float,CultureInfo.InvariantCulture,out value)&&value>0;}
 private void DeclarationTickFail(int code){if(declarationTickFailureCode==0)declarationTickFailureCode=code;DeclarationTerminal(HtkkAutomationStage.DeclarationImportTickNotMatched);}
 private bool DeclarationTickSucceeded(){return declarationTickMethodPinsMatched&&declarationTickEditsMatched&&declarationTickTicksMatched&&declarationTickFailureCode==0&&declarationTickMismatchMask==0&&declarationTickPlannedCount>0&&declarationTickActionCount==declarationTickPlannedCount;}
 private void VerifyDeclarationTickPins(){
  SetStage(HtkkAutomationStage.DeclarationImportTickPinsChecking);declarationTickPlannedCount=declarationTickPlan.Edits.Length+declarationTickPlan.Ticks.Length;Record();
  declarationTickMethodPinMask=DeclarationMethodPinMask(declarationTickPlan.MethodPins);declarationTickMethodPinsMatched=declarationTickMethodPinMask==0;Record();
  if(!declarationTickMethodPinsMatched)DeclarationTickFail(1);
 }
 // One fixed number through the original editor ("^a", value, "{TAB}"), read back as Decimal.
 private void EditDeclarationTick(int index){
  if(index!=declarationTickActionCount||index<0||index>=declarationTickPlan.Edits.Length)throw new InvalidOperationException();
  if(declarationTickPlan.Edits[index].StartsWith("combo|",StringComparison.Ordinal)){EditDeclarationTickCombo(index);return;}
  string[] parts=declarationTickPlan.Edits[index].Split('|');
  // number|sheet|cell|value (01/TTS bảng kê): the sheet is made active by a real click on its tab (DeclarationTickActivate, as the
  // combo edits), then the same original editor path as on sheet 01. parts is shifted so parts[1]/parts[2] are cell/value.
  Control grid;object sheet;
  if(parts.Length==4){
   sheet=DeclarationTickSheet(parts[1],out grid);SetStage(HtkkAutomationStage.DeclarationImportTickEditing);Record();
   int activation=DeclarationTickActivate(grid,sheet);if(activation!=0){DeclarationTickFail(activation);return;}
   parts=new string[]{parts[0],parts[2],parts[3]};
  }
  else{sheet=DeclarationEntrySheet(out grid);SetStage(HtkkAutomationStage.DeclarationImportTickEditing);Record();}
  int[] at=DeclarationEntryCell(parts[1]);int row=at[0],column=at[1];
  if(row>=Convert.ToInt32(Get(sheet,"RowCount"))||column>=Convert.ToInt32(Get(sheet,"ColumnCount"))){DeclarationTickFail(6);return;}
  object cell=Cell(sheet,row,column);string type=DeclarationEntryCellKind(cell);
  if(Convert.ToBoolean(Get(cell,"Locked"))){declarationTickMismatchMask|=1<<index;DeclarationTickFail(8);return;}
  if(type=="FarPoint.Win.Spread.CellType.ComboBoxCellType"||type=="FarPoint.Win.Spread.CellType.CheckBoxCellType"||type=="FarPoint.Win.Spread.CellType.ButtonCellType"||type=="FarPoint.Win.Spread.CellType.MaskCellType"){declarationTickMismatchMask|=1<<index;DeclarationTickFail(9);return;}
  DeclarationEntrySelect(grid,sheet,row,column);
  if(!DeclarationEntryActive(sheet,row,column)||!DeclarationEntryGuard(grid)){DeclarationTickFail(10);return;}
  Control editor=HtkkNativeUiHarness.BeginCellEdit(grid,sheet,row,column,true);
  if(editor==null||!editor.Visible||!editor.Enabled){DeclarationTickFail(11);return;}
  editor.Focus();if(!editor.ContainsFocus||!DeclarationEntryGuard(grid)){DeclarationTickFail(10);return;}
  editorKind=editor is TextBoxBase?"text-box":"other-control";
  SendKeys.SendWait("^a");SendKeys.SendWait(parts[2]);
  if(!DeclarationEntryGuard(grid)||!editor.ContainsFocus){DeclarationTickFail(10);return;}
  // TAB ends the edit: FpSpread.Change -> winFpSpread_CellChange -> WinDoWorkEvent.CellChange -> CellChange_0.
  SendKeys.SendWait("{TAB}");HtkkNativeUiHarness.CommitCellEdit(grid);Application.DoEvents();
  if(OriginalMessageVisible()){DeclarationTickFail(17);return;}
  if(!DeclarationEntryNumber(Cell(sheet,row,column),parts[2])){declarationTickMismatchMask|=1<<index;DeclarationTickFail(13);return;}
  declarationTickActionCount++;Record();
 }
 // The grid of the declaration window and one of its sheets, read only (no activation).
 private object DeclarationTickSheet(string key,out Control grid){
  List<Control> grids=new List<Control>();int visited=0;GatherSpreads(roundtripOwner,grids,ref visited);if(grids.Count!=1)throw new InvalidOperationException();
  grid=grids[0];object sheet=DeclarationSheet(grid,key);if(sheet==null)throw new InvalidOperationException();
  object business=Global("InstanceClass");if(business==null||business.GetType().FullName!="TAX.HTKK.Business."+declarationPlan.BusinessClass)throw new InvalidOperationException();
  return sheet;
 }
 // The sheet of a combo edit made active the way a user does it and the way the 01-2/GTGT driver reaches its annex
 // (ClickOriginalAnnex12Tab): real WM_LBUTTONDOWN/UP posted at the centre of the vendor's public tab rectangle
 // (FpSpread.GetSheetTabRectangle), so FarPoint's own tab click runs HTKK's sheet-change handlers. Never ActiveSheet /
 // ActiveSheetIndex assignment, never a private handler. Release runs 43443803833 / 43443808734: Ctrl+PageDown/PageUp did
 // not change the sheet (failure 19). Geometry and coordinates are never reported. Returns 0, or 20 when the tab is not
 // fully inside the grid's client area (tab strip hidden or scrolled), 19 when the click did not activate the sheet.
 private int DeclarationTickActivate(Control grid,object sheet){
  if(Get(grid,"ActiveSheet")==sheet)return 0;
  object sheets=Get(grid,"Sheets");int count=Convert.ToInt32(Get(sheets,"Count"));PropertyInfo item=sheets.GetType().GetProperty("Item",new Type[]{typeof(int)});
  if(item==null||count<2||count>64)throw new InvalidOperationException();
  int index=-1;for(int i=0;i<count;i++)if(item.GetValue(sheets,new object[]{i})==sheet){if(index>=0)throw new InvalidOperationException();index=i;}
  if(index<0)throw new InvalidOperationException();
  object tab=DeclarationSheetTabRectangle(grid,index),client=Get(grid,"ClientRectangle");
  if(tab==null||client==null||tab.GetType().FullName!="System.Drawing.Rectangle"||client.GetType().FullName!="System.Drawing.Rectangle")throw new InvalidOperationException();
  int left=Convert.ToInt32(Get(tab,"X")),top=Convert.ToInt32(Get(tab,"Y")),width=Convert.ToInt32(Get(tab,"Width")),height=Convert.ToInt32(Get(tab,"Height")),clientWidth=Convert.ToInt32(Get(client,"Width")),clientHeight=Convert.ToInt32(Get(client,"Height"));
  if(left<0||top<0||width<1||height<1||clientWidth<1||clientHeight<1||clientWidth>32767||clientHeight>32767||(long)left+width>clientWidth||(long)top+height>clientHeight)return 20;
  grid.Focus();if(!DeclarationEntryGuard(grid))return 10;
  int x=left+width/2,y=top+height/2;IntPtr point=new IntPtr((y<<16)|(x&65535));
  if(!PostMessage(grid.Handle,0x0201,new IntPtr(1),point)||!PostMessage(grid.Handle,0x0202,IntPtr.Zero,point))throw new InvalidOperationException();
  // Posted messages are handled by this UI thread's pump; bounded wait.
  Stopwatch clock=Stopwatch.StartNew();
  while(Get(grid,"ActiveSheet")!=sheet&&clock.Elapsed.TotalSeconds<3){Application.DoEvents();if(OriginalMessageVisible())return 17;System.Threading.Thread.Sleep(10);}
  return Get(grid,"ActiveSheet")==sheet?0:19;
 }
 // 05-1/PBT combo edit (combo|sheet|cell|item name|code cell|item code): the original combobox cell of a table row is
 // entered by one arrow key (DeclarationTickEnterByKey; winFpSpread_EnterCell rebuilds its list from the row: loadCqtCapCucTheoDiaBanXa(mã xã) for Thuế tỉnh/CCT,
 // loadCqtCapChiCucTheoDiaBanXa(mã cấp cục, mã xã) for CQT quản lý), the item is chosen in the original editor list by
 // keys and committed with TAB; winFpSpread_CellChange maps it to its code (GetDMFromCombobox) and, for
 // Thuế tỉnh/CCT, rebuilds and clears CQT quản lý (setSviewCqtCapChiCucTheoMaCqtCuc_Dinamic), which the next edit
 // chooses again. Read back: the cell shows the name and the code cell holds the code.
 // Extra failure codes: 19 sheet not activated by the tab click, 20 sheet tab not visible, 16 code cell not written,
 // 21 key entry did not land on the cell.
 private void EditDeclarationTickCombo(int index){
  string[] parts=declarationTickPlan.Edits[index].Split('|');Control grid;object sheet=DeclarationTickSheet(parts[1],out grid);
  SetStage(HtkkAutomationStage.DeclarationImportTickEditing);Record();
  int[] at=DeclarationEntryCell(parts[2]),code=DeclarationEntryCell(parts[4]);int row=at[0],column=at[1];string name=parts[3];
  if(row>=Convert.ToInt32(Get(sheet,"RowCount"))||column>=Convert.ToInt32(Get(sheet,"ColumnCount"))||code[0]!=row){DeclarationTickFail(6);return;}
  object cell=Cell(sheet,row,column);
  if(Convert.ToBoolean(Get(cell,"Locked"))){declarationTickMismatchMask|=1<<index;DeclarationTickFail(8);return;}
  if(DeclarationEntryCellKind(cell)!="FarPoint.Win.Spread.CellType.ComboBoxCellType"){declarationTickMismatchMask|=1<<index;DeclarationTickFail(9);return;}
  int activation=DeclarationTickActivate(grid,sheet);if(activation!=0){DeclarationTickFail(activation);return;}
  // Entering the cell by a real arrow key raises winFpSpread_EnterCell, which rebuilds this cell's list from the row.
  int entry=DeclarationTickEnterByKey(grid,sheet,row,column);if(entry!=0){declarationTickMismatchMask|=1<<index;DeclarationTickCombo(0,0);DeclarationTickFail(entry);return;}
  if(!DeclarationEntryActive(sheet,row,column)||!DeclarationTickComboGuard(grid)){DeclarationTickFail(10);return;}
  int mask=(declarationTickEntryMask&32768)!=0?0:4096;string[] items,data;DeclarationComboCellItems(Cell(sheet,row,column),out items,out data,ref mask);
  if((mask&8)!=0){declarationTickEntryMask|=16384;Record();}
  // The editor EditModePermanent opened on entry is used; if its list is not the cell's (rebuilt) list, it is closed
  // unchanged and opened again on the cell, as a user leaving and re-entering edit mode.
  Control editor=Get(grid,"EditingControl") as Control;
  if(editor!=null){
   Control open=FindVendorCombo(editor,0);string[] shown=open==null?null:DeclarationComboEditorItems(open);
   if(open==null||items==null||!DeclarationSameItems(shown,items)){declarationTickEntryMask|=8192;Record();HtkkNativeUiHarness.CommitCellEdit(grid);Application.DoEvents();editor=null;
    if(OriginalMessageVisible()){DeclarationTickFail(17);return;}
    if(!DeclarationEntryActive(sheet,row,column)){DeclarationTickFail(21);return;}}
  }
  if(editor==null)editor=HtkkNativeUiHarness.BeginCellEdit(grid,sheet,row,column,true);
  if(editor==null||!editor.Visible||!editor.Enabled){DeclarationTickFail(11);return;}
  editor.Focus();if(!editor.ContainsFocus||!DeclarationEntryGuard(grid)){DeclarationTickFail(10);return;}
  editorKind="combo";
  // Run 43446837418 / 43446842273: the typed name was not kept (code 13). The item is now chosen as a user picks from the
  // list: ENTER shows it (FpCombo.OnKeyDown ShowList), DOWN/UP select the next/previous item (FpCombo.ProcessDialogKey
  // SelectNext/SelectPrevious), TAB closes it and commits; winFpSpread_CellChange then writes the item code.
  Control vendor=FindVendorCombo(editor,0);
  if(vendor==null){DeclarationTickCombo(mask,0);DeclarationTickFail(14);return;}
  mask|=1;string[] list=DeclarationComboEditorItems(vendor);int planned=-1,hits=0;
  for(int i=0;i<list.Length;i++)if(list[i]==name){planned=i;hits++;}
  if(hits>1)mask|=8192;
  if(hits!=1){DeclarationTickCombo(mask,list.Length);declarationTickMismatchMask|=1<<index;DeclarationTickFail(14);return;}
  mask|=2;if(data!=null&&items!=null&&planned<items.Length&&items[planned]==name&&planned<data.Length&&data[planned]==parts[5])mask|=512;
  int current=Convert.ToInt32(Get(vendor,"SelectedIndex"));bool listShown=false;
  // Run 43790936993 (Z3 PL 01-1 E30, code 18, combo mask 4619, list 4): FinishImportXML had cleared the cell, so nothing was
  // selected (SelectedIndex -1) and the first DOWN left the cell instead of selecting an item. With nothing selected the
  // list is shown first by ENTER (FpCombo.OnKeyDown ShowList), as a user opens it, and only then moved by DOWN/UP. Only for a
  // non-editable list (DC_ catalogue; combo mask bit 4 clear): the editable 05-1/PBT lists keep the path their runs passed with.
  // declarationTickComboMask 32768: nothing selected on entry; 16384: ENTER sent first. (Run 43804931601: the flag was first named
  // shown, the name of the editor-list local above; Windows csc refused it with CS0136, mcs did not.)
  // Run 43818219370 (E30 again, code 18, combo mask 53771): ENTER on the closed list ended the edit (no list shown, bit 64
  // clear). The list is now opened as a Windows combobox is: F4, then ALT+DOWN if F4 did not open it; if neither opens it
  // while the editor stays open, the item is typed (a non-editable list selects the item starting with the key). Each key
  // must leave the editor open on the cell (code 18 otherwise). declarationTickComboOpenMask: 1 F4 sent, 2 list open after
  // F4, 4 editor kept after F4, 8 ALT+DOWN sent, 16 list open after it, 32 editor kept after it, 64 item typed, 128 typed
  // item selected.
  // Run 43827106248 (E30, code 18, open mask 3): F4 opened the list (bit 2) but the full editor guard failed while it was open
  // (bit 4 clear): the dropped list has the focus, not the grid. While the list is open only a narrower guard holds (cell
  // still active, HTKK window foreground in this process, no original message); the item is picked in the open list by a real
  // click on it (keys do not choose an item of this list: see the runs below), then committed by TAB or read back.
  // declarationTickComboOpenMask (0..65535): 1 F4 sent, 2 open after F4, 4 editor kept after F4, 8 ALT+DOWN sent, 16 open
  // after it, 32 editor kept after it, 64 item typed, 128 typed item selected, 256 no editor after an open key, 512 active
  // cell moved, 1024 grid without focus, 2048 foreground not HTKK's window, 4096 original message, 8192 item click
  // posted, 16384 planned item selected after it, 32768 list closed after it.
  bool committed=false;
  // Run 46792376769 (03-8/TNDN E33, code 18, combo mask 4619, list 3): the imported loại showed its item (SelectedIndex 0, not -1),
  // so the DOWN of the keys path ran on this non-editable DC_09 list and moved the active cell, as on E30 before. A non-editable
  // list is now always chosen in its open list, whatever it showed.
  if(current!=planned&&(mask&4)==0){
   mask|=32768|16384;listShown=true;declarationTickComboOpenMask=0;
   string[] openKeys=new string[]{"{F4}","%{DOWN}"};
   for(int openIndex=0;openIndex<openKeys.Length&&!Convert.ToBoolean(Get(vendor,"DroppedDown"));openIndex++){
    declarationTickComboOpenMask|=openIndex==0?1:8;Record();
    SendKeys.SendWait(openKeys[openIndex]);Stopwatch opening=Stopwatch.StartNew();
    while(!Convert.ToBoolean(Get(vendor,"DroppedDown"))&&opening.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}
    bool dropped=Convert.ToBoolean(Get(vendor,"DroppedDown"));
    declarationTickComboOpenMask|=DeclarationComboOpenState(grid,sheet,row,column);
    if(dropped){declarationTickComboOpenMask|=openIndex==0?2:16;Record();break;}
    if(!DeclarationEntryActive(sheet,row,column)||Get(grid,"EditingControl")==null||!DeclarationEntryGuard(grid)){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
    declarationTickComboOpenMask|=openIndex==0?4:32;Record();
   }
   if(Convert.ToBoolean(Get(vendor,"DroppedDown"))){
    mask|=64;
    if((declarationTickComboOpenMask&(512|2048|4096))!=0){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
    // Runs 44036861361 .. 46123553622 (E31 code 10, the list left dropped), 46139882019 (E30 code 15) and 46147224110 (E30 code
    // 18, open mask 1539 = 512 active cell moved, list select mask 0x7F7F: the index stayed one below the planned item): no key
    // chooses an item of this open list. FarPoint.Win.dll (5.8.2, fae1320c…4d2a): the popup is a Form holding one ListBox; its
    // KeyDown handler forwards every key but ENTER, ESC and ALT+UP/DOWN as WM_KEYDOWN to FpCombo.WndProc, where the grid's editor
    // key handling treats UP/DOWN as cell navigation (the active cell moved), so FpCombo.SelectNext never runs; its MouseMove
    // handler moves the ListBox highlight under the cursor with SelectedIndexChanged suppressed, so the ListBox selection and
    // FpCombo.SelectedIndex can differ; a real click selects (WM_LBUTTONDOWN: ListBox SelectedIndexChanged -> FpCombo index) and
    // its MouseUp handler sets the editor text from that index, ShowList(false), OnItemSubmited, and focuses FpCombo again. So
    // the item is chosen as a user picks it: a real WM_LBUTTONDOWN/UP posted at the centre of the planned item's public
    // rectangle (ListBox.GetItemRectangle) in the one visible popup ListBox whose items are the editor's list, as the sheet tab
    // click does (DeclarationTickActivate). Never SelectedIndex/DroppedDown assignment. The click counts only when the list
    // closed and FpCombo's index is the planned item; the edit is then committed by TAB through the full guard when the editor
    // is still on the cell, or read back when the pick already ended it. Geometry is never reported. Failure 22: no single
    // matching popup ListBox, or the planned item not fully inside it.
    // declarationTickComboOpenMask 8192 = item click posted, 16384 = FpCombo index is the planned item after it (and, when the
    // pick ended the edit, the cell and code were read back). declarationTickListSelectMask (value-free): bits 0-7 = 128 +
    // (popup ListBox SelectedIndex - planned) before the click, bits 8-15 = 128 + (FpCombo SelectedIndex - planned) after it
    // (clamped 1..255, 0 = not reached).
    ListBox popup=DeclarationOpenComboList(list);
    if(popup==null){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(22);return;}
    declarationTickListSelectMask=DeclarationColumnOffset(popup.SelectedIndex,planned);Record();
    object item=DeclarationListItemRectangle(popup,planned),inside=Get(popup,"ClientRectangle");
    if(item==null||inside==null||item.GetType().FullName!="System.Drawing.Rectangle"||inside.GetType().FullName!="System.Drawing.Rectangle")throw new InvalidOperationException();
    int left=Convert.ToInt32(Get(item,"X")),top=Convert.ToInt32(Get(item,"Y")),width=Convert.ToInt32(Get(item,"Width")),height=Convert.ToInt32(Get(item,"Height")),insideWidth=Convert.ToInt32(Get(inside,"Width")),insideHeight=Convert.ToInt32(Get(inside,"Height"));
    if(left<0||top<0||width<1||height<1||insideWidth<1||insideHeight<1||insideWidth>32767||insideHeight>32767||(long)left+width>insideWidth||(long)top+height>insideHeight){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(22);return;}
    int x=left+width/2,y=top+height/2;IntPtr point=new IntPtr((y<<16)|(x&65535));
    // Run 46150896739 (E30 code 15, open mask 41987: click posted, list closed; list select mask 0x7F7F): the list closed
    // without a pick. FarPoint.Win.dll: while a list is open, PopupWindowHelperMessageFilter.PreFilterMessage takes every
    // mouse-button message (WM_LBUTTONDOWN 513, ...) and tests Cursor.Position against the popup's bounds; outside, it raises
    // PopupCancel (FpCombo: ShowList(false)) and eats the message, so the ListBox never saw the click. The real cursor is
    // therefore put on the item first, as a user moves the mouse there (code 22 when it does not arrive), then the click is posted.
    if(!DeclarationPlaceCursor(popup,x,y)){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(22);return;}
    if(!Convert.ToBoolean(Get(vendor,"DroppedDown"))||OriginalMessageVisible()){declarationTickComboOpenMask|=DeclarationComboOpenState(grid,sheet,row,column);DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
    declarationTickComboOpenMask|=8192;Record();
    if(!PostMessage(popup.Handle,0x0201,new IntPtr(1),point)||!PostMessage(popup.Handle,0x0202,IntPtr.Zero,point))throw new InvalidOperationException();
    Stopwatch closing=Stopwatch.StartNew();
    while(Convert.ToBoolean(Get(vendor,"DroppedDown"))&&closing.Elapsed.TotalSeconds<2){Application.DoEvents();if(OriginalMessageVisible())break;System.Threading.Thread.Sleep(10);}
    Application.DoEvents();
    if(!Convert.ToBoolean(Get(vendor,"DroppedDown")))declarationTickComboOpenMask|=32768;
    DeclarationTickListSelect(vendor,planned);
    if(OriginalMessageVisible()){declarationTickComboOpenMask|=4096;DeclarationTickCombo(mask,list.Length);DeclarationTickFail(17);return;}
    if((declarationTickComboOpenMask&32768)==0){declarationTickComboOpenMask|=DeclarationComboOpenState(grid,sheet,row,column);DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
    if(Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(15);return;}
    if(Get(grid,"EditingControl")!=null&&DeclarationEntryActive(sheet,row,column)){declarationTickComboOpenMask|=16384;Record();}
    else{
     // The pick ended the edit (SpreadView StopCellEditing after a list pick): accepted when HTKK shows the name and wrote the code.
     Stopwatch written=Stopwatch.StartNew();
     while(CellText(sheet,code[0],code[1])!=parts[5]&&written.Elapsed.TotalSeconds<2){Application.DoEvents();System.Threading.Thread.Sleep(10);}
     if(CellText(sheet,row,column)!=name||CellText(sheet,code[0],code[1])!=parts[5]){declarationTickComboOpenMask|=DeclarationComboOpenState(grid,sheet,row,column);DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
     declarationTickComboOpenMask|=16384;committed=true;
    }
    Record();
   }else{
    declarationTickComboOpenMask|=64;Record();SendKeys.SendWait(name);Stopwatch typing=Stopwatch.StartNew();
    while(Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned&&typing.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}
    if(!DeclarationEntryActive(sheet,row,column)||Get(grid,"EditingControl")==null||!DeclarationEntryGuard(grid)){declarationTickComboOpenMask|=DeclarationComboOpenState(grid,sheet,row,column);DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
    if(Convert.ToInt32(Get(vendor,"SelectedIndex"))==planned)declarationTickComboOpenMask|=128;
    Record();
   }
  }
  if(!committed&&Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned){
   // DOWN/UP first (FpCombo selects when AcceptsArrowKeys or its list is shown); if a key does not move the selection, ENTER
   // shows the list once and the key is repeated. Every step must move the selection by itself.
   for(int step=0;step<=list.Length+1&&Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned;step++){
    int before=Convert.ToInt32(Get(vendor,"SelectedIndex"));
    SendKeys.SendWait(before<planned?"{DOWN}":"{UP}");Stopwatch wait=Stopwatch.StartNew();
    while(Convert.ToInt32(Get(vendor,"SelectedIndex"))==before&&wait.Elapsed.TotalSeconds<1){Application.DoEvents();System.Threading.Thread.Sleep(10);}
    if(!DeclarationEntryActive(sheet,row,column)||Get(grid,"EditingControl")==null||!DeclarationEntryGuard(grid)){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
    if(Convert.ToInt32(Get(vendor,"SelectedIndex"))==before){
     if(listShown){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(15);return;}
     listShown=true;SendKeys.SendWait("{ENTER}");Application.DoEvents();
     if(!DeclarationEntryActive(sheet,row,column)||Get(grid,"EditingControl")==null||!DeclarationEntryGuard(grid)){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}
     if(Convert.ToBoolean(Get(vendor,"DroppedDown")))mask|=64;
     continue;
    }
    mask|=16;
   }
   if(Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(15);return;}
  }
  mask|=32;if(String.Equals(editor.Text,name)||String.Equals(vendor.Text,name))mask|=2048;
  if(!committed){
   if(!DeclarationEntryGuard(grid)){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(10);return;}
   SendKeys.SendWait("{TAB}");HtkkNativeUiHarness.CommitCellEdit(grid);Application.DoEvents();
  }
  declarationTickPreviousListDropped=Convert.ToBoolean(Get(vendor,"DroppedDown"));
  if(OriginalMessageVisible()){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(17);return;}
  Stopwatch clock=Stopwatch.StartNew();
  while(CellText(sheet,code[0],code[1])!=parts[5]&&clock.Elapsed.TotalSeconds<2){Application.DoEvents();System.Threading.Thread.Sleep(10);}
  string text=CellText(sheet,row,column);if(text==name)mask|=128;if(String.IsNullOrEmpty(text))mask|=1024;if(CellText(sheet,code[0],code[1])==parts[5])mask|=256;
  DeclarationTickCombo(mask,list.Length);
  if((mask&128)==0){declarationTickMismatchMask|=1<<index;DeclarationTickFail(13);return;}
  if((mask&256)==0){declarationTickMismatchMask|=1<<index;DeclarationTickFail(16);return;}
  declarationTickActionCount++;Record();
 }
 // Release runs 43454666564 / 43454672384 (code 14, list 66, combo mask 1 on the second row): SheetView.SetActiveCell
 // does not raise FpSpread.EnterCell (FarPoint raises it from SpreadView navigation: keys, mouse), so the row-2 cell kept
 // the template list of WinSpreadProcess.fpSpFormatTableCellTemplate (getAllTextCqtCucMoi: '' and every cục name, no
 // codes, not editable; 'Thuế Thành phố Hải Phòng' is in it twice, 10300 and 10700). Row 1 passed on that list only
 // because its names are unique there. As EnterImportedAnnex12HeadByKey does for the 01-2/GTGT head authority, the active
 // cell is put on a visible neighbour in the same row (nothing is written, not editing) and one real arrow key moves it onto
 // the combo cell, so the vendor raises EnterCell and winFpSpread_EnterCell builds the row's own list
 // (GeneralFunctions.InsertCombobox with item codes, Editable). Returns 0, 10 (guard), 17 (original message) or 21.
 private static int DeclarationColumnOffset(int active,int column){return Math.Max(1,Math.Min(255,128+active-column));}
 private int DeclarationTickEnterByKey(Control grid,object sheet,int row,int column){
  int count=Convert.ToInt32(Get(sheet,"ColumnCount")),from=-1,entry=0;string key=null;
  declarationTickEntryStartOffset=DeclarationColumnOffset(Convert.ToInt32(Get(sheet,"ActiveColumnIndex")),column);declarationTickEntryKeyOffset=0;
  // Run 43467508100 / 43467516282 (code 21 on J44, entry mask 1613): after the I44 edit its TAB had already moved the active
  // cell on, as for a user; when that navigation left the target active with its own row list (item codes, which only
  // winFpSpread_EnterCell/InsertCombobox give), it is used as it is and no key is sent.
  if(DeclarationEntryActive(sheet,row,column)&&DeclarationCellListHasCodes(sheet,row,column)){declarationTickEntryMask=32768;Record();return 0;}
  int span=DeclarationCellSpan(sheet,row,column);
  if(column+span<count&&DeclarationColumnVisible(sheet,column+span)){from=column+span;key="{LEFT}";entry|=1;}
  else if(column>0&&DeclarationColumnVisible(sheet,column-1)){from=column-1;key="{RIGHT}";entry|=2;}
  // Run 46930831159 (03TNDN-annex033a-khac-tinh-Y2026, code 21, entry mask 0 on 03-3A F69): Thuế tỉnh F:I of a 03-3A block header has
  // hidden columns on both sides (E, J), so neither direct neighbour was visible and no key was sent. The nearest visible column of
  // the row is used instead; the arrow key skips the hidden columns as it does for a user, and lands on the span's first cell.
  else{int right=column+span,left=column-1;while(right<count&&!DeclarationColumnVisible(sheet,right))right++;while(left>=0&&!DeclarationColumnVisible(sheet,left))left--;
   if(right<count){from=right;key="{LEFT}";entry|=1;}else if(left>=0){from=left;key="{RIGHT}";entry|=2;}}
  declarationTickEntryMask=entry;Record();
  if(from<0||!RowVisible(sheet,row)||!DeclarationColumnVisible(sheet,column))return 21;
  if(DeclarationCellLocked(sheet,row,column))entry|=16;if(DeclarationCellLocked(sheet,row,from))entry|=32;
  DeclarationEntrySelect(grid,sheet,row,from);
  if(DeclarationEntryActive(sheet,row,from))entry|=4;if(grid.ContainsFocus)entry|=8;declarationTickEntryMask=entry;Record();
  if(!DeclarationEntryActive(sheet,row,from)||Get(grid,"EditingControl")!=null||!DeclarationEntryGuard(grid))return 10;
  string before=CellText(sheet,row,column);
  SendKeys.SendWait(key);Application.DoEvents();
  int activeRow=Convert.ToInt32(Get(sheet,"ActiveRowIndex")),activeColumn=Convert.ToInt32(Get(sheet,"ActiveColumnIndex"));
  declarationTickEntryKeyOffset=DeclarationColumnOffset(activeColumn,column);
  if(activeRow==row)entry|=64;entry|=activeColumn==column?128:activeColumn==from?256:512;
  if(Get(grid,"EditingControl")!=null)entry|=1024;if(CellText(sheet,row,column)!=before)entry|=2048;
  bool message=OriginalMessageVisible();if(message)entry|=4096;
  declarationTickEntryMask=entry;Record();
  if(message)return 17;
  // Run 43458934594 / 43458941619 (code 21): HTKK runs the grid with EditModePermanent, so entering a cell opens its
  // editor as it does for a user; an open editor on the target cell is accepted.
  // Runs 46814132614 / 46814137928 (03-8/TNDN V33, code 21, entry mask 3277: the key landed on the cell, editor open, text changed):
  // entering an imported Thuế tỉnh cell rebuilt its list (winFpSpread_EnterCell) and its text with it. A text change is accepted
  // only for a combobox whose list now carries item codes (EnterCell's own list); the pick and the read-back then decide.
  if(!DeclarationEntryActive(sheet,row,column))return 21;
  if(CellText(sheet,row,column)!=before&&!DeclarationCellListHasCodes(sheet,row,column))return 21;
  return 0;
 }
 // Value-free state of the combo edit after an open key (declarationTickComboOpenMask bits 256..4096).
 private int DeclarationComboOpenState(Control grid,object sheet,int row,int column){
  int state=0;uint pid;GetWindowThreadProcessId(GetForegroundWindow(),out pid);
  if(Get(grid,"EditingControl")==null)state|=256;if(!DeclarationEntryActive(sheet,row,column))state|=512;if(!grid.ContainsFocus)state|=1024;
  if(pid!=(uint)Process.GetCurrentProcess().Id)state|=2048;if(OriginalMessageVisible())state|=4096;
  return state;
 }
 // Value-free parts of DeclarationEntryGuard and of the focus (declarationTickGuardMask bits 1..2048), read only.
 private int DeclarationGuardState(Control grid){
  int state=0;Form owner=grid.FindForm();uint pid;GetWindowThreadProcessId(GetForegroundWindow(),out pid);
  if(owner==null||owner!=roundtripOwner||owner.GetType().FullName!="HTKK.frmWinToKhai")state|=1;else if(!owner.Visible||!owner.Enabled)state|=2;
  if(!grid.Visible||!grid.Enabled)state|=4;if(!grid.ContainsFocus)state|=8;
  if(pid!=(uint)Process.GetCurrentProcess().Id)state|=16;if(OriginalMessageVisible())state|=32;
  if(owner!=null&&Form.ActiveForm==owner)state|=64;
  Control focused=Control.FromHandle(GetFocus());
  if(focused==null)state|=256;else if(owner!=null&&owner.Contains(focused)&&focused!=grid&&!grid.Contains(focused))state|=128;
  Control editing=Get(grid,"EditingControl") as Control;
  if(editing!=null){state|=512;Control dropped=FindVendorCombo(editing,0);if(dropped!=null&&Convert.ToBoolean(Get(dropped,"DroppedDown")))state|=1024;}
  if(declarationTickPreviousListDropped)state|=2048;
  return state;
 }
 // DeclarationEntryGuard at the start of a combo edit, with its value-free parts recorded. When only the grid focus is missing
 // while the owner is the active form, the grid is focused once (grid.Focus(), the call DeclarationEntrySelect makes before every
 // other edit) and the whole guard is checked again; nothing else is retried.
 private bool DeclarationTickComboGuard(Control grid){
  int sticky=declarationTickGuardMask&(4096|8192|32768),state=DeclarationGuardState(grid)|16384;
  if(DeclarationEntryGuard(grid)){declarationTickGuardMask=sticky|state;Record();return true;}
  sticky|=32768;
  if((state&(1|2|4|16|32))==0&&(state&(8|64))==(8|64)){
   sticky|=4096;declarationTickGuardMask=sticky|state;Record();
   grid.Focus();Application.DoEvents();
   if(DeclarationEntryGuard(grid)){sticky|=8192;declarationTickGuardMask=sticky|state;Record();return true;}
  }
  declarationTickGuardMask=sticky|state;Record();return false;
 }
 // The one visible popup list of the open FpCombo: a visible top-level Form of this process holding exactly one ListBox whose
 // items are the editor's list (FpCombo.ShowList builds that Form). Read only; null when none or several match.
 private static ListBox DeclarationOpenComboList(string[] items){
  ListBox found=null;
  foreach(Form form in Application.OpenForms){
   if(form==null||form.IsDisposed||!form.Visible||form.Controls.Count!=1)continue;
   ListBox box=form.Controls[0] as ListBox;
   if(box==null||box.GetType()!=typeof(ListBox)||!box.Visible||!box.IsHandleCreated||box.Items.Count!=items.Length)continue;
   bool same=true;for(int i=0;i<items.Length&&same;i++)same=box.Items[i]!=null&&box.Items[i].ToString()==items[i];
   if(!same)continue;
   if(found!=null)return null;
   found=box;
  }
  return found;
 }
 private void DeclarationTickListSelect(Control vendor,int planned){declarationTickListSelectMask=(declarationTickListSelectMask&255)|(DeclarationColumnOffset(Convert.ToInt32(Get(vendor,"SelectedIndex")),planned)<<8);Record();}
 private void DeclarationTickCombo(int mask,int count){declarationTickComboMask=mask;declarationTickComboListCount=Math.Min(count,4096);Record();}
 // SPACE on an open, unticked original checkbox: FpSpread.ButtonClicked -> frmWinToKhai.winFpSpread_ButtonClicked
 // -> WinDoWorkEvent.ButtonClick -> ButtonClick_0 (daySangPLGiamThue, capNhatToKhai).
 private void TickDeclarationImport(int index){
  int action=declarationTickPlan.Edits.Length+index;
  if(action!=declarationTickActionCount||index<0||index>=declarationTickPlan.Ticks.Length)throw new InvalidOperationException();
  Control grid;object sheet=DeclarationEntrySheet(out grid);SetStage(HtkkAutomationStage.DeclarationImportTickInvoking);Record();
  int[] at=DeclarationEntryCell(declarationTickPlan.Ticks[index]);
  if(at[0]>=Convert.ToInt32(Get(sheet,"RowCount"))||at[1]>=Convert.ToInt32(Get(sheet,"ColumnCount"))){DeclarationTickFail(6);return;}
  object cell=Cell(sheet,at[0],at[1]);
  // Distinct value-free codes for the four preconditions (release run 43136692872 could only report code 3).
  int precondition=DeclarationEntryCellKind(cell)!="FarPoint.Win.Spread.CellType.CheckBoxCellType"?3:Convert.ToBoolean(Get(cell,"Locked"))?7:Selected(Get(cell,"Value"))?12:!RowVisible(sheet,at[0])?14:0;
  if(precondition==7){
   int shape=128;string row=(at[0]+1).ToString(CultureInfo.InvariantCulture);
   if(DeclarationTickPositive(sheet,"CE"+row))shape|=1;if(DeclarationTickPositive(sheet,"U"+row))shape|=2;if(DeclarationTickPositive(sheet,"L"+row))shape|=4;if(Selected(Get(cell,"Value")))shape|=8;if(DeclarationKhbsMode()&&declarationKhbsRound>0)shape|=16;
   declarationTickLockShape=shape;
   // One original refresh of the stale locks (bổ sung round only, CE > 0, a reviewed refresh cell), then this tick is retried.
   string refresh=HtkkDeclarationCasePlans.KhbsTickRefresh(declarationPlan.CaseId);
   if(refresh!=null&&(shape&17)==17&&declarationTickRefreshMask==0){RefreshDeclarationTickLocks(grid,sheet,refresh,at);if(!finished)return;}
  }
  if(precondition!=0){declarationTickMismatchMask|=1<<action;DeclarationTickFail(precondition);return;}
  DeclarationEntrySelect(grid,sheet,at[0],at[1]);
  if(!DeclarationEntryActive(sheet,at[0],at[1])||!DeclarationEntryGuard(grid)){DeclarationTickFail(10);return;}
  SendKeys.SendWait(" ");Stopwatch clock=Stopwatch.StartNew();bool ticked=false;
  do{
   if(OriginalMessageVisible()){DeclarationTickFail(17);return;}
   ticked=Selected(Get(Cell(sheet,at[0],at[1]),"Value"));if(ticked)break;
   Application.DoEvents();System.Threading.Thread.Sleep(10);
  }while(clock.Elapsed.TotalSeconds<3);
  if(!ticked){declarationTickMismatchMask|=1<<action;DeclarationTickFail(4);return;}
  declarationTickActionCount++;Record();
 }
 // Ticks still ticked, clear cells still clear (gating); readbacks of HTKK-written cells (diagnostic mask only).
 private bool InspectDeclarationTick(){
  // Read only: a combo edit of another sheet may have left that sheet active.
  // The case's main sheet (first SheetNames key): "01" for the earlier forms, "03" for 03/TNDN (run 46814135411: N8 has no sheet
  // "01", DeclarationTickSheet threw after the four 03-8 edits, stage declaration-import-tick-editing, operation-not-established).
  Control grid;object sheet=DeclarationTickSheet(declarationPlan.SheetNames[0].Split('|')[0],out grid);SetStage(HtkkAutomationStage.DeclarationImportTickReadbackChecking);int mask=0;
  for(int index=0;index<declarationTickPlan.Readbacks.Length;index++){string[] parts=declarationTickPlan.Readbacks[index].Split('|');int[] at=DeclarationEntryCell(parts[0]);if(CellText(sheet,at[0],at[1])!=parts[1])mask|=1<<index;}
  for(int index=0;index<declarationTickPlan.Ticks.Length;index++){int[] at=DeclarationEntryCell(declarationTickPlan.Ticks[index]);if(!Selected(Get(Cell(sheet,at[0],at[1]),"Value")))mask|=1<<(8+index);}
  for(int index=0;index<declarationTickPlan.Unticked.Length;index++){int[] at=DeclarationEntryCell(declarationTickPlan.Unticked[index]);object cell=Cell(sheet,at[0],at[1]);if(DeclarationEntryCellKind(cell)!="FarPoint.Win.Spread.CellType.CheckBoxCellType"||Selected(Get(cell,"Value")))mask|=1<<(12+index);}
  declarationTickReadbackMask=mask;declarationTickReadbackMatched=(mask&0xFF)==0;declarationTickTicksMatched=(mask&0xFF00)==0;Record();
  return mask==0;
 }
 private void ContinueDeclarationTick(){
  if(!OriginalRoundtripOwnerReady())return;
  if(declarationTickPlan==null||declarationEntryPlan!=null||!roundtripImportSucceeded)throw new InvalidOperationException();
  declarationEntryBusy=true;
  try{
   if(declarationPhase=="tick-pins"){VerifyDeclarationTickPins();if(!finished)declarationPhase="tick-edits";return;}
   if(declarationPhase=="tick-edits"){
    EditDeclarationTick(declarationTickActionCount);if(finished)return;
    // A plan without ticks (PL 03: the edit alone runs capNhatToKhai) goes straight to the read-back.
    if(declarationTickActionCount==declarationTickPlan.Edits.Length){declarationTickEditsMatched=declarationTickMismatchMask==0;if(declarationTickPlan.Ticks.Length==0){declarationPhase="tick-inspect";declarationTickClock=Stopwatch.StartNew();}else declarationPhase="tick-ticks";Record();}
    return;
   }
   if(declarationPhase=="tick-ticks"){
    TickDeclarationImport(declarationTickActionCount-declarationTickPlan.Edits.Length);if(finished)return;
    if(declarationTickActionCount==declarationTickPlannedCount){declarationPhase="tick-inspect";declarationTickClock=Stopwatch.StartNew();Record();}
    return;
   }
   if(declarationPhase=="tick-inspect"){
    bool settled=InspectDeclarationTick();
    // Original recalculation may settle on a later UI turn; bounded wait. Readbacks never stop the case.
    if(!settled&&declarationTickClock.Elapsed.TotalSeconds<3)return;
    if(!declarationTickTicksMatched){DeclarationTickFail(5);return;}
    declarationPhase="import-inspect";declarationClock=Stopwatch.StartNew();SetStage(HtkkAutomationStage.DeclarationImportSheetChecking);Record();return;
   }
   throw new InvalidOperationException();
  }finally{declarationEntryBusy=false;}
 }
}
