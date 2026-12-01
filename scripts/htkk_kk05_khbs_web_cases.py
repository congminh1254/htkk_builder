"""Input contract data of the kê khai bổ sung (KHBS) cases of 05/KK-TNCN TT80 (menu L7) and 05/KK-TNCN TT89 (menu Z8).

The htkk_web producer scripts/generate-htkk-web-kk05-khbs-reference.mjs (docs/KE-KHAI-BO-SUNG-05-KK-TNCN.md there) stages per
case the same files as the 01/NTNN KHBS cases: declaration-original.xml (the lần đầu C0), declaration-prior.xml (bổ sung lần
N-1, lần 2 only) and declaration-web.xml (the bổ sung), plus manifest.json. Every file is synthetic and was reviewed byte for
byte; this public repository keeps only their sizes and SHA-256 (never the files). The checks, the native B validation and
the whole-tree comparison are those of htkk_ntnn_khbs_web_cases.py, which merges these cases (same driver mode
declaration-amendment-khbs-inspect, HtkkDeclarationKhbs.cs; non-gating observation cases on HTKK 5.8.2).

Per case: the producer and exporter, the PLuc parts before the two KHBS fragments (05-1/PBT-KK-TNCN for the PBT case, whose
Thuế tỉnh/CCT has no XML leaf and is chosen again in HTKK's grid after each import: inputMode khbs-web-xml-import-tick-reexport)."""

