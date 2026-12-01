"""Input contract of the W2 kê khai bổ sung observation cases of 01/GTGT TT80 (D1 2.8.3, HTKK 5.8.2; htkk_gtgt01_khbs_w2_web_cases.py,
merged through htkk_gtgt01_khbs_annex10_web_cases.py into htkk_ntnn_khbs_web_cases.py). Synthetic checks only; the producer files stay
private (only their sizes and SHA-256 are pinned)."""
import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


m = load('htkk_ntnn_khbs_web_cases_w2', 'htkk_ntnn_khbs_web_cases.py')
w2 = load('htkk_gtgt01_khbs_w2_web_cases_test', 'htkk_gtgt01_khbs_w2_web_cases.py')
registry = load('htkk_native_cases_w2', 'htkk_native_cases.py')
CT21, REMOVE, ONLY = '01GTGT-khbs-ct21-on-to-sale-M10-2026', '01GTGT-khbs-annex12-remove-M10-2026', '01GTGT-khbs-annex12-only-M10-2026'
CASES = (CT21, REMOVE, ONLY)


def manifest(case_id):
    c = m.CASES[case_id]
    return dict(m.manifest_fields(case_id), sourceCommit='0' * 40, producerSha256='1' * 64, bytes=c['web'][0], xmlSha256=c['web'][1],
                originalBytes=c['original'][0], originalXmlSha256=c['original'][1])


class Gtgt01KhbsW2WebCases(unittest.TestCase):
    def test_three_d1_cases_on_the_declaration_khbs_driver(self):
        self.assertEqual(tuple(w2.CASES), CASES)
        self.assertEqual(m.GTGT01_ANNEX10_CASES[-3:], CASES)
        plans = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
        for case_id in CASES:
            c, row = m.CASES[case_id], registry.CASES[case_id]
            self.assertEqual((m.producer(case_id), m.manifest_fields(case_id)['exporter'], m.manifest_fields(case_id)['htkkVersion'], m.manifest_fields(case_id)['menuId']),
                             ('scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs', 'lib/htkk-gtgt01-khbs-xml.ts', '5.8.2', 'D1'))
            self.assertEqual((c['soLan'], c['prior'], c['khbsParts'], m.period_of(c)), (1, None, ('PL01_KHBS', 'PL01_1_KHBS'), ('M', '10/2026', '01/10/2026', '31/10/2026')))
            self.assertEqual(m.validate_manifest(manifest(case_id))['caseId'], case_id)
            self.assertEqual((row['adapterId'], row['releaseGate'], row['unit']['annexes']), ('01-gtgt-2.8.3-khbs-w2-decl', False, []))
            self.assertEqual((registry.htkk_version(case_id), registry.driver(case_id)), ('5.8.2', 'declaration-amendment-khbs-inspect'))
            self.assertIn('"%s"' % case_id, plans)
            self.assertTrue(c['catalogueTexts'] >= {'[21]', '01-2/GTGT', '002601', '[11]', '[12]'})
        self.assertEqual([m.tax_leaf_count(c) for c in CASES], [283, 337, 346])
        # [21] first; 01-2 on the lần đầu only for the removal, on both versions for the annex-only case (no main row).
        self.assertEqual(m.CASES[CT21]['expected']['rows'][0], '[21]')
        self.assertEqual((m.CASES[REMOVE]['annexParts'], m.CASES[REMOVE]['originalAnnexParts']), ((), ('PLuc_01_2_GTGT',)))
        self.assertEqual((m.CASES[ONLY]['annexParts'], m.CASES[ONLY]['expected']['rows']), (('PLuc_01_2_GTGT',), []))
        self.assertEqual(m.CASES[REMOVE]['original'], m.CASES[ONLY]['original'])

    def test_the_annex12_rounds_restore_the_cqt_cap_cuc_before_saving(self):
        # Runs 46636852843 / 46636856010 (release 46631906629): round 0 cmdSave answered 0015 "Thông tin kê khai sai, có muốn ghi lại
        # không?" because the import leaves the 01-2 CQT cấp Cục combos empty; the D1 annex restoration now runs first.
        plans = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
        khbs = (ROOT / 'HtkkDeclarationKhbs.cs').read_text(encoding='utf-8')
        self.assertIn('KhbsAnnex12RestoreCaseIds=new string[]{"%s","%s"}' % (REMOVE, ONLY), plans)
        self.assertIn('round==0&&Array.IndexOf(KhbsAnnex12RestoreCaseIds,caseId)>=0||round==1&&caseId=="%s"' % ONLY, plans)
        self.assertIn('declarationPhase=="khbs-annex12-restore"', khbs)
        self.assertIn('RestoreImportedAnnex12HeadAuthorities();', khbs)
        self.assertNotIn(CT21, plans.split('KhbsAnnex12RestoreCaseIds=')[1].split(';')[0])


if __name__ == '__main__':
    unittest.main()
