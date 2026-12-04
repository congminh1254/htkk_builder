"""Offline synthetic fixtures for declaration-family cases (never native evidence).

The XML is assembled in memory from the reviewed contract in htkk_declaration_web_cases.py
(identity, period, oracle leaves, annex elements, leaf count). It is not a captured product
or original export; it only exercises the allowlist, transport and staging boundaries.
"""
import hashlib, importlib.util, pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).parent


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    value = importlib.util.module_from_spec(spec); spec.loader.exec_module(value); return value


d = _load('declaration_fixture_contract', 'htkk_declaration_web_cases.py')
registry = _load('declaration_fixture_registry', 'htkk_native_cases.py')
NS = d.NS
PRODUCER = b'// Fixed synthetic declaration test producer, never executed.\n'


def _add(parent, name, text=None, attrib=None):
    node = ET.SubElement(parent, '{%s}%s' % (NS, name), attrib or {})
    if text is not None:
        node.text = text
    return node


def _path(root, path):
    node = root
    for name in path.split('/')[1:]:
        found = node.find('{%s}%s' % (NS, name))
        node = found if found is not None else _add(node, name)
    return node


def _tree(case_id, native=False, created=None):
    spec = d.case(case_id)
    ET.register_namespace('', NS); ET.register_namespace('xsi', d.XSI)
    root = ET.Element('{%s}HSoThueDTu' % NS)
    hs = _add(root, 'HSoKhaiThue', attrib={'id': 'ID_1'})
    common = _add(hs, 'TTinChung')
    service = _add(common, 'TTinDVu')
    values = (*d.NATIVE_SERVICE, 'A' * 32) if native else spec['webService']
    for name, value in zip(d.SERVICE_NAMES, values):
        _add(service, name, value)
    tt = _add(common, 'TTinTKhaiThue')
    if spec['family'] == 'dkthue':  # B2/M6 TKhaiDkyThue: flat header, no KyKKhaiThue or ngayLapTKhai; the reviewed rows of the oracle
        m6 = spec['menuId'] == 'M6'
        for name, value in (('maTKhai', spec['maTKhai']), ('tenTKhai', d.DK20_NAME if m6 else d.DK05_NAME), ('moTaBMau', d.DK20_TEMPLATE if m6 else d.DK05_TEMPLATE), ('pbanTKhaiXML', spec['xmlVersion']),
                            ('mst', d.MST), ('tenNNT', d.NAME), ('maCQTQuanLy', '10129'), ('tenCQTQuanLy', 'Thuế cơ sở 16 Thành phố Hà Nội'),
                            ('ngayKy', spec['ngayKy']), ('nguoiKy', d.SIGNER)):
            _add(tt, name, value)
        main = _add(hs, 'CTieuTKhaiChinh')
        dang_ky, thay_doi, rows = d.DKTHUE_ROWS[case_id]
        table, hidden = d.DKTHUE_TABLES[case_id]
        _add(main, 'dangKyThue', dang_ky); _add(main, 'thayDoiTTin', thay_doi)
        for row in rows:
            node = _add(main, table)
            for path, value in row.items():
                _path(node, 'x/' + path).text = value
        if hidden:  # M6 mục II: the one empty DSachNPTChuaCoMST row the web writes
            _add(_add(main, hidden), 'recordID', '1')  # STT 1 (ProcessXMLNode numbers the iColumnSTT column)
        count = len(d.leaves(root))
        filler = _add(main, 'Filler')  # as in the other families: pad leaves inside CTieuTKhaiChinh (section bit 8)
        for index in range(spec['leafCount'] - count):
            _add(filler, 'pad%d' % index, '0')
        return root
    tk = _add(tt, 'TKhaiThue')
    for name, value in (('maTKhai', spec['maTKhai']), ('pbanTKhaiXML', spec['xmlVersion']), ('loaiTKhai', 'C'), ('soLan', '0')):
        _add(tk, name, value)
    period = _add(tk, 'KyKKhaiThue')
    for name, value in (('kieuKy', spec['kieuKy']), ('kyKKhai', spec['kyKKhai']), ('kyKKhaiTuNgay', spec['tuNgay']), ('kyKKhaiDenNgay', spec['denNgay'])):
        _add(period, name, value)
    # A KieuKy 12 case with its own từ tháng / đến tháng (d.QTT05_MONTHS) carries both month leaves.
    for name, value in zip(('kyKKhaiTuThang', 'kyKKhaiDenThang'), d.QTT05_MONTHS.get(case_id, ())):
        _add(period, name, value)
    _add(tk, 'ngayLapTKhai', created or spec['createdDate']); _add(tk, 'nguoiKy', d.SIGNER); _add(tk, 'ngayKy', spec['ngayKy'])
    nnt = _add(tt, 'NNT'); _add(nnt, 'mst', d.MST); _add(nnt, 'tenNNT', d.NAME)
    main = _add(hs, 'CTieuTKhaiChinh')
    family = spec['family']
    if family == 'tdktt':  # M1 01/DK-TĐKTT: the eight reviewed leaves in template order (the shared Filler pads the rest)
        for name in d.TDKTT_ORDER:
            _add(main, name, d.TDKTT_ROWS[case_id][name])
    elif family == 'workbook':
        for path, value in d._workbook_expected[case_id].items():
            _path(root, path).text = value
    elif family == 'descriptor':
        values, rows = d._descriptor_expected[case_id]
        # 01/NTNN table totals are written under their own parent below (mục II under ThueNCCNN_CNKCT).
        owned = {leaf for _, _, _, totals in (d.ntnn_tables(case_id) if case_id in d.NTNN_ROWS else ()) for leaf in totals}
        qt = case_id in d.NTNN04 or case_id in d.NTNN02
        if qt:  # 04/NTNN, 02/NTNN TT89: every oracle row leaf (Group/leaf) under CTieuTKhaiChinh
            owned = set(values)
            for path, value in d.ntnn_qt_expected(case_id)[0].items():
                _path(main, 'CTieuTKhaiChinh/' + path).text = value
        if case_id in d.GTGT04_ROWS:  # 04/GTGT: the oracle leaves under KhaiThueTPPTTTDT, Mục B locked (one row, zeros)
            owned = set(values)
            for flag in (('hdKhaiRieng', 'batDongSan', 'taiSanKhac') if d.gtgt04_tt89(case_id) else ('khaiRiengThuHo',)):
                _add(_path(main, 'CTieuTKhaiChinh/Header'), flag, '0')
            for path, value in d.gtgt04_expected(case_id)[0].items():
                _path(main, 'CTieuTKhaiChinh/KhaiThueTPPTTTDT/' + path).text = value
            row = _add(_path(main, 'CTieuTKhaiChinh/KhaiRiengDoiVoiKhoanThuHo'), 'KhoanThuHoCTGTGT', attrib={'id': 'ID_1'})
            for leaf, value in (('khoanThuHoChiuThueGTGT', ''), ('ct33', '0'), ('ct34', '0'), ('ct35', '0')):
                _add(row, leaf, value)
        if case_id in d.GTGT01_TT89_INPUTS:  # 01/GTGT TT89: every tax leaf of the independent oracle (design leaves included)
            owned = set(values)
            for name, value in d.gtgt01_tt89_expected(case_id).items():
                _add(main, name, value)
        if case_id in d.GTGT01_TT89_OTHER_PROVINCE:  # 01/GTGT TT89 hoạt động khác tỉnh: the Header leaves of the oracle
            for path, value in d.gtgt01_tt89_header_expected(case_id).items():
                _path(main, 'CTieuTKhaiChinh/Header/' + path).text = value
        for name, value in values.items():
            if name not in owned:
                if '/' in name:  # 'Group/leaf' (01/TTS CaNhanKeKhai/ctNN)
                    _path(main, 'CTieuTKhaiChinh/' + name).text = value
                else:
                    _add(main, name, value)
        if case_id in d.NTNN_ROWS:  # 01/NTNN tables of the reviewed design (row id attribute as in the template)
            for row_path, parent_path, rows, totals in d.ntnn_tables(case_id):
                parent = _path(root, 'HSoThueDTu/' + parent_path)
                table = _path(root, 'HSoThueDTu/' + row_path.rsplit('/', 1)[0])
                name = row_path.rsplit('/', 1)[1]
                for index, row in enumerate(rows):
                    node = _add(table, name, attrib={('ID' if name == 'ThueNTNN' else 'id'): 'ID_%d' % (index + 1)})
                    for leaf, value in row.items():
                        _add(node, leaf, value)
                for leaf, value in totals.items():
                    _add(parent, leaf, value)
        pluc = _add(hs, 'PLuc')
        for annex in spec['annexElements']:
            node = _add(pluc, annex)
            if qt:  # annex rows and totals of the oracle (02-1/NTNN, 02-2/NTNN)
                for element, table_name, row_name, leaves, rows_, totals in d.ntnn_qt_expected(case_id)[1]:
                    if element != annex:
                        continue
                    table = _add(node, table_name)
                    for index, values_ in enumerate(rows_):
                        row = _add(table, row_name, attrib={'id': 'ID_%d' % (index + 1)})
                        for leaf, value in zip(leaves, values_):
                            _add(row, leaf, value)
                    for leaf, value in totals.items():
                        _add(node, leaf, value)
                continue
            if case_id in d.GTGT01_TT89_NQ204:  # 01/GTGT TT89 PL 204/2025/QH15 (PL_NQ142_GTGT): both tables and [09] of the oracle
                p_rows, p_tot, s_rows, s_tot, ct9 = d.gtgt01_tt89_nq204_expected(case_id)
                for table_name, rows_, totals in (('HH_DV_MuaVaoTrongKy', p_rows, p_tot), ('HH_DV_BanRaTrongKy', s_rows, s_tot)):
                    table = _add(node, table_name)
                    for index, row in enumerate(rows_):
                        row_ = _add(table, 'BangKeTenHHDV', attrib={'ID': 'ID_%d' % (index + 1)})
                        for leaf, value in row.items():
                            _add(row_, leaf, value)
                    for leaf, value in totals.items():
                        _add(table, leaf, value)
                _add(_add(node, 'ChenhLech'), 'ct9', ct9)
                continue
            if case_id in d.GTGT01_TT89_PL012:  # 01/GTGT TT89 PL 01-2/GTGT: plants with their rows, then [13], [14] of the oracle
                groups, ct13, ct14 = d.gtgt01_tt89_pl012_expected(case_id)
                for g, (leaves, rows_) in enumerate(groups, 1):
                    group = _add(node, 'TenNhaMay', attrib={'id': 'ID_%d' % g})
                    for leaf in ('sTT', 'ten_nhaMay', 'ma_nhaMay'):
                        _add(group, leaf, leaves[leaf])
                    for k, row in enumerate(rows_, 1):
                        row_ = _add(group, 'DiaBanPhanBo', attrib={'id': 'ID_%d' % k})
                        for leaf, value in row.items():
                            _add(row_, leaf, value)
                    for leaf in ('ct10_a', 'ct11_a', 'ct12_a'):
                        _add(group, leaf, leaves[leaf])
                _add(node, 'ct13', ct13); _add(node, 'ct14', ct14)
                continue
            if annex == 'Pluc_01_7_GTGT':  # 01/GTGT TT89 PL 01-7/GTGT: [08a], [08b], trụ sở chính, chi nhánh rows, [16]-[18] of the oracle
                head, first, rows_, totals = d.gtgt01_tt89_pl017_expected(case_id)
                for leaf, value in head.items():
                    _add(node, leaf, value)
                unit = _add(node, 'TruSoChinh')
                for leaf, value in first.items():
                    _add(unit, leaf, value)
                table = _add(node, 'ChiNhanh')
                for index, row in enumerate(rows_):
                    row_ = _add(table, 'ChiTietChiNhanh', attrib={'id': 'ID_%d' % (index + 1)})
                    for leaf, value in row.items():
                        _add(row_, leaf, value)
                for leaf, value in totals.items():
                    _add(node, leaf, value)
                continue
            if case_id in d.GTGT01_TT89_PL018:  # 01/GTGT TT89 PL 01-8/GTGT (5%): every oracle leaf, rows with their id attribute
                for path, value in d.gtgt01_tt89_pl018_expected(case_id):
                    parent = node
                    for part in path.split('/')[:-1]:
                        name, _, index = part.partition('[')
                        attrib = {'id': 'ID_' + index[:-1]} if index else {}
                        found = [child for child in parent.findall('{%s}%s' % (NS, name)) if child.attrib == attrib]
                        parent = found[0] if found else _add(parent, name, attrib=attrib)
                    _add(parent, path.split('/')[-1], value)
                # The template's file row, as HTKK leaves it (id "String", empty stt and linkFile).
                files = _add(_path(node, 'x/TTXacDinhHoan'), 'DsFileDk'); row = _add(files, 'CTietDsFileDk', attrib={'id': 'String'})
                _add(row, 'stt', ''); _add(row, 'linkFile', '')
                continue
            if case_id in d.GTGT01_TT89_PL016:  # 01/GTGT TT89 PL 01-6/GTGT (Pluc_01_6_GTGT_CSSX / _DVVT): head, both tables, totals of the oracle
                _, head, rows_, provinces, totals = d.gtgt01_tt89_pl016_expected(case_id)
                for leaf, value in head.items():
                    _add(node, leaf, value)
                for table_name, list_ in (('NoiDungBangPhanBo', rows_), ('cong_ct18', provinces)):
                    for index, row in enumerate(list_):
                        row_ = _add(node, table_name, attrib={'id': 'ID_%d' % (index + 1)})
                        for leaf, value in row.items():
                            _add(row_, leaf, value)
                for group, names in (('CongCacTinh', ('ct19', 'ct23')), ('SoThuePhaiNop', ('ct20', 'ct24'))):
                    group_ = _add(node, group)
                    for leaf in names:
                        _add(group_, leaf, totals[leaf])
                continue
            if case_id in d.GTGT04_ROWS:  # PL 01-3 (PL_NQ142_GTGT): sale rows and totals of the oracle, no purchase rows
                _, sale_rows, totals = d.gtgt04_expected(case_id)
                _add(_add(node, 'HH_DV_MuaVaoTrongKy'), 'tongCongThueGTGTHHDV', '0')
                sale = _add(node, 'HH_DV_BanRaTrongKy')
                for index, row in enumerate(sale_rows):
                    row_ = _add(sale, 'BangKeTenHHDV', attrib={'ID': 'ID_%d' % (index + 1)})
                    for leaf, value in row.items():
                        _add(row_, leaf, value)
                for leaf, value in totals.items():
                    _add(sale, leaf, value)
                _add(_add(node, 'ChenhLech'), 'ct9', totals['tongCongThueGTGTDuocGiam'])
                continue
            if case_id in d.TCKT_ROWS:  # 01/TCKT bảng kê rows and totals (3.1.0: and PL 01-3) of the independent oracle
                element, table_name, rows_, totals = d.tckt_reduction_expected(case_id) if annex == 'PLuc_giamthue_NQ43' else d.tckt_expected(case_id)
                for index, row in enumerate(rows_):
                    row_ = _add(node, table_name, attrib={'id': 'ID_%d' % (index + 1)})
                    for leaf, value in row.items():
                        _add(row_, leaf, value)
                for leaf, value in totals.items():
                    _add(node, leaf, value)
                continue
            if case_id in d.TTS_ROWS:  # 01/TTS contract rows of the independent oracle (01-2 numbers the leaves later)
                names = d.TTS_02_LEAVES if annex == 'PLuc_02_BK_TTS' else {}
                for index, row in enumerate(d.tts_expected(case_id)[0]):
                    node_ = _add(node, 'CTietBKeHDongTTS', attrib={'id': 'ID_%d' % (index + 1)})
                    for leaf, value in row.items():
                        _add(node_, names.get(leaf, leaf), value)
                continue
            for key, count in rows.items():
                parts = key.split('/')
                if parts[0] == annex:
                    # 'Annex/row' rows directly under the annex; 'Annex/group/row' (05-1/PBT) rows under one group element.
                    parent = node if len(parts) == 2 else (node.find('{%s}%s' % (NS, parts[1])) if node.find('{%s}%s' % (NS, parts[1])) is not None else _add(node, parts[1]))
                    for index in range(count):
                        _add(_add(parent, parts[-1], attrib={'id': 'ID_%d' % (index + 1)}), 'ct08', '0')
    else:
        exp = d.hkd_design.expected(case_id)
        _add(main, 'mst_cu', d.MST)
        for i in range(len(exp['ct14_soThue'])):
            r = _add(main, 'CTietDoanhThu')
            _add(r, 'ct10', exp['ct10'][i]); _add(r, 'ct14_soThue', exp['ct14_soThue'][i]); _add(r, 'ct17_soThue', exp['ct17_soThue'][i])
        _add(main, 'soThueGTGT_ct14', exp['soThueGTGT_ct14'][0]); _add(main, 'soThueTNCN_ct17', exp['soThueTNCN_ct17'][0])
        for i in range(len(exp['ct40'])):
            row = _add(main, 'ChiTietThongTinNopTHue')
            for name in ('ct38_ma', 'ct40', 'ct42_ma', 'ct46'):
                _add(row, name, exp[name][i])
        _add(main, 'tongTienCT47', exp['tongTienCT47'][0])
        pl03 = d.hkd_design.CASES[case_id].get('pl03')
        if pl03:  # 3.1.0 PL 03 (NQ 43/2026/QH16): mục A then mục B rows, totals of the Decimal oracle
            pl = _add(_add(hs, 'PLuc'), 'PLuc_03_PhaiNop_NQ43'); i = 0
            for table, listed in (('CTiethoKD_tuKeKhai', pl03['self']), ('CTiethoKD_keKhaiThay', pl03['agent'])):
                for _ in listed:
                    r = _add(pl, table)
                    for name in ('ma_nhomNNKD', 'soThueTNCN_duocGiam', 'soThueTNCN_phaiNop'):
                        _add(r, name, exp[name][i])
                    i += 1
            total = _add(pl, 'TongCong'); _add(total, 'tongSoThueTNCN_phaiNop', exp['tongSoThueTNCN_phaiNop'][0]); _add(total, 'tongsoThueTNCN_duocGiam', exp['tongsoThueTNCN_duocGiam'][0])
        elif 'soThueTNCN_phaiNop' in exp:  # 3.1.0 PL 01 (NQ 43/2026/QH16) rows and totals of the Decimal oracle
            pl = _add(_add(hs, 'PLuc'), 'PLuc_01_GiamTNCN_NQ43')
            for i in range(len(exp['soThueTNCN_phaiNop'])):
                r = _add(pl, 'CTietGiamTNCN')
                for name in ('ma_hoatDongSXKD', 'ma_nhomNNKD', 'soThueTNCN_phaiNop', 'soThueTNCN_duocGiam'):
                    _add(r, name, exp[name][i])
            total = _add(pl, 'TongCong'); _add(total, 'tongSoThueTNCN_phaiNop', exp['tongSoThueTNCN_phaiNop'][0]); _add(total, 'tongsoThueTNCN_duocGiam', exp['tongsoThueTNCN_duocGiam'][0])
    if family == 'workbook':
        pluc = hs.find('{%s}PLuc' % NS)
        if pluc is not None:  # keep PLuc after the main body, in reviewed annex order
            hs.remove(pluc); hs.append(pluc)
            # Annexes without an oracle leaf (e.g. LCTTGT of the TT200 case) still appear in order.
            present = {child.tag: child for child in pluc}
            for child in list(pluc):
                pluc.remove(child)
            for annex in spec['annexElements']:
                tag = '{%s}%s' % (NS, annex)
                node = present.get(tag)
                if node is None:
                    node = ET.Element(tag); _add(node, 'ct01', '0')
                pluc.append(node)
    count = len(d.leaves(root))
    filler = _add(main, 'Filler')
    for index in range(spec['leafCount'] - count):
        _add(filler, 'pad%d' % index, '0')
    return root


