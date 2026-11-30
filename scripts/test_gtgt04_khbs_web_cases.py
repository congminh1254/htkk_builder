"""Contract of the kê khai bổ sung cases of 04/GTGT (Z3 TT89 3.0.9, D4 TT80 2.7.4; HTKK 5.8.5) on the declaration KHBS driver
(htkk_gtgt04_khbs_web_cases.py, merged into htkk_ntnn_khbs_web_cases.py). Synthetic in-memory files only."""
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


m = load('htkk_ntnn_khbs_web_cases_gtgt04', 'htkk_ntnn_khbs_web_cases.py')
support = load('ntnn_khbs_test_support_gtgt04', 'ntnn_khbs_test_support.py')
sm = support.pin(load('htkk_ntnn_khbs_web_cases_gtgt04_pinned', 'htkk_ntnn_khbs_web_cases.py'))
registry = load('htkk_native_cases_gtgt04', 'htkk_native_cases.py')
Z3_INCREASE, Z3_DECREASE, Z3_LAN2, Z3_Q4, Z3_ANNEX = ('04GTGT-TT89-khbs-increase-M10-2026', '04GTGT-TT89-khbs-decrease-M10-2026', '04GTGT-TT89-khbs-lan2-increase-M10-2026',
                                                     '04GTGT-TT89-khbs-increase-Q4-2026', '04GTGT-TT89-khbs-annex-M10-2026')
D4_INCREASE, D4_DECREASE = '04GTGT-TT80-khbs-increase-M09-2026', '04GTGT-TT80-khbs-decrease-Q3-2026'
CASES = (Z3_INCREASE, Z3_DECREASE, Z3_LAN2, Z3_Q4, Z3_ANNEX, D4_INCREASE, D4_DECREASE)


def manifest(case_id, module):
    c = module.CASES[case_id]
    prior = {'priorBytes': c['prior'][0], 'priorXmlSha256': c['prior'][1]} if c['prior'] else {}
    return dict(module.manifest_fields(case_id), sourceCommit='0' * 40, producerSha256='1' * 64, bytes=c['web'][0], xmlSha256=c['web'][1],
                originalBytes=c['original'][0], originalXmlSha256=c['original'][1], **prior)


