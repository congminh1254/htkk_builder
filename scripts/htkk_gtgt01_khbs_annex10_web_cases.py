"""Input contract data of the kê khai bổ sung (KHBS) cases of 01/GTGT TT80 (menu D1, maTKhai 842, XML 2.8.3; HTKK 5.8.2) WITH phụ lục
01-10/GTGT (NQ 204/2025/QH15; Menu sheet 01_10 "PL 142/2024/QH15-174/2024/QH15-204/2025/QH15", XML PLuc/PL_NQ142_GTGT).

The htkk_web producer scripts/generate-htkk-web-gtgt01-khbs-annex10-reference.mjs (lib/htkk-gtgt01-khbs-annex10.ts there; gates
KHBS_01GTGT_ANNEX10_RELEASED and KHBS_01GTGT_ANNEX10_ADD_RELEASED, off) stages per case declaration-original.xml (the lần đầu C0) and
declaration-web.xml (the bổ sung), plus manifest.json. Every file is synthetic and was reviewed byte for byte; this public repository
keeps only their sizes and SHA-256 (never the files). The checks, the native B validation and the whole-tree comparison are those of
htkk_ntnn_khbs_web_cases.py, which merges these cases: the declaration KHBS driver (declaration-amendment-khbs-inspect,
HtkkDeclarationKhbs.cs; every round the original import, as the Z5 cases), not the older D1 KHBS driver, whose lần đầu is typed and
cannot carry the annex. Non-gating observation cases on the HTKK 5.8.2 oracle; the first D1 cases on this driver.

What the cases decide (htkk_web static reading of HTKK 5.8.2; the same IL in 5.8.4 and 5.8.5): MapMCT D1 has five static items of
SheetIndex 7 ((3), (4) mua vào, (3), (6) bán ra, [09]; LoaiThue empty); WinSpreadProcess.GetDMToKhaiPhuLucKHBS lists that sheet after the
tờ khai, and frmWinToKhai.CollectionStatic01_1_KHBS compares them with WinFnProcess.ReadSheet_LanTruoc(7) in their own hồ sơ group
(ma_HSo 002609, ten_HSo the MapMCT SheetName), ct7 0; with no lần trước sheet (annex added) every item gets a row with ct04 "0"."""

