"""Input contract data of the kê khai bổ sung (KHBS) cases of 02/QTT-TNCN TT80 (menu B8, 2.7.3; cá nhân tự quyết toán, kèm
02-1/BK-QTT-TNCN).

The htkk_web producer scripts/generate-htkk-web-qtt02-khbs-reference.mjs (docs/KE-KHAI-BO-SUNG-02-QTT-TNCN.md there) stages per
case the same files as the other KHBS cases: declaration-original.xml (the lần đầu C0), declaration-prior.xml (bổ sung lần N-1,
lần 2 only) and declaration-web.xml (the bổ sung), plus manifest.json. Every file is synthetic and was reviewed byte for byte;
this public repository keeps only their sizes and SHA-256 (never the files). The checks, the native B validation and the
whole-tree comparison are those of htkk_ntnn_khbs_web_cases.py, which merges these cases (same driver mode
declaration-amendment-khbs-inspect, HtkkDeclarationKhbs.cs; non-gating observation cases on HTKK 5.8.2).

B8 has KieuKHBS 3 in the HTKK 5.8.2 Menu.xml (the D1 path of "Tổng hợp KHBS"), so a B file carries PL01_KHBS / PL01_1_KHBS
after the case's 02-1/BK-QTT-TNCN annex; every round is the original import (cmdImportXML_Click adds every B8 annex first).
Năm 2025 only: HTKK 5.8.2 refuses đến tháng 12/2026 before 01/12/2026 (CheckTuThangDenThang 0471)."""

