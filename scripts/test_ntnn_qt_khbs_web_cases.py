"""Contract of the kê khai bổ sung cases of the 02/NTNN, 04/NTNN quyết toán (C9 TT80 2.5.1, X9 TT89 3.0.9, D6 TT80 3.0.8, Y1 TT89 3.0.9;
HTKK 5.8.5) on the declaration KHBS driver (htkk_ntnn_qt_khbs_web_cases.py, merged into htkk_ntnn_khbs_web_cases.py). Synthetic
in-memory files only."""
import importlib.util
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


m = load('htkk_ntnn_khbs_web_cases_ntnn_qt', 'htkk_ntnn_khbs_web_cases.py')
support = load('ntnn_khbs_test_support_ntnn_qt', 'ntnn_khbs_test_support.py')
sm = support.pin(load('htkk_ntnn_khbs_web_cases_ntnn_qt_pinned', 'htkk_ntnn_khbs_web_cases.py'))
registry = load('htkk_native_cases_ntnn_qt', 'htkk_native_cases.py')
C9, X9, D6, Y1 = ('02NTNN-TT80-khbs-increase-to-31-08-2026', '02NTNN-TT89-khbs-decrease-to-07-10-2026', '04NTNN-TT80-khbs-increase-to-31-08-2026',
                  '04NTNN-TT89-khbs-decrease-to-07-10-2026')
CASES = (C9, X9, D6, Y1)
MENU = {C9: 'C9', X9: 'X9', D6: 'D6', Y1: 'Y1'}
ANNEX_PARTS = {C9: ('PL02_1_NTNN', 'PL02_2_NTNN'), X9: ('PL02_1_NTNN', 'PL02_2_NTNN'), D6: ('PL02_2_NTNN',), Y1: ('PL02_2_NTNN',)}
ADAPTERS = {C9: '02-ntnn-tt80-2.5.1-khbs', X9: '02-ntnn-tt89-3.0.9-khbs', D6: '04-ntnn-tt80-3.0.8-khbs', Y1: '04-ntnn-tt89-3.0.9-khbs'}
TT80, TT89 = ('Y', '2026', '01/01/2026', '31/08/2026'), ('Y', '2026', '01/07/2026', '07/10/2026')


def manifest(case_id, module):
    c = module.CASES[case_id]
    return dict(module.manifest_fields(case_id), sourceCommit='0' * 40, producerSha256='1' * 64, bytes=c['web'][0], xmlSha256=c['web'][1],
                originalBytes=c['original'][0], originalXmlSha256=c['original'][1])


