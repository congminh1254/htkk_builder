"""Offline contracts for native-case mode web-xml-import-tick-reexport of the declaration driver.

U5 01/CNKD TT50 3.1.0 (HTKK 5.8.2 only): the XML carries no chonGiamThue (AJ) / ct17_soThueGiam (CD), so after
the original "Nhap tu XML" the NQ 43 reduction is lost (runs 43127371885, 43130173107: cell mask 40 = AE291/AE293).
The case keeps the original import and then performs fixed original actions: edits of L291/L292 through the original
editor (CellChange_0 -> SetCacDongCon fills the child-row keys) and SPACE on AJ291/AJ292 (ButtonClick_0 ->
daySangPLGiamThue rebuilds PL 01 and CD). Passing these tests is never native evidence.
"""
import copy, importlib.util, json, pathlib, re, shutil, subprocess, tempfile, unittest
from decimal import Decimal

ROOT = pathlib.Path(__file__).parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file); value = importlib.util.module_from_spec(spec); spec.loader.exec_module(value); return value


registry = load('tick_registry_test', 'htkk_native_cases.py')
hkd = load('tick_hkd_design_test', 'htkk_hkd_web_cases.py')
generator = load('tick_baseline_generator_test', 'generate-htkk-oracle-baselines.py')
automation = json.loads((ROOT / 'htkk-native-automation-registry.json').read_text())
BASELINES = json.loads((ROOT / 'htkk-oracle-baselines.json').read_text(encoding='utf-8'))
PLANS = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
ENTRY = (ROOT / 'HtkkDeclarationOriginalEntry.cs').read_text(encoding='utf-8')
IMPORT = (ROOT / 'HtkkDeclarationWebImport.cs').read_text(encoding='utf-8')
PROBE = (ROOT / 'probe-htkk-windows.ps1').read_text(encoding='utf-8')
TICK = ENTRY[ENTRY.index(' // ==== Native-case mode web-xml-import-tick-reexport'):]
CODE = re.sub(r'//[^\n]*', '', TICK)
CASE = '01CNKD-TT50-310-pl01-three-groups-Q3-2026'
# U5 3.1.0 with PL 03 (Mẫu 03): the same mode with edits only (capNhatToKhai writes the thuế bù CF; nothing is ticked).
PL03 = '01CNKD-TT50-310-pl03-two-groups-Q3-2026'
MODE = 'declaration-web-import-inspect'
# The kê khai bổ sung mode of the same driver (HtkkDeclarationKhbs.cs) reports every declaration field too.
KHBS_MODE = 'declaration-amendment-khbs-inspect'
# Z3 04/GTGT TT89 PL 01-1 (HTKK 5.8.2 only): the import clears the thuế suất (FinishImportXML, run 43772871198); combo edits.
Z3 = '04GTGT-TT89-reduction-annex-M10-2026'
Z3_EDITS = ['combo|01_2|E30|1|I30|1', 'combo|01_2|E31|5|I31|5', 'combo|01_2|E32|3|I32|3', 'combo|01_2|E33|2|I33|2', 'combo|01_2|E34|1|I34|1']
FIRST_ROW = 291  # 01_CNKD_HKD_TT50_310.xml table_1 DataLocationTemplateRowStart


def tick_block(case_id=CASE):
    start = PLANS.index(' internal static HtkkDeclarationTickPlan ImportTick(string caseId){')
    body = PLANS[start:PLANS.index('\n }\n', start)]
    if case_id == PL03:
        head = '  if(caseId=="' + PL03 + '")return new HtkkDeclarationTickPlan('
        return body[body.index(head):body.index('  if(caseId!="' + CASE + '")return null;')]
    return body[body.index('  if(caseId!="' + CASE + '")return null;'):]


def string_array(block, ordinal):
    arrays = re.findall(r'new string\[\]\{(.*?)\}', block, re.S)
    return re.findall(r'"((?:[^"\\]|\\.)*)"', arrays[ordinal])


def plan_block(case_id):
    return re.search(r'case "' + re.escape(case_id) + r'":return new HtkkDeclarationCasePlan\((.*?)\);\n', PLANS, re.S).group(1)


class Registration(unittest.TestCase):
    def test_u5_310_is_the_only_tick_case_non_gating_on_the_5_8_2_oracle(self):
        # U5 3.1.0 (ticks) and the 05-1/PBT cases of L7/Z8 (combo edits of Thuế tỉnh/CCT and CQT quản lý); the 01/TTS periods not in
        # whole months (number edits of the giá on the bảng kê sheet); W9b: 03/TNDN with 03-8/TNDN on the 5.8.5 oracle (combo edits of
        # Thuế tỉnh and the CQT, and of loại / xã on the head-office row).
        self.assertEqual(registry.DECLARATION_TICK_CASES, (CASE, PL03, '05KK-PBT-two-provinces-Q3-2026', '05KK-TT89-PBT-two-provinces-Q4-2026', '01TTS-partial-months-Y2025', '01TTS-organization-partial-month-M10-2026', '01TTS-organization-partial-months-Q4-2026', Z3, '03TNDN-annex038-two-sites-Y2026', '03TNDN-annex038-head-office-Y2026', '03TNDN-annex038-rounding-Y2026', '03TNDN-annex033a-khac-tinh-Y2026', '03TNDN-annex033c-khac-tinh-Y2026', '03TNDN-annex033d-khac-tinh-Y2026', '03TNDN-annex033b-khac-tinh-Y2026'))
        # W9c: 03/TNDN with 03-3A/TNDN, only the khác tỉnh case (Thuế tỉnh of its block has no XML leaf); the cùng tỉnh one imports whole.
        self.assertEqual((registry.input_mode('03TNDN-annex033a-khac-tinh-Y2026'), registry.htkk_version('03TNDN-annex033a-khac-tinh-Y2026'), registry.CASES['03TNDN-annex033a-khac-tinh-Y2026']['adapterId']), (registry.IMPORT_TICK_MODE, '5.8.5', '03-tndn-2.9.4-annex033a-tick'))
        self.assertEqual((registry.input_mode('03TNDN-annex033a-cung-tinh-Y2026'), registry.CASES['03TNDN-annex033a-cung-tinh-Y2026']['adapterId']), (registry.IMPORT_MODE, '03-tndn-2.9.4-annex033a'))
        self.assertIs(registry.CASES['03TNDN-annex033a-khac-tinh-Y2026']['releaseGate'], False); self.assertIs(registry.CASES['03TNDN-annex033a-cung-tinh-Y2026']['releaseGate'], False)
        # W12: 03/TNDN with 03-3C or 03-3D/TNDN: only the khác tỉnh cases are completed in HTKK's grid (Thuế tỉnh has no XML leaf).
        # W12b: 03-3B/TNDN likewise (khác tỉnh in HTKK's grid, cùng tỉnh imported whole).
        for sheet, tick, whole in (('033b', '03TNDN-annex033b-khac-tinh-Y2026', '03TNDN-annex033b-cung-tinh-Y2026'), ('033c', '03TNDN-annex033c-khac-tinh-Y2026', '03TNDN-annex033c-lao-dong-nu-Y2026'), ('033d', '03TNDN-annex033d-khac-tinh-Y2026', '03TNDN-annex033d-chuyen-giao-khcn-Y2026')):
            self.assertEqual((registry.input_mode(tick), registry.htkk_version(tick), registry.CASES[tick]['adapterId']), (registry.IMPORT_TICK_MODE, '5.8.5', '03-tndn-2.9.4-annex%s-tick' % sheet))
            self.assertEqual((registry.input_mode(whole), registry.CASES[whole]['adapterId']), (registry.IMPORT_MODE, '03-tndn-2.9.4-annex%s' % sheet))
            self.assertIs(registry.CASES[tick]['releaseGate'], False); self.assertIs(registry.CASES[whole]['releaseGate'], False)
        for case in ('03TNDN-annex038-two-sites-Y2026', '03TNDN-annex038-head-office-Y2026', '03TNDN-annex038-rounding-Y2026'):
            self.assertEqual((registry.input_mode(case), registry.htkk_version(case), registry.CASES[case]['adapterId']), (registry.IMPORT_TICK_MODE, '5.8.5', '03-tndn-2.9.4-annex038'))
            self.assertIs(registry.CASES[case]['releaseGate'], False)
        self.assertEqual(registry.input_mode(PL03), registry.IMPORT_TICK_MODE); self.assertEqual(registry.htkk_version(PL03), '5.8.2')
        self.assertIs(registry.CASES[PL03]['releaseGate'], False); self.assertEqual(registry.CASES[PL03]['adapterId'], '01-cnkd-hkd-3.1.0-pl03')
        self.assertEqual(registry.input_mode(CASE), registry.IMPORT_TICK_MODE)
        self.assertEqual(registry.IMPORT_TICK_MODE, 'web-xml-import-tick-reexport')
        self.assertEqual(registry.driver(CASE), MODE)
        self.assertEqual(registry.htkk_version(CASE), '5.8.2')
        self.assertIs(registry.CASES[CASE]['releaseGate'], False)
        self.assertNotIn(CASE, registry.DECLARATION_ENTRY_CASES)
        formats = (ROOT / 'HtkkNativeCaseFormats.ps1').read_text()
        self.assertIn("$HtkkDeclarationTickCases=@('" + CASE + "','" + PL03 + "','05KK-PBT-two-provinces-Q3-2026','05KK-TT89-PBT-two-provinces-Q4-2026','01TTS-partial-months-Y2025','01TTS-organization-partial-month-M10-2026','01TTS-organization-partial-months-Q4-2026','" + Z3 + "','03TNDN-annex038-two-sites-Y2026','03TNDN-annex038-head-office-Y2026','03TNDN-annex038-rounding-Y2026','03TNDN-annex033a-khac-tinh-Y2026','03TNDN-annex033c-khac-tinh-Y2026','03TNDN-annex033d-khac-tinh-Y2026','03TNDN-annex033b-khac-tinh-Y2026')", formats)
        # Same adapter, producer case and branches as before: the web input does not change.
        self.assertEqual(registry.CASES[CASE]['adapterId'], '01-cnkd-hkd-3.1.0-pl01')
        self.assertEqual(registry.CASES[CASE]['producerCase'], 'cnkd01-310-pl01-three-groups-q3-2026')


