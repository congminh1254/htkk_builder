"""Input contract data of the kê khai bổ sung (KHBS) cases of the quyết toán thuế nhà thầu nước ngoài forms: 02/NTNN TT80/2021 (menu
C9, maTKhai 921, XML 2.5.1), 02/NTNN TT89/2026 (X9, 2013, 3.0.9), 04/NTNN TT80/2021 (D6, 922, 3.0.8) and 04/NTNN TT89/2026 (Y1, 2015,
3.0.9); HTKK 5.8.5.

The htkk_web producer scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs (lib/htkk-ntnn-qt-khbs.ts there; flags
KHBS_02NTNN_TT80_RELEASED, KHBS_02NTNN_TT89_RELEASED, KHBS_04NTNN_TT80_RELEASED, KHBS_04NTNN_TT89_RELEASED, all off) stages per case
declaration-original.xml (the lần đầu C0) and declaration-web.xml (the bổ sung lần 1), plus manifest.json. Every file is synthetic and
was reviewed byte for byte; this public repository keeps only their sizes and SHA-256 (never the files). The checks, the native B
validation and the whole-tree comparison are those of htkk_ntnn_khbs_web_cases.py, which merges these cases (driver mode
declaration-amendment-khbs-inspect, HtkkDeclarationKhbs.cs; every round the original import, the phụ lục ticked as in the lần đầu
cases). Non-gating observation cases on the HTKK 5.8.5 oracle (``htkkVersion`` in the manifest); the four menus' Menu.xml / MapMCT /
MapMCT_TieuMuc entries, control files, KHBS workbooks, templates and schemas are the same in 5.8.2 and 5.8.4 apart from the 5.8.3
Validity dates (htkk_web scripts/import-htkk-ntnn-qt-khbs-rules.py).

What the cases decide (htkk_web static reading of HTKK 5.8.5): the four menus have KieuKHBS 3, KieuKy 22 (PeriodInfo.KieuKy D_D) and
VersionKHBS = VersionXML; they are in no DVT, DIA_BAN or "Z5,Z6," list, so HTKK writes the generic KHBS_01_TT80_xml.xml /
KHBS_01_1_TT80_xml.xml; 01-1/KHBS has one row per changed static MapMCT item of the tờ khai (CollectionStatic01_1_KHBS; ma_HSo 0070 /
0071, ten_HSo 02/NTNN / 04/NTNN), the tax chênh lệch items (5a.5), (5b.5) / (5.5) (LoaiThue 0, tiểu mục 1701 / 1052) giving ct7 and
01/KHBS Muc_I.1; GetHanNopToKhai D_D = đến ngày + 45 days (weekend shift, no DMNgayLe), so the C9 / D6 cases ending 31/08/2026 are due
15/10/2026 and 29 days late at the fixed ngày lập 13/11/2026; xmlExportTTinChungKHBS writes kieuKy "Y" in the fragment Headers. The
phụ lục 02-1/NTNN, 02-2/NTNN stay unchanged in both files: whether their dynamic items (dates (7), (8a), (8b), an empty MST read
back from the saved file) then give no 01-1/KHBS row is what these runs also show. The public captions, hồ sơ codes and names and the
tiểu mục names are accepted from the first run (catalogueTexts), so a differing export is still retained."""

