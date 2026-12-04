"""Trusted adapter/case metadata. Private plans cannot select arbitrary commands/drivers."""
import copy,datetime,importlib.util,json,pathlib,re
ROOT=pathlib.Path(__file__).parent
REGISTRY=json.loads((ROOT/'htkk-native-cases.json').read_text())
def check(value):
 if not value:raise ValueError('CASE_POLICY')
check(REGISTRY.get('format')=='htkk-native-case-registry-v1')
# Reviewed adapter identities only. A private source cannot add a producer or driver.
D1_DRIVER='gtgt-web-import-inspect'
KHBS_DRIVER='gtgt-amendment-khbs-inspect'
DECLARATION_DRIVER='declaration-web-import-inspect'
DECLARATION_PRODUCER='scripts/generate-htkk-declaration-reference.mjs'
# Kê khai bổ sung of 01/NTNN (I9) and 01/NTNN, NCCNN (Y8) on the declaration driver (HtkkDeclarationKhbs.cs, KHBS-NATIVE-CASE.md
# "01/NTNN"): own mode, producer, staged names and privacy contract (htkk_ntnn_khbs_web_cases.py); oracle HTKK 5.8.2, non-gating.
NTNN_KHBS_DRIVER='declaration-amendment-khbs-inspect'
NTNN_KHBS_PRODUCER='scripts/generate-htkk-web-ntnn-khbs-reference.mjs'
# Kê khai bổ sung of 05/KK-TNCN (L7, Z8) on the same driver and contract (htkk_kk05_khbs_web_cases.py, merged into
# htkk_ntnn_khbs_web_cases.py; KHBS-NATIVE-CASE.md "05/KK-TNCN"): own producer.
KK05_KHBS_PRODUCER='scripts/generate-htkk-web-kk05-khbs-reference.mjs'
# Kê khai bổ sung of 01/CNKD TT50/2026 (U5 3.1.0; htkk_cnkd_khbs_web_cases.py, merged the same way; KHBS-NATIVE-CASE.md
# "01/CNKD"): own producer; KieuKHBS "" so the rounds have no "Tổng hợp KHBS".
CNKD_KHBS_PRODUCER='scripts/generate-htkk-web-cnkd-khbs-reference.mjs'
# Kê khai bổ sung of 02/QTT-TNCN TT80 (B8 2.7.3, năm 2025; htkk_qtt02_khbs_web_cases.py, merged the same way;
# KHBS-NATIVE-CASE.md "02/QTT-TNCN"): own producer; KieuKHBS 3, so the rounds run "Tổng hợp KHBS".
QTT02_KHBS_PRODUCER='scripts/generate-htkk-web-qtt02-khbs-reference.mjs'
# Kê khai bổ sung of 05/QTT-TNCN TT80 (B9 2.9.3, năm 2025; htkk_qtt05_khbs_web_cases.py, merged the same way;
# KHBS-NATIVE-CASE.md "05/QTT-TNCN"): own producer; KieuKHBS 3.
QTT05_KHBS_PRODUCER='scripts/generate-htkk-web-qtt05-khbs-reference.mjs'
# Kê khai bổ sung of 03/TNDN TT80 (N8 2.9.4, năm 2025; htkk_tndn03_khbs_web_cases.py, merged the same way;
# KHBS-NATIVE-CASE.md "03/TNDN"): own producer; KieuKHBS 3, so the rounds run "Tổng hợp KHBS".
TNDN03_KHBS_PRODUCER='scripts/generate-htkk-web-tndn03-khbs-reference.mjs'
# Kê khai bổ sung of 03/NTNN (J1 3.0.8, kỳ tháng; htkk_ntnn03_khbs_web_cases.py, merged the same way; KHBS-NATIVE-CASE.md
# "03/NTNN"): own producer; KieuKHBS 3, so the rounds run "Tổng hợp KHBS".
NTNN03_KHBS_PRODUCER='scripts/generate-htkk-web-ntnn03-khbs-reference.mjs'
# Kê khai bổ sung of 01/TCKT TT89/2026 3.1.0 (Y7, kỳ quý 01/BK-KTHTKD and kỳ tháng 02/BK-KTBĐS; htkk_tckt01_khbs_web_cases.py, merged
# the same way; KHBS-NATIVE-CASE.md "01/TCKT"): own producer; KieuKHBS 3, so the rounds run "Tổng hợp KHBS".
TCKT01_KHBS_PRODUCER='scripts/generate-htkk-web-tckt01-khbs-reference.mjs'
# Kê khai bổ sung of 01/GTGT TT89/2026 (Z5 3.0.9, tháng 10/2026, HTKK 5.8.4 only; htkk_gtgt01_tt89_khbs_web_cases.py, merged the same
# way; KHBS-NATIVE-CASE.md "01/GTGT TT89"): own producer; KieuKHBS 3, so the rounds run "Tổng hợp KHBS".
GTGT01_TT89_KHBS_PRODUCER='scripts/generate-htkk-web-gtgt01-tt89-khbs-reference.mjs'
# Kê khai bổ sung of 01/GTGT TT80 (D1 2.8.3, HTKK 5.8.2) with phụ lục 01-10/GTGT on the same driver (htkk_gtgt01_khbs_annex10_web_cases.py,
# merged the same way): every round imported, unlike the older D1 KHBS driver above.
GTGT01_KHBS_ANNEX10_PRODUCER='scripts/generate-htkk-web-gtgt01-khbs-annex10-reference.mjs'
# W2 kê khai bổ sung shapes of D1 on the same driver (htkk_gtgt01_khbs_w2_web_cases.py, merged through the 01-10 module): [21] changed,
# 01-2/GTGT removed, only 01-2 changed; non-gating observation cases.
GTGT01_KHBS_W2_PRODUCER='scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs'
# Kê khai bổ sung of 04/GTGT (D4 2.7.4, Z3 3.0.9; HTKK 5.8.5; htkk_gtgt04_khbs_web_cases.py, merged the same way): own producer;
# KieuKHBS 3, so the rounds run "Tổng hợp KHBS"; every round imported.
GTGT04_KHBS_PRODUCER='scripts/generate-htkk-web-gtgt04-khbs-reference.mjs'
# Kê khai bổ sung of the 02/NTNN, 04/NTNN quyết toán (C9 2.5.1, X9 3.0.9, D6 3.0.8, Y1 3.0.9; HTKK 5.8.5; htkk_ntnn_qt_khbs_web_cases.py,
# merged the same way): own producer; KieuKHBS 3, so the rounds run "Tổng hợp KHBS"; every round imported.
NTNN_QT_KHBS_PRODUCER='scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs'
# Kê khai bổ sung of 01/TTS (G7 2.8.3; HTKK 5.8.5; htkk_tts01_khbs_web_cases.py, merged the same way): own producer; KieuKHBS 3, so the
# rounds run "Tổng hợp KHBS"; every round imported.
TTS01_KHBS_PRODUCER='scripts/generate-htkk-web-tts01-khbs-reference.mjs'
_d1={'driver':D1_DRIVER,'menuId':'D1','xmlVersion':'2.8.3','periods':{'month':('10/2026',),'quarter':('4/2026',)}}
# Native-case input modes of the declaration driver: the original "Nhập từ XML" of the web XML, or
# typing a compiled fixed plan into the original grid (HtkkDeclarationCasePlans.Entry) when the
# original import cannot keep the form's data. The web XML is the comparison reference in both.
IMPORT_MODE='web-xml-import-reexport'
ENTRY_MODE='original-entry-export'
# The original import, then fixed original edits and checkbox ticks for grid-only inputs the XML cannot carry
# (HtkkDeclarationCasePlans.ImportTick), then the original export. Used by U5 3.1.0 (NQ 43 reduction tick AJ).
IMPORT_TICK_MODE='web-xml-import-tick-reexport'
# Expected-refusal cases (htkk_period_refusal_cases.py): the profile, menu and period dialog as usual, then the original Đồng ý must
# be refused by one modal message with the reviewed catalogue id and exact text before any sheet opens. No import, no export, no
# retained output. The web input is the app's own refusal record of the same period (period-refusal.xml), not a declaration.
REFUSAL_MODE='period-refusal-observe'
REFUSAL_PRODUCER='scripts/generate-htkk-period-refusal-reference.mjs'
def _declaration(menu,version,periods,annexes,mode=IMPORT_MODE):return {'producer':DECLARATION_PRODUCER,'privacyValidator':'declaration-v1','annexes':annexes,'driver':DECLARATION_DRIVER,'menuId':menu,'xmlVersion':version,'periods':periods,'mode':mode}
def _refusal(menu,version,periods,annexes):return {**_declaration(menu,version,periods,annexes,REFUSAL_MODE),'producer':REFUSAL_PRODUCER,'privacyValidator':'period-refusal-v1','htkkVersion':'5.8.5'}
TRUSTED_ADAPTERS={
 '01-gtgt-2.8.3':{'producer':'scripts/generate-htkk-web-reference.mjs','privacyValidator':'gtgt-v1','annexes':[],**_d1},
 '01-gtgt-2.8.3-annex12':{'producer':'scripts/generate-htkk-web-annex12-reference.mjs','privacyValidator':'gtgt-annex12-v1','annexes':['01-2/GTGT'],**_d1},
 # 01-10/GTGT (giảm thuế GTGT NQ 204/2025/QH15, sheet 01_10, PL_NQ142_GTGT). Its only case runs on the HTKK 5.8.2
 # oracle (per-case htkkVersion): 5.8.2 accepts negative goods values there (htkk_web docs/PHU-LUC-01-10-GTGT.md).
 '01-gtgt-2.8.3-annex10':{'producer':'scripts/generate-htkk-web-annex10-reference.mjs','privacyValidator':'gtgt-annex10-v1','annexes':['01-10/GTGT'],**_d1},
 # 01-6/GTGT (CSSX) (phân bổ thuế GTGT cho cơ sở sản xuất, sheet 01_6, Pluc_01_6_GTGT_CSSX): two observation cases on the
 # HTKK 5.8.2 oracle, the formula [17] branch and the ratio [21] branch (htkk_web docs/PHU-LUC-01-6-GTGT-CSSX.md).
 # 01-6/GTGT (ĐTVT) (dịch vụ viễn thông cước trả sau, sheet 01_6_2, Pluc_01_6_GTGT_DVVT): one observation case on HTKK 5.8.2.
 '01-gtgt-2.8.3-annex16-dvvt':{'producer':'scripts/generate-htkk-web-annex16-dvvt-reference.mjs','privacyValidator':'gtgt-annex16-dvvt-v1','annexes':['01-6/GTGT (ĐTVT)'],**_d1},
 '01-gtgt-2.8.3-annex16-cssx':{'producer':'scripts/generate-htkk-web-annex16-cssx-reference.mjs','privacyValidator':'gtgt-annex16-cssx-v1','annexes':['01-6/GTGT (CSSX)'],**_d1},
 # Kê khai bổ sung lần 1 (KHBS, loaiTKhai B, PL01_KHBS + PL01_1_KHBS) on the HTKK 5.8.2 oracle, own driver
 # (KHBS-NATIVE-CASE.md): C0 zero Ghi, B1 reopen with a fixed ngày lập, original import of the web B1 file,
 # Tổng hợp KHBS, original export, whole tree. The only adapter whose unit has amendmentOrder 1.
 '01-gtgt-2.8.3-khbs':{'producer':'scripts/generate-htkk-web-khbs-reference.mjs','privacyValidator':'gtgt-khbs-v1','annexes':[],**_d1,'driver':KHBS_DRIVER,'amendmentOrder':1,
  # Case 2 (non-zero C0, 24 late days) is M09/2026: due 20/10/2026, before the fixed ngày lập 13/11/2026.
  # Case 12 (quarterly capture, 14 late days) is quý 3/2026: due 30/10/2026 (GetHanNopToKhai D1 KieuKy Q).
  'periods':{'month':('10/2026','09/2026'),'quarter':('3/2026',)}},
 # Bổ sung LẦN 2 (amendmentOrder 2) on the same driver: the previous version (bổ sung lần 1 of the case-1 web file) is
 # imported, summarised and saved in HTKK first (htkk_khbs_web_cases.prior_case), then B2 is opened, imported and summarised.
 # KHBS ORACLE CAPTURE with phụ lục 01-2/GTGT (C0 without annex, B1 adds the proven two-plant annex): non-gating.
 '01-gtgt-2.8.3-khbs-annex12':{'producer':'scripts/generate-htkk-web-khbs-reference.mjs','privacyValidator':'gtgt-khbs-v1','annexes':['01-2/GTGT'],**_d1,'driver':KHBS_DRIVER,'amendmentOrder':1,
  # Case 18 (kỳ quý with 01-2, non-gating capture) is quý 3/2026, as cases 12-13; case 21 (a late month with 01-2) is 09/2026, as case 2.
  'periods':{'month':('10/2026','09/2026'),'quarter':('3/2026',)}},
 # KHBS ORACLE CAPTURE of a CHANGED allocation, bổ sung lần 2: round 1 is the annex capture B1 (saved), round 2 B2 moves [11].
 '01-gtgt-2.8.3-khbs-annex12-lan2':{'producer':'scripts/generate-htkk-web-khbs-reference.mjs','privacyValidator':'gtgt-khbs-v1','annexes':['01-2/GTGT'],**_d1,'driver':KHBS_DRIVER,'amendmentOrder':2,
  # Case 22 (case 8 late, on 09/2026) is 09/2026.
  'periods':{'month':('10/2026','09/2026')}},
 '01-gtgt-2.8.3-khbs-lan2':{'producer':'scripts/generate-htkk-web-khbs-reference.mjs','privacyValidator':'gtgt-khbs-v1','annexes':[],**_d1,'driver':KHBS_DRIVER,'amendmentOrder':2,'periods':{'month':('10/2026',),'quarter':('3/2026',)}},
 # Declaration families behind htkk_web DeclarationEngine (03/TNDN, BCTC, TNCN, 01/CNKD).
 # One reviewed menu, XML version, period and annex set per adapter; Menu.xml 5.8.1 pins.
 # Năm 2026 (quyết toán 2026; HTKK 5.8.5 cases): CheckPeriod refuses a year only after DateTime.Today.Year (0063) and
 # CheckTuNgayDenNgay a từ ngày after today (0401), so 01/01/2026–31/12/2026 opens from 2026-01-01 (no notBefore).
 '03-tndn-2.9.4':_declaration('N8','2.9.4',{'year':('2025','2026')},['03-1A']),
 # W9: 03/TNDN năm 2026 with the dynamic annex 03-4/TNDN (thuế đã nộp ở nước ngoài) ticked in the period dialog; HTKK 5.8.5.
 '03-tndn-2.9.4-annex034':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-4']),'htkkVersion':'5.8.5'},
 # W9b: 03/TNDN năm 2026 with the dynamic annex 03-8/TNDN (phân bổ) ticked in the period dialog; HTKK 5.8.5. Thuế tỉnh (pathCucThue)
 # has no XML leaf: the import is completed by original combobox edits (mode web-xml-import-tick-reexport, ImportTick).
 '03-tndn-2.9.4-annex038':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-8'],IMPORT_TICK_MODE),'htkkVersion':'5.8.5'},
 # W9c: 03/TNDN năm 2026 with the ưu đãi annex 03-3A/TNDN ticked in the period dialog; HTKK 5.8.5. A cùng tỉnh block imports whole
 # (its rows' CQT is the profile's, FinishImportXML → TinhLaiCQTTheoUuDai_PL03_3A). A khác tỉnh block's Thuế tỉnh (pathCucThue23) has no
 # XML leaf: that case is completed by original combobox edits (mode web-xml-import-tick-reexport, ImportTick).
 '03-tndn-2.9.4-annex033a':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3A']),'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-annex033a-tick':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3A'],IMPORT_TICK_MODE),'htkkVersion':'5.8.5'},
 # W12: 03/TNDN năm 2026 with the ưu đãi annex 03-3C/TNDN or 03-3D/TNDN ticked in the period dialog; HTKK 5.8.5. Cùng tỉnh blocks import
 # whole (a 03-3D block's rows take the profile's CQT, FinishImportXML → TinhLaiCQTTheoUuDai_PL03_3D). A khác tỉnh block's Thuế tỉnh
 # (pathCucThue23) has no XML leaf: those cases are completed by original combobox edits (mode web-xml-import-tick-reexport, ImportTick).
 '03-tndn-2.9.4-annex033c':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3C']),'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-annex033c-tick':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3C'],IMPORT_TICK_MODE),'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-annex033d':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3D']),'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-annex033d-tick':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3D'],IMPORT_TICK_MODE),'htkkVersion':'5.8.5'},
 # W12b: 03/TNDN năm 2026 with the ưu đãi annex 03-3B/TNDN (dự án đầu tư mở rộng) ticked in the period dialog; HTKK 5.8.5. As for 03-3A:
 # cùng tỉnh blocks import whole, a khác tỉnh block's Thuế tỉnh is chosen again in HTKK's grid (ImportTick).
 '03-tndn-2.9.4-annex033b':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3B']),'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-annex033b-tick':{**_declaration('N8','2.9.4',{'year':('2026',)},['03-1A','03-3B'],IMPORT_TICK_MODE),'htkkVersion':'5.8.5'},
 # A2 requires BCKQHĐKD and BCĐTK (HTKK CheckChonPlBctc/Validate_0 0485): 01-1 + 01-4.
 '133-b01a-dnn-2.3.2':_declaration('A2','2.3.2',{'year':('2025','2026')},['01-1','01-4']),
 # 78 requires exactly one LCTT at export (HTKK cmdExport_Click 0478): KQHĐSXKD + LCTTGT.
 # Năm 2026 too: Menu.xml 78 EndDate 31/12/2026 (GeneralFunctions.CheckToKhaiHetHieuLuc, đến ngày after EndDate refused) keeps it.
 '200-bctc-2.2.6':_declaration('78','2.2.6',{'year':('2025','2026')},['01-1','01-3']),
 # L7 monthly first declarations are refused from 4/2026 (HTKK 0682): quarter only.
 '05-kk-tncn-2.9.3':_declaration('L7','2.9.3',{'quarter':('3/2026',)},[]),
 # Z8 05/KK-TNCN TT89 3.0.9 exists only in HTKK 5.8.2 (Menu.xml 5.8.2 Z8, TncnKk05TT89Nckt309, StartDate 01/10/2026):
 # the adapter is pinned to that oracle. KieuKy 14 = SetLayoutToKhaiQuy (quarter only); CheckToKhaiBatDauCoHieuLuc
 # refuses quarters before 4/2026.
 '05-kk-tncn-tt89-3.0.9':{**_declaration('Z8','3.0.9',{'quarter':('4/2026',)},[]),'htkkVersion':'5.8.2'},
 # 05/KK-TNCN with bảng 05-1/PBT-KK-TNCN (Menu sheet 01-1, period dialog label 05-1/PBT-KK-TNCN) on the HTKK 5.8.2 oracle.
 # Thuế tỉnh/CCT (control 8, Path path_15) has no XML leaf and the import leaves it empty (Header B37 would refuse the
 # export): mode IMPORT_TICK_MODE with combo edits (HtkkDeclarationCasePlans.ImportTick) chooses it and then CQT quản lý.
 '05-kk-tncn-2.9.3-pbt':{**_declaration('L7','2.9.3',{'quarter':('3/2026',)},['01-1'],IMPORT_TICK_MODE),'htkkVersion':'5.8.2'},
 '05-kk-tncn-tt89-3.0.9-pbt':{**_declaration('Z8','3.0.9',{'quarter':('4/2026',)},['01-1'],IMPORT_TICK_MODE),'htkkVersion':'5.8.2'},
 # Năm 2026 (05QTT-two-employees-Y2026, HTKK 5.8.5, notBefore 2026-12-01: CheckTuThangDenThang 0471). Typing the year runs
 # UpdatePeriodByVerSion; BindDataToPhuLucSpread ticks and locks B9's three annex rows and the panel is hidden again for B9, so the
 # hidden-layout plan holds (unlike B8, whose one-row list throws there and stays visible).
 '05-qtt-tncn-2.9.3':_declaration('B9','2.9.3',{'year':('2025','2026')},['05-1','05-3']),
 '01-cnkd-hkd-2.9.8':_declaration('U5','2.9.8',{'quarter':('3/2026',)},[]),
 # U5 3.1.0 exists only in HTKK 5.8.2 (Menu.xml VersionXML 3.1.0, CnkdHkd01TT50Nckt310): the adapter is pinned to that
 # oracle; the period dialog ticks sheet 01-4 "PL 01 43/2026/QH16" (NQ 43/2026/QH16, kỳ quý only: LoadPhuLucSpread).
 # The XML carries no chonGiamThue (AJ) / ct17_soThueGiam (CD): after the import AJ is clear and [17] = CE (runs 43127371885,
 # 43130173107, cell mask 40). Mode IMPORT_TICK_MODE: the original import, one original edit of L291 (fills the child-row keys
 # through CellChange_0 -> SetCacDongCon) and SPACE on AJ291/AJ293 (ButtonClick_0 -> daySangPLGiamThue rebuilds PL 01 and CD).
 '01-cnkd-hkd-3.1.0-pl01':{**_declaration('U5','3.1.0',{'quarter':('3/2026',)},['01-4'],IMPORT_TICK_MODE),'htkkVersion':'5.8.2'},
 # U5 3.1.0 with PL 03 (Mẫu 03, thuế phải nộp bù; sheet 01-5 "PL 03 43/2026/QH16"): the PL 03 rows are in the XML, the
 # thuế bù CF of the industry rows is grid-only (capNhatToKhai, run only from CellChange_0/CellChange_4/ButtonClick_0).
 # Mode IMPORT_TICK_MODE with edits only: one original edit of L291 runs CellChange_0 -> SetCacDongCon and capNhatToKhai.
 '01-cnkd-hkd-3.1.0-pl03':{**_declaration('U5','3.1.0',{'quarter':('3/2026',)},['01-5'],IMPORT_TICK_MODE),'htkkVersion':'5.8.2'},
 # B8 02/QTT-TNCN (non-gating): KieuKy 12 like B9; the import adds every annex (AddFullPLImportXML).
 # Năm 2026 (02QTT-dependants-Y2026, HTKK 5.8.2 oracle): the typed year leaves B8's period annex list visible, which the
 # driver handles (HtkkDeclarationCasePlans.VisibleAnnexListReviewed).
 '02-qtt-tncn-2.7.3':_declaration('B8','2.7.3',{'year':('2025','2026')},['02-1']),
 # B8 năm 2025 with hoàn trả qua chuyển khoản (chuyenKhoan, tenChuTaiKhoan, soTaiKhoan, maNganHang/tenNganHang) on the HTKK
 # 5.8.2 oracle (non-gating). Every transfer leaf is in the XML (G151 tỉnh only filters the bank list), and the import binds
 # text into the locked tên chủ tài khoản H149 (fpSpBindDataCell), so plain XML import → re-export (htkk_web plugin
 # qtt02-refund-transfer, docs/NGHIEP-VU-TNCN.md).
 # Năm 2025, not 2026: the period dialog opens a year period on Now.Year - 1 (LoadDefaultInfor); typing another year runs
 # mskYear_Leave -> UpdatePeriodByVerSion, which shows the B8 annex list (run 43551336755: declaration-period-inputs-not-matched).
 # Năm 2026 (02QTT-refund-transfer-Y2026) once the driver selects on that visible list (VisibleAnnexListReviewed).
 '02-qtt-tncn-2.7.3-refund':{**_declaration('B8','2.7.3',{'year':('2025','2026')},['02-1']),'htkkVersion':'5.8.2'},
 # I9 01/NTNN TT80 (non-gating): KieuKy 18 = SetLayoutToKhaiThangLanPhatSinh, month (Tháng is the default).
 # Lần phát sinh (period 'day', KieuKy 18 chkTKLanPS: GetPeriodInfo KieuKy D, TuNgay = DenNgay = kyKKhai = the day).
 # HTKK 5.8.2 ends I9 (Menu.xml EndDate 30/09/2026, GeneralFunctions.CheckToKhaiHetHieuLuc: month after 09/2026 and
 # day after 30/09/2026 refused), so the I9 cases use M09/2026 and 20/09/2026, valid on 5.8.1 and 5.8.2 alike.
 '01-ntnn-tt80-2.5.1':_declaration('I9','2.5.1',{'month':('09/2026',),'day':('20/09/2026',)},[]),
 # Y8 01/NTNN, NCCNN TT89: KieuKy 18 like I9; Menu.xml validity from 01/10/2026. The import-based adapter
 # 01-ntnn-nccnn-tt89-3.0.9 (case 01NTNN-NCCNN-two-parts-M10-2026) was removed after release 242: HTKK resets
 # the Y8 tables on import, so it could never match; the original-entry case below superseded it.
 # Y8 original entry (non-gating): HTKK 5.8.1 resets the Y8 tables on "Nhập từ XML" (AutoBindData_0 ->
 # LockUnlock -> LockUnLockColsInTable deleteData=true, release 238), so the same synthetic rows are
 # typed into the original grid and exported with the original export instead.
 '01-ntnn-nccnn-tt89-3.0.9-entry':_declaration('Y8','3.0.9',{'month':('10/2026',),'day':('20/10/2026',)},[],ENTRY_MODE),
 # KHBS 01/NTNN: I9 imported (C0 and bổ sung), Y8 typed (the original import resets the Y8 tables); lần 2 has its own adapter.
 '01-ntnn-tt80-2.5.1-khbs':{'producer':NTNN_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'I9','xmlVersion':'2.5.1','periods':{'month':('09/2026',),'day':('20/09/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '01-ntnn-tt80-2.5.1-khbs-lan2':{'producer':NTNN_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'I9','xmlVersion':'2.5.1','periods':{'month':('09/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.2'},
 '01-ntnn-nccnn-tt89-3.0.9-khbs':{'producer':NTNN_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Y8','xmlVersion':'3.0.9','periods':{'month':('10/2026',),'day':('15/10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '01-ntnn-nccnn-tt89-3.0.9-khbs-lan2':{'producer':NTNN_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Y8','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.2'},
 # HTKK 5.8.5 observation cases of Y8 KHBS (lần 1, typed like the 5.8.2 ones): mục II under the 5.8.5 MapMCT_TieuMuc / MapMCT
 # (HTKK-5.8.5-IMPACT.md section 2) and phần I with a contract dated after the run day (checkTKChinh 5.8.5 drops E_33 / E_36).
 '01-ntnn-nccnn-tt89-3.0.9-khbs-585':{'producer':NTNN_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Y8','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 # KHBS 05/KK-TNCN: L7 quý 3/2026 (monthly first declarations are refused from 4/2026, HTKK 0682) and Z8 quý 4/2026, both
 # imported; lần 2 has its own adapter; the 05-1/PBT case is imported then its Thuế tỉnh/CCT chosen in the grid (ImportTick).
 '05-kk-tncn-2.9.3-khbs':{'producer':KK05_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'L7','xmlVersion':'2.9.3','periods':{'quarter':('3/2026',),'month':('03/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '05-kk-tncn-2.9.3-khbs-lan2':{'producer':KK05_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'L7','xmlVersion':'2.9.3','periods':{'quarter':('3/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.2'},
 '05-kk-tncn-2.9.3-khbs-pbt':{'producer':KK05_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'L7','xmlVersion':'2.9.3','periods':{'quarter':('3/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2','tick':True},
 '05-kk-tncn-tt89-3.0.9-khbs':{'producer':KK05_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Z8','xmlVersion':'3.0.9','periods':{'quarter':('4/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 # W4: Z8 quý 4/2026 with 05-1/PBT (05KK-TT89-PBT-khbs-Q4-2026), imported then its Thuế tỉnh/CCT chosen again (the tick plan of
 # 05KK-TT89-PBT-two-provinces-Q4-2026, whose lần đầu matched).
 '05-kk-tncn-tt89-3.0.9-khbs-pbt':{'producer':KK05_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z8','xmlVersion':'3.0.9','periods':{'quarter':('4/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2','tick':True},
 # KHBS 01/CNKD: U5 3.1.0 quý 3/2026, imported; lần 2 has its own adapter; the PL 01 case is imported then its giảm thuế ticks
 # made again in the grid (KhbsImportTick = the reviewed tick plan of the lần đầu PL 01 case).
 '01-cnkd-hkd-3.1.0-khbs':{'producer':CNKD_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'U5','xmlVersion':'3.1.0','periods':{'quarter':('3/2026',),'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2','summary':False},
 '01-cnkd-hkd-3.1.0-khbs-lan2':{'producer':CNKD_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'U5','xmlVersion':'3.1.0','periods':{'quarter':('3/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.2','summary':False},
 # With the phụ lục giảm thuế GTGT (Menu sheet 01-3, XML PLuc/PL_NQ142_GTGT) on both versions; its rows are typed in the annex, so
 # every round is the plain import (no KhbsImportTick).
 '01-cnkd-hkd-3.1.0-khbs-annex13':{'producer':CNKD_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-3'],'driver':NTNN_KHBS_DRIVER,'menuId':'U5','xmlVersion':'3.1.0','periods':{'quarter':('3/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2','summary':False},
 # With PL 03 of NQ 43/2026/QH16 (Menu sheet 01-5) on both versions: every round is the import, then the L291 edit of the lần đầu PL 03
 # case (KhbsImportTick) so that capNhatToKhai writes the thuế bù CF again.
 '01-cnkd-hkd-3.1.0-khbs-pl03':{'producer':CNKD_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-5'],'driver':NTNN_KHBS_DRIVER,'menuId':'U5','xmlVersion':'3.1.0','periods':{'quarter':('3/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2','tick':True,'summary':False},
 '01-cnkd-hkd-3.1.0-khbs-pl01':{'producer':CNKD_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-4'],'driver':NTNN_KHBS_DRIVER,'menuId':'U5','xmlVersion':'3.1.0','periods':{'quarter':('3/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2','tick':True,'summary':False},
 # KHBS 02/QTT-TNCN: B8 2.7.3 năm 2025 with 02-1/BK-QTT-TNCN, every round imported (cmdImportXML_Click adds every B8 annex);
 # lần 2 has its own adapter.
 '02-qtt-tncn-2.7.3-khbs':{'producer':QTT02_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['02-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'B8','xmlVersion':'2.7.3','periods':{'year':('2025',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '02-qtt-tncn-2.7.3-khbs-lan2':{'producer':QTT02_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['02-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'B8','xmlVersion':'2.7.3','periods':{'year':('2025',)},'amendmentOrder':2,'htkkVersion':'5.8.2'},
 # KHBS 05/QTT-TNCN: B9 2.9.3 năm 2025 with 05-1 and 05-3, every round imported (cmdImportXML_Click adds every B9 annex).
 '05-qtt-tncn-2.9.3-khbs':{'producer':QTT05_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['05-1','05-3'],'driver':NTNN_KHBS_DRIVER,'menuId':'B9','xmlVersion':'2.9.3','periods':{'year':('2025',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '05-qtt-tncn-2.9.3-khbs-lan2':{'producer':QTT05_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['05-1','05-3'],'driver':NTNN_KHBS_DRIVER,'menuId':'B9','xmlVersion':'2.9.3','periods':{'year':('2025',)},'amendmentOrder':2,'htkkVersion':'5.8.2'},
 # KHBS 03/TNDN: N8 2.9.4 năm 2025 with 03-1A/TNDN (chosen in the period dialog), every round imported; lần 2 has its own adapter.
 '03-tndn-2.9.4-khbs':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2025',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '03-tndn-2.9.4-khbs-lan2':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2025',)},'amendmentOrder':2,'htkkVersion':'5.8.2'},
 # W9 (htkk_web work/w9; HTKK 5.8.5, non-gating): KHBS of 03/TNDN năm 2026 (the widened bổ sung of the web: annex values, rate,
 # header), and with the dynamic annex 03-4/TNDN ticked in the period dialog (its rows come from every imported file).
 '03-tndn-2.9.4-khbs-2026':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-khbs-annex034':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A','03-4'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 # W15 (htkk_web work/w15, gate KHBS_03TNDN_ANNEX033_RELEASED, off; HTKK 5.8.5, non-gating): KHBS of 03/TNDN năm 2026 with one ưu đãi
 # annex (03-3A, 03-3B, 03-3C or 03-3D, one cùng tỉnh block) ticked in the period dialog; its block comes from every imported file.
 '03-tndn-2.9.4-khbs-annex033a':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A','03-3A'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-khbs-annex033b':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A','03-3B'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-khbs-annex033c':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A','03-3C'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '03-tndn-2.9.4-khbs-annex033d':{'producer':TNDN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['03-1A','03-3D'],'driver':NTNN_KHBS_DRIVER,'menuId':'N8','xmlVersion':'2.9.4','periods':{'year':('2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 # KHBS 03/NTNN: J1 3.0.8 tháng 09/2026, every round imported then its rates [9] typed again (FinishImportXML clears them;
 # HtkkDeclarationCasePlans.KhbsImportTick); lần 2 has its own adapter.
 '03-ntnn-tt80-3.0.8-khbs':{'producer':NTNN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'J1','xmlVersion':'3.0.8','periods':{'month':('09/2026',),'day':('20/10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2','tick':True},
 '03-ntnn-tt80-3.0.8-khbs-lan2':{'producer':NTNN03_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'J1','xmlVersion':'3.0.8','periods':{'month':('09/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.2','tick':True},
 # KHBS 01/TCKT 3.1.0: Y7 with one bảng kê chosen in the period dialog (01-1 quý 4/2026, 01-2 tháng 10/2026), every round imported;
 # lần 2 has its own adapter.
 '01-tckt-tt89-3.1.0-khbs-bk1':{'producer':TCKT01_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'Y7','xmlVersion':'3.1.0','periods':{'quarter':('4/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '01-tckt-tt89-3.1.0-khbs-bk1-lan2':{'producer':TCKT01_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'Y7','xmlVersion':'3.1.0','periods':{'quarter':('4/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.2'},
 '01-tckt-tt89-3.1.0-khbs-bk2':{'producer':TCKT01_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-2'],'driver':NTNN_KHBS_DRIVER,'menuId':'Y7','xmlVersion':'3.1.0','periods':{'month':('10/2026',),'day':('15/10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 # J1 03/NTNN 3.0.8 (non-gating): KieuKy 18 like I9; FinishImportXML clears rate [9], so the case uses rate 0.
 '03-ntnn-tt80-3.0.8':_declaration('J1','3.0.8',{'month':('10/2026',),'day':('20/10/2026',)},[]),
 # D6/Y1 04/NTNN quyết toán (non-gating): KieuKy 22 = SetLayoutToKhaiTuNgayDenNgay, period 'range' (from-to
 # dates, GetPeriodInfo KieuKy D_D); Menu.xml sheet 01-1 (SheetName 02-2/NTNN) ticked in the period dialog.
 # D6 validity ends 01/10/2026 (CheckToKhaiHetHieuLuc), Y1 starts 01/07/2026 (CheckHieuLuc 0441).
 '04-ntnn-tt80-3.0.8':_declaration('D6','3.0.8',{'range':('01/01/2026-30/09/2026','01/01/2026-06/10/2026')},['01-1']),
 # HTKK 5.8.3 (CheckHLToKhaiTT80 0718): X9/Y1 refuse đến ngày before 07/10/2026; 01/07/2026-07/10/2026 is the first
 # range accepted by both TT89 limits (5.8.2 từ ngày from 01/07/2026, 5.8.3 đến ngày from 07/10/2026), cases on 5.8.3 only;
 # 01/06/2026-07/10/2026 (X9/Y1) and 01/01/2026-06/10/2026 (C9/D6) only by HTKK 5.8.3 (cases with htkkVersion 5.8.3).
 '04-ntnn-tt89-3.0.9':_declaration('Y1','3.0.9',{'range':('01/07/2026-30/09/2026','01/07/2026-07/10/2026','01/06/2026-07/10/2026')},['01-1']),
 # X9 02/NTNN quyết toán TT89 (non-gating): KieuKy 22 like Y1; annexes 01-1 (02-1/NTNN) and 01-2 (02-2/NTNN).
 '02-ntnn-tt89-3.0.9':_declaration('X9','3.0.9',{'range':('01/07/2026-30/09/2026','01/07/2026-07/10/2026','01/06/2026-07/10/2026')},['01-1','01-2']),
 # C9 02/NTNN quyết toán TT80 (non-gating): KieuKy 22 like D6 (Menu.xml EndDate 01/10/2026); annexes as X9.
 '02-ntnn-tt80-2.5.1':_declaration('C9','2.5.1',{'range':('01/01/2026-30/09/2026','01/01/2026-06/10/2026')},['01-1','01-2']),
 # G7 01/TTS TT40 2.8.3 (non-gating, cases on the HTKK 5.8.2 oracle; the menu and every 01_TTS_TT40_283 resource are
 # byte-identical in 5.8.1). KieuKy 42 = SetLayoutToQDDSThueMSTToChucCaNhanNamThangQuy (Năm ticked by default, Tháng,
 # Quý, Kỳ thanh toán). CheckChonLoaiNopThue: cá nhân trực tiếp khai = 01-1/BK-TTS (năm), tổ chức khai thay = 01-2/BK-TTS.
 '01-tts-tt40-2.8.3-bk1':{**_declaration('G7','2.8.3',{'year':('2025',)},['01-1']),'htkkVersion':'5.8.2'},
 '01-tts-tt40-2.8.3-bk2':{**_declaration('G7','2.8.3',{'quarter':('3/2026','4/2026'),'month':('10/2026',)},['01-2']),'htkkVersion':'5.8.2'},
 # Periods not in whole months (web TTS01_PARTIAL_MONTH_RELEASED): FinishImportXML recomputes nothing, so the import is followed by
 # original edits of the giá 1 tháng of one payment row per contract (HtkkDeclarationCasePlans.ImportTick): CellChange_1/2 then run
 # TinhTongGiaTriHD, SumTinhTongGiaTriHD and DoanhThuBinhQuanThangCuaHD for the contract and the totals of the sheet.
 '01-tts-tt40-2.8.3-bk1-tick':{**_declaration('G7','2.8.3',{'year':('2025',)},['01-1'],IMPORT_TICK_MODE),'htkkVersion':'5.8.2'},
 '01-tts-tt40-2.8.3-bk2-tick':{**_declaration('G7','2.8.3',{'month':('10/2026',),'quarter':('4/2026',)},['01-2'],IMPORT_TICK_MODE),'htkkVersion':'5.8.2'},
 # Y7 01/TCKT TT89 3.0.9 (non-gating, HTKK 5.8.1 oracle; 5.8.2/5.8.3 moved Y7 to 3.1.0). KieuKy 21 =
 # SetLayoutToKhaiThangQuyLanPhatSinh; one bảng kê per tờ khai: 01/BK-KTHTKD (Quý allowed, Lần phát sinh disabled) or
 # 02/BK-KTBĐS (Quý disabled, Lần phát sinh allowed; the tỉnh/xã/CQT panel of the period dialog opens).
 '01-tckt-tt89-3.0.9-bk1':_declaration('Y7','3.0.9',{'quarter':('4/2026',)},['01-1']),
 '01-tckt-tt89-3.0.9-bk2':_declaration('Y7','3.0.9',{'month':('10/2026',),'day':('15/10/2026',)},['01-2']),
 # Y7 01/TCKT TT89 3.1.0 (non-gating, HTKK 5.8.2 oracle; the Y7 sources of 5.8.3 are byte-identical). The same period dialog
 # (its Y7 branches are those of 5.8.1); the third annex row PL 01-3 "PL NQ 43/2026/QH16" goes with either bảng kê.
 '01-tckt-tt89-3.1.0-bk1':{**_declaration('Y7','3.1.0',{'quarter':('4/2026',)},['01-1']),'htkkVersion':'5.8.2'},
 '01-tckt-tt89-3.1.0-bk2':{**_declaration('Y7','3.1.0',{'month':('10/2026',),'day':('15/10/2026',)},['01-2']),'htkkVersion':'5.8.2'},
 # 05-ĐK-TH-TCT (B2 3.0.8, Tncn05DkThTct; W20, htkk_web DK_TH_TCT05_RELEASED): KieuKy 8, frmHTKKPeriod.SetLayoutToKhaiNamNone shows only the
 # year box (pnNam) and no Lần đầu/Bổ sung panel; GetPeriodInfo (KieuKy table index 14) builds a KieuKy D period from the day/month/year
 # boxes, and the XML has no KyKKhaiThue. Period 'none': the year typed, nothing else (sources identical in 5.8.1 to 5.8.5).
 '05-dk-th-tct-3.0.8':_declaration('B2','3.0.8',{'none':('2026',)},[]),
 # 20-ĐK-TH-TCT (M6 2.8.3, Tncn20DkThTct, người phụ thuộc; W22, htkk_web DK_TH_TCT20_RELEASED): KieuKy 8 like B2 (SetLayoutToKhaiNamNone,
 # year box only, no KyKKhaiThue); Menu.xml entry and resources identical in 5.8.1 to 5.8.5.
 '20-dk-th-tct-2.8.3':_declaration('M6','2.8.3',{'none':('2026',)},[]),
 # 01/DK-TĐKTT (M1 3.0.8, DkTdKtt01TT80, đề nghị thay đổi kỳ tính thuế từ tháng sang quý; W26, htkk_web DK_TDKTT01_RELEASED): KieuKy 24 →
 # SetLayoutToKhaiNamNone (the năm box and, for M1, the Lần đầu/Bổ sung panel); GetPeriodInfo gives KieuKy Y, kyKKhai = năm, 01/01 to
 # 31/12: period 'year'. btnDongY_Click refuses M1 from 01/02 of the run day (0633) and for a year before its year (0638), so the
 # year 2027 cases reach the sheet only in January 2027. Menu.xml entry and resources identical in 5.8.1 to 5.8.5.
 '01-dk-tdktt-3.0.8':{**_declaration('M1','3.0.8',{'year':('2027',)},[]),'htkkVersion':'5.8.5'},
 # The same on HTKK 5.8.5, whose period dialog sets the CQT nơi nộp from the property's xã (web TCKT01_PROPERTY_TAX_OFFICE_RELEASED;
 # registry periodLocation of the case; the Y7 workbook of 5.8.5 is pinned per release in htkk-oracle-baselines.json).
 '01-tckt-tt89-3.1.0-bk2-585':{**_declaration('Y7','3.1.0',{'month':('10/2026',)},['01-2']),'htkkVersion':'5.8.5'},
 '01-tckt-tt89-3.1.0-bk1-pl013':{**_declaration('Y7','3.1.0',{'quarter':('4/2026',)},['01-1','01-3']),'htkkVersion':'5.8.2'},
 # D4 04/GTGT TT80 2.7.4 (non-gating, cases on the HTKK 5.8.2 oracle; the menu node and every 04_*GTGT_TT80_274 resource are
 # byte-identical in 5.8.1). KieuKy 21 = SetLayoutToKhaiThangQuyLanPhatSinh (month, quarter). HTKK 5.8.2 ends D4 at
 # 30/09/2026 (CheckToKhaiHetHieuLuc; Z3 TT89 from 01/10/2026), so the periods end at tháng 9 / quý 3/2026. The annex
 # adapter ticks sheet 01-3 "PL 142/2024/QH15-174/2024/QH15-204/2025/QH15" (giảm thuế NQ 204/2025 in 2026).
 '04-gtgt-tt80-2.7.4':{**_declaration('D4','2.7.4',{'month':('08/2026','09/2026'),'quarter':('3/2026',)},[]),'htkkVersion':'5.8.2'},
 '04-gtgt-tt80-2.7.4-pl013':{**_declaration('D4','2.7.4',{'quarter':('2/2026',)},['01-3']),'htkkVersion':'5.8.2'},
 # Z3 04/GTGT TT89 3.0.9 (non-gating, HTKK 5.8.2 only: Menu.xml Z3, Gtgt04TT89Nckt309, StartDate 01/10/2026). KieuKy 21 with
 # the Z3 branch of SetLayoutToKhaiThangQuyLanPhatSinh (pnThuHo "Hoạt động kê khai riêng" and pnChuyenNhuong shown, unticked by
 # default: the cases keep them unticked). CheckToKhaiBatDauCoHieuLuc refuses periods before tháng 10 / quý 4/2026. The annex
 # adapter ticks sheet 01-1 "PL 204/2025/QH15" (workbook sheet 01_2). Run 43772871198 (mode IMPORT_MODE): after the original
 # import every checked cell was different and all but [32] (K105) empty or 0 (declarationCellZeroMask 4031):
 # Gtgt04TT89Nckt309.FinishImportXML rewrites column E (thuế suất) from the still-empty code column I, so the rates are lost.
 # Mode IMPORT_TICK_MODE: the original import, then the thuế suất of each sale row chosen again in the original combobox
 # (HtkkDeclarationCasePlans.ImportTick), as a user corrects it; CellChange_1 recomputes [22]..[29] from the annex.
 '04-gtgt-tt89-3.0.9':{**_declaration('Z3','3.0.9',{'month':('10/2026',),'quarter':('4/2026',)},[]),'htkkVersion':'5.8.2'},
 '04-gtgt-tt89-3.0.9-pl011':{**_declaration('Z3','3.0.9',{'month':('10/2026',)},['01-1'],IMPORT_TICK_MODE),'htkkVersion':'5.8.2'},
 # Z5 01/GTGT TT89 3.0.9 (non-gating, HTKK 5.8.4 only: Menu.xml Z5 after D1 in 101_1, Gtgt01TT89Nckt309, StartDate 01/10/2026,
 # KieuKy 19 = SetLayoutToKhaiThangQuy). CheckToKhaiBatDauCoHieuLuc refuses periods before tháng 10 / quý 4/2026; the period
 # dialog keeps "Hoạt động sản xuất kinh doanh thông thường" (TieuMucHachToanVal 00, tiểu mục 1701) and the CQT quản lý
 # (0611). No phụ lục in this scope. XML import → re-export (htkk_web generate-htkk-declaration-reference.mjs gtgt01-tt89-*).
 '01-gtgt-tt89-3.0.9':{**_declaration('Z5','3.0.9',{'month':('10/2026','11/2026','12/2026'),'quarter':('4/2026',)},[]),'htkkVersion':'5.8.4'},
 # With PL 204/2025/QH15 (Menu sheet 01_11, ticked in the period dialog): XML import → re-export keeps [32]/[33] of the file
 # (FinishImportXML does not run CellChange_9); htkk_web gtgt01-tt89-nq204-m12-2026.
 # KHBS 01/GTGT TT89: Z5 without phụ lục, bổ sung lần 1 of tháng 10/2026, every round imported (the lần đầu as
 # 01GTGT-TT89-sale10-M10-2026). HTKK 5.8.4 only, like the lần đầu adapter.
 '01-gtgt-tt89-3.0.9-khbs':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',),'quarter':('4/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 # Bổ sung LẦN 2 of the same Z5 cases (amendmentOrder 2): the previous version (bổ sung lần 1 of an adapter-above case, byte for
 # byte) is imported, summarised and saved before round 2; HTKK compares lần 2 with that saved bs1_ file. HTKK 5.8.4 only.
 '01-gtgt-tt89-3.0.9-khbs-lan2':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',),'quarter':('4/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.4'},
 # With PL 204/2025/QH15 (Menu sheet 01_11, ticked in the period dialog of every round; XML PLuc/PL_NQ142_GTGT), HTKK 5.8.4: on both
 # versions (-nq204) or added by the bổ sung (-nq204-add: round 0 opens and imports without it, HtkkDeclarationCasePlans.RoundAnnexes).
 '01-gtgt-tt89-3.0.9-khbs-nq204':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_11'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',),'quarter':('4/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-khbs-nq204-add':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_11'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 # W10 observation cases (htkk_web gates GTGT01_TT89_KHBS_PL018_RELEASED, GTGT01_TT89_KHBS_PL012_RELEASED, off), HTKK 5.8.4: Z5 with PL
 # 01-8/GTGT, one adapter per sheet (Menu 01_8 xuất khẩu, 01_9 5%, 01_10 giải thể; ticked in every round, round 0 of the add case
 # excepted: KhbsAnnexAddedCaseIds), and with PL 01-2/GTGT (Menu 01_2); lần 2 on their own adapters (amendmentOrder 2).
 '01-gtgt-tt89-3.0.9-khbs-pl018-xk':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_8'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-khbs-pl018-5pct':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_9'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-khbs-pl018-5pct-lan2':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_9'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-khbs-pl018-gt':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_10'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-khbs-pl012':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_2'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',),'quarter':('4/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-khbs-pl012-lan2':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_2'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.4'},
 # 01-2/GTGT together with PL 204/2025/QH15 (Menu 01_2 and 01_11, both ticked in every round).
 '01-gtgt-tt89-3.0.9-khbs-pl012-nq204':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_2','01_11'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 # W11 observation cases (htkk_web gate GTGT01_TT89_KHBS_PL016_RELEASED, off), HTKK 5.8.4: Z5 with PL 01-6/GTGT, CSSX (Menu 01_6) or ĐTVT
 # (Menu 01_6_2), ticked in every round (round 0 of the add case excepted: KhbsAnnexAddedCaseIds).
 '01-gtgt-tt89-3.0.9-khbs-pl016-cssx':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_6'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-khbs-pl016-dtvt':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_6_2'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 # W13 observation case (htkk_web gate GTGT01_TT89_KHBS_PL017_RELEASED, off), HTKK 5.8.4: Z5 with PL 01-7/GTGT (Menu 01_7) ticked in
 # every round; MapMCT has no item of the sheet, so 01-1/KHBS keeps the tờ khai group only.
 '01-gtgt-tt89-3.0.9-khbs-pl017':{'producer':GTGT01_TT89_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_7'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z5','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.4'},
 # D1 with phụ lục 01-10/GTGT (Menu sheet 01_10) on the declaration KHBS driver, HTKK 5.8.2: on both versions, or added.
 '01-gtgt-2.8.3-khbs-annex10-decl':{'producer':GTGT01_KHBS_ANNEX10_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_10'],'driver':NTNN_KHBS_DRIVER,'menuId':'D1','xmlVersion':'2.8.3','periods':{'month':('10/2026',),'quarter':('3/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 '01-gtgt-2.8.3-khbs-annex10-decl-add':{'producer':GTGT01_KHBS_ANNEX10_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01_10'],'driver':NTNN_KHBS_DRIVER,'menuId':'D1','xmlVersion':'2.8.3','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 # D1 W2 observation cases. 01-2/GTGT needs no tick: D1 Menu sheet 01_2 is Period_DefaultValue/DefaultLock 1 (open in every round, as
 # for the 01-10 cases), so the adapter lists no annex for the period dialog.
 '01-gtgt-2.8.3-khbs-w2-decl':{'producer':GTGT01_KHBS_W2_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'D1','xmlVersion':'2.8.3','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.2'},
 # 04/GTGT KHBS on HTKK 5.8.5 (the 04/GTGT files and KHBS methods are the same in 5.8.2 and 5.8.4): Z3 lần 1 (tháng 10/2026, quý
 # 4/2026), lần 2 (the previous bổ sung imported, summarised and saved before round 2), Z3 with PL 01-1/GTGT (Menu sheet 01-1, ticked
 # in every round's period dialog; each import completed by the thuế suất choices of 04GTGT-TT89-reduction-annex-M10-2026, KhbsImportTick)
 # and D4 lần 1 (tháng 9/2026, quý 3/2026).
 '04-gtgt-tt89-3.0.9-khbs':{'producer':GTGT04_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Z3','xmlVersion':'3.0.9','periods':{'month':('10/2026',),'quarter':('4/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '04-gtgt-tt89-3.0.9-khbs-lan2':{'producer':GTGT04_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'Z3','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.5'},
 '04-gtgt-tt89-3.0.9-khbs-pl011':{'producer':GTGT04_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z3','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5','tick':True},
 '04-gtgt-tt80-2.7.4-khbs':{'producer':GTGT04_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'D4','xmlVersion':'2.7.4','periods':{'month':('09/2026',),'quarter':('3/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 # W23 (htkk_web gates GTGT04_TT80_KHBS_LATER_RELEASED, GTGT04_TT80_KHBS_ANNEX_RELEASED, GTGT04_TT89_KHBS_ANNEX_ADD_RELEASED, all off):
 # D4 lần 2 (the previous bổ sung imported, summarised and saved before round 2); D4 with PL 01-3/GTGT (Menu sheet 01-3) on both
 # versions, ticked in every round, plain import (04GTGT-TT80-reduction-annex-Q2-2026 matched without one); Z3 adding PL 01-1/GTGT:
 # round 0 without it (KhbsAnnexAddedCaseIds), round 1 ticked and completed by the thuế suất choices (KhbsImportTick).
 '04-gtgt-tt80-2.7.4-khbs-lan2':{'producer':GTGT04_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':[],'driver':NTNN_KHBS_DRIVER,'menuId':'D4','xmlVersion':'2.7.4','periods':{'month':('09/2026',)},'amendmentOrder':2,'htkkVersion':'5.8.5'},
 '04-gtgt-tt80-2.7.4-khbs-pl013':{'producer':GTGT04_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-3'],'driver':NTNN_KHBS_DRIVER,'menuId':'D4','xmlVersion':'2.7.4','periods':{'quarter':('3/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '04-gtgt-tt89-3.0.9-khbs-add-pl011':{'producer':GTGT04_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'Z3','xmlVersion':'3.0.9','periods':{'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5','tick':True},
 # 02/NTNN, 04/NTNN quyết toán KHBS lần 1 on HTKK 5.8.5 (W25): KieuKy 22 'range' as the lần đầu adapters, the same phụ lục ticked in
 # every round's period dialog (C9 / X9 01-1 and 01-2, D6 / Y1 01-1 = 02-2/NTNN). TT80 01/01/2026-31/08/2026 (đến ngày up to 06/10/2026,
 # 0719), TT89 01/07/2026-07/10/2026 (from 07/10/2026, 0718): both accepted by HTKK 5.8.5 today, no notBefore.
 '02-ntnn-tt80-2.5.1-khbs':{'producer':NTNN_QT_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1','01-2'],'driver':NTNN_KHBS_DRIVER,'menuId':'C9','xmlVersion':'2.5.1','periods':{'range':('01/01/2026-31/08/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '02-ntnn-tt89-3.0.9-khbs':{'producer':NTNN_QT_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1','01-2'],'driver':NTNN_KHBS_DRIVER,'menuId':'X9','xmlVersion':'3.0.9','periods':{'range':('01/07/2026-07/10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '04-ntnn-tt80-3.0.8-khbs':{'producer':NTNN_QT_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'D6','xmlVersion':'3.0.8','periods':{'range':('01/01/2026-31/08/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '04-ntnn-tt89-3.0.9-khbs':{'producer':NTNN_QT_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'Y1','xmlVersion':'3.0.9','periods':{'range':('01/07/2026-07/10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 # 01/TTS KHBS lần 1 on HTKK 5.8.5 (W27): KieuKy 42 as the lần đầu adapters 01-tts-tt40-2.8.3-bk1 / -bk2, the same bảng kê ticked in every
 # round's period dialog (cá nhân năm 2025 with 01-1, tổ chức khai thay quý 3/2026 and tháng 10/2026 with 01-2): HTKK 5.8.5 accepts all
 # three kỳ today, no notBefore.
 '01-tts-tt40-2.8.3-khbs-bk1':{'producer':TTS01_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-1'],'driver':NTNN_KHBS_DRIVER,'menuId':'G7','xmlVersion':'2.8.3','periods':{'year':('2025',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '01-tts-tt40-2.8.3-khbs-bk2':{'producer':TTS01_KHBS_PRODUCER,'privacyValidator':'ntnn-khbs-v1','annexes':['01-2'],'driver':NTNN_KHBS_DRIVER,'menuId':'G7','xmlVersion':'2.8.3','periods':{'quarter':('3/2026',),'month':('10/2026',)},'amendmentOrder':1,'htkkVersion':'5.8.5'},
 '01-gtgt-tt89-3.0.9-nq204':{**_declaration('Z5','3.0.9',{'month':('10/2026','12/2026')},['01_11']),'htkkVersion':'5.8.4'},
 # With PL 01-6/GTGT (CSSX: Menu sheet 01_6, ĐTVT: 01_6_2, ticked in the period dialog; XML PLuc/Pluc_01_6_GTGT_CSSX / _DVVT): XML
 # import → re-export (FinishImportXML runs TinhTongTheoTinhPl01_3 / TinhCot_17_21_Pl_01_6CSSX / TinhTongTheoTinhPl01_4). Column H
 # (Chi cục Thuế khu vực, no XML leaf) is hidden on the Z5 sheets, so nothing is chosen again after the import (D1 cases do).
 # htkk_web gtgt01-tt89-pl016-*-m10-2026.
 '01-gtgt-tt89-3.0.9-pl016-cssx':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_6']),'htkkVersion':'5.8.4'},
 '01-gtgt-tt89-3.0.9-pl016-dtvt':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_6_2']),'htkkVersion':'5.8.4'},
 # With PL 01-8/GTGT (5%) (Menu sheet 01_9 = workbook 01_8_2, XML PLuc/Pluc_01_8_2_GTGT, ticked in the period dialog): the menu
 # exists from 5.8.4; the adapter and its case are on 5.8.5 (htkk_web applies the 5.8.5 Header B155/B158/B235/B237). htkk_web
 # gtgt01-tt89-pl018-5pct-m10-2026.
 '01-gtgt-tt89-3.0.9-pl018-5pct':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_9']),'htkkVersion':'5.8.5'},
 # U9 BCTC năm TT99/2025 3.0.5 (non-gating, HTKK 5.8.5 oracle; Menu.xml U9, BctcTt99Nckt305, StartDate 01/01/2026; sources the
 # same in 5.8.1 to 5.8.5). KieuKy 26 = SetLayoutToKhaiNamTuNgayDenNgayBCTC, which shows the going-concern choice for '78,58' and
 # 'U9'; CheckChonPlBctc (0395, 0475) and cmdExport_Click (0478) need KQHĐKD and exactly one LCTT. Menu.xml sheet IDs 01-1..01-3.
 '99-bctc-3.0.5-lcttgt':{**_declaration('U9','3.0.5',{'year':('2026',)},['01-1','01-3']),'htkkVersion':'5.8.5'},
 '99-bctc-3.0.5-lctttt':{**_declaration('U9','3.0.5',{'year':('2026',)},['01-1','01-2']),'htkkVersion':'5.8.5'},
 # W24 BCTC TT133 B01b-DNN (A5, BctcB01bTt133Nckt232) and B01-DNNKLT (A6, BctcB01KltTt133Nckt232), XML 2.3.2 (non-gating, HTKK 5.8.5;
 # sources the same in 5.8.1 to 5.8.5). KieuKy 26 as A2, no going-concern box (A6 is its own menu). CheckChonPlBctc: A5 in "A2,A5"
 # (0395, 0485: BCKQHĐKD and BCĐTK), A6 alone (0395, 0486, 0478: BCKQHĐKD and one LCTT). Menu.xml sheet IDs 01-1..01-4.
 '133-b01b-dnn-2.3.2':{**_declaration('A5','2.3.2',{'year':('2026',)},['01-1','01-4']),'htkkVersion':'5.8.5'},
 '133-b01b-dnn-2.3.2-lctttt':{**_declaration('A5','2.3.2',{'year':('2026',)},['01-1','01-2','01-4']),'htkkVersion':'5.8.5'},
 '133-b01-dnnklt-2.3.2-lcttgt':{**_declaration('A6','2.3.2',{'year':('2026',)},['01-1','01-3']),'htkkVersion':'5.8.5'},
 '133-b01-dnnklt-2.3.2-lctttt':{**_declaration('A6','2.3.2',{'year':('2026',)},['01-1','01-2']),'htkkVersion':'5.8.5'},
 # The xuất khẩu (Menu 01_8 = workbook 01_8_1) and giải thể (Menu 01_10 = workbook 01_8_3) sheets, the same driver and oracle.
 '01-gtgt-tt89-3.0.9-pl018-xk':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_8']),'htkkVersion':'5.8.5'},
 '01-gtgt-tt89-3.0.9-pl018-gt':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_10']),'htkkVersion':'5.8.5'},
 # With PL 01-2/GTGT (Menu sheet 01_2, XML PLuc/PLuc_01_2_GTGT, ticked in the period dialog): the routines of the sheet are the same
 # in HTKK 5.8.4 and 5.8.5; the case runs on 5.8.5. htkk_web gtgt01-tt89-pl012-m10-2026.
 '01-gtgt-tt89-3.0.9-pl012':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_2']),'htkkVersion':'5.8.5'},
 # With PL 01-7/GTGT (Menu sheet 01_7 = workbook 01_7, XML PLuc/Pluc_01_7_GTGT, ticked "01-7/GTGT"), alone or with 01-6/GTGT (ĐTVT)
 # (Menu 01_6_2): the sheet has no routine of its own (SetCoPhuLucHayKhong, T19 = 1); same in 5.8.4 and 5.8.5, run on 5.8.5. htkk_web
 # gtgt01-tt89-pl017-m10-2026 and gtgt01-tt89-pl017-dvvt-m10-2026.
 '01-gtgt-tt89-3.0.9-pl017':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_7']),'htkkVersion':'5.8.5'},
 '01-gtgt-tt89-3.0.9-pl017-dvvt':{**_declaration('Z5','3.0.9',{'month':('10/2026',)},['01_6_2','01_7']),'htkkVersion':'5.8.5'},
 # Expected refusals on HTKK 5.8.5 (REFUSAL_MODE, htkk_period_refusal_cases.py). D1 01/GTGT TT80 (KieuKy 19, NopTheoTinhCQT 3: the
 # period dialog's place and activity as Z5's) after its Menu.xml EndDate 31/12/2026: tháng 01/2027 and quý 1/2027, refused by
 # GeneralFunctions.CheckToKhaiHetHieuLuc before CheckPeriod (so before 0044). C9 to 07/10/2026 (0719) and Y1 to 06/10/2026
 # (0718), refused by frmHTKKPeriod.CheckHLToKhaiTT80; their annexes are ticked as in the accepted cases of the same menus.
 '01-gtgt-2.8.3-period-refusal':_refusal('D1','2.8.3',{'month':('01/2027',),'quarter':('1/2027',)},[]),
 '02-ntnn-tt80-2.5.1-period-refusal':_refusal('C9','2.5.1',{'range':('01/01/2026-07/10/2026',)},['01-1','01-2']),
 '04-ntnn-tt89-3.0.9-period-refusal':_refusal('Y1','3.0.9',{'range':('01/07/2026-06/10/2026',)},['01-1']),
}
ADAPTERS={a['adapterId']:a for a in REGISTRY['adapters']}
check(len(ADAPTERS)==len(REGISTRY['adapters']) and set(ADAPTERS)<=set(TRUSTED_ADAPTERS))
for a in ADAPTERS.values():
 trusted=TRUSTED_ADAPTERS[a['adapterId']]
 check(set(a)=={'adapterId','htkkVersion','menuId','xmlVersion','producer','driver','privacyValidator','profilePolicy'})
 check(a['driver']==trusted['driver'] and a['privacyValidator']==trusted['privacyValidator'] and a['profilePolicy']=='synthetic-9999999997-v1')
 check(a['producer']==trusted['producer'] and a['menuId']==trusted['menuId'] and a['xmlVersion']==trusted['xmlVersion'] and a['htkkVersion']==trusted.get('htkkVersion','5.8.1'))
# Per-case HTKK oracle (optional 'htkkVersion'). Absent = the default oracle (5.8.1), so a case without
# the field dispatches and reports exactly as before. When present it must name a reviewed NON-default
# baseline (one canonical spelling per version) and the case must not gate a release: release, Pages and
# scoped evidence stay on the default oracle (htkk_oracle.py keeps such runs on their own
# '@htkk582' status context, '-htkk582' output branch and immutable anchor).
_oracle_spec=importlib.util.spec_from_file_location('trusted_case_oracle',ROOT/'htkk_oracle.py');oracle=importlib.util.module_from_spec(_oracle_spec);_oracle_spec.loader.exec_module(oracle)
CASE_KEYS=frozenset({'caseId','producerCase','adapterId','format','stagingDirectory','inputBranch','outputBranch','statusContext','releaseGate','unit'})
# Optional per-case taxpayer profile CQT and period-dialog place (htkk_case_geography.py): absent = the fixed synthetic values.
_geography_spec=importlib.util.spec_from_file_location('trusted_case_geography',ROOT/'htkk_case_geography.py');geography=importlib.util.module_from_spec(_geography_spec);_geography_spec.loader.exec_module(geography)
def case_version(c):
 """The reviewed oracle version of one registry case; refuses anything else."""
 check(type(c)is dict and CASE_KEYS<=set(c)<=CASE_KEYS|{'htkkVersion','notBefore',*geography.FIELDS})
 if 'htkkVersion' not in c:return oracle.DEFAULT
 value=c['htkkVersion'];check(type(value)is str and value in oracle.VERSIONS and value!=oracle.DEFAULT and c['releaseGate']is False)
 return value
# Optional 'notBefore' (YYYY-MM-DD, UTC day): the first day HTKK accepts the case's period, statically read from the
# pinned oracle. Before it the case is produced and published as usual but never dispatched and gets no status (it is
# reported as deferred, never as a success). Only a candidate case may carry it. 02/QTT năm 2026 (B8, KieuKy 12):
# frmHTKKPeriod.CheckTuThangDenThang refuses đến tháng 12/2026 while ConvertToDateTime('01/12/2026') > DateTime.Today
# (Message.xml 0471; runs 43642303269/43642305532 on 14/11/2026), so the first accepted day is 2026-12-01.
def not_before(c):
 if 'notBefore' not in c:return None
 value=c['notBefore'];check(type(value)is str and re.fullmatch(r'20[0-9]{2}-[01][0-9]-[0-3][0-9]',value) and c['releaseGate']is False)
 try:check(datetime.date.fromisoformat(value).isoformat()==value)
 except ValueError:check(False)
 return value
CASES={c['caseId']:c for c in REGISTRY['cases']}
# A bound on what the readers parse, like PUBLICATION_MAX_BYTES below (no GitHub limit applies to the registry itself: each case is
# dispatched on its own, and the publication's 128 KiB holds at least 750 cases). Raised from 256 for the W10 Z5 cases.
check(0<len(CASES)<=320 and len(CASES)==len(REGISTRY['cases']))
for c in CASES.values():
 case_version(c);not_before(c)
 check(re.fullmatch('[A-Za-z0-9-]{1,100}',c['caseId']) and re.fullmatch('[a-z0-9-]{1,80}',c['producerCase']))
 a=ADAPTERS[c['adapterId']];u=c['unit']
 # An adapter of a later HTKK release (an XML version absent from 5.8.1) runs only on that oracle.
 check(a['htkkVersion']=='5.8.1' or case_version(c)==a['htkkVersion'])
 check(u['menuId']==a['menuId'] and u['adapterVersion']==a['xmlVersion'] and u['activityCode']=='00' and u['annexes']==TRUSTED_ADAPTERS[a['adapterId']]['annexes'] and type(u['amendmentOrder'])is int and u['amendmentOrder']==TRUSTED_ADAPTERS[a['adapterId']].get('amendmentOrder',0))
 periods=TRUSTED_ADAPTERS[a['adapterId']]['periods'];check(u['periodType'] in periods and u['periodValue'] in periods[u['periodType']])
 for key in ('stagingDirectory','inputBranch','outputBranch'):check(re.fullmatch('[a-zA-Z0-9-]{1,120}',c[key]))
 check(c['statusContext']=='htkk-native/'+c['producerCase'] and re.fullmatch('htkk-web-[a-z0-9-]+-input-v1',c['format']))
 # A candidate case is produced, retained and dispatched with its own status,
 # but cannot block or qualify a release until it is explicitly promoted.
 check(type(c['releaseGate'])is bool)
for key in ('producerCase','stagingDirectory','inputBranch','outputBranch','statusContext'):check(len({c[key]for c in CASES.values()})==len(CASES))
GATE_CASES=tuple(id for id,c in CASES.items() if c['releaseGate'])
# Size cap of the release's input publication ($RUNNER_TEMP/htkk-web-input-publication.json): written by
# publish-htkk-web-inputs.py and read by dispatch-native-cases.py and native_batch.py in the same job. It is a local
# file, not a workflow input or step output (each native case is dispatched with its own nine inputs), so no GitHub
# limit applies; the cap only bounds what the readers parse. One case costs at most 174 bytes compact (a 100-character
# caseId, the registry maximum, and a 40-hex artifactCommit), so 128 KiB holds at least 750 cases (about 1,200 at the
# current average caseId length). The old 16384 held about 153.
PUBLICATION_MAX_BYTES=131072
CANDIDATE_CASES=tuple(id for id,c in CASES.items() if not c['releaseGate'])
check(GATE_CASES and list(CASES)[:len(GATE_CASES)]==list(GATE_CASES))
ANNEX12_CASES=tuple(id for id,c in CASES.items() if c['adapterId']=='01-gtgt-2.8.3-annex12')
ANNEX10_CASES=tuple(id for id,c in CASES.items() if c['adapterId']=='01-gtgt-2.8.3-annex10')
ANNEX16_CSSX_CASES=tuple(id for id,c in CASES.items() if c['adapterId']=='01-gtgt-2.8.3-annex16-cssx')
ANNEX16_DVVT_CASES=tuple(id for id,c in CASES.items() if c['adapterId']=='01-gtgt-2.8.3-annex16-dvvt')
# Both 01-6 annexes share one privacy contract (htkk_annex16_cssx_web_cases.py) and one restore step.
ANNEX16_CASES=ANNEX16_CSSX_CASES+ANNEX16_DVVT_CASES
check(all(not CASES[id]['releaseGate'] and case_version(CASES[id])=='5.8.2' for id in ANNEX16_DVVT_CASES))
check(all(not CASES[id]['releaseGate'] and case_version(CASES[id])=='5.8.2' for id in ANNEX16_CSSX_CASES))
KHBS_CASES=tuple(id for id,c in CASES.items() if c['adapterId'] in ('01-gtgt-2.8.3-khbs','01-gtgt-2.8.3-khbs-lan2','01-gtgt-2.8.3-khbs-annex12','01-gtgt-2.8.3-khbs-annex12-lan2'))
check(all(not CASES[id]['releaseGate'] and case_version(CASES[id])=='5.8.2' for id in KHBS_CASES))
# Kê khai bổ sung 01/NTNN cases (driver NTNN_KHBS_DRIVER): observation cases, never a release gate, HTKK 5.8.2, except a form that
# exists only from a later release (Z5 01/GTGT TT89: HTKK 5.8.4) or a rule a later release changed (Y8 under HTKK 5.8.5), which runs
# on its adapter's oracle.
NTNN_KHBS_CASES=tuple(id for id,c in CASES.items() if ADAPTERS[c['adapterId']]['driver']==NTNN_KHBS_DRIVER)
check(all(not CASES[id]['releaseGate'] and case_version(CASES[id])==TRUSTED_ADAPTERS[CASES[id]['adapterId']]['htkkVersion'] in ('5.8.2','5.8.4','5.8.5') for id in NTNN_KHBS_CASES))
# Those of them whose import is completed by fixed original grid edits (05-1/PBT Thuế tỉnh/CCT, HtkkDeclarationCasePlans.KhbsImportTick).
NTNN_KHBS_TICK_CASES=tuple(id for id in NTNN_KHBS_CASES if TRUSTED_ADAPTERS[CASES[id]['adapterId']].get('tick') is True)
# Those whose bổ sung rounds have no original "Tổng hợp KHBS" (U5: KieuKHBS "", frmWinToKhai.LoadButton hides the button).
NTNN_KHBS_NO_SUMMARY_CASES=tuple(id for id in NTNN_KHBS_CASES if TRUSTED_ADAPTERS[CASES[id]['adapterId']].get('summary') is False)
# Declaration-family cases use their own input/output file names, privacy allowlist and driver.
DECLARATION_CASES=tuple(id for id,c in CASES.items() if ADAPTERS[c['adapterId']]['driver']==DECLARATION_DRIVER)
check(all(not CASES[id]['releaseGate'] for id in DECLARATION_CASES))
# Expected-refusal cases of the same driver (REFUSAL_MODE): their own producer, record file and pass rule; never a release gate,
# never an import or an export, nothing retained.
_refusal_spec=importlib.util.spec_from_file_location('trusted_period_refusal_cases',ROOT/'htkk_period_refusal_cases.py');refusal=importlib.util.module_from_spec(_refusal_spec);_refusal_spec.loader.exec_module(refusal)
DECLARATION_REFUSAL_CASES=tuple(id for id in DECLARATION_CASES if TRUSTED_ADAPTERS[CASES[id]['adapterId']]['mode']==REFUSAL_MODE)
check(set(DECLARATION_REFUSAL_CASES)==set(refusal.CASES) and all(CASES[id]['producerCase']==refusal.CASES[id]['producerCase'] and CASES[id]['unit']['menuId']==refusal.CASES[id]['menuId'] and case_version(CASES[id])==TRUSTED_ADAPTERS[CASES[id]['adapterId']]['htkkVersion'] for id in DECLARATION_REFUSAL_CASES))
def is_refusal(case):return case in DECLARATION_REFUSAL_CASES
# Declaration cases typed into the original grid; never a release gate.
DECLARATION_ENTRY_CASES=tuple(id for id in DECLARATION_CASES if TRUSTED_ADAPTERS[CASES[id]['adapterId']]['mode']==ENTRY_MODE)
# Declaration cases imported and then completed by fixed original edits/ticks; never a release gate.
DECLARATION_TICK_CASES=tuple(id for id in DECLARATION_CASES if TRUSTED_ADAPTERS[CASES[id]['adapterId']]['mode']==IMPORT_TICK_MODE)
# A non-default profile CQT or period place: declaration import cases, or the Z5 kê khai bổ sung lần 1 (every round's period dialog
# goes through the same ConfigureDeclarationPeriod of HtkkDeclarationWebImport.cs, which reads it); never a gate.
GEOGRAPHY_CASES=tuple(id for id,c in CASES.items() if not geography.is_default(c))
GEOGRAPHY_KHBS_ADAPTERS=('01-gtgt-tt89-3.0.9-khbs',)
check(all((id in DECLARATION_CASES and TRUSTED_ADAPTERS[CASES[id]['adapterId']]['mode']==IMPORT_MODE or id in NTNN_KHBS_CASES and CASES[id]['adapterId'] in GEOGRAPHY_KHBS_ADAPTERS) and not CASES[id]['releaseGate'] for id in GEOGRAPHY_CASES))
check(all(geography.FIELDS[0] not in c and geography.FIELDS[1] not in c for id,c in CASES.items() if id not in GEOGRAPHY_CASES))
check(set(t['mode'] for t in TRUSTED_ADAPTERS.values() if 'mode' in t)<={IMPORT_MODE,ENTRY_MODE,IMPORT_TICK_MODE,REFUSAL_MODE})
check(all((t['mode']==REFUSAL_MODE)==(t['producer']==REFUSAL_PRODUCER) for t in TRUSTED_ADAPTERS.values() if 'mode' in t))
def input_mode(case):check(case in DECLARATION_CASES);return TRUSTED_ADAPTERS[CASES[case]['adapterId']]['mode']
DRIVERS=tuple(sorted({a['driver'] for a in ADAPTERS.values()}))
def driver(case):check(case in CASES);return ADAPTERS[CASES[case]['adapterId']]['driver']
def htkk_version(case):check(case in CASES);return case_version(CASES[case])
# Status context of a dispatched case: the registry context, suffixed '@htkk582' for a 5.8.2 case.
def status_context(case):return oracle.status_context(CASES[case]['statusContext'],htkk_version(case))
def is_declaration(case):return case in DECLARATION_CASES
def deferred_until(case,day):
 """The case's notBefore while `day` (a datetime.date, UTC) is earlier, else None."""
 check(case in CASES and type(day)is datetime.date);value=not_before(CASES[case])
 return value if value is not None and day.isoformat()<value else None
def policy(case):
 check(case in CASES);return copy.deepcopy(CASES[case])
def validate_plan(value):
 check(type(value)is dict and value.get('format')=='htkk-case-plan-v1' and value.get('htkkVersion')=='5.8.1' and value.get('nativeQualified')is False and value.get('filingEnabled')is False)
 rows=value.get('nativeCases');check(type(rows)is list);seen=set()
 for item in rows:
  check(type(item)is dict and item.get('caseId')in CASES and item['caseId']not in seen);seen.add(item['caseId']);c=CASES[item['caseId']];a=ADAPTERS[c['adapterId']]
  for key in ('adapterId','producerCase','unit'):check(item.get(key)==c[key])
  check(item.get('producer')==a['producer'] and item.get('profilePolicy')==a['profilePolicy'] and item.get('coverageGranted')is False and re.fullmatch('[a-f0-9]{64}',item.get('descriptorFingerprint','')))
 # A source plan registers either every trusted case or, before the source
 # registers candidates, exactly the release-gate cases. Nothing else.
 check(seen==set(CASES) or seen==set(GATE_CASES))
 return value
