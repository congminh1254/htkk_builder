"""Input contract data of the kê khai bổ sung (KHBS) cases of 01/CNKD TT50/2026 (menu U5, 3.1.0).

The htkk_web producer scripts/generate-htkk-web-cnkd-khbs-reference.mjs (docs/KE-KHAI-BO-SUNG-01-CNKD.md there) stages per case
the same files as the 01/NTNN and 05/KK-TNCN KHBS cases: declaration-original.xml (the lần đầu C0), declaration-prior.xml (bổ
sung lần N-1, lần 2 only) and declaration-web.xml (the bổ sung), plus manifest.json. Every file is synthetic and was reviewed byte
for byte; this public repository keeps only their sizes and SHA-256 (never the files). The checks, the native B validation and
the whole-tree comparison are those of htkk_ntnn_khbs_web_cases.py, which merges these cases (same driver mode
declaration-amendment-khbs-inspect, HtkkDeclarationKhbs.cs; non-gating observation cases on HTKK 5.8.2).

U5 has KieuKHBS "" in the HTKK 5.8.2 Menu.xml: HTKK shows no "Tổng hợp KHBS" for it and its KHBS schema is the declaration
schema, so a B file is the whole declaration with loaiTKhai B and its lần, WITHOUT PL01_KHBS / PL01_1_KHBS (khbsParts empty)
and the driver skips the summary step (HtkkDeclarationCasePlans.KhbsSummary). Per case: the producer and exporter, the PLuc
parts (PL 01 of NQ 43/2026/QH16 for the PL 01 case, whose giảm thuế ticks have no XML leaf and are made again in HTKK's grid
after each import: inputMode khbs-web-xml-import-tick-reexport)."""

