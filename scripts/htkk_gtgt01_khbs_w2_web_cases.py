"""Input contract data of the W2 kê khai bổ sung (KHBS) observation cases of 01/GTGT TT80 (menu D1, maTKhai 842, XML 2.8.3; HTKK 5.8.2):
a change of [21], phụ lục 01-2/GTGT removed by the bổ sung, and only 01-2 changed.

The htkk_web producer scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs (lib/htkk-gtgt01-khbs-xml.ts there; gates
KHBS_01GTGT_CT21_RELEASED, KHBS_01GTGT_ANNEX12_REMOVE_RELEASED and KHBS_01GTGT_ANNEX12_ONLY_RELEASED, off) stages per case
declaration-original.xml (the lần đầu C0) and declaration-web.xml (the bổ sung), plus manifest.json. Every file is synthetic and was reviewed
byte for byte; this public repository keeps only their sizes and SHA-256 (never the files). The checks, the native B validation and the
whole-tree comparison are those of htkk_ntnn_khbs_web_cases.py (through htkk_gtgt01_khbs_annex10_web_cases.py, which merges these cases): the declaration KHBS driver
(declaration-amendment-khbs-inspect, HtkkDeclarationKhbs.cs; every round the original import, as the 01-10 cases). Non-gating observation
cases on the HTKK 5.8.2 oracle: the expected values are htkk_web's static reading (docs/KE-KHAI-BO-SUNG-01-GTGT.md "Các dạng bổ sung W2").

What they decide (htkk_web static reading of HTKK 5.8.2; the same IL in 5.8.4 and 5.8.5):
- [21] (cell I_36, Controltype 2, Value/DefaultValue "False"): frmWinToKhai.CollectionStatic01_1_KHBS compares FormatValueDieuChinhStatic
  ("True"/"False") with FormatValueLanTruocStatic of the saved value and writes the [21] row with R/V the two texts, BW "2", so the template
  formulas give ct06 = ct7 = 0; FormatCol4567 then puts the CheckBoxCellType on R/V. The web writes ct04 "True", ct05 "False": the export
  text of those checkbox cells is what the case shows.
- 01-2 removed: D1 Menu sheet 01_2 is Period_DefaultValue/Period_DefaultLock 1 (the sheet stays open, empty). CollectionDynamic01_1_KHBS
  pass 2 writes every previous key against 0; CollectionDetailSoThuePhaiNopTungTinh_01_KHBS pass 2 every previous group, Σ now 0. Also
  shown: whether "Nhập XML" into the bổ sung clears the 01-2 rows carried from the lần đầu.
- Only 01-2 changed: the tờ khai hồ sơ group has no row and RemoveTableF7IfNull drops it."""

