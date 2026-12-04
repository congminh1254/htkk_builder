# Ca native web→HTKK cho 03/TNDN, BCTC, TNCN, 01/CNKD (`declaration-web-import-inspect`)

Một mode chung cho mọi họ tờ khai sau `DeclarationEngine` của htkk_web. Đây là ca hồi quy
giả lập; **chưa là bằng chứng native** cho tới khi có lần chạy Windows thành công trọn
workflow. Mọi ca `releaseGate: false` (bị khóa bằng kiểm tra trong `htkk_native_cases.py`),
release/Pages/cohort/scoped evidence vẫn chỉ chờ 13 ca gate D1.

## Ca (một ca mỗi mẫu)

| caseId | Menu (chuỗi Menu.xml) | KieuKy | Kỳ | Phụ lục | Lá so sánh |
|---|---|---|---|---|---|
| `03TNDN-profit20-Y2025` | `101 → 101_2 → N8` (03/TNDN 2.9.4) | 11 | năm 2025, 01/01–31/12 | 03-1A | 143 |
| `BCTC133-B01a-basic-Y2025` | `101 → 101_6 → A2` (B01a-DNN 2.3.2) | 26 | năm 2025 | 01-1 (BCKQHĐKD), 01-4 (BCĐTK, `PL_CDTK`; HTKK 0485 cần cả hai) | 971 |
| `BCTC200-LT-basic-Y2025` | `101 → 101_6 → 78` (TT200 2.2.6) | 26 | năm 2025, hoạt động liên tục | 01-1 (KQHĐSXKD), 01-3 (LCTTGT; HTKK 0478 cần đúng một LCTT) | 566 |
| `BCTC99-LT-basic-Y2026`, `BCTC99-LT-direct-Y2026`, `BCTC99-LT-capital-Y2026` | `101 → 101_6 → U9` (BCTC TT99/2025 **3.0.5**, oracle **HTKK 5.8.5**) | 26 | năm 2026, hoạt động liên tục | 01-1 (KQHĐKD) và đúng một LCTT: 01-3 (LCTTGT) / 01-2 (LCTTTT) / 01-3 | 810 / 780 / 810 |
| `BCTC99-KLT-basic-Y2026`, `BCTC99-KLT-direct-Y2026`, `BCTC99-KLT-capital-Y2026` | `101 → 101_6 → U9` (BCTC TT99/2025 **3.0.5**, oracle **HTKK 5.8.5**) | 26 | năm 2026, **không** đáp ứng giả định hoạt động liên tục | 01-1 (KQHĐKD) và đúng một LCTT: 01-3 / 01-2 / 01-3 | 810 / 780 / 810 |
| `BCTC133-B01b-basic-Y2026`, `BCTC133-B01b-direct-Y2026` | `101 → 101_6 → A5` (BCTC B01b-DNN TT133 **2.3.2**, oracle **HTKK 5.8.5**) | 26 | năm 2026 | 01-1 (BCKQHĐKD), 01-4 (BCĐTK); ca direct thêm 01-2 (LCTTTT) | 1029 / 1101 |
| `BCTC133-KLT-basic-Y2026`, `BCTC133-KLT-direct-Y2026` | `101 → 101_6 → A6` (BCTC B01-DNNKLT TT133 **2.3.2**, oracle **HTKK 5.8.5**) | 26 | năm 2026 | 01-1 (BCKQHĐKD) và đúng một LCTT: 01-3 / 01-2 | 309 / 276 |
| `05KK-withheld-Q3-2026` | `101 → 101_11 → L7` (05/KK 2.9.3) | 19 | quý 3/2026 (tháng bị HTKK từ chối từ 4/2026, 0682) | — | 52 |
| `05QTT-two-employees-Y2025` | `101 → 101_11 → B9` (05/QTT 2.9.3) | 12 | năm 2025 | 05-1, 05-3 | 145 |
| `01CNKD-TT50-revenue-two-groups-Q3-2026` | `101 → 101_37 → U5` (01/CNKD 2.9.8) | 21 | quý 3/2026 | — | 257 |
| `02QTT-dependants-Y2025` | `101 → 101_11 → B8` (02/QTT 2.7.3) | 12 | năm 2025 (NopTheoTinhCQT 3) | 02-1 (danh sách ẩn; nhập XML thêm mọi phụ lục) | 126 |
| `01NTNN-two-contractors-M09-2026` | `101 → 101_8 → I9` (01/NTNN TT80 2.5.1) | 18 | tháng 09/2026 | — (bảng nhà thầu `BKThueNTNN/ThueNTNN`, 2 dòng) | 70 |
| `03NTNN-no-rate-M10-2026` | `101 → 101_8 → J1` (03/NTNN 3.0.8) | 18 | tháng 10/2026 | — (bảng `BKThueNTNN/ThueNTNN`, 2 dòng, tỷ lệ [9] = 0) | 65 |
| `01NTNN-NCCNN-entry-M10-2026` | `101 → 101_8 → Y8` (01/NTNN, NCCNN TT89 3.0.9), **nhập tay** | 18 | tháng 10/2026 | — (ba bảng; phần II: `ThueNCCNN` 1 dòng, `ThueCNKCT` 1 dòng, `ThueNTNN` khóa; gõ vào lưới gốc) | 103 |
| `04NTNN-TT80-one-subcontractor-2026` | `101 → 101_8 → D6` (04/NTNN TT80 3.0.8) | 22 | từ 01/01/2026 đến 30/09/2026 (`D_D`) | 02-2/NTNN (sheet Menu `01-1` = sheet XLS `01-2`, 1 nhà thầu phụ) | 75 |
| `04NTNN-TT89-one-subcontractor-2026` | `101 → 101_8 → Y1` (04/NTNN TT89 3.0.9) | 22 | từ 01/07/2026 đến 30/09/2026 (`D_D`) | 02-2/NTNN (1 nhà thầu phụ) | 75 |
| `02NTNN-TT89-two-annexes-2026` | `101 → 101_8 → X9` (02/NTNN TT89 3.0.9) | 22 | từ 01/07/2026 đến 30/09/2026 (`D_D`) | 02-1/NTNN (1 nhà thầu nước ngoài, nước cư trú JP), 02-2/NTNN (1 nhà thầu phụ) | 108 |
| `02NTNN-TT80-two-annexes-2026` | `101 → 101_8 → C9` (02/NTNN TT80 2.5.1) | 22 | từ 01/01/2026 đến 30/09/2026 (`D_D`) | 02-1/NTNN (1 nhà thầu nước ngoài: JP, địa điểm 101), 02-2/NTNN (1 nhà thầu phụ, địa điểm 103) | 111 |
| `01CNKD-TT50-310-pl01-three-groups-Q3-2026` | `101 → 101_37 → U5` (01/CNKD **3.1.0**, chỉ oracle **HTKK 5.8.2**) | 21 | quý 3/2026 | 01-4 "PL 01 43/2026/QH16" (`PLuc_01_GiamTNCN_NQ43`, 2 dòng) | 295 |
| `01CNKD-TT50-310-pl03-two-groups-Q3-2026` | `101 → 101_37 → U5` (01/CNKD **3.1.0**, chỉ oracle **HTKK 5.8.2**) | 21 | quý 3/2026 | 01-5 "PL 03 43/2026/QH16" (`PLuc_03_PhaiNop_NQ43`, mục A 1 dòng nhóm 04, mục B dòng mặc định) | 281 |
| `03TNDN-rate15-Y2025`, `03TNDN-rate17-Y2025` | `101 → 101_2 → N8` (03/TNDN 2.9.4, oracle **HTKK 5.8.2**) | 11 | năm 2025, 01/01–31/12 | 03-1A | 143 |
| `05KK-TT89-withheld-Q4-2026` | `101 → 101_11 → Z8` (05/KK-TNCN TT89 **3.0.9**, chỉ oracle **HTKK 5.8.2**) | 14 | quý 4/2026 | — | 69 |
| `05KK-PBT-two-provinces-Q3-2026` | `101 → 101_11 → L7` (05/KK 2.9.3, oracle **HTKK 5.8.2**, mode `web-xml-import-tick-reexport`) | 19 | quý 3/2026 | 05-1/PBT-KK-TNCN (2 dòng tiền lương, 2 tỉnh) | 110 |
| `05KK-TT89-PBT-two-provinces-Q4-2026` | `101 → 101_11 → Z8` (05/KK-TNCN TT89 3.0.9, oracle **HTKK 5.8.2**, mode `web-xml-import-tick-reexport`) | 14 | quý 4/2026 | 05-1/PBT-KK-TNCN (2 dòng tiền lương, 2 tỉnh) | 117 |
| `02QTT-refund-transfer-Y2025` | `101 → 101_11 → B8` (02/QTT 2.7.3, oracle **HTKK 5.8.2**) | 12 | năm 2025 | 02-1 (2 người phụ thuộc); hoàn trả qua chuyển khoản | 126 |
| `02QTT-dependants-Y2026`, `02QTT-refund-transfer-Y2026` | `101 → 101_11 → B8` (02/QTT 2.7.3, oracle **HTKK 5.8.2**) | 12 | năm 2026 (gõ `mskYear`; **hoãn đến 2026-12-01**, `notBefore`) | 02-1 trên **danh sách hiện** (driver chọn, không bao giờ KHBS); như hai ca năm 2025 | 126 (dự kiến) |

Z8 05/KK-TNCN TT89 (`05KK-TT89-withheld-Q4-2026`, non-gating, `htkkVersion` 5.8.2; adapter `05-kk-tncn-tt89-3.0.9` ghim vào
oracle 5.8.2 vì Z8 không có trong Menu.xml 5.8.1): KieuKy 14 = `SetLayoutToKhaiQuy` (chỉ kỳ quý). Driver chỉ tích `chkTKQuy` khi
ô hiện, bật và chưa tích; kết quả `GetPeriodInfo` (KieuKy Q, Quy 4, Nam 2026) là thẩm quyền. `CheckToKhaiBatDauCoHieuLuc` từ chối
quý trước 4/2026 bằng thông báo danh mục (driver chỉ báo ID). Kỳ vọng Decimal theo công thức XLS 5.8.2 (htkk_web
`docs/builder-patches/05KK-TT89-withheld-Q4-2026.md`): [35] = ROUND([23]×10/100,0) = 200001. Plan có 24 ô XML (giới hạn của plan):
mọi chỉ tiêu tính và các ô nhập chúng dùng; so sánh cả cây vẫn phủ đủ 69 lá. Manifest web mang `htkkVersion` 5.8.2
(`MANIFEST_HTKK_VERSION_CASES`), phải bằng `htkkVersion` của ca.

U9 BCTC năm TT99/2025 (`BCTC99-LT-basic-Y2026`, `BCTC99-LT-direct-Y2026`, `BCTC99-LT-capital-Y2026`, non-gating, `htkkVersion`
5.8.5; adapter `99-bctc-3.0.5-lcttgt` / `-lctttt`; producer htkk_web `bctc99-lt-*-y2026`, plan `scripts/htkk-workbook-native-cases-tt99.json`
= bản ghim của htkk_web `data/htkk-workbook-native-cases-tt99.json`). Đọc tĩnh HTKK 5.8.1 đến 5.8.5 (gói chính thức đúng ghim, không
chạy): Menu.xml U9 (MaToKhai 1281, VersionXML 3.0.5, KieuKy 26, StartDate 01/01/2026), `99_BCTC_305.xls/.xsd`, bốn tệp controls và
`_xml_` và IL `BctcTt99Nckt305` giống nhau ở cả năm bản. Sheet của workbook tên `01_1`..`01_3` = sheet Menu.xml `01-1`..`01-3`.
`SetLayoutToKhaiNamTuNgayDenNgayBCTC` hiện ô hoạt động liên tục cho `78,58` và `U9`. `AutoBindData_0` nhánh LT ẩn các dòng của
báo cáo không hoạt động liên tục (dòng 260–372 cùng sheet) nhưng HTKK vẫn kết xuất mọi ô tĩnh, và `ExportXML_0` không xóa nhánh nào.
`ExportXML_0` nhận `xmlNode` là phần tử HSoThueDTu (`WinDoWorkExportXML`); đường dẫn thứ hai của nó bắt đầu lại bằng `HSoThueDTu/`
nên trả null và ném lỗi trong try của chính nó: ngayLap không được chép vào `TKhaiThue/ngayKy`, ngày ký là ngày kết xuất
(`ExportDatePaths`, như A2 và Y7). Ca đặt ngayLap 25/11/2026 khác ngày lập để thấy điều này. `BCTC99-LT-direct-Y2026` có ct25,
ct26 > 0 để quan sát ct30 (V69).

**Run 46309315260** (builder 8dbed56, web 79e930be, HTKK 5.8.5): `declaration-import-sheet-not-matched`, 18 ô kiểm,
`declarationCellMismatchMask` 65536 = chỉ ô thứ 17 (`01-1|V69`, chờ 1.300.000.000) lệch, `declarationCellZeroMask` 0 (HTKK có số, khác
0), `declarationCellLockedMask` 229376 = ba ô công thức V252, V69, V108 khóa; các ô nhập V52 ([01]), V55 ([11]), V64 ([25]),
V68 ([26]) đều khớp. Dãy token BIFF của V69 là `V56 V60 + V61 + V62 V64 + V68 + tParen tSub`, tức 20 + 21 + 22 − (23 + 25 + 26), **đúng** Mẫu B 02 - DN
của Thông tư 99/2025/TT-BTC: HTKK tính 1.000.000.000 − 300.000.000 = **700.000.000**. Số 1.300.000.000 của web đến từ xlrd 2.0.2, vốn bỏ
ngoặc của toán hạng phải cùng bậc của `-` khi dựng lại chuỗi công thức (`V56+V60+V61-V62+V64+V68`). htkk_web sửa cách dựng lại
(`scripts/htkk_xlrd_paren.py`) cho mọi importer; ô kiểm `01-1|V69` và lá ct30, ct60 nay chờ 700.000.000 (ct50 cũng 700.000.000).

U9 BCTC năm TT99/2025, nhánh doanh nghiệp không đáp ứng giả định hoạt động liên tục (`BCTC99-KLT-basic-Y2026`,
`BCTC99-KLT-direct-Y2026`, `BCTC99-KLT-capital-Y2026`, non-gating, `htkkVersion` 5.8.5; adapter như ca LT; producer htkk_web
`bctc99-klt-*-y2026`, plan `scripts/htkk-workbook-native-cases-tt99-klt.json` = bản ghim của htkk_web
`data/htkk-workbook-native-cases-tt99-klt.json`, sha256 `76fb7eb6…`). Đọc tĩnh HTKK 5.8.5 (không chạy): không có menu, workbook,
sheet hay XML riêng cho DNKLT. Cùng U9, cùng bốn sheet, cùng `99_BCTC_305.xsd`. Hộp kỳ có hai ô loại trừ nhau
(`chkQTNamDau_LienTuc` mặc định tích, `chkQTNamDau_KhongHoatDongLienTuc`), ô thứ hai cho `DoanhNghiepHoatDongLienTuc` = `KL`.
`AutoBindData_0` nhánh else: AD9 = `0` (nhãn B10 thành "không đáp ứng"), hiện dòng 260–372 (B 01 - DNKLT) và ẩn dòng 50–259.
HTKK vẫn kết xuất mọi ô tĩnh. `ExportXML_0` nhánh else ghi `hoatDongLienTuc` false, `hoatDongKhongLienTuc` true, không chép hay
xóa gì. `CellChange_0`: V354/W354 := 355 + 356 (ô mở, XLS không có công thức). Khi nhập XML (0278), `ConvertToBool(hoatDongLienTuc)`
(Boolean.TryParse) phải khớp lựa chọn của hộp kỳ. Không có B 02/B 03/B 09 - DNKLT riêng: KQHĐKD và LCTT vẫn là sheet 01_1..01_3,
và CheckChonPlBctc / 0478 vẫn cần KQHĐKD cùng đúng một LCTT. Plan chỉ nhập ở dòng 260–372 và dòng chữ ký 383/385 của sheet 01, và mỗi
ca chờ hai cờ false/true (`htkk_workbook_native_cases.TT99_KLT`). Driver (`HtkkDeclarationWebImport.cs`) tích
`chkQTNamDau_KhongHoatDongLienTuc` cho ca có `NotGoingConcern` và đòi ô đó hiện, đã tích, ô LT không tích. Chỉ lần chạy native mới
trả lời được: HTKK có nhận nhập với ô KL tích không; V354 sau nhập (lệnh nhập không chạy `CellChange_0`) giữ số của tệp hay không;
HTKK có ghi đúng cả hai báo cáo cùng cờ false/true không. Chưa chạy trên Windows.

BCTC TT133 B01b-DNN (A5) và B01-DNNKLT (A6), W24 (`BCTC133-B01b-basic-Y2026`, `BCTC133-B01b-direct-Y2026`, `BCTC133-KLT-basic-Y2026`,
`BCTC133-KLT-direct-Y2026`, non-gating, `htkkVersion` 5.8.5; adapter `133-b01b-dnn-2.3.2`, `133-b01b-dnn-2.3.2-lctttt`,
`133-b01-dnnklt-2.3.2-lcttgt`, `133-b01-dnnklt-2.3.2-lctttt`; producer htkk_web `bctc133-b01b-*-y2026`, `bctc133-klt-*-y2026`; plan
`scripts/htkk-workbook-native-cases-tt133-b01b-klt.json` = bản ghim của htkk_web `data/htkk-workbook-native-cases-tt133-b01b-klt.json`,
sha256 `61f83937…`). Đọc tĩnh HTKK 5.8.5 (htkk_web `scripts/import-htkk-bctc133-b01b-klt-contract.py`): A5 là menu `BctcB01bTt133`
(MaToKhai 684), A6 là menu `BctcB01KltTt133` (MaToKhai 685), cả hai XML 2.3.2, KieuKy 26, workbook, controls, mẫu `_xml_` và XSD giống
5.8.1. Lớp `BctcB01bTt133Nckt232` / `BctcB01KltTt133Nckt232` là lớp của A2 với CellID khác; không có `ExportXML_n` nên `ngayKy` là
ngày kết xuất (`EXPORT_DATES`). A6 là menu riêng: hộp kỳ không có ô hoạt động liên tục cho A6 (`SetLayoutToKhaiNamTuNgayDenNgayBCTC`
chỉ hiện ô đó cho 78, 58, U9), nên driver đi đường A2 (`ContinuousOperation` false). `CheckChonPlBctc`: A5 thuộc nhánh "A2,A5"
(0395, 0485: cần BCKQHĐKD và BCĐTK); A6 có nhánh riêng (0395, rồi 0486 thiếu BCKQHĐKD, rồi 0478 thiếu LCTT). A6 không có sheet
BCĐTK. Không ô nào trong danh sách đổi dấu của `CellChange_0/2/3` giữ số dương (lệnh sửa ô của HTKK đổi số dương thành âm; lệnh
nhập không chạy nó). Chỉ lần chạy native mới trả lời được: HTKK có nhận tệp và ghi lại đúng mọi lá của A5/A6 không (đặc biệt cây
`PL_CDTK` của A5 và bảng B01-DNNKLT của A6), và hộp kỳ của A6 có nhận bộ phụ lục 01-1 + một LCTT như đọc tĩnh không. Chưa chạy
trên Windows.

Lần chạy đầu (đợt phát hành 47295374152, web 4ba562ca5, builder 4ca8225; collector 47300854740): cả bốn ca qua hộp kỳ (A6 nhận
01-1 + một LCTT, A5 nhận 01-1 + 01-4 và 01-1 + 01-2 + 01-4), nhập tệp, khớp mọi ô kiểm, kết xuất, rồi dừng ở
`declaration-export-not-matched` với đúng một lá khác (`declarationTreeMismatchMask` 2, lá 31, kind 5): `TKhaiThue/ngayKy` là ngày
kết xuất 2026-12-04, web ghi ngày lập 2026-11-27. Bản ghi xuất bản cho mọi lá thuế khớp (`allTaxValuesMatched`, `mismatchLeafOrdinals`
rỗng) vì `EXPORT_DATES` của Python đã có bốn ca; `HtkkDeclarationCasePlans.ExportDatePaths` của bộ so sánh C# chỉ có A2, Y7, U9.
So cây gốc giữ ở htkk_web (`declaration-native.xml` của các artifact d0f84621, 150cfdeb, e57dd72b, 3476cb22) với cây web: cùng 1029 /
1101 / 309 / 276 lá, cùng thứ tự, mọi lá thuế trùng; chỉ khác lá nhận dạng dịch vụ, hồ sơ và ngày kết xuất như mọi ca A2. W24b thêm A5,
A6 vào `ExportDatePaths` và một test giữ hai danh sách bằng nhau. Cần chạy lại bốn ca.

N8 thuế suất C7 15% / 17% (`03TNDN-rate15-Y2025`, `03TNDN-rate17-Y2025`, non-gating, `htkkVersion` 5.8.2, adapter
`03-tndn-2.9.4` như ca profit20; producer htkk_web `tndn03-rate15-y2025` / `tndn03-rate17-y2025`, plan
`scripts/htkk-workbook-native-cases-582.json` = bản ghim của htkk_web `data/htkk-workbook-native-cases-582.json`). Đọc tĩnh
HTKK 5.8.2 (gói chính thức đúng ghim, không chạy): Menu.xml N8, `03_TNDN_TT80_294.xls/.xml/.xsd` và `Tndn03TT80Nckt294` giống
5.8.1; `DM_DUNG_CHUNG.xml` DC_184 = `15`, `17`, `20`. `AutoBindData_0` chỉ khóa combobox C_66 (`ctC7_tenThueSuat`, SelectedValue
R_66 = `ctC7_thueSuat`) khi `PeriodInfo.Nam < 2025` (`GeneralFunctions.LockUnLockCol(…, true, false)`), nên năm 2025 giữ mục đã
nhập từ XML; không có kiểm tra doanh thu. C9 (O70) = ROUND(O66×R66/100) + ROUND(O67×O68/100). Ô kiểm thêm R66 (mã đã nhập) và
O70 (C9 của chính HTKK): 15% → R66 15, C9 39.000.000, I1 19.000.000; 17% → R66 17, C9 357.000.000, I1 57.000.000. Manifest web mang
`htkkVersion` 5.8.2 (`MANIFEST_HTKK_VERSION_CASES`). Năm 2026 không dùng: hộp kỳ chỉ từ chối năm lớn hơn năm hiện tại (0063) nhưng
chưa lần hết các nhánh khác; mẫu và lớp giống hệt cho năm 2026. Chưa chạy trên Windows.

U5 3.1.0 (`01CNKD-TT50-310-pl01-three-groups-Q3-2026`, non-gating, `htkkVersion` 5.8.2; adapter `01-cnkd-hkd-3.1.0-pl01`
ghim vào oracle 5.8.2 vì XML 3.1.0 chỉ có trong HTKK 5.8.2): ca doanh thu 2.9.8 thêm nhóm 04 (200tr); tích giảm thuế NQ 43/2026/QH16
(cột AJ `chonGiamThue`) ở nhóm 01 và 04. Thứ tự dòng 291–293 = nhóm 01 (tích), 04 (tích), 02 (không giảm, cuối) — từ run
43138236726, xem lỗi HTKK 5.8.2 bên dưới. Oracle Decimal (`htkk_hkd_web_cases.py`): CE = ([15]−[16])×tỷ lệ TNCN (1,5tr / 3tr / 3tr),
PL 01 H = G×30% (H20 = `G20*30.0%`), [17] = CE − CD + CF (AE291 = `CE291-CD291+CF291`, CD = H, CF = 0): 1.050.000 / 2.100.000 /
3.000.000, [20] TNCN 6.150.000, [47] 22.150.000. Tổng PL 01 theo đúng ràng buộc của `01_43_1_CNKD_HKD_TT50_310.xml`: H_22 (Σ được
giảm) → `tongSoThueTNCN_phaiNop` = 1.350.000, G_22 (Σ phải nộp) → `tongsoThueTNCN_duocGiam` = 4.500.000. Câu hỏi mở: AJ và CD không
có trong XML; nếu "Nhập từ XML" để AE tính lại với CD = 0 thì ô kiểm AE291/AE293 thất bại và ca cần chế độ `original-entry-export`.
Đã xác nhận (run 43127371885, 43130173107): nhập XML thành công, `declarationCellMismatchMask` 40 = AE291/AE293; PL 01 nhập đúng.
Ca chuyển sang chế độ `web-xml-import-tick-reexport` (mục dưới).

### Chế độ ca native `web-xml-import-tick-reexport` (U5 3.1.0, `01CNKD-TT50-310-pl01-three-groups-Q3-2026`, non-gating)

Cùng driver/GUI mode `declaration-web-import-inspect`, cùng input web (không đổi: nhánh input, `web_artifact_commit`,
`web_source_sha` như run 43130173107), cùng "Nhập từ XML" gốc; sau thông báo nhập thành công, kế hoạch cố định
`HtkkDeclarationCasePlans.ImportTick(caseId)` (adapter `01-cnkd-hkd-3.1.0-pl01`, mode `IMPORT_TICK_MODE`) làm thêm các thao
tác gốc cho phần lưới mà XML không mang được, rồi mới tới ô kiểm, Kết xuất, XSD và so toàn cây như mọi ca import.
Nguồn (đọc tĩnh TAX.HTKK.Business.dll / HTKK.exe 5.8.2, ghim `u5-310-tick-*` trong `htkk-oracle-baselines.json`, trạng thái
`added-reviewed`: phương thức chỉ có từ 5.8.2, 5.8.1 không có lớp `CnkdHkd01TT50Nckt310` nên `TickMethodPins()` từ chối):

- XML không có `chonGiamThue` (AJ) / `ct17_soThueGiam` (CD); sau nhập AJ trống, CD = 0, AE = CE. `AutoBindData_0` →
  `lockUnLockA_TK` để AJ mở ở dòng có CE > 0.
- Cột khóa dòng con (BN/BK/CA/BS/BO/BP, không có đường dẫn XML) chỉ được `SetCacDongCon` ghi (cho mọi dòng của bảng, qua
  `GeneralFunctions.SetLaiDongConBangF5`), và `SetCacDongCon` chỉ chạy từ `CellChange_0`, tức một lần sửa ô gốc. Nếu không,
  `daySangPLGiamThue` chép BN/BK/CA rỗng sang PL 01 (C/D/N) và so cây lệch ở `ma_diaDiemKD`/`ten_diaDiemKD`/`mst_diaDiemKD`.
- `CopyTableToTable5(deleteDataOld = true, colCompare AJ, valueCompare "true")` xóa các dòng PL 01 đã nhập và dựng lại từ
  các dòng đã tích; CD dòng tích := H của dòng PL 01 khớp C/I/K (H = G × 30%, XLS H20), dòng không tích CD := 0; `capNhatToKhai`
  (CF = 0 khi không có PL 03). AE = CE − CD + CF là kết quả của chính HTKK.
- `ButtonClick_0` nhận `idxRow`/`idxCol` 0-based (WinDoWorkEvent.ButtonClick truyền `e.Row`/`e.Column`) nhưng đọc CE/ghi AJ ở
  `idxRow − 1`, tức dòng ngay trên ô bấm (dòng tiêu đề 290 trống hoặc dòng 291 vừa tích; AJ của dòng trên được tính lại từ CE của chính nó, không đổi dấu tích): chỉ đổi khóa/giá trị AJ của dòng
  đó, rồi `DetectIndexOfTable(idxRow + 1)` đúng dòng bấm → `daySangPLGiamThue`, `capNhatToKhai`. AJ293 vẫn trống (kiểm lại).