class NtnnQtKhbsWebCases(unittest.TestCase):
    def test_four_cases_merged_with_their_own_producer_menus_periods_and_oracle(self):
        self.assertEqual(m.NTNN_QT_CASES, CASES)
        self.assertEqual([m.MENUS[k] for k in ('C9', 'X9', 'D6', 'Y1')], [('921', '2.5.1'), ('2013', '3.0.9'), ('922', '3.0.8'), ('2015', '3.0.9')])
        self.assertEqual([m.PERIODS[k] for k in ('C9', 'X9', 'D6', 'Y1')], [TT80, TT89, TT80, TT89])
        for case_id in CASES:
            c = m.CASES[case_id]
            self.assertEqual(c['menuId'], MENU[case_id])
            self.assertEqual(m.period_of(c), TT80 if case_id in (C9, D6) else TT89)
            self.assertEqual((m.producer(case_id), m.manifest_fields(case_id)['exporter'], m.manifest_fields(case_id)['htkkVersion']),
                             ('scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs', 'lib/htkk-ntnn-qt-khbs.ts', '5.8.5'))
            self.assertEqual((c['khbsParts'], c['annexParts'], c['soLan'], c['prior']), (('PL01_KHBS', 'PL01_1_KHBS'), ANNEX_PARTS[case_id], 1, None))
            self.assertNotIn('originalAnnexParts', c)
            self.assertNotIn('fixedDate', c)
            self.assertEqual(m.names(case_id), (m.ORIGINAL_NAME, m.WEB_NAME, m.MANIFEST_NAME))
            self.assertEqual(m.input_mode(case_id), 'khbs-web-xml-import-reexport')
            self.assertTrue(m.khbs_summary(case_id))
            self.assertEqual(m.validate_manifest(manifest(case_id, m))['caseId'], case_id)
            self.assertTrue({'1052', '(5.4)', '(5.5)'} <= m.catalogue_texts(case_id, [], frozenset()))
        # Tax chênh lệch items with LoaiThue 0: C9 (5b.5) 1052, X9 (5a.5) 1701, D6 / Y1 (5.5) 1052; GetHanNopToKhai D_D = đến ngày + 45.
        self.assertEqual([m.CASES[c]['expected']['subitems'] for c in CASES], [[['1052', '4000000']], [['1701', '-5000000']], [['1052', '10000000']], [['1052', '-5000000']]])
        self.assertEqual([(m.CASES[c]['expected']['ct3a_2'], m.CASES[c]['expected']['ct3b']) for c in CASES], [('29', '34800'), ('0', '0'), ('29', '87000'), ('0', '0')])
        self.assertEqual(m.CASES[X9]['expected']['rows'], ['(5.4)', '(5.5)', '(5a.4)', '(5a.5)', '(7)', '(8)', '(8a)'])
        self.assertTrue({'0070', '02/NTNN'} <= m.catalogue_texts(C9, [], frozenset()) and {'0071', '04/NTNN'} <= m.catalogue_texts(Y1, [], frozenset()))
        self.assertEqual([m.tax_leaf_count(c) for c in CASES], [270, 280, 195, 208])

    def test_pinned_synthetic_files_validate(self):
        for case_id in CASES:
            files = support.files(sm, case_id)
            self.assertEqual(sm.validate_files(files, manifest(case_id, sm))['amendmentLeafTarget'], sm.CASES[case_id]['leafTarget'])
            for name in (sm.ORIGINAL_NAME, sm.WEB_NAME):
                self.assertEqual(b'PL02_1_NTNN' in files[name], case_id in (C9, X9))
                self.assertIn(b'PL02_2_NTNN', files[name])
                self.assertIn(b'<kieuKy>Y</kieuKy>', files[name])

    def test_registered_as_observation_cases_on_585(self):
        for case_id in CASES:
            row = registry.CASES[case_id]
            self.assertIs(row['releaseGate'], False)
            self.assertNotIn('notBefore', row)
            self.assertEqual((registry.htkk_version(case_id), registry.driver(case_id)), ('5.8.5', 'declaration-amendment-khbs-inspect'))
            self.assertEqual(row['adapterId'], ADAPTERS[case_id])
            unit = {'menuId': MENU[case_id], 'adapterVersion': m.MENUS[MENU[case_id]][1], 'periodType': 'range',
                    'periodValue': '01/01/2026-31/08/2026' if case_id in (C9, D6) else '01/07/2026-07/10/2026', 'activityCode': '00',
                    'annexes': ['01-1', '01-2'] if case_id in (C9, X9) else ['01-1'], 'amendmentOrder': 1}
            self.assertEqual(row['unit'], unit)
            self.assertEqual(row['format'], m.manifest_fields(case_id)['format'])
            self.assertEqual(registry.TRUSTED_ADAPTERS[ADAPTERS[case_id]]['producer'], 'scripts/generate-htkk-web-ntnn-qt-khbs-reference.mjs')
        self.assertTrue(set(CASES) <= set(registry.NTNN_KHBS_CASES))
        self.assertFalse(set(CASES) & set(registry.NTNN_KHBS_TICK_CASES))
        self.assertFalse(set(CASES) & set(registry.NTNN_KHBS_NO_SUMMARY_CASES))
        self.assertFalse(set(CASES) & set(registry.KHBS_CASES))
        self.assertFalse(set(CASES) & set(registry.GEOGRAPHY_CASES))

    def test_case_plans(self):
        plans = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
        ids = set(re.findall('"([^"]+)"', re.search(r'KhbsCaseIds=new string\[\]\{(.*?)\};', plans, re.S).group(1)))
        self.assertTrue(set(CASES) <= ids)
        added = re.search(r'KhbsAnnexAddedCaseIds=new string\[\]\{(.*?)\};', plans).group(1)
        self.assertFalse(set(CASES) & set(re.findall('"([^"]+)"', added)))
        body = plans[plans.index('private static HtkkDeclarationCasePlan NtnnQtKhbsPlan('):]
        body = body[:body.index('\n }\n')]
        for case_id, (menu, version, ma, cls, chain, frm, to, schema, sha, base) in {
                C9: ('C9', '2.5.1', '921', 'Ntnn02TT80Nckt251', 'C9', '01/01/2026', '31/08/2026', 'KHBS_02_NTNN_TT80_251', '3e2af69e221bf19b1eccba093c52c5ef6ba266953ded46cef4cd0c7e8b73a3da', 'TKhaiThue,TKhaiThueSha256'),
                X9: ('X9', '3.0.9', '2013', 'Ntnn02TT89Nckt309', 'X9', '01/07/2026', '07/10/2026', 'KHBS_02_NTNN_TT89_309', '331d2fd86610bee91330f10d8c104e2849c8240d5bdcbb14bf68bed0e5798e26', 'TKhaiThueDbhc,TKhaiThueDbhcSha256'),
                D6: ('D6', '3.0.8', '922', 'Ntnn04TT80Nckt308', 'D6', '01/01/2026', '31/08/2026', 'KHBS_04_NTNN_TT80_308', '0253c074c870a4c031de6cdaabf32c22e7af13c34be43d80126d2c60bd6f2de2', 'TKhaiThue,TKhaiThueSha256'),
                Y1: ('Y1', '3.0.9', '2015', 'Ntnn04TT89Nckt309', 'Y1', '01/07/2026', '07/10/2026', 'KHBS_04_NTNN_TT89_309', '88bac62d8044eed2c4f390194f74c81f4801aa7d29b6f668249b59a1efb2c358', 'TKhaiThueDbhc,TKhaiThueDbhcSha256')}.items():
            self.assertIn('case "%s":return new HtkkDeclarationCasePlan(caseId,"%s","%s","%s","%s",new string[]{"101","101_8","%s"},"range","22","2026","","%s","%s",false,' % (case_id, menu, version, ma, cls, chain, frm, to), body)
            self.assertIn('"Validate/%s.xsd","%s",%s,WorkbookService,%d,new string[0],new string[0]);' % (schema, sha, base, m.tax_leaf_count(case_id) + 4), body)
            # The case switch sends the case to KhbsPlan, and NtnnQtKhbsPlan has its own case label.
            self.assertEqual(plans.count('case "%s":' % case_id), 2)
            self.assertNotRegex(plans, r'KhbsSoLan\(string caseId\)\{return [^;]*caseId=="%s"' % case_id)
        self.assertEqual(body.count('new string[]{"02-1/NTNN","02-2/NTNN"},new string[]{"01|Tờ khai","01-1|02-1/NTNN","01-2|02-2/NTNN"}'), 2)
        self.assertEqual(body.count('new string[]{"02-2/NTNN"},new string[]{"01|Tờ khai","01-2|02-2/NTNN"}'), 2)
        self.assertIn('return NtnnQtKhbsPlan(caseId);', plans)


if __name__ == '__main__':
    unittest.main()