PRODUCER = 'scripts/generate-htkk-web-qtt02-khbs-reference.mjs'
EXPORTER = 'lib/htkk-qtt02-khbs.ts'
MENUS = {'B8': ('952', '2.7.3')}
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file of the cases.
PERIODS = {'B8': ('Y', '2025', '', '')}
ANNEX = 'PLuc_02_1_BK_QTT_TNCN'
IMPORT = 'khbs-web-xml-import-reexport'
_ORIGINAL = (3599, '1b0bfba345e5ab2122bad362fd06d6cb73237674cb98f2d56dc4fea7d5f04843')
_INCREASE = (8997, '9f7ca9337239835a3adb8a4f3bde7c5887451104b32c1533d4f1104f2f959425')
# Web files of htkk_web 94d441ce: the 02-1 hồ sơ group 001201 ([16] then [17] of every unchanged row) that HTKK 5.8.2 wrote in
# cohort aaf853d (runs 43818257270, 43818260608, 43818263782, 43818267354; raw exports kept in htkk_web
# tests/fixtures/htkk-qtt02-khbs-native-reexport, reproduced leaf for leaf); 52 more leaves per case.
# Năm 2025 is due 31/03/2026 as GetHanNopToKhai reads it (KieuKy Y), ngày lập 13/11/2026: 227 late days in every case.
CASES = {
    '02QTT-khbs-increase-Y2025': {'producerCase': 'qtt02-khbs-increase-y2025', 'menuId': 'B8', 'soLan': 1, 'web': _INCREASE, 'original': _ORIGINAL, 'prior': None, 'leafTarget': 326,
        'expected': {'rows': ['[20]', '[21]', '[31]', '[32]', '[42]'], 'subitems': [['1001', '3000000']], 'refund': [], 'ct10': '3000000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '204300'}},
    '02QTT-khbs-lan2-Y2025': {'producerCase': 'qtt02-khbs-lan2-y2025', 'menuId': 'B8', 'soLan': 2, 'web': (8999, '0a868182600654f64b50863c0e4d5e6ac7d3ccc7d475c1fca3806794217bc02d'), 'original': _ORIGINAL, 'prior': _INCREASE, 'leafTarget': 326,
        'expected': {'rows': ['[20]', '[21]', '[31]', '[32]', '[42]'], 'subitems': [['1001', '1440000']], 'refund': [], 'ct10': '1440000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '98064'}},
    '02QTT-khbs-decrease-Y2025': {'producerCase': 'qtt02-khbs-decrease-y2025', 'menuId': 'B8', 'soLan': 1, 'web': (8466, 'c0310ba422f5835ef4fbd1d6b3f2fcc7a575df2d6b419eb54d29614c822f2632'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 300,
        'expected': {'rows': ['[33]', '[34]', '[42]'], 'subitems': [['1001', '-1000000']], 'refund': [], 'ct10': '-1000000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '-68100'}},
    # Hoàn qua chuyển khoản on both versions (the reviewed transfer of 02QTT-refund-transfer-Y2025): [34] 20tr → 22tr, [46] 14,12tr
    # → 16,12tr; [45] (LoaiThue 2) goes to Muc_III.
    '02QTT-khbs-refund-Y2025': {'producerCase': 'qtt02-khbs-refund-y2025', 'menuId': 'B8', 'soLan': 1, 'web': (9307, '136bcd8175dfab48cdaa9673e0e7b4f009753c547d15f4a13d9f44da4f8db5f7'), 'original': (3819, '12924fb7cfcec03807839fe4f9cea3e3254b9c467ed59a8007fc63b045d18b06'), 'prior': None, 'leafTarget': 326,
        'expected': {'rows': ['[33]', '[34]', '[44]', '[45]', '[46]'], 'subitems': [['1001', '-2000000']], 'refund': [['1001', '2000000']], 'ct10': '-2000000', 'ct13': '2000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '-136200'}},
    # W8 (htkk_web KHBS_02QTT_DEPENDANTS / ANNEX_SET / HEADER_RELEASED, all false until these match): the 02-1 items [14]…[17] are
    # dynamic (key ct10###ct11###ct13); CollectionDynamic01_1_KHBS writes the current rows first (a new dependant against ""), then
    # the previous rows whose key has no row yet (a removed one against ""), item by item. 'annexRows': mct, key, ct04, ct05.
    # W8: dependant C added: pass 1 writes C's [14]…[17] against "".
    '02QTT-khbs-add-dependant-Y2025': {'producerCase': 'qtt02-khbs-add-dependant-y2025', 'menuId': 'B8', 'soLan': 1, 'web': (11139, '5b5a43a8250a9e459297a5d2ba7a0f0515b8801673297626f7735b4df321480f'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 427,
        'expected': {'rows': ['[24]', '[25]', '[27]', '[31]', '[32]', '[42]', '[44]', '[48]'], 'subitems': [['1001', '-2640000']], 'refund': [], 'ct10': '-2640000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '-179784', 'annexRows': [['[14]', 'NGUOI PHU THUOC C -  - 001220000008', '', '01/05/2020'], ['[15]', 'NGUOI PHU THUOC C -  - 001220000008', '', 'Con'], ['[16]', 'NGUOI PHU THUOC A -  - 001215000001', '01/2025', '01/2025'], ['[16]', 'NGUOI PHU THUOC B -  - GKS-0001', '01/2025', '01/2025'], ['[16]', 'NGUOI PHU THUOC C -  - 001220000008', '', '07/2025'], ['[17]', 'NGUOI PHU THUOC A -  - 001215000001', '06/2025', '06/2025'], ['[17]', 'NGUOI PHU THUOC B -  - GKS-0001', '12/2025', '12/2025'], ['[17]', 'NGUOI PHU THUOC C -  - 001220000008', '', '12/2025']]}},
    # W8: dependant B removed: pass 2 writes B's [14]…[17] against "", the months of the previous version without "/" as HTKK
    # 5.8.2 wrote them in run 46699846208 (htkk_web cecf5d40 follows; new web file).
    '02QTT-khbs-remove-dependant-Y2025': {'producerCase': 'qtt02-khbs-remove-dependant-y2025', 'menuId': 'B8', 'soLan': 1, 'web': (9437, '43d0fe811e8398cf33d5d12eaf5c05450d01d89072bbe426aab973ce815bb281'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 355,
        'expected': {'rows': ['[24]', '[25]', '[27]', '[31]', '[32]', '[42]'], 'subitems': [['1001', '6360000']], 'refund': [], 'ct10': '6360000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '433116', 'annexRows': [['[14]', 'NGUOI PHU THUOC B -  - GKS-0001', '01/03/2018', ''], ['[15]', 'NGUOI PHU THUOC B -  - GKS-0001', 'Con', ''], ['[16]', 'NGUOI PHU THUOC A -  - 001215000001', '01/2025', '01/2025'], ['[16]', 'NGUOI PHU THUOC B -  - GKS-0001', '012025', ''], ['[17]', 'NGUOI PHU THUOC A -  - 001215000001', '06/2025', '06/2025'], ['[17]', 'NGUOI PHU THUOC B -  - GKS-0001', '122025', '']]}},
    # W8: lần đầu without 02-1, bổ sung with A and B.
    '02QTT-khbs-add-annex-Y2025': {'producerCase': 'qtt02-khbs-add-annex-y2025', 'menuId': 'B8', 'soLan': 1, 'web': (10184, '4895265017decdfa82c4b408ebb88e8ebc0875efb5104fd8fe1c3140bc6bc845'), 'original': (2956, '284f61cfcf65a87a67d153b20e6a5abb0668a5bbbc7904e7f407931d679f5663'), 'prior': None, 'leafTarget': 391,
        'expected': {'rows': ['[24]', '[25]', '[27]', '[31]', '[32]', '[42]'], 'subitems': [['1001', '-10320000']], 'refund': [], 'ct10': '-10320000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '-702792', 'annexRows': [['[14]', 'NGUOI PHU THUOC A -  - 001215000001', '', '01/02/2015'], ['[14]', 'NGUOI PHU THUOC B -  - GKS-0001', '', '01/03/2018'], ['[15]', 'NGUOI PHU THUOC A -  - 001215000001', '', 'Con'], ['[15]', 'NGUOI PHU THUOC B -  - GKS-0001', '', 'Con'], ['[16]', 'NGUOI PHU THUOC A -  - 001215000001', '', '01/2025'], ['[16]', 'NGUOI PHU THUOC B -  - GKS-0001', '', '01/2025'], ['[17]', 'NGUOI PHU THUOC A -  - 001215000001', '', '06/2025'], ['[17]', 'NGUOI PHU THUOC B -  - GKS-0001', '', '12/2025']]}},
    # W8: 02-1 removed: the B file carries 02-1 as its default sheet (one empty row, as HTKK wrote in run 46699854622); pass-2
    # months without "/" (htkk_web cecf5d40; new web file).
    '02QTT-khbs-remove-annex-Y2025': {'producerCase': 'qtt02-khbs-remove-annex-y2025', 'menuId': 'B8', 'soLan': 1, 'web': (9784, '64af51415481618ad6c951987d721ef4ca7bdc57599e8ef23e6ce68ca8c38724'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 381,
        'expected': {'rows': ['[24]', '[25]', '[27]', '[31]', '[32]', '[42]'], 'subitems': [['1001', '10320000']], 'refund': [], 'ct10': '10320000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '702792', 'annexRows': [['[14]', 'NGUOI PHU THUOC A -  - 001215000001', '01/02/2015', ''], ['[14]', 'NGUOI PHU THUOC B -  - GKS-0001', '01/03/2018', ''], ['[15]', 'NGUOI PHU THUOC A -  - 001215000001', 'Con', ''], ['[15]', 'NGUOI PHU THUOC B -  - GKS-0001', 'Con', ''], ['[16]', 'NGUOI PHU THUOC A -  - 001215000001', '012025', ''], ['[16]', 'NGUOI PHU THUOC B -  - GKS-0001', '012025', ''], ['[17]', 'NGUOI PHU THUOC A -  - 001215000001', '062025', ''], ['[17]', 'NGUOI PHU THUOC B -  - GKS-0001', '122025', '']]}},
    # W8: Header tenTCCT, dchiTCCT written with [21] 300tr → 330tr: rows as the increase case.
    '02QTT-khbs-header-Y2025': {'producerCase': 'qtt02-khbs-header-y2025', 'menuId': 'B8', 'soLan': 1, 'web': (9073, 'a6f10358f83f7b8ec5efe95b1f8916a742b0ff25fdd0a3e26efe8d495f892111'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 326,
        'expected': {'rows': ['[20]', '[21]', '[31]', '[32]', '[42]'], 'subitems': [['1001', '3000000']], 'refund': [], 'ct10': '3000000', 'ct13': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '227', 'ct3b': '204300', 'annexRows': [['[16]', 'NGUOI PHU THUOC A -  - 001215000001', '01/2025', '01/2025'], ['[16]', 'NGUOI PHU THUOC B -  - GKS-0001', '01/2025', '01/2025'], ['[17]', 'NGUOI PHU THUOC A -  - 001215000001', '06/2025', '06/2025'], ['[17]', 'NGUOI PHU THUOC B -  - GKS-0001', '12/2025', '12/2025']]}},
}
# Public HTKK 5.8.2 catalogue texts of B8 (Project/Menu.xml sheet names and caption, Project/MapMCT.xml Map B8 SheetName and the
# captions of the 02-1/BK-QTT-TNCN items with and without their "[nn] - " prefix) that the native 01-1/KHBS may carry beyond the
# reviewed files. Cohort e0ad917 (runs 43776168729, 43776171044, 43776173361, 43776176073): every export differed in
# PL01_1_KHBS/Muc_A/DSachHSo (child count) and its retention was refused at a text outside the inputs (leaf 206, ten_HSo). With
# these texts and ' - '-joined row keys of input pieces (CATALOGUE_KEY_PATH) the next export can be retained and the web ported.
_CAPTIONS = ('[14] - Ngày sinh', '[15] - Quan hệ với NNT', '[16] - Thời gian được tính giảm trừ trong năm\\ Từ tháng',
             '[17] - Thời gian được tính giảm trừ trong năm\\ Đến tháng')
# Cohort fc800a2 (runs 43790973810, 43790976608, 43790979591, 43790982675): the Header dates matched; DSachHSo still differs in child
# count and retention stopped at native leaf 209 = ct3_ma of the FIRST row of the first hồ sơ group, whose ten_HSo passed: the 02-1
# group comes first and its rows carry the MapMCT codes of the 02-1 items ([14]…[17]), outside the inputs.
_CODES = ('[14]', '[15]', '[16]', '[17]')
CATALOGUE_TEXTS = frozenset(('Tờ khai', '02/QTT-TNCN', '02-1/BK-QTT-TNCN') + _CODES + _CAPTIONS + tuple(c.split(' - ', 1)[1] for c in _CAPTIONS))
CATALOGUE_KEY_PATH = 'PL01_1_KHBS/Muc_A/DSachHSo/BKeHSo/CTietHSo/ChiTiet/ct3_2_ten'
for _spec in CASES.values():
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec['annexParts'] = (ANNEX,)
    _spec['inputMode'] = IMPORT
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
# The lần đầu of 02QTT-khbs-add-annex-Y2025 has no 02-1; every B file has it (the removed one as HTKK's default sheet).
CASES['02QTT-khbs-add-annex-Y2025']['originalAnnexParts'] = ()