Thứ tự, mỗi lượt timer một thao tác: `tick-pins` (13 thân phương thức, cùng cách ghim với Y8) → `tick-edits`: L291 rồi L292 qua
editor gốc (`^a`, giá trị, `{TAB}` như Y8), mỗi ô hai lần, `0` rồi giá trị web, để chắc chắn có thay đổi thật nên
FpSpread.Change → `winFpSpread_CellChange` → `WinDoWorkEvent.CellChange` → `CellChange_0` chạy (cột L cũng chép L → U) →
`tick-ticks`: SPACE trên AJ291 rồi AJ292 (ô `CheckBoxCellType` mở, chưa tích, hiện; dòng PL 01 theo thứ tự dòng tờ khai)
→ ButtonClicked → `ButtonClick_0` →
`tick-inspect`: AJ291/AJ292 còn tích, AJ293 trống (bắt buộc); đọc lại BN291..293 = `00001`, CA291..293 = MST hồ sơ (chỉ chẩn
đoán, mask) → ô kiểm chung (thêm CD291 = 450.000, CD292 = 900.000, CD293 = 0; AE theo thứ tự dòng mới, không nới) → Kết xuất.
Stage thành công `declaration-import-tick-exported`; thất bại thao tác `declaration-import-tick-not-matched`. Trường chẩn đoán
(không giá trị): `declarationTickMethodPinsMatched`, `…EditsMatched`, `…TicksMatched`, `…ReadbackMatched`, `…PlannedCount`,
`…ActionCount`, `…FailureCode` (1 pin, 3 ô tích không phải `CheckBoxCellType`, 7 ô tích bị khóa, 12 ô tích đã tích sẵn,
14 dòng ô tích bị ẩn, 4 tích không ăn, 5 ô tích/ô trống đổi sau đó,
6 metadata, 8 ô sửa khóa, 9 kiểu ô, 10 foreground/focus, 11 editor, 13 đọc lại ô sửa, 17 thông báo gốc), `…MethodPinMask`,
`…MismatchMask` (bit = chỉ số thao tác), `…ReadbackMask` (bit 0–7 đọc lại, 8–11 ô tích, 12–15 ô phải trống). Provenance:
`inputMode` = `web-xml-import-tick-reexport`, `originalImportSucceeded` = true.

**Run 43136692872** (builder 5b4c940, web 93bb0c2a, HTKK 5.8.2): nhập XML thành công, 13/13 pin khớp, hai lần sửa L291 khớp
(`declarationTickActionCount` 2), rồi dừng ở thao tác 2 = lần tích đầu (AJ293, khi đó tích trước) với mã 3 (`MismatchMask` 4):
ô không phải checkbox mở chưa tích. Giải thích theo nguồn: chỉ `CellChange_0` của dòng được sửa tính lại `AJ.Locked = !(CE > 0)`
cho dòng đó, nên sau nhập AJ của dòng chưa sửa vẫn khóa; thứ tự AJ293-trước dựa vào `lockUnLockA_TK` của chính lần bấm đó
nên không thể mở ô trước khi bấm. Sửa: sửa cả L293 (0 rồi 200.000.000) và tích theo thứ tự dòng (AJ291, AJ293); mã 3 tách
thành 3/7/12/14 để lần chạy sau nói rõ điều kiện nào hỏng.

**Run 43138236726** (builder 55f1df9, thứ tự dòng cũ 01 tích / 02 trống / 04 tích): pha tích khớp hết (6/6 thao tác, mã 0, đọc
lại khớp), dừng ở `declaration-import-sheet-not-matched`, `declarationCellMismatchMask` 4128 = bit 5 (AE293) và bit 12 (CD293);
AE291, CD291, CD292 và PL 01 G20/H20/G21/H21 khớp. **Lỗi HTKK 5.8.2** (`CnkdHkd01TT50Nckt310.daySangPLGiamThue`, token
0x06000927, IL 1274 byte, ghim `u5-310-tick-pl01`): sau khi dựng lại PL 01, vòng lặp các dòng của table_1/table_2 dùng bộ đếm
dòng (bắt đầu `DataLocationTemplateRowStart`). Dòng tích: tìm dòng PL 01 khớp C/I/K, CD := H, rồi tăng bộ đếm (0x049b). Dòng
không tích: CD := 0 (0x0321) rồi `br` thẳng về MoveNext (0x0327 → 0x04a2), **bỏ qua lệnh tăng bộ đếm**. Từ dòng không tích đầu
tiên, mọi lần lặp sau đều đọc lại đúng dòng đó: dòng tích đứng sau không bao giờ được gán CD (giữ 0), trong khi PL 01 vẫn liệt kê
số được giảm của nó. HTKK khi đó tự mâu thuẫn ([17] dòng đó = CE, còn PL 01 ghi giảm). Web đúng theo NQ 43/2026/QH16 và công thức
HTKK ([17] = CE − CD + CF, CD = H của dòng PL 01 tương ứng). Ca đổi thứ tự dòng (tích trước, không giảm sau) để oracle HTKK
không chạm lỗi; tổng không đổi. Bản mô tả lỗi để chủ dự án gửi nếu muốn: htkk_web `docs/HTKK-582-LOI-GIAM-THUE-NQ43.md`.
Ca thứ tự mới cần nhánh input mới (release web) rồi mới chạy được.

**Run 43143244393** (builder d21e513, web 838ba882, thứ tự dòng mới): pha tích 6/6, 13/13 ô kiểm và 5/5 lá XML khớp, XSD hợp lệ,
dừng ở `declaration-export-not-matched` với `declarationTreeMismatchMask` 40 (8 CTieuTKhaiChinh + 32 cấu trúc) và
`declarationTreeLeafCount` 295 = đủ lá. Đủ lá nghĩa là không có khác tên phần tử hay số con (hai loại đó dừng đệ quy và làm
thiếu lá), nên khác biệt cấu trúc là **thuộc tính** (ví dụ `xsi:nil` hay `id`) của một phần tử trong CTieuTKhaiChinh, có thể kèm
khác văn bản. Mask theo mục không đủ để chỉ ra phần tử nào. So cây vì vậy báo thêm chi tiết không giá trị, không đường dẫn:
`declarationTreeAttributeMask` (1 `xsi:nil`, 2 `id`, 4 thuộc tính khác), `declarationTreeTextMismatchCount`,
`declarationTreeFirstMismatchOrdinal` (thứ tự tiền tự 1-based của phần tử khác đầu tiên **trong XML web tổng hợp**, để đối chiếu
với input web) và `declarationTreeFirstMismatchKind` (1 tên, 2 thuộc tính, 3 số con, 4 nội dung trộn, 5 văn bản lá, 6 lá dịch
vụ, 7 ngày kết xuất). Phép so không đổi (không nới).

**Run 43144854648** (builder d170c71): `declarationTreeAttributeMask` 1 (`xsi:nil`), khác đầu tiên ở thứ tự 63 = `mst_diaDiemKD`
của dòng địa điểm table_1 (web `xsi:nil`), loại 2 (thuộc tính), `declarationTreeTextMismatchCount` 3, đủ 295 lá. Trong nguồn
5.8.2 không có lệnh nào của `CnkdHkd01TT50Nckt310` ghi ô đầu bảng này (`SetCacDongCon` chỉ đọc nó; `lockUnLockA_TK` chỉ xóa khối
TMDT/LPS). Để biết phía HTKK là rỗng không nil, MST hồ sơ hay giá trị khác, so cây báo thêm `declarationTreeMismatch1..4`: bốn
phần tử khác đầu tiên, mỗi số = thứ tự × 100 + loại × 10 + lớp văn bản phía native (0 không phải lá, 1 rỗng, 2 MST giả lập
9999999997, 3 bằng văn bản web, 4 khác). Không giá trị, không đường dẫn.

Vì sao không gõ lại cả tờ khai (`original-entry-export` như Y8): nhập XML giữ đúng mọi ô khác (ca 2.9.8 khớp toàn bộ; ca 3.1.0
chỉ lệch AE291/AE293), phần thiếu chỉ là ô tích AJ; nhập tay đầy đủ cần thêm ba loại danh mục thả xuống chưa từng chạy
(tỉnh control 100, xã control 101 phụ thuộc tỉnh, nhóm ngành DC_185), F5 trong bảng địa điểm lồng nhau và ô (1) B_26, mỗi thứ
một ẩn số Windows không liên quan tới NQ 43, trong khi phép tính giảm thuế (ButtonClick_0 → daySangPLGiamThue →
capNhatToKhai, công thức XLS) là cùng một đường trong cả hai chế độ.

U5 3.1.0 với PL 03 (`01CNKD-TT50-310-pl03-two-groups-Q3-2026`, non-gating, `htkkVersion` 5.8.2; adapter `01-cnkd-hkd-3.1.0-pl03`,
mode `web-xml-import-tick-reexport`): Mẫu 03 của NQ 43/2026/QH16 (thuế phải nộp bù khi doanh thu vượt 10 tỷ). Header (1); địa điểm
00001 (trụ sở chính) dòng 291 nhóm 01 (300tr, CE 1,5tr) và dòng 292 nhóm 04 (200tr, CE 3tr); PL 03 mục A (tự kê khai) **một**
dòng 300.000 cùng địa điểm, nhóm 04 (để capNhatToKhai phải khớp theo nhóm, không theo vị trí), mục B (khai thay) dòng mặc định. Dòng PL 03 có trong XML; thuế bù CF (`ct17_soThueBu`) của dòng ngành
nghề thì không: chỉ `CnkdHkd01TT50Nckt310.capNhatToKhai` (0x0600092a, ghim `u5-310-tick-capnhat`) ghi nó, được gọi từ `CellChange_0`,
`CellChange_4`, `ButtonClick_0`, và đọc khóa dòng con BN mà chỉ `SetCacDongCon` ghi. Kế hoạch ImportTick vì vậy chỉ có thao tác sửa
L291 (0 rồi 300.000.000), không tích ô nào (`HtkkDeclarationTickPlan` cho phép 0 ô tích, luôn có ít nhất một thao tác sửa; không có
ô tích thì sang thẳng bước đọc lại). capNhatToKhai với (1), không (2): CF = H của dòng mục A **đầu tiên** có D = BN và K = BM (so
chuỗi `op_Equality`, 0x0400/0x040b, rồi `leave` khỏi bảng mục A); mục B chỉ cho trụ sở chính, khớp theo nhóm (dòng mặc định không có
nhóm). Dòng thiếu BN/BM bị bỏ qua mà không tăng chỉ số dòng (0x02fd, lỗi tương tự daySangPLGiamThue) — ca không chạm vì mọi dòng có
mã địa điểm và nhóm. Oracle Decimal (`htkk_hkd_web_cases.py` `pl03_cf`): CF 0 / 300.000, [17] = CE − CD + CF = 1.500.000 /
3.300.000, [20] TNCN 4.800.000, [14] 9.000.000, [47] 13.800.000; tổng PL 03 (H_28 → `tongSoThueTNCN_phaiNop`, G_28 →
`tongsoThueTNCN_duocGiam`) 300.000. Ô kiểm: U, CF, CD (= 0), AE của 291–292 và G/H của PL 03 dòng 22 (dòng tổng kiểm qua XML).
Web giữ cổng `CNKD_310_PL03_RELEASED = false` cho tới khi ca này khớp.

Lần chạy 43162952097 (bản trước của ca: mục A **hai** dòng 600.000 nhóm 01 và 300.000 nhóm 04) dừng ở
`declaration-export-original-message-rejected`, `exportRejectedMessageId` 279 ("Có lỗi xảy ra khi kết xuất tờ khai xml."), sau khi
2/2 thao tác sửa, 12/12 ô kiểm và các ghim đều khớp. 0279 là kiểm tra XSD của chính HTKK trên tệp nó vừa kết xuất
(`WinDoWorkEvent.WinDoWorkExportXML` 0x6000045: `ValidateXmlAgainstXsd(xml, ToKhaiInfo.XsdFileName)` sai → 0279 ở 0x0b4c; ngoại lệ
→ 0x0b57). **Lỗi HTKK 5.8.2** (đọc tĩnh): trong `01_CNKD_HKD_TT50_310.xls` (sha 864ef2c1…) sheet 01_5, `mst_diaDiemKD` của dòng PL 03
(cột N, Controltype 0, `01_43_3_CNKD_HKD_TT50_310.xml`) là công thức tương đối `N22 = E8` / `N26 = E8` (E8 = 01!I92, MST người nộp
thuế). Dòng thứ hai của một mục được thêm bằng `WinSpreadProcess.InsertTableRow` (0x60001fa: `Rows.Add` rồi `SheetView.CopyRange`
từ dòng mẫu), nên công thức dịch thành `N23 = E9` — ô trống. Khi nhập XML, `fpSpBindDataCell` (0x60001aa) chỉ `ResetFormula` cho ô
mở khóa; N bị khóa nên giữ công thức, giá trị nhập không thay được nó. `ExportDataTableToTableNode` (0x6000050) lấy `get_Text`
(Controltype 0, `GetValueExport`), `Trim` → rỗng; `mst_diaDiemKD` là `TINType`, không nillable → XSD sai → 0279. Người dùng
HTKK 5.8.2 có từ hai dòng trong cùng một mục PL 03 (tự gõ hay nhập XML) đều không kết xuất được. XML của web (MST trên mọi dòng)
đúng XSD; ca chỉ đổi thiết kế sang một dòng mỗi mục để HTKK làm được oracle, không nới kiểm tra nào. Nếu bản một dòng vẫn 0279 thì
giả thuyết này sai và phải chẩn đoán lại.

B8 (02/QTT) dùng ca thiết kế `02QTT-dependants-Y2025` (hai người phụ thuộc, 6 và 12 tháng); web kết xuất XML qua descriptor engine.

B8 hoàn trả qua chuyển khoản (`02QTT-refund-transfer-Y2025`, non-gating, `htkkVersion` 5.8.2, adapter `02-qtt-tncn-2.7.3-refund`;
producer htkk_web `tncn02qtt-refund-transfer-y2025`, plugin `qtt02-refund-transfer`, ẩn trong ứng dụng bởi
`QTT02_REFUND_TRANSFER_RELEASED` đến khi ca này đạt). Năm 2025, hai người phụ thuộc như ca dependants, [33] 20.000.000 → [44] = [46] =
14.120.000 (> 5 triệu: Header B51 bắt buộc chuyển khoản), `chuyenKhoan` 1, `tenChuTaiKhoan` = tên NNT giả lập, tài khoản giả lập
9999000011112, ngân hàng 01204003 (`DM_Tinh_NganHang`, MaTinh 101). Đọc tĩnh HTKK 5.8.2 (gói chính thức đúng ghim, không chạy):
`TncnQtt02TT80Nckt273` (.ctor, ButtonClick_0, CellChange_0, GetDM) và `GeneralFunctions` (checkLockUnLockCells, LockUnLockCol,
RemoveDiacritics) giống 5.8.1 từng lệnh; XLS/XML/XSD 2.7.3 trùng byte. Mọi lá chuyển khoản có trong XML (ô tỉnh G151 chỉ lọc danh
sách ngân hàng, không xuất XML); `fpSpBindDataCell` (0x60001aa) ghi văn bản vào ô control 0 kể cả khi khóa (H149 tên chủ tài khoản),
control 98 lấy lại tên ngân hàng theo mã (`GetValueFromSelectedCell`). Nên mode là nhập XML → kết xuất lại, không cần thao tác trong
lưới gốc; ô kiểm đọc [21]/[24]/[34]/[44]/[46], F145 và số tài khoản O149; lá XML kiểm = lá thiết kế; tên chủ tài khoản và ngân hàng
do so sánh cả cây quyết định. Giới hạn: ca không quan sát ButtonClick_0 tự điền H149 (tên giả lập không dấu nên giá trị trùng). Câu
hỏi mở trước đây (kỳ năm 2026) đã có câu trả lời ở dưới.

**Đổi sang năm 2025 (run 43551336755).** Ca ban đầu `02QTT-refund-transfer-Y2026` dừng ở `declaration-period-inputs-not-matched`
(chưa nhập XML; `declarationPeriodMatched` true, `declarationAnnexMatched` false, HTKK không hiện thông báo từ chối;
`axfpsPhuLuc` hiện, trong khi ở ca `02QTT-dependants-Y2025` cùng đợt thì ẩn). Đọc tĩnh (5.8.1 và 5.8.2 như nhau):
`frmHTKKPeriod.LoadDefaultInfor` mở kỳ năm ở `Now.Year − 1` (2025 khi chạy năm 2026), nên ca năm 2025 không gõ lại `mskYear`
(`SetDeclarationText` bỏ qua khi đã đúng); gõ 2026 làm chạy `mskYear_Leave` → `UpdatePeriodByVerSion`, hàm này đặt
`pnVT2_PhuLucKeKhai.Visible = true` cho menu có hơn hai sheet (B8: 02, 02-1, KHBS) ngoài các menu loại trừ. Driver dùng
`AnnexPanelHidden` (bố cục `SetLayoutToKhaiNamTuThangDenThang` ẩn danh sách) và coi danh sách hiện là không khớp, không nhấp. Không
phải HTKK từ chối năm 2026. Ca chuyển sang `02QTT-refund-transfer-Y2025`, cùng số liệu (mẫu 2.7.3 không phân nhánh theo năm); không
nới kiểm tra nào của driver. **Năm 2026 phải kiểm lại khi mùa quyết toán 2026 mở** (từ 01/01/2027 hộp kỳ mở năm 2026), hoặc khi
driver chọn đúng phụ lục trên danh sách hiện của B8. Chưa chạy trên Windows.

**Năm 2026: danh sách phụ lục hiện của B8 (chưa chạy Windows).** Đọc tĩnh lại trên gói HTKK 5.8.2 đúng ghim (HTKK.exe
331ed84a…, Menu.xml f26c2ea2…, FarPoint.Win.Spread.dll 2e7a0d4f…; chỉ dnfile, không chạy/nạp): B8 có `KieuKHBS="3"` và bốn sheet
(Tờ khai, 02-1, 01-KHBS, 01-1/KHBS; VersionToKhai.xml không có B8, nên `checkVersionDateEffect` trả false, không `FormInit` lại).
`UpdatePeriodByVerSion` nhánh KieuKHBS 3 (hơn ba sheet): `pnVT2_PhuLucKeKhai.Visible = true`, `LoadPhuLucSpread`, rồi ẩn lại cho
B9/B8/W1 (0x408). `WinSpreadProcess.BindDataToPhuLucSpread`: sheet có "KHBS" trong SheetName không có dòng (bỏ qua, không đếm),
`Rows.Count` = số phụ lục còn lại (B8: 1, `02-1/BK-QTT-TNCN`, `CheckBoxCellType` TextTrue = SheetName); nhánh riêng B8 đặt dòng 0
và dòng 1 tích + khóa. `GetPhuLucDaKeKhai(panelVisible, …)`: khi danh sách ẩn mọi phụ lục không KHBS vào `DicSheet` (tích, khóa,
`chkChonPhuLucKeKhaiAll` tích và khóa); khi hiện chỉ phụ lục đã có tệp dữ liệu. Lần bind sau (danh sách hiện, đã còn một dòng):
`Cells[1,0]` ném `IndexOutOfRangeException` (FarPoint `Cells.get_Item`: dòng ≥ RowCount), `BindDataToPhuLucSpread` và
`LoadPhuLucSpread` ném lại, `UpdatePeriodByVerSion` bắt và chỉ ghi log, nên lệnh ẩn lại 0x408 không chạy. Kết quả: danh sách hiện,
một dòng 02-1 **đã tích và khóa**, không có dòng KHBS; `chkChonPhuLucKeKhaiAll` hiện, tích, không bật (đúng như run 43551336755).
Khi bấm "Đồng ý": `btnDongY_Click` tính lại `DicSheet`, `OpenToKhai(axfpsPhuLuc, panelVisible, …)` thêm các dòng đã tích
(`GetPhuLucThemMoi`); sheet KHBS chỉ mở khi `LoaiToKhai` = B (bổ sung, KieuKHBS 3). Sau đó `cmdImportXML_Click` vẫn
`AddFullPLImportXML` cho B8.

Driver (`HtkkDeclarationCasePlans.VisibleAnnexListReviewed`: chỉ B8 KieuKy 12; mọi menu khác vẫn coi danh sách hiện của bố cục ẩn
là không khớp): `SelectReviewedVisibleAnnexList` đọc mọi dòng (nhãn TextTrue, tích, khóa) trước khi làm gì, phân loại bằng
`ClassifyVisibleAnnexList` (biên dịch, thử bằng mono): dòng không phải checkbox hoặc nhãn lạ, dòng KHBS đã tích, phụ lục của ca
thiếu/trùng, phụ lục của ca chưa tích mà khóa → dừng trước mọi thao tác. Chỉ dòng phụ lục của ca chưa tích và không khóa nhận một
phím cách gốc (một lượt, không thử lại); dòng KHBS không bao giờ được tích; ô khóa không bao giờ bị ép. Đọc lại mọi dòng
(`VisibleAnnexListExact`: cùng số dòng, phụ lục của ca tích, KHBS không tích). Lệch → stage kết thúc
`declaration-period-annex-list-not-matched` (trước khi bấm "Đồng ý"). Chẩn đoán số nguyên, không giá trị/chữ:
`declarationAnnexListMask` (1 danh sách hiện trên bố cục ẩn; 2 xử lý khớp; 4 dòng lạ; 8 KHBS đã tích; 16 có dòng KHBS; 32 phụ
lục thiếu/trùng; 64 phụ lục chưa tích mà khóa; 128 hơn 16 dòng; 256 đọc lại lệch; 512/1024 ô chọn tất cả tích/bật; 2048 không
thao tác được), `declarationAnnexListRows`, `declarationAnnexListTickedBefore/LockedBefore/TickedAfter` (bit theo dòng),
`declarationAnnexListActions`. Không nới kiểm tra nào: kiểm kỳ, sheet sau khi nhập, ô, lá XML và so toàn cây giữ nguyên.

Ca non-gating `02QTT-dependants-Y2026` và `02QTT-refund-transfer-Y2026` (htkk_web `tncn02qtt-dependants-y2026`,
`tncn02qtt-refund-transfer-y2026`, oracle 5.8.2): cùng kế hoạch biên dịch với ca năm 2025 trừ kỳ (2026, 01/2026–12/2026). Theo đọc
tĩnh danh sách đã đúng (02-1 tích, khóa) nên dự kiến 0 thao tác, `declarationAnnexListRows` 1, `declarationAnnexListMask` 515
(1|2|512: không có dòng KHBS; ô chọn tất cả tích, không bật). Hai ca năm 2025 giữ nguyên (danh sách ẩn, quan sát như trước).

**Run 43642303269 (dependants) / 43642305532 (refund), 14/11/2026: HTKK từ chối kỳ (0471).** Xử lý danh sách phụ lục đúng như dự
kiến (`declarationAnnexListRows` 1, 02-1 tích và khóa trước/sau, 0 thao tác), rồi "Đồng ý" ra stage
`declaration-period-original-message-rejected`, `declarationPeriodRejectedMessageId` 471 = Message.xml 0471 "Đến tháng không được
lớn hơn tháng hiện tại". Đọc tĩnh (HTKK.exe 5.8.2 331ed84a…, 5.8.1 411141d2…; IL chuẩn hóa của `CheckTuThangDenThang` giống nhau,
token 0x60004dc / 0x60004da): `btnDongY_Click` → `CheckPeriod` → `CheckTuNgayDenNgay` rồi `CheckTuThangDenThang`. Hàm này chạy khi
`pnTuThang` và `pnDenThang` hiện, `chkTuQuyDenQuy` không tích, menu khác 99/H6/Q4 (B8/B9 KieuKy 12 thỏa): `tu =
ConvertToDateTime("01/"+mskTuThang)`, `den = ConvertToDateTime("01/"+mskDenThang)` (sai → 0018; tu > den → 0097; các kiểm 0335/0336
khoảng tháng, năm), rồi `tu > DateTime.Today` → 0470, `den > DateTime.Today` → 0471 (trừ menu 28/G5/G7). Với năm 2026 `den` =
01/12/2026, nên HTKK từ chối đến hết 30/11/2026 và nhận từ **01/12/2026** (Today = 01/12/2026 00:00, `>` là so sánh nghiêm ngặt).
Runner Windows chạy giờ UTC, nên mốc là ngày UTC.

Bảo vệ theo ngày: trường registry tùy chọn `notBefore` (YYYY-MM-DD, chỉ ca non-gating; `htkk_native_cases.not_before` /
`deferred_until`). Hai ca Y2026 có `notBefore` "2026-12-01". Trước ngày đó `dispatch-native-cases.py` không dispatch và **không
đặt status** cho ca (log: `Native case <id> deferred until 2026-12-01 (HTKK refuses its period before that day); not dispatched, no
status.`), không bao giờ báo là thành công; ca vẫn được sinh và công bố đầu vào như mọi ca (producer web cố định ngày lập 01/12/2026,
`htkk_declaration_web_cases` kiểm `ngayLapTKhai` 2026-12-01). Ca non-gating nên cohort phát hành không chờ ca hoãn. htkk_web
`check:native-contract` so `notBefore` của producer với registry builder (lệch → FAIL `NOT_BEFORE_MISMATCH`, trước ngày in
`DEFERRED`). Web nay cũng từ chối như HTKK (0470/0471 khi mở kỳ và khi kết xuất). Giữ nguyên xử lý danh sách phụ lục của driver.


I9 (01/NTNN TT80, non-gating) dùng ca thiết kế `01NTNN-two-contractors-M09-2026`: hai nhà thầu "GIẢ LẬP" không MST, ngành
01/02 của `DM_NNKD_NTNN.xml`, ngày thanh toán trong tháng 09/2026 (checkTKChinh E_27), ngày hợp đồng trước ngày chạy (E_36).
KieuKy 18 = `SetLayoutToKhaiThangLanPhatSinh` (tích sẵn `chkTkhaiThang`), driver đi nhánh tháng chung (`mskMonth` "09").

**Đổi kỳ I9 (HTKK 5.8.2).** HTKK 5.8.2 đặt Menu.xml `EndDate` 30/09/2026 cho I9 và đưa I9 vào
`GeneralFunctions.CheckToKhaiHetHieuLuc`: tháng sau 09/2026 và lần phát sinh sau 30/09/2026 bị từ chối ở hộp kỳ
(`HTKK-5.8.2-IMPACT.md`). Ba ca I9 chuyển sang kỳ còn hiệu lực trên cả 5.8.1 và 5.8.2, giữ nguyên nội dung (dòng, số tiền,
tổng): `01NTNN-two-contractors-M10-2026` → `01NTNN-two-contractors-M09-2026` (tháng 09/2026, 01/09–30/09/2026),
`01NTNN-occurrence-D20-10-2026` → `01NTNN-occurrence-D20-09-2026` (ngày 20/09/2026), ca thiết kế `01NTNN-zero-M10-2026` →
`01NTNN-zero-M09-2026`. Kết quả release 238/249 bên dưới là bằng chứng lịch sử của các tên cũ (kỳ 10/2026); ca mới cần chạy lại.
Oracle độc lập `NTNN_ROWS`/`ntnn_expected` trong `htkk_declaration_web_cases.py` tính lại bằng Decimal từng dòng theo công thức XLS
dòng 55 (ct9 = ROUND(ct7·ct8/100), ct13 = MAX(0, ROUND(ct10·ct11/100) − ct12), ct14 = ct9 + ct13; làm tròn nửa xa 0) và các
tổng `tong_ct5…ct14`: A 50tr/50tr/100tr, B 15tr/8tr/23tr, tổng [14] 123.000.000. Dòng `ThueNTNN` mang thuộc tính `ID` (chữ hoa,
theo `01_NTNN_TT80_xml_251.xml`/XSD), nên `leaves()` nhận cả `id` và `ID` với giá trị `ID_n`; so cây vẫn so thuộc tính chính xác.
Câu hỏi mở: tỷ lệ ct8/ct11 (control 16, DefaultValue `0,00`) web ghi `5.00` như 03/TNDN `ct05` của release 214.

Y8 (01/NTNN, NCCNN TT89, non-gating) dùng ca thiết kế `01NTNN-NCCNN-two-parts-M10-2026` (ca native import cùng tên đã bỏ sau release 242, xem dưới): tích M8 `nopThayNCCNN`
(`Ntnn01TT89Nckt309.ButtonClick_0` giữ M6 = false), bảng `ThueNTNN` khóa (`LockUnlock`) và chỉ có dòng mẫu mặc định;
một nhà cung cấp nước ngoài (200tr: GTGT 10tr, TNDN 10tr, [14] 20tr) và một cá nhân không cư trú (100tr: GTGT 5tr,
TNCN 2tr, [14] 7tr). Oracle `NTNN_ROWS` theo từng bảng (đường dẫn dòng, cha của dòng tổng, tiền tố `tong_`/`mucI_tong_`/
`mucII_tong_`). Mẫu `_xml_` của Y8 có `HSoKhaiThue id="ID1"` (không gạch dưới) nên `leaves()` nhận `ID_?n`.
Câu hỏi mở: HTKK kết xuất lại dòng mẫu của bảng bị khóa thế nào (web giữ một dòng mặc định).

