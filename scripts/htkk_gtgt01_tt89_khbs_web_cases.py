"""Input contract data of the kê khai bổ sung (KHBS) cases of 01/GTGT TT89/2026 (menu Z5, maTKhai 2032, XML 3.0.9; HTKK 5.8.4).

The htkk_web producer scripts/generate-htkk-web-gtgt01-tt89-khbs-reference.mjs (lib/htkk-gtgt01-tt89-khbs.ts, docs/NGHIEP-VU-01-GTGT-TT89.md
"Kê khai bổ sung" there) stages per case the same files as the other KHBS cases: declaration-original.xml (the lần đầu C0) and
declaration-web.xml (the bổ sung), plus manifest.json; the two lần 2 cases also stage declaration-prior.xml (the bổ sung lần 1 of
the case they build on, byte for byte). Every file is synthetic and was reviewed byte for byte; this public
repository keeps only their sizes and SHA-256 (never the files). The checks, the native B validation and the whole-tree comparison
are those of htkk_ntnn_khbs_web_cases.py, which merges these cases (same driver mode declaration-amendment-khbs-inspect,
HtkkDeclarationKhbs.cs; non-gating observation cases on the HTKK 5.8.4 oracle, ``htkkVersion`` in the manifest).

Z5 has KieuKHBS 3 and VersionKHBS 3.0.9 in the HTKK 5.8.4 Menu.xml (sheets 01-KHBS, 01-1/KHBS), so a B file carries PL01_KHBS /
PL01_1_KHBS (no phụ lục in these cases) and the rounds run "Tổng hợp KHBS". The B schema is Validate/KHBS_01_GTGT_TT89_309.xsd,
the same bytes as Validate/01_GTGT_TT89_309.xsd (8481f7c9…). HTKK 5.8.4 takes the 01-KHBS template KHBS_01_DIA_BAN_THU_HOI_HOAN for
Z5 (Muc_B is the table DsThuHoiHoan). Every round is the original import, as the native-matched lần đầu case
01GTGT-TT89-sale10-M10-2026 (whose inputs are the lần đầu here). What the cases decide (htkk_web static reading of HTKK 5.8.4): the
MapMCT_TieuMuc Z5 tiểu mục path of [40] and [43] ("path_1") has no cell in 01_GTGT_TT89_309.xml, so the web files keep 01/KHBS
Muc_I.1 and Muc_II at their default row (ct10 0, no late days); and the MapMCT Z5 captions as written ("[23a]" on the path ct24,
"[24]" on ct23a). The public Z5 captions, sheet names, codes and tiểu mục names are accepted from the first run (catalogueTexts),
so a differing export is still retained."""

