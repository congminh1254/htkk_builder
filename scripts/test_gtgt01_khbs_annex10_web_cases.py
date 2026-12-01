"""Contract of the kê khai bổ sung cases of 01/GTGT TT80 (D1 2.8.3, HTKK 5.8.2) with phụ lục 01-10/GTGT on the declaration KHBS
driver (htkk_gtgt01_khbs_annex10_web_cases.py, merged into htkk_ntnn_khbs_web_cases.py). Synthetic in-memory files only."""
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


m = load('htkk_ntnn_khbs_web_cases_annex10', 'htkk_ntnn_khbs_web_cases.py')
d1 = load('htkk_gtgt01_khbs_annex10_web_cases_test', 'htkk_gtgt01_khbs_annex10_web_cases.py')
support = load('ntnn_khbs_test_support_annex10', 'ntnn_khbs_test_support.py')
sm = support.pin(load('htkk_ntnn_khbs_web_cases_annex10_pinned', 'htkk_ntnn_khbs_web_cases.py'))
registry = load('htkk_native_cases_annex10', 'htkk_native_cases.py')
INCREASE, QUARTER, ADD = '01GTGT-khbs-annex10-increase-M10-2026', '01GTGT-khbs-annex10-Q3-2026', '01GTGT-khbs-add-annex10-M10-2026'
CASES = (INCREASE, QUARTER, ADD)


def manifest(case_id, module):
    c = module.CASES[case_id]
    return dict(module.manifest_fields(case_id), sourceCommit='0' * 40, producerSha256='1' * 64, bytes=c['web'][0], xmlSha256=c['web'][1],
                originalBytes=c['original'][0], originalXmlSha256=c['original'][1])


class Gtgt01KhbsAnnex10WebCases(unittest.TestCase):
    def test_three_cases_merged_with_their_own_producer_menu_period_and_oracle(self):
        # The three 01-10 cases, then the W2 observation cases merged through this module (test_gtgt01_khbs_w2_web_cases.py).
        self.assertEqual(m.GTGT01_ANNEX10_CASES[:3], CASES)
        self.assertEqual(m.GTGT01_ANNEX10_CASES[3:], ('01GTGT-khbs-ct21-on-to-sale-M10-2026', '01GTGT-khbs-annex12-remove-M10-2026', '01GTGT-khbs-annex12-only-M10-2026'))
        self.assertEqual(m.MENUS['D1'], ('842', '2.8.3'))
        self.assertEqual(m.PERIODS['D1'], ('M', '10/2026', '01/10/2026', '31/10/2026'))
        self.assertEqual(m.period_of(m.CASES[QUARTER]), ('Q', '3/2026', '01/07/2026', '30/09/2026'))
        for case_id in CASES:
            c = m.CASES[case_id]
            self.assertEqual((m.producer(case_id), m.manifest_fields(case_id)['exporter'], m.manifest_fields(case_id)['htkkVersion']),
                             ('scripts/generate-htkk-web-gtgt01-khbs-annex10-reference.mjs', 'lib/htkk-gtgt01-khbs-annex10.ts', '5.8.2'))
            self.assertEqual((c['annexParts'], c['khbsParts'], c['soLan'], c['prior']), (('PL_NQ142_GTGT',), ('PL01_KHBS', 'PL01_1_KHBS'), 1, None))
            self.assertEqual(m.names(case_id), (m.ORIGINAL_NAME, m.WEB_NAME, m.MANIFEST_NAME))
            self.assertEqual(m.input_mode(case_id), 'khbs-web-xml-import-reexport')
            self.assertTrue(m.khbs_summary(case_id))
            self.assertEqual(m.validate_manifest(manifest(case_id, m))['caseId'], case_id)
            self.assertIn('PL 142/2024/QH15-174/2024/QH15-204/2025/QH15', m.catalogue_texts(case_id, [], frozenset()))
        self.assertEqual(m.CASES[ADD]['originalAnnexParts'], ())
        self.assertEqual(m.CASES[ADD]['expected']['annexRows'], ['(3)', '(4)', '(3)', '(6)', '[09]'])
        self.assertEqual(m.CASES[INCREASE]['expected']['annexRows'], ['(3)', '(6)', '[09]'])
        self.assertEqual((m.CASES[QUARTER]['expected']['ct3a_2'], m.CASES[QUARTER]['expected']['ct3b']), ('14', '16800'))
        self.assertEqual([m.tax_leaf_count(c) for c in CASES], [329, 329, 311])

    def test_pinned_synthetic_files_validate(self):
        for case_id in CASES:
            files = support.files(sm, case_id)
            self.assertEqual(sm.validate_files(files, manifest(case_id, sm))['amendmentLeafTarget'], sm.CASES[case_id]['leafTarget'])
            self.assertEqual(b'PL_NQ142_GTGT' in files[sm.ORIGINAL_NAME], case_id != ADD)
            self.assertIn(b'PL_NQ142_GTGT', files[sm.WEB_NAME])

    def test_registered_as_observation_cases_on_582(self):
        for case_id in CASES:
            row = registry.CASES[case_id]
            self.assertIs(row['releaseGate'], False)
            self.assertNotIn('notBefore', row)
            self.assertEqual((registry.htkk_version(case_id), registry.driver(case_id)), ('5.8.2', 'declaration-amendment-khbs-inspect'))
            self.assertEqual(row['adapterId'], '01-gtgt-2.8.3-khbs-annex10-decl-add' if case_id == ADD else '01-gtgt-2.8.3-khbs-annex10-decl')
            self.assertEqual(row['unit']['annexes'], ['01_10'])
            self.assertEqual(row['format'], m.manifest_fields(case_id)['format'])
        self.assertTrue(set(CASES) <= set(registry.NTNN_KHBS_CASES))
        self.assertFalse(set(CASES) & set(registry.KHBS_CASES))

    def test_case_plans(self):
        plans = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
        ids = set(re.findall('"([^"]+)"', re.search(r'KhbsCaseIds=new string\[\]\{(.*?)\};', plans, re.S).group(1)))
        self.assertTrue(set(CASES) <= ids)
        body = plans[plans.index('private static HtkkDeclarationCasePlan Gtgt01KhbsAnnex10Plan('):]
        body = body[:body.index('\n }\n')]
        self.assertIn('int leaves=caseId=="%s"?%d:%d;' % (ADD, m.tax_leaf_count(ADD) + 4, m.tax_leaf_count(INCREASE) + 4), body)
        self.assertIn('"Validate/KHBS_01_GTGT_TT80_283.xsd","b0fcb96663749e897839db2c9c224c45b4f2ed779be508e1bf9f9a2f82daf76f",TKhaiThue,TKhaiThueSha256', body)
        self.assertIn('new string[]{"101","101_1","D1"}', body)
        self.assertRegex(plans, r'KhbsAnnexAddedCaseIds=new string\[\]\{[^}]*"%s"' % ADD)
        for case_id in CASES:
            self.assertIn('case "%s":' % case_id, plans)
        self.assertNotRegex(plans, r'KhbsSoLan\(string caseId\)\{return [^;]*01GTGT-khbs-(add-)?annex10-')


if __name__ == '__main__':
    unittest.main()
