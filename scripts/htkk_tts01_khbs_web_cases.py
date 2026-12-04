"""Input contract data of the kê khai bổ sung (KHBS) cases of 01/TTS TT40/2021, the tờ khai thuế đối với hoạt động cho thuê tài sản (menu
G7, maTKhai 470, XML 2.8.3); HTKK 5.8.5.

The htkk_web producer scripts/generate-htkk-web-tts01-khbs-reference.mjs (lib/htkk-tts01-khbs.ts there; flag KHBS_01TTS_RELEASED, off)
stages per case declaration-original.xml (the lần đầu C0) and declaration-web.xml (the bổ sung lần 1), plus manifest.json. Every file
is synthetic and was reviewed byte for byte; this public repository keeps only their sizes and SHA-256 (never the files). The checks,
the native B validation and the whole-tree comparison are those of htkk_ntnn_khbs_web_cases.py, which merges these cases (driver mode
declaration-amendment-khbs-inspect, HtkkDeclarationKhbs.cs; every round the original import, the bảng kê ticked as in the lần đầu
cases). Non-gating observation cases on the HTKK 5.8.5 oracle (``htkkVersion`` in the manifest); the G7 Menu.xml / MapMCT /
MapMCT_TieuMuc entries, control files, KHBS workbook, templates and schema are the same in 5.8.2 and 5.8.4 (htkk_web
scripts/import-htkk-tts01-khbs-rules.py). The lần đầu inputs are those of the matched 5.8.2 cases 01TTS-individual-one-contract-Y2025,
01TTS-organization-two-individuals-Q3-2026 and 01TTS-organization-monthly-M10-2026 (same workbook and control bytes in 5.8.5).

What the cases decide (htkk_web static reading of HTKK 5.8.5): G7 has KieuKHBS 3, KieuKy 42 and VersionKHBS = VersionXML 2.8.3; it is in
no DVT, DIA_BAN or "Z5,Z6," list, so HTKK writes the generic KHBS_01_TT80_xml.xml / KHBS_01_1_TT80_xml.xml; 01-1/KHBS has one row per
changed static MapMCT item of the tờ khai [23]-[29] (CollectionStatic01_1_KHBS; ma_HSo 0133, ten_HSo 01/TTS), [25] and [29] (LoaiThue 0,
tiểu mục 1701 / 1014) giving ct7 and 01/KHBS Muc_I.1. Every MapMCT item of the bảng kê 01-1/BK-TTS, 01-2/BK-TTS is Manual and
TongHopKhbsMoi skips Manual items, so the unchanged bảng kê gives no automatic row; whether its hồ sơ group (which
CheckNeuNhapThuCong_01_1_KHBS opens for typing) stays out of the export is what these runs show. GetHanNopToKhai has no G7 branch: kỳ
năm 31/12 + 90 days (2025: 31/03/2026, 227 days at the fixed ngày lập 13/11/2026), kỳ quý as 01/GTGT (quý 3/2026: 30/10/2026), kỳ
tháng the 20th. xmlExportTTinChungKHBS rewrites kieuKy only for D_D. Only [27] (tiền phạt, bồi thường) changes, with [28] and [29]. The
public captions, hồ sơ codes and names and the tiểu mục names are accepted from the first run (catalogueTexts), so a differing export
is still retained."""