class TickPlan(unittest.TestCase):
    def test_edits_ticks_and_clear_cells_follow_the_design_case(self):
        block = tick_block()
        self.assertIn('if(caseId!="' + CASE + '")return null;', block)
        edits, ticks, unticked, readbacks = (string_array(block, i) for i in range(4))
        rows = hkd.CASES[CASE]['locations'][0]['rows']
        self.assertEqual(len(hkd.CASES[CASE]['locations']), 1)
        # One real change of [11] on every reduced row (0, then the web value): CellChange_0 re-derives that row's AJ lock
        # (release run 43136692872: AJ293, never edited, was not an open checkbox after the import, code 3).
        reduced = [(FIRST_ROW + i, r) for i, r in enumerate(rows) if r.get('reduce')]
        self.assertEqual(edits, [e for row, r in reduced for e in ('number|L%d|0' % row, 'number|L%d|%s' % (row, r['ct11']))])
        for _, r in reduced:
            self.assertEqual(r['ct15'], r['ct11'])  # column L also copies L into U
        # Sheet order, each tick after its row's edits.
        self.assertEqual(ticks, ['AJ%d' % row for row, _ in reduced])
        self.assertEqual(unticked, ['AJ%d' % (FIRST_ROW + i) for i, r in enumerate(rows) if not r.get('reduce')])
        self.assertEqual(ticks, ['AJ291', 'AJ292'])
        # HTKK 5.8.2 daySangPLGiamThue does not advance past an unticked row (run 43138236726): every ticked row comes
        # before every clear row in the design case, or HTKK leaves CD = 0 on a ticked row.
        flags = [bool(r.get('reduce')) for r in rows]
        self.assertEqual(flags, sorted(flags, reverse=True))
        code = hkd.CASES[CASE]['locations'][0]['code']
        self.assertEqual(readbacks, ['BN%d|%s' % (FIRST_ROW + i, code) for i in range(3)] + ['CA%d|%s' % (FIRST_ROW + i, hkd.FAKE_MST) for i in range(3)])
        self.assertIn('HtkkOracleBaseline.TickMethodPins()', block)
        # Nothing is typed into a computed, key or reduction cell; only L is edited and only AJ is ticked.
        for edit in edits:
            self.assertRegex(edit.split('|')[1], r'\AL[0-9]+\Z')

    def test_sheet_checks_after_the_ticks_are_the_decimal_oracle(self):
        expected = hkd.expected(CASE)
        checks = {c.split('|')[0] + '|' + c.split('|')[1]: c.split('|')[2] for c in string_array(plan_block(CASE), 3)}
        rows = hkd.CASES[CASE]['locations'][0]['rows']
        for i, r in enumerate(rows):
            ce = (Decimal(r['ct15']) - Decimal(r['ct16'])) * Decimal(hkd.GROUPS[r['group']][1])
            cd = ce * hkd.PL01_RATE if r.get('reduce') else Decimal(0)
            self.assertEqual(checks['01|U%d' % (FIRST_ROW + i)], r['ct15'])
            self.assertEqual(checks['01|AE%d' % (FIRST_ROW + i)], expected['ct17_soThue'][i])
            self.assertEqual(checks['01|CD%d' % (FIRST_ROW + i)], hkd.display(cd))
        self.assertEqual(expected['soThueTNCN_phaiNop'], [checks['01-4|G20'], checks['01-4|G21']])
        self.assertEqual(expected['soThueTNCN_duocGiam'], [checks['01-4|H20'], checks['01-4|H21']])
        self.assertEqual(len(checks), 13)


class Pl03Plan(unittest.TestCase):
    def test_pl03_edits_only_and_sheet_checks_are_the_decimal_oracle(self):
        block = tick_block(PL03)
        edits, ticks, unticked, readbacks = string_array(block, 0), [], [], string_array(block, 1)
        self.assertIn('new string[0],new string[0]', block)
        rows = hkd.CASES[PL03]['locations'][0]['rows']
        self.assertEqual(edits, ['number|L%d|0' % FIRST_ROW, 'number|L%d|%s' % (FIRST_ROW, rows[0]['ct11'])])
        self.assertTrue(all(not r.get('reduce') for r in rows))
        code = hkd.CASES[PL03]['locations'][0]['code']
        self.assertEqual(readbacks, ['BN%d|%s' % (FIRST_ROW + i, code) for i in range(2)] + ['CA%d|%s' % (FIRST_ROW + i, hkd.FAKE_MST) for i in range(2)])
        self.assertIn('HtkkOracleBaseline.TickMethodPins()', block)
        # The plan may carry no tick, never no edit; a plan without ticks goes straight to the read-back.
        self.assertIn('if(edits.Length<1||edits.Length>5||ticks.Length>4||edits.Length+ticks.Length>8||', PLANS)
        self.assertIn('if(declarationTickPlan.Ticks.Length==0){declarationPhase="tick-inspect";declarationTickClock=Stopwatch.StartNew();}else declarationPhase="tick-ticks";', TICK)
        expected = hkd.expected(PL03)
        checks = {c.split('|')[0] + '|' + c.split('|')[1]: c.split('|')[2] for c in string_array(plan_block(PL03), 3)}
        for i, r in enumerate(rows):
            ce = (Decimal(r['ct15']) - Decimal(r['ct16'])) * Decimal(hkd.GROUPS[r['group']][1])
            cf = hkd.pl03_cf(hkd.CASES[PL03], hkd.CASES[PL03]['locations'][0], r)
            self.assertEqual(checks['01|U%d' % (FIRST_ROW + i)], r['ct15'])
            self.assertEqual(checks['01|CF%d' % (FIRST_ROW + i)], hkd.display(cf)); self.assertEqual(checks['01|CD%d' % (FIRST_ROW + i)], '0')
            self.assertEqual(checks['01|AE%d' % (FIRST_ROW + i)], expected['ct17_soThue'][i]); self.assertEqual(hkd.display(ce + cf), expected['ct17_soThue'][i])
        # PL 03 mục A row 22 only (G = H, XLS H22 = G22; one row per section, HTKK 5.8.2 cannot export two); the totals row
        # is checked in the XML.
        self.assertEqual(checks['01-5|G22'], expected['soThueTNCN_duocGiam'][0]); self.assertEqual(checks['01-5|H22'], expected['soThueTNCN_phaiNop'][0])
        self.assertEqual([checks['01|CF%d' % FIRST_ROW], checks['01|CF%d' % (FIRST_ROW + 1)]], ['0', '300000'])
        self.assertNotIn('01-5|G23', checks); self.assertEqual(len(checks), 10)
        self.assertIn('new string[]{"PL 03 43/2026/QH16"},new string[]{"01|Tờ khai","01-5|PL 03 43/2026/QH16"}', plan_block(PL03))

    @unittest.skipUnless(shutil.which('mcs') and shutil.which('mono'), 'local CLR plan smoke test needs mono')
    def test_compiled_pl03_plan_has_no_tick(self):
        program = ('using System;class P{static void Main(){HtkkOracleBaseline.Select("5.8.2");HtkkDeclarationTickPlan t=HtkkDeclarationCasePlans.ImportTick("' + PL03 + '");'
                   'Console.WriteLine(t.Edits.Length+" "+t.Ticks.Length+" "+t.Unticked.Length+" "+t.Readbacks.Length+" "+t.MethodPins.Length+" "+(HtkkDeclarationCasePlans.Find("' + PL03 + '")!=null));}}')
        with tempfile.TemporaryDirectory() as directory:
            folder = pathlib.Path(directory); (folder / 'P.cs').write_text(program)
            subprocess.run(['mcs', '-langversion:ISO-2', '-warn:0', '-out:' + str(folder / 'p.exe'), str(folder / 'P.cs'), str(ROOT / 'HtkkOracleBaseline.cs'), str(ROOT / 'HtkkDeclarationCasePlans.cs')], check=True, capture_output=True)
            out = subprocess.run(['mono', str(folder / 'p.exe')], check=True, capture_output=True, text=True).stdout.split('\n')
        self.assertEqual(out[0], '2 0 0 4 13 True')