PRODUCER = 'scripts/generate-htkk-web-gtgt01-khbs-annex10-reference.mjs'
EXPORTER = 'lib/htkk-gtgt01-khbs-annex10.ts'
HTKK_VERSION = '5.8.2'
MENUS = {'D1': ('842', '2.8.3')}
PERIODS = {'D1': ('M', '10/2026', '01/10/2026', '31/10/2026')}
IMPORT = 'khbs-web-xml-import-reexport'
_Q3 = ('Q', '3/2026', '01/07/2026', '30/09/2026')
_ROWS = ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]']
CASES = {
    # 01-10 on both versions, tháng 10/2026 (hạn 20/11/2026; ngày lập 13/11/2026: no late days). Lần đầu: one 8% purchase 50.000.000,
    # sales 200.000.000 and 100.000.025 ([07] 300.000.025, [08] 6.000.001, [09] 2.000.001), [32] := [07], [33] := 24.000.002. Bổ sung:
    # the second sale -> 150.000.025: nine main rows, ct7 +4.000.000 on [40] (tiểu mục 1701), 01-10 rows (3) bán ra, (6), [09].
    '01GTGT-khbs-annex10-increase-M10-2026': {'producerCase': 'gtgt01-khbs-annex10-increase-m10-2026', 'menuId': 'D1', 'soLan': 1, 'web': (10400, 'b4408c22a593e3a9bd9e6653cfd30498fc58dbb3d8dbeb6d3a194fd9a1fa669a'), 'original': (3669, '642b64b321224dc55fdf598e05b0150153c92e6fdfe29913e0f41de9b4649680'), 'prior': None, 'leafTarget': 329,
        'annexParts': ('PL_NQ142_GTGT',),
        'expected': {'rows': _ROWS, 'annexRows': ['(3)', '(6)', '[09]'], 'tongCong7': '4000000', 'ct10': '4000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # The same on quý 3/2026 (hạn 30/10/2026: 14 late days, ct3b 16.800).
    '01GTGT-khbs-annex10-Q3-2026': {'producerCase': 'gtgt01-khbs-annex10-q3-2026', 'menuId': 'D1', 'period': _Q3, 'soLan': 1, 'web': (10402, 'f6a73d1010a6d24492988a3b05c3f9178b613d2b49f85587d39c2dc68c751bce'), 'original': (3668, 'bdf32a2eb81f90472e84e6579bbf21998bc72de49ec142410036451b895b1f01'), 'prior': None, 'leafTarget': 329,
        'annexParts': ('PL_NQ142_GTGT',),
        'expected': {'rows': _ROWS, 'annexRows': ['(3)', '(6)', '[09]'], 'tongCong7': '4000000', 'ct10': '4000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '16800'}},
    # 01-10 ADDED by the bổ sung: lần đầu without phụ lục ([32] 100.000.000, [33] 10.000.000; round 0 opens and imports without the
    # annex, HtkkDeclarationCasePlans.KhbsAnnexAddedCaseIds); bổ sung with purchase 25.000.000 and sale 100.000.000 ((4) = (6) =
    # 2.000.000, [09] 0), [33] 8.000.000: six main rows and all five 01-10 rows with ct04 "0".
    '01GTGT-khbs-add-annex10-M10-2026': {'producerCase': 'gtgt01-khbs-add-annex10-m10-2026', 'menuId': 'D1', 'soLan': 1, 'web': (9811, '6d1d8a772656c22ae9daf89a0eaa9003a09a693d7d82ca73c590be9f8cda6aff'), 'original': (2617, 'e381cb23d5532e03ba1b0e5c7339b52e12675c3de4586fb74817f5ca64ea58df'), 'prior': None, 'leafTarget': 311,
        'annexParts': ('PL_NQ142_GTGT',), 'originalAnnexParts': (),
        'expected': {'rows': ['[28]', '[33]', '[35]', '[36]', '[40a]', '[40]'], 'annexRows': ['(3)', '(4)', '(3)', '(6)', '[09]'], 'tongCong7': '-2000000', 'ct10': '-2000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
}
# Public HTKK catalogue texts of the 01-10 group of 01-1/KHBS: the MapMCT SheetName, the Menu MaHoSo, the five MapMCT codes and captions.
CATALOGUE_TEXTS = frozenset((
    'PL 142/2024/QH15-174/2024/QH15-204/2025/QH15', '002609', '(3)', '(4)', '(6)', '[09]',
    'Tổng cộng giá trị hàng hóa, dịch vụ mua vào chưa có thuế GTGT được khấu trừ trong kỳ',
    'Tổng cộng thuế GTGT của hàng hóa, dịch vụ mua vào được khấu trừ trong kỳ',
    'Tổng cộng giá trị hàng hóa, dịch vụ chưa có thuế GTGT',
    'Tổng cộng thuế GTGT của hàng hóa, dịch vụ bán ra được giảm',
    'Chênh lệch thuế GTGT của hàng hoá, dịch vụ bán ra và mua vào trong kỳ được áp dụng mức thuế suất thuế giá trị gia tăng 8%',
))
for _spec in CASES.values():
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec['inputMode'] = IMPORT
    _spec['htkkVersion'] = HTKK_VERSION
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
# W2 observation cases of D1 on the same driver (htkk_gtgt01_khbs_w2_web_cases.py: own producer, exporter and catalogue texts; the same
# menu and period).
import importlib.util as _util
import pathlib as _pathlib
_w2_spec = _util.spec_from_file_location('htkk_gtgt01_khbs_w2_web_cases_data', _pathlib.Path(__file__).with_name('htkk_gtgt01_khbs_w2_web_cases.py'))
_w2 = _util.module_from_spec(_w2_spec)
_w2_spec.loader.exec_module(_w2)
if set(_w2.CASES) & set(CASES):
    raise ValueError('CASE_POLICY')
CASES.update(_w2.CASES)
W2_CASES = tuple(_w2.CASES)