Release 238 (web cdf10bbb, builder 66e98b8): I9 `01NTNN-two-contractors-M10-2026` **khớp toàn bộ** (run 42348087003,
70 lá). Y8 `01NTNN-NCCNN-two-parts-M10-2026` thất bại (run 42348089716): nhập XML thành công, `declarationCellMismatchMask`
255 (8/9 ô kiểm bằng 0, chỉ BR62 = 0 khớp), không kết xuất lại. Nguyên nhân trong nguồn HTKK 5.8.1: `cmdImportXML_Click`
(0x60003a9) → `frmToKhai_ReLoad` → `LoadToKhai` → `fpSpDisplayTemplate` → `ProcessSheet` (0x60001a2) nạp dữ liệu rồi gọi
`AutoBindData` → `Ntnn01TT89Nckt309.AutoBindData_0` → `LockUnlock`, và `LockUnlock` truyền `deleteData = true` cho
`GeneralFunctions.LockUnLockColsInTable` (0x6002676) ở cả ba bảng: mọi dòng, cột C…BH, bị đặt lại `DefaultValue`, bảng khóa
hay mở. Đường nhập XML vì vậy không giữ được bảng kê Y8; ô kiểm và so cây giữ nguyên (không nới). Muốn có bằng chứng
native cho Y8 cần chế độ nhập tay trên lưới gốc sau khi tích M6/M8 (`original-entry-export`): xem mục dưới.

### Chế độ ca native `original-entry-export` (Y8, `01NTNN-NCCNN-entry-M10-2026`, non-gating)

Cùng driver/GUI mode `declaration-web-import-inspect`, cùng menu/kỳ/pin/kiểm XML/so cây, cùng input web (dữ liệu của ca thiết kế
`01NTNN-NCCNN-two-parts-M10-2026`; trước release 242 trùng byte với ca import cùng tên, `SAME_INPUT`, nay đã bỏ) nhưng **không** bấm "Nhập từ XML":
adapter `01-ntnn-nccnn-tt89-3.0.9-entry` (mode `original-entry-export` trong `TRUSTED_ADAPTERS` và
`htkk-descriptor-native-cases.json`) làm `HtkkDeclarationCasePlans.Entry(caseId)` khác null, và
`HtkkDeclarationOriginalEntry.cs` gõ kế hoạch cố định vào lưới gốc. Web XML vẫn là bản tham chiếu của so toàn cây.

1. `entry-ready`: pin 14 thân phương thức HTKK đã nạp (token metadata qua `Module.ResolveMethod`, số byte và SHA-256 của
   `GetILAsByteArray()`; hash raw-body tương ứng ghi trong comment để đối chiếu `htkk_web/data/htkk-descriptor-declarations.json`)
   và `InterfaceIni/DM_NNKD_NTNN.xml` (SHA-256). Lệch → `declaration-entry-not-matched`, mã 1/2, `declarationEntryMethodPinMask`.
2. `entry-choice`, **trước mọi giá trị**: ô M8 phải là `CheckBoxCellType` mở, chưa tích; `SetActiveCell(7,12)` + phím SPACE →
   `FpSpread.ButtonClicked` → `frmWinToKhai.winFpSpread_ButtonClicked` → `WinDoWorkEvent.ButtonClick` → `ButtonClick_0` (M6 := !M8,
   `LockUnlock`). Kiểm M8 = true, M6 = false và mask khóa theo bảng (bit t = mọi ô `getCols` của bảng t khóa, bit 4+t = lẫn):
   kỳ vọng 1 (chỉ `ThueNTNN` khóa). Ô (9,2) mở `Bang_Ke_01NTNN_TT89.xls` không bao giờ được chạm.
3. `entry-rows`: mỗi bảng đã có sẵn một dòng (`RowsValues`), kế hoạch cần đúng một dòng/bảng nên **không cần F5**; đường F5
   thật (`ProcessCmdKey`, `pnF5` hiện, tối đa 4 lần, mỗi lượt UI một lần) vẫn có cho kế hoạch cần thêm dòng. Kiểm dòng đầu
   60/78/86 sau bước này.
4. `entry-values`: 21 giá trị, mỗi lượt timer một giá trị, theo thứ tự kế hoạch (C, L, S, W, Y, AE, AJ, AN, AZ, BD của dòng 78
   rồi 86, rồi ngày ký AY98 nếu ô mở): `BeginCellEdit(..., showActiveCell)` → `^a` → giá trị → `{TAB}` qua `SendKeys` như
   `01GTGT-sale10-manual`; số và ngày (mask `00/00/0000`, gõ `ddMMyyyy`) như D1; văn bản ASCII qua `SendKeys`, văn bản có dấu
   ("GIẢ LẬP") qua `SendInput` `KEYEVENTF_UNICODE` (bàn phím thật tới editor đang focus, không `WM_SETTEXT`). Mỗi bước kiểm
   foreground/focus/ô active/không có `frmMessage`, đọc lại ô (văn bản, Decimal, ngày). Không bao giờ gán `Value`/`Text`.
5. Ngành nghề (control 87, `WinInsertCombox` từ `DMNnkdNtnn`, Items theo thứ tự tệp): đọc (chỉ đọc) danh sách của `FpCombo`,
   yêu cầu mục ở chỉ số kế hoạch (01 → 0, 05 → 4) đúng tên và không mục nào trước đó cùng chữ đầu; gõ chữ đầu ("D"/"H") để
   AutoSearch gốc chọn; nếu chọn không đổi thì dự phòng bàn phím ENTER (FpCombo.OnKeyDown mở danh sách) + DOWN từng mục,
   dừng ngay khi một phím không tiến/rời ô; `{TAB}` xác nhận; rồi đọc tên L và mã BX (do `winFpSpread_CellChange` ghi).
   Không gán `SelectedIndex`. Nếu cả hai đường bàn phím không chọn được, ca thất bại (mã 15, mask combo), không giả lập.
6. `entry-inspect`: đọc ô HTKK tính (AV/BN/BR 78 và 86, Y/AV/BN/BR 80 và 88, BR62 = 0) so oracle Decimal `NTNN_ROWS`,
   mask khóa cuối = 1, người ký AY96 = hồ sơ; rồi `Kết xuất` gốc chung → XSD pin → so cây → stage thành công
   `declaration-original-entry-exported` (ca import giữ `declaration-web-import-inspected`). Bản xuất gốc được lưu private như
   các ca khác (`inputMode` = `original-entry-export`, `originalImportSucceeded` = false trong provenance) để thành fixture.

Trường chẩn đoán (không giá trị ô): cờ `declarationEntryMethodPinsMatched`, `…CatalogueMatched`, `…ChoiceMatched`,
`…LocksMatched`, `…RowsMatched`, `…ValuesMatched`, `…SignerMatched`, `…SigningDateLocked`, `…SheetMatched`; số
`declarationEntryPlannedCount`/`ActionCount` (bước hỏng = ActionCount), `FailureCode` (1 pin phương thức, 2 pin danh mục, 3 ô
chọn, 4 chọn không ăn, 5 mẫu khóa, 6 metadata bảng, 7 dòng/F5, 8 ô khóa, 9 kiểu ô, 10 foreground/focus, 11 editor, 12 chữ
không tới editor, 13 đọc lại, 14 danh sách combo, 15 chọn combo, 16 mã combo, 17 thông báo gốc, 18 mất ô/editor khi chọn combo,
20 ô tính/khóa cuối), `MethodPinMask`, `LockBefore/After/FinalMask`, `RowsBefore/After` (4 bit/bảng), `RowInsertCount`,
`MismatchMask`/`LockedMask`/`CellTypeMismatchMask`/`DateTextMask` (bit = chỉ số bước), `Combo1Mask`/`Combo2Mask` (1 FpCombo, 2
tên ở chỉ số, 4 chữ đầu duy nhất, 8 rỗng ban đầu, 16 AutoSearch đổi, 32 đúng sau AutoSearch, 64 dùng ENTER, 128 danh sách mở,
256 đúng sau DOWN, 512 tên đã ghi, 1024 mã CellChange). Cùng `declarationCellMismatchMask`, mask cây và chẩn đoán 0016 sẵn có.

Câu hỏi lần chạy Windows đầu sẽ trả lời: ButtonClicked đọc M8 sau khi đổi (mask khóa sau); AutoSearch mặc định của
`ComboBoxCellType` (bit 16/32) hay phải dùng ENTER/DOWN; `SendInput` Unicode vào editor chung của FarPoint (mã 12); ô ngày của
dòng bảng là mask (`DateTextMask`); AY98 (công thức `TRIM(Header!V42)`) mở cho gõ hay khóa (`SigningDateLocked`, khi đó ngày ký
xuất ra có thể lệch → mask cây 2); HTKK kết xuất dòng mẫu của bảng khóa và `ct2` rỗng thế nào (mask cây 8). Ca import
`01NTNN-NCCNN-two-parts-M10-2026` ban đầu được giữ, non-gating.

**Release 242** (web 192d4c03, builder d1d87637, run 42359742133): `01NTNN-NCCNN-entry-M10-2026` **khớp toàn bộ** ngay lần
chạy đầu: 103 lá, mask cây 0, 15/15 ô kiểm và 9/9 lá XML khớp; pin phương thức/danh mục khớp; khóa trước/sau/cuối 7/1/1;
`RowsBefore/After` 273 (một dòng/bảng, không F5); 21/21 giá trị; `Combo1Mask` = `Combo2Mask` = 1599 (AutoSearch bằng chữ đầu
chọn đúng ngay, không dùng ENTER/DOWN; mã BX do CellChange ghi); `SigningDateLocked` false (AY98 gõ được); `DateTextMask` 0.
Bản xuất gốc: nhánh `declaration-web-native-ntnn01-nccnn-entry-m10-2026-output` 7a01607c (htkk_web ghim làm fixture
`ntnn01-nccnn-entry-m10-2026-release242`; Y8 được bật). Ca import `01NTNN-NCCNN-two-parts-M10-2026` (thất bại như dự kiến ở
release 242) **bị bỏ** khỏi registry, kế hoạch biên dịch, allowlist privacy và producer web: HTKK 5.8.1 đặt lại bảng kê Y8
khi nhập XML nên ca đó không thể khớp, ca nhập tay thay thế. Ca thiết kế cùng tên vẫn là nguồn dữ liệu (design-only).

J1 (03/NTNN 3.0.8, non-gating) dùng `03NTNN-no-rate-M10-2026`: `Ntnn03TT80Nckt308.FinishImportXML` (0x6001937) ghi
`BU := GeneralFunctions.getThuSuatByMa(CR, "DC_97")` cho mọi dòng nhập; cột ẩn CR (`pathTLTNDN`) không có trong mẫu
`_xml_`/XSD và không có lệnh ghi (htkk_web quét IL `ntnn03-cr-no-writer`), nên tỷ lệ [9] luôn bị xóa khi nhập XML. Ca
dùng tỷ lệ 0 và miễn giảm 0 ở cả hai dòng để phép ghi lại là no-op: oracle Decimal `NTNN_ROWS` (công thức `03`: ct11 =
IF(ct8·ct9/100 − ct10 < 0, 0, ROUND(ct8·ct9/100 − ct10))) cho ct11 = 0, `tongct6`/`tongct8` = 1.100.000.000, `tongct10`/
`tongct11` = 0. Ngày thanh toán (7) để trống (IL đưa nguyên văn ô BE cho `ValidateFullDate(…, "ddMMyyyy")`).
Release 240 (web fbd22dad, builder 9d14366d, run 42353849411): nhập XML, 6 ô kiểm và 4 lá XML khớp; so cây khác đúng 2 lá
(thứ tự 46, 59): `ct9` HTKK ghi `0`, web khi đó ghi `0.00`. Nguồn: `GeneralFunctions.GetValueExportXML` (0x6002617) thay mọi
giá trị Controltype 16 có `Convert.ToDouble` = 0 bằng `"0"` trước khi định dạng (áp dụng cho cả số 0 nhập tay). Web
`work/j1-fix` ghi `0`; oracle (`_EMPTY_ROW` của Y8 và dòng J1) theo đó. Cần chạy lại ca ở release sau.
Release 241 (web 349cd65b, builder 8a1b4820, run 42356589757): **khớp toàn bộ** (61 lá, mismatch mask 0; bản
native trùng byte với release 240, chỉ input web đổi `ct9` thành `0`). htkk_web bật J1 (fixture `ntnn03-no-rate-m10-2026-release241`).

D6/Y1 (04/NTNN quyết toán, non-gating, nhập XML) dùng `04NTNN-TT80-one-subcontractor-2026` / `04NTNN-TT89-one-subcontractor-2026`.
Kỳ **KieuKy 22**: `frmHTKKPeriod.SetLayoutToKhaiTuNgayDenNgay` (0x60004ae) chỉ hiện `mskTuNgay`/`mskDenNgay` (không ô năm,
không ô tích tháng/quý) và danh sách phụ lục. Plan `periodKind` = `range`: driver gõ hai ngày qua `SetDeclarationText`
(Leave gốc chuẩn hóa), **không** đụng `mskYear` (ẩn), kiểm hai ô đang hiện bằng đúng ngày của plan, rồi tích "02-2/NTNN"
(menu không thuộc `AddFullPLImportXML`). Định danh sau Đồng ý: `GetPeriodInfo` (0x60004e2, nhánh 80/82/C9/D6/X9/Y1) cho
`KieuKy` `D_D`, `Nam` = năm của đến ngày, `TuNgay`/`DenNgay` = nguyên văn hai ô — `DeclarationIdentity` kiểm cả bốn.
`xmlExportTTinChung` (0x6000049) ghi `kieuKy` `Y`, `kyKKhai` 2026 và hai ngày (manifest kỳ `('Y', '2026', từ, đến)`).
Hai class không có `FinishImportXML`; `AutoBindData_0` chỉ ghi trường hợp quyết toán 07; `Refresh_1` đặt AB32/AB33 =
BD32/BD33 (tổng phụ lục, bằng giá trị web). Oracle Decimal độc lập `NTNN04`/`ntnn04_expected` (`htkk_declaration_web_cases.py`)
tính lại từ đầu vào (kê khai [3] dòng 1/2/3/5, quyết toán [4] dòng 3/5/6, dòng phụ lục ct9/ct10) theo công thức XLS sheet 01
dòng 32–39: [4] dòng 1/2 = tổng phụ lục, dòng 4 = IF(dòng 2 − dòng 3 > 0, …, 0), [5] = [4] − [3] (có thể âm), dòng 7 =
IF(r5 − r6 < 0, 0, r5 − r6), dòng 8 = IF(r6 − r5 > 0, r6 − r5, 0); kiểm mọi lá `Nhóm/lá` dưới `CTieuTKhaiChinh`, dòng phụ lục
và `tong_ct9`/`tong_ct10`.

| Ca | [1] GT HĐ QT | [2] DT QT | [3] DT NTP | [4] DT tính thuế QT / chênh lệch | [5] chênh lệch thuế | [7] còn phải nộp |
|---|---|---|---|---|---|---|
| D6 | 2.500.000.000 | 2.400.000.000 | 400.000.000 | 2.000.000.000 / −400.000.000 | 4.000.000 | 4.000.000 |
| Y1 | 2.000.000.000 | 1.800.000.000 | 300.000.000 | 1.500.000.000 / −300.000.000 | 3.000.000 | 3.000.000 |

Kiểm sheet sau nhập: AB32/AB33/AJ32/T35/AB35/AJ35/AJ36/AB38/AB39 và tổng phụ lục (một dòng, không chèn: D6 `01-2!BD26/BS26`,
Y1 `01-2!BI51/BX51`). Y1 không có ca 0: Header B42 (`IF(01!AJ36=0,0,1)`, cờ Y) chặn kết xuất khi [5] = 0
(`NO_ZERO_CASE`). Câu hỏi mở cho lần chạy Windows đầu: (1) nhập XML có nhận `kieuKy` `Y` + hai ngày cho kỳ `D_D` (0437)?
(2) sheet phụ lục trong lưới gốc tên `01-2` hay "02-2/NTNN" (driver nhận cả hai)? (3) D6 `checkPL4_1` từ chối gì khi kết xuất
(ngày trước hôm nay, mã tỉnh 101)? (4) Y1: mã CR của 02-2 có là SelectedValue của AG khi nhập XML (CR49 trong XLS là công
thức khóa trùng)?

Release 244 (web ff456d23, builder 9c4260b): D6 `04NTNN-TT80-one-subcontractor-2026` (run 42373360682, 75 lá) và X9
`02NTNN-TT89-two-annexes-2026` (run 42373365304, 108 lá) **khớp toàn bộ**, bản xuất gốc lưu ở nhánh
`declaration-web-native-ntnn04-tt80-one-subcontractor-2026-output` 94c0b4dc / `declaration-web-native-ntnn02-tt89-two-annexes-2026-output`
b77fc69f; htkk_web ghim và bật D6, X9. Câu hỏi (1)–(3) đã có lời đáp: HTKK nhận kỳ, sheet và dòng phụ lục.

Y1 `04NTNN-TT89-one-subcontractor-2026` (run 42373362877): nhập, kết xuất, 11 ô kiểm và 13 lá XML khớp; so cây
`declarationTreeMismatchMask` 16 (chỉ PLuc), 75 lá so (= 79 lá của web trừ 4 lá `TTinDVu`, không phải 4 lá lệch; không có bit 32
nên cấu trúc trùng, thứ tự lá trùng với input web). Lưu trữ bị từ chối `XML_PRIVACY` lá 71 = `PL02_2_NTNN/BKCacNTPhu/
CTietBKCacNTPhu/ct6_ma` (web ghi `01`), dạng `text-other`. Trả lời câu hỏi (4) từ nguồn (snapshot `afc42204`):

- `InterfaceTemplates/xml/04_1_NTNN_TT89_309.xml` (sha256 a585052e…fa48): `ct6_ten` = AG (control 87, `SelectedValue="CR"`),
  **`ct6_ma` = CR** (control 0), `pathCheckTrung` = CS; dòng dữ liệu 49.
- `InterfaceTemplates/excel/04_NTNN_TT89_309.xls` (sha256 3326d1ab…ca61) sheet `01-2`: CR49 khóa, có công thức khóa trùng
  `TRIM(E49)&TRIM(R49)&TRIM(AG49)&TRIM(AM49)&TRIM(AR49)&TRIM(AW49)` — chép từ 02-2 của X9 (`02_2_NTNN_TT89_309.xml`: ở đó
  CR là `pathCheckTrung`, `ct6_ma` là CQ; X9 khớp). Ở Y1 cột mã và cột khóa trùng lệch một cột, nên công thức nằm trong cột mã.
- `WinSpreadProcess.fpSpBindDataCell` (HTKK.exe 0x60001a8, IL sha256 f791ac662986fecf18a27a3c5ccc54a0a65bec1cf6a2ce1167d9e53fa35e5e49),
  nhánh control không đặc biệt: chỉ gọi `ResetFormula` khi ô **không khóa** và giá trị khác rỗng; ô khóa chỉ được `set_Text`. CR49
  khóa nên công thức còn nguyên sau nhập XML và được tính lại khi `ProcessSheet` (0x60001a2, IL sha256 dba83252…5035e) bật lại
  `AutoCalculation` của sheet. HTKK.exe sha256 411141d2e728a45f4a35a876afb169d0ac2450de2499e8a1f43ac29ab6401938.
- `WinDoWorkEvent.ExportDataTableToTableNode` (HTKK.exe 0x6000050, IL sha256 de6af1d32db04b6a542259b23ea70b4f4d2391a78e70fad3847472ccc24659e8)
  đọc lá bảng từ `Cells[DataLocationTemplateRowStart + i - 1, cột].Value` của lưới rồi `GeneralFunctions.GetValueExportXML`, nên
  `ct6_ma` = kết quả công thức CR49 (chuỗi ghép tên nhà thầu, ngành nghề, số và ngày hợp đồng), không phải mã `01`.

Đó là văn bản tự do theo thiết kế, quy tắc privacy từ chối đúng. Header B32/B34/B37/B38 bắt buộc E, R, AR, AW (B36 đọc CR49 nên
không bao giờ rỗng), vậy mọi input hợp lý đều cho chuỗi có chữ. Chỉ một input dị thường (tên E/R và số hợp đồng toàn chữ số,
ngành nghề trống) mới có thể cho chuỗi toàn số qua được quy tắc, và điều đó tùy cách FarPoint trả AW49 — không chứng minh được,
nên không dùng. Không nới quy tắc, không đổi kỳ vọng của ca, web không đổi (vẫn ghi mã ngành nghề).
Chưa chứng minh được từ nguồn: chuỗi chính xác FarPoint tính cho `TRIM(AG49)` (ô combo control 87, `EditorValue` mặc định) và
`TRIM(AW49)` (ô `MaskCellType` "00/00/0000", `InsertDateCell` 0x60001af đặt Text `dd/MM/yyyy`). Chẩn đoán mới, không chứa giá trị:
`value_shape` trả `allowed-text-concat-date` / `allowed-text-concat` khi giá trị bị từ chối ghép hoàn toàn từ văn bản cho phép của
ca và dãy số (có / không có mảnh ngày `dd/MM/yyyy` hoặc `yyyy-MM-dd`); vẫn từ chối, không lưu. Lần chạy Windows sau của Y1 (không
đổi input) phải cho cùng mask 16, cùng lá 71, dạng `allowed-text-concat-date` (ngày dạng `dd/MM/yyyy`) hoặc `allowed-text-concat`
(ngày thành dãy số hay combo trả chỉ số); dạng `text-other` nghĩa là giả thuyết sai.

#### Y1, chuỗi CR49 (release 246 và quyết định ghi đúng chuỗi HTKK)

Release 246 (run 42380879950, builder 0545e50, web 2d83a6eb): như release 244 (nhập/kết xuất, 11 ô kiểm, 13 lá XML, mask 16,
lá 71 = `ct6_ma`), dạng `allowed-text-concat`: giá trị tách hết thành văn bản cho phép của ca và dãy số, **không** có mảnh
`dd/MM/yyyy`. PM quyết định: web ghi `ct6_ma` đúng chuỗi HTKK. Từng phần của `TRIM(E49)&TRIM(R49)&TRIM(AG49)&TRIM(AM49)&TRIM(AR49)&TRIM(AW49)`
theo nguồn (snapshot `afc42204`, đọc IL như dữ liệu; HTKK.exe 411141d2…1938, FarPoint.Win.dll fae1320c…ef4d2a,
FarPoint.Win.Spread.dll 2e7a0d4f…4c50, FarPoint.CalcEngine.dll 19183e5a…0d5a, TAX.HTKK.Utilities.dll ccc35605…17ec):

- **E, R, AR** (control 0, ô nhập không khóa): `fpSpBindDataCell` 0x60001a8 (IL f791ac66…5e49) nhánh mặc định: `Trim` giá trị XML
  rồi `set_Text`; văn bản giữ nguyên (D6/X9 xuất lại cùng các cột đó khớp). Độ tin cậy cao.
- **AG** (control 87): `fpSpFormatTableCell` 0x60001ab (IL 937b945f…6c20) → `WinInsertCombox` 0x60001be (IL 3c4f6dae…074f) tạo
  `ComboBoxCellType` (MaxLength 1000, Items/ItemData, Editable) và **không** gọi `set_EditorValue` (không assembly HTKK nào gọi;
  `ComboBoxCellType..ctor` 0x6007145 IL 13c050cb…70ad không gán trường `q`) → EditorValue 0 = Item; `ComboBoxCellType.Parse`
  0x6007151 (IL bd312555…b4b2) trả nguyên văn bản khi `IsValid` (0x6007150: độ dài ≤ MaxLength). `GetValueFromSelectedCell`
  bảng 0x6000085 (IL 977739e9…0695) không có nhánh '87', nên tên `ct6_ten` nhập vào AG giữ nguyên (X9 release 244: `ct6_ten`
  của 02-2 khớp). Phần AG = chữ mục danh mục ("Dịch vụ, cho thuê máy móc thiết bị, bảo hiểm"). Độ tin cậy cao.
- **AM**: control template không có ô AM; XLS AM49 trống (BIFF blank) → "". Độ tin cậy cao.
- **AW** (control 14): `ReChangeValue` 0x600008f (IL 2d977d98…e27e) đổi `yyyy-MM-dd` của XML thành `dd/MM/yyyy`;
  `HTKKFormater.toDateDDMMYYYY` (Utilities 0x600040e, IL 1a5fe17c…461e) giữ `15/03/2026`; `InsertDateCell` 0x60001af (IL
  92fe05f4…7bc7f55) đặt `MaskCellType` mặt nạ "00/00/0000", MaskChar '.', rồi `set_Text`. `Cell.set_Text` 0x600009c (IL
  40ab4966…f927) gọi `Formatter.Parse` rồi `SetValue`; `EditBaseCellType.Parse` 0x6006e77 (IL e2269139…dcf) →
  `MaskFormatter.FromFormattedString` 0x60000ff (IL 231379ad…0579; formatter kiểu 1 do `MaskCellType..ctor` 0x6006ffd IL
  d4ed3285…26ea tạo) → phần tử `h` (dựng bởi `r.a` 0x6000fbd IL 1d8212fa…2e04 với mã ký tự `r.b` 0x6000fc0 IL 86a6fa7a…4d78:
  '0' → 19, '/' → 0) → `h.a` 0x6000ec3 (IL 82f3aef2…e2ea) → `h.f` 0x6000edb (IL 42bdb017…f382): chỉ giữ ký tự ở vị trí có mã ≥ 6
  (chỗ giữ chỗ của mặt nạ), `TrimEnd(' ')`. Giá trị ô AW = **"15032026"** (ddMMyyyy, chuỗi). Khớp dạng release 246 (dãy số, không
  mảnh ngày). Độ tin cậy trung bình–cao (chuỗi IL đầy đủ; chưa có bản xuất gốc lưu được).
- **TRIM, &**: `TrimFunctionInfo.Evaluate` 0x60008da (IL ec9d65b6…f85f: `String.Trim`, mỗi dãy khoảng trắng giữ ký tự đầu),
  `ConcatenateOperatorInfo.Evaluate` 0x6000124 (IL fdd637e8…c30e: `ToString` hai vế).

Chuỗi kỳ vọng của ca (oracle `check_key` trong `htkk_declaration_web_cases.py`, tính từ input tổng hợp của ca):
`NHA THAU PHU VIET NAM A - GIẢ LẬP` + `NHA THAU NUOC NGOAI B - GIẢ LẬP` + `Dịch vụ, cho thuê máy móc thiết bị, bảo hiểm` + "" +
`HD-GL-041` + `15032026`. Web (htkk_web `work/ntnn-y1`, plugin `check-key-code-cell`) ghi đúng chuỗi đó vào `ct6_ma`.

**Cho phép lưu theo lá, theo ca (không nới quy tắc chung)**: `_texts` chấp nhận ở đúng một đường dẫn
`HSoThueDTu/HSoKhaiThue/PLuc/PL02_2_NTNN/BKCacNTPhu/CTietBKCacNTPhu/ct6_ma` của đúng ca `04NTNN-TT89-one-subcontractor-2026` đúng
một giá trị: `check_key(case)` mà oracle tính lại từ input của ca (CHECK_KEYS). Mọi giá trị khác ở lá đó, và chuỗi đó ở lá khác
hay ca khác, vẫn qua quy tắc privacy như cũ. An toàn vì: mọi phần của chuỗi là dữ liệu tổng hợp đã có trong danh sách văn bản cho
phép của ca (tên nhà thầu giả lập, mục danh mục nguồn, số hợp đồng giả lập) cộng ngày hợp đồng giả lập; giá trị so khớp chính xác,
không phải mẫu. Oracle `_ntnn_qt` cũng kiểm `ct6_ma` của dòng phụ lục bằng `check_key` (VALUE) cho cả input web lẫn bản xuất gốc.
Ca vẫn non-gating.

**Chẩn đoán khi giá trị khác**: ngoài `valueShape`, trạng thái từ chối có `concatLayout` — bố cục mảnh không chứa giá trị: chữ cột
của phần có tên (E, R, AG, AR), `a<chỉ số>` cho văn bản cho phép khác (chỉ số trong danh sách văn bản đã sắp xếp), `dmy`/`iso`
(`=AW` nếu bằng ngày của ca), `n<độ dài>` cho dãy số, kèm `=ddMMyyyy|yyyyMMdd|MMddyyyy|ddMMyy|oadate|code|index` nếu bằng một
cách mã hóa ngày AW / mã AG của chính ca. Ngữ pháp cố định (regex `LAYOUT`), `publish-htkk-declaration-native-output.safe_context`
bỏ mọi thứ ngoài ngữ pháp.