class Pins(unittest.TestCase):
    def test_tick_pins_are_5_8_2_only_added_reviewed_and_complete(self):
        v1, v2 = BASELINES['versions']['5.8.1']['methods'], BASELINES['versions']['5.8.2']['methods']
        self.assertFalse([m for m in v1 if m['id'].startswith('u5-310-tick-')])
        tick = [m for m in v2 if m['id'].startswith('u5-310-tick-')]
        self.assertEqual(tuple(m['id'] for m in tick), generator.TICK_IDS)
        self.assertTrue(all(m['status'] == 'added-reviewed' and 'reviewedToken581' not in m and 'change' not in m and len(m['review']) >= 20 for m in tick))
        names = {(m['type'], m['method']) for m in tick}
        for required in (('CnkdHkd01TT50Nckt310', 'ButtonClick_0'), ('CnkdHkd01TT50Nckt310', 'CellChange_0'), ('CnkdHkd01TT50Nckt310', 'daySangPLGiamThue'),
                         ('CnkdHkd01TT50Nckt310', 'capNhatToKhai'), ('CnkdHkd01TT50Nckt310', 'SetCacDongCon'), ('CnkdHkd01TT50Nckt310', 'lockUnLockA_TK'),
                         ('GeneralFunctions', 'CopyTableToTable5'), ('frmWinToKhai', 'winFpSpread_ButtonClicked'), ('WinDoWorkEvent', 'ButtonClick'),
                         ('frmWinToKhai', 'winFpSpread_CellChange'), ('WinDoWorkEvent', 'CellChange')):
            self.assertIn(required, names)
        pins = {(m['type'], m['method']): (m['token'], m['ilBytes'], m['ilSha256']) for m in tick}
        self.assertEqual(pins[('CnkdHkd01TT50Nckt310', 'ButtonClick_0')], ('0x0600092b', 399, 'cdcc0084cc4702ce6df3ebaa99b24583b3b77867cb7a33be3b5a3ef8e75b6ca8'))
        self.assertEqual(pins[('CnkdHkd01TT50Nckt310', 'daySangPLGiamThue')], ('0x06000927', 1274, 'cbc9edf6ff15ddbcd1c1a3c0152bcdd98e02f015465f2c267f2b460eca5d8d37'))
        self.assertEqual(pins[('CnkdHkd01TT50Nckt310', 'CellChange_0')], ('0x06000926', 2816, '2d8a1b22805dc6b00f66de7b3ccaa831ac279351370b4fe828458593d534f796'))
        self.assertEqual(pins[('CnkdHkd01TT50Nckt310', 'capNhatToKhai')], ('0x0600092a', 1314, 'c4f36b5de6505db04af9883971bd02ef847865ee740f30c54ec95949f937e0fd'))
        # The shared HTKK.exe bodies are the same 5.8.2 bodies the Y8 entry pins already carry.
        y8 = {(m['type'], m['method']): (m['token'], m['ilBytes'], m['ilSha256']) for m in v2 if m['id'].startswith('y8-entry-')}
        for key in (('frmWinToKhai', 'winFpSpread_ButtonClicked'), ('WinDoWorkEvent', 'ButtonClick'), ('frmWinToKhai', 'winFpSpread_CellChange')):
            self.assertEqual(pins[key], y8[key])
        self.assertEqual(generator.tick_pins(BASELINES['versions']['5.8.1']), [])
        self.assertEqual(len(generator.tick_pins(BASELINES['versions']['5.8.2'])), 13)

    def test_validation_refuses_partial_misplaced_or_default_tick_pins(self):
        def broken(mutate):
            data = copy.deepcopy(BASELINES); mutate(data)
            with self.assertRaises(generator.BaselineError): generator.validate(data)
        def first(data):
            return next(i for i, m in enumerate(data['versions']['5.8.2']['methods']) if m['id'].startswith('u5-310-tick-'))
        broken(lambda d: d['versions']['5.8.2']['methods'].pop(first(d)))
        broken(lambda d: d['versions']['5.8.2']['methods'][first(d)].pop('review'))
        broken(lambda d: d['versions']['5.8.2']['methods'][first(d)].update(status='token-renumbered'))
        broken(lambda d: d['versions']['5.8.2']['methods'][first(d)].update(reviewedToken581='0x06000001'))
        broken(lambda d: d['versions']['5.8.2']['methods'][first(d)].update(id='y8-entry-extra'))
        broken(lambda d: d['versions']['5.8.1']['methods'].append(copy.deepcopy(d['versions']['5.8.2']['methods'][first(d)])))
        broken(lambda d: d['versions']['5.8.2']['methods'].insert(first(d), d['versions']['5.8.2']['methods'].pop(first(d) + 1)))

    @unittest.skipUnless(shutil.which('mcs') and shutil.which('mono'), 'local CLR plan smoke test needs mono')
    def test_compiled_tick_plan_needs_the_5_8_2_pins(self):
        program = ('using System;class P{static void Main(string[] a){HtkkOracleBaseline.Select(a[0]);'
                   'Console.WriteLine(HtkkDeclarationCasePlans.ImportTick("01NTNN-NCCNN-entry-M10-2026")==null);'
                   'try{HtkkDeclarationTickPlan t=HtkkDeclarationCasePlans.ImportTick("' + CASE + '");Console.WriteLine(t.Edits.Length+" "+t.Ticks.Length+" "+t.Unticked.Length+" "+t.Readbacks.Length+" "+t.MethodPins.Length);}'
                   'catch(InvalidOperationException e){Console.WriteLine(e.Message);}'
                   'foreach(string id in HtkkDeclarationCasePlans.CaseIds)if(HtkkDeclarationCasePlans.ImportTick(id)!=null&&HtkkDeclarationCasePlans.Entry(id)!=null)Console.WriteLine("both "+id);}}')
        with tempfile.TemporaryDirectory() as directory:
            folder = pathlib.Path(directory); (folder / 'P.cs').write_text(program)
            subprocess.run(['mcs', '-langversion:ISO-2', '-warn:0', '-out:' + str(folder / 'p.exe'), str(folder / 'P.cs'), str(ROOT / 'HtkkOracleBaseline.cs'), str(ROOT / 'HtkkDeclarationCasePlans.cs')], check=True, capture_output=True)
            new = subprocess.run(['mono', str(folder / 'p.exe'), '5.8.2'], check=True, capture_output=True, text=True).stdout.split('\n')
            old = subprocess.run(['mono', str(folder / 'p.exe'), '5.8.1'], capture_output=True, text=True).stdout.split('\n')
        self.assertEqual(new[:2], ['True', '4 2 1 6 13'])
        self.assertNotIn('both', '\n'.join(new))
        # 5.8.1 has no CnkdHkd01TT50Nckt310: the plan refuses to run there.
        self.assertEqual(old[:2], ['True', 'HTKK_ORACLE_TICK_UNPINNED'])


