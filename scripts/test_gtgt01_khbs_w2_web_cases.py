"""Input contract of the W2 kê khai bổ sung observation cases of 01/GTGT TT80 (D1 2.8.3, HTKK 5.8.2; htkk_gtgt01_khbs_w2_web_cases.py,
merged through htkk_gtgt01_khbs_annex10_web_cases.py into htkk_ntnn_khbs_web_cases.py). Synthetic checks only; the producer files stay
private (only their sizes and SHA-256 are pinned)."""
import importlib.util
import json
import pathlib
import re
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

    def test_the_bo_sung_rounds_of_the_annex12_cases_expect_the_carried_01_2_tick(self):
        # Release 46824387088 (runs 46828701407 / 46828703966): round 0 saved, round 1 stopped at declaration-period-inputs-not-matched
        # with declarationAnnexSelectedCount 1: BindDataToPhuLucSpread ticks and locks 01-2/GTGT, which the saved lần đầu declared.
        plans = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
        driver = (ROOT / 'HtkkDeclarationWebImport.cs').read_text(encoding='utf-8')
        self.assertIn('internal static bool KhbsAnnex12CarriedRound(string caseId,int round){return round>=1&&Array.IndexOf(KhbsAnnex12RestoreCaseIds,caseId)>=0;}', plans)
        self.assertIn('if(p!=null&&KhbsAnnex12CarriedRound(p.CaseId,round))return WithCarriedAnnex12(p);', plans)
        carried = plans.split('private static HtkkDeclarationCasePlan WithCarriedAnnex12(')[1].split('\n }')[0]
        self.assertIn('new string[]{"01-2/GTGT"},new string[]{p.SheetNames[0],"01_2|01-2/GTGT"}', carried)
        # The case plans themselves (round 0, the lần đầu with 01_2 always open) keep no annex; the CT21 case is not carried.
        w2 = plans.split('private static HtkkDeclarationCasePlan Gtgt01KhbsW2Plan(')[1].split('\n }')[0]
        self.assertIn('new string[0],new string[]{"01|Tờ khai"}', w2)
        self.assertNotIn(CT21, plans.split('KhbsAnnex12RestoreCaseIds=')[1].split(';')[0])
        # The period dialog takes the round's plan, so a locked ticked 01-2 row is matched rather than clicked.
        self.assertIn('HtkkDeclarationCasePlan plan=HtkkDeclarationCasePlans.RoundPlan(declarationPlan,DeclarationKhbsMode()?declarationKhbsRound:-1);bool[] found=new bool[plan.Annexes.Length];', driver)


    def test_the_annex12_restore_writes_only_fields_the_declaration_khbs_reader_accepts(self):
        # Releases 46787791745 and 46809069175: the restore set annex12Web* fields that the strict reader allowed only in the gtgt
        # modes, so every later record of declaration-amendment-khbs-inspect was refused (invalidAfterValid about 800) and the probe
        # waited to its deadline on the last valid record.
        source = (ROOT / 'HtkkGtgtAnnex12ExportInspection.cs').read_text(encoding='utf-8')
        fields = set()
        for name in ('InspectOriginalImportedAnnex12', 'RestoreImportedAnnex12HeadAuthorities', 'SelectImportedAnnex12Head'):
            start = source.index('{', re.search(r'\n (?:private|internal) [^\n(]*\b%s\(' % name, source).end())
            depth, end = 0, start
            while True:
                depth += {'{': 1, '}': -1}.get(source[end], 0)
                if depth == 0:
                    break
                end += 1
            fields.update(re.findall(r'\b(annex12Web\w+)\s*(?:\|=|\+\+|\+=|=(?!=))', source[start:end]))
        self.assertEqual(fields, {'annex12WebImportSheetMatched', 'annex12WebImportGroupCount', 'annex12WebImportRowCount',
                                  'annex12WebImportDisplayEmptyMask', 'annex12WebHeadAuthorityRestored', 'annex12WebHeadAuthorityRepairCount',
                                  'annex12WebHeadAuthorityFailureMask', 'annex12WebHeadAuthorityComboMask', 'annex12WebHeadAuthorityListMask'})
        result_fields = json.loads((ROOT / 'htkk-native-automation-registry.json').read_text(encoding='utf-8'))['resultFields']
        reader = (ROOT / 'Get-HtkkSafeGuiReferenceResult.ps1').read_text(encoding='utf-8')
        for field in sorted(fields):
            self.assertIn('declaration-amendment-khbs-inspect', result_fields[field]['activeModes'], field)
            guard = [line for line in reader.splitlines() if "$value['%s'] -cne" % field in line and '-cnotin' in line]
            self.assertEqual(len(guard), 1, field)
            self.assertIn("'declaration-amendment-khbs-inspect'", guard[0], field)
        # The modes that never run the restore keep refusing these fields.
        self.assertNotIn('declaration-web-import-inspect', result_fields['annex12WebHeadAuthorityRestored']['activeModes'])


if __name__ == '__main__':
    unittest.main()