Lần chạy Windows sau của Y1 (input web mới, `ct6_ma` = chuỗi trên): nếu giả thuyết đúng → nhập/kết xuất, 11 ô kiểm, 13 lá XML
khớp, so cây **mask 0**, lưu bản xuất gốc (published), `allTaxValuesMatched` true. Nếu sai → từ chối `XML_PRIVACY` lá 71
section 16 với `concatLayout`, ví dụ `E.R.AG.AR.n5=oadate` (AW là số serial), `E.R.AG.AR.dmy=AW` (giữ dấu "/"),
`E.R.AG.n1=index.AR.n8=ddMMyyyy` (combo trả chỉ số) — đủ để chọn ứng viên mà không lộ giá trị. Y1 vẫn ẩn trên web tới khi khớp
toàn bộ.

X9 (02/NTNN quyết toán TT89, non-gating, nhập XML) dùng `02NTNN-TT89-two-annexes-2026`: cùng kỳ KieuKy 22 (`range`); hộp kỳ
tích "02-1/NTNN" và "02-2/NTNN" (Sheet ID Menu.xml `01-1`/`01-2` = sheet workbook cùng tên). `Ntnn02TT89Nckt309` không có
`FinishImportXML`; `AutoBindData_0` (0x600191a) ghi trường hợp quyết toán vào BK8/BL8; `Refresh_1/2` gọi
`tinhGiaTriHDCt4_tk`/`tinhDoanhThuChuaThueCt4_tk` chép BO34/BO35 (= tổng [8]/[9] của 02-1 + tổng [9]/[10] của 02-2) vào AF34/AF35,
bằng giá trị web. Nước cư trú (control 56, 02-1 J → CW `ct3_ma`): `GetDMQuocGia` (`Catalogue_Quoc_Gia_full.xml`), nhập XML
ghi thẳng CW. Oracle Decimal `NTNN02`/`ntnn02_expected` (gộp với 04/NTNN trong `ntnn_qt_expected`/`_ntnn_qt`) tính lại sheet 01
dòng 34–49 (AF34/AF35 = tổng hai phụ lục, dòng 37 = IF(r35 − r36 > 0, …, 0), 38 = 39 + 40, AO = AF − W, 41 = 42 + 43, 44–46 =
IF(5 − 6 < 0, 0, 5 − 6), 47–49 = IF(5 − 6 ≥ 0, 0, |5 − 6|)): AF34 3.000.000.000, AF35 2.800.000.000, AF37 1.800.000.000, AF38
130.000.000, AO40 4.000.000, AF41 126.000.000, AF44 = AF46 4.000.000; dòng và tổng hai phụ lục. Không có ca 0: Header B55
(`IF(AND(01!AO39=0,01!AO40=0),0,1)`, cờ Y) chặn kết xuất khi cả hai chênh lệch thuế bằng 0. Câu hỏi mở: nhập XML giữ `ct3_ma`
và kết xuất lại `ct4` (MST nhà thầu nước ngoài, control 26 rỗng) là `xsi:nil` như web?

C9 (02/NTNN quyết toán TT80, non-gating, nhập XML) dùng `02NTNN-TT80-two-annexes-2026`: kỳ KieuKy 22 (`range`) 01/01/2026–30/09/2026
(Menu.xml `EndDate` 01/10/2026, `CheckToKhaiHetHieuLuc` như D6); hộp kỳ tích "02-1/NTNN" và "02-2/NTNN". `Ntnn02TT80Nckt251` không có
`FinishImportXML`; `AutoBindData_0` (0x600190b) ghi trường hợp quyết toán vào BK8/BL8. Khác X9: AF34/AF35 là **công thức XLS**
`=BK34`/`=BK35` (BK34 = 02-1 BG27 + 02-2 BD26, BK35 = 02-1 BY27 + 02-2 BS26); `CellChange_1/2`, `UpdateFormula_1/2`, `ClearData_1/2`,
`Refresh_1/2` chỉ đặt lại đúng công thức đó (như D6). Dòng 2 của tờ khai là `DThuChuaGomGTGT`; dòng 02-1 có `ct10` = số lượng lao
động (5), tổng `tong_ct10` 5. Control 100 (địa điểm, `dicTinhTPMoi` từ `Catalogue_Dia_Ban_Tinh_Moi.xml`): 02-1 AJ → CO `ct6_ma` 101
"Thành phố Hà Nội", 02-2 AM → CB `ct7_ma` 103 "Thành phố Hải Phòng" (kiểm ô CO25/CB24 sau nhập). `isValidDuLieuTK` (0x6001915) chạy
`checkPL2_1`/`checkPL2_2` trên phụ lục đang hiện, mọi lỗi tô hồng (chặn, 0016): dữ liệu ca đủ mọi ô bắt buộc, ngày trước hôm nay,
[8]/[9] (02-1) và [9]/[10] (02-2) khác 0, không trùng. Oracle `NTNN02` mở rộng (`_NTNN02_TT80`): cùng công thức dòng 34–49 như X9,
tên `DThuChuaGomGTGT`, 02-1 ba lá `ct8/ct9/ct10`: AF34 3.000.000.000, AF35 2.800.000.000, AF37 1.800.000.000, AF38 130.000.000, AO40
4.000.000, AF41 126.000.000, AF44 = AF46 4.000.000, AF47 0; 02-1 `tong_ct8` 2.000.000.000, `tong_ct9` 1.800.000.000, `tong_ct10` 5; 02-2
`tong_ct9` = `tong_ct10` 1.000.000.000. XML web 115 lá (111 lá thuế). Ca 0 chỉ thiết kế (`02NTNN-TT80-zero-2026`, không phụ lục; C9 không
có quy tắc Header chặn quyết toán 0). Câu hỏi mở cho lần chạy Windows: (1) nhập XML giữ `ct6_ma`/`ct7_ma` (control 100) và
`ct3_ma`; (2) sau nhập AF34/AF35 vẫn là công thức `=BK34`/`=BK35` (không có Refresh chế độ 2 nào chạy); (3) `checkPL2_1`/`checkPL2_2`
không chặn kết xuất với ngày 05/01/2026–30/09/2026; (4) `ct4` (MST nhà thầu nước ngoài) và `ct3`/`ct5` của 02-2 rỗng kết xuất lại
`xsi:nil` như web; (5) `ct10` của 02-1 (số lượng lao động, control 16) kết xuất là `5`.

**Kỳ lần phát sinh (KieuKy 18, kiểu kỳ plan `day`; non-gating)** — I9 `01NTNN-occurrence-D20-09-2026` (nhập XML; ngày 20/09/2026, trước đây `01NTNN-occurrence-D20-10-2026`),
Y8 `01NTNN-NCCNN-occurrence-D20-10-2026` (nhập tay, cùng chế độ `original-entry-export` như ca tháng) và J1
`03NTNN-occurrence-D20-10-2026` (nhập XML), ngày phát sinh 20/10/2026 (I9: 20/09/2026). Dò từ HTKK 5.8.1 (snapshot `afc42204`, htkk_web
`docs/NGHIEP-VU-NTNN.md` mục "Kỳ lần phát sinh"):

- Hộp kỳ: `frmHTKKPeriod_Load` (0x6000484) → `SetLayoutToKhaiThangLanPhatSinh` (0x60004a9; SHA-256 thân phương thức như htkk_web: `5fabdefc…`): Tháng tích sẵn, có
  "Lần phát sinh" (`chkTKLanPS`). Tích `chkTKLanPS` → `CheckedChanged` (0x60004b2, `bea14e68…`) → `ResetpnVT1_2NgayThangQuyNam`
  (0x60004b1, `d758413b…`, nhánh 6) hiện `pnNgay`/`pnThang`/`pnNam` và điền ngày hôm nay (`LoadDefaultInfor` 0x60004e0);
  `pnTuNgay`/`pnDenNgay` vẫn ẩn. Driver: `SetCheck(chkTKLanPS)`, gõ `mskYear`, `mskMonth`, `mskDay` qua `SetDeclarationText`
  (Leave gốc `mskDay_Leave` 0x60004d0 / `mskMonth_Leave` 0x60004d1 đệm 2 chữ số), **không** đụng `mskTuNgay`/`mskDenNgay`;
  `periodDateMatched` đòi `chkTKLanPS` tích, `chkTkhaiThang` không, ba ô đang hiện đúng ngày của plan và hai ô từ/đến ngày ẩn.
- Sau Đồng ý: `GetPeriodInfo` (0x60004e2, `7e938338…`; bảng KieuKy chỉ số 16 = "18", nhánh `chkTKLanPS` tại 0x2667) cho
  `KieuKy` `D`, `Ngay`/`Thang` (đệm 2), `Nam`, `TuNgay` = `DenNgay` = `kyKKhai` = `dd/MM/yyyy`; `DeclarationIdentity` kiểm cả bảy.
  `CheckPeriod` (0x60004ef): `CheckNgayThangNam` (0x60004db: năm < 2000 → 0067, tháng/năm sai → 0062, ngày sai → 0071), `D` sau
  hôm nay → 0223, `CheckHLToKhaiTT80` (0x60004f2) `D` trước 01/01/2022 → 0576 (I9/J1; Y8 không thuộc danh sách TT80),
  `CheckHieuLuc` (0x6000504) trước `StartDate` (Y8 01/10/2026) → 0441. 20/10/2026 qua hết.
- XML: `BindToKhaiInfoToTTinChung` (0x60000f4) chép kỳ; `xmlExportTTinChung` (0x6000049) không đổi `kieuKy` `D` cho ba menu này:
  `kieuKy` D, `kyKKhai`/`kyKKhaiTuNgay`/`kyKKhaiDenNgay` 20/10/2026, tháng trống (manifest kỳ `('D', '20/10/2026', '20/10/2026',
  '20/10/2026')`). `WinDoWorkImportFormXml` (0x600007d) báo 0437 nếu `kieuKy`, từ/đến ngày, từ/đến tháng hoặc `loaiTKhai` khác kỳ đang mở.
- Dòng: `AutoBindData_0` I9 (0x60018ef) / J1 (0x6001931) ghi `kyKKhai` vào AE / BE mọi dòng đang có lúc nạp sheet và khóa; Y8
  (0x60018f9) ghi rồi `LockUnlock` (deleteData) đặt lại AE về mặc định, nên ca Y8 gõ AE = 20/10/2026 (`Entry`: cùng 21 lệnh như ca
  tháng, chỉ AE78/AE86 đổi; E_27 của `checkTKChinh` bắt AE nằm trong TuNgay–DenNgay = đúng ngày đó). Web XML I9/J1 đã mang ngày
  đó ở `ct6`/`ct7` (`2026-10-20`).
- Oracle: `NTNN_ROWS` của ba ca = dòng của ca tháng tương ứng + `ct6`/`ct7` = `2026-10-20` (Decimal giữ nguyên: I9 tổng `tong_ct5`
  1.500.000.000, `tong_ct9` 65.000.000, `tong_ct13` 58.000.000, `tong_ct14` 123.000.000; Y8 `mucII_tong_ct14` 7.000.000, mục I.II
  `mucI_tong_ct14` 20.000.000; J1 `tongct6` = `tongct8` 1.100.000.000, `tongct10` = `tongct11` 0). Ô kiểm và lá XML như ca tháng.
- Câu hỏi mở cho lần chạy Windows: (1) nhập XML I9/J1 với `kieuKy` D không bị 0437; (2) sau nhập AE/BE bị khóa và giữ 20/10/2026
  (kết xuất `ct6`/`ct7` = `2026-10-20`); (3) J1: `checkTKChinh` đưa văn bản BE nguyên dạng cho `ValidateFullDate(…, "ddMMyyyy")`
  — nếu giá trị ô có dấu `/` thì E_18 chặn kết xuất (điểm mở từ ca tháng, nay BE luôn khác rỗng); (4) Y8: AE gõ được sau khi tích
  M8 (LockUnlock mở lại) và E_27 nhận; (5) hộp kỳ hiện đúng ba ô ngày/tháng/năm, từ/đến ngày ẩn, và `KieuKy` D sau Đồng ý.

- Producer: `htkk_web/scripts/generate-htkk-declaration-reference.mjs --case <producerCase> <thư mục>`
  chạy code sản phẩm qua `declarationEngineFor(menuId)` (calculate → exportXml → XSD → importXml →
  kết xuất lại trùng byte), ghi `declaration-web.xml` + `manifest.json`. Định danh là hồ sơ NNT giả lập
  mà harness ghi (`9999999997`, `NNT KIEM THU GIA LAP - KHONG NOP`, `NGUOI KY GIA LAP`).
- `htkk_declaration_web_cases.py`: allowlist privacy (định danh, kỳ, dịch vụ, ngày, phụ lục, số lá, chỉ số
  /ngày/bool hoặc văn bản giả lập/mẫu đã duyệt) và oracle **độc lập** (workbook plan, descriptor design,
  phép tính Decimal của `htkk_hkd_web_cases.py`). Dùng cho input, cho bản xuất native và so toàn cây.
- `HtkkDeclarationCasePlans.cs`: kế hoạch biên dịch cố định (chuỗi menu, KieuKy, kỳ, nhãn phụ lục, pin
  SHA-256 xls/xml/xsd, ô kiểm, lá XML kiểm). Input private chỉ **chọn** một caseId, không cung cấp gì khác.

## Mode / adapter

`HtkkDeclarationAdapter` (adapter `declaration-web`) được `Start()` chọn cho mode này; D1 giữ
`HtkkGtgtAdapter`. Dùng chung với D1: lưu hồ sơ gốc, đóng hồ sơ, `RaiseOriginalMenuClick`, hộp thoại file
gốc (`TrySubmitOriginalFileDialog`), đọc thông báo từ chối bằng ID Message.xml đã pin.

1. Đóng hồ sơ NNT như D1; đi chuỗi menu từ plan (Menu.xml đã pin, `data/htkk-active-menu.json`).
2. `frmHTKKPeriod` theo KieuKy: 19 → `chkTkhaiThang` + `mskMonth`; 21 → `chkTKQuy` + `cbbQuy`; 11/26 →
   `mskYear` + `mskTuNgay/mskDenNgay`; 12 → `mskYear` (+ `mskTuThang/mskDenThang` nếu sửa được); 78 →
   `chkQTTungNam_HoatDongLienTuc`. `OptChinhthuc`, combo địa bàn/CQT chỉ khi layout gốc hiện. Phụ lục bằng
   checkbox gốc của `axfpsPhuLuc` (khớp `TextTrue` với SheetName/Caption Menu.xml); ô mặc định bị khóa mà
   khác ca thì **không** ép, ca thất bại `declaration-period-inputs-not-matched`.
3. Tờ khai mở: `MenuID`, `VersionXML`, `InstanceClass` (`TAX.HTKK.Business.<Class>Nckt<ver>`),
   `TTPeriodInfo`, pin nguồn. Rồi nút gốc `Nhập từ XML` với web XML đã staging.
4. Sau thông báo `Nhập dữ liệu từ XML thành công.`: kiểm ô tiền theo plan (giá trị; trạng thái khóa chỉ
   ghi mask chẩn đoán).
5. Nút gốc `Kết xuất` → `frmWinSelectExport` (XML) → hộp thoại lưu gốc → `reference-declaration-output/declaration.xml`.
   XSD .NET qua resolver chỉ cho 3 tệp đã pin (xsd mẫu, `TKhaiThue*.xsd`, xmldsig). Kiểm lá XML theo plan.
6. `HtkkDeclarationTreeComparison`: so toàn cây với web XML; chuẩn hóa trong bộ nhớ **chỉ** `ngayLapTKhai`
   và 4 trường `TTinDVu` (định danh native bắt buộc `HTKK`/`HỖ TRỢ KÊ KHAI THUẾ`/`5.8.1`/hex32). Kết quả là
   cờ + số lá + mask vùng (1 TTinDVu, 2 TKhaiThue, 4 NNT, 8 CTieuTKhaiChinh, 16 PLuc, 32 cấu trúc), không giá trị.
7. Mã lỗi giới hạn: stage terminal `declaration-*-not-matched`, `declaration-import/export-original-message-rejected`
   kèm `importRejectedMessageId`/`exportRejectedMessageId` (ID 4 chữ số trong Message.xml đã pin, 9999 = không có).
   Khi bản xuất bị `0016`, driver chỉ đọc màu nền ô (HTKKFile.SetNodeBackGroundPink tô `Color.Pink`): mask sheet
   `declarationInvalidSheetMask`, số ô `declarationInvalidCellCount` và tối đa 4 ô `declarationInvalidCell1..4`
   mã hóa `(sheet+1)*1000000+(dòng+1)*1000+(cột+1)` (0-based); không đọc giá trị, chữ hay ghi chú.

Raw: probe staging `htkk-declaration-native-output/` (bản xuất gốc nguyên byte + provenance) khi bản xuất đã được
HTKK xác nhận, **kể cả khi so cây lệch** (status vẫn failure). `publish-htkk-declaration-native-output.py` (sau cổng
credential) kiểm lại privacy, tải input bất biến, so cây độc lập, ghi nhánh private `declaration-web-native-*-output`
và tag `htkk-case-output/...`. Không public log XML/đường dẫn/tiêu đề cửa sổ.

## Dispatch (chỉ sau khi merge main, theo thứ tự trong báo cáo)

Release htkk_web tự sinh input, lưu nhánh `declaration-web-reference-*-input`, dispatch từng ca với status
`htkk-native/<producerCase>`. Thủ công:

```
gh workflow run probe-htkk-windows.yml --ref main \
  -f install_and_probe=true -f synthetic_login=true -f acknowledge_registration=true \
  -f runtime_host=clr2-x86-reference -f gui_automation=declaration-web-import-inspect \
  -f web_case_id=<caseId> -f web_source_sha=<commit htkk_web main> -f web_artifact_commit=<commit input bất biến>
```

## Release 213 (web edcfea5, builder 4fc497d) → thay đổi

- 03/TNDN (run 42231670259) và TT200 (run 42231681905): bản xuất lại bị `0016` (tab hồng do các dòng
  bắt buộc của sheet `Header`). 03: `B25` (ngành nghề `ct04`, control 91 danh mục
  `DM_NganhCoDoanhThuCao`) và `B26` (`ct05` ≠ 0 khi mã ≠ 000) → ca chọn `C10`, `ct05` 100. TT200: `B46`
  (tổng nguồn vốn [440] ≠ 0, nhánh LT) và `B27/B28` (cân đối) → ca nhập tiền 500.000.000 / vốn góp
  500.000.000. Web kiểm cùng các dòng trước khi xuất. 03 còn ghi `ma/ten_THQuyetToan` mặc định của hộp kỳ
  (`01`/`QT định kỳ`, AutoBindData_0).
- 05/KK (run 42231687321): toàn cây khác (mask 32) vì web thiếu `HSoKhaiThue id="ID_1"` của mẫu, thiếu các
  lá hồ sơ (`maCQTNoiNop/tenCQTNoiNop`, `maTinhNNT/tenTinhNNT`, `maXaNNT/tenXaNNT`) và còn `PLuc` rỗng. Web
  đã sửa; so cây offline với bản xuất gốc private: khớp 52 lá. Mọi ca web nay mang lá hồ sơ giả lập
  (`PROFILE_TEXTS` được nhận trong input).
- 05/QTT (run 42231692177): `declaration-period-inputs-not-matched` vì danh sách phụ lục ẩn (KieuKy 12).
  `cmdImportXML_Click` gọi `AddFullPLImportXML` cho `~B8~37~33~B9~N7~W1`: chính lệnh nhập gốc thêm mọi
  sheet, nên driver chỉ quan sát và kiểm sheet sau khi nhập.
- BCTC133 (run 42231675585): 0485 như dự kiến → thêm 01-4. HTKK ghi phần tử `PL_CDTK` của mẫu `_xml_`; tên
  XSD `"PL_CDTK "` là `xs:NCName` được .NET XmlSchema thu gọn khoảng trắng.
- Root thoát khi nhập (run 42218283778): `referenceHostExit` = mã thoát Win32 (hex) + nhóm cố định
  (`clr-unhandled-exception`, `stack-overflow`, `access-violation`, `fail-fast`, `zero`, `reference-host-code`,
  `other`), không đọc thông điệp/đường dẫn.

## Chưa chắc chắn (chưa chạy Windows)

`TTPeriodInfo.KieuKy` của kỳ năm (giả định `Y`); định dạng text `mskTuNgay`/`mskTuThang`; nhãn `TextTrue` của
phụ lục (SheetName hay Caption); phụ lục BCTC mặc định/khóa; `cboNganhKD` (N8) và `cboTruongHopQT` (N8/B9) để mặc
định nên `ct04_*`/`ma_THQuyetToan` có thể lệch; HTKK có thể điền NNT (địa chỉ, tỉnh, CQT) từ hồ sơ trong khi web để
trống (mask 4); `xsi:nil` của web (U5, B9) so với cách HTKK ghi ô rỗng (mask 32); hộp thoại phụ khi nhập XML;
`InstanceClass` của 78 (`BctcTt200Nckt226` hay biến thể `Hn`).

Kiểm offline: `python3 -m unittest discover -s scripts -p 'test_*.py'`,
`python3 scripts/generate-native-automation-registry.py --check`, `python3 scripts/generate-native-cases.py --check`.

### Bảng phân bổ 05-1/PBT-KK-TNCN (L7, Z8; non-gating, oracle HTKK 5.8.2, chưa chạy Windows)

`05KK-PBT-two-provinces-Q3-2026` (L7, tích [15]) và `05KK-TT89-PBT-two-provinces-Q4-2026` (Z8, tích [14]); producer htkk_web
`tncn05kk-pbt-two-provinces-q3-2026` / `tncn05kk-tt89-pbt-two-provinces-q4-2026`, manifest mang `htkkVersion` 5.8.2. Hai dòng bảng
tiền lương: trụ sở chính (loại 01, MST hồ sơ) ở Hà Nội, xã 10129087, Thuế tỉnh/CCT 10100, CQT quản lý 10129; chi nhánh (loại 02, mã
địa điểm 5 số `00001`, `CheckMaSoThue5So`) ở Hải Phòng, xã 10309019, 10300, 10309. Tổng cột khớp tờ khai (Header B29, B31–B34).

Đọc tĩnh HTKK 5.8.2 (gói chính thức đúng ghim, không chạy): Thuế tỉnh/CCT là control 8, Path `path_15`, **không có lá XML**.
Sau "Nhập từ XML", `WinDoWorkEvent.ProcessSelectedCell` → `GetValueFromSelectedCell` (0x06000085) **không** ghi tên cho control 8/9
với menu trong danh sách danh mục mới (L7, Z8), `ProcessParentCell` → `GetParentCodeFromChildCellInTable` (0x0600008a) chỉ ghi mã
T = U[0..3]+"00". Ô I trống thì Header B37 (`TRIM(I44)=""`, cờ Y) chặn Kết xuất. Mode `web-xml-import-tick-reexport` vì vậy có
thêm thao tác **combo**: `HtkkDeclarationCasePlans.ImportTick` = `combo|01-1|I44|Thuế Thành phố Hà Nội|T44|10100`, rồi J44 (CQT quản
lý, bị `setSviewCqtCapChiCucTheoMaCqtCuc_Dinamic` xóa khi chọn I), rồi I45/J45. Mỗi thao tác: sheet 01-1 được bật bằng cú bấm chuột thật
vào thẻ sheet (xem đoạn "Run 43443803833 / 43443808734" bên dưới; không gán ActiveSheet), chọn ô (`winFpSpread_EnterCell` dựng lại danh sách theo dòng:
`loadCqtCapCucTheoDiaBanXa(mã xã)` / `loadCqtCapChiCucTheoDiaBanXa(mã cấp cục, mã xã)`), gõ tên mục bằng bàn phím Unicode vào editor
gốc, TAB; `winFpSpread_CellChange` ghi mã (`GetDMFromCombobox`); đọc lại tên trong ô và mã ở T/U. Mã lỗi thêm: 16 (ô mã không
được ghi), 19 (không bật được sheet), 20 (thẻ sheet không nằm trọn trong vùng lưới). Ghim IL `pbt-582-*` (11 thân phương thức, `added-reviewed`, chỉ 5.8.2;
`HtkkOracleBaseline.PbtMethodPins()`, 5.8.1 từ chối). Ô kiểm: tổng L47–P47 của 05-1, mã R/Z/T/U hai dòng, các chỉ tiêu tờ khai;
so cả cây với XML web. Câu hỏi mở cho lần chạy đầu: phím Ctrl+PageDown của FarPoint có đổi sheet không (nếu không: mã 19), editor
combo có nhận chuỗi gõ không (mã 13/16), dòng trúng thưởng mặc định xuất rỗng hay `xsi:nil`/'cbo' (so cây). Web giữ cổng
`PBT_05KK_RELEASED = false` cho tới khi hai ca khớp.

**Run 43443803833 (L7) / 43443808734 (Z8)** (cohort sau khi merge 46b4440): nhập XML thành công (không thông báo từ chối), annex
đúng (`declarationAnnexMatched`, 1 phụ lục chọn, 5 sheet), 11/11 ghim `pbt-582-*` khớp, kế hoạch 4 thao tác, 0 thao tác làm được,
`declarationTickFailureCode` 19: Ctrl+PageDown/PageUp không đổi sheet của FarPoint. Sửa (nhánh `work/pbt-sheet`): bật sheet như
driver 01-2/GTGT (`ClickOriginalAnnex12Tab`): WM_LBUTTONDOWN/UP thật gửi vào tâm hình chữ nhật thẻ công khai của nhà cung cấp
(`FpSpread.GetSheetTabRectangle(chỉ số sheet)`), để chính xử lý bấm thẻ của FarPoint và các sự kiện đổi sheet của HTKK chạy; chờ
có giới hạn tới khi `ActiveSheet` là sheet 01-1. Thẻ không nằm trọn trong vùng client của lưới → mã 20; bấm mà không đổi sheet →
19. Không gán ActiveSheet/ActiveSheetIndex, không gọi handler riêng; không báo tọa độ.

**Run 43446837418 (L7) / 43446842273 (Z8)** (sau 41fd2a5): bấm thẻ đã bật sheet 01-1 (không còn mã 19/20), editor combo mở
(`editorKind` combo), nhưng thao tác đầu (I44) dừng ở mã 13: sau TAB ô không giữ tên đã gõ (`declarationTickMismatchMask` 1,
0/4 thao tác). Đọc tĩnh FarPoint.Win.dll (gói 5.8.2, `fae1320c…4d2a`): `FpCombo.OnKeyDown` ENTER → `ShowList`;
`ProcessDialogKey` DOWN/UP → `SelectNext`/`SelectPrevious` khi danh sách hiện hoặc `AcceptsArrowKeys`; TAB đóng danh sách rồi
chuyển ô. Ô I không khóa (mẫu XLS) và danh sách được `winFpSpread_EnterCell` dựng lại khi chọn ô từ mã xã của dòng
(`timMaChildenFromRowCol_Dinamic` đọc ô Z, có sau khi nhập). Sửa (nhánh `work/pbt-combo`): bỏ gõ chữ; chọn mục như người dùng chọn
trong danh sách: tìm đúng một mục trùng tên trong danh sách của editor gốc, DOWN/UP từng bước (mỗi phím phải đổi lựa chọn; nếu
phím đầu không đổi, ENTER hiện danh sách một lần rồi bấm lại), TAB, đọc lại tên và mã. Chẩn đoán mới, không giá trị:
`declarationTickComboMask` (1 có editor FpCombo, 2 tên có đúng một lần trong danh sách, 4 ô Editable, 8 ô có ItemData cho mọi mục =
danh sách của EnterCell, 16 phím đổi lựa chọn, 32 đúng mục trước TAB, 64 ENTER hiện danh sách, 128 ô hiện tên sau khi xác nhận,
256 ô mã đúng, 512 ItemData của mục là mã kế hoạch, 1024 ô rỗng sau khi xác nhận, 2048 chữ trong editor là tên trước TAB) và
`declarationTickComboListCount` (số mục). Mã lỗi: 14 danh sách không có đúng một mục, 15 phím không tới mục, 18 mất ô/editor.