class Driver(unittest.TestCase):
    def test_ticks_act_only_through_original_editor_keys_and_checkbox(self):
        for forbidden in ('SetPublic(', 'SetValue(', 'set_Value', '"Value",', '.Text=', 'PerformClick', 'InsertTableRow', 'InvokeMember', 'XmlWriter', 'GetMethod(',
                          'ButtonClick_0(', 'daySangPLGiamThue(', 'CopyTableToTable5(', 'SetCacDongCon(', 'Process.Start', '"Locked",'):
            self.assertNotIn(forbidden, CODE, forbidden)
        for original in ('SendKeys.SendWait(" ")', 'SendKeys.SendWait("^a")', 'SendKeys.SendWait("{TAB}")', 'HtkkNativeUiHarness.BeginCellEdit(grid,sheet,row,column,true)',
                         'HtkkNativeUiHarness.CommitCellEdit(grid)', 'OriginalMessageVisible()', 'DeclarationEntryGuard(grid)', 'DeclarationMethodPinMask(declarationTickPlan.MethodPins)'):
            self.assertIn(original, TICK, original)
        # Pins, then every edit, then every tick, then the read-back; one action per UI turn.
        order = [TICK.index('if(declarationPhase=="tick-' + phase + '")') for phase in ('pins', 'edits', 'ticks', 'inspect')]
        self.assertEqual(order, sorted(order))
        self.assertIn('EditDeclarationTick(declarationTickActionCount);if(finished)return;', TICK)
        self.assertIn('TickDeclarationImport(declarationTickActionCount-declarationTickPlan.Edits.Length);if(finished)return;', TICK)
        # A tick needs an open, unticked, visible original checkbox; the read-back then sends the case to the shared sheet checks.
        self.assertIn('int precondition=DeclarationEntryCellKind(cell)!="FarPoint.Win.Spread.CellType.CheckBoxCellType"?3:Convert.ToBoolean(Get(cell,"Locked"))?7:Selected(Get(cell,"Value"))?12:!RowVisible(sheet,at[0])?14:0;', TICK)
        self.assertIn('if(precondition!=0){declarationTickMismatchMask|=1<<action;DeclarationTickFail(precondition);return;}', TICK)
        self.assertIn('declarationPhase="import-inspect";declarationClock=Stopwatch.StartNew();SetStage(HtkkAutomationStage.DeclarationImportSheetChecking);', TICK)

    def test_import_driver_routes_the_tick_plan_after_the_original_import(self):
        self.assertIn('declarationTickPlan=DeclarationKhbsMode()?HtkkDeclarationCasePlans.KhbsImportTick(declarationPlan.CaseId,declarationKhbsRound):HtkkDeclarationCasePlans.ImportTick(declarationPlan.CaseId);if(declarationEntryPlan!=null&&declarationTickPlan!=null)throw new InvalidOperationException();', IMPORT)
        self.assertIn('if(declarationPhase.StartsWith("tick-",StringComparison.Ordinal)){ContinueDeclarationTick();return;}', IMPORT)
        self.assertIn('if(declarationTickPlan!=null){declarationPhase="tick-pins";SetStage(HtkkAutomationStage.DeclarationImportTickReadyWaiting);}', IMPORT)
        self.assertIn('if(declarationTickPlan!=null)matched=matched&&declarationImportSheetMatched&&DeclarationTickSucceeded();', IMPORT)
        self.assertIn('if(declarationTickPlan==null||declarationEntryPlan!=null||!roundtripImportSucceeded)throw new InvalidOperationException();', TICK)
        # The import itself is unchanged: the sheet checks still run, after the ticks.
        self.assertIn('declarationImportSheetMatched=InspectDeclarationGrid();', IMPORT)

    def test_diagnostics_are_typed_bounded_and_value_free(self):
        fields = automation['resultFields']
        names = re.findall(r'"(declarationTick[A-Za-z0-9]+)"', TICK[TICK.index('private string DeclarationTickJson(){'):TICK.index('private void DeclarationTickFail(')])
        # 10 tick fields plus the five 05-1/PBT combo diagnostics (declarationTickComboMask, declarationTickComboListCount,
        # declarationTickEntryMask, declarationTickEntryStartOffset, declarationTickEntryKeyOffset), plus declarationTickLockShape
        # (the value-free shape of a locked tick cell, 01/CNKD PL 01 bổ sung) and declarationTickRefreshMask, declarationTickRefreshRowOffset (its one refresh),
        # and declarationTickComboOpenMask (how a cleared catalogue list was opened, Z3 PL 01-1), declarationTickGuardMask (the
        # parts of the guard at the start of a combo edit, Z3 PL 01-1 E31), declarationTickListSelectMask (where the open list's
        # selection stood against the planned item, Z3 PL 01-1 E30, run 46139882019).
        self.assertEqual(len(names), 21)
        for name in names:
            self.assertIn(name, automation['keys'])
            self.assertEqual(fields[name]['activeModes'], [MODE, KHBS_MODE])
            self.assertIn(fields[name]['kind'], ('boolean', 'integer'))
        self.assertEqual(fields['declarationTickActionCount']['maximum'], 8)
        stages = {s['id'] for s in automation['stages']}
        for stage in ('declaration-import-tick-ready-waiting', 'declaration-import-tick-pins-checking', 'declaration-import-tick-editing', 'declaration-import-tick-invoking',
                      'declaration-import-tick-readback-checking', 'declaration-import-tick-not-matched', 'declaration-import-tick-exported'):
            self.assertIn(stage, stages)

    def test_probe_success_and_raw_retention_name_the_tick_mode(self):
        self.assertIn('$declarationTickCase=$env:EXPECTED_WEB_CASE_ID -cin $HtkkDeclarationTickCases', PROBE)
        self.assertIn('$lastGui.declarationTickActionCount -eq $lastGui.declarationTickPlannedCount -and $lastGui.declarationTickFailureCode -eq 0 -and $lastGui.declarationTickMismatchMask -eq 0', PROBE)
        self.assertIn('else{$matched=$matched -and $lastGui.declarationTickPlannedCount -eq 0 -and $lastGui.declarationTickActionCount -eq 0}', PROBE)
        self.assertIn("elseif($declarationTickCase){@('roundtripImportSucceeded','roundtripImportPathMatched','declarationTickMethodPinsMatched','declarationTickEditsMatched','declarationTickTicksMatched')}", PROBE)
        self.assertIn("elseif($declarationTickCase){'web-xml-import-tick-reexport'}", PROBE)
        publisher = (ROOT / 'publish-htkk-declaration-native-output.py').read_text(encoding='utf-8')
        self.assertIn('in (reader.case_registry.IMPORT_MODE,reader.case_registry.IMPORT_TICK_MODE)', publisher)


if __name__ == '__main__':
    unittest.main()


# 05/KK-TNCN with bảng 05-1/PBT-KK-TNCN (L7 TT80, Z8 TT89; HTKK 5.8.2 oracle). Thuế tỉnh/CCT (control 8, Path path_15) has no
# XML leaf and the import leaves it empty (GetValueFromSelectedCell returns for control 8 in L7/Z8), so Header B37 would
# refuse the export: the same mode chooses it again and then CQT quản lý (cleared by that choice) through the original
# combobox editor. Passing these tests is never native evidence.
PBT = ('05KK-PBT-two-provinces-Q3-2026', '05KK-TT89-PBT-two-provinces-Q4-2026')
PBT_EDITS = ['combo|01-1|I44|Thuế Thành phố Hà Nội|T44|10100', 'combo|01-1|J44|Thuế cơ sở 16 Thành phố Hà Nội|U44|10129',
             'combo|01-1|I45|Thuế Thành phố Hải Phòng|T45|10300', 'combo|01-1|J45|Thuế cơ sở 6 Thành phố Hải Phòng|U45|10309']


