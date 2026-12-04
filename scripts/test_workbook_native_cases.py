"""Offline contract for the 03/TNDN and BCTC candidate cases; no network or native run."""
import hashlib, importlib.util, json, pathlib, unittest
ROOT = pathlib.Path(__file__).parent
def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file); module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module
w = load('workbook_native_cases_test', 'htkk_workbook_native_cases.py')
registry = load('native_cases_registry_test', 'htkk_native_cases.py')
# Pinned to htkk_web data/htkk-workbook-native-cases.json (work/tndn03-native-diff).
WEB_SHA256 = 'b1244004ea9c9f3ce323c41630ebaea819b2f60cee29530f0c9f9cd55593a417'

class WorkbookNativeCases(unittest.TestCase):
    def plan(self): return json.loads(w.PLAN_FILE.read_text(encoding='utf-8'))
    def rejects(self, mutate, reason=None):
        value = self.plan(); mutate(value)
        with self.assertRaises(ValueError) as caught: w.validate(json.dumps(value, ensure_ascii=False).encode())
        if reason: self.assertEqual(str(caught.exception), reason)
    def test_copy_is_the_reviewed_web_plan(self):
        self.assertEqual(hashlib.sha256(w.PLAN_FILE.read_bytes()).hexdigest(), WEB_SHA256)
        self.assertEqual([c['caseId'] for c in w.PLAN['cases']], ['03TNDN-profit20-Y2025', '03TNDN-loss-c3b-Y2025', 'BCTC133-B01a-basic-Y2025', 'BCTC200-LT-basic-Y2025'])
    def test_not_dispatchable_until_a_driver_exists(self):
        self.assertFalse(w.PLAN['driverImplemented'])
        # The design plan stays design-only; three of its cases are promoted separately through
        # the reviewed declaration driver (releaseGate false), the C3b loss case is not.
        promoted = set(c['caseId'] for c in w.PLAN['cases']) & set(registry.CASES)
        self.assertEqual(promoted, {'03TNDN-profit20-Y2025', 'BCTC133-B01a-basic-Y2025', 'BCTC200-LT-basic-Y2025'})
        for case in promoted: self.assertEqual(registry.driver(case), 'declaration-web-import-inspect'); self.assertIs(registry.CASES[case]['releaseGate'], False)
        workflow = (ROOT.parent / '.github/workflows/probe-htkk-windows.yml').read_text(encoding='utf-8')
        self.assertNotIn('03TNDN-loss-c3b-Y2025', workflow)
        # The expected-refusal adapter of D1 (period-refusal-observe, no sheet opened) runs on the declaration driver too.
        # D1 runs on its own drivers, and on the declaration KHBS driver only with phụ lục 01-10/GTGT (htkk_gtgt01_khbs_annex10_web_cases.py).
        d1_declaration_khbs = ('01-gtgt-2.8.3-khbs-annex10-decl', '01-gtgt-2.8.3-khbs-annex10-decl-add', '01-gtgt-2.8.3-khbs-w2-decl')
        self.assertTrue(all((a['menuId'] == 'D1') == (a['driver'] in ('gtgt-web-import-inspect', 'gtgt-amendment-khbs-inspect') or a['adapterId'] in d1_declaration_khbs or a['adapterId'] == '01-gtgt-2.8.3-period-refusal') for a in registry.ADAPTERS.values()))
        self.assertTrue(all(registry.ADAPTERS[a]['driver'] == 'declaration-amendment-khbs-inspect' for a in d1_declaration_khbs))
        self.assertEqual(registry.TRUSTED_ADAPTERS['01-gtgt-2.8.3-period-refusal']['mode'], registry.REFUSAL_MODE)
        # The năm 2026 plan (HTKK 5.8.5) is promoted whole, on the same driver, never as a gate.
        y2026 = {c['caseId'] for c in w.PLAN_Y2026['cases']}
        self.assertEqual(y2026 & set(registry.CASES), y2026)
        for case in y2026: self.assertEqual(registry.driver(case), 'declaration-web-import-inspect'); self.assertEqual(registry.htkk_version(case), '5.8.5'); self.assertIs(registry.CASES[case]['releaseGate'], False)
    def test_gates_and_synthetic_identity(self):
        self.rejects(lambda v: v.update(driverImplemented=True), 'WORKBOOK_CASE_GATE')
        self.rejects(lambda v: v.update(nativeQualified=True), 'WORKBOOK_CASE_GATE')
        self.rejects(lambda v: v['header'].update(taxId='0100109106'), 'WORKBOOK_CASE_PRIVACY')
        self.rejects(lambda v: v['cases'][3]['overrides']['01'].update(F251='Nguyễn Văn Thật'), 'WORKBOOK_CASE_PRIVACY')
        self.rejects(lambda v: v['cases'][0]['overrides']['03'].update(O38='1.5'), 'WORKBOOK_CASE_PRIVACY')
    def test_menu_unit_period_and_appendices(self):
        self.rejects(lambda v: v['cases'][0].update(menuId='D1'), 'WORKBOOK_CASE_MENU')
        self.rejects(lambda v: v['cases'][0].update(xmlVersion='2.9.2'))
        self.rejects(lambda v: v['cases'][0]['period'].update(year=2027), 'WORKBOOK_CASE_PERIOD')
        self.rejects(lambda v: v['cases'][0].update(selected=['03-6']))
        self.rejects(lambda v: v['cases'][2].update(selected=['01-4']), 'WORKBOOK_CASE_0485')
        self.rejects(lambda v: v['cases'][2].update(selected=['01-1']), 'WORKBOOK_CASE_0485')
        self.rejects(lambda v: v['cases'][0]['overrides']['03'].update(G14='C11'), 'WORKBOOK_CASE_PRIVACY')
        self.rejects(lambda v: v['cases'][0]['expected'].update({'HSoThueDTu/HSoKhaiThue/TTinChung/x': '1'}))
        self.rejects(lambda v: v.update(cases=[c for c in v['cases'] if c['caseId'] != '03TNDN-loss-c3b-Y2025']), 'WORKBOOK_CASE_COVERAGE')
        self.rejects(lambda v: v.update(extra=1))
        with self.assertRaises(ValueError): w.validate(b'{"format":"a","format":"b"}')
    def test_rate_plan_copy_is_the_reviewed_web_plan_on_the_582_oracle(self):
        # Pinned to htkk_web data/htkk-workbook-native-cases-582.json (work/tndn-rates): 03/TNDN C7 rate 15 and 17 percent.
        self.assertEqual(hashlib.sha256(w.PLAN_582_FILE.read_bytes()).hexdigest(), '08601c0aa4e639e30600aa85b429db46445673f6b2ca30e87b680e1a16650ab1')
        self.assertEqual([(c['caseId'], c['overrides']['03']['C66']) for c in w.PLAN_582['cases']], [('03TNDN-rate15-Y2025', '15'), ('03TNDN-rate17-Y2025', '17')])
        for case in ('03TNDN-rate15-Y2025', '03TNDN-rate17-Y2025'):
            self.assertEqual(registry.htkk_version(case), '5.8.2'); self.assertEqual(registry.driver(case), 'declaration-web-import-inspect')
            self.assertIs(registry.CASES[case]['releaseGate'], False); self.assertEqual(registry.CASES[case]['adapterId'], '03-tndn-2.9.4')
        raw = w.PLAN_582_FILE.read_bytes()
        def rejects(mutate, reason=None):
            value = json.loads(raw); mutate(value)
            with self.assertRaises(ValueError) as caught: w.validate(json.dumps(value, ensure_ascii=False).encode(), '5.8.2')
            if reason: self.assertEqual(str(caught.exception), reason)
        rejects(lambda v: v['cases'][0]['overrides']['03'].update(C66='20'), 'WORKBOOK_CASE_RATE')
        rejects(lambda v: v['cases'][0]['overrides']['03'].update(C66='25'), 'WORKBOOK_CASE_RATE')
        rejects(lambda v: v['cases'][0]['overrides']['03'].pop('C66'), 'WORKBOOK_CASE_RATE')
        rejects(lambda v: v['cases'][0]['expected'].update({w.RATE_PATH + 'thueSuat': '17'}), 'WORKBOOK_CASE_RATE')
        rejects(lambda v: v['cases'][1]['expected'].update({w.RATE_PATH + 'tenThueSuat': w.RATE_NAMES['15']}), 'WORKBOOK_CASE_RATE')
        rejects(lambda v: v['cases'][1]['overrides']['03'].update(C66='15'), 'WORKBOOK_CASE_RATE')
        rejects(lambda v: v.update(cases=v['cases'][:1]), 'WORKBOOK_CASE_COVERAGE')
        rejects(lambda v: v['cases'][0]['period'].update(year=2024), 'WORKBOOK_CASE_PERIOD')
        rejects(lambda v: v['header'].update(taxId='0100109106'), 'WORKBOOK_CASE_PRIVACY')
        rejects(lambda v: v.update(htkkVersion='5.8.1'))
        # The 5.8.1 design plan may not choose a rate at all.
        value = json.loads(w.PLAN_FILE.read_bytes()); value['cases'][0]['overrides']['03']['C66'] = '15'
        with self.assertRaises(ValueError) as caught: w.validate(json.dumps(value, ensure_ascii=False).encode())
        self.assertEqual(str(caught.exception), 'WORKBOOK_CASE_RATE')

    def test_tt99_plan_copy_is_the_reviewed_web_plan_on_the_585_oracle(self):
        # Pinned to htkk_web data/htkk-workbook-native-cases-tt99.json (work/w7): BCTC năm TT99/2025 (U9), going-concern branch.
        self.assertEqual(hashlib.sha256(w.PLAN_TT99_FILE.read_bytes()).hexdigest(), '8f6d80309e88ee057344ec56cd54af8118deaa1a0ef40e42387bbf9477d78e24')
        self.assertEqual([(c['caseId'], c['selected']) for c in w.PLAN_TT99['cases']], [('BCTC99-LT-basic-Y2026', ['01_1', '01_3']), ('BCTC99-LT-direct-Y2026', ['01_1', '01_2']), ('BCTC99-LT-capital-Y2026', ['01_1', '01_3'])])
        for case, annexes in (('BCTC99-LT-basic-Y2026', ['01-1', '01-3']), ('BCTC99-LT-direct-Y2026', ['01-1', '01-2']), ('BCTC99-LT-capital-Y2026', ['01-1', '01-3'])):
            self.assertEqual(registry.htkk_version(case), '5.8.5'); self.assertEqual(registry.driver(case), 'declaration-web-import-inspect')
            self.assertIs(registry.CASES[case]['releaseGate'], False); self.assertEqual(registry.CASES[case]['unit']['annexes'], annexes)
            self.assertEqual(registry.CASES[case]['unit']['annexes'], [w.TT99_SHEETS[s] for s in w.PLAN_TT99['cases'][[c['caseId'] for c in w.PLAN_TT99['cases']].index(case)]['selected']])
        raw = w.PLAN_TT99_FILE.read_bytes()
        def rejects(mutate, reason=None):
            value = json.loads(raw); mutate(value)
            with self.assertRaises(ValueError) as caught: w.validate(json.dumps(value, ensure_ascii=False).encode(), '5.8.5')
            if reason: self.assertEqual(str(caught.exception), reason)
        rejects(lambda v: v['cases'][0].update(selected=['01_1']), 'WORKBOOK_CASE_0478')
        rejects(lambda v: v['cases'][0].update(selected=['01_1', '01_2', '01_3']), 'WORKBOOK_CASE_0478')
        rejects(lambda v: v['cases'][0].update(selected=['01_3']), 'WORKBOOK_CASE_0478')
        rejects(lambda v: v['cases'][0]['period'].update(year=2025, fromDate='01/01/2025', toDate='31/12/2025'), 'WORKBOOK_CASE_PERIOD')
        rejects(lambda v: v['header'].update(taxId='0100109106'), 'WORKBOOK_CASE_PRIVACY')
        rejects(lambda v: v['cases'][0]['overrides']['01'].update(G383='Nguyễn Văn A'), 'WORKBOOK_CASE_PRIVACY')
        rejects(lambda v: v['cases'][0].update(menuId='78'), 'WORKBOOK_CASE_MENU')
        rejects(lambda v: v.update(htkkVersion='5.8.1'))
        # Neither the 5.8.1 nor the 5.8.2 plan may carry U9.
        value = json.loads(w.PLAN_FILE.read_bytes()); value['cases'][0]['menuId'] = 'U9'
        with self.assertRaises(ValueError) as caught: w.validate(json.dumps(value, ensure_ascii=False).encode())
        self.assertEqual(str(caught.exception), 'WORKBOOK_CASE_MENU')

    def test_tt99_klt_plan_copy_is_the_reviewed_web_plan_on_the_585_oracle(self):
        # Pinned to htkk_web data/htkk-workbook-native-cases-tt99-klt.json (work/w16): BCTC năm TT99/2025 (U9), the KL branch
        # (doanh nghiệp không đáp ứng giả định hoạt động liên tục): same menu, sheets and XML 3.0.5 as the LT plan.
        self.assertEqual(hashlib.sha256(w.PLAN_TT99_KLT_FILE.read_bytes()).hexdigest(), '76fb7eb66ebd8be78376ef71aab79e800bfc6db0e3d9446817f9ca21372bf793')
        self.assertEqual([(c['caseId'], c['selected'], c['goingConcern']) for c in w.PLAN_TT99_KLT['cases']], [('BCTC99-KLT-basic-Y2026', ['01_1', '01_3'], 'KL'), ('BCTC99-KLT-direct-Y2026', ['01_1', '01_2'], 'KL'), ('BCTC99-KLT-capital-Y2026', ['01_1', '01_3'], 'KL')])
        for case in w.TT99_KLT['caseIds']:
            self.assertEqual(registry.htkk_version(case), '5.8.5'); self.assertEqual(registry.driver(case), 'declaration-web-import-inspect')
            self.assertIs(registry.CASES[case]['releaseGate'], False); self.assertEqual(registry.CASES[case]['unit']['menuId'], 'U9')
            self.assertEqual(registry.CASES[case]['unit']['annexes'], [w.TT99_SHEETS[s] for s in w.PLAN_TT99_KLT['cases'][list(w.TT99_KLT['caseIds']).index(case)]['selected']])
        for c in w.PLAN_TT99_KLT['cases']:
            self.assertEqual({k: c['expected'][k] for k in w.TT99_KLT['flags']}, w.TT99_KLT['flags'])
        raw = w.PLAN_TT99_KLT_FILE.read_bytes()
        def rejects(mutate, reason):
            value = json.loads(raw); mutate(value)
            with self.assertRaises(ValueError) as caught: w.validate(json.dumps(value, ensure_ascii=False).encode(), '5.8.5', 'tt99klt')
            self.assertEqual(str(caught.exception), reason)
        rejects(lambda v: v['cases'][0].update(goingConcern='LT'), 'WORKBOOK_CASE_BRANCH')
        rejects(lambda v: v['cases'][0].pop('goingConcern'), 'WORKBOOK_CASE_POLICY')
        # An input in the going-concern statement (rows 50-259) is not part of the KL set.
        rejects(lambda v: v['cases'][0]['overrides']['01'].update(V60='1000'), 'WORKBOOK_CASE_BRANCH')
        rejects(lambda v: v['cases'][0]['expected'].update({'HSoThueDTu/HSoKhaiThue/CTieuTKhaiChinh/hoatDongLienTuc': 'true'}), 'WORKBOOK_CASE_BRANCH')
        rejects(lambda v: v['cases'][0].update(selected=['01_1']), 'WORKBOOK_CASE_0478')
        rejects(lambda v: v['cases'].pop(), 'WORKBOOK_CASE_COVERAGE')
        rejects(lambda v: v['header'].update(taxId='0100109106'), 'WORKBOOK_CASE_PRIVACY')
        # The LT plan may not carry the KL key, and the KL plan is not the LT one.
        value = json.loads(w.PLAN_TT99_FILE.read_bytes()); value['cases'][0]['goingConcern'] = 'KL'
        with self.assertRaises(ValueError): w.validate(json.dumps(value, ensure_ascii=False).encode(), '5.8.5', 'tt99')
        with self.assertRaises(ValueError): w.validate(w.PLAN_TT99_FILE.read_bytes(), '5.8.5', 'tt99klt')

    def test_tt133_plan_copy_is_the_reviewed_web_plan_on_the_585_oracle(self):
        # Pinned to htkk_web data/htkk-workbook-native-cases-tt133-b01b-klt.json (work/w24): BCTC TT133 B01b-DNN (A5) and B01-DNNKLT (A6),
        # XML 2.3.2, năm 2026; the năm 2026 synthetic header.
        self.assertEqual(hashlib.sha256(w.PLAN_TT133_FILE.read_bytes()).hexdigest(), '61f8393709958aa98caa928ac4022f8bd56f601d077adde4284dc583c14f9533')
        self.assertEqual([(c['caseId'], c['menuId'], c['selected']) for c in w.PLAN_TT133['cases']], [('BCTC133-B01b-basic-Y2026', 'A5', ['01-1', '01-4']), ('BCTC133-B01b-direct-Y2026', 'A5', ['01-1', '01-2', '01-4']), ('BCTC133-KLT-basic-Y2026', 'A6', ['01-1', '01-3']), ('BCTC133-KLT-direct-Y2026', 'A6', ['01-1', '01-2'])])
        self.assertEqual(w.PLAN_TT133['header'], w.Y2026['header']); self.assertEqual(w.PLAN_TT133['createdDate'], w.Y2026['createdDate'])
        for c in w.PLAN_TT133['cases']:
            case = c['caseId']
            self.assertEqual(registry.htkk_version(case), '5.8.5'); self.assertEqual(registry.driver(case), 'declaration-web-import-inspect')
            self.assertIs(registry.CASES[case]['releaseGate'], False); self.assertEqual(registry.CASES[case]['unit']['menuId'], c['menuId'])
            self.assertEqual(registry.CASES[case]['unit']['annexes'], c['selected'])
        raw = w.PLAN_TT133_FILE.read_bytes()
        def rejects(mutate, reason):
            value = json.loads(raw); mutate(value)
            with self.assertRaises(ValueError) as caught: w.validate(json.dumps(value, ensure_ascii=False).encode(), '5.8.5', 'tt133')
            self.assertEqual(str(caught.exception), reason)
        # CheckChonPlBctc: A5 needs BCKQHĐKD and BCĐTK (0485), A6 BCKQHĐKD (0486) and exactly one LCTT (0478, 0395).
        rejects(lambda v: v['cases'][0].update(selected=['01-1']), 'WORKBOOK_CASE_0485')
        rejects(lambda v: v['cases'][1].update(selected=['01-1', '01-2', '01-3', '01-4']), 'WORKBOOK_CASE_0485')
        rejects(lambda v: v['cases'][2].update(selected=['01-1']), 'WORKBOOK_CASE_0486')
        rejects(lambda v: v['cases'][3].update(selected=['01-2']), 'WORKBOOK_CASE_0486')
        # A6 has no BCĐTK sheet.
        rejects(lambda v: v['cases'][2].update(selected=['01-1', '01-3', '01-4']), 'WORKBOOK_CASE_POLICY')
        rejects(lambda v: v['cases'][0].update(menuId='A2'), 'WORKBOOK_CASE_MENU')
        rejects(lambda v: v['cases'].pop(), 'WORKBOOK_CASE_COVERAGE')
        rejects(lambda v: v['header'].update(taxId='0100109106'), 'WORKBOOK_CASE_PRIVACY')
        rejects(lambda v: v['cases'][0]['overrides']['01'].update(R41='12.5'), 'WORKBOOK_CASE_PRIVACY')
        with self.assertRaises(ValueError): w.validate(w.PLAN_Y2026_FILE.read_bytes(), '5.8.5', 'tt133')

    def test_units_follow_menu_xml(self):
        self.assertEqual({k: (u['maTKhai'], u['xmlVersion'], u['kieuKy']) for k, u in w.UNITS.items()}, {'N8': ('892', '2.9.4', '11'), 'A2': ('683', '2.3.2', '26'), '78': ('402', '2.2.6', '26')})
        self.assertEqual(w.UNITS['N8']['menuChain'], ['101', '101_2', 'N8'])

if __name__ == '__main__': unittest.main()