PRODUCER = 'scripts/generate-htkk-web-kk05-khbs-reference.mjs'
EXPORTER = 'lib/htkk-kk05-khbs.ts'
MENUS = {'L7': ('864', '2.9.3'), 'Z8': ('2036', '3.0.9')}
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file of a menu's cases.
PERIODS = {'L7': ('Q', '3/2026', '01/07/2026', '30/09/2026'), 'Z8': ('Q', '4/2026', '01/10/2026', '31/12/2026')}
PBT = 'PLuc_05_1_PBT_KK_TNCN'
IMPORT, IMPORT_TICK = 'khbs-web-xml-import-reexport', 'khbs-web-xml-import-tick-reexport'
_L7_ORIGINAL = (2003, '077189398fbc32706962038d3c135ac16cdb83c5a9b356cbf20442a14919ed65')
_L7_INCREASE = (6355, 'df8340c414ba3298f1abf84e059c22a42f6b32f339a0c4549018ca42da5514aa')
CASES = {
    '05KK-khbs-increase-Q3-2026': {'producerCase': 'kk05-khbs-increase-q3-2026', 'menuId': 'L7', 'soLan': 1, 'web': _L7_INCREASE, 'original': _L7_ORIGINAL, 'prior': None, 'leafTarget': 213,
        'expected': {'rows': ['[21]', '[22]', '[26]', '[27]', '[29]', '[30]'], 'subitems': [['1001', '1000000']], 'allocation': [], 'ct10': '1000000', 'ct11': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '4200'}},
    '05KK-khbs-lan2-Q3-2026': {'producerCase': 'kk05-khbs-lan2-q3-2026', 'menuId': 'L7', 'soLan': 2, 'web': (5145, '03ae8ada9a018fdb827b0d214766b91e788c4ba000e7ddbb4e20ca165636c5fe'), 'original': _L7_ORIGINAL, 'prior': _L7_INCREASE, 'leafTarget': 161,
        'expected': {'rows': ['[29]', '[30]'], 'subitems': [['1001', '500000']], 'allocation': [], 'ct10': '500000', 'ct11': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '2100'}},
    '05KK-khbs-decrease-Q3-2026': {'producerCase': 'kk05-khbs-decrease-q3-2026', 'menuId': 'L7', 'soLan': 1, 'web': (5162, '6ddc7013fecad91c03f5da21164f903b21dd2e28bb2485cd705ebbed4ba9f1db'), 'original': _L7_ORIGINAL, 'prior': None, 'leafTarget': 161,
        'expected': {'rows': ['[29]', '[31]'], 'subitems': [['1001', '-1000000']], 'allocation': [], 'ct10': '-1000000', 'ct11': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '-4200'}},
    '05KK-TT89-khbs-increase-Q4-2026': {'producerCase': 'kk05-tt89-khbs-increase-q4-2026', 'menuId': 'Z8', 'soLan': 1, 'web': (5381, '8b14b2eeaa4b764e09de4f9481936df4bb7d592ff74ebaf7174e1c877eb5bfdc'), 'original': (2239, 'd0e5fbff3b66a826e2200908477affd238dc8f320ade3c922c73d25837f4b906'), 'prior': None, 'leafTarget': 174,
        'expected': {'rows': ['[42]', '[43]'], 'subitems': [['1001', '1000000']], 'allocation': [], 'ct10': '1000000', 'ct11': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # L7 KỲ THÁNG 3/2026 (HTKK takes monthly 05/KK-TNCN until tháng 3/2026): the increase case on a month, its own period.
    '05KK-khbs-increase-M03-2026': {'producerCase': 'kk05-khbs-increase-m03-2026', 'menuId': 'L7', 'soLan': 1, 'web': (6360, '363acc5436766fd2da5e3d64d93113f7ceb3ebf3b13ce21d261f90269bc9d78d'), 'original': (2004, '6dceb1348089e9ccd1d3fb4e7dcc8b25a7c8ca488bcb9716e84fdef430d78be1'), 'prior': None, 'leafTarget': 213,
        'period': ('M', '03/2026', '01/03/2026', '31/03/2026'),
        'expected': {'rows': ['[21]', '[22]', '[26]', '[27]', '[29]', '[30]'], 'subitems': [['1001', '1000000']], 'allocation': [], 'ct10': '1000000', 'ct11': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '207', 'ct3b': '62100'}},
    '05KK-PBT-khbs-Q3-2026': {'producerCase': 'kk05-pbt-khbs-q3-2026', 'menuId': 'L7', 'soLan': 1, 'web': (7460, 'f27e9cf3168a94295e6a80344d7e983ef45554fc3260bd1b5aaa7e9252bcb806'), 'original': (3541, '7f42c909ac6ba799691bf3f560211ce3fb20b4fa94a52ad7b4cc5c5fda70c69e'), 'prior': None, 'leafTarget': 230,
        'annexParts': (PBT,), 'inputMode': IMPORT_TICK,
        'expected': {'rows': ['[29]', '[30]', '[14]'], 'subitems': [['1001', '1000000']], 'allocation': [['00001', '10300', '1000000']], 'ct10': '1000000', 'ct11': '1000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '4200'}},
    # The 05-1/PBT case with the branch's MST (ct08) empty (TT80 does not require it): its 01-1/KHBS key starts with an empty part,
    # written trimmed by the web file (htkk_web lib/htkk-khbs-fragments.ts dotNetTrim) as HTKK exports cells; Muc_I.2 MST empty.
    '05KK-PBT-nomst-khbs-Q3-2026': {'producerCase': 'kk05-pbt-nomst-khbs-q3-2026', 'menuId': 'L7', 'soLan': 1, 'web': (7431, 'b04f39670dc346f449478eb09c0c3b63473ed847e941e8448c7aab4f5f50c68e'), 'original': (3545, 'af7979790358175e67f9e7751902827db28e2376ffe04d29cea97c984b0b97b3'), 'prior': None, 'leafTarget': 230,
        'annexParts': (PBT,), 'inputMode': IMPORT_TICK,
        'expected': {'rows': ['[29]', '[30]', '[14]'], 'subitems': [['1001', '1000000']], 'allocation': [['', '10300', '1000000']], 'ct10': '1000000', 'ct11': '1000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '4200'}},
    # W4 observation cases (htkk_web gates KHBS_05KK_PBT_ROWS/ADD/TT89_PBT/ONLY_RELEASED, all off; producer unreleasedScope): a
    # branch added to a lần đầu with the head office alone (its [10]…[14] against 0, its Muc_I.2 group), the table added on the bổ sung
    # (the lần đầu without it: originalAnnexParts empty), Z8 with the table (no ten_xa cell in the Z8 sheet: empty key part, no Muc_I.2
    # row by static reading) and only the table changed (the tờ khai group dropped).
    '05KK-PBT-khbs-add-row-Q3-2026': {'producerCase': 'kk05-pbt-khbs-add-row-q3-2026', 'menuId': 'L7', 'soLan': 1, 'web': (10595, '10e5661c7c893b121e2b70c12bd451bf4430302b2ff89222788cf563af2b93d3'), 'original': (3020, '5a74bf05462d83c106732e3a2c243ccf7e8b760d6f6f830f2743bca0a47e46b6'), 'prior': None, 'leafTarget': 360,
        'annexParts': (PBT,), 'inputMode': IMPORT_TICK,
        'expected': {'rows': ['[18]', '[19]', '[21]', '[22]', '[26]', '[27]', '[29]', '[30]', '[10]', '[11]', '[12]', '[13]', '[14]'], 'subitems': [['1001', '3000000']], 'allocation': [['00001', '10300', '3000000']], 'ct10': '3000000', 'ct11': '3000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '12600'}},
    '05KK-PBT-khbs-add-annex-Q3-2026': {'producerCase': 'kk05-pbt-khbs-add-annex-q3-2026', 'menuId': 'L7', 'soLan': 1, 'web': (11135, 'd99940bd7f14e525b276615f33cdda5fda13071d1f3fde4bd4df9192e14e1136'), 'original': (2003, '077189398fbc32706962038d3c135ac16cdb83c5a9b356cbf20442a14919ed65'), 'prior': None, 'leafTarget': 360,
        'annexParts': (PBT,), 'originalAnnexParts': (), 'inputMode': IMPORT_TICK,
        'expected': {'rows': ['[29]', '[30]', '[10]', '[10]', '[11]', '[11]', '[12]', '[12]', '[13]', '[13]', '[14]', '[14]'], 'subitems': [['1001', '1000000']], 'allocation': [['9999999997', '10100', '6000000'], ['00001', '10300', '4000000']], 'ct10': '1000000', 'ct11': '10000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '14', 'ct3b': '0'}},
    # Decoded from runs 46700273357 and 46749039821 (KHBS-NATIVE-CASE.md): every current 05-1/PBT row against 0, no Muc_I.2 row.
    '05KK-TT89-PBT-khbs-Q4-2026': {'producerCase': 'kk05-tt89-pbt-khbs-q4-2026', 'menuId': 'Z8', 'soLan': 1, 'web': (10389, '972d73dff1134e0772958a20cf4a013731caa81c27a9634a145f5cd1356731d3'), 'original': (3724, '2be9f14424e207ad2a88ee2edc0619fac48a251a1c9f804e396248990790419d'), 'prior': None, 'leafTarget': 354,
        'annexParts': (PBT,), 'inputMode': IMPORT_TICK,
        'expected': {'rows': ['[42]', '[43]', '[10]', '[10]', '[11]', '[11]', '[12]', '[12]', '[13]', '[13]', '[14]', '[14]'], 'subitems': [['1001', '1000000']], 'allocation': [], 'ct10': '1000000', 'ct11': '0', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    '05KK-PBT-khbs-only-Q3-2026': {'producerCase': 'kk05-pbt-khbs-only-q3-2026', 'menuId': 'L7', 'soLan': 1, 'web': (7483, 'd2b330bf43f6ac2b85acb1d985e6e6191ea73faaec11aae6f722597b8e46654a'), 'original': (3541, '7f42c909ac6ba799691bf3f560211ce3fb20b4fa94a52ad7b4cc5c5fda70c69e'), 'prior': None, 'leafTarget': 228,
        'annexParts': (PBT,), 'inputMode': IMPORT_TICK,
        'expected': {'rows': ['[14]', '[14]'], 'subitems': [], 'allocation': [['9999999997', '10100', '-1000000'], ['00001', '10300', '1000000']], 'ct10': '0', 'ct11': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
}
# Z8 with 05-1/PBT: run 46700273357 (release 46693777660) differed in the 05-1/PBT rows and HTKK's export was refused by the privacy
# check on a text-other leaf (most likely a row key built from the case's own texts in another arrangement). The case gets the public
# HTKK catalogue texts of Z8 (Menu.xml sheet names, MapMCT Z8 MauToKhai / SheetName / MaHoSo, every Z8 caption with and without its
# "[nn] - " prefix, the DM_MaTM name of 1001), and with them the KHBS row-key allowance of catalogue_texts, so its rerun is retained.
_Z8_CAPTIONS = ('Tổng số người lao động', 'Cá nhân cư trú có hợp đồng lao động-tổng số người lao động', 'Tổng số cá nhân đã khấu trừ thuế [17]=[18]+[19]', 'Cá nhân cư trú đã khấu trừ thuế', 'Cá nhân không cư trú đã khấu trừ thuế', 'Tổng thu nhập chịu thuế trả cho cá nhân [20]=[21]+[22]', 'Thu nhập chịu thuế trả cho cá nhân cư trú', 'Thu nhập chịu thuế trả cho cá nhân không cư trú', 'Trong đó: tổng thu nhập chịu thuế từ tiền phí mua bảo hiểm nhân thọ, bảo hiểm không bắt buộc khác của doanh nghiệp bảo hiểm không thành lập tại việt nam cho người lao động', 'Tổng thu nhập được miễn trong kỳ [24]=[25]+[26]+[27]+[28]', 'Theo quy định của hợp đồng dầu khí', 'Từ thực hiện nhiệm vụ khoa học, công nghệ và đổi mới sáng tạo', 'Thu nhập của chuyên gia hỗ trợ khởi nghiệp sáng tạo theo quy định', 'Thu nhập được miễn khác', 'Tổng thu nhập chịu thuế trả cho cá nhân thuộc diện phải khấu trừ thuế [29] = [30]+ [31]', 'Cá nhân cư trú thuộc diện phải khấu trừ thuế', 'Cá nhân không cư trú thuọc diện phải khấu trừ thuế', 'Thu nhập tính thuế [32] = [33] + [34]', 'Thu nhập tính thuế của cá nhân cư trú', 'Thu nhập tính thuế của cá nhân không cư trú', 'Số thuế thu nhập cá nhân phải tự khấu trừ trong kỳ', 'Số thuế được miễn trong kỳ', 'Tổng thu nhập của cá nhân là nhân lực công nghiệp công nghệ số chất lượng cao thuộc trường hợp được miễn thuế', 'Số thuế được miễn của cá nhân là nhân lực công nghiệp công nghệ số chất lượng cao', 'Tổng thu nhập của cá nhân là nhân lực công nghiệp công nghệ số chất lượng cao thuộc trường hợp được miễn thuế', 'Số thuế được miễn của cá nhân là nhân lực công nghệ cao thực hiện hoạt động nghiên cứu và phát triển công nghệ cao hoặc công nghệ chiến lược', 'Số thuế được miễn khác theo quy định', 'Tổng số thuế thu nhập cá nhân đã khấu trừ [42] = [43] + [44]', 'Cá nhân cư trú có số thuế đã khấu trừ', 'Cá nhân không cư trú có số thuế đã khấu trừ', 'Trong đó: tổng số thuế thu nhập cá nhân đã khấu trừ trên tiền phí mua bảo hiểm nhân thọ, bảo hiểm không bắt buộc khác của doanh nghiệp bảo hiểm thành lập tại việt nam cho người lao động', '[10] - Thu nhập chịu thuế trả cho cá nhân', '[11] - Thu nhập chịu thuế thuộc diện khấu trừ', '[12] - Số lượng cá nhân nhận thu nhập', '[13] - Số lượng cá nhân phát sinh khấu trừ thuế', '[14] - Số thuế TNCN đã khấu trừ')
_Z8_CATALOGUE = frozenset(('Tờ khai', '05/KK-TNCN', '05-1/PBT-KK-TNCN', '01-KHBS', '01-1/KHBS', '0001', '000101', 'Thuế thu nhập từ tiền lương, tiền công')
                          + _Z8_CAPTIONS + tuple(c[:c.index(' - ')] for c in _Z8_CAPTIONS if ' - ' in c) + tuple(c[c.index(' - ') + 3:] for c in _Z8_CAPTIONS if ' - ' in c))
CASES['05KK-TT89-PBT-khbs-Q4-2026']['catalogueTexts'] = _Z8_CATALOGUE
for _spec in CASES.values():
    _spec.setdefault('annexParts', ())
    _spec.setdefault('inputMode', IMPORT)
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