PRODUCER = 'scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs'
EXPORTER = 'lib/htkk-ntnn-qt-khbs.ts'
HTKK_VERSION = '5.8.5'
IMPORT = 'khbs-web-xml-import-reexport'
MENUS = {'C9': ('921', '2.5.1'), 'X9': ('2013', '3.0.9'), 'D6': ('922', '3.0.8'), 'Y1': ('2015', '3.0.9')}
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file: the tờ khai carries kieuKy "Y" and the year of the đến ngày for KieuKy
# 22. TT80 (C9, D6; đến ngày up to 06/10/2026, CheckHLToKhaiTT80 0719): 01/01/2026-31/08/2026; TT89 (X9, Y1; đến ngày from 07/10/2026,
# 0718): 01/07/2026-07/10/2026, the range of the matched lần đầu cases *-to-07-10-2026. HTKK 5.8.5 accepts both today: no notBefore.
_TT80 = ('Y', '2026', '01/01/2026', '31/08/2026')
_TT89 = ('Y', '2026', '01/07/2026', '07/10/2026')
PERIODS = {'C9': _TT80, 'D6': _TT80, 'X9': _TT89, 'Y1': _TT89}
_DATE = '2026-11-13'
CASES = {
    # C9 (lần đầu: the inputs of 02NTNN-TT80-two-annexes-2026 with đến ngày 31/08/2026), (5b.4) 40.000.000 -> 44.000.000: six rows
    # (5.4), (5.5), (5b.4), (5b.5), (7), (7b); 1052 +4.000.000; hạn 15/10/2026, 29 days, ct3b 0,03% x 29 x 4.000.000 = 34.800.
    '02NTNN-TT80-khbs-increase-to-31-08-2026': {'producerCase': 'ntnn02-tt80-khbs-increase-to-31-08-2026', 'menuId': 'C9', 'soLan': 1,
        'web': (8761, 'f98d7187584eb44b03fbf0d31ade6029540bd23514e8fee619354959829caeff'), 'original': (4435, 'dc64d6e12563ea60b7e71477f5fa4d7c0d838836c0dbd72ebe1b979709acc025'), 'prior': None, 'leafTarget': 270,
        'annexParts': ('PL02_1_NTNN', 'PL02_2_NTNN'),
        'expected': {'rows': ['(5.4)', '(5.5)', '(5b.4)', '(5b.5)', '(7)', '(7b)'], 'subitems': [['1052', '4000000']], 'ct10': '4000000', 'ct3a_1': _DATE, 'ct3a_2': '29', 'ct3b': '34800'}},
    # X9 (lần đầu of 02NTNN-TT89-two-annexes-to-07-10-2026), (5a.4) 90.000.000 -> 85.000.000: seven rows, (5.5) and (5a.5) negative
    # ("(1.000.000)", "(5.000.000)"), (7) 4.000.000 -> 0, (8) and (8a) from 0; 1701 -5.000.000; hạn 23/11/2026 (21/11 + Saturday): 0 days.
    '02NTNN-TT89-khbs-decrease-to-07-10-2026': {'producerCase': 'ntnn02-tt89-khbs-decrease-to-07-10-2026', 'menuId': 'X9', 'soLan': 1,
        'web': (8953, 'cf258b2314c6357774cd1097b1fa4f1ffe8ed523e600cb672432267a814a7dad'), 'original': (4393, 'b5a3838d760b9ab07aea6d9cf58cdd416156ee07bf384e66e7e6f985de669cac'), 'prior': None, 'leafTarget': 280,
        'annexParts': ('PL02_1_NTNN', 'PL02_2_NTNN'),
        'expected': {'rows': ['(5.4)', '(5.5)', '(5a.4)', '(5a.5)', '(7)', '(8)', '(8a)'], 'subitems': [['1701', '-5000000']], 'ct10': '-5000000', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
    # D6 (lần đầu: the inputs of 04NTNN-TT80-one-subcontractor-2026 with đến ngày 31/08/2026), (5.4) 100.000.000 -> 110.000.000: three
    # rows (5.4), (5.5), (7); 1052 +10.000.000; 29 days, ct3b 87.000.
    '04NTNN-TT80-khbs-increase-to-31-08-2026': {'producerCase': 'ntnn04-tt80-khbs-increase-to-31-08-2026', 'menuId': 'D6', 'soLan': 1,
        'web': (6703, 'dc28cdb2cc60e03efe0eb7106d7cb07dd8014850d6674cbdb4723b4d16064aff'), 'original': (3177, '2060decad7b3085048a22fddde60ac4a9f7d6321c8f864131a664bd2ea71bd80'), 'prior': None, 'leafTarget': 195,
        'annexParts': ('PL02_2_NTNN',),
        'expected': {'rows': ['(5.4)', '(5.5)', '(7)'], 'subitems': [['1052', '10000000']], 'ct10': '10000000', 'ct3a_1': _DATE, 'ct3a_2': '29', 'ct3b': '87000'}},
    # Y1 (lần đầu of 04NTNN-TT89-one-subcontractor-to-07-10-2026), (5.4) 75.000.000 -> 70.000.000: four rows, (5.5) "(2.000.000)",
    # (7) 3.000.000 -> 0, (8) 0 -> 2.000.000; 1052 -5.000.000; 0 days.
    '04NTNN-TT89-khbs-decrease-to-07-10-2026': {'producerCase': 'ntnn04-tt89-khbs-decrease-to-07-10-2026', 'menuId': 'Y1', 'soLan': 1,
        'web': (7124, 'fb2c9374c74f32fa39c87ca67a2fe5d7af9b54b2dd0a7b8c18fde6489ed2f71c'), 'original': (3333, '96fa7555f21234c27f82b04032b2177f1b5e1aefe06d83503c57d84d650e0a4d'), 'prior': None, 'leafTarget': 208,
        'annexParts': ('PL02_2_NTNN',),
        'expected': {'rows': ['(5.4)', '(5.5)', '(7)', '(8)'], 'subitems': [['1052', '-5000000']], 'ct10': '-5000000', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
}
# Public HTKK catalogue texts of these 01-1/KHBS and 01/KHBS tables: the hồ sơ codes and names, the MapMCT codes and captions of the
# tờ khai items the cases change (MapMCT.xml of HTKK 5.8.5) and the DM_MaTM names of tiểu mục 1701 and 1052.
CATALOGUE_TEXTS = frozenset((
    '0070', '02/NTNN', '0071', '04/NTNN', '1701', '1052',
    'Thuế giá trị gia tăng hàng sản xuất, kinh doanh trong nước (gồm cả dịch vụ trong lĩnh vực dầu khí)',
    'Thuế thu nhập doanh nghiệp từ hoạt động sản xuất kinh doanh (gồm cả dịch vụ trong lĩnh vực dầu khí)',
    '(5.4)', '(5.5)', '(5a.4)', '(5a.5)', '(5b.4)', '(5b.5)', '(7)', '(7b)', '(8)', '(8a)',
    '(5.4) - Số thuế phải nộp của nhà thầu nước ngoài - Quyết toán',
    '(5.5) - Số thuế phải nộp của nhà thầu nước ngoài - Chênh lệch',
    '(5a.4) - Thuế giá trị gia tăng - Quyết toán', '(5a.5) - Thuế giá trị gia tăng - Chênh lệch',
    '(5b.4) - Thuế thu nhập doanh nghiệp - Quyết toán', '(5b.5) - Thuế thu nhập doanh nghiệp - Chênh lệch',
    '(7) - Số thuế còn phải nộp - Quyết toán', '(7b) - Thuế thu nhập doanh nghiệp - Quyết toán',
    '(8) - Số thuế nộp thừa - Quyết toán', '(8a) - Thuế giá trị gia tăng - Quyết toán',
    '(5.4) - Số thuế thu nhập doanh nghiệp phải nộp - Quyết toán', '(5.5) - Số thuế thu nhập doanh nghiệp phải nộp - Chênh lệch',
    '(7) - Số thuế thu nhập doanh nghiệp còn phải nộp - Quyết toán', '(8) - Số thuế thu nhập doanh nghiệp nộp thừa - Quyết toán',
))
for _spec in CASES.values():
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec['inputMode'] = IMPORT
    _spec['htkkVersion'] = HTKK_VERSION
    _spec['period'] = PERIODS[_spec['menuId']]
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