PRODUCER = 'scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs'
EXPORTER = 'lib/htkk-gtgt01-khbs-xml.ts'
HTKK_VERSION = '5.8.2'
# Menu D1 and tháng 10/2026: MENUS / PERIODS of htkk_gtgt01_khbs_annex10_web_cases.py, which merges these cases.
IMPORT = 'khbs-web-xml-import-reexport'
_SALE = ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]']
# The lần đầu of both 01-2 cases: [32] 1.000.000, [33] 100.000 and the two-plant 01-2 of the annex web case annex12-two-plants.
_ANNEX12_ORIGINAL = (5089, 'ff9ea7f870fcb4b0474784df65c89bd3a4d7a3594f1bff2387211ad53d8869bf')
CASES = {
    # [21] CHANGED: lần đầu "không phát sinh" ([21] ticked, every amount 0), bổ sung unticked with the 10% sale 1.000.000 / 100.000. Rows
    # [21] (MapMCT D1 caption, ct04 "True", ct05 "False", ct06 = ct7 = 0) then the sale rows; ct7 +100.000 on [40] (tiểu mục 1701), ct10
    # 100.000, ngày lập 13/11/2026 before hạn nộp 20/11/2026 (0 days).
    '01GTGT-khbs-ct21-on-to-sale-M10-2026': {'producerCase': 'gtgt01-khbs-ct21-on-to-sale-m10-2026', 'menuId': 'D1', 'soLan': 1, 'web': (8414, '9f925cb83414c58436475d5de94f1348baba87d95b10fad46e33a42ae07d2dc4'), 'original': (2551, 'fb142348726b183ef2419cc8aeb09ae57d8f34cf959159ba5dfc80f9981793ea'), 'prior': None, 'leafTarget': 283,
        'annexParts': (),
        'expected': {'rows': ['[21]'] + _SALE, 'annexRows': [], 'allocation': 0, 'tongCong7': '100000', 'ct10': '100000', 'ct11': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # 01-2 REMOVED: bổ sung [32] 1.500.000, [33] 150.000 without 01-2. 01-2 group: one row per previous key (each plant's rows share one
    # key) for [11] and [12], -> 0; Muc_I.2: both plants' groups (-7, -3), tongCong_ct11 -10; tongCong_7 50.000 + the unrounded [12] ct7.
    '01GTGT-khbs-annex12-remove-M10-2026': {'producerCase': 'gtgt01-khbs-annex12-remove-m10-2026', 'menuId': 'D1', 'soLan': 1, 'web': (10516, 'b741e4cda0c2e8a971d7b8f85f35a2271d3d4e8dfad90dc75979c9aa51ef369c'), 'original': _ANNEX12_ORIGINAL, 'prior': None, 'leafTarget': 337,
        'annexParts': (), 'originalAnnexParts': ('PLuc_01_2_GTGT',),
        'expected': {'rows': _SALE, 'annexRows': ['[11]', '[11]', '[12]', '[12]'], 'allocation': 2, 'tongCong7': '49996', 'ct10': '50000', 'ct11': '-10', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # ONLY 01-2 CHANGED: the same tờ khai, plant 1's [11] 33,33/66,67 -> 40,00/60,00. No main row (tờ khai group dropped); the 01-2 group:
    # every current row against the first previous row of its key (the rule run 43555407694 confirmed), so plant 2's rows appear too;
    # Muc_I.2 empty (no plant's Σ [12] changes): [10] = [11] = 0, no late date.
    '01GTGT-khbs-annex12-only-M10-2026': {'producerCase': 'gtgt01-khbs-annex12-only-m10-2026', 'menuId': 'D1', 'soLan': 1, 'web': (10655, '0b94517ed0a906d6744d8cbcbf96686056ee57ea2274231ac64ab1a8b92889d1'), 'original': _ANNEX12_ORIGINAL, 'prior': None, 'leafTarget': 346,
        'annexParts': ('PLuc_01_2_GTGT',),
        'expected': {'rows': [], 'annexRows': ['[11]', '[11]', '[11]', '[11]', '[12]', '[12]', '[12]', '[12]'], 'allocation': 0, 'tongCong7': '1', 'ct10': '0', 'ct11': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
}
# Public HTKK catalogue texts of the D1 groups of 01-1/KHBS: Menu sheet names and MaHoSo of the tờ khai and of 01-2, and the MapMCT D1
# codes and captions of the main sheet and of 01-2 (as written there), so a differing export is still retained.
CATALOGUE_TEXTS = frozenset((
    'Tờ khai', '01/GTGT', '0026', '01-2/GTGT', '002601',
    '[21]', 'Thuế giá trị gia tăng còn được khấu trừ kỳ trước chuyển sang', '[22]', '[23]', 'Giá trị của hàng hóa, dịch vụ mua vào',
    '[23a]', 'Trong đó: hàng hóa, dịch vụ nhập khẩu - Giá trị HHDV', '[24]', 'Thuế GTGT của HHDV mùa vào', '[24a]', 'Trong đó: Thuế GTGT của hàng hóa, dịch vụ nhập khẩu',
    '[25]', 'Thuế giá trị gia tăng của hàng hóa, dịch vụ mua vào được khấu trừ kỳ này', '[26]', 'Hàng hóa, dịch vụ bán ra không chịu thuế giá trị gia tăng',
    '[27]', 'Hàng hóa, dịch vụ bán ra chịu thuế giá trị gia tăng - Giá trị HHDV', '[28]', 'Hàng hóa, dịch vụ bán ra chịu thuế giá trị gia tăng - Thuế GTGT',
    '[29]', 'Hàng hoá, dịch vụ bán ra chịu thuế suất 0%', '[30]', 'Hàng hoá, dịch vụ bán ra chịu thuế suất 5% - Giá trị HHDV', '[31]', 'Hàng hoá, dịch vụ bán ra chịu thuế suất 5% - Thuế GTGT',
    '[32]', 'Hàng hoá, dịch vụ bán ra chịu thuế suất 10% - Giá trị HHDV', '[33]', 'Hàng hoá, dịch vụ bán ra chịu thuế suất 10% - Thuế GTGT', '[32a]', 'Hàng hoá, dịch vụ bán ra không tính thuế',
    '[34]', 'Tổng doanh thu và thuế giá trị gia tăng của hàng hóa, dịch vụ bán ra - Giá trị HHDV', '[35]', 'Tổng doanh thu và thuế giá trị gia tăng của hàng hóa, dịch vụ bán ra - Thuế GTGT',
    '[36]', 'Thuế giá trị gia tăng phát sinh trong kỳ', '[37]', '[38]', '[39a]', '[40a]', '[40b]', '[40]', '[41]', '[42]', '[43]',
    '[10]', '[11]', '[12]', 'Số thuế GTGT phải nộp của nhà máy thủy điện', 'Tỷ lệ phân bổ (%)', 'Số thuế phải nộp [12]=[11]x [10]',
    'Thuế giá trị gia tăng hàng sản xuất, kinh doanh trong nước (gồm cả dịch vụ trong lĩnh vực dầu khí)',
))
for _spec in CASES.values():
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec['inputMode'] = IMPORT
    _spec['htkkVersion'] = HTKK_VERSION
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