class PbtPlans(unittest.TestCase):
    def test_registered_non_gating_on_the_5_8_2_oracle_with_the_annex(self):
        for case, menu, adapter in ((PBT[0], 'L7', '05-kk-tncn-2.9.3-pbt'), (PBT[1], 'Z8', '05-kk-tncn-tt89-3.0.9-pbt')):
            c = registry.CASES[case]
            self.assertEqual((c['adapterId'], c['unit']['menuId'], c['unit']['annexes'], c['releaseGate']), (adapter, menu, ['01-1'], False))
            self.assertEqual(registry.input_mode(case), registry.IMPORT_TICK_MODE); self.assertEqual(registry.htkk_version(case), '5.8.2')
            self.assertEqual(registry.driver(case), MODE)

    def test_combo_edits_follow_the_cascade_order_and_name_items_of_the_catalogues(self):
        start = PLANS.index(' internal static HtkkDeclarationTickPlan ImportTick(string caseId){')
        block = PLANS[start:PLANS.index('  if(caseId=="' + PL03 + '")', start)]
        self.assertIn('"' + PBT[0] + '"', block); self.assertIn('"' + PBT[1] + '"', block)
        self.assertEqual(string_array(block, 0), PBT_EDITS)
        self.assertIn('HtkkOracleBaseline.PbtMethodPins()', block)
        # Each Thuế tỉnh/CCT edit comes before the CQT quản lý edit of its row (the first clears the second).
        cells = [e.split('|')[2] for e in PBT_EDITS]
        self.assertEqual(cells, ['I44', 'J44', 'I45', 'J45'])

    def test_case_plans_tick_the_annex_and_check_hTKK_written_codes(self):
        for case in PBT:
            block = plan_block(case)
            self.assertIn('new string[]{"05-1/PBT-KK-TNCN"},new string[]{"01|Tờ khai","01-1|05-1/PBT-KK-TNCN"}', block)
            for check in ('"01-1|T44|10100"', '"01-1|T45|10300"', '"01-1|U44|10129"', '"01-1|U45|10309"'):
                self.assertIn(check, block)

    def test_pbt_pins_are_5_8_2_only_added_reviewed_and_complete(self):
        v1, v2 = BASELINES['versions']['5.8.1']['methods'], BASELINES['versions']['5.8.2']['methods']
        self.assertFalse([m for m in v1 if m['id'].startswith('pbt-582-')])
        pbt = [m for m in v2 if m['id'].startswith('pbt-582-')]
        self.assertEqual(tuple(m['id'] for m in pbt), generator.PBT_IDS)
        self.assertTrue(all(m['status'] == 'added-reviewed' and len(m['review']) >= 20 for m in pbt))
        self.assertIn(('TncnKk05TT89Nckt309', 'Validate_1'), {(m['type'], m['method']) for m in pbt})

    def test_combo_edit_acts_only_through_original_keys(self):
        body = CODE[CODE.index('private void EditDeclarationTickCombo('):CODE.index('private void TickDeclarationImport(')]
        for forbidden in ('SetPublic(', 'SetValue(', 'set_Value', '"Value",', '.Text=', 'PerformClick', 'InvokeMember', '"ActiveSheet",', 'ActiveSheetIndex', 'set_SelectedIndex', 'TypeDeclarationEntryUnicode(', '"DroppedDown",true'):
            self.assertNotIn(forbidden, body)
        # Runs 43446837418 / 43446842273 (code 13): typed text was not kept; the item is chosen from the original list by keys.
        for required in ('FindVendorCombo(editor,0)', 'DeclarationComboEditorItems(vendor)', 'SendKeys.SendWait(before<planned?"{DOWN}":"{UP}")', 'SendKeys.SendWait("{ENTER}")',
                         'SendKeys.SendWait("{TAB}")', 'DeclarationTickFail(13)', 'DeclarationTickFail(14)', 'DeclarationTickFail(15)', 'DeclarationTickFail(16)', 'DeclarationTickFail(18)',
                         'DeclarationTickFail(activation)', 'DeclarationTickCombo(mask,list.Length)'):
            self.assertIn(required, body)
        self.assertIn('"declarationTickComboMask","declarationTickComboListCount"', ENTRY)

    def test_combo_cell_is_entered_by_one_arrow_key_so_enter_cell_builds_its_list(self):
        # Runs 43454666564 / 43454672384 (code 14, list 66, combo mask 1 on row 2): SetActiveCell does not raise EnterCell,
        # so the cell kept the template list (every cục name, one of them twice). As EnterImportedAnnex12HeadByKey does, the
        # cell is reached by one real arrow key from a visible neighbour of the same row.
        combo = CODE[CODE.index('private void EditDeclarationTickCombo('):CODE.index('private int DeclarationTickEnterByKey(')]
        self.assertIn('int entry=DeclarationTickEnterByKey(grid,sheet,row,column);if(entry!=0)', combo)
        self.assertNotIn('DeclarationEntrySelect(grid,sheet,row,column)', combo)
        self.assertIn('int mask=(declarationTickEntryMask&32768)!=0?0:4096;', combo)
        self.assertIn('if(hits>1)mask|=8192;', combo)
        body = CODE[CODE.index('private int DeclarationTickEnterByKey('):CODE.index('private void DeclarationTickCombo(')]
        for required in ('int span=DeclarationCellSpan(sheet,row,column);', 'DeclarationColumnVisible(sheet,column+span)){from=column+span;key="{LEFT}";entry|=1;}', 'DeclarationColumnVisible(sheet,column-1)){from=column-1;key="{RIGHT}";entry|=2;}',
                         'DeclarationEntrySelect(grid,sheet,row,from);', 'Get(grid,"EditingControl")!=null', 'SendKeys.SendWait(key);', 'return 17;', 'return 21;',
                         'CellText(sheet,row,column)!=before'):
            self.assertIn(required, body)
        self.assertEqual(body.count('SendKeys.SendWait('), 1)
        # Run 46930831159 (03-3A F69, code 21, entry mask 0): no visible direct neighbour, so the nearest visible column is used.
        self.assertIn('while(right<count&&!DeclarationColumnVisible(sheet,right))right++;while(left>=0&&!DeclarationColumnVisible(sheet,left))left--;', body)
        self.assertIn('if(right<count){from=right;key="{LEFT}";entry|=1;}else if(left>=0){from=left;key="{RIGHT}";entry|=2;}', body)
        for forbidden in ('SetValue(', 'set_Value', '"Value",', '.Text=', 'BeginCellEdit', 'OnEnterCell', 'EnterCellEventArgs', 'InvokeMember', 'BindingFlags.NonPublic', 'GetMethod('):
            self.assertNotIn(forbidden, body)
        self.assertIn('private static bool DeclarationColumnVisible(object sheet,int column){', ENTRY[:ENTRY.index(' // ==== Native-case mode web-xml-import-tick-reexport')])

    def test_key_entry_accepts_the_edit_mode_permanent_editor_and_reports_where_the_key_went(self):
        # Runs 43458934594 / 43458941619 (code 21): HTKK sets FpSpread.EditModePermanent (WinSpreadProcess.WinSetupSpread), so
        # the arrow key that enters the cell also opens its editor. That editor is accepted; its list must be the cell's list,
        # otherwise it is closed unchanged and opened again. declarationTickEntryMask says where the key went.
        body = CODE[CODE.index('private int DeclarationTickEnterByKey('):CODE.index('private void DeclarationTickCombo(')]
        self.assertNotIn('Get(grid,"EditingControl")!=null)return 21', body)
        self.assertIn('if(!DeclarationEntryActive(sheet,row,column))return 21;', body)
        self.assertIn('if(CellText(sheet,row,column)!=before&&!DeclarationCellListHasCodes(sheet,row,column))return 21;', body)
        for bit in ('entry|=1;', 'entry|=2;', 'entry|=16;', 'entry|=32;', 'entry|=4;', 'entry|=8;', 'entry|=64;', '?128:activeColumn==from?256:512;', 'entry|=1024;', 'entry|=2048;', 'entry|=4096;'):
            self.assertIn(bit, body)
        combo = CODE[CODE.index('private void EditDeclarationTickCombo('):CODE.index('private int DeclarationTickEnterByKey(')]
        self.assertIn('Control editor=Get(grid,"EditingControl") as Control;', combo)
        self.assertIn('!DeclarationSameItems(shown,items)){declarationTickEntryMask|=8192;Record();HtkkNativeUiHarness.CommitCellEdit(grid);', combo)
        self.assertIn('if(editor==null)editor=HtkkNativeUiHarness.BeginCellEdit(grid,sheet,row,column,true);', combo)
        self.assertIn('declarationTickEntryMask|=16384;', combo)
        self.assertEqual(automation['resultFields']['declarationTickEntryMask']['maximum'], 65535)

    def test_key_entry_keeps_a_target_the_previous_tab_reached_with_its_row_list(self):
        # Runs 43467508100 / 43467516282 (code 21 on J44, entry mask 1613): the I44 edit's TAB had already moved the active
        # cell on. A target that is active with an EnterCell list (item codes) is used without a key; otherwise one key enters.
        body = CODE[CODE.index('private int DeclarationTickEnterByKey('):CODE.index('private void DeclarationTickCombo(')]
        skip = 'if(DeclarationEntryActive(sheet,row,column)&&DeclarationCellListHasCodes(sheet,row,column)){declarationTickEntryMask=32768;Record();return 0;}'
        self.assertIn(skip, body)
        self.assertLess(body.index(skip), body.index('SendKeys.SendWait(key);'))
        self.assertLess(body.index('declarationTickEntryStartOffset=DeclarationColumnOffset('), body.index(skip))
        self.assertIn('declarationTickEntryKeyOffset=DeclarationColumnOffset(activeColumn,column);', body)
        self.assertIn('private static int DeclarationColumnOffset(int active,int column){return Math.Max(1,Math.Min(255,128+active-column));}', CODE)
        helper = ENTRY[:ENTRY.index(' // ==== Native-case mode web-xml-import-tick-reexport')]
        self.assertIn('private static bool DeclarationCellListHasCodes(object sheet,int row,int column){', helper)
        for name in ('declarationTickEntryStartOffset', 'declarationTickEntryKeyOffset'):
            self.assertEqual(automation['resultFields'][name]['maximum'], 255)

    def test_sheet_activation_clicks_the_original_tab_like_the_annex12_driver(self):
        # Runs 43443803833 / 43443808734: Ctrl+PageDown/PageUp did not change the FarPoint sheet (code 19). The sheet is now
        # reached by real mouse messages on FpSpread.GetSheetTabRectangle, as ClickOriginalAnnex12Tab does.
        body = CODE[CODE.index('private int DeclarationTickActivate('):CODE.index('private void EditDeclarationTickCombo(')]
        for required in ('DeclarationSheetTabRectangle(grid,index)', 'PostMessage(grid.Handle,0x0201', 'PostMessage(grid.Handle,0x0202', 'ClientRectangle', 'return 20;', '?0:19;'):
            self.assertIn(required, body)
        for forbidden in ('SetValue(', '.SetValue', 'CanWrite', 'Invoke(grid,new object[]{index})==', 'SendKeys', 'PGDN', 'PGUP', 'InvokeMember', 'BindingFlags.NonPublic'):
            self.assertNotIn(forbidden, body)
        self.assertNotIn('PGDN', CODE)
        self.assertIn('GetMethod("GetSheetTabRectangle"', ENTRY[:ENTRY.index(' // ==== Native-case mode web-xml-import-tick-reexport')])

    @unittest.skipUnless(shutil.which('mcs') and shutil.which('mono'), 'local CLR plan smoke test needs mono')
    def test_compiled_pbt_plans_need_the_5_8_2_pins(self):
        program = ('using System;class P{static void Main(string[] a){HtkkOracleBaseline.Select(a[0]);'
                   'foreach(string id in new string[]{"' + PBT[0] + '","' + PBT[1] + '"}){try{HtkkDeclarationTickPlan t=HtkkDeclarationCasePlans.ImportTick(id);'
                   'Console.WriteLine(t.Edits.Length+" "+t.Ticks.Length+" "+t.MethodPins.Length+" "+(HtkkDeclarationCasePlans.Find(id)!=null));}catch(InvalidOperationException e){Console.WriteLine(e.Message);}}}}')
        with tempfile.TemporaryDirectory() as directory:
            folder = pathlib.Path(directory); (folder / 'P.cs').write_text(program)
            subprocess.run(['mcs', '-langversion:ISO-2', '-warn:0', '-out:' + str(folder / 'p.exe'), str(folder / 'P.cs'), str(ROOT / 'HtkkOracleBaseline.cs'), str(ROOT / 'HtkkDeclarationCasePlans.cs')], check=True, capture_output=True)
            new = subprocess.run(['mono', str(folder / 'p.exe'), '5.8.2'], check=True, capture_output=True, text=True).stdout.split('\n')
            old = subprocess.run(['mono', str(folder / 'p.exe'), '5.8.1'], capture_output=True, text=True).stdout.split('\n')
        self.assertEqual(new[:2], ['4 0 11 True', '4 0 11 True'])
        self.assertEqual(old[:2], ['HTKK_ORACLE_PBT_UNPINNED', 'HTKK_ORACLE_PBT_UNPINNED'])