class Gtgt04KhbsWebCases(unittest.TestCase):
    def test_seven_cases_merged_with_their_own_producer_menus_periods_and_oracle(self):
        self.assertEqual(m.GTGT04_CASES, CASES)
        self.assertEqual((m.MENUS['Z3'], m.MENUS['D4']), (('2035', '3.0.9'), ('847', '2.7.4')))
        self.assertEqual(m.PERIODS['Z3'], ('M', '10/2026', '01/10/2026', '31/10/2026'))
        self.assertEqual(m.PERIODS['D4'], ('M', '09/2026', '01/09/2026', '30/09/2026'))
        self.assertEqual(m.period_of(m.CASES[Z3_Q4]), ('Q', '4/2026', '01/10/2026', '31/12/2026'))
        self.assertEqual(m.period_of(m.CASES[D4_DECREASE]), ('Q', '3/2026', '01/07/2026', '30/09/2026'))
        for case_id in CASES:
            c = m.CASES[case_id]
            self.assertEqual((m.producer(case_id), m.manifest_fields(case_id)['exporter'], m.manifest_fields(case_id)['htkkVersion']),
                             ('scripts/generate-htkk-web-gtgt04-khbs-reference.mjs', 'lib/htkk-gtgt04-khbs.ts', '5.8.5'))
            self.assertEqual(c['khbsParts'], ('PL01_KHBS', 'PL01_1_KHBS'))
            self.assertEqual(c['annexParts'], ('PL_NQ204_GTGT',) if case_id == Z3_ANNEX else ())
            self.assertEqual(m.names(case_id), (m.ORIGINAL_NAME,) + ((m.PRIOR_NAME,) if case_id == Z3_LAN2 else ()) + (m.WEB_NAME, m.MANIFEST_NAME))
            self.assertEqual(m.input_mode(case_id), 'khbs-web-xml-import-tick-reexport' if case_id == Z3_ANNEX else 'khbs-web-xml-import-reexport')
            self.assertTrue(m.khbs_summary(case_id))
            self.assertEqual(m.validate_manifest(manifest(case_id, m))['caseId'], case_id)
            self.assertTrue({'0029', '04/GTGT', '1701'} <= m.catalogue_texts(case_id, [], frozenset()))
        # The lần 2 case builds on the increase: its prior is the increase web file, byte for byte.
        self.assertEqual((m.CASES[Z3_LAN2]['soLan'], m.CASES[Z3_LAN2]['prior']), (2, m.CASES[Z3_INCREASE]['web']))
        self.assertEqual([m.CASES[c]['expected']['ct10'] for c in CASES], ['500000', '-500000', '300000', '1000000', '212347', '600000', '-200000'])
        self.assertEqual([(m.CASES[c]['expected']['ct3a_2'], m.CASES[c]['expected']['ct3b']) for c in (D4_INCREASE, D4_DECREASE)], [('24', '4320'), ('14', '-840')])
        self.assertEqual(m.CASES[D4_DECREASE]['expected']['rows'][0], '[21]')
        self.assertEqual([m.tax_leaf_count(c) for c in CASES], [229, 242, 229, 229, 262, 205, 218])

    def test_pinned_synthetic_files_validate(self):
        for case_id in CASES:
            files = support.files(sm, case_id)
            self.assertEqual(sm.validate_files(files, manifest(case_id, sm))['amendmentLeafTarget'], sm.CASES[case_id]['leafTarget'])
            self.assertEqual(b'PL_NQ204_GTGT' in files[sm.WEB_NAME], case_id == Z3_ANNEX)
            self.assertEqual(b'PL_NQ204_GTGT' in files[sm.ORIGINAL_NAME], case_id == Z3_ANNEX)

    def test_registered_as_observation_cases_on_585(self):
        adapters = {Z3_LAN2: '04-gtgt-tt89-3.0.9-khbs-lan2', Z3_ANNEX: '04-gtgt-tt89-3.0.9-khbs-pl011', D4_INCREASE: '04-gtgt-tt80-2.7.4-khbs', D4_DECREASE: '04-gtgt-tt80-2.7.4-khbs'}
        for case_id in CASES:
            row = registry.CASES[case_id]
            self.assertIs(row['releaseGate'], False)
            self.assertNotIn('notBefore', row)
            self.assertEqual((registry.htkk_version(case_id), registry.driver(case_id)), ('5.8.5', 'declaration-amendment-khbs-inspect'))
            self.assertEqual(row['adapterId'], adapters.get(case_id, '04-gtgt-tt89-3.0.9-khbs'))
            self.assertEqual(row['unit']['annexes'], ['01-1'] if case_id == Z3_ANNEX else [])
            self.assertEqual(row['unit']['amendmentOrder'], 2 if case_id == Z3_LAN2 else 1)
            self.assertEqual(row['format'], m.manifest_fields(case_id)['format'])
        self.assertTrue(set(CASES) <= set(registry.NTNN_KHBS_CASES))
        self.assertEqual(set(CASES) & set(registry.NTNN_KHBS_TICK_CASES), {Z3_ANNEX})
        self.assertFalse(set(CASES) & set(registry.NTNN_KHBS_NO_SUMMARY_CASES))
        self.assertFalse(set(CASES) & set(registry.KHBS_CASES))

    def test_input_mode_is_the_one_the_harness_records(self):
        # probe-htkk-windows.ps1 writes khbs-web-xml-import-tick-reexport for every case of $HtkkNtnnKhbsTickCases (a 'tick' adapter)
        # and the publisher requires the contract's inputMode to equal it; the annex case was rejected as PROVENANCE when they differed.
        probe = (ROOT / 'probe-htkk-windows.ps1').read_text(encoding='utf-8')
        self.assertIn("elseif($declarationTickCase){'khbs-web-xml-import-tick-reexport'}else{'khbs-web-xml-import-reexport'}", probe)
        for case_id in registry.NTNN_KHBS_CASES:
            if m.input_mode(case_id) == 'khbs-original-entry-export':
                continue
            tick = case_id in registry.NTNN_KHBS_TICK_CASES
            self.assertEqual(m.input_mode(case_id), 'khbs-web-xml-import-tick-reexport' if tick else 'khbs-web-xml-import-reexport', case_id)

    def test_case_plans(self):
        plans = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
        ids = set(re.findall('"([^"]+)"', re.search(r'KhbsCaseIds=new string\[\]\{(.*?)\};', plans, re.S).group(1)))
        self.assertTrue(set(CASES) <= ids)
        body = plans[plans.index('private static HtkkDeclarationCasePlan Gtgt04KhbsPlan('):]
        body = body[:body.index('\n }\n')]
        self.assertIn('int leaves=caseId=="%s"?%d:caseId=="%s"?%d:%d;' % (Z3_DECREASE, m.tax_leaf_count(Z3_DECREASE) + 4, Z3_ANNEX, m.tax_leaf_count(Z3_ANNEX) + 4, m.tax_leaf_count(Z3_INCREASE) + 4), body)
        self.assertEqual(m.tax_leaf_count(Z3_LAN2), m.tax_leaf_count(Z3_INCREASE))
        self.assertEqual(m.tax_leaf_count(Z3_Q4), m.tax_leaf_count(Z3_INCREASE))
        self.assertIn('q3?%d:%d' % (m.tax_leaf_count(D4_DECREASE) + 4, m.tax_leaf_count(D4_INCREASE) + 4), body)
        self.assertIn('"Validate/KHBS_04_GTGT_TT89_309.xsd","892ea146bdd43257013383ad2976a5d07194d1e4c2ccda8eead1a9779806cf2e",TKhaiThueDbhc,TKhaiThueDbhcSha256', body)
        self.assertIn('"Validate/KHBS_04_GTGT_TT80_274.xsd","4d6bdb0f3de5027a7c616e6d605708bde2e13560fa6fd28802867710313e31a2",TKhaiThue,TKhaiThueSha256', body)
        self.assertIn('new string[]{"101","101_1","Z3"}', body)
        self.assertIn('new string[]{"101","101_1","D4"}', body)
        self.assertIn('annex?new string[]{"01|Tờ khai","01_2|PL 204/2025/QH15"}', body)
        for case_id in CASES:
            self.assertIn('case "%s":' % case_id, plans)
        self.assertRegex(plans, r'KhbsSoLan\(string caseId\)\{return [^;]*caseId=="%s"\|\|' % Z3_LAN2)
        self.assertIn('caseId=="%s"?ImportTick("04GTGT-TT89-reduction-annex-M10-2026")' % Z3_ANNEX, plans)
        # A 04/GTGT KHBS case is never in the "add an annex" list (round 0 keeps the case's annexes).
        self.assertNotRegex(plans, r'KhbsAnnexAddedCaseIds=new string\[\]\{[^}]*04GTGT')


if __name__ == '__main__':
    unittest.main()
