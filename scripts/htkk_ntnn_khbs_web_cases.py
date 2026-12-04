"""Input contract of the kê khai bổ sung (KHBS) cases of 01/NTNN TT80 (menu I9) and 01/NTNN, NCCNN TT89 (menu Y8).

The htkk_web producer scripts/generate-htkk-web-ntnn-khbs-reference.mjs (docs/KE-KHAI-BO-SUNG-01-NTNN.md there) stages per
case: declaration-original.xml (the lần đầu C0 HTKK must import and save first), declaration-prior.xml (bổ sung lần N-1,
lần 2 only, imported, summarised and saved before lần N) and declaration-web.xml (the bổ sung to import, summarise with
"Tổng hợp KHBS", export and compare), plus manifest.json. Every file is synthetic and was reviewed byte for byte: the
contract pins each file's size and SHA-256, so any other value is refused before it can reach a Windows runner. The
structural checks below repeat what the pins already imply in a form that fails with a bounded code (namespace, no comment,
web service identity, synthetic NNT/signer, declaration identity, loaiTKhai/soLan of each file).

This repository is public, so the reviewed files never enter it: only their pins do (tests pin synthetic in-memory files of their
own, ntnn_khbs_test_support.py). Registered cases of driver mode declaration-amendment-khbs-inspect (HtkkDeclarationKhbs.cs),
non-gating, HTKK 5.8.2; the native B export is checked against the staged files themselves (validate_native_output).
No value, path or text of a file is ever reported; errors are bounded codes.

The same driver mode runs the 05/KK-TNCN KHBS cases (L7, Z8): their pins and per-case settings (producer, exporter, PLuc parts
before the KHBS fragments, input mode) live in htkk_kk05_khbs_web_cases.py and are merged into CASES, MENUS and PERIODS here,
so every reader of this contract (fetch, publishers, probe lists) covers them with the same checks. The 01/CNKD KHBS cases (U5)
are merged the same way from htkk_cnkd_khbs_web_cases.py; their B files carry no KHBS fragment (per-case khbsParts empty: U5 has
KieuKHBS "" in HTKK 5.8.2, so its bổ sung is the declaration itself with loaiTKhai B). The 02/QTT-TNCN KHBS cases (B8, KieuKHBS
3, 02-1/BK-QTT-TNCN before the two fragments) are merged the same way from htkk_qtt02_khbs_web_cases.py, the 05/QTT-TNCN ones
(B9, 05-1 and 05-3 before the fragments) from htkk_qtt05_khbs_web_cases.py, and the 03/TNDN KHBS
cases (N8, KieuKHBS 3, 03-1A/TNDN before the two fragments) from htkk_tndn03_khbs_web_cases.py, the 03/NTNN KHBS cases (J1,
KieuKHBS 3 like I9, no annex; every import completed by the rates typed again) from htkk_ntnn03_khbs_web_cases.py; the 01/TCKT 3.1.0
KHBS cases (Y7, KieuKHBS 3, its bảng kê before the two fragments, ngayKy compared as an export date) from htkk_tckt01_khbs_web_cases.py;
the 01/GTGT TT89/2026 KHBS cases (Z5, KieuKHBS 3, no phụ lục, the HTKK 5.8.4 oracle named by the case's ``htkkVersion``) from
htkk_gtgt01_tt89_khbs_web_cases.py; the 04/GTGT KHBS cases (D4 2.7.4, Z3 3.0.9, KieuKHBS 3, HTKK 5.8.5; Z3 also with PL 01-1/GTGT
before the two fragments) from htkk_gtgt04_khbs_web_cases.py; the 02/NTNN, 04/NTNN quyết toán KHBS cases (C9, X9, D6, Y1, KieuKHBS 3,
KieuKy 22, HTKK 5.8.5; 02-1/NTNN and 02-2/NTNN before the two fragments) from htkk_ntnn_qt_khbs_web_cases.py; the 01/TTS KHBS cases (G7,
KieuKHBS 3, KieuKy 42, HTKK 5.8.5; the bảng kê 01-1/BK-TTS or 01-2/BK-TTS before the two fragments, each case its own kỳ) from
htkk_tts01_khbs_web_cases.py."""
import hashlib
import importlib.util
import io
import pathlib
import re
import xml.etree.ElementTree as ET

NS = 'http://kekhaithue.gdt.gov.vn/TKhaiThue'
XSI = 'http://www.w3.org/2001/XMLSchema-instance'
WEB_NAME, ORIGINAL_NAME, PRIOR_NAME, MANIFEST_NAME = 'declaration-web.xml', 'declaration-original.xml', 'declaration-prior.xml', 'manifest.json'
PRODUCER = 'scripts/generate-htkk-web-ntnn-khbs-reference.mjs'
EXPORTER = 'lib/htkk-ntnn01-khbs.ts'
PREAMBLE = '<?xml version="1.0" encoding="UTF-8"?>\n<HSoThueDTu '
MAX_XML = 262144
FIXED_DATE = '2026-11-13'


def fixed_date(case_id):
    """Ngày lập of a case's files and of its bổ sung (mskNgayLapKHBS): the fixed 13/11/2026, or the case's own ``fixedDate`` (the
    W9 năm 2026 03/TNDN cases sign on 04/01/2027, after the year they amend; HtkkDeclarationCasePlans.KhbsDateText)."""
    return case(case_id).get('fixedDate', FIXED_DATE)