class Gtgt04Tt89AnnexPlan(unittest.TestCase):
    def test_registered_non_gating_import_tick_on_the_5_8_2_oracle(self):
        c = registry.CASES[Z3]
        self.assertEqual((c['adapterId'], c['unit']['menuId'], c['unit']['annexes'], c['releaseGate']), ('04-gtgt-tt89-3.0.9-pl011', 'Z3', ['01-1'], False))
        self.assertEqual(registry.input_mode(Z3), registry.IMPORT_TICK_MODE); self.assertEqual(registry.htkk_version(Z3), '5.8.2')
        self.assertEqual(registry.driver(Z3), MODE)
        # The other Z3 cases (no annex) keep the plain import.
        self.assertEqual(registry.input_mode('04GTGT-TT89-one-group-M10-2026'), registry.IMPORT_MODE)

    def test_combo_edits_choose_the_rate_of_each_sale_row_in_sheet_order(self):
        start = PLANS.index('  if(caseId=="' + Z3 + '")return new HtkkDeclarationTickPlan(')
        block = PLANS[start:PLANS.index('  // PL 03 (see its case plan)', start)]
        self.assertEqual(string_array(block, 0), Z3_EDITS)
        self.assertIn('new string[0],new string[0],new string[0],HtkkOracleBaseline.Gtgt04Tt89AnnexMethodPins()', block)
        # DC_124 (DM_DUNG_CHUNG.xml): the item name is its code; the code lands in the SelectedValue column I of the same row.
        for edit in Z3_EDITS:
            kind, sheet, cell, name, code_cell, code = edit.split('|')
            self.assertEqual((kind, sheet, name, code_cell, cell[0], code_cell[0]), ('combo', '01_2', code, 'I' + cell[1:], 'E', 'I'))
        self.assertEqual([e.split('|')[3] for e in Z3_EDITS], ['1', '5', '3', '2', '1'])
        # The rows and rates of the web case (thueSuatTheoQuyDinh of the five sale rows).
        self.assertIn('new string[]{"PL 204/2025/QH15"},new string[]{"01|Tờ khai","01_2|PL 204/2025/QH15"}', plan_block(Z3))
        for check in ('"01_2|G30|246914"', '"01_2|G34|3"', '"01_2|I11|246917"', '"01|Z87|987663"', '"01|K105|285569135"'):
            self.assertIn(check, plan_block(Z3))

    def test_gtgt04_pins_are_5_8_2_only_added_reviewed_and_complete(self):
        v1, v2 = BASELINES['versions']['5.8.1']['methods'], BASELINES['versions']['5.8.2']['methods']
        self.assertFalse([m for m in v1 if m['id'].startswith('gtgt04tt89-582-')])
        pins = [m for m in v2 if m['id'].startswith('gtgt04tt89-582-')]
        self.assertEqual(tuple(m['id'] for m in pins), generator.GTGT04_IDS)
        self.assertTrue(all(m['status'] == 'added-reviewed' and len(m['review']) >= 20 for m in pins))
        methods = {(m['type'], m['method']) for m in pins}
        for method in ('FinishImportXML', 'CellChange_1', 'TinhLaiThueSuat_PL01_1', 'TinhLaiChiTieu22_den_28_TK', 'TinhLaiChiTieu23_25_27_29TheoPL01_1'):
            self.assertIn(('Gtgt04TT89Nckt309', method), methods)
        self.assertIn(('frmWinToKhai', 'winFpSpread_CellChange'), methods)
        # Same bodies as the 05-1/PBT plan pins where both rely on one method.
        pbt = {(m['type'], m['method']): (m['token'], m['ilBytes'], m['ilSha256']) for m in v2 if m['id'].startswith('pbt-582-')}
        for m in pins:
            if (m['type'], m['method']) in pbt:
                self.assertEqual(pbt[(m['type'], m['method'])], (m['token'], m['ilBytes'], m['ilSha256']))

    @unittest.skipUnless(shutil.which('mcs') and shutil.which('mono'), 'local CLR plan smoke test needs mono')
    def test_compiled_plan_needs_the_5_8_2_pins(self):
        program = ('using System;class P{static void Main(string[] a){HtkkOracleBaseline.Select(a[0]);'
                   'try{HtkkDeclarationTickPlan t=HtkkDeclarationCasePlans.ImportTick("' + Z3 + '");'
                   'Console.WriteLine(t.Edits.Length+" "+t.Ticks.Length+" "+t.MethodPins.Length+" "+(HtkkDeclarationCasePlans.Find("' + Z3 + '")!=null));}catch(InvalidOperationException e){Console.WriteLine(e.Message);}}}')
        with tempfile.TemporaryDirectory() as directory:
            folder = pathlib.Path(directory); (folder / 'P.cs').write_text(program)
            subprocess.run(['mcs', '-langversion:ISO-2', '-warn:0', '-out:' + str(folder / 'p.exe'), str(folder / 'P.cs'), str(ROOT / 'HtkkOracleBaseline.cs'), str(ROOT / 'HtkkDeclarationCasePlans.cs')], check=True, capture_output=True)
            new = subprocess.run(['mono', str(folder / 'p.exe'), '5.8.2'], check=True, capture_output=True, text=True).stdout.split('\n')
            old = subprocess.run(['mono', str(folder / 'p.exe'), '5.8.1'], capture_output=True, text=True).stdout.split('\n')
        self.assertEqual(new[0], '5 0 10 True')
        self.assertEqual(old[0], 'HTKK_ORACLE_GTGT04_UNPINNED')


