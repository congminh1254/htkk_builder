"""Input contract data of the kê khai bổ sung (KHBS) cases of 04/GTGT, phương pháp trực tiếp: TT89/2026 (menu Z3, maTKhai 2035, XML
3.0.9) and TT80/2021 (menu D4, maTKhai 847, XML 2.7.4); HTKK 5.8.5.

The htkk_web producer scripts/generate-htkk-web-gtgt04-khbs-reference.mjs (lib/htkk-gtgt04-khbs.ts there; gates GTGT04_TT89_KHBS_*,
GTGT04_TT80_KHBS_RELEASED, all off) stages per case declaration-original.xml (the lần đầu C0) and declaration-web.xml (the bổ sung),
plus manifest.json; the lần 2 case also stages declaration-prior.xml (the bổ sung lần 1 of the increase case, byte for byte). Every
file is synthetic and was reviewed byte for byte; this public repository keeps only their sizes and SHA-256 (never the files). The
checks, the native B validation and the whole-tree comparison are those of htkk_ntnn_khbs_web_cases.py, which merges these cases
(driver mode declaration-amendment-khbs-inspect, HtkkDeclarationKhbs.cs; every round the original import). Non-gating observation
cases on the HTKK 5.8.5 oracle (``htkkVersion`` in the manifest); the 04/GTGT files and the KHBS methods they use are the same in
5.8.2, 5.8.4 and 5.8.5 (htkk_web scripts/import-htkk-gtgt04-khbs-rules.py).

What the cases decide (htkk_web static reading of HTKK 5.8.5): D4 and Z3 have KieuKHBS 3 and VersionKHBS = VersionXML, so a B file
carries PL01_KHBS / PL01_1_KHBS and the rounds run "Tổng hợp KHBS"; neither menu is in a DVT, DIA_BAN or "Z5,Z6," list, so HTKK
writes the generic KHBS_01_TT80_xml.xml / KHBS_01_1_TT80_xml.xml (as for 01/TCKT); 01-1/KHBS has one row per changed MapMCT item of
the tờ khai (ma_HSo 0029, ten_HSo 04/GTGT), [31] (LoaiThue 0, tiểu mục 1701) giving ct7 and 01/KHBS Muc_I.1; tiền chậm nộp from
the generic hạn nộp (GetHanNopToKhai has no D4/Z3 branch). Z3 with PL 01-1/GTGT (PL 204/2025/QH15, Menu sheet 01-1, workbook sheet
01_2, XML PLuc/PL_NQ204_GTGT) on both versions: MapMCT Z3 has no item for that sheet (its index-3 items copied from D4 point at the
01-1/KHBS sheet itself), so 01-1/KHBS lists only the tờ khai items; each round's import is completed by the reviewed thuế suất
choices of the lần đầu case 04GTGT-TT89-reduction-annex-M10-2026 (Gtgt04TT89Nckt309.FinishImportXML clears column E). The public
04/GTGT captions, hồ sơ name and code and the tiểu mục name are accepted from the first run (catalogueTexts), so a differing export is
still retained.

W23 (htkk_web gates GTGT04_TT80_KHBS_LATER_RELEASED, GTGT04_TT80_KHBS_ANNEX_RELEASED, GTGT04_TT89_KHBS_ANNEX_ADD_RELEASED, all off):
D4 bổ sung lần 2 (WinFnProcess.ReadSheet_LanTruoc finds the saved lần trước of D4 by GetFileNameLoadKhbs, the D1 path; D4 is not in
its GetFileNameLoadKhbsNew list); D4 with PL 01-3/GTGT on both versions (MapMCT D4 SheetIndex 3: the dynamic items (3)-(6) of mục II
keyed by STT and tên hàng hóa, CollectionDynamic01_1_KHBS, then the static [09]; a second hồ sơ group 002903 "PL 142/2024/QH15-174/
2024/QH15-204/2025/QH15"; 04GTGT-TT80-reduction-annex-Q2-2026 matched with the plain import, so no tick); Z3 adding PL 01-1/GTGT
(round 0 without it, KhbsAnnexAddedCaseIds; round 1 completed by the thuế suất choices of 04GTGT-TT89-reduction-annex-M10-2026).
What only these runs decide: whether (4) (a combobox) gives a row and its text, whether the key is "STT - tên", and whether D4 lần 2
reads its lần trước."""

