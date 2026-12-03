"""Input contract data of the kê khai bổ sung (KHBS) cases of 03/TNDN TT80 (menu N8, 2.9.4; quyết toán thuế TNDN, kèm 03-1A/TNDN).

The htkk_web producer scripts/generate-htkk-web-tndn03-khbs-reference.mjs (docs/KE-KHAI-BO-SUNG-03-TNDN.md there) stages per case
the same files as the other KHBS cases: declaration-original.xml (the lần đầu C0), declaration-prior.xml (bổ sung lần N-1, lần 2
only) and declaration-web.xml (the bổ sung), plus manifest.json. Every file is synthetic and was reviewed byte for byte; this public
repository keeps only their sizes and SHA-256 (never the files). The checks, the native B validation and the whole-tree comparison
are those of htkk_ntnn_khbs_web_cases.py, which merges these cases (same driver mode declaration-amendment-khbs-inspect,
HtkkDeclarationKhbs.cs; non-gating observation cases on HTKK 5.8.2).

N8 has KieuKHBS 3 in the HTKK 5.8.2 Menu.xml (the D1 path of "Tổng hợp KHBS"; N8 is in the DIA_BAN menu list, so 01/KHBS uses
KHBS_01_DIA_BAN_xml.xml), so a B file carries PL01_KHBS / PL01_1_KHBS after the case's 03-1A/TNDN annex; every round is the
original import with 03-1A chosen in the period dialog, as the lần đầu cases 03TNDN-profit20-Y2025 / 03TNDN-rate15-Y2025 do. Năm
2025: GetHanNopToKhai (N8 branch, MaQuyetToan 01) gives 31/03/2026, 227 late days to the fixed ngày lập 13/11/2026."""