class ComboNothingSelected(unittest.TestCase):
    def test_a_cleared_catalogue_combo_is_opened_and_chosen_in_its_open_list(self):
        # Run 43790936993 (code 18, mask 4619): SelectedIndex -1 after FinishImportXML, the first DOWN left the cell.
        # Run 43818219370 (code 18, mask 53771): ENTER on the closed list ended the edit.
        # Run 43827106248 (code 18, open mask 3): F4 opened the list, but the grid lost the focus to it; the full editor guard
        # is not required while the list is open, the item is chosen by DOWN and committed by ENTER.
        body = CODE[CODE.index('private void EditDeclarationTickCombo('):CODE.index('private void TickDeclarationImport(')]
        start = body.index('if(current!=planned&&(mask&4)==0){')
        block = body[start:body.index('if(!committed&&Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned){')]
        self.assertIn('new string[]{"{F4}","%{DOWN}"}', block)
        self.assertIn('if(dropped){declarationTickComboOpenMask|=openIndex==0?2:16;Record();break;}', block)
        self.assertLess(block.index('if(dropped){'), block.index('Get(grid,"EditingControl")==null||!DeclarationEntryGuard(grid)'))
        self.assertIn('if((declarationTickComboOpenMask&(512|2048|4096))!=0)', block)
        self.assertIn('SendKeys.SendWait(name)', block)
        # Runs 46139882019 (E30 code 15) and 46147224110 (E30 code 18, open mask 1539: the DOWN moved the active cell, list select
        # mask 0x7F7F): keys do not choose an item of the open list; the list ENTER (runs to 46123553622) left it dropped. The item is
        # picked by a real click posted on its public rectangle in the one popup ListBox holding the editor's items.
        for key in ('"{DOWN}"', '"{UP}"', '"{ENTER}"', '"{TAB}"', 'int presses='):
            self.assertNotIn(key, block[block.index('if(Convert.ToBoolean(Get(vendor,"DroppedDown"))){'):])
        pick = block[block.index('if(Convert.ToBoolean(Get(vendor,"DroppedDown"))){'):block.index('declarationTickComboOpenMask|=16384;committed=true;')]
        order = ['ListBox popup=DeclarationOpenComboList(list);',
                 'if(popup==null){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(22);return;}',
                 'declarationTickListSelectMask=DeclarationColumnOffset(popup.SelectedIndex,planned);',
                 'object item=DeclarationListItemRectangle(popup,planned),inside=Get(popup,"ClientRectangle");',
                 '(long)left+width>insideWidth||(long)top+height>insideHeight){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(22);return;}',
                 'if(!DeclarationPlaceCursor(popup,x,y)){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(22);return;}',
                 'declarationTickComboOpenMask|=8192;Record();',
                 'PostMessage(popup.Handle,0x0201,new IntPtr(1),point)||!PostMessage(popup.Handle,0x0202,IntPtr.Zero,point)',
                 'DeclarationTickListSelect(vendor,planned);',
                 'if((declarationTickComboOpenMask&32768)==0){declarationTickComboOpenMask|=DeclarationComboOpenState(grid,sheet,row,column);DeclarationTickCombo(mask,list.Length);DeclarationTickFail(18);return;}',
                 'if(Convert.ToInt32(Get(vendor,"SelectedIndex"))!=planned){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(15);return;}',
                 'if(Get(grid,"EditingControl")!=null&&DeclarationEntryActive(sheet,row,column)){declarationTickComboOpenMask|=16384;Record();}',
                 'if(CellText(sheet,row,column)!=name||CellText(sheet,code[0],code[1])!=parts[5])']
        at = [pick.index(x) for x in order]
        self.assertEqual(at, sorted(at))
        for forbidden in ('SetPublic(', 'SendKeys', '"SelectedIndex",', '"DroppedDown",', 'DeclarationEntryGuard(', 'SelectedIndex=', 'SetSelected'):
            self.assertNotIn(forbidden, pick)
        # An edit still open after the pick is committed by the common TAB path, through the full guard.
        common = body[body.index('if(!committed){'):]
        self.assertLess(common.index('if(!DeclarationEntryGuard(grid)){DeclarationTickCombo(mask,list.Length);DeclarationTickFail(10);return;}'), common.index('SendKeys.SendWait("{TAB}")'))
        finder = CODE[CODE.index('private static ListBox DeclarationOpenComboList('):CODE.index('private void DeclarationTickListSelect(')]
        for required in ('Application.OpenForms', 'form.Controls.Count!=1', 'box.GetType()!=typeof(ListBox)', 'box.Items.Count!=items.Length', 'if(found!=null)return null;'):
            self.assertIn(required, finder)
        for forbidden in ('SendKeys', 'PostMessage', 'SelectedIndex', '.Focus()', 'Invoke'):
            self.assertNotIn(forbidden, finder)
        # Run 46150896739 (E30 code 15, open mask 41987): FarPoint's popup message filter tests the real cursor on every mouse-button
        # message and cancels the list when it is outside; the real cursor is put on the item (and read back) before the click.
        cursor = ENTRY[ENTRY.index('private static bool DeclarationPlaceCursor('):ENTRY.index(' // Items/ItemData/Editable of a ComboBoxCellType cell')]
        self.assertLess(ENTRY.index('private static bool DeclarationPlaceCursor('), ENTRY.index(' // ==== Native-case mode web-xml-import-tick-reexport'))
        for required in ('DeclarationClientToScreen(control.Handle,ref target)', 'DeclarationSetCursorPos(target.X,target.Y)', 'DeclarationGetCursorPos(out now)&&now.X==target.X&&now.Y==target.Y', 'clock.Elapsed.TotalSeconds<1'):
            self.assertIn(required, cursor)
        for forbidden in ('PostMessage', 'SendKeys', 'mouse_event', 'SendInput'):
            self.assertNotIn(forbidden, cursor)
        self.assertLess(pick.index('if(!DeclarationPlaceCursor(popup,x,y))'), pick.index('if(!Convert.ToBoolean(Get(vendor,"DroppedDown"))||OriginalMessageVisible()){'))
        self.assertLess(pick.index('if(!Convert.ToBoolean(Get(vendor,"DroppedDown"))||OriginalMessageVisible()){'), pick.index('PostMessage(popup.Handle,0x0201'))
        field = automation['resultFields']['declarationTickListSelectMask']
        self.assertEqual((field['kind'], field['default'], field['minimum'], field['maximum']), ('integer', 0, 0, 65535))
        self.assertEqual(field['activeModes'], [MODE, KHBS_MODE])
        self.assertIn('declarationTickListSelectMask=0;', (ROOT / 'HtkkDeclarationKhbs.cs').read_text(encoding='utf-8'))
        self.assertLessEqual(22, automation['resultFields']['declarationTickFailureCode']['maximum'])
        self.assertIn('if(!committed){', body)
        self.assertIn('"declarationTickComboOpenMask"', ENTRY)
        self.assertEqual(automation['resultFields']['declarationTickComboOpenMask']['maximum'], 65535)
        self.assertGreaterEqual(automation['resultFields']['declarationTickComboMask']['maximum'], 32768 | 16384 | 8191)


class ComboGuardAfterPreviousEdit(unittest.TestCase):
    def test_combo_guard_reports_its_parts_and_refocuses_the_grid_only_for_a_missing_focus(self):
        # Runs 44036861361 .. 44137145483 (Z3 PL 01-1): E30 passed (action count 1), E31 stopped with code 10 at the guard right
        # after the entry-32768 shortcut (entry mask without 16384), every release. The guard parts are now recorded.
        body = CODE[CODE.index('private void EditDeclarationTickCombo('):CODE.index('private void TickDeclarationImport(')]
        entry = body.index('int entry=DeclarationTickEnterByKey(grid,sheet,row,column);')
        guard = body.index('if(!DeclarationEntryActive(sheet,row,column)||!DeclarationTickComboGuard(grid)){DeclarationTickFail(10);return;}')
        self.assertLess(entry, guard); self.assertLess(guard, body.index('DeclarationComboCellItems(Cell(sheet,row,column)'))
        self.assertNotIn('if(!DeclarationEntryActive(sheet,row,column)||!DeclarationEntryGuard(grid)){DeclarationTickFail(10);return;}', body)
        # The previous combo's list state after its commit (TAB, or the list TAB of an open catalogue list), read only.
        self.assertLess(body.index('if(!committed){'), body.index('declarationTickPreviousListDropped=Convert.ToBoolean(Get(vendor,"DroppedDown"));'))
        helper = CODE[CODE.index('private bool DeclarationTickComboGuard('):CODE.index('private void DeclarationTickCombo(')]
        # The full original guard decides; one grid.Focus() only when the grid focus is the sole missing part and the owner is active.
        self.assertEqual(helper.count('DeclarationEntryGuard(grid)'), 2)
        self.assertEqual(helper.count('grid.Focus()'), 1)
        self.assertIn('if((state&(1|2|4|16|32))==0&&(state&(8|64))==(8|64)){', helper)
        self.assertLess(helper.index('if((state&(1|2|4|16|32))==0'), helper.index('grid.Focus()'))
        for forbidden in ('SendKeys', 'Value', 'Text', 'SetActiveCell', 'PostMessage'):
            self.assertNotIn(forbidden, helper)
        state = CODE[CODE.index('private int DeclarationGuardState('):CODE.index('private bool DeclarationTickComboGuard(')]
        for forbidden in ('SendKeys', '"Value"', '"Text"', '.Text', '.Focus()', 'PostMessage'):
            self.assertNotIn(forbidden, state)
        field = automation['resultFields']['declarationTickGuardMask']
        self.assertEqual((field['kind'], field['default'], field['minimum'], field['maximum']), ('integer', 0, 0, 65535))
        self.assertEqual(field['activeModes'], [MODE, KHBS_MODE])
        self.assertIn('"declarationTickGuardMask"', ENTRY)
        khbs = (ROOT / 'HtkkDeclarationKhbs.cs').read_text(encoding='utf-8')
        self.assertIn('declarationTickGuardMask=0;declarationTickPreviousListDropped=false;', khbs)