PRODUCER = 'scripts/generate-htkk-web-tts01-khbs-reference.mjs'
EXPORTER = 'lib/htkk-tts01-khbs.ts'
HTKK_VERSION = '5.8.5'
IMPORT = 'khbs-web-xml-import-reexport'
MENUS = {'G7': ('470', '2.8.3')}
# No menu-wide period: each case carries its own kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay (KieuKy 42: năm, quý, tháng).
PERIODS = {}
_Y2025 = ('Y', '2025', '01/01/2025', '31/12/2025')
_Q3 = ('Q', '3/2026', '01/07/2026', '30/09/2026')
_M10 = ('M', '10/2026', '01/10/2026', '31/10/2026')
_DATE = '2026-11-13'
_ROWS = ['[27]', '[28]', '[29]']
CASES = {
    # Cá nhân, năm 2025, bảng kê 01-1 (lần đầu: the inputs of 01TTS-individual-one-contract-Y2025), [27] 10.000.010 -> 20.000.000: [28]
    # 500.001 -> 1.000.000, [29] 6.500.001 -> 7.000.000; 1014 +499.999; hạn 31/03/2026, 227 days, ct3b 0,03% x 227 x 499.999 = 34.050.
    '01TTS-khbs-increase-Y2025': {'producerCase': 'tts01-khbs-increase-y2025', 'menuId': 'G7', 'soLan': 1, 'period': _Y2025,
        'web': (9292, '3ac587a446e317e3d4cdeb6e87fe78c012912ccf4b0759ab0446df5dedde3783'), 'original': (5833, '40b24980e5fddeeee148b8fa62da6a57999be82196b1f6c427fd5fb6b4874f9c'), 'prior': None, 'leafTarget': 326,
        'annexParts': ('PLuc_01_BK_TTS',),
        'expected': {'rows': _ROWS, 'subitems': [['1014', '499999']], 'ct10': '499999', 'ct3a_1': _DATE, 'ct3a_2': '227', 'ct3b': '34050'}},
    # Same lần đầu, [27] 10.000.010 -> 0: [28] -> 0, [29] -> 6.000.000; 1014 -500.001; 227 days, ct3b -34.050 (the sổ formula keeps the sign).
    '01TTS-khbs-decrease-Y2025': {'producerCase': 'tts01-khbs-decrease-y2025', 'menuId': 'G7', 'soLan': 1, 'period': _Y2025,
        'web': (9271, '0f2b966ad75c9bc3de9ce22f76e0c1aa65426ad159502b174f1db46ccb7f4acc'), 'original': (5833, '40b24980e5fddeeee148b8fa62da6a57999be82196b1f6c427fd5fb6b4874f9c'), 'prior': None, 'leafTarget': 326,
        'annexParts': ('PLuc_01_BK_TTS',),
        'expected': {'rows': _ROWS, 'subitems': [['1014', '-500001']], 'ct10': '-500001', 'ct3a_1': _DATE, 'ct3a_2': '227', 'ct3b': '-34050'}},
    # Tổ chức khai thay, quý 3/2026, bảng kê 01-2 (lần đầu of 01TTS-organization-two-individuals-Q3-2026), [27] 0 -> 4.000.000: [28] 200.000,
    # [29] 2.250.002 -> 2.450.002; 1014 +200.000; hạn 30/10/2026, 14 days, ct3b 840.
    '01TTS-organization-khbs-increase-Q3-2026': {'producerCase': 'tts01-organization-khbs-increase-q3-2026', 'menuId': 'G7', 'soLan': 1, 'period': _Q3,
        'web': (13096, '508e5f10112d9e6ea4db6056e9f81bc882d064a8e8c928d8e8ed2b0ed919ca18'), 'original': (9550, '70f4978218765e084ab3cd46a565303588bb4a11f1effa266ffc04f9ac7f0a79'), 'prior': None, 'leafTarget': 502,
        'annexParts': ('PLuc_02_BK_TTS',),
        'expected': {'rows': _ROWS, 'subitems': [['1014', '200000']], 'ct10': '200000', 'ct3a_1': _DATE, 'ct3a_2': '14', 'ct3b': '840'}},
    # Tổ chức khai thay, tháng 10/2026, bảng kê 01-2 (lần đầu of 01TTS-organization-monthly-M10-2026), [27] 0 -> 1.000.010: [28]
    # ROUND(50.000,5) = 50.001, [29] 2.500.000 -> 2.550.001; 1014 +50.001; hạn 20/11/2026 after the ngày lập: 0 days.
    '01TTS-organization-khbs-increase-M10-2026': {'producerCase': 'tts01-organization-khbs-increase-m10-2026', 'menuId': 'G7', 'soLan': 1, 'period': _M10,
        'web': (9441, 'ef696346241547aeeacbba96021e30d65905dea6a303acbaff567d0bf500e0a5'), 'original': (5998, '1e5215d2376a470826b2fb4a4f071efc5dc74bc6337fafae51c2e43f113e9505'), 'prior': None, 'leafTarget': 332,
        'annexParts': ('PLuc_02_BK_TTS',),
        'expected': {'rows': _ROWS, 'subitems': [['1014', '50001']], 'ct10': '50001', 'ct3a_1': _DATE, 'ct3a_2': '0', 'ct3b': '0'}},
}
# Public HTKK catalogue texts of these 01-1/KHBS and 01/KHBS tables: the hồ sơ codes and names of the tờ khai and of the two bảng kê
# (GetDMToKhaiPhuLucKHBS / GetMaHoSo_01_1_KHBS, in case HTKK writes their Manual groups), the MapMCT codes and captions of the tờ khai
# items [23]-[29] (MapMCT.xml of HTKK 5.8.5) and the DM_MaTM names of tiểu mục 1701 and 1014.
CATALOGUE_TEXTS = frozenset((
    '0133', '01/TTS', '013301', '01-1/BK-TTS', '013302', '01-2/BK-TTS', '1701', '1014',
    'Thuế giá trị gia tăng hàng sản xuất, kinh doanh trong nước (gồm cả dịch vụ trong lĩnh vực dầu khí)',
    'Thuế thu nhập từ hoạt động cho thuê tài sản',
    '[23]', '[24]', '[25]', '[26]', '[27]', '[28]', '[29]',
    'Tổng doanh thu phát sinh trong kỳ', 'Tổng doanh thu tính thuế', 'Tổng số thuế GTGT phải nộp', 'Tổng số thuế TNCN phát sinh trong kỳ',
    'Tiền phạt, bồi thường mà bên cho thuê nhận được theo thoả thuận tại hợp đồng (nếu có)',
    'Tổng số thuế TNCN phải nộp từ nhận tiền phạt, bồi thường (nếu có)', 'Tổng số thuế TNCN phải nộp [29]=[26]+[28]',
))
for _spec in CASES.values():
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec['inputMode'] = IMPORT
    _spec['htkkVersion'] = HTKK_VERSION
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