PRODUCER = 'scripts/generate-htkk-web-gtgt04-khbs-reference.mjs'
EXPORTER = 'lib/htkk-gtgt04-khbs.ts'
HTKK_VERSION = '5.8.5'
MENUS = {'Z3': ('2035', '3.0.9'), 'D4': ('847', '2.7.4')}
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file: Z3 tháng 10/2026 (Z3 starts 10/2026), D4 tháng 9/2026 (D4 ends 09/2026).
PERIODS = {'Z3': ('M', '10/2026', '01/10/2026', '31/10/2026'), 'D4': ('M', '09/2026', '01/09/2026', '30/09/2026')}
# How the driver puts each round's file into HTKK, as the harness records it (probe-htkk-windows.ps1: a case of
# $HtkkNtnnKhbsTickCases, i.e. a 'tick' adapter, is khbs-web-xml-import-tick-reexport). The publisher compares the two exactly
# (publish-htkk-declaration-native-output.py validate_provenance), so the annex case, whose imports are completed by the thuế suất
# choices of KhbsImportTick, must say tick: with the plain mode its matched export (262 leaves, runs 46481608464 and 46497555385)
# was rejected as PROVENANCE before retention.
IMPORT, IMPORT_TICK = 'khbs-web-xml-import-reexport', 'khbs-web-xml-import-tick-reexport'
_Q4 = ('Q', '4/2026', '01/10/2026', '31/12/2026')
_Q3 = ('Q', '3/2026', '01/07/2026', '30/09/2026')
# Z3 lần đầu (the inputs of the native-matched 04GTGT-TT89-one-group-M10-2026) and its bổ sung lần 1, the prior of the lần 2 case.
_Z3_ONE = (2666, '626d8bdc374a3e684279b0e9be945ad598a599d1f097c75328ed4b853523499c')
_Z3_INCREASE = (6997, 'a1329ec074c5bc8dbb4e9e85303f80b03f6c5c7e921edc131382ebe65df1e0db')
_Z3_ROWS = ['[22]', '[23]', '[30]', '[31]', '[30]', '[32]']
_D4_ONE = (2395, 'a35f2ed22f82568f2350e1bdb608c885540c1a9e352b2def4c015e728a30b576')
_D4_INCREASE = (6472, 'e8e461399c38497f51cac2bbc7e5f522a87ebb034d7bdaac4c07945515bac23a')
_DATE = '2026-11-13'
CASES = {
    # Z3 tháng 10/2026 (hạn 20/11/2026; ngày lập 13/11/2026: no late days): [22] 200.000.000 -> 250.000.000; six rows, 1701 +500.000.
    '04GTGT-TT89-khbs-increase-M10-2026': {'producerCase': 'gtgt04-tt89-khbs-increase-m10-2026', 'menuId': 'Z3', 'soLan': 1, 'web': _Z3_INCREASE, 'original': _Z3_ONE, 'prior': None, 'leafTarget': 229,
        'expected': {'rows': _Z3_ROWS, 'subitems': [['1701', '500000']], 'ct10': '500000', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
    # [22] -> 150.000.000 and [21a] 5.000.000 -> 3.000.000: seven rows, 1701 -500.000.
    '04GTGT-TT89-khbs-decrease-M10-2026': {'producerCase': 'gtgt04-tt89-khbs-decrease-m10-2026', 'menuId': 'Z3', 'soLan': 1, 'web': (7270, '180df7b320cbf1ca2bda5b56974634ddded83f1452b03a59bceaa51cf76caef1'), 'original': _Z3_ONE, 'prior': None, 'leafTarget': 242,
        'expected': {'rows': ['[22]', '[23]', '[30]', '[31]', '[21a]', '[30]', '[32]'], 'subitems': [['1701', '-500000']], 'ct10': '-500000', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
    # Bổ sung lần 2 on the increase: [22] 250.000.000 -> 280.000.000 against the saved bs1; 1701 +300.000.
    '04GTGT-TT89-khbs-lan2-increase-M10-2026': {'producerCase': 'gtgt04-tt89-khbs-lan2-increase-m10-2026', 'menuId': 'Z3', 'soLan': 2, 'web': (6997, 'd8c48d41a2e50b3edd465734e2e8f36f353f84604260ce2a3b1c1220c5e524a1'), 'original': _Z3_ONE, 'prior': _Z3_INCREASE, 'leafTarget': 229,
        'expected': {'rows': _Z3_ROWS, 'subitems': [['1701', '300000']], 'ct10': '300000', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
    # Z3 quý 4/2026 (hạn 01/02/2027): lần đầu of 04GTGT-TT89-quarter-Q4-2026; [24] 150.000.000 -> 170.000.000, 1701 +1.000.000.
    '04GTGT-TT89-khbs-increase-Q4-2026': {'producerCase': 'gtgt04-tt89-khbs-increase-q4-2026', 'menuId': 'Z3', 'period': _Q4, 'soLan': 1, 'web': (7069, 'e8c0bd92b53e91bce12785478381284733aeb0bd6afea33d4d6e72e0143d5b53'), 'original': (2678, '2dba29d6893b26366541916e80fc532bf5f3119a26acba8dbb22b6efa95e7e88'), 'prior': None, 'leafTarget': 229,
        'expected': {'rows': ['[24]', '[25]', '[30]', '[31]', '[30]', '[32]'], 'subitems': [['1701', '1000000']], 'ct10': '1000000', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
    # Z3 with PL 01-1/GTGT on both versions (lần đầu of 04GTGT-TT89-reduction-annex-M10-2026): row A 123.456.750 -> 150.000.000 (1%):
    # [22] 123.458.000 -> 150.001.250, [23] 987.663 -> 1.200.010; six tờ khai rows, no annex row, 1701 +212.347.
    '04GTGT-TT89-khbs-annex-M10-2026': {'producerCase': 'gtgt04-tt89-khbs-annex-m10-2026', 'menuId': 'Z3', 'soLan': 1, 'web': (8726, '162b682f0c7031ec6ba2b95391fc521d4783d6336c2c83a65309295f97258163'), 'original': (4409, 'c33cc5bca46e814dd761d6915b308037e7717717430199ef104af389d41c7a41'), 'prior': None, 'leafTarget': 262,
        'annexParts': ('PL_NQ204_GTGT',), 'inputMode': IMPORT_TICK,
        'expected': {'rows': _Z3_ROWS, 'subitems': [['1701', '212347']], 'ct10': '212347', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
    # D4 tháng 9/2026 (hạn 20/10/2026: 24 late days): lần đầu of 04GTGT-TT80-one-group-M09-2026; [22] 200.000.000 -> 260.000.000;
    # five rows, 1701 +600.000, ct3b 0,03% x 24 x 600.000 = 4.320.
    '04GTGT-TT80-khbs-increase-M09-2026': {'producerCase': 'gtgt04-tt80-khbs-increase-m09-2026', 'menuId': 'D4', 'soLan': 1, 'web': _D4_INCREASE, 'original': _D4_ONE, 'prior': None, 'leafTarget': 205,
        'expected': {'rows': ['[22]', '[23]', '[30]', '[31]', '[32]'], 'subitems': [['1701', '600000']], 'ct10': '600000', 'ct3a_1': _DATE, 'ct3a_2': '24', 'ct3b': '4320'}},
    # D4 quý 3/2026 (hạn 30/10/2026: 14 late days): lần đầu of 04GTGT-TT80-quarter-Q3-2026; [28] 30.000.000 -> 20.000.000 and [21]
    # 0 -> 2.000.000; six rows ([21] first, an amount on D4), 1701 -200.000, ct3b -840.
    '04GTGT-TT80-khbs-decrease-Q3-2026': {'producerCase': 'gtgt04-tt80-khbs-decrease-q3-2026', 'menuId': 'D4', 'period': _Q3, 'soLan': 1, 'web': (6748, '20b800f18a3c715666e6b9e1f934b6ff1aa20a691af1afa8f04791be810a4bca'), 'original': (2400, 'b36115d0838754e7d7de55208e0f4441140ae440fdfc5dcb7724e2768e890537'), 'prior': None, 'leafTarget': 218,
        'expected': {'rows': ['[21]', '[28]', '[29]', '[30]', '[31]', '[32]'], 'subitems': [['1701', '-200000']], 'ct10': '-200000', 'ct3a_1': _DATE, 'ct3a_2': '14', 'ct3b': '-840'}},
    # W23. D4 bổ sung lần 2 on the D4 increase: [22] 260.000.000 -> 280.000.000 against the saved bs1; 1701 +200.000, ct3b
    # 0,03% x 24 x 200.000 = 1.440.
    '04GTGT-TT80-khbs-lan2-increase-M09-2026': {'producerCase': 'gtgt04-tt80-khbs-lan2-increase-m09-2026', 'menuId': 'D4', 'soLan': 2, 'web': (6472, '4bd8813e29543b17d65f7679c41910875a67f66f7520185119dbf026e924f8d9'), 'original': _D4_ONE, 'prior': _D4_INCREASE, 'leafTarget': 205,
        'expected': {'rows': ['[22]', '[23]', '[30]', '[31]', '[32]'], 'subitems': [['1701', '200000']], 'ct10': '200000', 'ct3a_1': _DATE, 'ct3a_2': '24', 'ct3b': '1440'}},
    # W23. D4 quý 3/2026 with PL 01-3/GTGT on both versions (the five rows of 04GTGT-TT80-reduction-annex-Q2-2026): row A 123.456.750
    # -> 150.000.000 (1%). Tờ khai group: [22] 123.458.000 -> 150.001.250, [23] 987.663 -> 1.200.010, [30], [31], [32]; annex group
    # 002903: (3) and (6) of key "1 - HANG HOA A - GIẢ LẬP", then [09] 1.258.028 -> 1.311.114. 1701 +212.347, 14 days, ct3b 892.
    '04GTGT-TT80-khbs-annex-Q3-2026': {'producerCase': 'gtgt04-tt80-khbs-annex-q3-2026', 'menuId': 'D4', 'period': _Q3, 'soLan': 1, 'web': (9380, '106a1313a9ed2e041f2bf19a483edc0edb9853244ef420bcc9ef2538b8853911'), 'original': (4137, '4956d13523059904343bfbf579a2a431efc3a0e3a45e9fe05c8efd952b70c9c5'), 'prior': None, 'leafTarget': 279,
        'annexParts': ('PL_NQ142_GTGT',),
        'expected': {'rows': ['[22]', '[23]', '[30]', '[31]', '[32]'], 'annexRows': ['(3) 1 - HANG HOA A - GIẢ LẬP', '(6) 1 - HANG HOA A - GIẢ LẬP', '[09]'], 'subitems': [['1701', '212347']], 'ct10': '212347', 'ct3a_1': _DATE, 'ct3a_2': '14', 'ct3b': '892'}},
    # W23. Z3 tháng 10/2026, the bổ sung ADDS PL 01-1/GTGT (the five rows of 04GTGT-TT89-reduction-annex-M10-2026); the lần đầu has
    # no phụ lục and types each group's doanh thu as the annex totals it, so only the thuế falls: [23], [25], [27], [29], [31]; no
    # annex row; 1701 -1.258.028.
    '04GTGT-TT89-khbs-add-annex-M10-2026': {'producerCase': 'gtgt04-tt89-khbs-add-annex-m10-2026', 'menuId': 'Z3', 'soLan': 1, 'web': (8583, '15c44a14979e9c0e3c2e839351545919c7edb1c3c751799b2a479ba61bff0b11'), 'original': (2705, '1dc88e05e83e7e487c9344075b3c837de2c8cac3c389a618f27a01f8bd051101'), 'prior': None, 'leafTarget': 249,
        'annexParts': ('PL_NQ204_GTGT',), 'originalAnnexParts': (), 'inputMode': IMPORT_TICK,
        'expected': {'rows': ['[23]', '[25]', '[27]', '[29]', '[31]'], 'subitems': [['1701', '-1258028']], 'ct10': '-1258028', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
}
# Public HTKK catalogue texts of these 01-1/KHBS and 01/KHBS tables: the hồ sơ code and name, the MapMCT codes and captions of D4 / Z3
# (MapMCT.xml of HTKK 5.8.5) and the DM_MaTM name of tiểu mục 1701.
CATALOGUE_TEXTS = frozenset((
    '0029', '04/GTGT', '1701', 'Thuế giá trị gia tăng hàng sản xuất, kinh doanh trong nước (gồm cả dịch vụ trong lĩnh vực dầu khí)',
    '[21]', '[21a]', '[21b]', '[22]', '[23]', '[24]', '[25]', '[26]', '[27]', '[28]', '[29]', '[30]', '[31]', '[32]', '[36]', '[37]',
    '[21] - Doanh thu chịu thuế suất 0% và không chịu thuế',
    '[22] - Doanh thu chịu thuế giá trị gia tăng - Phân phối, cung cấp hàng hoá',
    '[23] - Thuế giá trị gia tăng phải nộp - Phân phối, cung cấp hàng hoá',
    '[24] - Doanh thu chịu thuế giá trị gia tăng - Dịch vụ, xây dựng không bao thầu nguyên vật liệu',
    '[25] - Thuế giá trị gia tăng phải nộp - Dịch vụ, xây dựng không bao thầu nguyên vật liệu',
    '[28] - Doanh thu chịu thuế giá trị gia tăng - Hoạt động kinh doanh khác',
    '[29] - Thuế giá trị gia tăng phải nộp - Hoạt động kinh doanh khác',
    '[30] - Doanh thu chịu thuế giá trị gia tăng - Doanh thu và số thuế phải nộp',
    '[31] - Thuế giá trị gia tăng phải nộp - Doanh thu và số thuế phải nộp',
    '[32] - Tổng doanh thu',
    # W23: Z3 [27] and [31]; the D4 PL 01-3 group (MapMCT D4 SheetIndex 3 SheetName, Menu sheet 01-3 MaHoSo, the MCT and the captions
    # without their "(n) - " prefix as UpdateCtForDoiTac writes them, [09]).
    '[27] - Thuế giá trị gia tăng phải nộp - Sản xuất, vận tải, dịch vụ có gắn với hàng hoá, xây dựng có bao thầu nguyên vật liệu',
    '[31] - Tổng Thuế giá trị gia tăng phải nộp',
    '002903', 'PL 142/2024/QH15-174/2024/QH15-204/2025/QH15', '(3)', '(4)', '(5)', '(6)', '[09]',
    'Giá trị hàng hóa, dịch vụ chưa có thuế GTGT/ Doanh thu hàng hoá, dịch vụ chịu thuế',
    'Thuế suất/ Tỷ lệ tính thuế GTGT theo quy định', 'Thuế suất/ Tỷ lệ tính thuế GTGT sau giảm',
    'Thuế GTGT của hàng hóa, dịch vụ bán ra được giảm',
    'Chênh lệch thuế GTGT của hàng hoá, dịch vụ bán ra và mua vào trong kỳ được áp dụng mức thuế suất thuế giá trị gia tăng 8%',
))
for _spec in CASES.values():
    _spec.setdefault('annexParts', ())
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec.setdefault('inputMode', IMPORT)
    _spec['htkkVersion'] = HTKK_VERSION
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