PRODUCER = 'scripts/generate-htkk-web-cnkd-khbs-reference.mjs'
EXPORTER = 'lib/htkk-cnkd01-khbs.ts'
MENUS = {'U5': ('1266', '3.1.0')}
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file of the cases.
PERIODS = {'U5': ('Q', '3/2026', '01/07/2026', '30/09/2026')}
PL01 = 'PLuc_01_GiamTNCN_NQ43'
IMPORT, IMPORT_TICK = 'khbs-web-xml-import-reexport', 'khbs-web-xml-import-tick-reexport'
_ORIGINAL = (9696, '7e270183c4ca14d3ef62f980771fa815cc466f33c69724e216bb9f736c3c8e69')
_INCREASE = (9696, 'b4c4aca370bfd4fcd3becc738f3109a222b8de5a4839c63f8076013d08dc4845')
_GTGT, _TNCN, _VAT, _PIT = 'Tổng doanh thu tính thuế GTGT', 'Tổng doanh thu tính thuế TNCN', 'Thuế GTGT còn phải nộp [20]', 'Thuế TNCN còn phải nộp [20]'
CASES = {
    '01CNKD-khbs-increase-Q3-2026': {'producerCase': 'cnkd01-khbs-increase-q3-2026', 'menuId': 'U5', 'soLan': 1, 'web': _INCREASE, 'original': _ORIGINAL, 'prior': None, 'leafTarget': 271,
        'expected': {'lines': [[_GTGT, '50000000'], [_TNCN, '50000000'], [_VAT, '500000'], [_PIT, '250000']], 'total': ['23500000', '24250000']}},
    '01CNKD-khbs-decrease-Q3-2026': {'producerCase': 'cnkd01-khbs-decrease-q3-2026', 'menuId': 'U5', 'soLan': 1, 'web': (9696, '8d1179d77cb9f9503b82c418a62b77047cf53686fbac726c9353678cbc913ed3'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 271,
        'expected': {'lines': [[_GTGT, '-50000000'], [_TNCN, '-50000000'], [_VAT, '-1500000'], [_PIT, '-750000']], 'total': ['23500000', '21250000']}},
    '01CNKD-khbs-lan2-Q3-2026': {'producerCase': 'cnkd01-khbs-lan2-q3-2026', 'menuId': 'U5', 'soLan': 2, 'web': (9696, '31d4306d5424839461e0d2779dd64119f9c65498ad598d43c9a88ae6ea99b6cb'), 'original': _ORIGINAL, 'prior': _INCREASE, 'leafTarget': 271,
        'expected': {'lines': [[_GTGT, '30000000'], [_TNCN, '30000000'], [_VAT, '300000'], [_PIT, '150000']], 'total': ['24250000', '24700000']}},
    # PL 01 of NQ 43/2026/QH16 on both versions (rows 01 and 04 ticked, unchanged): the giảm thuế ticks are made again after each
    # import with the reviewed tick plan of 01CNKD-TT50-310-pl01-three-groups-Q3-2026 (KhbsImportTick).
    '01CNKD-PL01-khbs-Q3-2026': {'producerCase': 'cnkd01-pl01-khbs-q3-2026', 'menuId': 'U5', 'soLan': 1, 'web': (11292, 'cab6505ff79e92309122b16efcef51f4c31172600cf95ee91ecf7d0baa6107bd'), 'original': (11292, 'f6ba21ce092b3622aab70ca0e65b5564e38eb32a81320175bd75723d9eeb647c'), 'prior': None, 'leafTarget': 295,
        'annexParts': (PL01,), 'inputMode': IMPORT_TICK,
        'expected': {'lines': [[_GTGT, '10000000'], [_TNCN, '10000000'], [_VAT, '500000'], [_PIT, '200000']], 'total': ['22150000', '22850000']}},
    # Phụ lục giảm thuế GTGT (annex13, Menu sheet 01-3, XML PLuc/PL_NQ142_GTGT; htkk_web gate KHBS_01CNKD_ANNEX13_RELEASED, off), on both
    # versions, not yet run. Lần đầu: the plain cases' rows plus one 8% purchase and one mục I sale of group 01 (300tr, reduction 600.000,
    # tinhCt14_tk takes it off [14]). The 01-3 rows are typed in the annex (no giảm thuế tick on sheet 0, unlike PL 01), so every round
    # is the plain import. Bổ sung: group 01 and the annex sale 300tr -> 350tr (reduction 700.000): GTGT +400.000, TNCN +250.000. No
    # 3.1.0 lần đầu with this annex has run natively yet: this case decides both.
    '01CNKD-annex13-khbs-Q3-2026': {'producerCase': 'cnkd01-annex13-khbs-q3-2026', 'menuId': 'U5', 'soLan': 1, 'web': (10711, '8a832f417bf12c2d53795ae049ee6be15cdfa91211b33dc7bc2c31fe57d21eb6'), 'original': (10711, '3f976cc911f831457b6cb44867fb1ae3ba4e09524cc519ccbf9dcde8755470f9'), 'prior': None, 'leafTarget': 290,
        'annexParts': ('PL_NQ142_GTGT',),
        'expected': {'lines': [[_GTGT, '50000000'], [_TNCN, '50000000'], [_VAT, '400000'], [_PIT, '250000'], ['Thuế GTGT được giảm (PL NQ 204/2025/QH15)', '100000']], 'total': ['22900000', '23550000']}},
    # Kỳ tháng 10/2026 (htkk_web gate KHBS_01CNKD_MONTHLY_RELEASED, off): the plain rows with ô [02] tháng ticked (E_29); group 01
    # 300tr -> 350tr as the quý increase case. Menu.xml U5 has one KieuKy 21 entry, KieuKHBS "" and VersionKHBS 3.1.0 for every kỳ.
    '01CNKD-khbs-increase-M10-2026': {'producerCase': 'cnkd01-khbs-increase-m10-2026', 'menuId': 'U5', 'soLan': 1, 'web': (9697, '76acfb6989c6b9d5efb40c3804d8baa7b0f8a446289c4df348a056279a215681'), 'original': (9697, 'a7c19a7a51303822abe2e7aecaaf6a4328204dacaf64a0743a9a71ef0fa72c72'), 'prior': None, 'leafTarget': 271,
        'period': ('M', '10/2026', '01/10/2026', '31/10/2026'),
        'expected': {'lines': [[_GTGT, '50000000'], [_TNCN, '50000000'], [_VAT, '500000'], [_PIT, '250000']], 'total': ['23500000', '24250000']}},
    # PL 03 of NQ 43/2026/QH16 on both versions (htkk_web gate KHBS_01CNKD_PL03_RELEASED, off): the lần đầu of 01CNKD-TT50-310-pl03-two-
    # groups-Q3-2026 (rows 01 300tr, 04 200tr, PL 03 mục A group 04 300.000); group 04 200tr -> 250tr. After each import the original L291
    # edit of that case's tick plan runs capNhatToKhai again (KhbsImportTick), as in its lần đầu run.
    '01CNKD-PL03-khbs-Q3-2026': {'producerCase': 'cnkd01-pl03-khbs-q3-2026', 'menuId': 'U5', 'soLan': 1, 'web': (10149, '4d50a8974f4c46fd326e9139a05a870da7198c3c63e83e1a9d86310d0c352c77'), 'original': (10146, 'e026a380a85580f184af808b3043ad39c2b09d881bcc3cc5fcce7ec077172c02'), 'prior': None, 'leafTarget': 281,
        'annexParts': ('PLuc_03_PhaiNop_NQ43',), 'inputMode': IMPORT_TICK,
        'expected': {'lines': [[_GTGT, '50000000'], [_TNCN, '50000000'], [_VAT, '1500000'], [_PIT, '750000']], 'total': ['13800000', '16050000']}},
}
for _spec in CASES.values():
    _spec.setdefault('annexParts', ())
    _spec.setdefault('inputMode', IMPORT)
    # No KHBS fragments in a U5 B file, and no "Tổng hợp KHBS" round step.
    _spec['khbsParts'] = ()
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