PRODUCER = 'scripts/generate-htkk-web-gtgt01-tt89-khbs-reference.mjs'
EXPORTER = 'lib/htkk-gtgt01-tt89-khbs.ts'
HTKK_VERSION = '5.8.4'
MENUS = {'Z5': ('2032', '3.0.9')}
# kieuKy, kyKKhai, kyKKhaiTuNgay, kyKKhaiDenNgay of every file (tháng 10/2026: HTKK refuses tháng 12/2026 before 01/12/2026).
PERIODS = {'Z5': ('M', '10/2026', '01/10/2026', '31/10/2026')}
IMPORT = 'khbs-web-xml-import-reexport'
_ORIGINAL = (3244, '11f0796d54e28f69079de6aec2535fbb2457ab99f27963cd51e9b3607308cfed')
# The lần 1 web files, which are also the previous version (declaration-prior.xml) of the lần 2 cases.
_INCREASE = (8504, 'c8979d63cedfaf4803cce8bc35f0cb3ff983ab9d10ed46d688ceb3e6ec261ca9')
_DECREASE = (8204, 'e9cf8a4fcd07516504defa20143e7ca54a3adfc3c8f762a56eab27aea88dcab9')
# Quý 4/2026 (hạn nộp 31/01/2027; ngày lập 13/11/2026 is before it): the lần đầu and the lần 1 web file (prior of the lần 2 case).
_Q4 = ('Q', '4/2026', '01/10/2026', '31/12/2026')
_QUARTER = (3303, 'b3709bf1a87a009a7be27e58f29aa5d58b40811adddad4c6c426bfe441cb5038')
_QUARTER_INCREASE = (9236, '9c8172f52b82c2b658340005add4d02c1cbdaa2676878ce16b3e16d4aefd6202')
# The lần đầu of the PL 204 cases with the annex on both versions, and what both compute.
_NQ204 = (4333, '6c0c76373cc065b0c7ca4334f41914866b2fcb58501a0419dd59567a5b2c101e')
_NQ204_EXPECTED = {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'annexRows': ['(3)', '(6)', '[09]'], 'subitems': [], 'tongCong7': '4000000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}
# Tháng 10/2026 is due 20/11/2026: ngày lập 13/11/2026 is before it. ct10 is 0 in both cases (no tiểu mục on [40] / [43]), so
# ct3a_1 stays empty (nil) and ct3a_2 / ct3b are 0.
CASES = {
    # [32] 1.000.000 -> 3.000.000, [33] 100.000 -> 300.000: 01-1/KHBS [27] [28] [32] [33] [34] [35] [36] [40a] [40], ct7 +200.000 on [40].
    '01GTGT-TT89-khbs-increase-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-increase-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': _INCREASE, 'original': _ORIGINAL, 'prior': None, 'leafTarget': 304,
        'expected': {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'subitems': [], 'tongCong7': '200000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # Purchases [23] 2.000.000, path ct24 200.000 (MapMCT "[23a]"), [25] 200.000: [40a]/[40] 100.000 -> 0, [41]/[43] 0 -> 100.000.
    '01GTGT-TT89-khbs-decrease-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-decrease-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': _DECREASE, 'original': _ORIGINAL, 'prior': None, 'leafTarget': 291,
        'expected': {'rows': ['[23]', '[23a]', '[25]', '[36]', '[40a]', '[40]', '[41]', '[43]'], 'subitems': [], 'tongCong7': '-100000', 'tongCong8': '100000', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # Bổ sung LẦN 2 (adapter 01-gtgt-tt89-3.0.9-khbs-lan2, amendmentOrder 2): the prior is the lần 1 web file of the case above it,
    # imported, summarised and saved (bs1_) before round 2. htkk_web reading of HTKK 5.8.4 / 5.8.5 (same IL): GetFileNameLoadKhbs
    # loads "bs" + (SoLan - 1) for D1 and Z5 and ReadSheet_LanTruoc reads its main sheet, so lần 2 is compared with lần 1.
    # On increase: [32] 3.000.000 -> 5.000.000, [33] 300.000 -> 500.000: the nine rows again, ct04 of [40] 300.000, ct7 +200.000.
    '01GTGT-TT89-khbs-lan2-increase-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-lan2-increase-m10-2026', 'menuId': 'Z5', 'soLan': 2, 'web': (8504, 'e467bcb510df1162df374f32bbf94157c09200f8ea2161d034c17eed1c611df2'), 'original': _ORIGINAL, 'prior': _INCREASE, 'leafTarget': 304,
        'expected': {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'subitems': [], 'tongCong7': '200000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # On decrease: purchases halved ([23] 1.000.000, path ct24 100.000, [25] 100.000): [36] -100.000 -> 0 (ct04 "(100.000)"),
    # [41] / [43] 100.000 -> 0; [40a] / [40] stay 0, so no row for them (against the lần đầu they would change).
    '01GTGT-TT89-khbs-lan2-decrease-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-lan2-decrease-m10-2026', 'menuId': 'Z5', 'soLan': 2, 'web': (7570, '5c5bb2315a143678f5dbfb24c4e1180e53a76cb3da98ef826f42479291be5ee2'), 'original': _ORIGINAL, 'prior': _DECREASE, 'leafTarget': 265,
        'expected': {'rows': ['[23]', '[23a]', '[25]', '[36]', '[41]', '[43]'], 'subitems': [], 'tongCong7': '0', 'tongCong8': '-100000', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # Kỳ QUÝ 4/2026 (own `period`), not yet run. Lần đầu: the inputs of 01GTGT-TT89-quarter-Q4-2026 (native-matched on 5.8.4 and
    # 5.8.5; [36] -10.000.000, [41] = [43] 10.000.000). htkk_web reading of HTKK 5.8.4 / 5.8.5: GetFileNameLoadKhbs has a KieuKy Q
    # branch for D1 and Z5 ("_Q0" + Quy) with the month branch's SoLan rule (lần 1 the lần đầu, lần N bs<N-1>); hạn nộp 31/01/2027.
    # Lần 1: [32] 50.000.000 -> 200.000.000, [33] 5.000.000 -> 20.000.000: [36] -10.000.000 -> 5.000.000 (ct04 "(10.000.000)"),
    # [40a] / [40] 0 -> 5.000.000, [41] / [43] 10.000.000 -> 0.
    '01GTGT-TT89-khbs-increase-Q4-2026': {'producerCase': 'gtgt01-tt89-khbs-increase-q4-2026', 'menuId': 'Z5', 'period': _Q4, 'soLan': 1, 'web': _QUARTER_INCREASE, 'original': _QUARTER, 'prior': None, 'leafTarget': 330,
        'expected': {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]', '[41]', '[43]'], 'subitems': [], 'tongCong7': '5000000', 'tongCong8': '-10000000', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # Lần 2 on it: [32] -> 250.000.000, [33] -> 25.000.000: nine rows, [40] ct04 5.000.000 (lần 1), ct7 +5.000.000; [41] / [43] stay 0.
    '01GTGT-TT89-khbs-lan2-increase-Q4-2026': {'producerCase': 'gtgt01-tt89-khbs-lan2-increase-q4-2026', 'menuId': 'Z5', 'period': _Q4, 'soLan': 2, 'web': (8618, '1bd8b7294ea0851304ef1e2711d12801debe73ec592ebc73bb374e8aa2fc9de7'), 'original': _QUARTER, 'prior': _QUARTER_INCREASE, 'leafTarget': 304,
        'expected': {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'subitems': [], 'tongCong7': '5000000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # Hoạt động khác tỉnh [09]-[11] (htkk_web gate GTGT01_TT89_KHBS_OTHER_PROVINCE_RELEASED, off), not yet run; registry
    # taxpayerProfile / periodLocation of 01GTGT-TT89-other-province-M10-2026 (profile CQT 82500, period 103 / 10309019 / 82500 /
    # 82500). Lần đầu: that case's inputs ([09], [10] typed, [32] 200.000.000, [33] 20.000.000). htkk_web reading of HTKK 5.8.4 / 5.8.5:
    # GetNameNopTheoTinhCQT (NopTheoTinhCQT 3) names the lần trước file by "CQTQL" + maCQTQuanLy only, and MapMCT Z5 has no item for
    # [09]-[11], so the tables are those without them. Bổ sung: [32] -> 300.000.000, [33] -> 30.000.000: nine rows, ct7 +10.000.000.
    '01GTGT-TT89-khbs-other-province-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-other-province-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (8777, '8cecea6e074feeb59a8f88ce3896454e17202c376bf4d90b1aa865ba7fdf0abb'), 'original': (3447, 'ec0e594ec204823f90dcbccfba73ab48c11023ff3290b34602633e6ec6f46775'), 'prior': None, 'leafTarget': 304,
        'expected': {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'subitems': [], 'tongCong7': '10000000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # PL 204/2025/QH15 (Menu sheet 01_11, XML PLuc/PL_NQ142_GTGT; htkk_web gates GTGT01_TT89_KHBS_NQ204_RELEASED and
    # GTGT01_TT89_KHBS_NQ204_ADD_RELEASED, off), not yet run. htkk_web reading of HTKK 5.8.4 / 5.8.5 (the same IL in 5.8.2): MapMCT Z5
    # has five static items of SheetIndex 9 ((3), (4) mua vào, (3), (6) bán ra, [09]; LoaiThue empty), GetDMToKhaiPhuLucKHBS lists
    # that sheet after the tờ khai, and CollectionStatic01_1_KHBS compares them with ReadSheet_LanTruoc(9) in a second hồ sơ group
    # (ten_HSo the MapMCT SheetName; ma_HSo empty: GetMaHoSo_01_1_KHBS finds no Menu sheet of that name, see below), ct7 0. Lần đầu: the
    # inputs of 01GTGT-TT89-nq204-M10-2026
    # (native-matched on 5.8.4 and 5.8.5). Bổ sung: the second sale 100.000.025 -> 150.000.025, [32] 350.000.025, [33] 28.000.002:
    # the nine increase rows (ct7 +4.000.000 on [40]) and PL 204 rows (3) bán ra, (6), [09].
    '01GTGT-TT89-khbs-nq204-increase-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-nq204-increase-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (10717, '49c72c53b9a3921267265a7ee70b145116cbed3d02694ea86e1852f1289aae07'), 'original': _NQ204, 'prior': None, 'leafTarget': 363,
        'annexParts': ('PL_NQ142_GTGT',), 'expected': _NQ204_EXPECTED},
    # The same on quý 4/2026 (hạn nộp 31/01/2027).
    '01GTGT-TT89-khbs-nq204-Q4-2026': {'producerCase': 'gtgt01-tt89-khbs-nq204-q4-2026', 'menuId': 'Z5', 'period': _Q4, 'soLan': 1, 'web': (10714, 'fe6e84654bf5f89590f5b9c682dc291f7861c75e978de0bbbab37dee78cf59bb'), 'original': (4332, '457031af41580280748c7cfda4649998d1a2027e4f1ae30bf31389be5969e7d0'), 'prior': None, 'leafTarget': 363,
        'annexParts': ('PL_NQ142_GTGT',), 'expected': _NQ204_EXPECTED},
    # PL 204 ADDED by the bổ sung: the lần đầu without phụ lục (round 0 opens and imports without it, HtkkDeclarationCasePlans
    # KhbsAnnexAddedCaseIds), the bổ sung with it. The saved lần trước has no data file for sheet 9 (ReadSheet_LanTruoc null), so
    # every one of the five items gets a row with ct04 "0", [09] 0 -> 0 included: what this case decides.
    '01GTGT-TT89-khbs-nq204-add-annex-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-nq204-add-annex-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (10131, '47428192f8778633b16b630039f5b2dea96ded699eb71a27ef83c44cb7550a20'), 'original': (3278, 'e50255ee208abcfc7d44294d63705b93f3e251d287d0de9a847228e8330d5b7f'), 'prior': None, 'leafTarget': 345,
        'annexParts': ('PL_NQ142_GTGT',), 'originalAnnexParts': (),
        'expected': {'rows': ['[28]', '[33]', '[35]', '[36]', '[40a]', '[40]'], 'annexRows': ['(3)', '(4)', '(3)', '(6)', '[09]'], 'subitems': [], 'tongCong7': '-2000000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # ---- W2 observation cases (htkk_web gtgt01Tt89KhbsW2ReferenceCases; each behind its own htkk_web gate, all off), not yet run. The
    # expected values are htkk_web's static reading of HTKK 5.8.4 (docs/NGHIEP-VU-01-GTGT-TT89.md "Các dạng bổ sung W2"); a differing
    # export is retained (catalogueTexts) and its leaf diff is what the case is for.
    # [21] CHANGED (GTGT01_TT89_KHBS_CT21_RELEASED): lần đầu "không phát sinh" ([21] ticked, every amount 0), bổ sung unticked with the
    # sale of the increase lần đầu ([32] 1.000.000, [33] 100.000). The [21] row comes first: CollectionStatic01_1_KHBS writes R/V as the
    # checkbox texts (FormatValueDieuChinhStatic "True"/"False"), BW "2" so BM/AD give ct06 = ct7 = 0; the web writes ct04 "True",
    # ct05 "False". Decides: the text HTKK exports for ct04/ct05 of that row (CheckBoxCellType cells after FormatCol4567).
    '01GTGT-TT89-khbs-ct21-on-to-sale-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-ct21-on-to-sale-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (8699, 'ac82fecd00c42747bece3ea7c85014ee61da84a2b3ac3315ad21f06e47dc1656'), 'original': (3196, '86747b8489e1a40868ee79b89c5b1c3b7895599e91a7b5e910cff2a892511071'), 'prior': None, 'leafTarget': 317,
        'expected': {'rows': ['[21]', '[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'subitems': [], 'tongCong7': '100000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # ONLY PL 204 CHANGED (GTGT01_TT89_KHBS_NQ204_ONLY_RELEASED, adapter -nq204): the lần đầu listed the 8% purchase at 40.000.000 in table I
    # (its tờ khai [23] already 50.000.000), the bổ sung at 50.000.000; [32]/[33] depend on table II only, so the tờ khai is equal. No main
    # row: RemoveTableF7IfNull (every menu but I7, I4, C7, I8, C8, S1, S5, S6, S9, W3) drops the tờ khai group; the PL 204 group holds
    # (3), (4) mua vào and [09]. Decides: that drop, and 01/KHBS with every total 0.
    '01GTGT-TT89-khbs-nq204-only-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-nq204-only-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (7912, '6039c9f38777c245b82c810253cd425d0a06e38e1432bd8732ae3dee0a0e69e9'), 'original': (4333, 'b46266942dab22406bc75563062dea2a6605d80b2e230fa3f863fe48dc1ea32f'), 'prior': None, 'leafTarget': 244,
        'annexParts': ('PL_NQ142_GTGT',),
        'expected': {'rows': [], 'annexRows': ['(3)', '(4)', '[09]'], 'subitems': [], 'tongCong7': '0', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # Hoạt động khác tỉnh with [09]/[10] CHANGED (GTGT01_TT89_KHBS_OTHER_PROVINCE_CHANGE_RELEASED): the geography of the other-province case
    # in every round (same tỉnh, xã, CQT); [09] and [10] renamed, [32] 200.000.000 -> 300.000.000. The lần trước file is found by CQTQL +
    # mã CQT only and MapMCT Z5 has no item for [09]-[11]: the nine increase rows. Decides: the bổ sung keeps the new [09]/[10].
    '01GTGT-TT89-khbs-other-province-change-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-other-province-change-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (8774, '1badff22f3a413007e29b2b19cc2cf16e63e020da162e1b4b2da38f1cdda8f8d'), 'original': (3447, 'ec0e594ec204823f90dcbccfba73ab48c11023ff3290b34602633e6ec6f46775'), 'prior': None, 'leafTarget': 304,
        'expected': {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'subitems': [], 'tongCong7': '10000000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # Mục B THU HỒI HOÀN (GTGT01_TT89_KHBS_REFUND_RECOVERY_RELEASED): the increase case plus one Mục B row (synthetic decision and order
    # numbers, Hà Nội 101 / Phường Sơn Tây 10129087 / CQT 10129, 30 days, 45.000). KHBS_DIA_BAN_THU_HOI_HOAN_309.xls has no formula in
    # that table. Decides: whether the KHBS import (RevertFromXml) and "Tổng hợp KHBS" keep the row, and the texts of its combo cells.
    '01GTGT-TT89-khbs-refund-recovery-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-refund-recovery-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (8746, 'e79ee2a6e5422917a3cf63a0ce2efe6e25ce91c3fa3fe60a36914fdf4a37677f'), 'original': _ORIGINAL, 'prior': None, 'leafTarget': 304,
        'expected': {'rows': ['[27]', '[28]', '[32]', '[33]', '[34]', '[35]', '[36]', '[40a]', '[40]'], 'subitems': [], 'tongCong7': '200000', 'tongCong8': '0', 'ct10': '0', 'ct3a_1': '', 'ct3a_2': '0', 'ct3b': '0'}},
    # ---- W10 observation cases (htkk_web gtgt01Tt89KhbsW10ReferenceCases; gates GTGT01_TT89_KHBS_PL018_RELEASED and
    # GTGT01_TT89_KHBS_PL012_RELEASED, both off), not yet run. Expected values: htkk_web's static reading (docs/NGHIEP-VU-01-GTGT-TT89.md
    # "Bổ sung kèm phụ lục W10"); a differing export is retained (catalogueTexts).
    # PL 01-8/GTGT (5%) on both versions (htkk_web gate GTGT01_TT89_KHBS_PL018_RELEASED, off): the lần đầu is the input of the native-matched
    # 01GTGT-TT89-pl018-5pct-M10-2026 (HTKK 5.8.5 run 46082493694); the bổ sung adds [26] 10.000.000 outside the refund. htkk_web reading of HTKK
    # 5.8.4 / 5.8.5: GetDMToKhaiPhuLucKHBS lists only the MapMCT Z5 sheet indexes with a 01-1 item (0, 1, 2, 3, 4, 9), none for the 01-8
    # sheets, so 01-1/KHBS keeps the tờ khai group ([26], [34]). Decides: no 01-8 group, and the bổ sung keeps the annex as imported.
    '01GTGT-TT89-khbs-pl018-5pct-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl018-5pct-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (12774, '31be45e78b1b355867042929aefa960c4ab0799f380ef594cc711b10b22a201c'), 'original': (9636, '24df5c5a9bb8dfd70585349826de86f5ac9c55902cd8c5b40a98aa9070c7bdfb'), 'prior': None, 'leafTarget': 446,
        'annexParts': ('Pluc_01_8_2_GTGT',), 'expected': {"rows": ["[26]", "[34]"], "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # The same with 01-8/GTGT (Xuất khẩu) (01GTGT-TT89-pl018-xk-M10-2026, run 46082496553).
    '01GTGT-TT89-khbs-pl018-xk-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl018-xk-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (14863, '872369cedd03ddb787fee8cd2c68473f8351299dc6775783c79266e7b18d2d4f'), 'original': (11721, 'bba7c511345456cb1e6515835be025f5a07c328a6a14619c8de873d5df20771b'), 'prior': None, 'leafTarget': 506,
        'annexParts': ('Pluc_01_8_1_GTGT',), 'expected': {"rows": ["[26]", "[34]"], "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # The same with 01-8/GTGT (Giải thể, phá sản) (01GTGT-TT89-pl018-gt-M10-2026, run 46082499257).
    '01GTGT-TT89-khbs-pl018-gt-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl018-gt-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (11266, 'bc6b2728bec4d22f08e10dd7fcf884abf17df2cba840db1fd5b23ab641feec75'), 'original': (8132, '566d7b689f6d9bb789f0b389b7459f6a9d2014e1c5854cc4b43e6bf0a55e068d'), 'prior': None, 'leafTarget': 357,
        'annexParts': ('Pluc_01_8_3_GTGT',), 'expected': {"rows": ["[26]", "[34]"], "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # Bổ sung LẦN 2 on the 5% case ([26] 10.000.000 -> 20.000.000 against bs1).
    '01GTGT-TT89-khbs-pl018-lan2-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl018-lan2-m10-2026', 'menuId': 'Z5', 'soLan': 2, 'web': (12783, '4eb0493fac9543967234ccab29ea2ad787f589e798d06c0e1219e40465b9cf6b'), 'original': (9636, '24df5c5a9bb8dfd70585349826de86f5ac9c55902cd8c5b40a98aa9070c7bdfb'), 'prior': (12774, '31be45e78b1b355867042929aefa960c4ab0799f380ef594cc711b10b22a201c'), 'leafTarget': 446,
        'annexParts': ('Pluc_01_8_2_GTGT',), 'expected': {"rows": ["[26]", "[34]"], "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # 01-8/GTGT (5%) ADDED by the bổ sung (round 0 without it, KhbsAnnexAddedCaseIds): the lần đầu carried [41] 300.000.000 forward ([42] 0),
    # the bổ sung asks for the refund ([42] 300.000.000, Header B199). Rows [42] (LoaiThue 2, tiểu mục 7551: Muc_III +300.000.000) and [43]
    # (LoaiThue 1, path_1: no Muc_II row). Decides: whether HTKK takes [42] in a bổ sung, and Muc_III.
    '01GTGT-TT89-khbs-pl018-add-annex-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl018-add-annex-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (12855, '1e02954b1690e4365849fccf9dfa250ad97acf3f005c1aaadca6b139105087a4'), 'original': (3288, '5927459d97d287073d255b50bf1bedb87839b35bd28b7f34ebe2a8dfe624cc5c'), 'prior': None, 'leafTarget': 446,
        'annexParts': ('Pluc_01_8_2_GTGT',), 'originalAnnexParts': (), 'expected': {"rows": ["[42]", "[43]"], "subitems": [], "tongCong7": "0", "tongCong8": "-300000000", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0", "refund": [["7551", "300000000"]], "ct13": "300000000"}},
    # Release 46906118817 and rerun 46961102253: HTKK 5.8.4 builds no 01/KHBS Muc_I.2 row for 01-2 on Z5 (the template default group) and
    # tongCong_ct11 follows the table, so ct11 0 and ct3a_1 empty with ct10 0; `allocation` below stays htkk_web's reading, not written.
    # PL 01-2/GTGT on both versions, ONLY 01-2 changed (htkk_web gate GTGT01_TT89_KHBS_PL012_RELEASED, off): the lần đầu is the input of the
    # native-matched 01GTGT-TT89-pl012-M10-2026 (HTKK 5.8.5 run 46117879570); plant 2 33,33/66,67 -> 40,00/60,00. htkk_web reading (the D1
    # bodies of CollectionDynamic01_1_KHBS / CollectionDetailSoThuePhaiNopTungTinh_01_KHBS, native-matched on HTKK 5.8.2): group 002601 with
    # [11] x 2, [12] x 2 (keys path_20 - xã - tỉnh - CQT), no tờ khai group (RemoveTableF7IfNull), Muc_I.2 +/-2.001.000 (tiểu mục 1701).
    '01GTGT-TT89-khbs-pl012-only-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl012-only-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (9640, 'fdbb9e8d14d42da23de613fe38dbb298d5e5bb510bd350ef6e37547156dea912'), 'original': (5646, '1402ee5c0879be3c93cfb76f65818f5ea03c968e7f2e3419fc98ff3b7bf950ba'), 'prior': None, 'leafTarget': 309,
        'annexParts': ('PLuc_01_2_GTGT',), 'expected': {"rows": [], "pl012Rows": ["[11]", "[11]", "[12]", "[12]"], "allocation": [["9999999997-002", "21501001", "2001000"], ["9999999997-002", "10309019", "-2001000"]], "ct11": "0", "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # Tờ khai and 01-2 raised ([32] +100.000.000, plant 1 [10] 120.000.001): nine main rows, [12] x 2; Muc_I.2 plant 1 Hà Nội / Hải Phòng
    # +10.000.000; ct11 20.000.000 with ct10 0 ([40] has no tiểu mục), so ct3a_1 is the ngày lập and ct3b = AA38 = 0.03% x P71 x O49 = 0.
    '01GTGT-TT89-khbs-pl012-increase-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl012-increase-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (11856, '0031f652b04bcea15457dee9d6d4c17ea9b691fd88ebaf54b52ad1ab2adfca4e'), 'original': (5646, '1402ee5c0879be3c93cfb76f65818f5ea03c968e7f2e3419fc98ff3b7bf950ba'), 'prior': None, 'leafTarget': 402,
        'annexParts': ('PLuc_01_2_GTGT',), 'expected': {"rows": ["[27]", "[28]", "[32]", "[33]", "[34]", "[35]", "[36]", "[40a]", "[40]"], "pl012Rows": ["[12]", "[12]"], "allocation": [["9999999997-001", "10129087", "10000000"], ["9999999997-001", "10309019", "10000000"]], "ct11": "0", "subitems": [], "tongCong7": "30000000", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # Bổ sung LẦN 2 on it (plant 1 [10] 140.000.001, [32] 2.200.000.000).
    '01GTGT-TT89-khbs-pl012-lan2-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl012-lan2-m10-2026', 'menuId': 'Z5', 'soLan': 2, 'web': (11856, 'dd6e5d8276762700326a7349f83222fc6e995d2d48df2491ec84030a5e49c0f8'), 'original': (5646, '1402ee5c0879be3c93cfb76f65818f5ea03c968e7f2e3419fc98ff3b7bf950ba'), 'prior': (11856, '0031f652b04bcea15457dee9d6d4c17ea9b691fd88ebaf54b52ad1ab2adfca4e'), 'leafTarget': 402,
        'annexParts': ('PLuc_01_2_GTGT',), 'expected': {"rows": ["[27]", "[28]", "[32]", "[33]", "[34]", "[35]", "[36]", "[40a]", "[40]"], "pl012Rows": ["[12]", "[12]"], "allocation": [["9999999997-001", "10129087", "10000000"], ["9999999997-001", "10309019", "10000000"]], "ct11": "0", "subitems": [], "tongCong7": "30000000", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # The increase on quý 4/2026 (hạn nộp 31/01/2027).
    '01GTGT-TT89-khbs-pl012-Q4-2026': {'producerCase': 'gtgt01-tt89-khbs-pl012-q4-2026', 'menuId': 'Z5', 'period': _Q4, 'soLan': 1, 'web': (11853, '42c3c424f7992e4110afe1e21a123820edbdfaa99f2e9733bc12cfe101e58b62'), 'original': (5645, '160928feb51a9c89cb3dd6db6a9349f9ddcd6c6f8ba2bcbe8e781d96291de9ac'), 'prior': None, 'leafTarget': 402,
        'annexParts': ('PLuc_01_2_GTGT',), 'expected': {"rows": ["[27]", "[28]", "[32]", "[33]", "[34]", "[35]", "[36]", "[40a]", "[40]"], "pl012Rows": ["[12]", "[12]"], "allocation": [["9999999997-001", "10129087", "10000000"], ["9999999997-001", "10309019", "10000000"]], "ct11": "0", "subitems": [], "tongCong7": "30000000", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # 01-2/GTGT ADDED by the bổ sung (round 0 without it): ReadSheet_LanTruoc(1) null, every current row against 0 ([11] x 4, [12] x 4),
    # no tờ khai group; Muc_I.2 the four groups, ct11 130.000.002.
    '01GTGT-TT89-khbs-pl012-add-annex-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl012-add-annex-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (11070, 'a0222e1f644494f1edeb2ef97353d334928f66b9ef0c3044ec417372f9ce8e11'), 'original': (3271, 'e10caa3bf1c7427a89122482cf32eb216e03bca5ba56318bdf981b5f12dc290d'), 'prior': None, 'leafTarget': 361,
        'annexParts': ('PLuc_01_2_GTGT',), 'originalAnnexParts': (), 'expected': {"rows": [], "pl012Rows": ["[11]", "[11]", "[11]", "[11]", "[12]", "[12]", "[12]", "[12]"], "allocation": [["9999999997-001", "10129087", "50000001"], ["9999999997-001", "10309019", "50000001"], ["9999999997-002", "21501001", "9999000"], ["9999999997-002", "10309019", "20001000"]], "ct11": "0", "subitems": [], "tongCong7": "130000002", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # A location MOVED (plant 1's nhà máy row Hải Phòng -> Thái Nguyên, 50,00%): pass 1 the new key against 0, pass 2 the old key against 0;
    # Muc_I.2 +/-50.000.001, ct11 0.
    '01GTGT-TT89-khbs-pl012-move-location-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl012-move-location-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (9640, '0c16d01d6c8c548a54d831c2881c09c60f0629b2c9f68bb1de3d14224e67ab6c'), 'original': (5646, '1402ee5c0879be3c93cfb76f65818f5ea03c968e7f2e3419fc98ff3b7bf950ba'), 'prior': None, 'leafTarget': 309,
        'annexParts': ('PLuc_01_2_GTGT',), 'expected': {"rows": [], "pl012Rows": ["[11]", "[11]", "[12]", "[12]"], "allocation": [["9999999997-001", "21501001", "50000001"], ["9999999997-001", "10309019", "-50000001"]], "ct11": "0", "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # 01-2/GTGT and PL 204/2025/QH15 on both versions (gates GTGT01_TT89_KHBS_PL012_RELEASED and the open NQ 204 gates): the 002601 group
    # (SheetIndex 1) before the PL 204 group (SheetIndex 9, ma_HSo empty), GetDMToKhaiPhuLucKHBS order; the tờ khai is equal (no group).
    '01GTGT-TT89-khbs-pl012-nq204-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl012-nq204-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (11598, 'b2017fdbb4b6637d7d5c37389464b829e23f140683ed97a6e87abc9a4a5be30b'), 'original': (6467, 'dcf95d7ae7e394fbd7bc90e46a7f4b64d35a9759b0050a846f3f065b8ec046ae'), 'prior': None, 'leafTarget': 363,
        'annexParts': ('PLuc_01_2_GTGT', 'PL_NQ142_GTGT'), 'expected': {"rows": [], "annexRows": ["(3)", "(4)", "[09]"], "pl012Rows": ["[11]", "[11]", "[12]", "[12]"], "allocation": [["9999999997-002", "21501001", "2001000"], ["9999999997-002", "10309019", "-2001000"]], "ct11": "0", "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # ---- W11 observation cases (htkk_web gtgt01Tt89KhbsW11ReferenceCases; gate GTGT01_TT89_KHBS_PL016_RELEASED, off), not yet run. The lần đầu
    # inputs are those of the native-matched 01GTGT-TT89-pl016-cssx-M10-2026, -cssx-ratio-M10-2026 and -dtvt-M10-2026. htkk_web reading of
    # HTKK 5.8.4 / 5.8.5 (docs/NGHIEP-VU-01-GTGT-TT89.md "Bổ sung kèm phụ lục 01-6/GTGT (W11)"): group 002603 (CSSX) / 002605 (ĐTVT) with the
    # static items ([06], [07], [20], [24]) and the dynamic ones ([14] ... [21], key ct09 - ct10 - xã - tỉnh - CQT) in MapMCT order; Muc_I.2
    # from CollectionDynamicPhanBo_01_KHBS (static [20] / [24] on the taxpayer header first, then [17]); rerun 46961102253 exported those
    # rows after a leading default group, which the web files now write too. `pl016Groups`: [ma_HSo, 01-1 MCT codes, Muc_I.2 rows as [MST, xã, ct7]].
    # CSSX on both versions, only [06] 50.000.000 -> 60.000.000: rows [06], [20]; Muc_I.2 static [20] +10.000.000; ct11 10.000.000.
    '01GTGT-TT89-khbs-pl016-cssx-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl016-cssx-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (9117, '01f9d325d692afb7505dc72d4253aa30c61f605fe4d88f904fdfddb538c6e91e'), 'original': (5316, 'a0048c0143c5edebe0d749fc012485dd2e30104edca1618c619e6fd42911f2cf'), 'prior': None, 'leafTarget': 289,
        'annexParts': ('Pluc_01_6_GTGT_CSSX',), 'expected': {"rows": [], "pl016Groups": [["002603", ["[06]", "[20]"], [["9999999997", "10129087", "10000000"]]]], "ct11": "10000000", "tongCong7": "10000000", "ct3a_1": "2026-11-13", "subitems": [], "tongCong8": "0", "ct10": "0", "ct3a_2": "0", "ct3b": "0"}},
    # CSSX row 2 [15] 150.000.075 -> 250.000.075: rows [20], [15], [16], [17]; Muc_I.2 [20] -2.000.000, [17] of 9999999997-002 +2.000.000.
    '01GTGT-TT89-khbs-pl016-cssx-row-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl016-cssx-row-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (10933, 'c3d18015e57201c2fdc194b7dba0b21e81bdc37e9b34ec2b4d7a90709119a6c7'), 'original': (5316, 'a0048c0143c5edebe0d749fc012485dd2e30104edca1618c619e6fd42911f2cf'), 'prior': None, 'leafTarget': 328,
        'annexParts': ('Pluc_01_6_GTGT_CSSX',), 'expected': {"rows": [], "pl016Groups": [["002603", ["[20]", "[15]", "[16]", "[17]"], [["9999999997", "10129087", "-2000000"], ["9999999997-002", "21501001", "2000000"]]]], "ct11": "0", "tongCong7": "0", "ct3a_1": "", "subitems": [], "tongCong8": "0", "ct10": "0", "ct3a_2": "0", "ct3b": "0"}},
    # CSSX ratio branch -> formula branch ([06] 70.000.001 -> 90.000.000): the static [24] finds the [20] row and adds its current 0
    # (CollectionDetailSoThuePhaiNopTungTinh_Static_01_KHBS existing-row branch), so ct11 41.666.667 = 6.666.667 + 20.000.000 + 15.000.000.
    '01GTGT-TT89-khbs-pl016-cssx-ratio-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl016-cssx-ratio-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (13404, '8f9f8304f1e1e3621dde2d96d61d8901a0c5523a1443e574263741a2a65da3f8'), 'original': (5356, '85db1b90c0dc661c119fe26817af226d31e16c148fdbe278698156e6175feebd'), 'prior': None, 'leafTarget': 406,
        'annexParts': ('Pluc_01_6_GTGT_CSSX',), 'expected': {"rows": [], "pl016Groups": [["002603", ["[06]", "[20]", "[24]", "[17]", "[17]", "[17]", "[21]", "[21]", "[21]"], [["9999999997", "10129087", "6666667"], ["9999999997-001", "10309019", "20000000"], ["9999999997-002", "21501001", "15000000"]]]], "ct11": "41666667", "tongCong7": "19999999", "ct3a_1": "2026-11-13", "subitems": [], "tongCong8": "0", "ct10": "0", "ct3a_2": "0", "ct3b": "0"}},
    # ĐTVT [06] 30.000.000 -> 40.000.000: group 002605 rows [06], [20]; Muc_I.2 static [20] +10.000.000.
    '01GTGT-TT89-khbs-pl016-dtvt-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl016-dtvt-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (9254, '065544c33ee9327b8b125726d9675c4c59a7fb09bfb60bd400a44067d216eb43'), 'original': (5451, '4ed5ee57168914921226d2206cc0c0d5cadebb131915876345d5f3fa129e0856'), 'prior': None, 'leafTarget': 289,
        'annexParts': ('Pluc_01_6_GTGT_DVVT',), 'expected': {"rows": [], "pl016Groups": [["002605", ["[06]", "[20]"], [["9999999997", "10129087", "10000000"]]]], "ct11": "10000000", "tongCong7": "10000000", "ct3a_1": "2026-11-13", "subitems": [], "tongCong8": "0", "ct10": "0", "ct3a_2": "0", "ct3b": "0"}},
    # CSSX ADDED by the bổ sung (round 0 without it): every static item (ct04 "0"), the dynamic rows against 0; ct11 50.000.000.
    '01GTGT-TT89-khbs-pl016-add-annex-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl016-add-annex-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (16506, '34522f9c70cccff06b27099de29d4f1e3c262bfeaf359c0abb4427e6c23950b3'), 'original': (3279, '265e99af4d4c0d450b2da152d83255f1793e16ac8c360d7010516715e865fb68'), 'prior': None, 'leafTarget': 484,
        'annexParts': ('Pluc_01_6_GTGT_CSSX',), 'originalAnnexParts': (), 'expected': {"rows": [], "pl016Groups": [["002603", ["[06]", "[07]", "[20]", "[24]", "[14]", "[14]", "[15]", "[15]", "[16]", "[16]", "[16]", "[17]", "[17]", "[17]"], [["9999999997", "10129087", "41999995"], ["9999999997-001", "10309019", "5000002"], ["9999999997-002", "21501001", "3000002"], ["9999999997-003", "10309019", "1"]]]], "ct11": "50000000", "tongCong7": "50000000", "ct3a_1": "2026-11-13", "subitems": [], "tongCong8": "0", "ct10": "0", "ct3a_2": "0", "ct3b": "0"}},
    # ---- W13 observation case (htkk_web gtgt01Tt89KhbsW13ReferenceCases; gate GTGT01_TT89_KHBS_PL017_RELEASED, off), not yet run. The lần đầu
    # is the input of 01GTGT-TT89-pl017-M10-2026 (PL 01-7/GTGT, not yet run natively either). htkk_web reading of HTKK 5.8.4 / 5.8.5
    # (docs/NGHIEP-VU-01-GTGT-TT89.md "PL 01-7/GTGT"): MapMCT Z5 has no item of SheetIndex 5, so, as with 01-8/GTGT, 01-1/KHBS keeps the
    # tờ khai group only and 01/KHBS no Muc_I.2 row of the annex; the bổ sung carries the annex with its current values. Tờ khai [32]
    # 2.000.000.000 -> 2.100.000.000, [33] 200.000.000 -> 210.000.000 (the nine increase rows, [40] +10.000.000) and [08a] 1.000.000.002 ->
    # 1.200.000.000 (no row anywhere).
    '01GTGT-TT89-khbs-pl017-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl017-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (9374, '6689e04dbe50e4f80f1df069929e707568be264c1b5b86c6ecd576f2ad1139f4'), 'original': (4033, '8a7576401ba051e13845ebf40048baea2990ba1c30534707dcd976012ba2b03c'), 'prior': None, 'leafTarget': 327,
        'annexParts': ('Pluc_01_7_GTGT',), 'expected': {"rows": ["[27]", "[28]", "[32]", "[33]", "[34]", "[35]", "[36]", "[40a]", "[40]"], "subitems": [], "tongCong7": "10000000", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
    # ---- W14 observation case (htkk_web gtgt01Tt89KhbsW14ReferenceCases; gate GTGT01_TT89_KHBS_PL018_TABLES_RELEASED, off), not yet run.
    # The lần đầu is the input of 01GTGT-TT89-pl018-5pct-tables-M10-2026 (PL 01-8/GTGT (5%) with one row in each danh sách tờ khai
    # điều chỉnh / bổ sung list and one bù trừ row; not run natively either). As in W10: no MapMCT Z5 item for the 01-8 sheets, so
    # 01-1/KHBS keeps the tờ khai group ([26], [34]) and the bổ sung carries the tables as imported. Decides: the tables survive the
    # import and the bổ sung export (ct1_tenKieuKy text, ct1_maKieuKy empty, bù trừ codes and names, N359 290.000.000).
    '01GTGT-TT89-khbs-pl018-tables-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl018-tables-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (13396, '46ab9e22e094c250312e45d31fe872a0a6da2891ec29fb7e29b413fe832e5680'), 'original': (10258, '6474faaa554bcb84fbfec550888c0874921ef295ea07fb6d2c7e8b4c33ababd0'), 'prior': None, 'leafTarget': 446,
        'annexParts': ('Pluc_01_8_2_GTGT',), 'expected': {"rows": ["[26]", "[34]"], "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},    # ---- W21 observation case (htkk_web gtgt01Tt89KhbsW21ReferenceCases; gate GTGT01_TT89_PL018_TABLES_MULTI_ROW_RELEASED, off), not yet
    # run. The lần đầu is the input of 01GTGT-TT89-pl018-5pct-tables-rows-M10-2026 (3 điều chỉnh, 2 có kê khai bổ sung, 3 bù trừ rows;
    # not run natively either). Same tờ khai group as W14 ([26], [34]). Decides: the bổ sung opens the lần đầu with every row (the import
    # inserts them below each template row), keeps their order and re-exports them, with N364 250.000.000.
    '01GTGT-TT89-khbs-pl018-tables-rows-M10-2026': {'producerCase': 'gtgt01-tt89-khbs-pl018-tables-rows-m10-2026', 'menuId': 'Z5', 'soLan': 1, 'web': (15527, 'ea373dc76c924fcd2b8f57b5e2ed33f6f2b883d45b453827dd25a82acb64383a'), 'original': (12389, '07705aec857b9ccc6e2cb5235698617566fe62f2bdf9ab933160368e34018bd7'), 'prior': None, 'leafTarget': 513,
        'annexParts': ('Pluc_01_8_2_GTGT',), 'expected': {"rows": ["[26]", "[34]"], "subitems": [], "tongCong7": "0", "tongCong8": "0", "ct10": "0", "ct3a_1": "", "ct3a_2": "0", "ct3b": "0"}},
}
# Public HTKK catalogue texts of Z5: Menu.xml sheet name and MaHoSo of the tờ khai, the MapMCT Z5 MauToKhai, the MCT codes and
# captions of its 30 main-sheet items (as written there), and the DM_MaTM names of tiểu mục 1701 and 7551.
_SHEETS = ('Tờ khai', '01/GTGT', '0026')
_ITEMS = (
    ('[21]', 'Không phát sinh hoạt động mua, bán trong kỳ'),
    ('[22]', 'Thuế giá trị gia tăng còn được khấu trừ kỳ trước chuyển sang'),
    ('[23]', 'Giá trị hàng hóa, dịch vụ của hàng hóa, dịch vụ mua vào'),
    ('[23a]', 'Trong đó: Giá trị hàng hóa, dịch vụ hàng hóa nhập khẩu'),
    ('[24]', 'Thuế giá trị gia tăng của hàng hóa, dịch vụ mua vào'),
    ('[24a]', 'Trong đó: Thuế giá trị gia tăng hàng hóa nhập khẩu'),
    ('[25]', 'Thuế giá trị gia tăng của hàng hóa, dịch vụ mua vào được khấu trừ kỳ này'),
    ('[26]', 'Giá trị Hàng hóa, dịch vụ bán ra không chịu thuế giá trị gia tăng'),
    ('[27]', 'Giá trị Hàng hóa, dịch vụ bán ra chịu thuế giá trị gia tăng ([27]=[29]+[30]+[32]+[32a]-[32b]'),
    ('[28]', 'Thuế GTGT của Hàng hóa, dịch vụ bán ra chịu thuế giá trị gia tăng [28]=[31]+[33]'),
    ('[29]', 'Giá trị Hàng hoá, dịch vụ bán ra chịu thuế suất 0%'),
    ('[30]', 'Giá trị Hàng hoá, dịch vụ bán ra chịu thuế suất 5%'),
    ('[31]', 'Thuế GTGT của Hàng hoá, dịch vụ bán ra chịu thuế suất 5%'),
    ('[32]', 'Giá trị Hàng hoá, dịch vụ bán ra chịu thuế suất 10%'),
    ('[33]', 'Thuế GTGT Hàng hoá, dịch vụ bán ra chịu thuế suất 10%'),
    ('[32a]', 'Giá trị Hàng hoá, dịch vụ bán ra không kê khai tính nộp thuế'),
    ('[32b]', 'Giá trị Hàng hoá, dịch vụ bán ra không tính vào giá tính thuế giá trị gia tăng'),
    ('[34a]', 'Giá trị Hàng hoá, dịch vụ bán ra không thuộc phạm vi điều chỉnh của pháp luật thuế giá trị gia tăng'),
    ('[34]', 'Tổng doanh thu của hàng hóa, dịch vụ bán ra ([34]=[26]+[27]+[34a];'),
    ('[35]', 'Tổng thuế giá trị gia tăng của hàng hóa, dịch vụ bán ra [35]=[28])'),
    ('[36]', 'Thuế giá trị gia tăng phát sinh trong kỳ ([36]=[35]-[25])'),
    ('[37]', 'Điều chỉnh giảm'),
    ('[38]', 'Điều chỉnh tăng'),
    ('[39a]', 'Thuế giá trị gia tăng nhận bàn giao được khấu trừ trong kỳ'),
    ('[40a]', 'Thuế giá trị gia tăng phải nộp của hoạt động sản xuất kinh doanh trong kỳ {[40a]=([36]-[22]+[37]-[38]-[39a]) ≥ 0}'),
    ('[40b]', 'Thuế giá trị gia tăng mua vào của dự án đầu tư được bù trừ với thuế GTGT còn phải nộp của hoạt động sản xuất kinh doanh cùng kỳ tính thuế ([40b]≤[40a])'),
    ('[40]', 'Thuế giá trị gia tăng còn phải nộp trong kỳ ([40]=[40a]-[40b])'),
    ('[41]', 'Thuế giá trị gia tăng chưa khấu trừ hết kỳ này {[41]=([36]-[22]+[37]-[38]-[39a]) ≤ 0}'),
    ('[42]', 'Thuế giá trị gia tăng đề nghị hoàn ([42] ≤ [41])'),
    ('[43]', 'Thuế giá trị gia tăng còn được khấu trừ chuyển kỳ sau ([43]=[41]-[42])'),
)
_SUBITEMS = ('Thuế giá trị gia tăng hàng sản xuất, kinh doanh trong nước (gồm cả dịch vụ trong lĩnh vực dầu khí)', 'Hoàn thuế giá trị gia tăng')
# PL 204/2025/QH15 group of 01-1/KHBS: the MapMCT SheetName and the five MapMCT codes and captions of SheetIndex 9. Its ma_HSo is
# empty: runs 46309318229, 46309319743, 46309321316 (web 79e930be, HTKK 5.8.4) exported <ma_HSo/> where the web file had the Menu
# sheet 01_11 MaHoSo 002609, the only difference of the three. GetMaHoSo_01_1_KHBS looks the sheet up by SheetName only (01_11 is
# named "PL 204/2025/QH15"), with a fallback for SheetIndex 0 only; htkk_web re-pinned the three web files with <ma_HSo/>.
_NQ204_SHEET = ('PL 142/2024/QH15-174/2024/QH15-204/2025/QH15',)
_NQ204_ITEMS = (
    ('(3)', 'Tổng cộng giá trị hàng hóa, dịch vụ mua vào chưa có thuế GTGT được khấu trừ trong kỳ'),
    ('(4)', 'Tổng cộng thuế GTGT của hàng hóa, dịch vụ mua vào được khấu trừ trong kỳ'),
    ('(3)', 'Tổng cộng giá trị hàng hóa, dịch vụ chưa có thuế GTGT'),
    ('(6)', 'Tổng cộng thuế GTGT của hàng hóa, dịch vụ bán ra được giảm'),
    ('[09]', 'Chênh lệch thuế GTGT của hàng hoá, dịch vụ bán ra và mua vào trong kỳ được áp dụng mức thuế suất thuế giá trị gia tăng 8%'),
)
# W10: the 01-2/GTGT group of 01-1/KHBS and Muc_I.2: the MapMCT SheetName, the Menu MaHoSo of sheet 01_2 (exact name), and the codes
# and captions of the three dynamic items of SheetIndex 1 as written (UpdateCtForDoiTac drops the "[nn] - " prefix).
_PL012_SHEET = ('01-2/GTGT', '002601')
_PL012_ITEMS = (('[10]', 'Số thuế GTGT phải nộp của nhà máy thủy điện'), ('[11]', 'Tỷ lệ phân bổ (%)'), ('[12]', 'Số thuế phải nộp [12]=[11]x [10]'))
# W11: the two PL 01-6/GTGT groups (MapMCT SheetName, Menu MaHoSo by exact name) and the codes and captions of their 01-1 items as written
# (static ones trimmed, dynamic ones without the "[nn] - " prefix).
_PL016_SHEETS = ('01-6/GTGT (CSSX)', '002603', '01-6/GTGT (ĐTVT)', '002605')
_PL016_ITEMS = (
    ('[06]', 'Số thuế phải nộp của cơ sở sản xuất/dịch vụ viễn thông cước trả sau'),
    ('[07]', 'Tổng doanh thu chưa có thuế giá trị gia tăng của sản phẩm sản xuất ra'),
    ('[20]', 'Số thuế phải nộp cho nơi NNT đóng trụ sở chính ([20]=[06]-[19]'),
    ('[24]', 'Số thuế phải nộp cho nơi NNT đóng trụ sở chính  [24]=[06]-[23])'),
    ('[14]', 'Doanh thu sản phẩm sản xuất của cơ sở sản xuất/Doanh thu dịch vụ viễn thông cước trả sau (chưa có thuế giá trị gia tăng) - Hàng hóa chịu thuế suất 5%'),
    ('[15]', 'Doanh thu sản phẩm sản xuất của cơ sở sản xuất/Doanh thu dịch vụ viễn thông cước trả sau (chưa có thuế giá trị gia tăng) - Hàng hóa chịu thuế suất 10%'),
    ('[16]', 'Tổng cộng Doanh thu sản phẩm sản xuất của cơ sở sản xuất/Doanh thu dịch vụ viễn thông cước trả sau (chưa có thuế giá trị gia tăng)'),
    ('[17]', 'Số thuế phải nộp cho từng tỉnh nơi có cơ sở sản xuất/đơn vị phụ thuộc kinh doanh dịch vụ viễn thông cước trả sau'),
    ('[21]', 'Số thuế phải nộp cho từng tỉnh nơi có cơ sở sản xuất trong trường hợp)'),
    ('[16]', 'Tổng cộng Doanh thu sản phẩm sản xuất của cơ sở sản xuất/Doanh thu dịch vụ viễn thông cước trả sau (chưa có thuế giá trị gia tăng) [16]=[14]+[15]'),
)
CATALOGUE_TEXTS = frozenset(_SHEETS + tuple(code for code, _ in _ITEMS) + tuple(caption for _, caption in _ITEMS) + _SUBITEMS
                            + _NQ204_SHEET + tuple(code for code, _ in _NQ204_ITEMS) + tuple(caption for _, caption in _NQ204_ITEMS)
                            + _PL012_SHEET + tuple(code for code, _ in _PL012_ITEMS) + tuple(caption for _, caption in _PL012_ITEMS)
                            + _PL016_SHEETS + tuple(code for code, _ in _PL016_ITEMS) + tuple(caption for _, caption in _PL016_ITEMS))
for _spec in CASES.values():
    _spec['catalogueTexts'] = CATALOGUE_TEXTS
    _spec['inputMode'] = IMPORT
    _spec.setdefault('annexParts', ())
    _spec['htkkVersion'] = HTKK_VERSION
    _spec['producer'], _spec['exporter'] = PRODUCER, EXPORTER