def declaration_fixture(case_id, native=False, created=None):
    root = _tree(case_id, native, created)
    text = ET.tostring(root, encoding='unicode')
    prefix = '<?xml version="1.0" encoding="UTF-8"?>\n'
    if not native and d.case(case_id)['family'] != 'descriptor':
        prefix = d.PREAMBLE
    return (prefix + text).encode('utf-8')


def declaration_manifest(body, case_id, producer_sha=None, source='a' * 40):
    spec = d.case(case_id); c = registry.CASES[case_id]
    return {'format': c['format'], 'sourceRepository': 'htkk-net/htkk_web', 'sourceCommit': source, 'sourceVersion': '0.9.2', 'caseId': case_id,
            'menuId': spec['menuId'], 'engine': spec.get('manifestEngine', spec['family']), 'xmlVersion': spec['xmlVersion'], 'schemaId': spec['schemaId'], 'annexes': c['unit']['annexes'],
            'inputsSynthetic': True, 'exporter': 'lib/htkk-declaration-engines.ts', 'producer': 'scripts/generate-htkk-declaration-reference.mjs',
            'producerSha256': producer_sha or hashlib.sha256(PRODUCER).hexdigest(), 'xmlSha256': hashlib.sha256(body).hexdigest(), 'bytes': len(body),
            'leafCount': spec['leafCount'], 'nativeQualified': False, 'filingEnabled': False,
            **({'htkkVersion': registry.htkk_version(case_id)} if case_id in d.MANIFEST_HTKK_VERSION_CASES else {})}
