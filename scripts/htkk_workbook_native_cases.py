"""Candidate web->HTKK cases for descriptor-workbook declarations (03/TNDN N8, BCTC A2/A5/A6/78/U9).

The file is a pinned copy of htkk_web data/htkk-workbook-native-cases.json. It is NOT part
of the dispatchable registry (htkk-native-cases.json): no workflow option, producer or
driver may read it until a reviewed Windows driver for these menus exists. This module only
validates the plan offline: synthetic identity, Menu.xml unit, bounded inputs and expected
leaves. It never executes application code and grants no coverage.
"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).parent
PLAN_FILE = ROOT / 'htkk-workbook-native-cases.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-582.json: 03/TNDN with the C7 rate chosen in the
# DC_184 combobox (15% / 17%), registered as non-gating cases on the HTKK 5.8.2 oracle (htkk-native-cases.json).
PLAN_582_FILE = ROOT / 'htkk-workbook-native-cases-582.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-y2026.json: quyết toán năm 2026 (period 01/01/2026–31/12/2026) of
# 03/TNDN (20% and the C7 rate 15%), BCTC TT133 and TT200, registered as non-gating cases on the HTKK 5.8.5 oracle. Same menus,
# XML versions and classes as 5.8.1 (HTKK-5.8.4-IMPACT.md, HTKK-5.8.5-IMPACT.md: (a)); ngày ký / ngày lập 27/11/2026.
PLAN_Y2026_FILE = ROOT / 'htkk-workbook-native-cases-y2026.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-tt99.json: BCTC năm TT99/2025 (menu U9, BctcTt99Nckt305, XML 3.0.5,
# going-concern branch), registered as non-gating cases on the HTKK 5.8.5 oracle. Menu.xml U9, 99_BCTC_305 xls/xsd, the controls
# and _xml_ templates and the class IL are the same in HTKK 5.8.1 to 5.8.5. The workbook names its sheets 01_1..01_3 (Menu.xml
# 01-1..01-3, same order); the plan selects workbook sheets, the registry unit names Menu.xml sheets.
PLAN_TT99_FILE = ROOT / 'htkk-workbook-native-cases-tt99.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-tt99-klt.json (W16): the same U9 set for a doanh nghiệp KHÔNG đáp ứng giả định
# hoạt động liên tục (DoanhNghiepHoatDongLienTuc "KL", the period dialog's chkQTNamDau_KhongHoatDongLienTuc), non-gating on the HTKK
# 5.8.5 oracle. Each case carries goingConcern "KL"; sheet 01 inputs are in the B 01 - DNKLT rows 260-372 and the signature rows only.
PLAN_TT99_KLT_FILE = ROOT / 'htkk-workbook-native-cases-tt99-klt.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-tt133-b01b-klt.json (W24): BCTC TT133/2016 B01b-DNN (menu A5,
# BctcB01bTt133Nckt232) and B01-DNNKLT (menu A6, BctcB01KltTt133Nckt232, the set of a doanh nghiệp không đáp ứng giả định hoạt động
# liên tục), XML 2.3.2, năm 2026, non-gating on the HTKK 5.8.5 oracle. Same synthetic header and dates as the năm 2026 plan. A6 is its
# own menu: no going-concern check box in the period dialog (SetLayoutToKhaiNamTuNgayDenNgayBCTC shows it for 78, 58 and U9 only).
PLAN_TT133_FILE = ROOT / 'htkk-workbook-native-cases-tt133-b01b-klt.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-w9.json (W9): 03/TNDN năm 2026 with the dynamic annex 03-4/TNDN (thuế đã
# nộp ở nước ngoài), non-gating on the HTKK 5.8.5 oracle. Each case also carries `rows`, the 03-4 table rows (column → value): the
# tên/địa chỉ texts are marked giả lập, Q a Catalogue_Quoc_Gia_full code, R/U/AL whole amounts, AE a rate with at most 2 decimals.
PLAN_W9_FILE = ROOT / 'htkk-workbook-native-cases-w9.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-w9b.json (W9b): 03/TNDN năm 2026 with the dynamic annex 03-8/TNDN (phân bổ số
# thuế cho cơ sở sản xuất), non-gating on the HTKK 5.8.5 oracle. Each case carries `rows`, the 03-8 table rows (column → value: E loại
# DC_09 code, F a giả lập text, P the synthetic MST (head office), a branch 9999999997001/002 or a 5-digit mã địa điểm, R/T/V/AA catalogue
# codes of the reviewed places, AF/AN/AO whole amounts; AI/AM absent = HTKK's copies). The profile is the fixed synthetic one (Thuế tỉnh
# 10100, CQT quản lý 10129), so a head-office row has R from it and no CQT (SetLockUnlockBang_P_03_8 locks R and AA).
PLAN_W9B_FILE = ROOT / 'htkk-workbook-native-cases-w9b.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-w9c.json (W9c): 03/TNDN năm 2026 with the ưu đãi annex 03-3A/TNDN (thuế TNDN
# được ưu đãi của dự án đầu tư mới), non-gating on the HTKK 5.8.5 oracle. Each case carries `blocks`, the ưu đãi blocks (template cell →
# value: K23 uuDai 01/02, F31 tỉnh, U31 xã, F25 Thuế tỉnh, O25 CQT, O55/O56 amounts), and `rows`, each block's table A (key 03-3A,
# 03-3A#2; D/O/P giả lập texts, F the synthetic MST or a branch, L a DC_13 code, Q a DM_NganhCoDoanhThuCao code, U/W years, X..AA whole
# amounts, AF a rate ≤ 20, AK a DC_12 code). The profile is the fixed synthetic one (Thuế tỉnh 10100, CQT quản lý 10129).
PLAN_W9C_FILE = ROOT / 'htkk-workbook-native-cases-w9c.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-w12.json (W12): 03/TNDN năm 2026 with the ưu đãi annexes 03-3C/TNDN (doanh
# nghiệp sử dụng nhiều lao động nữ / lao động là người dân tộc thiểu số) and 03-3D/TNDN (doanh nghiệp khoa học và công nghệ / chuyển
# giao công nghệ), non-gating on the HTKK 5.8.5 oracle. Each case carries `blocks`, the ưu đãi blocks of its annex (template cell →
# value: K23 uuDai 01/02, the reviewed khác tỉnh place, checkboxes "1", whole amounts, dd/mm/yyyy dates of 2024..2026, synthetic
# số xác nhận / số giấy chứng nhận, giả lập texts); the 03-3D cases also carry `rows` (key 03-3D: D a giả lập text, F the synthetic MST,
# a branch or the mã địa điểm 00001, L / O small numbers and years, P..U whole amounts, AL a DC_12 code).
PLAN_W12_FILE = ROOT / 'htkk-workbook-native-cases-w12.json'
# Pinned copy of htkk_web data/htkk-workbook-native-cases-w12b.json (W12b): 03/TNDN năm 2026 with the ưu đãi annex 03-3B/TNDN (dự án đầu
# tư mở rộng), non-gating on the HTKK 5.8.5 oracle. Shaped like the W9c 03-3A plan: `blocks` (K23 uuDai 01/02, the reviewed khác tỉnh
# place F31 / V31 / F25 / O25, O55 / O56 whole amounts) and `rows` (key 03-3B, 03-3B#2: D / O giả lập texts, P DA-GL-nn, F the synthetic
# MST or a branch, L a DC_13 code, Q a DC_15 tiêu chí code, R a reviewed lĩnh vực code, U / W small numbers, V / X years, Y..AB and AF whole
# amounts, AG a rate ≤ 20, AL a DC_12 code).
PLAN_W12B_FILE = ROOT / 'htkk-workbook-native-cases-w12b.json'
TT99_SHEETS = {'01_1': '01-1', '01_2': '01-2', '01_3': '01-3'}
# Reviewed Menu.xml HTKK 5.8.1 identities (MaToKhai / VersionXML / KieuKy) for each menu.
UNITS = {
    'N8': {'xmlVersion': '2.9.4', 'maTKhai': '892', 'kieuKy': '11', 'menuChain': ['101', '101_2', 'N8'],
           'appendices': {'03-1A', '03-1B', '03-1C', '03-2', '03-5'}, 'xsd': 'Validate/03_TNDN_TT80_294.xsd'},
    'A2': {'xmlVersion': '2.3.2', 'maTKhai': '683', 'kieuKy': '26', 'menuChain': ['101', '101_6', 'A2'],
           'appendices': {'01-1', '01-2', '01-3', '01-4'}, 'xsd': 'Validate/133_B01A_DNN_BCTC_232.xsd'},
    '78': {'xmlVersion': '2.2.6', 'maTKhai': '402', 'kieuKy': '26', 'menuChain': ['101', '101_6', '78'],
           'appendices': {'01-1', '01-2', '01-3'}, 'xsd': 'Validate/200_01_CDKT_226.xsd'},
}
# Menu.xml U9 (HTKK 5.8.1 to 5.8.5): MaToKhai 1281, VersionXML 3.0.5, KieuKy 26, StartDate 01/01/2026.
UNITS_TT99 = {'U9': {'xmlVersion': '3.0.5', 'maTKhai': '1281', 'kieuKy': '26', 'menuChain': ['101', '101_6', 'U9'],
                     'appendices': set(TT99_SHEETS), 'xsd': 'Validate/99_BCTC_305.xsd'}}
# Menu.xml A5 / A6 (HTKK 5.8.1 to 5.8.5): MaToKhai 684 / 685, VersionXML 2.3.2, KieuKy 26, StartDate 01/01/2017. A6 has no BCĐTK sheet.
UNITS_TT133 = {'A5': {'xmlVersion': '2.3.2', 'maTKhai': '684', 'kieuKy': '26', 'menuChain': ['101', '101_6', 'A5'],
                      'appendices': {'01-1', '01-2', '01-3', '01-4'}, 'xsd': 'Validate/133_B01B_DNN_BCTC_232.xsd'},
               'A6': {'xmlVersion': '2.3.2', 'maTKhai': '685', 'kieuKy': '26', 'menuChain': ['101', '101_6', 'A6'],
                      'appendices': {'01-1', '01-2', '01-3'}, 'xsd': 'Validate/133_B01_DNN_BCTC_KLT_232.xsd'}}
TT133 = {'caseIds': ('BCTC133-B01b-basic-Y2026', 'BCTC133-B01b-direct-Y2026', 'BCTC133-KLT-basic-Y2026', 'BCTC133-KLT-direct-Y2026')}
# Reviewed catalogue codes the plan may choose for 03/TNDN ct04 (G14).
INDUSTRY_CODES = frozenset({('N8', '03', 'G14', '000'), ('N8', '03', 'G14', 'C10')})
# Reviewed DC_184 codes (DM_DUNG_CHUNG.xml 5.8.2, unchanged from 5.8.1) the 5.8.2 plan may choose for the N8 C7
# rate (C66, SelectedValue R66). Tndn03TT80Nckt294.AutoBindData_0 unlocks C66 only from PeriodInfo.Nam 2025.
RATE_CODES = frozenset({('N8', '03', 'C66', '15'), ('N8', '03', 'C66', '17')})
RATE_NAMES = {'15': '+ Thu nhập tính thuế áp dụng thuế suất 15%', '17': '+ Thu nhập tính thuế áp dụng thuế suất 17%'}
RATE_PATH = 'HSoThueDTu/HSoKhaiThue/CTieuTKhaiChinh/ctC7_'
SYNTHETIC = {'taxId': '9999999997', 'taxpayerName': 'DỮ LIỆU GIẢ LẬP — KHÔNG NỘP THUẾ', 'signer': 'Người thử nghiệm', 'signDate': '20/03/2026'}
# The năm 2026 plan (HTKK 5.8.5): the same synthetic identity, signed and created on 27/11/2026, every case on 01/01/2026–31/12/2026.
Y2026 = {'header': dict(SYNTHETIC, signDate='27/11/2026'), 'createdDate': '2026-11-27', 'period': {'year': 2026, 'fromDate': '01/01/2026', 'toDate': '31/12/2026'},
         'caseIds': ('03TNDN-profit20-Y2026', '03TNDN-rate15-Y2026', 'BCTC133-B01a-basic-Y2026', 'BCTC200-LT-basic-Y2026')}
# The TT99 plan signs (ngayLap, W385) on another day than its creation day: HTKK keeps the export day in TKhaiThue/ngayKy.
W9 = {'header': dict(SYNTHETIC, signDate='01/12/2026'), 'createdDate': '2026-12-01', 'caseIds': ('03TNDN-annex034-one-country-Y2026', '03TNDN-annex034-two-countries-Y2026', '03TNDN-annex034-capped-Y2026'),
      'rowColumns': {'E', 'O', 'Q', 'R', 'U', 'AE', 'AL'}}
W9B = {'header': W9['header'], 'createdDate': W9['createdDate'], 'caseIds': ('03TNDN-annex038-two-sites-Y2026', '03TNDN-annex038-head-office-Y2026', '03TNDN-annex038-rounding-Y2026'),
       'required': {'E', 'F', 'P', 'R', 'T', 'V', 'AF'}, 'optional': {'AA', 'AI', 'AM', 'AN', 'AO'},
       'places': {'101': '10129087', '103': '10309019', '215': '21501001'}}
W9C = {'header': W9['header'], 'createdDate': W9['createdDate'], 'caseIds': ('03TNDN-annex033a-cung-tinh-Y2026', '03TNDN-annex033a-khac-tinh-Y2026'),
       'header_cells': {'K23', 'C27', 'F31', 'U31', 'F25', 'O25', 'O55', 'O56'}, 'required': {'D', 'F', 'L', 'Q'},
       'optional': {'O', 'P', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'AA', 'AE', 'AF', 'AK'},
       # The reviewed khác tỉnh place: tỉnh 103 / xã 10309019 (Phường Đồ Sơn), Thuế tỉnh 10300, CQT 10309.
       'places': {('103', '10309019', '10300', '10309')}, 'dieuKien': {'0224', '0273'}, 'linhVuc': {'C10', 'C26'}, 'tyLeGiam': {'50', '100'}}
W12 = {'header': W9['header'], 'createdDate': W9['createdDate'],
       'caseIds': ('03TNDN-annex033c-lao-dong-nu-Y2026', '03TNDN-annex033c-khac-tinh-Y2026', '03TNDN-annex033d-chuyen-giao-khcn-Y2026', '03TNDN-annex033d-khac-tinh-Y2026'),
       # Header / Footer inputs of each annex by kind (checkbox, whole amount, date, synthetic text pattern); the xã cell; the khác tỉnh place.
       'annexes': {'03-3C': {'xa': 'F40', 'checkbox': {'C45', 'C51'}, 'amount': {'K47', 'K53', 'P68', 'P69', 'P70', 'P71', 'P72', 'P73', 'P76', 'P77', 'P79', 'P80', 'P85', 'P86'},
                             'date': {'R49', 'R55'}, 'text': {'P49': r'XN-(LDN|DTTS)-[0-9]{3}/2026', 'P55': r'XN-(LDN|DTTS)-[0-9]{3}/2026'}},
                   '03-3D': {'xa': 'U31', 'checkbox': {'C44', 'C57'}, 'amount': {'O47', 'O48', 'O49', 'O50', 'O51', 'O75', 'O76', 'O99', 'O100'},
                             'date': {'P61'}, 'text': {'K61': r'GCN-KHCN-[0-9]{4}', 'F63': r'.*giả lập.*', 'D67': r'.*giả lập.*', 'D68': r'.*giả lập.*',
                                                       'D69': r'.*giả lập.*', 'D70': r'.*giả lập.*', 'D71': r'.*giả lập.*', 'O78': r'20(2[0-6])'}}},
       'places': {('103', '10309019', '10300', '10309')}, 'rowRequired': {'D', 'F', 'L', 'O', 'P'}, 'rowOptional': {'Q', 'R', 'U', 'AL'}, 'tyLeGiam': {'50', '100'}}
W12B = {'header': W9['header'], 'createdDate': W9['createdDate'], 'caseIds': ('03TNDN-annex033b-cung-tinh-Y2026', '03TNDN-annex033b-khac-tinh-Y2026'),
        'header_cells': {'K23', 'F31', 'V31', 'F25', 'O25', 'O55', 'O56'}, 'required': {'D', 'F', 'L', 'Q', 'R'},
        'optional': {'O', 'P', 'U', 'V', 'W', 'X', 'Y', 'Z', 'AA', 'AB', 'AF', 'AG', 'AL'},
        'places': W9C['places'], 'dieuKien': W9C['dieuKien'], 'tieuChi': {'01', '02', '03'}, 'linhVuc': W9C['linhVuc'], 'tyLeGiam': W9C['tyLeGiam']}
SYNTHETIC_TT99 = {**SYNTHETIC, 'signDate': '25/11/2026'}
# The KL plan: its case ids, and the rows of sheet 01 it may fill (BctcTt99Nckt305 rowStart_HDKLL_Tk 260 .. rowEnd_Tk 372, signatures
# 383/385). ExportXML_0 (else branch) writes hoatDongLienTuc false and hoatDongKhongLienTuc true.
TT99_KLT = {'caseIds': ('BCTC99-KLT-basic-Y2026', 'BCTC99-KLT-direct-Y2026', 'BCTC99-KLT-capital-Y2026'), 'rows': set(range(260, 373)) | {383, 385},
            'flags': {'HSoThueDTu/HSoKhaiThue/CTieuTKhaiChinh/hoatDongLienTuc': 'false', 'HSoThueDTu/HSoKhaiThue/CTieuTKhaiChinh/hoatDongKhongLienTuc': 'true'}}

def check(value, reason='WORKBOOK_CASE_POLICY'):
    if not value: raise ValueError(reason)

def no_duplicate_keys(pairs):
    keys = [k for k, _ in pairs]; check(len(keys) == len(set(keys)), 'WORKBOOK_CASE_DUPLICATE_KEY'); return dict(pairs)

def validate(raw: bytes, version='5.8.1', kind=None):
    check(len(raw) <= 65536, 'WORKBOOK_CASE_SIZE')
    check(version in ('5.8.1', '5.8.2', '5.8.5'))
    rates = version == '5.8.2'
    # Two plans on the HTKK 5.8.5 oracle: BCTC TT99 (kind 'tt99') and quyết toán năm 2026 of N8/A2/78 (kind 'y2026'), which may
    # carry a C7 rate case too.
    # Without a kind the 5.8.5 plan is the TT99 one.
    kind = 'tt99' if kind is None and version == '5.8.5' else kind
    check(kind in (None, 'tt99', 'tt99klt', 'tt133', 'y2026', 'w9', 'w9b', 'w9c', 'w12', 'w12b') and (kind is None) == (version != '5.8.5'))
    tt133 = kind == 'tt133'; klt = kind == 'tt99klt'; w12b = kind == 'w12b'; w12 = kind == 'w12' or w12b; tt99 = kind == 'tt99' or klt; w9c = kind == 'w9c'; w9b = kind == 'w9b' or w9c or w12; w9 = kind == 'w9'; y2026 = kind == 'y2026' or w9 or w9b or tt133
    units = UNITS_TT99 if tt99 else UNITS_TT133 if tt133 else UNITS
    plan = json.loads(raw.decode('utf-8'), object_pairs_hook=no_duplicate_keys)
    check(set(plan) == {'format', 'htkkVersion', 'nativeQualified', 'filingEnabled', 'driverImplemented', 'scope', 'header', 'createdDate', 'cases'})
    check(plan['format'] == 'htkk-workbook-native-case-plan-v1' and plan['htkkVersion'] == version)
    check(plan['nativeQualified'] is False and plan['filingEnabled'] is False and plan['driverImplemented'] is False, 'WORKBOOK_CASE_GATE')
    check(plan['header'] == (SYNTHETIC_TT99 if tt99 else W9['header'] if w9 or w9b else Y2026['header'] if y2026 else SYNTHETIC), 'WORKBOOK_CASE_PRIVACY')
    check(re.fullmatch(r'\d{4}-\d{2}-\d{2}', plan['createdDate']) and (not y2026 or plan['createdDate'] == (W9 if w9 or w9b else Y2026)['createdDate']))
    cases = plan['cases']; check(type(cases) is list and 0 < len(cases) <= 32)
    seen = set()
    for case in cases:
        check(set(case) == {'caseId', 'menuId', 'xmlVersion', 'period', 'selected', 'overrides', 'expected'} | ({'goingConcern'} if klt else {'rows'} if w9 else {'rows', 'blocks'} if w9c else {'rows', 'blocks'} if w12b else ({'blocks', 'rows'} if case.get('selected', [None, None])[-1] == '03-3D' else {'blocks'}) if w12 else {'rows'} if w9b else set()))
        check(re.fullmatch(r'[A-Za-z0-9-]{1,80}', case['caseId']) and case['caseId'] not in seen); seen.add(case['caseId'])
        unit = units.get(case['menuId']); check(unit, 'WORKBOOK_CASE_MENU')
        check(case['xmlVersion'] == unit['xmlVersion'])
        period = case['period']
        check(period == ({'year': 2026, 'fromDate': '01/01/2026', 'toDate': '31/12/2026'} if tt99 else Y2026['period'] if y2026 else {'year': 2025, 'fromDate': '01/01/2025', 'toDate': '31/12/2025'}), 'WORKBOOK_CASE_PERIOD')
        check(type(case['selected']) is list and len(set(case['selected'])) == len(case['selected']) and set(case['selected']) <= unit['appendices'] | ({'03-4'} if w9 else {'03-3A'} if w9c else {'03-3B'} if w12b else {'03-3C', '03-3D'} if w12 else {'03-8'} if w9b else set()))
        if w12b:
            # The 03-3B blocks and their rows, as the 03-3A ones of W9c (plus Q tiêu chí, R lĩnh vực, AB, AL instead of AK).
            blocks = case['blocks']
            check(case['selected'] == ['03-1A', '03-3B'] and set(blocks) == {'03-3B'} and type(blocks['03-3B']) is list and 0 < len(blocks['03-3B']) <= 3, 'WORKBOOK_CASE_ROWS')
            keys = ['03-3B' if b == 0 else '03-3B#%d' % (b + 1) for b in range(len(blocks['03-3B']))]
            check(type(case['rows']) is dict and set(case['rows']) == set(keys) and all(type(case['rows'][k]) is list and 0 < len(case['rows'][k]) <= 4 for k in keys), 'WORKBOOK_CASE_ROWS')
            for header, key in zip(blocks['03-3B'], keys):
                check(type(header) is dict and set(header) <= W12B['header_cells'] and header.get('K23') in ('01', '02') and all(type(v) is str for v in header.values()), 'WORKBOOK_CASE_ROWS')
                place = tuple(header.get(c) for c in ('F31', 'V31', 'F25', 'O25'))
                check(place in W12B['places'] if header['K23'] == '02' else place == (None, None, None, None) and 'O55' not in header and 'O56' not in header, 'WORKBOOK_CASE_ROWS')
                check(all(re.fullmatch(r'(0|[1-9][0-9]{0,14})', header[c]) for c in ('O55', 'O56') if c in header), 'WORKBOOK_CASE_ROWS')
                for row in case['rows'][key]:
                    check(type(row) is dict and W12B['required'] <= set(row) <= W12B['required'] | W12B['optional'] and all(type(v) is str and len(v) <= 64 for v in row.values()), 'WORKBOOK_CASE_ROWS')
                    check('giả lập' in row['D'] and ('O' not in row or 'giả lập' in row['O']) and ('P' not in row or re.fullmatch(r'DA-GL-[0-9]{2}', row['P'])), 'WORKBOOK_CASE_PRIVACY')
                    check(row['F'] == '9999999997' if header['K23'] == '01' else row['F'] in ('9999999997001', '9999999997002'), 'WORKBOOK_CASE_PRIVACY')
                    check(row['L'] in W12B['dieuKien'] and row['Q'] in W12B['tieuChi'] and row['R'] in W12B['linhVuc'] and row.get('AL', '50') in W12B['tyLeGiam'], 'WORKBOOK_CASE_ROWS')
                    check(all(re.fullmatch(r'20(2[0-6])', row[c]) for c in ('V', 'X') if c in row) and all(re.fullmatch(r'(0|[1-9][0-9]{0,2})', row[c]) for c in ('U', 'W') if c in row), 'WORKBOOK_CASE_ROWS')
                    check(all(re.fullmatch(r'(0|[1-9][0-9]{0,14})', row[c]) for c in ('Y', 'Z', 'AA', 'AB', 'AF') if c in row) and ('AG' not in row or re.fullmatch(r'(0|[1-9]|1[0-9]|20)(\.[0-9]{1,2})?', row['AG'])), 'WORKBOOK_CASE_ROWS')
        elif w12:
            # The 03-3C / 03-3D blocks (and the 03-3D rows): only the input cells, bounded, synthetic texts and MSTs, reviewed codes and places.
            check(type(case['selected']) is list and len(case['selected']) == 2 and case['selected'][0] == '03-1A' and case['selected'][1] in W12['annexes'], 'WORKBOOK_CASE_ROWS')
            sheet = case['selected'][1]; spec = W12['annexes'][sheet]; blocks = case['blocks']
            check(set(blocks) == {sheet} and type(blocks[sheet]) is list and 0 < len(blocks[sheet]) <= 3, 'WORKBOOK_CASE_ROWS')
            inputs = spec['checkbox'] | spec['amount'] | spec['date'] | set(spec['text']) | {'K23', 'F31', spec['xa'], 'F25', 'O25'}
            for header in blocks[sheet]:
                check(type(header) is dict and set(header) <= inputs and header.get('K23') in ('01', '02') and all(type(v) is str and len(v) <= 64 for v in header.values()), 'WORKBOOK_CASE_ROWS')
                place = tuple(header.get(c) for c in ('F31', spec['xa'], 'F25', 'O25'))
                check(place in W12['places'] if header['K23'] == '02' else place == (None, None, None, None), 'WORKBOOK_CASE_ROWS')
                check(all(header[c] == '1' for c in spec['checkbox'] if c in header) and all(re.fullmatch(r'(0|[1-9][0-9]{0,14})', header[c]) for c in spec['amount'] if c in header), 'WORKBOOK_CASE_ROWS')
                check(all(re.fullmatch(r'(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/202[4-6]', header[c]) for c in spec['date'] if c in header), 'WORKBOOK_CASE_ROWS')
                check(all(re.fullmatch(pattern, header[c]) for c, pattern in spec['text'].items() if c in header), 'WORKBOOK_CASE_PRIVACY')
            if sheet == '03-3D':
                keys = ['03-3D' if b == 0 else '03-3D#%d' % (b + 1) for b in range(len(blocks[sheet]))]
                check(type(case['rows']) is dict and set(case['rows']) == set(keys) and all(type(case['rows'][k]) is list and 0 < len(case['rows'][k]) <= 4 for k in keys), 'WORKBOOK_CASE_ROWS')
                for header, key in zip(blocks[sheet], keys):
                    for row in case['rows'][key]:
                        check(type(row) is dict and W12['rowRequired'] <= set(row) <= W12['rowRequired'] | W12['rowOptional'] and all(type(v) is str and len(v) <= 64 for v in row.values()), 'WORKBOOK_CASE_ROWS')
                        check('giả lập' in row['D'] and (row['F'] == '9999999997' if header['K23'] == '01' else row['F'] in ('9999999997001', '9999999997002', '00001')), 'WORKBOOK_CASE_PRIVACY')
                        check(re.fullmatch(r'[0-9]{1,2}', row['L']) and re.fullmatch(r'20(2[0-6])', row['O']) and row.get('AL', '50') in W12['tyLeGiam'], 'WORKBOOK_CASE_ROWS')
                        check(all(re.fullmatch(r'(0|[1-9][0-9]{0,14})', row[c]) for c in ('P', 'Q', 'R', 'U') if c in row), 'WORKBOOK_CASE_ROWS')
        elif w9c:
            # The 03-3A blocks and their rows: only the input cells, bounded, synthetic texts and MSTs, reviewed codes and places.
            blocks = case['blocks']
            check(case['selected'] == ['03-1A', '03-3A'] and set(blocks) == {'03-3A'} and type(blocks['03-3A']) is list and 0 < len(blocks['03-3A']) <= 3, 'WORKBOOK_CASE_ROWS')
            keys = ['03-3A' if b == 0 else '03-3A#%d' % (b + 1) for b in range(len(blocks['03-3A']))]
            check(type(case['rows']) is dict and set(case['rows']) == set(keys) and all(type(case['rows'][k]) is list and 0 < len(case['rows'][k]) <= 4 for k in keys), 'WORKBOOK_CASE_ROWS')
            for header, key in zip(blocks['03-3A'], keys):
                check(type(header) is dict and set(header) <= W9C['header_cells'] and header.get('K23') in ('01', '02') and all(type(v) is str for v in header.values()), 'WORKBOOK_CASE_ROWS')
                place = tuple(header.get(c) for c in ('F31', 'U31', 'F25', 'O25'))
                check(place in W9C['places'] if header['K23'] == '02' else place == (None, None, None, None) and 'O55' not in header and 'O56' not in header, 'WORKBOOK_CASE_ROWS')
                check('C27' not in header and all(re.fullmatch(r'(0|[1-9][0-9]{0,14})', header[c]) for c in ('O55', 'O56') if c in header), 'WORKBOOK_CASE_ROWS')
                for row in case['rows'][key]:
                    check(type(row) is dict and W9C['required'] <= set(row) <= W9C['required'] | W9C['optional'] and all(type(v) is str and len(v) <= 64 for v in row.values()), 'WORKBOOK_CASE_ROWS')
                    check('giả lập' in row['D'] and ('O' not in row or 'giả lập' in row['O']) and ('P' not in row or re.fullmatch(r'DA-GL-[0-9]{2}', row['P'])), 'WORKBOOK_CASE_PRIVACY')
                    check(row['F'] == '9999999997' if header['K23'] == '01' else row['F'] in ('9999999997001', '9999999997002'), 'WORKBOOK_CASE_PRIVACY')
                    check(row['L'] in W9C['dieuKien'] and row['Q'] in W9C['linhVuc'] and row.get('AK', '50') in W9C['tyLeGiam'], 'WORKBOOK_CASE_ROWS')
                    check(all(re.fullmatch(r'20(2[0-6])', row[c]) for c in ('U', 'W') if c in row) and all(re.fullmatch(r'(0|[1-9][0-9]{0,2})', row[c]) for c in ('T', 'V') if c in row), 'WORKBOOK_CASE_ROWS')
                    check(all(re.fullmatch(r'(0|[1-9][0-9]{0,14})', row[c]) for c in ('X', 'Y', 'Z', 'AA', 'AE') if c in row) and ('AF' not in row or re.fullmatch(r'(0|[1-9]|1[0-9]|20)(\.[0-9]{1,2})?', row['AF'])), 'WORKBOOK_CASE_ROWS')
        elif w9b:
            # The 03-8 rows: only its input columns, bounded, synthetic MST / mã địa điểm, reviewed places; one head-office row at most.
            check(case['selected'] == ['03-1A', '03-8'] and set(case['rows']) == {'03-8'} and type(case['rows']['03-8']) is list and 0 < len(case['rows']['03-8']) <= 4, 'WORKBOOK_CASE_ROWS')
            check(sum(1 for row in case['rows']['03-8'] if row.get('E') == '01') <= 1, 'WORKBOOK_CASE_ROWS')
            for row in case['rows']['03-8']:
                check(type(row) is dict and W9B['required'] <= set(row) <= W9B['required'] | W9B['optional'] and all(type(v) is str and len(v) <= 64 for v in row.values()), 'WORKBOOK_CASE_ROWS')
                check(row['E'] in ('01', '02', '03') and 'giả lập' in row['F'], 'WORKBOOK_CASE_PRIVACY')
                check(row['P'] == '9999999997' if row['E'] == '01' else row['P'] in ('9999999997001', '9999999997002') or re.fullmatch(r'[0-9]{5}', row['P']), 'WORKBOOK_CASE_PRIVACY')
                # The head-office row has no CQT (locked with the fixed profile); every other row has one.
                check(W9B['places'].get(row['R']) == row['T'] and re.fullmatch(r'[0-9]{5}', row['V']) and ('AA' not in row if row['E'] == '01' else re.fullmatch(r'[0-9]{5}', row.get('AA', ''))), 'WORKBOOK_CASE_ROWS')
                check(all(re.fullmatch(r'(0|[1-9][0-9]{0,14})', row[c]) for c in ('AF', 'AM', 'AN', 'AO') if c in row) and ('AI' not in row or re.fullmatch(r'(0|[1-9][0-9]?|100)(\.[0-9]{1,2})?', row['AI'])), 'WORKBOOK_CASE_ROWS')
        if w9:
            # The 03-4 rows: only its input columns, bounded and synthetic.
            check(case['selected'] == ['03-1A', '03-4'] and set(case['rows']) == {'03-4'} and type(case['rows']['03-4']) is list and 0 < len(case['rows']['03-4']) <= 8, 'WORKBOOK_CASE_ROWS')
            for row in case['rows']['03-4']:
                check(type(row) is dict and set(row) == W9['rowColumns'], 'WORKBOOK_CASE_ROWS')
                check(all(type(v) is str and len(v) <= 64 for v in row.values()) and 'giả lập' in row['E'] and 'giả lập' in row['O'] and re.fullmatch(r'[A-Z]{2}', row['Q']), 'WORKBOOK_CASE_PRIVACY')
                check(all(re.fullmatch(r'(0|[1-9][0-9]{0,15})', row[c]) for c in ('R', 'U', 'AL')) and re.fullmatch(r'(0|[1-9][0-9]?|100)(\.[0-9]{1,2})?', row['AE']), 'WORKBOOK_CASE_ROWS')
        # Original CheckChonPlBctc / BctcB01aTt133Nckt232.Validate_0 (0485): TT133 needs BCKQHĐKD and BCĐTK.
        if case['menuId'] == 'A2': check({'01-1', '01-4'} <= set(case['selected']), 'WORKBOOK_CASE_0485')
        # CheckChonPlBctc (0475, 0395) and cmdExport_Click (0478) for U9: KQHĐKD and exactly one LCTT.
        if case['menuId'] == 'U9': check('01_1' in case['selected'] and len({'01_2', '01_3'} & set(case['selected'])) == 1, 'WORKBOOK_CASE_0478')
        # A5 is in CheckChonPlBctc's "A2,A5" branch (0395, 0485); A6 in its own (0395, 0486, 0478): BCKQHĐKD and exactly one LCTT.
        if case['menuId'] == 'A5': check({'01-1', '01-4'} <= set(case['selected']) and len({'01-2', '01-3'} & set(case['selected'])) <= 1, 'WORKBOOK_CASE_0485')
        if case['menuId'] == 'A6': check('01-1' in case['selected'] and len({'01-2', '01-3'} & set(case['selected'])) == 1, 'WORKBOOK_CASE_0486')
        check(type(case['overrides']) is dict)
        if klt:
            check(case['goingConcern'] == 'KL', 'WORKBOOK_CASE_BRANCH')
            check(all(int(re.fullmatch(r'[A-Z]{1,3}([1-9][0-9]{0,4})', cell)[1]) in TT99_KLT['rows'] for cell in case['overrides'].get('01', {})), 'WORKBOOK_CASE_BRANCH')
            check(all(case['expected'].get(path) == value for path, value in TT99_KLT['flags'].items()), 'WORKBOOK_CASE_BRANCH')
        for sheet, cells in case['overrides'].items():
            check(re.fullmatch(r'[0-9A-Z-]{1,16}', sheet) or (tt99 and sheet in ('01', *TT99_SHEETS)), 'WORKBOOK_CASE_SHEET')
            check(type(cells) is dict and 0 < len(cells) <= 64)
            for cell, value in cells.items():
                check(re.fullmatch(r'[A-Z]{1,3}[1-9][0-9]{0,4}', cell) and type(value) is str and len(value) <= 64)
                # Money inputs are exact integers; text inputs must be marked synthetic; the N8 industry
                # (Header ct04, control 91) is a reviewed DM_NganhCoDoanhThuCao code only.
                if (case['menuId'], sheet, cell) == ('N8', '03', 'C66'): check((rates or y2026) and (case['menuId'], sheet, cell, value) in RATE_CODES, 'WORKBOOK_CASE_RATE')
                check(re.fullmatch(r'(0|[1-9][0-9]{0,15})', value) or ((tt99 or tt133) and re.fullmatch(r'-[1-9][0-9]{0,15}', value)) or 'giả lập' in value or (case['menuId'], sheet, cell, value) in INDUSTRY_CODES | RATE_CODES, 'WORKBOOK_CASE_PRIVACY')
        check(type(case['expected']) is dict and 0 < len(case['expected']) <= 32)
        for path, value in case['expected'].items():
            check(re.fullmatch(r'HSoThueDTu/HSoKhaiThue/(CTieuTKhaiChinh|PLuc)(/[A-Za-z0-9_]{1,64}){1,4}', path) and type(value) is str and len(value) <= 64)
        if rates:
            # Every 5.8.2 case chooses a reviewed rate and expects exactly its code and catalogue name.
            code = case['overrides'].get('03', {}).get('C66')
            check(case['menuId'] == 'N8' and code in RATE_NAMES, 'WORKBOOK_CASE_RATE')
            check(case['expected'].get(RATE_PATH + 'thueSuat') == code and case['expected'].get(RATE_PATH + 'tenThueSuat') == RATE_NAMES[code], 'WORKBOOK_CASE_RATE')
    if tt99: check({c['menuId'] for c in cases} == {'U9'} and {s for c in cases for s in c['selected']} == set(TT99_SHEETS) and (not klt or tuple(c['caseId'] for c in cases) == TT99_KLT['caseIds']), 'WORKBOOK_CASE_COVERAGE')
    elif tt133: check(tuple(c['caseId'] for c in cases) == TT133['caseIds'] and {c['menuId'] for c in cases} == set(UNITS_TT133), 'WORKBOOK_CASE_COVERAGE')
    elif w9: check(tuple(c['caseId'] for c in cases) == W9['caseIds'], 'WORKBOOK_CASE_COVERAGE')
    elif w9c: check(tuple(c['caseId'] for c in cases) == W9C['caseIds'], 'WORKBOOK_CASE_COVERAGE')
    elif w12b: check(tuple(c['caseId'] for c in cases) == W12B['caseIds'], 'WORKBOOK_CASE_COVERAGE')
    elif w12: check(tuple(c['caseId'] for c in cases) == W12['caseIds'], 'WORKBOOK_CASE_COVERAGE')
    elif w9b: check(tuple(c['caseId'] for c in cases) == W9B['caseIds'], 'WORKBOOK_CASE_COVERAGE')
    elif y2026:
        check(tuple(c['caseId'] for c in cases) == Y2026['caseIds'] and {c['menuId'] for c in cases} == set(UNITS), 'WORKBOOK_CASE_COVERAGE')
        for case in cases:
            # A C7 rate case expects exactly its code and catalogue name, as in the 5.8.2 plan.
            code = case['overrides'].get('03', {}).get('C66')
            if code is not None: check(case['expected'].get(RATE_PATH + 'thueSuat') == code and case['expected'].get(RATE_PATH + 'tenThueSuat') == RATE_NAMES[code], 'WORKBOOK_CASE_RATE')
    elif rates: check({c['overrides']['03']['C66'] for c in cases} == set(RATE_NAMES), 'WORKBOOK_CASE_COVERAGE')
    else: check(sum(1 for c in cases if c['menuId'] == 'N8') >= 2 and {c['menuId'] for c in cases} == set(UNITS), 'WORKBOOK_CASE_COVERAGE')
    return plan

PLAN = validate(PLAN_FILE.read_bytes())
PLAN_582 = validate(PLAN_582_FILE.read_bytes(), '5.8.2')
PLAN_Y2026 = validate(PLAN_Y2026_FILE.read_bytes(), '5.8.5', 'y2026')
PLAN_TT99 = validate(PLAN_TT99_FILE.read_bytes(), '5.8.5', 'tt99')
PLAN_TT99_KLT = validate(PLAN_TT99_KLT_FILE.read_bytes(), '5.8.5', 'tt99klt')
PLAN_TT133 = validate(PLAN_TT133_FILE.read_bytes(), '5.8.5', 'tt133')
PLAN_W9 = validate(PLAN_W9_FILE.read_bytes(), '5.8.5', 'w9')
PLAN_W9B = validate(PLAN_W9B_FILE.read_bytes(), '5.8.5', 'w9b')
PLAN_W9C = validate(PLAN_W9C_FILE.read_bytes(), '5.8.5', 'w9c')
PLAN_W12 = validate(PLAN_W12_FILE.read_bytes(), '5.8.5', 'w12')
PLAN_W12B = validate(PLAN_W12B_FILE.read_bytes(), '5.8.5', 'w12b')