SERVICE = ('CCKK', 'Công cụ Kê khai', '0.9.2', 'hotrokekhai.net — Công cụ Kê khai, công cụ độc lập')
MST, NAME, SIGNER = '9999999997', 'NNT KIEM THU GIA LAP - KHONG NOP', 'NGUOI KY GIA LAP'
MENUS = {'I9': ('838', '2.5.1'), 'Y8': ('2012', '3.0.9')}
CODES = frozenset(('CASE', 'NAMES', 'MANIFEST', 'SIZE', 'HASH', 'ENCODING', 'DECLARATION', 'PARSE', 'NAMESPACE', 'SERVICE', 'IDENTITY', 'AMENDMENT'))
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file of a menu's cases.
PERIODS = {'I9': ('M', '09/2026', '01/09/2026', '30/09/2026'), 'Y8': ('M', '10/2026', '01/10/2026', '31/10/2026')}
CASES = {
    '01NTNN-khbs-grossup-lan1-M09-2026': {'producerCase': 'ntnn01-khbs-grossup-lan1-m09-2026', 'menuId': 'I9', 'soLan': 1, 'web': (7585, 'd91fa8e927d1fe263b3cdaeab60c75ea776c9f46d42bd4baf2fbed2be547b6b6'), 'original': (2256, '98ff814c3aa9d0449b3fd5d9f6c69877d9f0a3433916003bb45034d8d7fb6ff4'), 'prior': None,
        'leafTarget': 216, 'expected': {'rows': ['(5)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1701', '540166'], ['1052', '540166']], 'ct10': '1080332', 'ct3a_1': '2026-11-13', 'ct3a_2': '24', 'ct3b': '7778'}},
    '01NTNN-khbs-lan2-M09-2026': {'producerCase': 'ntnn01-khbs-lan2-m09-2026', 'menuId': 'I9', 'soLan': 2, 'web': (6135, '4a9895019abed4cba91715765dffe258c58462892652303328bafe4e6bcc8a6a'), 'original': (2256, '98ff814c3aa9d0449b3fd5d9f6c69877d9f0a3433916003bb45034d8d7fb6ff4'), 'prior': (7585, 'd91fa8e927d1fe263b3cdaeab60c75ea776c9f46d42bd4baf2fbed2be547b6b6'),
        'leafTarget': 174, 'expected': {'rows': ['(10)', '(13)', '(14)'], 'subitems': [['1052', '459834']], 'ct10': '459834', 'ct3a_1': '2026-11-13', 'ct3a_2': '24', 'ct3b': '3311'}},
    '01NTNN-khbs-decrease-M09-2026': {'producerCase': 'ntnn01-khbs-decrease-m09-2026', 'menuId': 'I9', 'soLan': 1, 'web': (6173, 'db4660ab21a6d56084e17aba8b9599584ba820d8851e4f5c456f8bf96635588e'), 'original': (2256, '98ff814c3aa9d0449b3fd5d9f6c69877d9f0a3433916003bb45034d8d7fb6ff4'), 'prior': None,
        'leafTarget': 174, 'expected': {'rows': ['(12)', '(13)', '(14)'], 'subitems': [['1052', '-1000000']], 'ct10': '-1000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '24', 'ct3b': '-7200'}},
    '01NTNN-NCCNN-khbs-part1-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-part1-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (9307, '349aec81f924153b9c0a4d57bca8f026d57e5698504083e0a22f9c1a5a9e412d'), 'original': (3742, '84942b95573d8c64dc60c9c765674765ec253b340716320a3fb0908ff688dd03'), 'prior': None,
        'leafTarget': 265, 'expected': {'rows': ['(5)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1701', '1000000'], ['1052', '1000000']], 'ct10': '2000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    '01NTNN-NCCNN-khbs-part2-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-part2-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (8748, 'b289ac26290d25dd376ee1951d0ae4cc8496bef481d12f66b681cf50f304f5e6'), 'original': (3940, 'c12296c09bd11817f5dfa2e07ba76d1c530034a4d909ae3bccbaea0d0ec97ff0'), 'prior': None,
        'leafTarget': 249, 'expected': {'rows': ['(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1052', '4000000']], 'ct10': '4000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    '01NTNN-NCCNN-khbs-lan2-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-lan2-m10-2026', 'menuId': 'Y8', 'soLan': 2, 'web': (7918, '0b55fe92318e50f6918a404436e903382847d871c1ba09147ae795b152e4e130'), 'original': (3742, '84942b95573d8c64dc60c9c765674765ec253b340716320a3fb0908ff688dd03'), 'prior': (9307, '349aec81f924153b9c0a4d57bca8f026d57e5698504083e0a22f9c1a5a9e412d'),
        'leafTarget': 223, 'expected': {'rows': ['(10)', '(13)', '(14)'], 'subitems': [['1052', '1000000']], 'ct10': '1000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # Y8 phần I with (4) ngày hợp đồng empty and phần II with the supplier's (6) ngày thanh toán empty: the 01-1/KHBS row key ends
    # with an empty part; the web file writes it trimmed (htkk_web lib/htkk-khbs-fragments.ts dotNetTrim), as HTKK exports cells.
    '01NTNN-NCCNN-khbs-part1-nodate-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-part1-nodate-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (9241, 'ed1267aac880d97619af5990dc7852fdd1da1878fb573b91becc9d5bf04615f1'), 'original': (3742, 'b0f72ea65da9ed252686a318e5f92e96b20a4b170434ddc0af9491fb4daa6358'), 'prior': None,
        'leafTarget': 265, 'expected': {'rows': ['(5)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1701', '1000000'], ['1052', '1000000']], 'ct10': '2000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    '01NTNN-NCCNN-khbs-part2-nodate-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-part2-nodate-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (8693, '73ca63d4b97869ac7acfed4c6d5d9befe068113fc8da7061ed1563c0029193d3'), 'original': (3940, '8b1416a35f005db14bfb54cc3e9f61fa14a21cab0fe1c9ce30e00025eabdd497'), 'prior': None,
        'leafTarget': 249, 'expected': {'rows': ['(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1052', '4000000']], 'ct10': '4000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # HTKK 5.8.5 observation cases (adapter 01-ntnn-nccnn-tt89-3.0.9-khbs-585, ``htkkVersion`` 5.8.5 in the manifest; HTKK-5.8.5-IMPACT.md).
    # The htkk_web producer makes them under its 5.8.5 rules (htkkRules '5.8.5', data/htkk-585-y8-khbs-rules.json there), the same
    # lần đầu files as the 5.8.2 cases they mirror. Mục II: MapMCT_TieuMuc 5.8.5 gives ThueNCCNN [9] 1749 and [13] 1099, ThueCNKCT [9]
    # 1701 and [13] 1003 (no longer 1052), and MapMCT 5.8.5 reads the individual's ThueTNCN/ct10…ct13. The phần II case of
    # 01NTNN-NCCNN-khbs-part2-M10-2026 under these rules: Muc_I.1 rows 1749 and 1099 (2.000.000 each) instead of one 1052 row.
    '01NTNN-NCCNN-khbs-part2-585-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-part2-585-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (8772, 'de5c03da0ac45f2d01f928b8119ca2f7c5a0c6fd86ea911ef0e0e848ab8b9031'), 'original': (3940, 'c12296c09bd11817f5dfa2e07ba76d1c530034a4d909ae3bccbaea0d0ec97ff0'), 'prior': None,
        'leafTarget': 252, 'expected': {'rows': ['(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1749', '2000000'], ['1099', '2000000']], 'ct10': '4000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # Both phần II tables changed: the supplier as above and the individual's GTGT / TNCN revenues 100.000.000 → 150.000.000 ((5) stays,
    # it is part of the key): ten 01-1/KHBS rows, Muc_I.1 1749 2.000.000, 1099 2.000.000, 1701 2.500.000, 1003 1.000.000.
    '01NTNN-NCCNN-khbs-part2-tncn-585-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-part2-tncn-585-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (10983, 'a90dce5994678a11d3f3a0694b4fbc01f1dd7a67186ce89e4106587d5852f1b8'), 'original': (3940, 'c12296c09bd11817f5dfa2e07ba76d1c530034a4d909ae3bccbaea0d0ec97ff0'), 'prior': None,
        'leafTarget': 323, 'expected': {'rows': ['(7)', '(9)', '(10)', '(13)', '(14)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1749', '2000000'], ['1099', '2000000'], ['1701', '2500000'], ['1003', '1000000']], 'ct10': '7500000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # Phần I with (4) ngày hợp đồng 31/12/2027, after any run day (contract HD-GL-203): 5.8.4 refused it on Ghi (checkTKChinh E_36
    # "Ngày Hợp đồng phải nhỏ hơn ngày hiện tại"), 5.8.5 no longer tests the date. Same change as the phần I case: 1701 and 1052 +1.000.000.
    '01NTNN-NCCNN-khbs-part1-future-contract-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-part1-future-contract-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (9307, '765fe590bd0fb606f94c7ffc88083db61265da97410701d5220635ada792e871'), 'original': (3742, '98a8c41b03c53e316d3f17fa956f0494b79a82559759fddfd0f1da47caa653f7'), 'prior': None,
        'leafTarget': 265, 'expected': {'rows': ['(5)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1701', '1000000'], ['1052', '1000000']], 'ct10': '2000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    # W4 observation cases (htkk_web gates KHBS_NTNN_ROWS/REKEY/OCCURRENCE_RELEASED, all off; producer unreleasedScope): a row
    # added or removed, a key changed and a lần phát sinh period. CollectionDynamic01_1_KHBS pairs rows by key in two passes, so a new
    # or removed row writes every item against "" (text, date) or 0 (amount, rate), and a changed key writes the row under both keys.
    '01NTNN-NCCNN-khbs-add-row-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-add-row-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (12326, '4c2114223a3e92bf8c191017a49084e83728317ab1061e6b05a613997a287453'), 'original': (3742, '84942b95573d8c64dc60c9c765674765ec253b340716320a3fb0908ff688dd03'), 'prior': None, 'leafTarget': 372,
        'expected': {'rows': ['(1a)', '(1b)', '(3)', '(4)', '(5)', '(6)', '(7)', '(8)', '(9)', '(10)', '(11)', '(13)', '(14)'], 'subitems': [['1701', '5000000'], ['1052', '5000000']], 'ct10': '10000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '0', 'ct3b': '0'}},
    '01NTNN-khbs-remove-row-M09-2026': {'producerCase': 'ntnn01-khbs-remove-row-m09-2026', 'menuId': 'I9', 'soLan': 1, 'web': (7546, '0b76b42a2119c9b35d1f63efe45b2e5b259c45273d9d6329bf3897422d4a23e3'), 'original': (2716, 'f05881bafde99ff4889cc3e18edc880a054064f026a35af8b08464c4ca419e46'), 'prior': None, 'leafTarget': 216,
        'expected': {'rows': ['(5)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1701', '-2500000'], ['1052', '-2500000']], 'ct10': '-5000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '24', 'ct3b': '-36000'}},
    '01NTNN-NCCNN-khbs-rekey-contract-M10-2026': {'producerCase': 'ntnn01-nccnn-khbs-rekey-contract-m10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (16454, '287d75656e029b858641e59534e659851cff57555d6277610619ec4601312e3e'), 'original': (3742, '84942b95573d8c64dc60c9c765674765ec253b340716320a3fb0908ff688dd03'), 'prior': None, 'leafTarget': 522,
        'expected': {'rows': ['(1a)', '(1a)', '(1b)', '(1b)', '(3)', '(3)', '(4)', '(4)', '(5)', '(5)', '(6)', '(6)', '(7)', '(7)', '(8)', '(8)', '(9)', '(9)', '(10)', '(10)', '(11)', '(11)', '(13)', '(13)', '(14)', '(14)'], 'subitems': [], 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    '01NTNN-khbs-rekey-date-M09-2026': {'producerCase': 'ntnn01-khbs-rekey-date-m09-2026', 'menuId': 'I9', 'soLan': 1, 'web': (9999, '4b3bbcd8de1177a123fc605de6d44925924f0e85d7ce3b02e6ecdb473c2c17d2'), 'original': (2256, '98ff814c3aa9d0449b3fd5d9f6c69877d9f0a3433916003bb45034d8d7fb6ff4'), 'prior': None, 'leafTarget': 294,
        'expected': {'rows': ['(5)', '(5)', '(7)', '(7)', '(9)', '(9)', '(10)', '(10)', '(13)', '(13)', '(14)', '(14)'], 'subitems': [['1701', '500000'], ['1052', '500000']], 'ct10': '1000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '24', 'ct3b': '7200'}},
    # Lần phát sinh 15/10/2026 (KieuKy 18, D): GetHanNopToKhai D = 25/10/2026, a Sunday, so 26/10/2026; 18 late days at 13/11/2026.
    '01NTNN-NCCNN-khbs-occurrence-D15-10-2026': {'producerCase': 'ntnn01-nccnn-khbs-occurrence-d15-10-2026', 'menuId': 'Y8', 'soLan': 1, 'web': (9321, '816b19a7a2238638e0c2974ac2bfab2285d1eedf8760468cce7978517ce2c10b'), 'original': (3745, 'a90c5baae629a17d7d3f6fba98bb47e324945c1fa718d8d688ca25877a636c0c'), 'prior': None, 'leafTarget': 265,
        'period': ('D', '15/10/2026', '15/10/2026', '15/10/2026'),
        'expected': {'rows': ['(5)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1701', '1000000'], ['1052', '1000000']], 'ct10': '2000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '18', 'ct3b': '10800'}},
    # I9 lần phát sinh 20/09/2026 (KieuKy 18, D; the day of the matched lần đầu case 01NTNN-occurrence-D20-09-2026, as HTKK 5.8.2 refuses an
    # I9 day period after 30/09/2026), for the I9 part of KHBS_NTNN_OCCURRENCE_RELEASED: (6) AE is that day; revenue 100.000.000 ->
    # 110.000.000. GetHanNopToKhai D = 30/09/2026, a Wednesday; 44 late days at 13/11/2026.
    '01NTNN-khbs-occurrence-D20-09-2026': {'producerCase': 'ntnn01-khbs-occurrence-d20-09-2026', 'menuId': 'I9', 'soLan': 1, 'web': (7595, '80c693fdf7da429a8ef64776f92d65577e02e67e98d1278b68aba298138ac8ae'), 'original': (2259, '1a469a42676d381c025319826e6f852c27d325d247a93e763bc22bc43d4d984e'), 'prior': None, 'leafTarget': 216,
        'period': ('D', '20/09/2026', '20/09/2026', '20/09/2026'),
        'expected': {'rows': ['(5)', '(7)', '(9)', '(10)', '(13)', '(14)'], 'subitems': [['1701', '500000'], ['1052', '500000']], 'ct10': '1000000', 'ct3a_1': '2026-11-13', 'ct3a_2': '44', 'ct3b': '13200'}},
}
# The HTKK 5.8.5 Y8 cases: oracle 5.8.5 named in the manifest, and the public DM_MaTM names (InterfaceIni/DM_MaTM.xml, same bytes in
# 5.8.2 and 5.8.5) of every Y8 tiểu mục of 5.8.5 accepted in the native export from the first run (catalogueTexts), so a differing
# 01/KHBS (the 5.8.5 run of 01NTNN-NCCNN-khbs-part2-M10-2026 stopped at XML_PRIVACY) is still retained and can be read leaf by leaf.
Y8_585_CASES = ('01NTNN-NCCNN-khbs-part2-585-M10-2026', '01NTNN-NCCNN-khbs-part2-tncn-585-M10-2026', '01NTNN-NCCNN-khbs-part1-future-contract-M10-2026')
Y8_585_SUBITEM_NAMES = frozenset(('Thuế giá trị gia tăng hàng sản xuất, kinh doanh trong nước (gồm cả dịch vụ trong lĩnh vực dầu khí)',
                                  'Thuế thu nhập doanh nghiệp từ hoạt động sản xuất kinh doanh (gồm cả dịch vụ trong lĩnh vực dầu khí)',
                                  'Hàng hóa, dịch vụ khác', 'Thuế thu nhập doanh nghiệp khác', 'Thuế thu nhập từ hoạt động sản xuất, kinh doanh của cá nhân'))
for _id in Y8_585_CASES:
    CASES[_id]['htkkVersion'] = '5.8.5'
    CASES[_id]['catalogueTexts'] = Y8_585_SUBITEM_NAMES
for _spec in CASES.values():
    _spec.setdefault('annexParts', ())
    _spec.setdefault('inputMode', 'khbs-original-entry-export' if _spec['menuId'] == 'Y8' else 'khbs-web-xml-import-reexport')
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
NTNN_CASES = tuple(CASES)
_kk05_spec = importlib.util.spec_from_file_location('htkk_kk05_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_kk05_khbs_web_cases.py'))
kk05 = importlib.util.module_from_spec(_kk05_spec)
_kk05_spec.loader.exec_module(kk05)
if set(kk05.CASES) & set(CASES) or set(kk05.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(kk05.CASES)
MENUS.update(kk05.MENUS)
PERIODS.update(kk05.PERIODS)
KK05_CASES = tuple(kk05.CASES)
_cnkd_spec = importlib.util.spec_from_file_location('htkk_cnkd_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_cnkd_khbs_web_cases.py'))
cnkd = importlib.util.module_from_spec(_cnkd_spec)
_cnkd_spec.loader.exec_module(cnkd)
if set(cnkd.CASES) & set(CASES) or set(cnkd.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(cnkd.CASES)
MENUS.update(cnkd.MENUS)
PERIODS.update(cnkd.PERIODS)
CNKD_CASES = tuple(cnkd.CASES)
_qtt02_spec = importlib.util.spec_from_file_location('htkk_qtt02_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_qtt02_khbs_web_cases.py'))
qtt02 = importlib.util.module_from_spec(_qtt02_spec)
_qtt02_spec.loader.exec_module(qtt02)
if set(qtt02.CASES) & set(CASES) or set(qtt02.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(qtt02.CASES)
MENUS.update(qtt02.MENUS)
PERIODS.update(qtt02.PERIODS)
QTT02_CASES = tuple(qtt02.CASES)
_qtt05_spec = importlib.util.spec_from_file_location('htkk_qtt05_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_qtt05_khbs_web_cases.py'))
qtt05 = importlib.util.module_from_spec(_qtt05_spec)
_qtt05_spec.loader.exec_module(qtt05)
if set(qtt05.CASES) & set(CASES) or set(qtt05.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(qtt05.CASES)
MENUS.update(qtt05.MENUS)
PERIODS.update(qtt05.PERIODS)
QTT05_CASES = tuple(qtt05.CASES)
_tndn03_spec = importlib.util.spec_from_file_location('htkk_tndn03_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_tndn03_khbs_web_cases.py'))
tndn03 = importlib.util.module_from_spec(_tndn03_spec)
_tndn03_spec.loader.exec_module(tndn03)
if set(tndn03.CASES) & set(CASES) or set(tndn03.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(tndn03.CASES)
MENUS.update(tndn03.MENUS)
PERIODS.update(tndn03.PERIODS)
TNDN03_CASES = tuple(tndn03.CASES)
# W9 năm 2026 cases on the HTKK 5.8.5 oracle (their spec carries htkkVersion and period).
TNDN03_2026_CASES = tuple(c for c in tndn03.CASES if tndn03.CASES[c].get('htkkVersion') == '5.8.5')
_ntnn03_spec = importlib.util.spec_from_file_location('htkk_ntnn03_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_ntnn03_khbs_web_cases.py'))
ntnn03 = importlib.util.module_from_spec(_ntnn03_spec)
_ntnn03_spec.loader.exec_module(ntnn03)
if set(ntnn03.CASES) & set(CASES) or set(ntnn03.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(ntnn03.CASES)
MENUS.update(ntnn03.MENUS)
PERIODS.update(ntnn03.PERIODS)
NTNN03_CASES = tuple(ntnn03.CASES)
_tckt01_spec = importlib.util.spec_from_file_location('htkk_tckt01_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_tckt01_khbs_web_cases.py'))
tckt01 = importlib.util.module_from_spec(_tckt01_spec)
_tckt01_spec.loader.exec_module(tckt01)
if set(tckt01.CASES) & set(CASES) or set(tckt01.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(tckt01.CASES)
MENUS.update(tckt01.MENUS)
PERIODS.update(tckt01.PERIODS)
TCKT01_CASES = tuple(tckt01.CASES)
_gtgt01_tt89_spec = importlib.util.spec_from_file_location('htkk_gtgt01_tt89_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_gtgt01_tt89_khbs_web_cases.py'))
gtgt01_tt89 = importlib.util.module_from_spec(_gtgt01_tt89_spec)
_gtgt01_tt89_spec.loader.exec_module(gtgt01_tt89)
if set(gtgt01_tt89.CASES) & set(CASES) or set(gtgt01_tt89.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(gtgt01_tt89.CASES)
MENUS.update(gtgt01_tt89.MENUS)
PERIODS.update(gtgt01_tt89.PERIODS)
GTGT01_TT89_CASES = tuple(gtgt01_tt89.CASES)
# 01/GTGT TT80 (D1) with phụ lục 01-10/GTGT on this driver (htkk_gtgt01_khbs_annex10_web_cases.py; HTKK 5.8.2).
_gtgt01_annex10_spec = importlib.util.spec_from_file_location('htkk_gtgt01_khbs_annex10_web_cases_data', pathlib.Path(__file__).with_name('htkk_gtgt01_khbs_annex10_web_cases.py'))
gtgt01_annex10 = importlib.util.module_from_spec(_gtgt01_annex10_spec)
_gtgt01_annex10_spec.loader.exec_module(gtgt01_annex10)
if set(gtgt01_annex10.CASES) & set(CASES) or set(gtgt01_annex10.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(gtgt01_annex10.CASES)
MENUS.update(gtgt01_annex10.MENUS)
PERIODS.update(gtgt01_annex10.PERIODS)
GTGT01_ANNEX10_CASES = tuple(gtgt01_annex10.CASES)
# 04/GTGT (D4 TT80, Z3 TT89) on this driver (htkk_gtgt04_khbs_web_cases.py; HTKK 5.8.5).
_gtgt04_spec = importlib.util.spec_from_file_location('htkk_gtgt04_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_gtgt04_khbs_web_cases.py'))
gtgt04 = importlib.util.module_from_spec(_gtgt04_spec)
_gtgt04_spec.loader.exec_module(gtgt04)
if set(gtgt04.CASES) & set(CASES) or set(gtgt04.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(gtgt04.CASES)
MENUS.update(gtgt04.MENUS)
PERIODS.update(gtgt04.PERIODS)
GTGT04_CASES = tuple(gtgt04.CASES)
# 02/NTNN, 04/NTNN quyết toán (C9, X9, D6, Y1) on this driver (htkk_ntnn_qt_khbs_web_cases.py; HTKK 5.8.5).
_ntnn_qt_spec = importlib.util.spec_from_file_location('htkk_ntnn_qt_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_ntnn_qt_khbs_web_cases.py'))
ntnn_qt = importlib.util.module_from_spec(_ntnn_qt_spec)
_ntnn_qt_spec.loader.exec_module(ntnn_qt)
if set(ntnn_qt.CASES) & set(CASES) or set(ntnn_qt.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(ntnn_qt.CASES)
MENUS.update(ntnn_qt.MENUS)
PERIODS.update(ntnn_qt.PERIODS)
NTNN_QT_CASES = tuple(ntnn_qt.CASES)
# 01/TTS (G7) on this driver (htkk_tts01_khbs_web_cases.py; HTKK 5.8.5).
_tts01_spec = importlib.util.spec_from_file_location('htkk_tts01_khbs_web_cases_data', pathlib.Path(__file__).with_name('htkk_tts01_khbs_web_cases.py'))
tts01 = importlib.util.module_from_spec(_tts01_spec)
_tts01_spec.loader.exec_module(tts01)
if set(tts01.CASES) & set(CASES) or set(tts01.MENUS) & set(MENUS):
    raise ValueError('CASE_POLICY')
CASES.update(tts01.CASES)
MENUS.update(tts01.MENUS)
PERIODS.update(tts01.PERIODS)
TTS01_CASES = tuple(tts01.CASES)
KHBS_FRAGMENTS = ('PL01_KHBS', 'PL01_1_KHBS')
for _spec in CASES.values():
    _spec.setdefault('khbsParts', KHBS_FRAGMENTS)


class NtnnKhbsWebCaseError(ValueError):
    def __init__(self, code):
        if code not in CODES:
            raise ValueError('Invalid bounded code')
        self.code = code
        super().__init__(code)


def reject(code):
    raise NtnnKhbsWebCaseError(code)


def is_case(case_id):
    return case_id in CASES


def case(case_id):
    if case_id not in CASES:
        reject('CASE')
    return CASES[case_id]


def names(case_id):
    """Exactly the staged names of a case, in import order (lần đầu, previous bổ sung, this bổ sung)."""
    spec = case(case_id)
    return (ORIGINAL_NAME,) + ((PRIOR_NAME,) if spec['prior'] else ()) + (WEB_NAME, MANIFEST_NAME)


def manifest_fields(case_id):
    """The fixed manifest values of the producer (manifestFor); sourceCommit, producerSha256 and the sizes/hashes vary."""
    spec = case(case_id)
    return {'format': 'htkk-web-' + spec['producerCase'] + '-input-v1', 'sourceRepository': 'htkk-net/htkk_web', 'sourceVersion': '0.9.2',
            'caseId': case_id, 'menuId': spec['menuId'], 'htkkVersion': spec.get('htkkVersion', '5.8.2'), 'exporter': spec['exporter'], 'producer': spec['producer'],
            'soLan': spec['soLan'], 'ngayLapKHBS': fixed_date(case_id), 'expected': spec['expected'], 'inputsSynthetic': True, 'nativeAmendmentVerified': False}


def validate_manifest(manifest):
    if type(manifest) is not dict:
        reject('MANIFEST')
    spec = case(manifest.get('caseId'))
    fixed = manifest_fields(manifest['caseId'])
    variable = {'sourceCommit', 'producerSha256', 'bytes', 'xmlSha256', 'originalBytes', 'originalXmlSha256'} | ({'priorBytes', 'priorXmlSha256'} if spec['prior'] else set())
    if set(manifest) != set(fixed) | variable or any(type(manifest[k]) is not type(v) or manifest[k] != v for k, v in fixed.items()):
        reject('MANIFEST')
    if not (isinstance(manifest['sourceCommit'], str) and re.fullmatch('[0-9a-f]{40}', manifest['sourceCommit']) and isinstance(manifest['producerSha256'], str) and re.fullmatch('[0-9a-f]{64}', manifest['producerSha256'])):
        reject('MANIFEST')
    for prefix, key in (('', 'web'), ('original', 'original'), ('prior', 'prior')):
        if not spec[key]:
            continue
        size, digest = spec[key]
        size_key, sha_key = (prefix + 'Bytes', prefix + 'XmlSha256') if prefix else ('bytes', 'xmlSha256')
        if manifest[size_key] != size or manifest[sha_key] != digest:
            reject('HASH')
    return manifest


def _local(node):
    if not node.tag.startswith('{' + NS + '}'):
        reject('NAMESPACE')
    return node.tag[len(NS) + 2:]


def _leaf(root, path):
    node = root
    for name in path.split('/'):
        found = [child for child in node if _local(child) == name]
        if len(found) != 1:
            reject('DECLARATION')
        node = found[0]
    if len(node):
        reject('DECLARATION')
    return node.text or ''


def validate_xml(body, case_id, role):
    """One staged file of a case: its pinned bytes, then the bounded structural reading of them."""
    spec = case(case_id)
    if role not in ('web', 'original', 'prior') or not spec[role]:
        reject('NAMES')
    size, digest = spec[role]
    if not isinstance(body, bytes) or not 0 < len(body) <= MAX_XML or len(body) != size:
        reject('SIZE')
    if hashlib.sha256(body).hexdigest() != digest:
        reject('HASH')
    try:
        text = body.decode('utf-8')
    except UnicodeError:
        reject('ENCODING')
    if not text.startswith(PREAMBLE) or re.search(r'<!|<\?(?!xml\s)', text, re.I) or text.count('<?') != 1:
        reject('DECLARATION')
    try:
        for _event, (prefix, uri) in ET.iterparse(io.BytesIO(body), events=('start-ns',)):
            if (prefix, uri) not in (('', NS), ('xsi', XSI)):
                reject('NAMESPACE')
        root = ET.fromstring(text)
    except ET.ParseError:
        reject('PARSE')
    if _local(root) != 'HSoThueDTu':
        reject('NAMESPACE')
    info = 'HSoKhaiThue/TTinChung/'
    if tuple(_leaf(root, info + 'TTinDVu/' + name) for name in ('maDVu', 'tenDVu', 'pbanDVu', 'ttinNhaCCapDVu')) != SERVICE:
        reject('SERVICE')
    tk = info + 'TTinTKhaiThue/TKhaiThue/'
    if (_leaf(root, info + 'TTinTKhaiThue/NNT/mst'), _leaf(root, info + 'TTinTKhaiThue/NNT/tenNNT'), _leaf(root, tk + 'nguoiKy')) != (MST, NAME, SIGNER):
        reject('IDENTITY')
    if (_leaf(root, tk + 'maTKhai'), _leaf(root, tk + 'pbanTKhaiXML')) != MENUS[spec['menuId']] or _leaf(root, tk + 'ngayLapTKhai') != fixed_date(case_id):
        reject('IDENTITY')
    if tuple(_leaf(root, tk + 'KyKKhaiThue/' + name) for name in ('kieuKy', 'kyKKhai', 'kyKKhaiTuNgay', 'kyKKhaiDenNgay')) != period_of(spec):
        reject('IDENTITY')
    expected = ('C', '0') if role == 'original' else ('B', str(spec['soLan'] - (1 if role == 'prior' else 0)))
    if (_leaf(root, tk + 'loaiTKhai'), _leaf(root, tk + 'soLan')) != expected:
        reject('AMENDMENT')
    pluc = [child for child in root.find('{%s}HSoKhaiThue' % NS) if _local(child) == 'PLuc']
    parts = [_local(child) for item in pluc for child in item]
    # The case's own annexes (05/KK-TNCN: 05-1/PBT-KK-TNCN; 01/CNKD: PL 01 NQ 43) precede the KHBS fragments of a B file (none for U5).
    # 05/QTT-TNCN: a B file carries every bảng kê of B9 (HTKK writes the missing ones as default sheets), the lần đầu only its own
    # (originalAnnexParts); every other case has the same annexes in all files.
    fragments = [] if role == 'original' else list(spec['khbsParts'])
    annexes = spec.get('originalAnnexParts', spec['annexParts']) if role == 'original' else spec['annexParts']
    if parts != list(annexes) + fragments:
        reject('AMENDMENT')
    for part in fragments:
        if _leaf(root, 'HSoKhaiThue/PLuc/' + part + '/Header/soLan') != expected[1] or _leaf(root, 'HSoKhaiThue/PLuc/' + part + '/Header/mst') != MST:
            reject('AMENDMENT')
    return {'privacyValuesVerified': True, 'serviceIdentity': 'web-tool', 'nativeProvenance': False}


def validate_files(files, manifest):
    """Every staged file of the case (exact name set), each against its pin and the structural reading."""
    validate_manifest(manifest)
    case_id = manifest['caseId']
    if type(files) is not dict or set(files) != set(names(case_id)) - {MANIFEST_NAME}:
        reject('NAMES')
    for name, role in ((ORIGINAL_NAME, 'original'), (PRIOR_NAME, 'prior'), (WEB_NAME, 'web')):
        if name in files:
            validate_xml(files[name], case_id, role)
    return {'privacyValuesVerified': True, 'serviceIdentity': 'web-tool', 'nativeProvenance': False, 'amendmentLeafTarget': case(case_id)['leafTarget']}


# ---- Native re-export (publish-htkk-declaration-native-output.py) ----
# The original B export of the last bổ sung round is read with the declaration contract's parser, leaf walk, privacy rule
# and whole-tree comparison (htkk_declaration_web_cases.py): its errors and bounded diagnostics are reused unchanged.
_declaration = None


def declaration():
    global _declaration
    if _declaration is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location('ntnn_khbs_declaration_contract', pathlib.Path(__file__).with_name('htkk_declaration_web_cases.py'))
        _declaration = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_declaration)
    return _declaration


def input_texts(files):
    """Every leaf text of the case's staged files (lần đầu, previous bổ sung, this bổ sung), already validated by the caller."""
    d = declaration()
    return frozenset(value for name in (ORIGINAL_NAME, PRIOR_NAME, WEB_NAME) if name in files for _, value in d.leaves(d._parse(files[name], True)))


def period_of(spec):
    """kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of a case's files: its own period when it has one (05/KK-TNCN kỳ tháng),
    else its menu's."""
    return spec.get('period') or PERIODS[spec['menuId']]


def producer(case_id):
    """The reviewed htkk_web producer of a case."""
    return case(case_id)['producer']


def khbs_summary(case_id):
    """Whether the bổ sung rounds run the original "Tổng hợp KHBS" (not for U5, whose KieuKHBS is empty)."""
    return bool(case(case_id)['khbsParts'])


def input_mode(case_id):
    """How the driver puts the case's files into HTKK: imported, imported then completed in the grid, or typed (Y8)."""
    return case(case_id)['inputMode']


def tax_leaf_count(case_id):
    """Compared leaves of the web B file excluding the four service-identity leaves (C# KhbsPlan leaf counts minus 4)."""
    return case(case_id)['leafTarget']


def validate_native_output(body, case_id, today=None, service_version=None, files=None):
    """Native B re-export: original service identity, fresh creation date, this case's identity, period and lần, synthetic NNT.
    With ``files`` (the case's staged files, each validated against its pin here) every text must also be a leaf text of those
    files, the synthetic profile or the service identity; the publisher checks that before anything is retained."""
    import datetime
    d, spec = declaration(), case(case_id)
    root = d._parse(body, False)
    items = d.leaves(root)
    service = tuple(d._one(items, d.SERVICE_PATH + name) for name in d.SERVICE_NAMES)
    if service[:3] != d.native_service(service_version) or not re.fullmatch(r'[0-9A-F]{32}', service[3]):
        d.reject('SERVICE')
    if files is not None:
        if type(files) is not dict or set(files) != set(names(case_id)) - {MANIFEST_NAME}:
            reject('NAMES')
        for name, role in ((ORIGINAL_NAME, 'original'), (PRIOR_NAME, 'prior'), (WEB_NAME, 'web')):
            if name in files:
                validate_xml(files[name], case_id, role)
    ma, version = MENUS[spec['menuId']]
    for name, expected in (('maTKhai', ma), ('pbanTKhaiXML', version), ('loaiTKhai', 'B'), ('soLan', str(spec['soLan']))):
        if d._one(items, d.TK + name) != expected:
            d.reject('IDENTITY', d._where(items, d.TK + name, d._one(items, d.TK + name)))
    for name, expected in zip(('kieuKy', 'kyKKhai', 'kyKKhaiTuNgay', 'kyKKhaiDenNgay'), period_of(spec)):
        path = d.TK + 'KyKKhaiThue/' + name
        if d._one(items, path) != expected:
            d.reject('PERIOD', d._where(items, path, d._one(items, path)))
    for path, expected in ((d.NNT + 'mst', MST), (d.NNT + 'tenNNT', NAME), (d.TK + 'nguoiKy', SIGNER)):
        if d._one(items, path) != expected:
            d.reject('PRIVACY', d._where(items, path, d._one(items, path), (expected,)))
    for path, value in items:
        if re.search(r'(^|/)(mst|mst_cu|mstDLyThue)$', path) and value not in ('', MST):
            d.reject('PRIVACY', d._where(items, path))
    created = d._one(items, d.CREATION_PATH)
    try:
        created_date = datetime.date.fromisoformat(created) if re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', created) else None
    except ValueError:
        created_date = None
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    if created_date is None or abs((today - created_date).days) > 1:
        d.reject('DATE')
    if files is None:
        return {'privacyValuesVerified': False, 'leafCount': len(items), 'nativeServiceIdentityVerified': True, 'creationDateRule': 'native-export-current-date'}
    allowed = input_texts(files) | d.PROFILE_TEXTS | set(service)
    d._texts(items, allowed | catalogue_texts(case_id, items, allowed))
    return {'privacyValuesVerified': True, 'leafCount': len(items), 'nativeServiceIdentityVerified': True, 'creationDateRule': 'native-export-current-date'}


KEY_PATH_SUFFIX = 'PL01_1_KHBS/Muc_A/DSachHSo/BKeHSo/CTietHSo/ChiTiet/ct3_2_ten'


def catalogue_texts(case_id, items, allowed):
    """Extra texts a case's native export may carry (02/QTT-TNCN, 05/QTT-TNCN, 03/TNDN, 03/NTNN, 01/TCKT, 01/GTGT TT89, 04/GTGT, 02/NTNN, 04/NTNN, 01/TTS and the HTKK 5.8.5 Y8 cases and the W4 Z8 05-1/PBT case only, ``catalogueTexts``): the public HTKK catalogue texts of the
    menu, and on the 01-1/KHBS row key leaf a ' - '-joined key whose every piece is empty, a text of the case's files or a bounded
    number/code/date shape. Every other case gets none."""
    spec = case(case_id)
    texts = spec.get('catalogueTexts')
    if not texts:
        return frozenset()
    d = declaration()
    shaped = lambda piece: piece == '' or piece in allowed or bool(d.NUMBER.match(piece) or d.CODE.match(piece) or d.DATE.match(piece))
    keys = {value for path, value in items if path.endswith(KEY_PATH_SUFFIX) and ' - ' in value and len(value) <= 512 and all(shaped(piece) for piece in value.split(' - '))}
    return frozenset(texts) | frozenset(keys)


def compare_tree(web_body, native_body, case_id):
    """Whole-tree comparison of the native B export with the case's web B file, checked against its pin first (declaration rule:
    creation date and the four service leaves normalised in memory; every other leaf, ngày lập KHBS and late days included, exact;
    a case's ``exportDates`` leaves (01/TCKT: TKhaiThue/ngayKy) must equal their own document's creation date)."""
    validate_xml(web_body, case_id, 'web')
    return declaration().compare_tree(web_body, native_body, case(case_id).get('exportDates', ()))