**Run 43454666564 (L7) / 43454672384 (Z8)** (sau a26a043): dòng 1 xong cả hai combo (`declarationTickActionCount` 2), dòng 2 dừng
ở I45 mã 14 (`declarationTickMismatchMask` 4), `declarationTickComboListCount` 66, `declarationTickComboMask` 1 (có editor; ô không
Editable, không ItemData). Đọc tĩnh: `winFpSpread_EnterCell` dựng danh sách của dòng (`GeneralFunctions.InsertCombobox`, có mã,
Editable) nhưng FarPoint.Win.Spread (`2e7a0d4f…4c50`) chỉ phát `EnterCell` từ điều hướng của `SpreadView` (phím, chuột), không từ
`SheetView.SetActiveCell`; nên ô giữ danh sách mẫu của `fpSpFormatTableCellTemplate` (`getAllTextCqtCucMoi`: rỗng + 65 tên cấp cục,
không mã). Trong danh mục `Catalogue_CQT_Dia_Ban` có nhiều tên cấp cục trùng nhau (vd. 'Thuế Thành phố Hải Phòng' cho 10300 và
10700), nên dòng 2 có hai mục cùng tên; dòng 1 qua chỉ vì tên Hà Nội là duy nhất. Sửa (nhánh `work/pbt-combo2`): như
`EnterImportedAnnex12HeadByKey` (01-2/GTGT), đặt ô hiện hành ở ô hàng xóm hiện của cùng dòng (bên phải, nếu ẩn thì bên trái; không
sửa, không ghi) rồi bấm một phím mũi tên thật (LEFT/RIGHT) để vào ô combo, nên FarPoint phát `EnterCell` và HTKK dựng danh sách của
dòng. Không chọn theo vị trí trong danh sách mẫu. Chẩn đoán thêm: `declarationTickComboMask` 4096 = vào ô bằng phím, 8192 = tên có
hơn một lần trong danh sách (bit 4/8 đọc sau khi vào ô); mã lỗi 21 = phím không đưa ô combo thành ô hiện hành (hoặc đổi chữ của ô).

**Run 43458934594 (L7) / 43458941619 (Z8)** (sau 0d29253): cả hai dừng ngay combo đầu (I44) ở mã 21, 0 thao tác, combo mask 0,
số mục 0. Đọc tĩnh: `WinSpreadProcess.WinSetupSpread` đặt `FpSpread.EditModePermanent` = true (và `EditModeReplace`), nên khi
phím mũi tên đưa ô hiện hành vào ô combo, FarPoint mở luôn editor của ô (như với người dùng) — điều kiện "không có editor sau
phím" của 0d29253 sai. Sửa (nhánh `work/pbt-combo3`): chấp nhận editor mà EditModePermanent mở trên ô đích; nếu danh sách của
editor khác danh sách của ô (ô đã được EnterCell dựng lại) thì đóng editor không đổi gì (`StopCellEditing`) rồi mở lại trên ô.
Chẩn đoán mới `declarationTickEntryMask` (không giá trị): 1/2 dùng ô bên phải/trái, 4 ô hàng xóm là ô hiện hành trước phím, 8 lưới
có focus, 16/32 ô đích/hàng xóm khóa, 64 dòng hiện hành không đổi sau phím, 128/256/512 cột hiện hành = đích / = hàng xóm (phím
không di chuyển) / nơi khác, 1024 editor mở sau phím, 2048 chữ ô đích đổi, 4096 thông báo gốc, 8192 editor mở lại vì danh sách
khác, 16384 danh sách của ô có mã sau phím (EnterCell đã dựng).

**Run 43467508100 (L7) / 43467516282 (Z8)** (sau ec6b9c8): I44 xong (vào ô bằng LEFT từ J44), thao tác 2 (J44) mã 21,
`declarationTickEntryMask` 1613 (ô bên phải K44, K44 là ô hiện hành trước phím, lưới có focus, dòng không đổi, sau LEFT cột hiện
hành ở nơi khác — không phải J44 cũng không phải K44 — editor mở). Đọc tĩnh: `ProcessCmdKey` và `frmWinToKhai_KeyDown` của HTKK
không xử lý LEFT/RIGHT (chỉ phím F và UP/DOWN), nên phím do FarPoint xử lý; nguyên nhân cột lệch chưa xác định tĩnh được. Sau
TAB của I44, ô hiện hành đã sang ô kế tiếp như với người dùng. Sửa (nhánh `work/pbt-combo4`): nếu ô đích đã là ô hiện hành và có
danh sách của dòng (có mã; chỉ `winFpSpread_EnterCell`/`InsertCombobox` tạo) thì dùng luôn, không bấm phím (bit 32768); nếu không,
vào ô bằng một phím như trước. Chẩn đoán mới: `declarationTickEntryStartOffset` / `declarationTickEntryKeyOffset` = 128 + (cột
hiện hành − cột đích), kẹp 1..255, lúc bắt đầu thao tác combo / ngay sau phím (0 = chưa tới).

## 01/TTS TT40 (G7, 2.8.3) — bốn ca không chặn phát hành, oracle HTKK 5.8.2

Nhà sản xuất `htkk_web` nhánh `work/tts-01` (`scripts/generate-htkk-declaration-reference.mjs`, thiết kế trong
`scripts/generate-htkk-descriptor-reference.mjs`). HTKK 5.8.2 chỉ có một 01/TTS cho mọi kỳ: menu G7 (`Tts01TT40`, maTKhai 470,
KieuKy 42, Validity từ 01/01/1900); mọi tệp `01_*TTS_TT40_283` giống hệt 5.8.1. Menu 101 → 101_15 → G7; KieuKy 42 =
`frmHTKKPeriod.SetLayoutToQDDSThueMSTToChucCaNhanNamThangQuy` (Năm tích sẵn, Tháng, Quý, Kỳ thanh toán; danh sách phụ lục hiện).

| Ca | Adapter | Kỳ | Bảng kê | Kiểm tra chính |
|---|---|---|---|---|
| `01TTS-individual-one-contract-Y2025` | `01-tts-tt40-2.8.3-bk1` | năm 2025 | 01-1/BK-TTS, 1 hợp đồng, 2 kỳ | [23] = [24] 120.000.000, [25] = [26] 6.000.000, [27] 10.000.010 → [28] 500.001 |
| `01TTS-individual-two-contracts-Y2025` | `01-tts-tt40-2.8.3-bk1` | năm 2025 | 01-1/BK-TTS, 2 hợp đồng (trả 1 lần; động sản 2 kỳ) | dưới ngưỡng 100 triệu: [23] 78.000.000, [24] 0 |
| `01TTS-organization-two-individuals-Q3-2026` | `01-tts-tt40-2.8.3-bk2` | quý 3/2026 | 01-2/BK-TTS, 2 cá nhân | chỉ kỳ bắt đầu trong quý: [24] 45.000.030, [25] ROUND(2.250.001,5) = 2.250.002 |
| `01TTS-organization-monthly-M10-2026` | `01-tts-tt40-2.8.3-bk2` | tháng 10/2026 | 01-2/BK-TTS, 1 cá nhân | DT bình quân Math.Round(50.000.000,5) = 50.000.000 (về số chẵn) |

Oracle độc lập `TTS_ROWS`/`tts_expected` (htkk_declaration_web_cases.py) tính lại mọi dòng bảng kê và CaNhanKeKhai bằng
Decimal từ dữ liệu giả lập đã duyệt (không dùng engine TypeScript): số tháng tròn tháng, giá trị = số tháng × giá, dòng hợp
đồng = tổng, bình quân làm tròn về số chẵn, doanh thu trong năm theo năm (01-2 theo MST cá nhân), > 100.000.000 thì tính thuế,
GTGT = TNCN = ROUND(× 5%) làm tròn ra xa 0, [23]/[24] theo kỳ bắt đầu trong kỳ khai, [25] = [26] = ROUND([24] × 5%). Mã hợp
đồng `10129_9999999997000_<ddMMyyyy>_<NN>` (TinhMaHopDong) nằm trong danh sách chữ cho phép của từng ca.

Câu hỏi cho lần chạy: `FinishImportXML` chỉ khóa/xóa (`LockUnLockDongHopDongHoacKy` xóa thông tin hợp đồng ở dòng kỳ thanh toán,
web để trống sẵn) và không tính lại; công thức XLS của GTGT/TNCN, [28], [29] được FarPoint tính lại sau khi nhập. Với tổ chức khai
thay, `LockUnlockTheoLoaiNopThue` để trống các ô NNT của sheet 01 — TTinChung/NNT khi kết xuất lại có còn như hồ sơ không? Ca
tháng/quý: `AutoBindData_0` bỏ tích và khóa [cá nhân trực tiếp khai].

## 01/TCKT TT89 (Y7, 3.0.9) — ba ca không chặn phát hành, oracle HTKK 5.8.1

Nhà sản xuất `htkk_web` nhánh `work/tckt-y7` (`scripts/generate-htkk-declaration-reference.mjs`, thiết kế trong
`scripts/generate-htkk-descriptor-reference.mjs`). Y7 có từ HTKK 5.8.1 (`Tckt01TT89`, maTKhai 2007, KieuKy 21, Validity từ
01/10/2026); HTKK 5.8.2/5.8.3 đổi Y7 sang 3.1.0 (thêm phụ lục NQ 43/2026) và tệp `01_TCKT_TT89_309.xls` khác bản 5.8.1, nên các
ca chạy trên 5.8.1 (mặc định). Menu 101 → 101_37 → Y7; KieuKy 21 = `SetLayoutToKhaiThangQuyLanPhatSinh`. Mỗi tờ khai đúng một bảng
kê (`axfpsPhuLuc_ButtonClicked` bỏ tích bảng kê kia): 01/BK-KTHTKD cho Quý, khóa Lần phát sinh; 02/BK-KTBĐS khóa Quý, mở Lần phát
sinh và bảng tỉnh/xã/CQT của hộp chọn kỳ (driver chọn tỉnh, xã, CQT của hồ sơ giả lập).

| Ca | Adapter | Kỳ | Bảng kê | Kiểm tra chính |
|---|---|---|---|---|
| `01TCKT-hop-tac-kd-two-individuals-Q4-2026` | `01-tckt-tt89-3.0.9-bk1` | quý 4/2026 | 01/BK-KTHTKD, 2 cá nhân | I = H × K: 300.000.000 × 2% = 6.000.000, 110.000.000 × 1% = 1.100.000; ct9 7.100.000 |
| `01TCKT-bds-three-lessors-M10-2026` | `01-tckt-tt89-3.0.9-bk2` | tháng 10/2026 | 02/BK-KTBĐS, 3 cá nhân | ROUND(3.000.000,5) = 3.000.001; [08] > 1 tỷ, [10] bỏ tích; [10] tích → O = P = 0 |
| `01TCKT-bds-occurrence-D15-10-2026` | `01-tckt-tt89-3.0.9-bk2` | lần phát sinh 15/10/2026 | 02/BK-KTBĐS, 1 cá nhân | O 4.000.000, P 3.000.000 |

Oracle độc lập `TCKT_ROWS`/`tckt_expected` (htkk_declaration_web_cases.py) tính lại các dòng và tổng của bảng kê bằng Decimal từ
công thức XLS (K theo nhóm ngành DC_185, I = H × K không làm tròn; O = ROUND(L × 5%), P = ROUND((L − M) × 5%), 0 khi [10] tích).
Câu hỏi cho lần chạy: sau "Nhập từ XML", `AutoBindData_0` có tích lại hopTacKD/batDongSan theo bảng kê, `AutoBindData_2` có giữ
DiaChi_BDS của tệp, ct06_tyLe có xuất "0.02"/"0.01" như web, và ct6/ct10 (dòng tiêu đề, ô trống) có xuất 0 không.

Thông báo 0699 (sửa sau các lần chạy 44023258598, 44023261804: dừng ở `declaration-period-original-message-rejected`, mã 699):
`frmHTKKPeriod.btnDongY_Click` (5.8.1 0x60004dc, 5.8.2 0x60004de, 5.8.3 0x60004e0) với menu Y7, sau khi mọi kiểm tra kỳ đã qua,
gọi `new frmMessage("0699","3","","Thông báo").ShowDialog()` — kiểu 3 là một nút "Đóng", biểu tượng rỗng là information.ico —
bỏ kết quả rồi `OpenToKhai`. Đây là lời nhắc ("Tờ khai này được tổng hợp từ phụ lục…"), không phải từ chối. Driver
(`HtkkDeclarationWebImport.cs`) đóng đúng thông báo này một lần bằng nút duy nhất của nó và ghi `declarationPeriodInfoMessageId`
= 699 (`HtkkDeclarationCasePlans.PeriodInfoMessageAccepted`: chỉ Y7 và 699); mọi thông báo khác sau nút "Đồng ý" vẫn là từ chối.

## 01/TCKT TT89 (Y7, 3.1.0) — bốn ca không chặn phát hành, oracle HTKK 5.8.2

Nhà sản xuất `htkk_web` nhánh `work/tckt-y7-310` (khóa hợp đồng `Y7@3.1.0`). HTKK 5.8.2/5.8.3 đổi Y7 sang 3.1.0
(`Tckt01TT89Nckt310`, `01_TCKT_TT89_310.xls`, XSD `01_TCKT_TT89_310.xsd`; mọi tệp Y7 của 5.8.2 và 5.8.3 trùng byte, IL lớp trùng)
và thêm phụ lục 01-3 "PL NQ 43/2026/QH16" (sheet `giam_thue`). Cột tích NQ 43 (01-1 X `ct09a`, 01-2 S `ct12a`) giảm 30% I / P của
dòng; PL 01-3 chép các dòng đã tích (`daySangPLGiamThue_PL01_1/2` → `CopyTableToTable5`). Hộp chọn kỳ giữ nhánh Y7 của 5.8.1:
dòng 3 (PL 01-3) bỏ tích dòng 2 (02/BK-KTBĐS), nên với 01/BK-KTHTKD thứ tự tích nào cũng được.

| Ca | Adapter | Kỳ | Bảng kê | Kiểm tra chính |
|---|---|---|---|---|
| `01TCKT-310-hop-tac-kd-two-individuals-Q4-2026` | `01-tckt-tt89-3.1.0-bk1` | quý 4/2026 | 01/BK-KTHTKD | như 3.0.9, `ct09a` = 0 |
| `01TCKT-310-bds-three-lessors-M10-2026` | `01-tckt-tt89-3.1.0-bk2` | tháng 10/2026 | 02/BK-KTBĐS | như 3.0.9, `ct12a` = 0 |
| `01TCKT-310-bds-occurrence-D15-10-2026` | `01-tckt-tt89-3.1.0-bk2` | lần phát sinh 15/10/2026 | 02/BK-KTBĐS | như 3.0.9 |
| `01TCKT-310-pl-nq43-hop-tac-kd-Q4-2026` | `01-tckt-tt89-3.1.0-bk1-pl013` | quý 4/2026 | 01/BK-KTHTKD + PL 01-3 | I 3.500.000 / 7.000.000 / 4.000.000; PL hai dòng ct10 5.000.000 / 10.000.000, ct11 1.500.000 / 3.000.000; [09] 14.500.000 |

Oracle độc lập: `TCKT_ROWS` (phần tử thứ năm = ô tích) và `tckt_reduction_expected`.

## 04/GTGT TT80 (D4, 2.7.4) — bốn ca không chặn phát hành, oracle HTKK 5.8.2