class TtsPartialPeriods(unittest.TestCase):
    """01/TTS periods not in whole months (htkk_web TTS01_PARTIAL_MONTH_RELEASED): FinishImportXML recomputes nothing, so the plan
    types the giá of one payment row per contract again on the bảng kê sheet (number|sheet|cell|value, the sheet made active by its
    tab), 1 first and then the file's price, so that CellChange_1/2 run TinhTongGiaTriHD with the real price."""
    PLANS = {'01TTS-partial-months-Y2025': ['number|01-1|AE67|1', 'number|01-1|AE67|10000001', 'number|01-1|AE73|1', 'number|01-1|AE73|3000000'],
             '01TTS-organization-partial-month-M10-2026': ['number|01-2|AE75|1', 'number|01-2|AE75|60000000'],
             '01TTS-organization-partial-months-Q4-2026': ['number|01-2|AE75|1', 'number|01-2|AE75|45000001']}

    def test_registered_on_the_5_8_2_oracle_with_annex_number_edits(self):
        body = PLANS[PLANS.index(' internal static HtkkDeclarationTickPlan ImportTick(string caseId){'):]
        for case_id, edits in self.PLANS.items():
            self.assertEqual(registry.input_mode(case_id), registry.IMPORT_TICK_MODE)
            self.assertEqual(registry.htkk_version(case_id), '5.8.2')
            self.assertIs(registry.CASES[case_id]['releaseGate'], False)
            block = body[body.index('if(caseId=="' + case_id + '")'):]
            self.assertEqual(string_array(block, 0), edits)
            self.assertIn('HtkkOracleBaseline.Ntnn03KhbsRateMethodPins()', block[:block.index(';')])
        # The plan validator accepts the four-part number edit on a sheet other than 01 only.
        self.assertIn('parts.Length==4&&parts[0]=="number"&&parts[1].Length>0&&parts[1]!="01"', PLANS)
        # The driver activates that sheet by its tab before the original editor, as the combo edits do.
        edit = ENTRY[ENTRY.index(' private void EditDeclarationTick(int index){'):]
        edit = edit[:edit.index('\n }\n')]
        self.assertIn('if(parts.Length==4){', edit)
        self.assertLess(edit.index('DeclarationTickActivate(grid,sheet)'), edit.index('DeclarationEntrySelect(grid,sheet,row,column)'))

    def test_independent_oracle_months(self):
        cases = load('tick_tts_cases_test', 'htkk_declaration_web_cases.py')
        months = cases.tts_period_months
        self.assertEqual(months(1, 1, 2025, 31, 3, 2025), 3)
        self.assertEqual(months(15, 1, 2025, 14, 4, 2025), 3.0)
        self.assertEqual(months(21, 9, 2025, 10, 12, 2025), 3 - 10 / 31)
        self.assertEqual(months(11, 12, 2025, 25, 12, 2025), 15 / 31)
        self.assertEqual(months(15, 4, 2025, 30, 6, 2025), 2 + 16 / 30)
        self.assertEqual(months(1, 7, 2025, 20, 9, 2025), 2 + 20 / 30)
        self.assertEqual(months(31, 1, 2025, 28, 2, 2025), 2.0)
        rows, main = cases.tts_expected('01TTS-partial-months-Y2025')
        self.assertEqual([r['ct21'] for r in rows], ['113612914', '30000003', '25333336', '26666669', '26774196', '4838710', '6000000', '6000000'])
        self.assertEqual((rows[0]['ct22'], main['ct24'], main['ct25']), ('10328447', '119612914', '5980646'))
        rows, main = cases.tts_expected('01TTS-organization-partial-month-M10-2026')
        self.assertEqual((rows[0]['ct21'], rows[0]['ct22'], main['ct24'], main['ct25']), ('131612903', '65806452', '42580645', '2129032'))
        # The recomputed sheet (runs 46509683486, 46509686326): contract months on the contract rows, 01-2 AP ticked.
        rows, _ = cases.tts_expected('01TTS-partial-months-Y2025')
        self.assertEqual([(r['ct20'], r['ct23']) for r in rows], [('11', '0'), ('0', '1'), ('0', '1'), ('0', '1'), ('0', '1'), ('0', '1'), ('2', '0'), ('0', '1')])
        rows, _ = cases.tts_expected('01TTS-organization-partial-month-M10-2026')
        self.assertEqual([(r['ct20'], r['ct23']) for r in rows], [('2', '1'), ('0', '1'), ('0', '1'), ('0', '1')])
        rows, _ = cases.tts_expected('01TTS-organization-monthly-M10-2026')
        self.assertEqual((rows[0]['ct20'], rows[0]['ct23']), ('0', '0'))


class TextCellCheck(unittest.TestCase):
    def test_a_check_whose_expected_value_is_not_a_number_compares_the_cell_text(self):
        # 01/TTS [28] (AV) holds a code; the numeric-only comparison reported every AV check as a mismatch (runs 46509677267,
        # 46509680424, 46509689083, 46509692092: declarationCellMismatchMask on the AV checks only, declarationCellZeroMask 0).
        source = (pathlib.Path(__file__).resolve().parent / 'HtkkDeclarationWebImport.cs').read_text(encoding='utf-8')
        self.assertIn('if(!Decimal.TryParse(parts[2],NumberStyles.Number,CultureInfo.InvariantCulture,out expected)){if(observed==null||Convert.ToString(observed,CultureInfo.InvariantCulture).Trim()!=parts[2])declarationCellMismatchMask|=1<<index;}', source)
        self.assertIn('else if(!Decimal.TryParse(Convert.ToString(Get(cell,"Value"),CultureInfo.InvariantCulture),NumberStyles.Float,CultureInfo.InvariantCulture,out actual)||actual!=expected)declarationCellMismatchMask|=1<<index;', source)


class ComboMergedAndShown(unittest.TestCase):
    def test_key_entry_starts_after_a_merged_span_and_a_shown_catalogue_item_is_picked_in_its_list(self):
        # Runs 46792374059 / 46792379405 (03-8 V33, code 21, entry mask 1613, key offset 126): the right neighbour W lay inside the
        # V:Z merge, LEFT landed on T. Run 46792376769 (03-8 E33, code 18, combo mask 4619): the imported item was shown (index 0)
        # and the DOWN of the keys path moved the active cell.
        helper = ENTRY[:ENTRY.index(' // ==== Native-case mode web-xml-import-tick-reexport')]
        self.assertIn('private static int DeclarationCellSpan(object sheet,int row,int column){return Math.Max(1,Convert.ToInt32(Get(Cell(sheet,row,column),"ColumnSpan")));}', helper)
        body = CODE[CODE.index('private int DeclarationTickEnterByKey('):CODE.index('private void DeclarationTickCombo(')]
        self.assertLess(body.index('int span=DeclarationCellSpan(sheet,row,column);'), body.index('from=column+span;key="{LEFT}"'))
        self.assertNotIn('from=column+1;', body)
        combo = CODE[CODE.index('private void EditDeclarationTickCombo('):CODE.index('private void TickDeclarationImport(')]
        self.assertNotIn('current<0&&current!=planned', combo)
        self.assertLess(combo.index('if(current!=planned&&(mask&4)==0){'), combo.index('ListBox popup=DeclarationOpenComboList(list);'))

    def test_a_rebuilt_combo_may_change_its_text_on_entry_and_the_read_back_uses_the_main_sheet_of_the_case(self):
        # Runs 46814132614 / 46814137928 (03-8 V33, code 21, entry mask 3277) and 46814135411 (stuck after four edits: N8 has no
        # sheet "01").
        body = CODE[CODE.index('private int DeclarationTickEnterByKey('):CODE.index('private void DeclarationTickCombo(')]
        self.assertNotIn('||CellText(sheet,row,column)!=before)return 21;', body)
        inspect = CODE[CODE.index('private bool InspectDeclarationTick('):CODE.index('private void ContinueDeclarationTick(')]
        self.assertIn('DeclarationTickSheet(declarationPlan.SheetNames[0].Split(\'|\')[0],out grid)', inspect)
        self.assertNotIn('DeclarationTickSheet("01"', CODE)
        for case in ('05KK-PBT-two-provinces-Q3-2026', '04GTGT-TT89-reduction-annex-M10-2026', '01TTS-partial-months-Y2025'):
            self.assertRegex(PLANS, r'case "%s":(?:case "[^"]+":)*return new HtkkDeclarationCasePlan\([^;]*?new string\[\]\{"01\|' % re.escape(case))