PRODUCER = 'scripts/generate-htkk-web-tndn03-khbs-reference.mjs'
EXPORTER = 'lib/htkk-tndn03-khbs.ts'
MENUS = {'N8': ('892', '2.9.4')}
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file of the cases.
PERIODS = {'N8': ('Y', '2025', '01/01/2025', '31/12/2025')}
ANNEX = 'PLuc_03_1A_TNDN'
IMPORT = 'khbs-web-xml-import-reexport'
# Web files of htkk_web (lib/htkk-tndn03-khbs.ts, static reading of HTKK 5.8.2): the lần đầu of 03TNDN-profit20-Y2025 (20%) and of
# 03TNDN-rate15-Y2025 (15%) with ngày lập 13/11/2026; each bổ sung moves [B2], [B14] and [C7] by one amount (03-1A unchanged).
_ORIGINAL = (4125, '4a0b53ff79be58fdb0c33d528e105eaffaf4f2bd8fe6eb211528a7fb82aa4123')
_INCREASE = (11291, 'eda1cf507d229d8b6b3fca0a9ed96ff2d814690478f63d0f86c3ae3b61e11ff1')
_ROWS = ['B1', 'B2', 'B13', 'B14', 'C1', 'C4', 'C6', 'C9', 'C17', 'E', 'E1', 'H1', 'I', 'I1', 'E1_PN']
_LATE = {'ct3a_1': '2026-11-13', 'ct3a_2': '227'}
# W9 năm 2026 (HTKK 5.8.5): period, oracle, ngày lập 04/01/2027 (after năm 2026, before its hạn nộp 31/03/2027: on time; registry
# notBefore 2027-01-04) and the lần đầu of 03TNDN-profit20-Y2026 signed that day.
ANNEX_034 = 'PLuc_03_4_TNDN'
_Y2026 = {'period': ('Y', '2026', '01/01/2026', '31/12/2026'), 'htkkVersion': '5.8.5', 'fixedDate': '2027-01-04'}
_ORIGINAL_2026 = (4125, '9173c18a6b9846fb8a6ce8bf2cbcaa65547d6935cc74298efdd8a8cafb5da22b')
_ON_TIME = {'ct3a_1': '2027-01-04', 'ct3a_2': '0'}
CASES = {
    '03TNDN-khbs-increase-Y2025': {'producerCase': 'tndn03-khbs-increase-y2025', 'menuId': 'N8', 'soLan': 1, 'web': _INCREASE, 'original': _ORIGINAL, 'prior': None, 'leafTarget': 421,
        'expected': {'rows': _ROWS, 'subitems': [['1052', '2000000']], 'ct10': '2000000', **_LATE, 'ct3b': '136200'}},
    '03TNDN-khbs-lan2-Y2025': {'producerCase': 'tndn03-khbs-lan2-y2025', 'menuId': 'N8', 'soLan': 2, 'web': (11283, 'd57ba7bd4d01c0edb1c75fd4f31b2bd161d3785da7409fe4396ee89ca52d3f07'), 'original': _ORIGINAL, 'prior': _INCREASE, 'leafTarget': 421,
        'expected': {'rows': _ROWS, 'subitems': [['1052', '1000000']], 'ct10': '1000000', **_LATE, 'ct3b': '68100'}},
    '03TNDN-khbs-decrease-Y2025': {'producerCase': 'tndn03-khbs-decrease-y2025', 'menuId': 'N8', 'soLan': 1, 'web': (11311, 'fca6218ed1046d6f7f581310d3b9bf0998467de77c844edb4712afd1531b1d88'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 421,
        'expected': {'rows': _ROWS, 'subitems': [['1052', '-2000000']], 'ct10': '-2000000', **_LATE, 'ct3b': '-136200'}},
    # Thuế suất 15% (C66 / ctC7_thueSuat 15) on both versions: [C9] 39tr → 40,5tr; the C9 caption names 15% (run 43871378439).
    '03TNDN-khbs-rate15-Y2025': {'producerCase': 'tndn03-khbs-rate15-y2025', 'menuId': 'N8', 'soLan': 1, 'web': (11201, '918e23b7fab67d28156b773a190a0c8d06f9d8330f6e80d322e7398b93e21036'), 'original': (4067, '5cd78b7576a7a1e48eeeb03b162dc7d98369f0b5c0e296dfcc489efd2e4a84e9'), 'prior': None, 'leafTarget': 421,
        'expected': {'rows': _ROWS, 'subitems': [['1052', '1500000']], 'ct10': '1500000', **_LATE, 'ct3b': '102150'}},
    # NEGATIVE amounts (observation): [B14] = [C7] 1,2 tỷ → 900tr lowers [E1] 240tr → 180tr, below the tạm nộp 200tr, so [I1] and [I]
    # go from +40tr to −20tr: negative ct05 and ct06 on 01-1/KHBS. Their cells are InsertCurrencyCell cells (MinValue
    # −9.999.999.999.999.999) without NegativeFormat, so FarPoint takes the InvariantCulture pattern "($n)" that HTKK's
    # Program.Main sets: runs 45159198564 and 45165450375 found ct05 12 characters long where the web wrote "-20.000.000"; the web
    # now writes "(20.000.000)" (10459 bytes).
    '03TNDN-khbs-negative-Y2025': {'producerCase': 'tndn03-khbs-negative-y2025', 'menuId': 'N8', 'soLan': 1, 'web': (10459, '08a3eb9d990c582ffb0947745a18163ca0b5305ca9a29daaa484ac9b937ba0d9'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 382,
        'expected': {'rows': ['B14', 'C1', 'C4', 'C6', 'C9', 'C17', 'E', 'E1', 'H1', 'I', 'I1', 'E1_PN'], 'subitems': [['1052', '-60000000']], 'ct10': '-60000000', **_LATE, 'ct3b': '-4086000'}},
    # ---- W9 (htkk_web work/w9): năm 2026 on the HTKK 5.8.5 oracle, non-gating. Ngày lập stays the fixed 13/11/2026 the driver types,
    # before the hạn nộp 31/03/2027 of năm 2026, so no late days. Lần đầu: 03TNDN-profit20-Y2026 (ngày lập 13/11/2026) or, for the
    # 03-4 case, 03TNDN-annex034-one-country-Y2026. The web widenings run while their flags are off (KHBS_03TNDN_*_RELEASED).
    '03TNDN-khbs-increase-Y2026': {'producerCase': 'tndn03-khbs-increase-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (11284, '715a00d9903c582795eac50620a4de19c79658288d31bb098fae614100a08559'), 'original': _ORIGINAL_2026, 'prior': None, 'leafTarget': 421,
        **_Y2026, 'expected': {'rows': _ROWS, 'subitems': [['1052', '2000000']], 'ct10': '2000000', **_ON_TIME, 'ct3b': '0'}},
    # ANNEX_VALUES: 03-1A [04] E23 5 tỷ → 5,01 tỷ moves ctA1 (P35) and [B14] = [C7] 1,2 tỷ → 1,21 tỷ; 03-1A has no MapMCT item.
    '03TNDN-khbs-annex-values-Y2026': {'producerCase': 'tndn03-khbs-annex-values-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (10993, '53b04e4908fe8dd96d2db10efe769d61b8a7e1f0ef8cb787e92f6bfe95ce8d67'), 'original': _ORIGINAL_2026, 'prior': None, 'leafTarget': 408,
        **_Y2026, 'expected': {'rows': ['A1', 'B13', 'B14', 'C1', 'C4', 'C6', 'C9', 'C17', 'E', 'E1', 'H1', 'I', 'I1', 'E1_PN'], 'subitems': [['1052', '2000000']], 'ct10': '2000000', **_ON_TIME, 'ct3b': '0'}},
    # RATE: thuế suất C7 20% → 15%. MapMCT item C7 is ctC7_thueSuat, so the rate itself is a row (20 → 15); C9 named with 15%.
    '03TNDN-khbs-rate-change-Y2026': {'producerCase': 'tndn03-khbs-rate-change-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (9581, 'fa52cfbab9bc3a4242fe7c66d3ec0ea28f44f40f3a86eecc067dca09f3eb30ca'), 'original': _ORIGINAL_2026, 'prior': None, 'leafTarget': 343,
        **_Y2026, 'expected': {'rows': ['C7', 'C9', 'C17', 'E', 'E1', 'H1', 'I', 'I1', 'E1_PN'], 'subitems': [['1052', '-60000000']], 'ct10': '-60000000', **_ON_TIME, 'ct3b': '0'}},
    # HEADER: ngành nghề ct04 C10 → G46 (no MapMCT item) and [B2] 25tr → 26tr, [B14] = [C7] 1,201 tỷ.
    '03TNDN-khbs-header-industry-Y2026': {'producerCase': 'tndn03-khbs-header-industry-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (11235, '0555ed732f3a8861f6dbbc795f5cb38148e0efc51ffa4e96f21a9ea3410b1750'), 'original': _ORIGINAL_2026, 'prior': None, 'leafTarget': 421,
        **_Y2026, 'expected': {'rows': _ROWS, 'subitems': [['1052', '200000']], 'ct10': '200000', **_ON_TIME, 'ct3b': '0'}},
    # 03-4/TNDN attached (dynamic rows; no MapMCT item): [08] 10tr → 8tr lowers ctC16 (O78 = 03-4 total) and raises C17, E1, I1 by 2tr.
    '03TNDN-khbs-annex034-Y2026': {'producerCase': 'tndn03-khbs-annex034-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (9636, '7f760102895c387b655b31510657b27ccd33213fb340636a46cdd62ca6bc7519'), 'original': (4482, 'b9ad3a72e0a37d7e8c810dbaffddbbf160126ab184a0b2bed92aa8513cd81b42'), 'prior': None, 'leafTarget': 341,
        **_Y2026, 'annexParts': (ANNEX, ANNEX_034), 'expected': {'rows': ['C16', 'C17', 'E', 'E1', 'H1', 'I', 'I1', 'E1_PN'], 'subitems': [['1052', '2000000']], 'ct10': '2000000', **_ON_TIME, 'ct3b': '0'}},
    # ---- W15 (htkk_web work/w15, gate KHBS_03TNDN_ANNEX033_RELEASED, off): one ưu đãi annex with one cùng tỉnh block (uuDai_ma 01), whose
    # KHBS item ([16] path_ct_khbs of 03-3A/3B, [21] thueTNDN_phaiNop/ct21 of 03-3C, [23] path_ct_khbs of 03-3D; MapMCT N8 SheetIndex 5…8,
    # Dynamic) is 0 in both versions. Web static reading of HTKK 5.8.4 / 5.8.5 (frmWinToKhai.CollectionDynamicHeader01_1_KHBS,
    # CollectionDetailSoThuePhaiNopTungTinhHeader_01_KHBS): no 01-1/KHBS row and no Muc_I.2 row of the annex, only the tờ khai rows.
    # Lần đầu: the matched cases 03TNDN-annex033a-cung-tinh-Y2026, -annex033b-cung-tinh-, -annex033c-lao-dong-nu-, -annex033d-chuyen-giao-khcn-.
    '03TNDN-khbs-annex033a-Y2026': {'producerCase': 'tndn03-khbs-annex033a-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (13443, 'd624c20ce1edfe98665299eddceedb4e614e91677ce72fab21967375c2f43a79'), 'original': (6280, '783b03fe8325e125aea14f8b6fd4b39a9419d1143ea3d64cd6824468ccf7d503'), 'prior': None, 'leafTarget': 497,
        **_Y2026, 'annexParts': (ANNEX, 'PLuc_03_3A_TNDN'), 'expected': {'rows': _ROWS, 'subitems': [['1052', '2000000']], 'ct10': '2000000', **_ON_TIME, 'ct3b': '0'}},
    # 03-3B with other values: row 1 Y 500tr → 600tr moves C10, C11, C13; [16] stays 0.
    '03TNDN-khbs-annex033b-values-Y2026': {'producerCase': 'tndn03-khbs-annex033b-values-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (12161, 'b0bc9580e3a9ce9d38f1d11fa82ddd766dda2f9bd4028baeea7b2b44cadb34bf'), 'original': (6495, '02e3a5fded802eea38bcb6649b94df19b2c968126352dfda54784d925645adbe'), 'prior': None, 'leafTarget': 435,
        **_Y2026, 'annexParts': (ANNEX, 'PLuc_03_3B_TNDN'), 'expected': {'rows': ['C10', 'C11', 'C13', 'C17', 'E', 'E1', 'H1', 'I', 'I1', 'E1_PN'], 'subitems': [['1052', '-15000000']], 'ct10': '-15000000', **_ON_TIME, 'ct3b': '0'}},
    '03TNDN-khbs-annex033c-Y2026': {'producerCase': 'tndn03-khbs-annex033c-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (12184, '5d407f70b0570989a3b5c52e1469131c44099715e53e34b15118c24b54b6816d'), 'original': (5075, '459c3ea433887b73c2f480eee9bb99f395a38b7dd75709077c04e56c7c4d008e'), 'prior': None, 'leafTarget': 457,
        **_Y2026, 'annexParts': (ANNEX, 'PLuc_03_3C_TNDN'), 'expected': {'rows': _ROWS, 'subitems': [['1052', '2000000']], 'ct10': '2000000', **_ON_TIME, 'ct3b': '0'}},
    # 03-3D with other values: the row's P 900tr → 1 tỷ moves C10, C13; [23] stays 0.
    '03TNDN-khbs-annex033d-values-Y2026': {'producerCase': 'tndn03-khbs-annex033d-values-y2026', 'menuId': 'N8', 'soLan': 1, 'web': (10952, 'e2771b04195b07c8d3a6c9c41885d395a27df59a1cee3e1ba9ed4e531f055c12'), 'original': (5573, 'ccabbb8dc46045487cb066cd52639ac8020fe11df5a77ed29d8e77591be1cad7'), 'prior': None, 'leafTarget': 396,
        **_Y2026, 'annexParts': (ANNEX, 'PLuc_03_3D_TNDN'), 'expected': {'rows': ['C10', 'C13', 'C17', 'E', 'E1', 'H1', 'I', 'I1', 'E1_PN'], 'subitems': [['1052', '-10000000']], 'ct10': '-10000000', **_ON_TIME, 'ct3b': '0'}},
}
# Public HTKK 5.8.2 catalogue texts of N8 that the native 01/KHBS / 01-1/KHBS may carry beyond the reviewed files (the B8 cases
# needed them to retain the export, cohorts e0ad917 / fc800a2): Project/Menu.xml sheet names of N8, Project/MapMCT.xml Map N8 (its
# MauToKhai and SheetNames, every MCT code, every caption with and without its "[nn] - " / "(nn) - " prefix, tờ khai and annexes) and
# the InterfaceIni/DM_MaTM.xml names of the tiểu mục of the tờ khai (1052, 1053, 1056, 1057, 1099). Extracted from the pinned payload.
_SHEETS = (
    'Tờ khai',
    '03-1A/TNDN',
    '03-1B/TNDN',
    '03-1C/TNDN',
    '03-2/TNDN',
    '03-3A/TNDN',
    '03-3B/TNDN',
    '03-3C/TNDN',
    '03-3D/TNDN',
    '03-4/TNDN',
    '03-5/TNDN',
    '03-6/TNDN',
    '03-8/TNDN',
    '03-8A/TNDN',
    '03-8B/TNDN',
    '03-8C/TNDN',
    '03-9/TNDN',
    'GDLK_NĐ132_01',
    'GDLK_NĐ132_02',
    'GDLK_NĐ132_03',
    'GDLK_NĐ132_04',
    'PL 92/2021/NĐ-CP',
    '01-KHBS',
    '01-1/KHBS',
    '03/TNDN',
)

_CODES = (
    'A1',
    'B1',
    'B2',
    'B3',
    'B4',
    'B5',
    'B6',
    'B7',
    'B8',
    'B9',
    'B10',
    'B11',
    'B12',
    'B13',
    'B14',
    'B15',
    'C1',
    'C2',
    'C3',
    'C3a',
    'C3b',
    'C4',
    'C5',
    'C6',
    'C7',
    'C8',
    'C8a',
    'C9',
    'C10',
    'C11',
    'C12',
    'C13',
    'C14',
    'C15',
    'C16',
    'C17',
    'D1',
    'D2',
    'D3',
    'D4',
    'D5',
    'D6',
    'D7',
    'D8',
    'E',
    'E1',
    'E2',
    'E3',
    'E4',
    'E5',
    'E6',
    'G1',
    'G2',
    'G3',
    'G4',
    'G5',
    'H1',
    'H2',
    'H3',
    'I',
    'I1',
    'I2',
    'E1_PN',
    'E2_PN',
    'E5_PN',
    '[16]',
    '[21]',
    '[23]',
    '(13)',
    '(14)',
    '(7)',
    '(9)',
    '(10)',
    '(11)',
    '(12)',
    '(8)',
    '(15)',
    '(16)',
    '[12]',
    '[13]',
    '[14]',
    '[15]',
    '[17]',
    '[18]',
)

_CAPTIONS = (
    'Tổng lợi nhuận kế toán trước thuế thu nhập doanh nghiệp',
    'Điều chỉnh tăng tổng lợi nhuận trước thuế thu nhập doanh nghiệp (B1= B2+B3+B4+B5+B6+B7)',
    'Các khoản điều chỉnh tăng doanh thu',
    'Chi phí của phần doanh thu điều chỉnh giảm',
    'Các khoản chi không được trừ khi xác định thu nhập chịu thuế',
    'Thuế thu nhập đã nộp cho phần thu nhập nhận được ở nước ngoài',
    'Điều chỉnh tăng lợi nhuận do xác định giá thị trường đối với giao dịch liên kết',
    'Các khoản điều chỉnh làm tăng lợi nhuận trước thuế khác',
    'Điều chỉnh giảm tổng lợi nhuận trước thuế thu nhập doanh nghiệp (B8=B9+B10+B11+B12)',
    'Giảm trừ các khoản doanh thu đã tính thuế năm trước',
    'Chi phí của phần doanh thu điều chỉnh tăng',
    'Chi phí lãi vay không được trừ kỳ trước được chuyển sang kỳ này của doanh nghiệp có giao dịch liên kết',
    'Các khoản điều chỉnh làm giảm lợi nhuận trước thuế khác',
    'Tổng thu nhập chịu thuế (B13=A1+B1-B8)',
    'Thu nhập chịu thuế từ hoạt động sản xuất kinh doanh',
    'Thu nhập chịu thuế từ hoạt động chuyển nhượng BĐS',
    'Thu nhập chịu thuế (C1 = B14)',
    'Thu nhập miễn thuế',
    'Chuyển lỗ và bù trừ lãi, lỗ (C3=C3a+C3b)',
    'Lỗ từ hoạt động SXKD được chuyển trong kỳ',
    'Lỗ từ chuyển nhượng BĐS được bù trừ với lãi của hoạt động SXKD',
    'Thu nhập tính thuế (TNTT) (C4=C1-C2-C3)',
    'Trích lập quỹ khoa học công nghệ (nếu có)',
    'TNTT sau khi đã trích lập quỹ khoa học công nghệ (C6=C4-C5=C7+C8)',
    'Thu nhập tính thuế áp dụng thuế suất 20',
    'Thu nhập tính thuế tính theo thuế suất không ưu đãi khá',
    'Thuế suất không ưu đãi khác (%',
    'Thuế TNDN từ hoạt động SXKD tính theo thuế suất không ưu đãi (C9 =(C7 x 20%) + (C8 x C8a))',
    'Thuế TNDN được ưu đãi theo Luật thuế TNDN (C10 = C11 + C12 + C13)',
    'Thuế TNDN chênh lệch do áp dụng mức thuế suất ưu đãi',
    'Thuế TNDN được miễn trong kỳ',
    'Thuế TNDN được giảm trong kỳ',
    'Thuế TNDN được miễn, giảm theo Hiệp định thuế',
    'Thuế TNDN được miễn, giảm theo từng thời kỳ',
    'Thuế thu nhập đã nộp ở nước ngoài được trừ trong kỳ tính thuế',
    'Thuế TNDN phải nộp của hoạt động sản xuất kinh doanh (C17=C9-C10-C14-C15-C16)',
    'Thu nhập chịu thuế (D1 = B15)',
    'Lỗ từ hoạt động chuyển nhượng BĐS được chuyển trong kỳ',
    'Thu nhập tính thuế (D3=D1-D2)',
    'TNTT sau khi đã trích lập quỹ khoa học công nghệ (D5=D3-D4)',
    'Thuế TNDN phải nộp của hoạt động chuyển nhượng BĐS trong kỳ',
    'Thuế TNDN chênh lệch do áp dụng mức thuế suất ưu đãi đối với thu nhập từ thực hiện dự án đầu tư - kinh doanh nhà ở xã hội để bán, cho thuê, cho thuê mua',
    'Thuế TNDN của hoạt động chuyển nhượng BĐS còn phải nộp kỳ này (D8=D6-D7)',
    'Số thuế TNDN phải nộp quyết toán trong kỳ (E=E1+E2+E5)',
    'Thuế TNDN của hoạt động sản xuất kinh doanh',
    'Thuế TNDN từ hoạt động chuyển nhượng bất động sản (E2=E3+E4)',
    'Thuế TNDN từ hoạt động chuyển nhượng bất động sản',
    'Thuế TNDN từ hoạt động chuyển nhượng cơ sở hạ tầng, nhà có thu tiền theo tiến độ',
    'Thuế TNDN phải nộp khác (nếu có)',
    'Trong đó thuế TNDN từ xử lý Quỹ phát triển khoa học công nghệ',
    'Thuế TNDN nộp thừa kỳ trước chuyển sang kỳ này',
    'Thuế TNDN đã tạm nộp trong năm',
    'Thuế TNDN nộp thừa kỳ trước chuyển sang kỳ này của hoạt động chuyển nhượng BĐS',
    'Thuế TNDN đã tạm nộp trong năm của hoạt động chuyển nhượng BĐS',
    'Thuế TNDN đã tạm nộp các kỳ trước và trong năm quyết toán của hoạt động chuyển nhượng cơ sở hạ tầng, nhà có thu tiền theo tiến độ',
    'Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp trong năm của hoạt động sản xuất kinh doanh (H1=E1+E5-G2)',
    'Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp trong năm của hoạt động chuyển nhượng BĐS (H2=E3-G4)',
    'Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp của hoạt động chuyển nhượng cơ sở hạ tầng, nhà có thu tiền theo tiến độ (H3=E4-G5)',
    'Số thuế TNDN còn phải nộp đến thời hạn nộp hồ sơ khai quyết toán thuế (I=E-G=I1+I2)',
    'Thuế TNDN còn phải nộp của hoạt động sản xuất kinh doanh',
    'Thuế TNDN còn phải nộp của hoạt động chuyển nhượng BĐS',
    '1052 - Số phải nộp/Thuế TNDN của hoạt động sản xuất kinh doanh',
    '1056 - Số phải nộp/Thuế TNDN của hoạt động sản xuất kinh doanh',
    '1057 - Số phải nộp/Thuế TNDN của hoạt động sản xuất kinh doanh',
    '1099 - Số phải nộp/Thuế TNDN của hoạt động sản xuất kinh doanh',
    '1053 - Số phải nộp/ Thuế TNDN từ hoạt động chuyển nhượng bất động sản',
    '1052 - Số phải nộp/Thuế TNDN phải nộp khác không bao gồm tiền lãi phải nộp do xử lý Quỹ KHCN',
    '1056 - Số phải nộp/Thuế TNDN phải nộp khác không bao gồm tiền lãi phải nộp do xử lý Quỹ KHCN',
    '1057 - Số phải nộp/Thuế TNDN phải nộp khác không bao gồm tiền lãi phải nộp do xử lý Quỹ KHCN',
    '1099 - Số phải nộp/Thuế TNDN phải nộp khác không bao gồm tiền lãi phải nộp do xử lý Quỹ KHCN',
    '[16] - Thuế TNDN phải nộp của hoạt động được hưởng ưu đãi thuế TNDN ([16]=[11]-[15])',
    'Thuế TNDN phải nộp của hoạt động được hưởng ưu đãi thuế TNDN ([16]=[11]-[15])',
    '[21] - Thuế TNDN phải nộp của hoạt động được hưởng ưu đãi thuế TNDN ([21]=[15]-[16])',
    'Thuế TNDN phải nộp của hoạt động được hưởng ưu đãi thuế TNDN ([21]=[15]-[16])',
    '[23] - Thuế TNDN phải nộp của hoạt động được hưởng ưu đãi thuế TNDN ([23]=[19]-[22])',
    'Thuế TNDN phải nộp của hoạt động được hưởng ưu đãi thuế TNDN ([23]=[19]-[22])',
    'Tổng tiền lãi phải nộp do sử dụng không hết 70% số quỹ đã trích lập',
    'Tổng tiền lãi phải nộp do sử dụng không đúng mục đích',
    '(7) - Xác định tỷ lệ phân bổ/ Chi phí của cơ sở sản xuất',
    'Xác định tỷ lệ phân bổ/ Chi phí của cơ sở sản xuất',
    '(9) - Số thuế TNDN phải nộp',
    'Số thuế TNDN phải nộp',
    '(10) - Số thuế TNDN nộp thừa kỳ trước chuyển sang kỳ này',
    'Số thuế TNDN nộp thừa kỳ trước chuyển sang kỳ này',
    '(11) - Số thuế TNDN đã tạm nộp',
    'Số thuế TNDN đã tạm nộp',
    '(12) - Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp trong năm',
    'Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp trong năm',
    '(13) - Số thuế TNDN còn phải nộp',
    'Số thuế TNDN còn phải nộp',
    '(7) - Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/Doanh thu tính thuế theo từng tỉnh',
    'Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/Doanh thu tính thuế theo từng tỉnh',
    '(8) - Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế TNDN phải nộp cho từng tỉnh',
    'Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế TNDN phải nộp cho từng tỉnh',
    '(9) - Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế đã nộp các kỳ trước cho từng tỉnh',
    'Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế đã nộp các kỳ trước cho từng tỉnh',
    '(10) - Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế TNDN đã nộp kỳ này cho từng tỉnh',
    'Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế TNDN đã nộp kỳ này cho từng tỉnh',
    '(11) - Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp trong năm',
    'Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp trong năm',
    '(12) - Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế TNDN còn phải nộp cho từng tỉnh',
    'Hoạt động chuyển nhượng BĐS đã quyết toán trong kỳ/ Số thuế TNDN còn phải nộp cho từng tỉnh',
    '(13) - Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/ Số tiền thu theo tiến độ theo từng tỉnh',
    'Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/ Số tiền thu theo tiến độ theo từng tỉnh',
    '(14) - Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/ Số thuế TNDN phải nộp cho từng tỉnh',
    'Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/ Số thuế TNDN phải nộp cho từng tỉnh',
    '(15) - Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/Số thuế TNDN đã nộp cho từng tỉnh',
    'Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/Số thuế TNDN đã nộp cho từng tỉnh',
    '(16) - Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/ Số thuế TNDN còn phải nộp cho từng tỉnh',
    'Hoạt động chuyển nhượng BĐS của dự án đầu tư cơ sở hạ tầng, nhà có thu tiền theo tiến độ chưa quyết toán trong kỳ/ Số thuế TNDN còn phải nộp cho từng tỉnh',
    '[12] - Số thuế TNDN phải nộp cho từng tỉnh',
    'Số thuế TNDN phải nộp cho từng tỉnh',
    '[13] - Số thuế TNDN nộp thừa kỳ trước chuyển sang kỳ này',
    '[14] - Số thuế TNDN đã tạm nộp cho từng tỉnh đến thời điểm khai quyết toán',
    'Số thuế TNDN đã tạm nộp cho từng tỉnh đến thời điểm khai quyết toán',
    '[15] - Số thuế TNDN còn phải nộp cho từng tỉnh',
    'Số thuế TNDN còn phải nộp cho từng tỉnh',
    '[12] - Xác định tỷ lệ phân bổ/ Doanh thu bán vé thực tế trên địa bàn',
    'Xác định tỷ lệ phân bổ/ Doanh thu bán vé thực tế trên địa bàn',
    '[14] - Số thuế TNDN phải nộp cả năm theo quyết toán cho từng tỉnh',
    'Số thuế TNDN phải nộp cả năm theo quyết toán cho từng tỉnh',
    '[15] - Số thuế TNDN nộp thừa kỳ trước chuyển sang kỳ này [15]',
    'Số thuế TNDN nộp thừa kỳ trước chuyển sang kỳ này [15]',
    '[16] - Số thuế TNDN đã tạm nộp cho từng tỉnh',
    'Số thuế TNDN đã tạm nộp cho từng tỉnh',
    '[17] - Chênh lệch giữa số thuế phải nộp và số thuế đã tạm nộp trong năm',
    '[18] - Số thuế TNDN còn phải nộp cho từng tỉnh',
)

_SUBITEMS = (
    'Thuế thu nhập doanh nghiệp từ hoạt động sản xuất kinh doanh (gồm cả dịch vụ trong lĩnh vực dầu khí)',
    'Thuế thu nhập doanh nghiệp từ chuyển nhượng bất động sản',
    'Thuế thu nhập doanh nghiệp từ hoạt động thăm dò, phát triển mỏ và khai thác dầu, khí thiên nhiên (không kể thuế thu nhập doanh nghiệp thu theo hiệp định, hợp đồng thăm dò, khai thác dầu khí)',
    'Thuế thu nhập doanh nghiệp từ hoạt động xổ số kiến thiết',
    'Thuế thu nhập doanh nghiệp khác',
)

# Run 43871378439 (03TNDN-khbs-rate15-Y2025): the only differing leaf was ct3_ten of the C9 row, a 90-character text outside the
# inputs, so the export was not retained. The tờ khai cell C70 is ="…(C9 =(C7 x "&R66&"%) + (C8 x C8a))": the C9 caption with each
# DC_184 rate (15/17/20) is public catalogue text, with a space (MapMCT) or the line break of the sheet cell.
_C9 = ('Thuế TNDN từ hoạt động SXKD tính theo thuế suất không ưu đãi', '(C9 =(C7 x %s%%) + (C8 x C8a))')
_C9_RATES = tuple(_C9[0] + sep + _C9[1] % rate for rate in ('15', '17', '20') for sep in (' ', '\n'))
CATALOGUE_TEXTS = frozenset(_SHEETS + _CODES + _CAPTIONS + _SUBITEMS + _C9_RATES)
for _spec in CASES.values():
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec.setdefault('annexParts', (ANNEX,))
    _spec['inputMode'] = IMPORT
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