Nhà sản xuất `htkk_web` nhánh `work/gtgt04` (`scripts/generate-htkk-declaration-reference.mjs`, thiết kế trong
`scripts/generate-htkk-descriptor-reference.mjs`; issue htkk-net/htkk_web#43). Menu D4 (`Gtgt04TT80`, maTKhai 847, KieuKy 21);
mọi tệp `04_*GTGT_TT80_274` giống hệt 5.8.1. HTKK 5.8.2 kết thúc D4 ở 30/09/2026 (`CheckToKhaiHetHieuLuc`; mẫu TT89 Z3 từ
01/10/2026 chưa làm), nên các ca dừng ở tháng 9 / quý 3/2026. Menu 101 → 101_1 → D4; KieuKy 21 =
`SetLayoutToKhaiThangQuyLanPhatSinh` (tháng, quý; không dùng lần phát sinh).

| Ca | Adapter | Kỳ | Phụ lục | Kiểm tra chính |
|---|---|---|---|---|
| `04GTGT-TT80-one-group-M09-2026` | `04-gtgt-tt80-2.7.4` | tháng 9/2026 | — | [21] 5.000.000, [22] 200.000.000 → [23] 2.000.000, [32] 205.000.000 |
| `04GTGT-TT80-quarter-Q3-2026` | `04-gtgt-tt80-2.7.4` | quý 3/2026 | — | [24] 150.000.000 → [25] 7.500.000, [28] 30.000.000 → [29] 600.000 |
| `04GTGT-TT80-four-groups-rounding-M08-2026` | `04-gtgt-tt80-2.7.4` | tháng 8/2026 | — | bốn nhóm lẻ nửa đồng: [23] 1.234.568, [25] 2.500.001, [27] 1.000.001, [29] 1.555.556 |
| `04GTGT-TT80-reduction-annex-Q2-2026` | `04-gtgt-tt80-2.7.4-pl013` | quý 2/2026 | PL 01-3 (NQ 204/2025), 5 dòng bán ra | [22] = tổng PL 1% 123.458.000, [23] = ROUND(1.234.580 − 246.917) = 987.663, ct9 1.258.028 |

Ca thiết kế `04GTGT-TT80-zero-M09-2026` (tờ khai 0) chỉ nằm trong `htkk-descriptor-native-cases.json`, không đưa vào registry.

Oracle độc lập `GTGT04_ROWS`/`gtgt04_expected` (htkk_declaration_web_cases.py) tính lại bằng Decimal từ dữ liệu giả lập đã
duyệt (không dùng engine TypeScript): không có PL 01-3 thì [23]/[25]/[27]/[29] = ROUND(doanh thu × 1/5/3/2 %)
(`TinhLaiChiTieu23_25_27_29Default`); có PL 01-3 thì F = ROUND(thuế suất × 80/100, 1), G = ROUND(D × (thuế suất − F)/100),
[22]..[28] = tổng D theo thuế suất (`TinhLaiChiTieu22_den_28_TK`), thuế = ROUND(tổng × thuế suất/100 − tổng G cùng thuế suất)
(`TheoPL01_3`); [30], [31] là tổng, [32] = [21] + [30]; ROUND làm tròn ra xa 0. Mục B (thu hộ) khóa: một dòng, các số 0.

Câu hỏi cho lần chạy: kỳ quý của KieuKy 21 có ghi `kyKKhaiTuThang`/`kyKKhaiDenThang` không (web để trống); `thueSuatSauGiam`
HTKK ghi `4.0` hay `4`; Menu.xml ghi XMLnode của sheet 01-3 là `PL_NQ101_GTGT` còn tệp điều khiển là `PL_NQ142_GTGT` — HTKK
nhập và kết xuất lại phụ lục dưới nút nào.

## 04/GTGT TT89 (Z3, 3.0.9) — bốn ca không chặn phát hành, chỉ có trên HTKK 5.8.2

Nhà sản xuất `htkk_web` nhánh `work/gtgt04-tt89` (thiết kế trong `scripts/generate-htkk-descriptor-reference.mjs`). Menu Z3
(`Gtgt04TT89`, maTKhai 2035, KieuKy 21, Validity từ 01/10/2026) chỉ có trong Menu.xml 5.8.2; tệp `04_*GTGT_TT89_309` của 5.8.2
khác bản 5.8.1 (XSD 5.8.2 thêm `Header/DiaChiBds`), nên web công bố XSD 5.8.2 dưới id `Validate/04_GTGT_TT89_309_htkk582.xsd`
còn kế hoạch biên dịch ghim tệp gốc `Validate/04_GTGT_TT89_309.xsd` (`SCHEMA_SOURCES`). Menu 101 → 101_1 → Z3. Nhánh Z3 của
`SetLayoutToKhaiThangQuyLanPhatSinh` hiện thêm "Hoạt động kê khai riêng" và bất động sản/tài sản khác; các ca để bỏ tích.
`CheckToKhaiBatDauCoHieuLuc` (Z3 trong danh sách) từ chối kỳ trước tháng 10 / quý 4/2026.

| Ca | Adapter | Kỳ | Phụ lục | Kiểm tra chính |
|---|---|---|---|---|
| `04GTGT-TT89-one-group-M10-2026` | `04-gtgt-tt89-3.0.9` | tháng 10/2026 | — | [21a] 5.000.000, [22] 200.000.000 → [23] 2.000.000, [32] 205.000.000 |
| `04GTGT-TT89-quarter-Q4-2026` | `04-gtgt-tt89-3.0.9` | quý 4/2026 | — | [21b] 10.000.000, [25] 7.500.000, [29] 600.000, [30a] 190.000.000 |
| `04GTGT-TT89-four-groups-rounding-M10-2026` | `04-gtgt-tt89-3.0.9` | tháng 10/2026 | — | bốn nhóm lẻ nửa đồng: [23] 1.234.568, [25] 2.500.001, [27] 1.000.001, [29] 1.555.556 |
| `04GTGT-TT89-reduction-annex-M10-2026` | `04-gtgt-tt89-3.0.9-pl011` | tháng 10/2026 | PL 01-1 (NQ 204/2025, sheet 01_2), 5 dòng | [22] 123.458.000, [23] = ROUND(1.234.580 − 246.917) = 987.663, ct9 1.258.028 |

Ca thiết kế `04GTGT-TT89-zero-M10-2026` chỉ nằm trong `htkk-descriptor-native-cases.json`. Oracle độc lập: `GTGT04_ROWS` /
`gtgt04_expected` như D4, với [21a]/[21b] thay [21], [30a] = [21b] + [30], [32] = [21a] + [30a]; Header `hdKhaiRieng`,
`batDongSan`, `taiSanKhac` = 0; phụ lục dưới `PL_NQ204_GTGT`.

Câu hỏi cho lần chạy: hộp kỳ Z3 ghi `nganhNgheKD` gì khi để trống "Tên hoạt động kê khai riêng"; bảng địa chỉ bất động sản
(`DiaChiBds`, khóa khi không chọn bất động sản) kết xuất một dòng `stt` 1 như web không; không kèm PL thì `FinishImportXML` không
tính lại [23]..[29] (giữ số trong tệp); `ct10` rỗng web ghi `xsi:nil`.

**PL 01-1, các run sau 333a96b** (44036861361, 44044935702, 44060099791, 44075962763, 44088558646, 44101830760, 44122596112,
44137145483; builder c0ab30e đến 8234136): cả tám lần dừng giống hệt nhau ở `declaration-import-tick-not-matched`, mã 10 (chốt
foreground/focus). Nhập XML thành công, ghim khớp, kế hoạch 5 thao tác, làm được 1. Giải mã:

- E30 xong. `declarationTickComboMask` 54251 = 1, 2, 8, 32, 64, 128, 256, 512, 4096, 16384, 32768: vào ô bằng phím, ô có danh sách
  của dòng (4 mục, có mã), không chọn gì lúc vào, danh sách mở, chọn đúng mục; sau khi xác nhận ô hiện "1", I30 = 1.
  `declarationTickComboOpenMask` 25603 = 1, 2, 1024, 8192, 16384: F4 mở danh sách (lưới mất focus khi danh sách mở, như dự kiến),
  ENTER chọn đúng mục; **bit 32768 (danh sách đóng sau ENTER) không bật**: một giây sau ENTER, FpCombo vẫn báo `DroppedDown`,
  dù chốt đầy đủ (lưới có focus) đã qua. Sau đó TAB xác nhận ô.
- E31 dừng. `declarationTickEntryMask` 32768 (TAB của E30 đã đưa ô hiện hành sang E31, ô có danh sách của dòng nên không bấm
  phím), `declarationTickEntryStartOffset` 128 (cột hiện hành = E). Không có bit 16384, mà bit này được ghi ngay sau chốt
  `DeclarationEntryActive || DeclarationEntryGuard` đầu thao tác combo; vậy mã 10 đến từ `DeclarationEntryGuard` ở đúng chỗ đó,
  trước khi đọc danh sách hay gửi phím nào cho E31.

Kết luận: lỗi ở driver (trạng thái focus sau thao tác combo trước), không phải web ghi khác HTKK, cũng chưa có dấu hiệu HTKK
không làm được: HTKK đã nhận E30 và ghi mã. Log không đủ để biết phần nào của chốt hỏng (focus của lưới, cửa sổ foreground hay
thông báo gốc). Thêm chẩn đoán không giá trị `declarationTickGuardMask` (0..65535) ở chốt đầu mỗi thao tác combo
(`DeclarationTickComboGuard`): 1 owner không phải cửa sổ tờ khai, 2 owner ẩn/khóa, 4 lưới ẩn/khóa, 8 lưới không có focus,
16 foreground ngoài tiến trình, 32 thông báo gốc, 64 `Form.ActiveForm` là owner, 128 focus ở control khác của owner, 256 không
control managed nào giữ focus (`GetFocus`), 512 lưới có `EditingControl`, 1024 FpCombo của nó báo `DroppedDown`, 2048 FpCombo
của thao tác combo trước vẫn báo `DroppedDown` sau khi xác nhận, 16384 đã ghi; dính qua các thao tác: 32768 chốt hỏng,
4096 đã gọi `grid.Focus()` một lần, 8192 chốt đầy đủ qua sau đó. `grid.Focus()` là đúng lời gọi `DeclarationEntrySelect` làm
trước mọi thao tác khác; chỉ gọi khi phần hỏng duy nhất là focus của lưới và owner là form đang hoạt động, rồi kiểm lại toàn bộ
chốt; không thử lại gì khác. Các ca đã qua chốt (05-1/PBT L7/Z8, U5) không đi vào nhánh này.

Lần chạy tới, đọc `declarationTickGuardMask`: có 4096|8192 mà ca qua E31 thì nguyên nhân là focus nằm ngoài lưới sau TAB của E30;
có 8 mà thiếu 64 (form đang hoạt động không phải owner) hoặc có 1024/2048 thì danh sách thả xuống của FpCombo còn giữ focus,
cần đóng danh sách trước khi xác nhận ô; có 16 thì foreground đã ra ngoài tiến trình HTKK; có 32 thì HTKK hiện thông báo sau khi chọn thuế suất (đọc `importRejectedMessageId` và các mã thông
báo).

**Các run sau 865449b** (45908382036 lần 3 job 140622324642, 46072846913 builder 7946282, 46123553622 builder d2f7dcd; cả ba
giống hệt nhau): vẫn mã 10 ở E31, kế hoạch 5 thao tác, làm được 1, `declarationTickMismatchMask` 0, `declarationTickLockShape` 0
và `declarationTickRefreshMask` 0 (không có ô tích nào; không phải khóa của HTKK như `01CNKD-PL01-khbs` ở KHBS-NATIVE-CASE.md).
Combo mask 54251 và open mask 25603 như trên (E30 xong, danh sách không đóng sau ENTER). `declarationTickGuardMask` 52744 = 8, 512,
1024, 2048, 16384, 32768: lưới không có focus, `Form.ActiveForm` không phải owner (thiếu 64), focus ở một control managed ngoài owner
(thiếu 128 và 256), editor của E31 có FpCombo báo `DroppedDown` (1024), FpCombo của E30 vẫn báo `DroppedDown` sau khi xác nhận
(2048); không có 4096 nên không focus lại (đúng quy tắc: phần hỏng không chỉ là focus của lưới). Đúng nhánh "danh sách thả xuống
còn giữ focus" ở trên: lỗi ở driver, không phải web xuất sai hay HTKK khóa.

Đọc tĩnh FarPoint.Win.dll (5.8.2, `fae1320c…4d2a`, giống 5.8.1): danh sách là một `Form` riêng chứa `ListBox`; handler KeyDown
của ListBox với ENTER gọi `ShowList(false)` rồi `OnItemSubmited` (SpreadView `as`: `StopCellEditing` khi kiểu ô dừng sau khi chọn,
`StartCellEditing` lại khi `EditModePermanent`) ngay trong phím đó; handler KeyUp với TAB gọi `ShowList(false)`, `Focus()` FpCombo
rồi gửi lại TAB, mà `FpCombo.ProcessDialogKey` chuyển cho lưới. Sửa (nhánh `work/gtgt04-reduction`): trong danh sách đang mở, sau
DOWN, kiểm mục đã chọn (mã 15 nếu sai) rồi xác nhận bằng TAB thay ENTER; chỉ tính thao tác khi danh sách đã đóng (bit 32768), ô
hiện tên và HTKK ghi mã; danh sách còn mở thì dừng ngay ở thao tác đó, mã 18 (kèm trạng thái `DeclarationComboOpenState`), thay vì
mã 10 ở thao tác sau. Open mask 8192 nay là "TAB xác nhận đã gửi", 16384 là "ô hiện tên và có mã". Chỉ nhánh danh sách mục lục bị
xóa sau nhập (Z3 PL 01-1) đi qua đây; 05-1/PBT và U5 không đổi. Cần chạy lại ca này trên HTKK 5.8.2 để xác nhận.

**Run 46139882019** (job 140963248851, builder 51472c9 có a8370ca, web c4d8eff8): dừng sớm hơn, ở E30, mã 15 (mục đang chọn không
phải mục kế hoạch trước TAB), 0/5 thao tác. Entry mask 17645 (LEFT từ ô bên phải, lưới có focus, đúng ô E30, editor mở, danh sách
của dòng có mã), guard mask 16960 (chốt qua). Combo mask 53835 = 1, 2, 8, 64, 512, 4096, 16384, 32768: danh sách 4 mục có mã, mục kế
hoạch có đúng một lần, không chọn gì lúc vào, danh sách mở; không có 16/32. Open mask 1027 = 1, 2, 1024: F4 mở danh sách, chưa gửi
TAB (không có 8192). Vậy số phím DOWN cố định, tính từ chỉ số đọc trước F4 (-1 → một phím), không đưa lựa chọn tới mục kế hoạch.
Đường ENTER cũ không lộ chỗ này vì chỉ đọc chỉ số sau khi xác nhận. Đọc tĩnh FarPoint.Win.dll: khi danh sách mở,
`FpCombo.SelectNext`/`SelectPrevious` bước từ `SelectedIndex` của ListBox trong danh sách rồi ghi chỉ số mới làm chỉ số của
FpCombo, nên phím đi từ chỗ danh sách đang đứng. Sửa: mỗi phím được chọn theo chỉ số đọc ngay trước nó (DOWN khi dưới mục kế hoạch,
UP khi trên), phím phải đổi chỉ số (chờ có giới hạn), tối đa số mục + 1 phím, danh sách phải còn mở trên ô (mã 18 nếu không). Chẩn
đoán mới `declarationTickListSelectMask` (0..65535, không giá trị): byte thấp = 128 + (chỉ số − kế hoạch) ngay sau khi danh sách
mở, byte cao = như vậy khi các phím dừng (kẹp 1..255, 0 = chưa tới). Cần chạy lại.

**Run 46147224110** (job 140985838895, builder 4b6e1e2): E30, mã 18, 0/5. `declarationTickListSelectMask` 32639 = 0x7F7F: chỉ số
FpCombo thấp hơn mục kế hoạch một bậc ngay sau khi mở (−1, không chọn gì) và vẫn vậy sau phím. Open mask 1539 = 1, 2, 512, 1024:
F4 mở danh sách, rồi **ô hiện hành đã đổi** (512) sau phím DOWN: phím không chọn mục mà di chuyển ô. Combo, entry, guard mask như
run trước. Đọc tĩnh FarPoint.Win.dll: handler KeyDown của ListBox trong danh sách chuyển mọi phím trừ ENTER, ESC, ALT+UP/DOWN thành
WM_KEYDOWN gửi `FpCombo.WndProc`, ở đó xử lý phím của editor trong lưới coi UP/DOWN là điều hướng ô, nên `SelectNext` không chạy; ENTER
đóng danh sách và submit nhưng ở các run trước để lại danh sách thả; handler MouseMove đổi dòng sáng của ListBox theo con trỏ mà không
đổi chỉ số FpCombo; một cú bấm thật chọn mục (WM_LBUTTONDOWN → SelectedIndexChanged → chỉ số FpCombo) và handler MouseUp đặt chữ của
editor theo chỉ số đó, đóng danh sách, `OnItemSubmited`, focus lại FpCombo. Kết luận: trên 5.8.2 không phím nào chọn được mục của
danh sách này; cách người dùng chọn là bấm chuột vào mục.

Sửa (`work/gtgt04-reduction`): bỏ phím trong danh sách mở; tìm đúng một ListBox popup hiện (Form trên cùng chỉ chứa một ListBox, mục
trùng danh sách của editor), lấy hình chữ nhật công khai của mục kế hoạch (`ListBox.GetItemRectangle`, phải nằm trọn trong vùng
client), gửi WM_LBUTTONDOWN/UP thật vào tâm như cách bấm thẻ sheet. Chỉ tính khi danh sách đã đóng (mã 18 nếu không) và chỉ số
FpCombo là mục kế hoạch (mã 15); editor còn trên ô thì xác nhận bằng TAB qua chốt đầy đủ; lần chọn đã kết thúc sửa ô thì đọc lại tên
và mã. Mã mới 22: không có đúng một ListBox popup như vậy, hoặc mục không nằm trọn trong nó. `declarationTickListSelectMask` nay: byte
thấp = 128 + (SelectedIndex của ListBox popup − kế hoạch) trước khi bấm (kiểm giả thuyết dòng sáng theo con trỏ), byte cao = 128 +
(chỉ số FpCombo − kế hoạch) sau khi bấm. Open mask 8192 = đã gửi cú bấm. Không ghi tọa độ. (Z3 có trong Menu.xml 5.8.3, 5.8.4 và
5.8.5 nhưng FarPoint.Win.dll của cả ba giống hệt 5.8.2, `fae1320c…`, nên đổi bản HTKK không đổi cách danh sách này nhận phím hay
chuột.)

**Run 46150896739** (job 140997098180, builder 84756f6): E30, mã 15. Open mask 41987 = 1, 2, 1024, 8192, 32768: đã gửi cú bấm, danh
sách đóng, nhưng `declarationTickListSelectMask` 0x7F7F: ListBox popup trước khi bấm và chỉ số FpCombo sau khi bấm đều −1, không mục
nào được chọn. Một nguyên nhân rõ trong FarPoint.Win.dll: khi danh sách mở, `PopupWindowHelperMessageFilter.PreFilterMessage` lấy mọi
thông điệp nút chuột (161, 164, 167, 513, 516, 519, ...) và so **`Cursor.Position` thật** với khung popup; ngoài khung thì phát
`PopupCancel` (FpCombo: `ShowList(false)`) và nuốt thông điệp. Con trỏ thật của runner không nằm trên danh sách, nên cú bấm gửi tới
ListBox bị bộ lọc hủy: đúng là danh sách đóng mà không chọn gì. Sửa lần cuối: đặt con trỏ thật lên tâm mục (ClientToScreen,
SetCursorPos, đọc lại bằng GetCursorPos, có giới hạn; mã 22 nếu con trỏ không tới), như người dùng di chuột tới mục, kiểm danh sách vẫn
mở, rồi mới gửi cú bấm như trước. Các kiểm tra sau đó không đổi.

**Run 46154793213** (release 46152658381, web 7643f854, builder e8e4982): **khớp**. HTKK 5.8.2 nhập XML web, driver chọn lại thuế
suất E30–E34 (đặt con trỏ lên mục rồi bấm), HTKK tính lại phụ lục và [22]–[32]; kết xuất khớp mọi lá thuế (103), stage
`declaration-import-tick-exported`. Ca vẫn không chặn phát hành (`releaseGate: false`); không còn sửa driver cho ca này. htkk_web
giữ tệp gốc byte-identical (`tests/fixtures/htkk-declaration-native-reexport/gtgt04-tt89-reduction-annex-m10-2026-htkk582`) và mở
phụ lục bằng `GTGT04_TT89_ANNEX_RELEASED = true`.

## HTKK 5.8.3 — bốn ca quan sát, không chặn phát hành (`htkkVersion` 5.8.3)

Theo `HTKK-5.8.3-IMPACT.md` §3. Nhà sản xuất `htkk_web` nhánh `work/htkk-583-phase2` (thiết kế trong
`scripts/generate-htkk-descriptor-reference.mjs`, ca sản xuất có `htkkVersion: '5.8.3'`).

| Ca | Adapter | Kỳ | Kiểm tra chính |
|---|---|---|---|
| `02NTNN-TT89-two-annexes-to-07-10-2026` | `02-ntnn-tt89-3.0.9` | 01/07/2026–07/10/2026 | cùng hợp đồng với ca 30/09/2026; đến ngày 07/10/2026 là ngày đầu tiên `CheckHLToKhaiTT80` (5.8.3) nhận cho mẫu TT89 (0718 trước đó) |
| `04NTNN-TT89-one-subcontractor-to-07-10-2026` | `04-ntnn-tt89-3.0.9` | 01/07/2026–07/10/2026 | như trên, ct6_ma = khóa CR49 của dòng 02-2 |
| `01NTNN-NCCNN-entry-part-II1-M10-2026` | `01-ntnn-nccnn-tt89-3.0.9-entry` | tháng 10/2026 | tích M8, chỉ gõ II-I (dòng 78); bảng II-II giữ dòng mẫu, sheet 86/88 = 0, `mucII_tong_*` = 0 |
| `01NTNN-NCCNN-entry-part-II2-M10-2026` | `01-ntnn-nccnn-tt89-3.0.9-entry` | tháng 10/2026 | tích M8, chỉ gõ II-II (dòng 86); bảng II-I giữ dòng mẫu, sheet 78/80 = 0 |

Hai ca Y8 dùng `HtkkDeclarationCasePlans.Entry` với các dòng của bảng còn lại bị bỏ. Trên 5.8.2 hai ca này sẽ dừng ở
`checkTKChinh` (E_13 dòng mẫu của bảng trống); trên 5.8.3 bảng trống được bỏ qua khi bảng kia có dữ liệu. Web chỉ kiểm theo
5.8.3 khi nhà sản xuất truyền `htkkRules: '5.8.3'`; ứng dụng vẫn giữ quy tắc 5.8.2.

Chưa có ca từ chối: khuôn khổ native chỉ có ca chạy tới kết xuất, chưa có ca khẳng định một thông báo của hộp kỳ (0718/0719).
Ca nhận ở mốc 06/10/2026 của C9/D6 chưa thêm được: engine web (Menu.xml 5.8.1/5.8.2) vẫn chặn đến ngày sau 01/10/2026 nên
nhà sản xuất không tạo được tệp; cần đổi quy tắc web, việc này để sau khi các ca trên khớp.


## 01/GTGT TT89 (Z5, 3.0.9) — các ca quan sát, không chặn phát hành, chỉ có trên HTKK 5.8.4 (`htkkVersion` 5.8.4)

Nhà sản xuất `htkk_web` nhánh `work/gtgt01-tt89` (thiết kế trong `scripts/generate-htkk-descriptor-reference.mjs`, ca sản xuất
`gtgt01-tt89-*` của `scripts/generate-htkk-declaration-reference.mjs` với `htkkVersion: '5.8.4'`). Menu Z5 (`Gtgt01TT89`,
maTKhai 2032, KieuKy 19 = `SetLayoutToKhaiThangQuy`, Validity từ 01/10/2026, không EndDate) chỉ có trong Menu.xml 5.8.4, ngay
sau D1 trong nhóm 101_1: menu 101 → 101_1 → Z5. Kế hoạch biên dịch ghim `01_GTGT_TT89_309.xls` (`5370eb12…4585`),
`01_GTGT_TT89_309.xml` (`ba968344…638a`) và `Validate/01_GTGT_TT89_309.xsd` (`8481f7c9…da19`) của bộ cài 5.8.4 (baseline
`htkk-oracle-baselines.json` 5.8.4); web công bố XSD đó dưới cùng tên. `CheckToKhaiBatDauCoHieuLuc` (Z5 trong danh sách 5.8.4) từ
chối tháng trước 10/2026 và quý trước 4/2026. Hộp kỳ để nguyên "Hoạt động sản xuất kinh doanh thông thường" (TieuMucHachToanVal 00,
tiểu mục 1701) và CQT quản lý (0611 từ chối CQT khác với hoạt động 00). Không kèm phụ lục.

| Ca | Kỳ | Kiểm tra chính |
|---|---|---|
| `01GTGT-TT89-zero-M10-2026` | tháng 10/2026 | mọi chỉ tiêu 0; `ct*_Cqt` = 0, `ct*_Ghichu` rỗng, `ct32b` = 0 |
| `01GTGT-TT89-sale10-M10-2026` | tháng 10/2026 | [32] 1.000.000, [33] 100.000 → [27] 1.000.000, [36] = [40a] = [40] 100.000 |
| `01GTGT-TT89-quarter-Q4-2026` | quý 4/2026 | mua vào 200.000.000 / 20.000.000, 5% và 10%; [36] −10.000.000 → [41] = [43] 10.000.000 |
| `01GTGT-TT89-no-activity-M11-2026` | tháng 11/2026 | [21] = 1 (13 ô về 0, khóa), [22] 5.000.000, [38] 1.000.000 → [41] = [43] 6.000.000 |
| `01GTGT-TT89-full-M12-2026` | tháng 12/2026 | mọi ô nhập; [31] 5.000.001 và [33] 20.000.001 (làm tròn nửa xa số 0), [40a] 18.050.002, [40] 18.010.002 |
| `01GTGT-TT89-nq204-M12-2026` | tháng 12/2026 | kèm PL 204/2025/QH15 (adapter `01-gtgt-tt89-3.0.9-nq204`, sheet Menu 01_11 = sheet XLS 01_10, `PLuc/PL_NQ142_GTGT`): bảng I một dòng 50.000.000 / 4.000.000, bảng II hai dòng, (6) 2.000.001 (làm tròn nửa xa số 0); [32] = J9 300.000.025, [33] = R61 = ROUND([32] × 10% − [08] 6.000.001) = 24.000.002; 122 lá |
| `01GTGT-TT89-full-M10-2026` | tháng 10/2026 | bản tháng 10 của `-full-M12-2026` (cùng số liệu, cùng kết quả) |
| `01GTGT-TT89-nq204-M10-2026` | tháng 10/2026 | bản tháng 10 của `-nq204-M12-2026`; tiêu đề và thuế suất PL 204 như tháng 12 (năm 2026) |
| `01GTGT-TT89-pl016-cssx-M10-2026` | tháng 10/2026 | kèm PL 01-6/GTGT (CSSX) (adapter `01-gtgt-tt89-3.0.9-pl016-cssx`, sheet Menu 01_6 = sheet XLS 01_6_GTGT_CSSX, `PLuc/Pluc_01_6_GTGT_CSSX`): [30] 400.000.000, [32] 600.000.000, [06] 50.000.000, [07] 900.000.000; ba dòng Hải Phòng, Thái Nguyên, Hải Phòng (dòng 3 chọn CQT cấp cục 10300); nhánh công thức: [17] 5.000.002 / 3.000.002 / 1 (làm tròn nửa xa số 0), [18] 5.000.003 / 3.000.002, [19] 8.000.005, [20] 41.999.995; 165 lá |
| `01GTGT-TT89-pl016-cssx-ratio-M10-2026` | tháng 10/2026 | như trên, nhánh tỷ lệ của `TinhCot_17_21_Pl_01_6CSSX` (Σ công thức [17] 83.333.333 > [06] 70.000.001): [17] = 0, [21] 30.000.000 / 15.000.000 / 3.333.333, [22] 33.333.333 / 15.000.000, [23] 48.333.333, [24] 21.666.668; [30] 2 tỷ, [32] 6 tỷ, [07] 7 tỷ; 165 lá |
| `01GTGT-TT89-pl016-dtvt-M10-2026` | tháng 10/2026 | kèm PL 01-6/GTGT (ĐTVT) (adapter `01-gtgt-tt89-3.0.9-pl016-dtvt`, sheet Menu 01_6_2 = sheet XLS 01_6_GTGT_DVVT, `PLuc/Pluc_01_6_GTGT_DVVT`): [32] 600.000.000, [06] 30.000.000, [07] và [14] khóa ở 0; [17] 4.000.001 / 3.000.002 / 1, [18] 4.000.002 / 3.000.002, [19] 7.000.004, [20] 22.999.996; 165 lá. Mỗi dòng mang mã quận/huyện (`ct11_huyen_ma` 10309 Quận Đồ Sơn / 21501 Thành phố Thái Nguyên): `checkPL1_6` đọc cột R, trên sheet ĐTVT là mã huyện (cột F ẩn, khóa); bản đầu không có nên HTKK 5.8.4 / 5.8.5 báo 0016 ở E22:E24 (run 45264873351, 45264897479) |
| `01GTGT-TT89-other-province-M10-2026` | tháng 10/2026 | hoạt động khác tỉnh [09]–[11] (adapter `01-gtgt-tt89-3.0.9`, không phụ lục): hồ sơ thuộc CQT 82500, hộp kỳ Hải Phòng 103 / Phường Đồ Sơn 10309019 / CQT 82500; Header [09] `ct09`, [10] `ct10`, [11a] `DiaChiHDSXKDKhacTinhNDTSC/ct11a_phuongXa_*`, [11c] `ct11c_tinhTP_*`; [32] 200.000.000, [33] 20.000.000; 104 lá. Chưa chạy được: xem đoạn dưới |
| `01GTGT-TT89-pl018-5pct-M10-2026` | tháng 10/2026 | kèm PL 01-8/GTGT (5%) (adapter `01-gtgt-tt89-3.0.9-pl018-5pct`, sheet Menu 01_9 = sheet XLS 01_8_2, `PLuc/Pluc_01_8_2_GTGT`; HTKK 5.8.5): [42] 300.000.000 với W19 = 1 (Header B199); bảng 1 một dòng Từ tháng – Đến tháng 10/2026, trường hợp 010901, [5] 300.000.000; một hóa đơn 305.000.000 tiền thuế; mục 3 W251 100, W277 = W278 300.000.000; hoàn trả trực tiếp 300.000.000; 336 lá |
| `01GTGT-TT89-pl018-xk-M10-2026` | tháng 10/2026 | kèm PL 01-8/GTGT (Xuất khẩu) (adapter `01-gtgt-tt89-3.0.9-pl018-xk`, sheet Menu 01_8 = sheet XLS 01_8_1, `PLuc/Pluc_01_8_1_GTGT`; HTKK 5.8.5): [29] 3.000.000.000, [42] 300.000.000 với U19 = 1; trường hợp 010103; bảng 2.3 không có tờ khai hải quan (D161), loại hình 03, ngành nghề 4610, nước nhập khẩu JP; mục 3 W252 100, W284 = W288 300.000.000; 397 lá |
| `01GTGT-TT89-pl018-gt-M10-2026` | tháng 10/2026 | kèm PL 01-8/GTGT (Giải thể, phá sản) (adapter `01-gtgt-tt89-3.0.9-pl018-gt`, sheet Menu 01_10 = sheet XLS 01_8_3, `PLuc/Pluc_01_8_3_GTGT`; HTKK 5.8.5): [42] 300.000.000 với X19 = 1; [5] AF47 = 01!L82; quyết định giải thể số/ngày 20/10/2026; trường hợp 010601; bảng 2.3 như bản xuất khẩu; 248 lá |
| `01GTGT-TT89-pl012-M10-2026` | tháng 10/2026 | kèm PL 01-2/GTGT (adapter `01-gtgt-tt89-3.0.9-pl012`, sheet Menu 01_2 = sheet XLS 01_2, `PLuc/PLuc_01_2_GTGT`; HTKK 5.8.5): [32] 2.000.000.000, [33] 200.000.000, [40] 200.000.000; nhà máy 1 [10] 100.000.001, hai dòng 50% / 50% (Hà Nội loại 01, Hải Phòng loại 02) nên [12] 50.000.001 hai dòng; nhà máy 2 [10] 30.000.000, 33,33% / 66,67% (Thái Nguyên, Hải Phòng với CQT cấp cục 10300): 9.999.000 / 20.001.000; [13] 130.000.001, [14] 130.000.002; 174 lá |
| `01GTGT-TT89-pl017-M10-2026` | tháng 10/2026 | kèm PL 01-7/GTGT (adapter `01-gtgt-tt89-3.0.9-pl017`, sheet Menu 01_7 = sheet XLS 01_7, `PLuc/Pluc_01_7_GTGT`; HTKK 5.8.5): [32] 2.000.000.000; [08a] 1.000.000.002, [08b] 100.000.001; trụ sở chính [12] 200.000.000, hai chi nhánh 100.000.000; [13] 500.000.001 / 250.000.001 / 0 (nửa xa số 0; dòng chi nhánh thứ hai do HTKK thêm khi nhập XML vẫn chia cho dòng 65 trống), [17] 750.000.002; [14] 50.000.001 / 25.000.000 / 0, [18] 75.000.001; 127 lá |
| `01GTGT-TT89-pl017-dvvt-M10-2026` | tháng 10/2026 | kèm PL 01-6/GTGT (ĐTVT) của `01GTGT-TT89-pl016-dtvt-M10-2026` và PL 01-7/GTGT như ca trên (adapter `01-gtgt-tt89-3.0.9-pl017-dvvt`; HTKK 5.8.5): [32] 300.000.000 < Σ [15] 350.000.175, nên B58 chỉ im khi T19 = 1; 188 lá |
| `01GTGT-TT89-pl017-one-branch-M10-2026` | tháng 10/2026 | W17: PL 01-7/GTGT với trụ sở chính và đúng một chi nhánh (adapter `01-gtgt-tt89-3.0.9-pl017`; HTKK 5.8.5; không chặn, chưa chạy): [32] 2.000.000.000; [08a] 1.000.000.002, [08b] 100.000.001; trụ sở [12] 300.000.000, chi nhánh 100.000.000; nhập XML không thêm dòng chi nhánh nào nên mọi dòng chia cho [16] 400.000.000: [13] 750.000.002 / 250.000.001 (cả hai nửa xa số 0), [17] 1.000.000.003 > [08a]; [14] 75.000.001 / 25.000.000, [18] 100.000.001; 121 lá |
| `01GTGT-TT89-pl018-5pct-tables-M10-2026` | tháng 10/2026 | như `01GTGT-TT89-pl018-5pct-M10-2026` (adapter `01-gtgt-tt89-3.0.9-pl018-5pct`; HTKK 5.8.5), thêm một dòng danh sách tờ khai điều chỉnh (`DsTKTangGiam`), một dòng tờ khai có bổ sung (`DsTKCoBS`, ngày CQT tiếp nhận) và một dòng bù trừ (`BuTruChoKhoanPNop`, tiểu mục 1701, [7] 10.000.000): AL357 10.000.000, N359 290.000.000; 337 lá |
| `01GTGT-TT89-pl018-xk-tables-M10-2026` | tháng 10/2026 | như `01GTGT-TT89-pl018-xk-M10-2026` (adapter `01-gtgt-tt89-3.0.9-pl018-xk`; HTKK 5.8.5), thêm hai danh sách (kiểu kỳ "Quý") và một dòng bù trừ loại kỳ Q, [7] 50.000.000, [8] 5.000.000: N359 245.000.000; 397 lá |
| `01GTGT-TT89-pl018-gt-offset-M10-2026` | tháng 10/2026 | như `01GTGT-TT89-pl018-gt-M10-2026` (adapter `01-gtgt-tt89-3.0.9-pl018-gt`; HTKK 5.8.5), thêm một dòng bù trừ loại kỳ D (15/09/2026), [7] 20.000.000, [8] 5.000.000: N359 275.000.000 (01-8/3 không có danh sách tờ khai); 248 lá |
| `01GTGT-TT89-pl018-5pct-tables-rows-M10-2026` | tháng 10/2026 | W21: như `01GTGT-TT89-pl018-5pct-tables-M10-2026` (adapter `01-gtgt-tt89-3.0.9-pl018-5pct`; HTKK 5.8.5; không chặn, chưa chạy), bảng điều chỉnh ba dòng, bảng có bổ sung hai dòng, bù trừ ba dòng (loại kỳ M, Q, D): Q305 5.000.000, W305 1.500.000, W321 1.000.000, Z321 500.000, AL362 45.000.000, AO362 5.000.000, N364 250.000.000; 404 lá |
| `01GTGT-TT89-pl018-xk-tables-rows-M10-2026` | tháng 10/2026 | W21: như `01GTGT-TT89-pl018-xk-tables-M10-2026` (adapter `01-gtgt-tt89-3.0.9-pl018-xk`; HTKK 5.8.5), mỗi bảng hai dòng: Q304 4.000.000, W304 3.000.000, W320 1.000.000, Z320 2.000.000, AL360 80.000.000, AO360 5.000.000, N362 215.000.000; 435 lá |
| `01GTGT-TT89-pl018-gt-offset-rows-M10-2026` | tháng 10/2026 | W21: như `01GTGT-TT89-pl018-gt-offset-M10-2026` (adapter `01-gtgt-tt89-3.0.9-pl018-gt`; HTKK 5.8.5), bù trừ ba dòng (loại kỳ D, M, Q): AL359 35.000.000, AO359 10.000.000, N361 255.000.000; 290 lá |

Hai ca tháng 12/2026 có `notBefore` 2026-12-01: `frmHTKKPeriod.CheckPeriod` (HTKK.exe 5.8.4) từ chối năm lớn hơn
`DateTime.Today.Year` hoặc tháng lớn hơn `DateTime.Today.Month` (0044 "Kỳ tính thuế không được lớn hơn kỳ hiện tại"), nên tháng
12/2026 chạy được từ 01/12/2026; trước đó dispatch bỏ qua, không ghi status.

Oracle độc lập: `GTGT01_TT89_INPUTS` / `gtgt01_tt89_expected` (Decimal, công thức XLS sheet 01 và `CellChange_0`,
`XuLyCheckboxCt21` của `Gtgt01TT89Nckt309`), kiểm mọi lá thuế của `CTieuTKhaiChinh` trong XML web; kiểm XML trên bản HTKK kết xuất
lại là 24 lá trong kế hoạch biên dịch, kiểm ô là J58, L58, J65, L65, L69, L78, L80, L81, L83. 104 lá mỗi ca.
Ca PL 204/2025/QH15: `GTGT01_TT89_NQ204` / `gtgt01_tt89_nq204_expected` tính lại mọi lá của `PL_NQ142_GTGT` (hai bảng, tổng, [09])
và [32]/[33] theo `CellChange_9` → `TinhLaiChiTieu32_TK`, `TinhCt33TrenToKhai`; kiểm ô thêm V19, R61 và F20, D22, F22, G31, D33, G33,
D36 của sheet 01_10 (hai dòng bảng II đẩy dòng tổng xuống 33 và [09] xuống 36). Hộp kỳ tích phụ lục "PL 204/2025/QH15".
Ca PL 01-6/GTGT: `GTGT01_TT89_PL016` / `gtgt01_tt89_pl016_expected` tính lại (Decimal) mọi lá của `Pluc_01_6_GTGT_CSSX` /
`_DVVT`: [16] = [14] + [15], [17] = ROUND([14] × 1%) + ROUND([15] × 2%), nhánh [17]/[21] của CSSX, bảng cộng theo tỉnh theo thứ tự
xuất hiện, [19]–[24]. Theo htkk_web `data/htkk-01-gtgt-tt89-annex16-contract.json`, file điều khiển, mẫu kết xuất, XSD, công thức dòng
và IL của các hàm 01-6 trùng D1 (HTKK 5.8.2, các ca annex16 đã khớp); khác ở Z5: cột H (Chi cục Thuế khu vực) bị ẩn nên sau khi nhập
không chọn lại gì; danh sách CQT cột I theo xã (cấp cục của CQT xã, CQT xã, 82500, 82700); `checkPL1_6` thêm E_125 (tỉnh của dòng
khác `maTinhNNT`), nên các dòng không ở Hà Nội. Kiểm ô: R19/S19 = 1, R20/S20, U20, J58, L58, L80 và các ô [17]/[21] dòng 22:24, [18]/[22]
dòng 29:30, [19]/[23] dòng 35, [20]/[24] dòng 36 (ba dòng bảng 1 và hai dòng bảng theo tỉnh đẩy các dòng xuống). Hộp kỳ tích phụ lục
"01-6/GTGT (CSSX)" hoặc "01-6/GTGT (ĐTVT)". Câu hỏi cho lần chạy: nhập XML có giữ CQT cấp cục 10300 của dòng 3 không; tên tỉnh của
bảng theo tỉnh (`ct18_tinh_ten`) có là tên tỉnh như D1 không.
Ca PL 01-8/GTGT (5%) (htkk_web `lib/htkk-gtgt01-tt89-annex18.ts`, nguồn ghim `data/htkk-01-gtgt-tt89-annex18-contract.json`): chạy trên
HTKK 5.8.5 vì web theo Header 5.8.5 (B155, B158 thành hằng 1; B235, B237 mới: trường hợp W47 và từ kỳ N47 bắt buộc); các hàm
`Gtgt01TT89Nckt309` của sheet giống 5.8.4. Oracle độc lập `GTGT01_TT89_PL018` / `gtgt01_tt89_pl018_expected`: các cột kỳ ẩn của bảng 1
theo `GeneralFunctions.SetPeriodInfoCustomColumns` (loại kỳ, từ/đến ngày, từ/đến tháng của từ kỳ và đến kỳ), dòng hóa đơn, tổng [11],
32 dòng mục 3 theo công thức XLS (ct3 "0", ct5 rỗng như mẫu), hoàn trả trực tiếp và mã ngân hàng; dòng `DsFileDk/CTietDsFileDk` của
mẫu không được ghi. Kiểm ô: 01 W19, L81, L82, L83 và 01_8_2 AF47, AI128, W251, W271, W277, W278, N359. Hộp kỳ tích phụ lục
"01-8/GTGT (5%)". Câu hỏi: nhập XML có giữ nguyên các cột kỳ ẩn (HTKK chỉ ghi chúng khi đổi ô, `CellChange_7`) và bỏ dòng file đính
kèm như web không.

Ca PL 01-8/GTGT (Xuất khẩu) và (Giải thể, phá sản): cùng oracle `gtgt01_tt89_pl018_expected` (khóa `sheet` của `GTGT01_TT89_PL018`),
thêm các danh sách bảng 2.3 (`nntKhongCoTKHQ`, loại hình, ngành nghề, nước nhập khẩu), mục 3 của 01_8_1 theo công thức của sheet đó
(W248–W288, 42 dòng), quyết định giải thể của 01_8_3 và dòng `CTietDsFileDk` rỗng id `ID_1` mà XSD hai sheet này bắt buộc (bản 5% bỏ
dòng đó). Kiểm ô: 01 U19 hoặc X19, L81, L82, L83 và AF47, AI128, N359 (xuất khẩu thêm W252, W280, W284, W288). Câu hỏi: HTKK có ghi dòng
file đính kèm rỗng như web không.

Ca PL 01-2/GTGT (htkk_web `lib/htkk-gtgt01-tt89-annex12.ts`, nguồn ghim `data/htkk-01-gtgt-tt89-annex12-contract.json`): bảng lồng nhau,
nhóm `TenNhaMay` (tên, mã số thuế, [10] của nhà máy) chứa các dòng `DiaBanPhanBo` (loại chỉ tiêu, tỉnh, xã, CQT quản lý, [11]). Các hàm
`checkPL1_2`, `CellChange_1`, `TinhLaiTongCot10_12_PL01_2` và phần 01-2 của `FinishImportXML` giống D1 của 5.8.2 (ca `annex12` đã khớp);
khác ở Z5: X44 = ROUND(U44 × AO44 / 100, 0) (D1 không làm tròn) nên [14] cộng các dòng đã làm tròn và lớn hơn [13] một đồng ở ca này;
lá `tenLoai` (tên DC_01) và `maLoai` thay `loai`, không còn `ct07_huyen_*`; cột P, R ẩn; CQT quản lý (control 9) theo
`loadCqtCapChiCucTheoDiaBanXa(mã xã)`. Hàm của sheet giống nhau ở 5.8.4 và 5.8.5; ca chạy trên 5.8.5. Oracle độc lập `GTGT01_TT89_PL012` /
`gtgt01_tt89_pl012_expected` (Decimal, làm tròn nửa xa số 0): [12] từng dòng, [11] của nhà máy hai chữ số, [10] dòng và [12] nhà máy 0,
[13], [14]; nhóm đứng trước `ct13`, `ct14` (`InsertExportTableNode`, nhánh D1/Z5). Kiểm ô: 01 P19 = 1, J58, L58, L80; 01 P20, U20 và
01_2 AJ7 = 0. Hộp kỳ tích phụ lục "01-2/GTGT". Câu hỏi: kết xuất lại có giữ [12] 50.000.001 (ROUND) và [14] 130.000.002 không; nhập
XML có giữ CQT cấp cục 10300 của dòng 2.2 không.

Sau khi HTKK nhập XML, ba ô công thức P20 = IF(P19=1, 01_2!X46), U20 = P20 + R20 + S20 và 01_2!AJ7 = T46 vẫn là 0 (run 46107139838:
`declarationCellZeroMask` 70 sau thời gian chờ có giới hạn). Run 46112620593 có chẩn đoán không giá trị (`declarationAnnex12*`): nhánh
nhập thường (`TaiDuLieuRatLon` khác "1", mask 45), hai nhà máy hai dòng (290), dòng nhà máy đúng là dòng các hàm tổng đọc (63), AG mọi
dòng và X = ROUND(U × AO / 100) mọi dòng; ô ct13/ct14 nằm dưới các dòng đã nhập và bằng tổng của sheet (3987: bit 256, 512, 16),
còn AJ7 và P20 không trỏ tới chúng (bit 32, 64 tắt) và vẫn 0. Mặt nạ ô của run này lấy sau một lần sửa gốc [10] của nhà máy 1 thành 0
(probe sau lỗi, thiếu khóa `declarationEntryBusy` nên chạy lại pha nhập qua vòng thông điệp của SendKeys; đã bỏ): HTKK tính lại
[13]/[14] đúng (CellChange_1, nhánh T) nhưng ba ô công thức vẫn 0. Vậy khi nhập, HTKK chèn dòng mà không dời tham chiếu của AJ7/P20: kế
hoạch kiểm 0 ở ba ô đó như HTKK, còn [13]/[14] do so cả cây bản kết xuất lại (lá ct13, ct14) quyết định. HTKK không áp B66/B78 cho
01-2 vừa nhập; ứng dụng vẫn áp như khi nhập phụ lục trên HTKK.

Ca PL 01-7/GTGT (htkk_web `lib/htkk-gtgt01-tt89-annex17.ts`, nguồn ghim `data/htkk-01-gtgt-tt89-annex17-contract.json`; cổng
`GTGT01_TT89_PL017_RELEASED` tắt): sheet không có hàm riêng (`ClearData_5`, `Refresh_5` chỉ gọi `SetCoPhuLucHayKhong`, 01!T19 = 1); [13]
G = IF(E65 = 0, 0, ROUND($H$38 × E / E65, 0)), [14] H với $H$40, [16]–[18] là tổng cột. Oracle độc lập `GTGT01_TT89_PL017` /
`gtgt01_tt89_pl017_expected` (Decimal, nửa xa số 0): [08a], [08b], `TruSoChinh`, `ChiNhanh/ChiTietChiNhanh` (id ID_n), [16]–[18] theo thứ tự
mẫu. Kiểm ô: 01 T19 = 1, J58, L58, L80; 01_7 H38, E59, G59, H59 (dòng trên bảng chi nhánh, không đổi chỗ khi thêm dòng). Ca kèm 01-6 ĐTVT
kiểm thêm 01 S19 = 1 và N35, N36 của sheet ĐTVT. Câu hỏi: kết xuất lại có giữ [13] 250.000.001 và [17] 1.000.000.003 > [08a] không; với
T19 = 1 HTKK có bỏ B58 (Σ [15] > [27]) như htkk_web đọc không. Trả lời (release 47034352482, cả ba ca kể cả KHBS): B58 im, cấu trúc
khớp, nhưng HTKK ghi [13] = [14] = 0 cho chi nhánh thứ hai. Khi nhập XML, `GeneralFunctions.BindDataToSviewFromTable` lấy công thức mẫu
của dòng 63 (`CreateTeamplateFormulaAllCols`, `FormulaToTemplate` chỉ đổi số dòng của chính nó thành ###) rồi `AddRows`; các dòng thêm
nhận `SetFormulaNextRow` nên vẫn chia cho E65 cũ, sau khi chèn là dòng ngăn trống (hai chi nhánh) hoặc chi nhánh thứ ba (từ ba chi nhánh).
Oracle và htkk_web đã theo cách này; ca KHBS ghim lại bản web 9374 byte. Ca W17 `01GTGT-TT89-pl017-one-branch-M10-2026` (htkk_web cổng `GTGT01_TT89_PL017_SINGLE_BRANCH_RELEASED`, tắt) chỉ có một chi
nhánh: không có dòng nào do HTKK thêm, nên mọi dòng chia cho [16]; kiểm ô 01_7 E59 300.000.000, G59 750.000.002, H59 75.000.001. Khớp thì
htkk_web có thể mở 01-7 cho đúng dạng một chi nhánh, từ hai chi nhánh vẫn lập bằng HTKK. Chưa có ca KHBS tương ứng. Hộp kỳ tích "01-7/GTGT" (hồ sơ MST 10 chữ số; MST khác 10 ký tự thì HTKK
khóa dòng này).

Ca bảng danh sách tờ khai và bù trừ của PL 01-8/GTGT (W14; htkk_web `lib/htkk-gtgt01-tt89-annex18-tables.ts`, nguồn ghim
`data/htkk-01-gtgt-tt89-annex18-tables-contract.json`; cổng `GTGT01_TT89_PL018_LISTS_RELEASED`, `GTGT01_TT89_PL018_OFFSET_RELEASED` tắt):
01_8_2 có #6 `DsTKTangGiam` (dòng 301, tổng Q303/W303), #7 `DsTKCoBS` (dòng 316, tổng W318/Z318), #8 bù trừ (dòng 355, tổng AL357/AO357);
01_8_1 có #13/#14 và #15; 01_8_3 chỉ có #13 bù trừ. N359 = AF47 − AL357 − AO357 là `soTienHoan`. Oracle độc lập `GTGT01_TT89_PL018`
(bảng `PL018_TABLES`) đưa thêm các lá danh sách, `tong_ct4_TKTangGiam`/`tong_ct5_TKTangGiam`, `tong_ct5_TKCoBS`/`tong_ct6_TKCoBS`,
`CTietBuTru`, `tongCot7`/`tongCot8`. Kiểm ô: Q303, W303, W318, Z318, AL357, AO357, N359. Mỗi bảng chỉ một dòng: htkk_web chưa dời ô tĩnh
dưới một bảng động 01-8 khi bảng có nhiều dòng (lỗi có sẵn, ghi ở NGHIEP-VU). Câu hỏi chỉ ca native trả lời: HTKK có giữ ct1_tenKieuKy
gõ tay và để ct1_maKieuKy rỗng không; ngày tiếp nhận (ct4) ghi yyyy-MM-dd; mã/tên tỉnh, xã, CQT, tiểu mục của bù trừ và BF:BI rỗng khi
kết xuất lại; kỳ theo mặt nạ của loại kỳ; checkPL_8_2 (E_233) có im không.

Ca nhiều dòng (W21; cổng `GTGT01_TT89_PL018_TABLES_MULTI_ROW_RELEASED` tắt; nguồn ghim `rowInsertion` trong
`data/htkk-01-gtgt-tt89-annex18-tables-contract.json`): khi nhập XML, `WinDoWorkEvent.ProcessXMLNode` thêm N − 1 dòng dưới dòng mẫu của
từng bảng (dòng bằng giá trị mặc định thì bỏ qua) rồi dời siêu dữ liệu bằng `IncrementFooter`, `HTKKCMCTableInfo.Increment`,
`HTKKCMCSheetInfo.IncrementStaticCell`. Menu.xml đánh `TaiDuLieuLon="1"` cho 01_8, 01_9, 01_10 nên lưới đi qua
`WinSpreadProcess.ProcessingLargeDataOnSpread` → `InsertTableRowsSpreadFormLargeData` (`SheetView.AddRows`); MapTaiDuLieuLon.xml không có
Z5. Dòng mẫu 301/316/355 không có công thức nên không có lỗi công thức cũ như 01-7 (W13/W17); tổng SUM nở theo số dòng và mọi ô tĩnh bên
dưới dời xuống, nên kiểm ô ghi theo hàng đã dời. Câu hỏi chỉ ca native trả lời: kiểm tra Header có theo ô đã dời không; STT bù trừ từ dòng
thứ hai; thứ tự dòng khi nhập rồi kết xuất lại.

Ca hoạt động khác tỉnh (htkk_web `lib/htkk-gtgt01-tt89-other-province.ts`, nguồn ghim ở `data/htkk-01-gtgt-tt89-other-province-contract.json`):
`Gtgt01TT89Nckt309.AutoBindData_0` gọi `GeneralFunctions.ThayDoiTinhTheoCQT2Cap`; khi `maTinhNNT` của hồ sơ (`GetHeaderInfo`, HEADER.xml)
khác tỉnh ở hộp kỳ, dòng 26–36 mở, [11c] D32/P32 nhận tên/mã tỉnh, [11a] D36/P36 tên/mã xã (rồi D32, D36 khóa lại); [09] B26 và [10]
H28 nhập tay, trống thì `CheckTinhTheoCQTDbhc` báo 0596. `btnDongY_Click` (D1, Z5, tiểu mục hạch toán 00) báo 0611 khi CQT quản lý
khác CQT của hồ sơ, nên tỉnh khác chỉ chọn được khi CQT của hồ sơ có trong danh sách HTKK đưa ra cho xã đó (82500, 82700). Oracle:
`GTGT01_TT89_OTHER_PROVINCE` / `gtgt01_tt89_header_expected` kiểm sáu lá Header của XML web đúng từng chữ; kiểm ô P32 = 103, P36 =
10309019 và các ô tổng như các ca Z5 khác; tên tỉnh, xã, [09], [10] trên bản HTKK kết xuất lại nằm trong phép so cả cây.
Hồ sơ và hộp kỳ theo ca: hai trường tùy chọn của registry (`htkk-native-cases.json`), kiểm bởi `htkk_case_geography.py`:
`taxpayerProfile` {`taxOfficeHead`, `taxOffice`} (Thuế tỉnh/CCT, CQT quản lý của hồ sơ; tỉnh, xã của hồ sơ vẫn 101 / 10129087) và
`periodLocation` {`province`, `ward`, `taxOfficeHead`, `taxOffice`} (cboTinh, cboXa, cboCQTCuc, cboCQTChiCuc). Thiếu trường thì
giữ giá trị cố định cũ (CQT 10100 / 10129; hộp kỳ 101 / 10129087 / 10100 / 10129), nên mọi ca khác chạy như trước. Chỉ ca khai
nhập XML (`declaration-web-import-inspect`, không phải ca gate) được mang; chỉ các địa bàn đã soát (tên theo danh mục HTKK, như
htkk_web `data/htkk-taxpayer-profile.json`) và CQT mà hai hàm nạp danh sách ghim trong `htkk-oracle-baselines.json` đưa ra:
`loadCqtCapCucTheoDiaBanXa(10309019)` cho 10300, 82500, 82700; `loadCqtCapChiCucTheoDiaBanXa` dưới 82500 chỉ có 82500 (dưới
10300 là 10300, 10309). Nên CQT quản lý 82500 ở Phường Đồ Sơn chỉ tới được qua CQT cấp cục 82500: ca này dùng hồ sơ 82500 / 82500
và hộp kỳ 103 / 10309019 / 82500 / 82500 (CQT quản lý của hộp kỳ phải bằng của hồ sơ, 0611). C# biên dịch cùng giá trị
(`HtkkDeclarationCasePlans.Geography`, `test_case_geography.py` giữ hai bên bằng nhau); `HtkkGuiReferenceAutomation.cs` chọn hai
combo CQT của hồ sơ và kiểm HEADER theo đó, `HtkkDeclarationWebImport.cs` chọn bốn combo hộp kỳ. Chưa chạy trên Windows: tên mục
combo (hồ sơ và hộp kỳ) của 82500 là "Chi cục Thuế doanh nghiệp lớn" theo danh mục, chưa thấy trên giao diện. Chưa dispatch;
`releaseGate: false`.

Câu hỏi cho lần chạy: HTKK 5.8.4 kết xuất `ct*_Cqt` là `0` (giá trị mẫu của ô khóa) và `ct*_Ghichu` rỗng như web không; nhập XML có
`ct21` = 1 thì `XuLyCheckboxCt21` (gọi từ `AutoBindData_0` với isBindData) có hỏi lại không; `ct22` khác P47 (0, không có tệp kỳ
trước) chỉ là cảnh báo Header B17; `ma_NganhNghe`/`ten_NganhNghe`/`tieuMucHachToan` = 00 / "Hoạt động sản xuất kinh doanh thông
thường" / 1701; quý 4 ghi `kyKKhaiTuThang`/`kyKKhaiDenThang` rỗng.

Chạy được khi baseline 5.8.4 có trên `main` của builder (`probe-htkk-windows.yml` chỉ chạy job trên `refs/heads/main`). Mỗi ca,
sau khi htkk_web release sinh input bất biến (`declaration-web-reference-gtgt01-tt89-*-input`):

```
gh workflow run probe-htkk-windows.yml --ref main \
  -f install_and_probe=true -f synthetic_login=true -f acknowledge_registration=true \
  -f runtime_host=clr2-x86-reference -f gui_automation=declaration-web-import-inspect -f htkk_version=5.8.4 \
  -f web_case_id=01GTGT-TT89-sale10-M10-2026 -f web_source_sha=<commit htkk_web main> -f web_artifact_commit=<commit input bất biến>
```

Status `htkk-native/gtgt01-tt89-*@htkk584`, nhánh kết quả `declaration-web-native-gtgt01-tt89-*-output-htkk584`.

Kết quả (21/11/2026, release run 44907866326 của web e8213c86, builder 16b1323): `zero-M10` run 44910694464, `quarter-Q4`
44910698528, `no-activity-M11` 44910700830 khớp 100/100 lá ngay lần đầu. `sale10-M10` 44910696369 lần đầu dừng ở
`declaration-export-command-invoking`: hai lần bấm Kết xuất đều trả về mà không mở hộp lưu, rồi luồng giao diện đứng 113 giây
(`declarationUiWaitMask` 1791, form hiện duy nhất là tờ khai); lần chạy lại duy nhất khớp 100/100. `full-M12-2026` 44910703016 bị hộp
kỳ từ chối với 0044 "Kỳ tính thuế không được lớn hơn kỳ hiện tại": tháng 12/2026 sau ngày chạy. Ca này chỉ chạy được từ tháng 12/2026,
hoặc đổi sang kỳ đã qua (đổi id ca ở cả hai repo). Trả lời các câu hỏi trên: với bốn ca đã khớp, HTKK 5.8.4 ghi `ct*_Cqt`, `ct*_Ghichu`,
ngành nghề, tiểu mục và kỳ quý như web (cây trùng).

## HTKK 5.8.4 và 5.8.5 — mỗi họ một ca, không chặn phát hành (21/11/2026)

Chạy tay trên `main` với `-f htkk_version=5.8.4` / `5.8.5`, nguồn web e8213c86 và input bất biến của release run 44907866326, builder
6ea218d (ghim workbook Y7 theo bản 5.8.4/5.8.5 và workbook Y8 theo 5.8.5, `htkk-oracle-baselines.json` `workbooks`). Mọi tệp kết
xuất gốc giữ ở nhánh private `-output-htkk584` / `-output-htkk585`; htkk_web giữ tệp gốc để mở nhập tệp 5.8.4, 5.8.5 theo menu.

| Ca | Menu | 5.8.4 run | 5.8.5 run | Lá |
|---|---|---|---|---|
| `01GTGT-sale10-M10-2026` | D1 | 44911476543 | 44911538957 | khớp tiền, tái xuất trùng byte |
| `03TNDN-profit20-Y2025` | N8 | 44911479251 | 44911541487 | 143 |
| `BCTC133-B01a-basic-Y2025` | A2 | 44911481932 | 44911544540 | 971 |
| `BCTC200-LT-basic-Y2025` | 78 | 44911484951 | 44911547724 | 566 |
| `05KK-withheld-Q3-2026` | L7 | 44911487585 | 44911550271 | 52 |
| `05KK-TT89-withheld-Q4-2026` | Z8 | 44911490180 | 44911553162 | 65 |
| `05QTT-two-employees-Y2025` | B9 | 44911493054 | 44911557068 | 158 |
| `02QTT-dependants-Y2025` | B8 | 44911496415 | 44911559954 | 126 |
| `01NTNN-two-contractors-M09-2026` | I9 | 44911499423 | 44911563232 | 70 |
| `03NTNN-no-rate-M10-2026` | J1 | 44911502742 | 44911566577 | 61 |
| `01TTS-individual-one-contract-Y2025` | G7 | 44911505925 | 44911569692 | 206 |
| `04GTGT-TT80-one-group-M09-2026` | D4 | 44911508934 | 44911572781 | 59 |
| `04GTGT-TT89-one-group-M10-2026` | Z3 | 44911512660 | 44911575715 | 70 |
| `01CNKD-TT50-310-pl01-three-groups-Q3-2026` | U5 | 44911515394 | 44911578517 | 295 |
| `01TCKT-310-hop-tac-kd-two-individuals-Q4-2026` | Y7 | 44911518734 | 44911608589 | 63 |
| `01TCKT-310-bds-three-lessors-M10-2026` | Y7 | — | 44911611604 | 78 |
| `01NTNN-NCCNN-entry-M10-2026` | Y8 | 44911522487 | 44911581343 | 103 |
| `01NTNN-NCCNN-entry-part-II1-M10-2026` | Y8 | 44911525960 | 44911585060 | 103 |
| `01NTNN-NCCNN-entry-part-II2-M10-2026` | Y8 | 44911528732 | 44911588097 | 103 |
| `01NTNN-NCCNN-occurrence-D20-10-2026` | Y8 | — | 44911591344 | 103 |
| `01NTNN-NCCNN-khbs-part1-M10-2026` | Y8 | — | 44911594616 | 265 |
| `01NTNN-NCCNN-khbs-lan2-M10-2026` | Y8 | — | 44911598224 | 223 |
| `01NTNN-NCCNN-khbs-part2-M10-2026` | Y8 | — | 44911601565 | không khớp: lệch đầu ở lá 155, phần 01-1/KHBS (mask 48), không giữ tệp (`XML_PRIVACY`) |
| `01NTNN-NCCNN-khbs-part1-nodate-M10-2026` | Y8 | — | 44911605612 | HTKK báo 0015 khi ghi tờ khai gốc (mục I thiếu ngày hợp đồng) |

Không ca nào chạy lại. Hai ca 5.8.5 không khớp đúng như dự đoán ở `HTKK-5.8.5-IMPACT.md` §6. Đợt trước trên web 77de126 (run
44904513876 đến 44904593610) khớp cùng 17 cây nhưng không giữ được tệp vì web main đổi giữa chừng (`STALE_SOURCE`); ca Y7 khi đó dừng
ở bước kiểm nguồn vì workbook 5.8.4 khác pin, đã sửa ở 6ea218d.

## HTKK 5.8.5 — ca quan sát ngày hợp đồng của 01/NTNN, NCCNN, không chặn phát hành (`htkkVersion` 5.8.5, chưa chạy)

Theo `HTKK-5.8.5-IMPACT.md` §3.1 và §8. Nhà sản xuất `htkk_web` (thiết kế `01NTNN-NCCNN-future-contract-M10-2026` trong
`scripts/generate-htkk-descriptor-reference.mjs`, ca sản xuất có `htkkVersion: '5.8.5'`, quy tắc `htkkRules: '5.8.5'`).

| Ca | Adapter | Kỳ | Kiểm tra chính |
|---|---|---|---|
| `01NTNN-NCCNN-entry-future-contract-M10-2026` | `01-ntnn-nccnn-tt89-3.0.9-entry` | tháng 10/2026 | các dòng của ca nhập tay, (4) ngày hợp đồng W78, W86 = 31/12/2027, số hợp đồng HD-GL-007, HD-GL-008; cùng kiểm sheet và XML với `01NTNN-NCCNN-entry-M10-2026` |

HTKK 5.8.4 chặn ngày hợp đồng không trước ngày hiện tại (E_36) khi ghi; `checkTKChinh` của 5.8.5 không còn kiểm ngày này. Ngày
31/12/2027 sau mọi ngày chạy dự kiến. Ứng dụng vẫn chặn (E36) cho tới khi ca này khớp và `HTKK585_Y8_CONTRACT_DATE_RELEASED` bật.
`NTNN_ROWS` của các ca Y8 nhập tay nay kiểm cả `ct4`.


## Quyết toán 2026 (W6) — ca năm 2026, quyết toán đến tháng 06 và ca "HTKK từ chối kỳ" (HTKK 5.8.5, không chặn phát hành)

### Ca năm 2026

Đọc tĩnh gói HTKK 5.8.5 đã ghim (HTKK.exe, TAX.HTKK.Business.dll, Menu.xml, Message.xml, InterfaceIni; không chạy gì):
`frmHTKKPeriod.CheckPeriod` chỉ từ chối năm lớn hơn `DateTime.Today.Year` (0063) và `CheckTuNgayDenNgay` chỉ từ chối từ ngày sau
hôm nay (0401), nên N8, A2, 78 nhận năm 2026 ngay từ 01/01/2026. 78 có `EndDate` 31/12/2026 (`CheckToKhaiHetHieuLuc`, đến ngày
sau EndDate mới bị từ chối): năm 2026 vẫn nhận, năm 2027 thì không. B9 (KieuKy 12) như B8: `CheckTuThangDenThang` từ chối đến
tháng 12/2026 trước 01/12/2026 (0471), nên ca năm 2026 của B9 có `notBefore` 2026-12-01. HTKK 5.8.4/5.8.5 không đổi tệp hay lớp
nào của N8, A2, 78, B9 (HTKK-5.8.4-IMPACT.md, HTKK-5.8.5-IMPACT.md), nên mẫu và phiên bản XML vẫn là 2.9.4 / 2.3.2 / 2.2.6 / 2.9.3.
Gõ năm 2026 vào hộp kỳ (mở ở `Now.Year - 1`) chạy `UpdatePeriodByVerSion`; với B9, `BindDataToPhuLucSpread` tích và khóa ba dòng
phụ lục rồi danh sách ẩn lại (B8 thì không, xem trên), nên kế hoạch ẩn danh sách phụ lục vẫn đúng.

| Ca | Menu | Kỳ | notBefore | Kiểm tra chính |
|---|---|---|---|---|
| `03TNDN-profit20-Y2026` | N8 | 01/01/2026–31/12/2026 | — | bản năm 2026 của `-Y2025` (thuế suất 20%), 147 lá |
| `03TNDN-rate15-Y2026` | N8 | như trên | — | C7 15% (DC_184), 147 lá |
| `BCTC133-B01a-basic-Y2026` | A2 | như trên | — | 975 lá; `ngayKy` là ngày kết xuất như bản 2025 |
| `BCTC200-LT-basic-Y2026` | 78 | như trên | — | 570 lá; năm 2026 còn trong `EndDate` 31/12/2026 |
| `05QTT-two-employees-Y2026` | B9 | năm 2026 | 2026-12-01 | nhánh 2026 của mẫu 2.9.3: 05-1!AY5 15.500.000, 6.200.000/tháng người phụ thuộc, BM24 5 bậc; [17] 297.600.000, [21] 182.400.000, [24] 12.240.000, [25] 2.760.000; MST người lao động 12 số (E_13 từ 2026) |
| `05QTT-dissolution-M06-2026` | B9 | 01/2026–06/2026, trường hợp 05 | — | `DM_TruongHopQuyetToan.xml` B9 05 `DongDenThang` 0: `CheckDongDenThangTheoQuyetToan` mở ô đến tháng (01 thì khóa ở 12/<năm>); driver chọn 05 trong `cboTruongHopQT` (`HtkkDeclarationCasePlans.SettlementCase`) trước khi gõ tháng; 05-1!AX5 = 6, [17] 148.800.000, [24] 11.120.000, [25] 880.000; `kyKKhaiDenThang` 06/2026 (`QTT05_MONTHS`) |

Hai ca 02/QTT năm 2026 có sẵn (`02QTT-dependants-Y2026`, `02QTT-refund-transfer-Y2026`) chạy từ 01/12/2026, không thêm ca.

### Ca "HTKK từ chối kỳ" (mode `period-refusal-observe`)

Ca kiểu mới của driver khai báo (`htkk_period_refusal_cases.py`, `test_period_refusal_cases.py`). Driver lưu hồ sơ giả lập, mở
menu, gõ kỳ, tích phụ lục như ca nhận cùng menu, bấm "Đồng ý" gốc rồi quan sát:

- **Đạt** khi HTKK hiện đúng một thông báo trước khi mở tờ khai, thông báo có id Message.xml đã duyệt (9999 khi câu là chuỗi cứng
  không có trong Message.xml) **và** đúng nguyên văn (`HtkkDeclarationCasePlans.RefusalMatched`: so sau Trim, hoặc sau khi gộp
  khoảng trắng), các ô kỳ giữ đúng kỳ đã gõ khi bấm Đồng ý, không mở sheet, không nhập, không kết xuất. Probe kiểm
  `declaration-period-original-message-rejected`, `declarationPeriodMatched`, `declarationAnnexMatched`, `periodConfirmInvoked`,
  `-not declarationSheetObserved`, `declarationPeriodRejectedMessageId` = id của `$HtkkDeclarationRefusalCases`,
  `declarationPeriodRefusalTextMatched`, không import/export.
- **Không đạt**: HTKK mở tờ khai (`declaration-period-refusal-not-observed`, dừng trước mọi kiểm tra sheet), thông báo khác, đúng id
  mà khác câu, kỳ gõ không khớp, hết giờ. Không có gì được giữ lại (bước giữ bản kết xuất báo `not-staged`).
- Đầu vào web không phải tờ khai: `period-refusal.xml` do `htkk_web scripts/generate-htkk-period-refusal-reference.mjs` ghi từ chính
  quy tắc kỳ của ứng dụng (`lib/htkk-period-end-rules.ts periodEndError`). Builder chỉ nhận đúng từng byte bản ghi mong đợi, nên
  câu ứng dụng hiện phải trùng câu HTKK; driver đọc lại bản ghi và so từng lá với kế hoạch biên dịch.

| Ca | Menu | Kỳ | Thông báo HTKK 5.8.5 | Nguồn |
|---|---|---|---|---|
| `01GTGT-TT80-refused-M01-2027` | D1 | tháng 01/2027 | 9999 "Tờ khai hiệu lực đến tháng 12/2026" | `btnDongY_Click` → `GeneralFunctions.CheckToKhaiHetHieuLuc` (D1 trong danh sách menu, EndDate 31/12/2026, nhánh KieuKy M), trước `CheckPeriod` nên trước 0044 |
| `01GTGT-TT80-refused-Q1-2027` | D1 | quý 1/2027 | 9999 "Tờ khai hiệu lực đến quý 4/2026" | như trên, nhánh KieuKy Q (`ConvertDateToQuarterYear`) |
| `02NTNN-TT80-refused-to-07-10-2026` | C9 | 01/01/2026–07/10/2026 | 0719 "Tờ khai hiệu lực đến ngày 06/10/2026" | `frmHTKKPeriod.CheckHLToKhaiTT80` (5.8.3–5.8.5) |
| `04NTNN-TT89-refused-to-06-10-2026` | Y1 | 01/07/2026–06/10/2026 | 0718 "Tờ khai hiệu lực từ ngày 07/10/2026" | như trên |

D1 chạy trên driver khai báo chỉ trong ca từ chối (menu 101 → 101_1 → D1, hộp kỳ có địa bàn và hoạt động như Z5); kế hoạch từ chối
không ghim workbook vì không mở sheet. Chưa chạy trên Windows.

## W5 — 01/TTS hợp đồng đã khai và kỳ lẻ ngày; 01/TCKT CQT nơi có bất động sản và tỷ lệ 0,5%/1,5% (không chặn phát hành, chưa chạy)

htkk_web `work/w5` (cờ `TTS01_DECLARED_CONTRACT_RELEASED`, `TTS01_PARTIAL_MONTH_RELEASED`, `TCKT01_PROPERTY_TAX_OFFICE_RELEASED`,
`TCKT01_DECIMAL_RATE_RELEASED`, đều tắt; producer `scripts/generate-htkk-declaration-reference.mjs`). Bộ đọc độc lập ở
`htkk_declaration_web_cases.py` (`tts_period_months`, `tts_expected`, `tckt_expected`), không dùng engine TypeScript.

| Ca | Adapter / oracle | Điều quan sát |
|---|---|---|
| `01TTS-declared-changed-Y2025` | `01-tts-tt40-2.8.3-bk1`, 5.8.2 | Hai hợp đồng đã khai (02, 03) mang mã của lần khai trước: `TinhMaHopDong` chỉ viết cho 01, `CheckSaiCauTrungMaHD` (E_23) nhận mã `10129_9999999997000_ngày_số`; mã giữ nguyên sau nhập XML và trên mọi dòng kỳ. |
| `01TTS-organization-declared-M10-2026` | `01-tts-tt40-2.8.3-bk2`, 5.8.2 | Tổ chức khai thay tháng 10/2026, hợp đồng 03 đã khai tháng 9: mã `10129_9999999997000_01092026_01` trên mọi dòng; [24] chỉ tháng 10. |
| `01TTS-mixed-declared-first-Y2025` | `01-tts-tt40-2.8.3-bk1`, 5.8.2 | Hợp đồng đã khai (02, mã 2023) đứng trước hợp đồng mới (01): `TinhMaHopDong` đánh số mã mới theo STT (`…_01042025_02`). |
| `01TTS-organization-declared-Q4-2026` | `01-tts-tt40-2.8.3-bk2` (thêm quý 4/2026), 5.8.2 | Tổ chức khai thay, 02 và 03 của hai cá nhân; [24] chỉ kỳ quý 4 của cá nhân thuộc diện nộp. |
| `01TTS-partial-months-Y2025` | `01-tts-tt40-2.8.3-bk1-tick`, 5.8.2 | Kỳ lẻ ngày mã 2, 6.1, 6.2, 4, 5 và 7 (`TinhTongGiaTriHD`, `CellChange_1`). |
| `01TTS-organization-partial-month-M10-2026` | `01-tts-tt40-2.8.3-bk2-tick`, 5.8.2 | 01-2/BK-TTS (`CellChange_2`), mã 6.1, 1, 6.2; AK = Math.Round(65.806.451,5) = 65.806.452. |
| `01TTS-organization-partial-months-Q4-2026` | `01-tts-tt40-2.8.3-bk2-tick`, 5.8.2 | 01-2/BK-TTS, mã 2, 4, 6.1; AI = Math.Round(2,87) = 3. |
| `01TCKT-310-rate-half-percent-Q4-2026` | `01-tckt-tt89-3.1.0-bk1`, 5.8.2 | Chỉ nhóm 01 (0,5%), thuế tròn đồng: I = 200.000.000 × 0,5% = 1.000.000; hỏi ct06_tyLe 0,005 ở 2 chữ số là 0.01 (ra xa số 0, ứng viên) hay 0 (về số chẵn). |
| `01TCKT-310-bds-other-province-M10-2026` | `01-tckt-tt89-3.1.0-bk2-585`, 5.8.5 | `periodLocation` 103 / 10309019 / 10300 / 10309: hộp chọn kỳ 5.8.5 đặt CQT nơi nộp theo xã nơi có bất động sản; kết xuất `maCQTNoiNop` 10309 (hồ sơ vẫn 10129). Y7 không có kiểm 0611 (chỉ D1, Z5); 0688 từ chối CQT cấp cục (`htkk_case_geography.py`). |
| `01TCKT-310-rates-midpoint-Q4-2026` | `01-tckt-tt89-3.1.0-bk1`, 5.8.2 | Nhóm 01 (0,5%) và 04 (1,5%): web ghi ct06_tyLe 0.01 / 0.02 (văn bản ô số 2 chữ số, ra xa số 0 — ứng viên); I = ROUND(H × K) ở điểm giữa. Cây khớp thì quy tắc đúng; lệch thì dấu hiệu `declarationTreeFirstTextShape` chỉ lá đầu. |

Ba ca kỳ lẻ ngày chạy chế độ `web-xml-import-tick-reexport`: `FinishImportXML` của G7 không tính lại, nên sau khi nhập, kế hoạch
`ImportTick` gõ lại giá 1 tháng (AE) của một dòng kỳ mỗi hợp đồng trên sheet bảng kê, 1 rồi giá trong tệp, để FarPoint phát Change
hai lần và `CellChange_1/2` tính lại cả hợp đồng. Dạng sửa mới `number|sheet|cell|value` (`HtkkDeclarationTickPlan`): sheet khác 01,
kích hoạt bằng nhấp thật vào tab như các sửa combo (`DeclarationTickActivate`), rồi cùng đường editor gốc như sheet 01. Chỉ ghim
đường editor của HTKK.exe (bộ ghim của 03/NTNN: `winFpSpread_CellChange`, `winFpSpread_EnterCell`, `WinDoWorkEvent.CellChange`); phương
thức nghiệp vụ G7 là điều ca quan sát.

Lần chạy đầu (release 46503625254, web 0b9477e4, builder 7b842d0): `01TCKT-310-rates-midpoint-Q4-2026` (46509726801) và
`01TCKT-310-rate-half-percent-Q4-2026` (46509730003) khớp cả cây: HTKK ghi ct06_tyLe 0,005 là `0.01` (ra xa số 0, không về số chẵn)
và 0,015 là `0.02`; I = ROUND(H × K) ra xa số 0 ở điểm giữa (1.500.001, 1.500.005). Bảy ca 01/TTS không khớp, hai nguyên nhân:
- Bốn ca hợp đồng đã khai dừng ở ô kiểm (`declarationCellMismatchMask` 1408 / 192 / 240 / 48): đúng các ô AV ([28] mã hợp đồng).
  `InspectDeclarationGrid` chỉ so số (`Decimal.TryParse`), nên giá trị chữ luôn lệch (`declarationCellZeroMask` 0: ô có giá trị).
  Sửa ở driver: kiểm có giá trị mong đợi không phải số so văn bản giá trị ô (thứ tự byte); kiểm số giữ nguyên.
- Ba ca kỳ lẻ ngày khớp mọi ô nhưng lệch cây (`declarationTreeMismatchMask` 16, hai lá, tệp gốc giữ ở nhánh output): lá tháng của
  dòng hợp đồng (01-1 ct20, 01-2 ct22 = BA = IF(AI<>0,AI,0)) là số tháng làm tròn sau khi ImportTick tính lại, và 01-2 ct25 (AP) của
  dòng hợp đồng được `CheckChiTieu23BoTichDongHD` (CellChange_2 khi sửa giá) tích khi mọi dòng kỳ đều tích. Sửa ở web (htkk_web,
  sau cờ TTS01_PARTIAL_MONTH_RELEASED); cây web mới trùng ba tệp gốc mọi lá.
`01TCKT-310-bds-other-province-M10-2026` (46509723939, rồi 46699645942) dừng ở `edit-signer` với 5 lần nhập: ô người ký đã nhập
xong, rồi lần đọc địa bàn đầu tiên (`CaseGeography`) ném lỗi vì hàm dựng `HtkkCaseGeography` buộc CQT quản lý của kỳ bằng CQT hồ
sơ (0611) cho mọi ca, trong khi HTKK chỉ kiểm 0611 cho D1, Z5; Y7 lấy CQT của xã nơi có bất động sản (10309, hồ sơ 10129). Đã bỏ
kiểm này ở driver (bảng địa bàn Python vẫn giữ 0611 cho D1, Z5 và 0688).
Run 46733937074 (release 46726870912, builder 0cd3f4e, có sửa trên): qua bước hồ sơ, dừng ở `declaration-period-inputs-not-matched`
với `periodGeographyMatched` false; ngày kỳ, lần đầu và phụ lục đều khớp. Trên hộp chọn kỳ 5.8.5 của Y7, `cboCQTCuc` và `cboCQTChiCuc`
bị khóa (enabled false): `cboXa_SelectedIndexChanged` (menu Y7) tự đặt Text của hai hộp theo CQT của xã trong `Catalogue_CQT_Dia_Ban`
(10309019 → 10309 "Thuế cơ sở 6 Thành phố Hải Phòng", cấp cục 10300 "Thuế Thành phố Hải Phòng", đúng như bảng địa bàn của ca). Kết
quả không cho biết hộp nào lệch, nên driver ghi thêm `declarationPeriodGeographyMask` (4 bit mỗi hộp: hiện, bật, nhãn có trong danh
sách, đã chọn và TTPeriodInfo giữ đúng mã và nhãn); lần chạy sau sẽ chỉ ra hộp lệch.
Run 46781045525 (release 46776522677): `declarationPeriodGeographyMask` 4373 = 0x1115: cboTinh hiện, có nhãn "Thành phố Hải Phòng"
nhưng bị khóa và chưa chọn; cboXa, cboCQTCuc, cboCQTChiCuc chỉ hiện. IL `frmHTKKPeriod.axfpsPhuLuc_ButtonClicked` (5.8.5): với Y7, tích
02/BK-KTBĐS mới bật `pnTinhCQT` (khung chứa cboTinh, cboXa), rồi đặt hai hộp CQT theo xã. Driver chọn địa bàn trước khi tích phụ lục,
nên lúc đó chưa chọn được. Sửa: địa bàn chưa khớp thì chọn lại sau khi tích phụ lục (mask ghi lần thứ hai).
Run 46813760037 (release 46809069175, builder 99368f2 có sửa trên): dừng sớm hơn, ở `waiting-profile-close`: hồ sơ đã ghi
(`success-0002`, 7 lần nhập, header khớp, `profileSaveCloseMatched` true) nhưng cửa sổ hồ sơ không đóng (`profileClosed` false,
`mainMenuObserved` false); hộp chọn kỳ chưa mở (`declarationPeriodObserved` false, mask 0). Bước này chạy trước mọi bước riêng của ca
(hồ sơ dùng địa bàn mặc định 10100/10129), cùng loại lỗi đóng hồ sơ đã gặp ở ca khác (BCTC99-LT-capital-Y2026, run 46509981090), nên
không có gì để sửa ở ca này; chạy lại để kiểm chứng sửa địa bàn.
Run 46841290949 (release 46835368181, builder 9ebf80f): qua hồ sơ, địa bàn khớp (mask 56831 = 0xDDFF: tỉnh, xã chọn được; hai hộp CQT
khóa nhưng đúng 10300 / 10309), phụ lục khớp, bấm Đồng ý thì HTKK từ chối 0670 "Tờ khai bắt buộc đính kèm 1 trong 2 phụ lục". IL:
chọn xã đổi cboCQTChiCuc sang CQT của xã, và `cboCQTChiCuc_SelectedIndexChanged` gọi `LoadPhuLucSpread`, nạp lại danh sách phụ lục
nên bỏ tích 02/BK-KTBĐS. Sửa: sau lần chọn địa bàn thứ hai, tích lại phụ lục (tích 02/BK đặt CQT theo cùng xã, không đổi gì). `01CNKD-PL03-khbs-Q3-2026` (46510016105): tệp B HTKK kết xuất sau nhập và gõ L291 không có PLuc (PL 03) và
ct17 nhóm 04 thiếu 300.000 của PL 03 (3.750.000 so với 4.050.000 của web); nguyên nhân chưa xác định, cờ PL 03 giữ false.


## 05-ĐK-TH-TCT TT90/2026 (B2, 3.0.8) — ba ca không chặn phát hành, nguồn HTKK 5.8.5 (`htkkVersion` 5.8.5, chưa chạy)

Tờ khai đăng ký thuế tổng hợp qua cơ quan chi trả (Class `Tncn05DkThTct`, MaToKhai 1135, KieuKy 8). Mục B2 và XLS, control, XSD
của 5.8.5 trùng byte với 5.8.1, nên adapter `05-dk-th-tct-3.0.8` mang `htkkVersion` 5.8.1; các ca chạy trên 5.8.5. Nhà sản xuất
`htkk_web` (`scripts/generate-htkk-declaration-reference.mjs`, họ `dkthue`, bản nháp `lib/htkk-dk-th-tct05-cases.ts`). Mọi tên,
MST, số định danh là giả lập: người nộp 9999999997, số định danh 12 chữ số bắt đầu 999, không có số điện thoại.

| Ca | Kỳ | Kiểm tra chính |
|---|---|---|
| `05DKTH-TT90-register-two-residents` | không kỳ, năm 2026 | Đăng ký, hai dòng quốc tịch VN; ô C43/Q43/C44/Q44; 99 lá |
| `05DKTH-TT90-register-foreigner` | không kỳ, năm 2026 | Đăng ký, một dòng quốc tịch JP, hộ chiếu (T43), hộ khẩu ở nước ngoài; XML `ct13`, `ct11_ma`; 63 lá |
| `05DKTH-TT90-change-two` | không kỳ, năm 2026 | Thay đổi thông tin, hai MST (D43/D44); 99 lá |

KieuKy 8 (`SetLayoutToKhaiNamNone`): hộp chọn kỳ chỉ hiện ô năm (`mskYear`), không có Lần đầu/Bổ sung; GetPeriodInfo đặt KieuKy
`D`. Đơn vị kỳ mới `none` (giá trị 2026); driver chỉ gõ ô năm và kiểm ô từ/đến ẩn. Header phẳng (`TKhaiDkyThue`): không có
`KyKKhaiThue`, không có `ngayLapTKhai`, nên đầu ra native không có quy tắc ngày lập (`creationDateRule` `no-creation-date-leaf`)
và `CreationDateValid` nhận cây không có lá này. Oracle `_dkthue`: ô tích Đăng ký/Thay đổi, số dòng, các lá có giá trị của từng dòng.

Chỉ lần chạy native quyết định: `dangKyThue`/`thayDoiTTin` ghi `1`/`0` hay `true`/`false`; các lá nil (`ngayNhanTKhai`,
`nhanKQQuaBuuDien`, `mstDLyThue`, `ngayKyHDDLyThue`); `ngayKy` mặc định; `maCQTQuanLy` lấy từ hồ sơ; `ct13` chép số định danh;
dòng bảng có thuộc tính `id` hay không; và hộp chọn kỳ KieuKy 8 có đúng như IL đã đọc.

Release 47184518768 (web 77959312c, builder 45f174c): cả ba ca dừng ở `declaration-sheet-contract-not-matched` (runs 47191082542,
47191086947, 47191091118). Hộp chọn kỳ khớp (`declarationPeriodMatched` true, chỉ ô năm hiện), tờ khai mở (3 sheet, nguồn ghim
khớp), chỉ `declarationIdentityMatched` false. Nguyên nhân: plan ghi lớp `Tncn05DkThTct` (thuộc tính Class của Menu.xml), còn HTKK
tạo lớp Class + `Nckt` + số phiên bản XML, như mọi plan khác (D1 `Gtgt01TT80` → `Gtgt01TT80Nckt283`); lớp thật là
`Tncn05DkThTctNckt308` (IL web đã đọc). Sửa: ba plan B2 ghi `Tncn05DkThTctNckt308`; test kiểm mọi plan có dạng
`<Class>Nckt<số phiên bản>`. Driver ghi thêm `declarationIdentityMask` (1 thiếu đối tượng, 2 MenuID, 4 VersionXML, 8 lớp, 16 các lá
TTPeriodInfo), để lần sau biết phần nào lệch. M6 (20-ĐK-TH-TCT, 2.8.3) cần `Tncn20DkThTctNckt283`.

Release 47217673819 (web 2accff94c, builder 9df7b12, có sửa lớp trên và lớp M6 `Tncn20DkThTctNckt283`): cả sáu ca B2, M6 qua
danh tính, kỳ, sheet và nhập (`declarationImportSheetMatched` true, mọi ô kiểm khớp), kết xuất được tệp đúng XSD (`exportSchemaPinnedVerified`
true), rồi dừng ở `gtgt-export-original-writing` (`operation-not-established`) với `exportSyntheticIdentityMatched` false. Các cờ
`declarationEntry*` false chỉ vì đây là ca nhập XML, không có plan nhập tay. Nguyên nhân: `ReadOriginalExport` chỉ đọc
`TTinTKhaiThue/NNT/mst` và `NNT/tenNNT`; `TKhaiDkyThue` để hai lá này thẳng dưới `TTinTKhaiThue`. Sửa: đọc header phẳng khi
`FlatHeader(declarationPlan)` (B2, M6); các mẫu khác và các chế độ GTGT giữ đường NNT.

## 20-ĐK-TH-TCT TT86/2024 (M6, 2.8.3) — ba ca không chặn phát hành, nguồn HTKK 5.8.5 (`htkkVersion` 5.8.5, chưa chạy)

Tờ khai đăng ký thuế tổng hợp người phụ thuộc của cá nhân có thu nhập từ tiền lương, tiền công (Class `Tncn20DkThTct`, lớp HTKK `Tncn20DkThTctNckt283`, MaToKhai
1137, KieuKy 8). Adapter `20-dk-th-tct-2.8.3` mang `htkkVersion` 5.8.1 như B2; các ca chạy trên 5.8.5. Nhà sản xuất `htkk_web`
(`scripts/generate-htkk-declaration-reference.mjs`, họ `dkthue`, bản nháp `lib/htkk-dk-th-tct20-cases.ts`, hợp đồng
`data/htkk-20-dk-th-tct-contract.json`). Mọi tên, MST, số định danh là giả lập: người nộp 9999999997, số định danh 12 chữ số bắt
đầu 999, hộ chiếu TZ0000002, không có số điện thoại.

| Ca | Kỳ | Kiểm tra chính |
|---|---|---|
| `20DKTH-TT86-register-two-dependants` | không kỳ, năm 2026 | Đăng ký, hai người phụ thuộc quốc tịch VN (Con, Vợ/chồng); ô C40/K40/C41/K41; 117 lá |
| `20DKTH-TT86-register-foreign-dependant` | không kỳ, năm 2026 | Đăng ký, một người phụ thuộc quốc tịch JP, hộ chiếu (M40); XML `CT6/ct6_soGiayTo`, `ct5_ma`; 82 lá |
| `20DKTH-TT86-change-one` | không kỳ, năm 2026 | Thay đổi thông tin, một MST (D40), chỉ đổi địa chỉ hiện tại và tháng kết thúc; XML `ct4`; 82 lá |

Cùng hộp chọn kỳ KieuKy 8 và header phẳng `TKhaiDkyThue` như B2 (`FlatHeader` nhận B2 và M6). Bảng mục I là
`CTieuTKhaiChinh/DSachNPTDaCoMST`. Mục II (`DSachNPTChuaCoMST`) bị ẩn trong HTKK 5.8.5; web ghi một dòng rỗng như hàm kết xuất
của ứng dụng, và oracle `_dkthue` chỉ nhận dòng mục II khi không lá nào ngoài `recordID` có giá trị. Oracle còn kiểm hai ô tích,
số dòng mục I và mọi lá có giá trị của từng dòng (`DK20_ROWS`).

Chỉ lần chạy native quyết định: `dangKyThue`/`thayDoiTTin` ghi `1`/`0` hay `true`/`false`; các lá nil; `ngayKy` mặc định;
`maCQTQuanLy` lấy từ hồ sơ; dòng mục I có thuộc tính `id` (web ghi `ID_<n>` theo IL `ExportDataTableToTableNode`) hay không; HTKK
ghi bao nhiêu dòng mục II rỗng và với lá nào; nhập XML có giữ `ct5`/`ct7` theo danh mục hay không; và hộp chọn kỳ KieuKy 8 của M6.

Release 47245010494 (web 355bd497c, builder 8e4a950, collector 47249899691): sáu ca B2/M6 qua kết xuất và dừng ở
`declaration-export-not-matched`; collector không giữ tệp gốc nào (`retained` false) vì kiểm riêng tư từ chối lá chữ
`ct12_ten` (B2, lá 40) và `CT6/ct6_ten` (M6, lá 39). Mã lệch của cây, đối chiếu với XML web: B2 `nhanKQQuaBuuDien` (nil, HTKK ghi
một ký tự), thuộc tính `id` của dòng `DSachCNDangkyMST`, `ct12_ma`/`ct12_ten`; M6 `CT6/ct6_ma`/`ct6_ten` và `recordID` của dòng
mục II. Nguồn: công thức ẩn R43/AT43 (B2) và AC40/AN40 (M6) của XLS ghim (số định danh → 2080 "Thẻ CCCD", hộ chiếu → 1020
"Hộ chiếu"); mẫu XML `id="String"` của dòng B2; ô tích AS48; ProcessXMLNode đánh số cột STT. htkk_web sửa kết xuất; oracle ở đây
thêm `ct12_*`/`ct6_*` vào dòng đã duyệt (nên chữ đó qua kiểm riêng tư) và fixture ghi `recordID` 1 cho mục II.


## 01/DK-TĐKTT (M1, 3.0.8) — ba ca không chặn phát hành, nguồn HTKK 5.8.5 (`htkkVersion` 5.8.5, chưa chạy)

Văn bản đề nghị thay đổi kỳ tính thuế từ tháng sang quý (Menu.xml Class `DkTdKtt01TT80`, lớp chạy `DkTdKtt01TT80Nckt308`,
MaToKhai 997, KieuKy 24). Adapter `01-dk-tdktt-3.0.8` (`htkkVersion` 5.8.5). Nhà sản xuất `htkk_web`
(`scripts/generate-htkk-declaration-reference.mjs`, engine web `dkthue`, bản nháp `lib/htkk-dk-tdktt01-cases.ts`, hợp đồng
`data/htkk-01-dk-tdktt-contract.json`; cờ `DK_TDKTT01_RELEASED` tắt). Hồ sơ giả lập 9999999997, CQT 10129, không đại lý.

| Ca | Kỳ | Kiểm tra chính |
|---|---|---|
| `01DKTDKTT-vat-Y2027` | năm 2027 | Giá trị gia tăng; ngành nghề `A01110.`; ô C24/AE24; 43 lá |
| `01DKTDKTT-pit-Y2027` | năm 2027 | Thu nhập cá nhân; ngành nghề `C10101.`; 43 lá |
| `01DKTDKTT-vat-pit-Y2027` | năm 2027 | cả hai loại thuế; ngành nghề `C10500.`; 43 lá |

Hộp chọn kỳ: KieuKy 24 → `SetLayoutToKhaiNamNone` (ô năm, với M1 thêm khung Lần đầu/Bổ sung; driver tích Lần đầu); GetPeriodInfo cho
KieuKy Y, kyKKhai = năm, 01/01 đến 31/12 (kind `year`, `DeclarationIdentity` kiểm `Y` và năm). Đầu tờ khai là TKhaiThue/NNT thường
(không `FlatHeader`); ngày lập và ngày ký 01/01/2027. Họ oracle trong builder là `tdktt` (`_tdktt`: tám lá của `CTieuTKhaiChinh`
bằng `TDKTT_ROWS`), manifest web ghi engine `dkthue` (`manifestEngine`). Chữ ngành nghề (`ten_NganhNghe`, `ma_NganhNghe` có dấu
chấm cuối) là tên trong `Catalogue_nganhnghe.xml`, nằm trong danh sách chữ đã duyệt của từng ca để kiểm riêng tư nhận cả tệp gốc.

**Ngày chạy.** `frmHTKKPeriod.btnDongY_Click`, nhánh M1: ngày hôm nay (tháng, ngày) từ 01/02 trở đi → Message.xml 0633 "Văn bản này
chỉ được phép kê khai và nộp đến CQT từ ngày 01/01 đến ngày 31/01 của năm hiện tại"; năm nhỏ hơn năm hiện tại → 0638. Ba ca chỉ tới
được sheet khi runner chạy trong tháng 1/2027. Registry ghi `notBefore` 2027-01-01 nên dispatcher không gửi ca trước ngày đó
(không có trạng thái). Không có mốc "sau ngày": gửi sau 31/01/2027, ca dừng ở hộp chọn kỳ với thông báo 0633 (hoặc 0638 từ năm 2028);
đó không phải lỗi của web.

Chỉ lần chạy native quyết định: `thue_GTGT`/`thue_TNCN` ghi `1`/`0` hay `true`/`false` (không có trong XML checks); `cqt_ma`/`cqt_ten`
sau khi nhập là giá trị tệp hay công thức H6/AE6 của hồ sơ; `nam` có bị AutoBindData_0 đặt lại theo năm hiện tại không; `ten_NganhNghe`
giữ chữ của tệp hay chọn lại theo danh mục.
