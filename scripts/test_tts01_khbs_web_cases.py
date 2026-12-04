"""Contract of the kê khai bổ sung cases of 01/TTS TT40/2021 (G7 2.8.3; HTKK 5.8.5) on the declaration KHBS driver
(htkk_tts01_khbs_web_cases.py, merged into htkk_ntnn_khbs_web_cases.py). Synthetic in-memory files only."""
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


m = load('htkk_ntnn_khbs_web_cases_tts01', 'htkk_ntnn_khbs_web_cases.py')
support = load('ntnn_khbs_test_support_tts01', 'ntnn_khbs_test_support.py')
sm = support.pin(load('htkk_ntnn_khbs_web_cases_tts01_pinned', 'htkk_ntnn_khbs_web_cases.py'))
registry = load('htkk_native_cases_tts01', 'htkk_native_cases.py')
UP, DOWN, Q3, M10 = ('01TTS-khbs-increase-Y2025', '01TTS-khbs-decrease-Y2025', '01TTS-organization-khbs-increase-Q3-2026',
                     '01TTS-organization-khbs-increase-M10-2026')
CASES = (UP, DOWN, Q3, M10)
PERIOD = {UP: ('Y', '2025', '01/01/2025', '31/12/2025'), DOWN: ('Y', '2025', '01/01/2025', '31/12/2025'),
          Q3: ('Q', '3/2026', '01/07/2026', '30/09/2026'), M10: ('M', '10/2026', '01/10/2026', '31/10/2026')}
UNIT = {UP: ('year', '2025', '01-1'), DOWN: ('year', '2025', '01-1'), Q3: ('quarter', '3/2026', '01-2'), M10: ('month', '10/2026', '01-2')}
ADAPTERS = {UP: '01-tts-tt40-2.8.3-khbs-bk1', DOWN: '01-tts-tt40-2.8.3-khbs-bk1', Q3: '01-tts-tt40-2.8.3-khbs-bk2', M10: '01-tts-tt40-2.8.3-khbs-bk2'}
PART = {UP: 'PLuc_01_BK_TTS', DOWN: 'PLuc_01_BK_TTS', Q3: 'PLuc_02_BK_TTS', M10: 'PLuc_02_BK_TTS'}


def manifest(case_id, module):
    c = module.CASES[case_id]
    return dict(module.manifest_fields(case_id), sourceCommit='0' * 40, producerSha256='1' * 64, bytes=c['web'][0], xmlSha256=c['web'][1],
                originalBytes=c['original'][0], originalXmlSha256=c['original'][1])


class Tts01KhbsWebCases(unittest.TestCase):
    def test_four_cases_merged_with_their_own_producer_periods_and_oracle(self):
        self.assertEqual(m.TTS01_CASES, CASES)
        self.assertEqual(m.MENUS['G7'], ('470', '2.8.3'))
        self.assertNotIn('G7', m.PERIODS)
        for case_id in CASES:
            c = m.CASES[case_id]
            self.assertEqual(c['menuId'], 'G7')
            self.assertEqual(m.period_of(c), PERIOD[case_id])
            self.assertEqual((m.producer(case_id), m.manifest_fields(case_id)['exporter'], m.manifest_fields(case_id)['htkkVersion']),
                             ('scripts/generate-htkk-web-tts01-khbs-reference.mjs', 'lib/htkk-tts01-khbs.ts', '5.8.5'))
            self.assertEqual((c['khbsParts'], c['annexParts'], c['soLan'], c['prior']), (('PL01_KHBS', 'PL01_1_KHBS'), (PART[case_id],), 1, None))
            self.assertNotIn('originalAnnexParts', c)
            self.assertNotIn('fixedDate', c)
            self.assertEqual(m.names(case_id), (m.ORIGINAL_NAME, m.WEB_NAME, m.MANIFEST_NAME))
            self.assertEqual(m.input_mode(case_id), 'khbs-web-xml-import-reexport')
            self.assertTrue(m.khbs_summary(case_id))
            self.assertEqual(m.validate_manifest(manifest(case_id, m))['caseId'], case_id)
            # Only [27] changes, with [28] and [29]; [29] (LoaiThue 0) gives tiểu mục 1014.
            self.assertEqual(c['expected']['rows'], ['[27]', '[28]', '[29]'])
            self.assertEqual([s[0] for s in c['expected']['subitems']], ['1014'])
            # The hồ sơ codes and names of the tờ khai and of the Manual bảng kê groups, the tờ khai captions and the tiểu mục names.
            self.assertTrue({'0133', '01/TTS', '013301', '01-1/BK-TTS', '013302', '01-2/BK-TTS', '1014', '[27]', 'Thuế thu nhập từ hoạt động cho thuê tài sản'}
                            <= m.catalogue_texts(case_id, [], frozenset()))
        # GetHanNopToKhai: năm 31/12 + 90 (31/03/2026), quý as 01/GTGT (30/10/2026), tháng the 20th (20/11/2026, after the ngày lập).
        self.assertEqual([(m.CASES[c]['expected']['ct3a_2'], m.CASES[c]['expected']['ct3b']) for c in CASES], [('227', '34050'), ('227', '-34050'), ('14', '840'), ('0', '0')])
        self.assertEqual([m.tax_leaf_count(c) for c in CASES], [326, 326, 502, 332])

    def test_pinned_synthetic_files_validate(self):
        for case_id in CASES:
            files = support.files(sm, case_id)
            self.assertEqual(sm.validate_files(files, manifest(case_id, sm))['amendmentLeafTarget'], sm.CASES[case_id]['leafTarget'])
            for name in (sm.ORIGINAL_NAME, sm.WEB_NAME):
                self.assertIn(PART[case_id].encode(), files[name])
                self.assertIn(('<kieuKy>%s</kieuKy>' % PERIOD[case_id][0]).encode(), files[name])

    def test_registered_as_observation_cases_on_585(self):
        for case_id in CASES:
            row = registry.CASES[case_id]
            self.assertIs(row['releaseGate'], False)
            self.assertNotIn('notBefore', row)
            self.assertEqual((registry.htkk_version(case_id), registry.driver(case_id)), ('5.8.5', 'declaration-amendment-khbs-inspect'))
            self.assertEqual(row['adapterId'], ADAPTERS[case_id])
            kind, value, annex = UNIT[case_id]
            self.assertEqual(row['unit'], {'menuId': 'G7', 'adapterVersion': '2.8.3', 'periodType': kind, 'periodValue': value, 'activityCode': '00',
                                           'annexes': [annex], 'amendmentOrder': 1})
            self.assertEqual(row['format'], m.manifest_fields(case_id)['format'])
            self.assertEqual(registry.TRUSTED_ADAPTERS[ADAPTERS[case_id]]['producer'], 'scripts/generate-htkk-web-tts01-khbs-reference.mjs')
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
        body = plans[plans.index('private static HtkkDeclarationCasePlan Tts01KhbsPlan('):]
        body = body[:body.index('\n }\n')]
        for case_id, (kind, year, number, frm, to) in {UP: ('year', '2025', '', '01/01/2025', '31/12/2025'), DOWN: ('year', '2025', '', '01/01/2025', '31/12/2025'),
                                                      Q3: ('quarter', '2026', '3', '01/07/2026', '30/09/2026'), M10: ('month', '2026', '10', '01/10/2026', '31/10/2026')}.items():
            self.assertIn('case "%s":return new HtkkDeclarationCasePlan(caseId,"G7","2.8.3","470","Tts01TT40Nckt283",new string[]{"101","101_15","G7"},"%s","42","%s","%s","%s","%s",false,' % (case_id, kind, year, number, frm, to), body)
            self.assertIn('"Validate/KHBS_01_TTS_TT40_283.xsd","52988ec0897adf11961b92768b62c82767c04c2c2b34f6772e0b913ee0fd08c8",TKhaiThue,TKhaiThueSha256,WorkbookService,%d,new string[0],new string[0]);' % (m.tax_leaf_count(case_id) + 4), body)
            # The case switch sends the case to KhbsPlan, and Tts01KhbsPlan has its own case label.
            self.assertEqual(plans.count('case "%s":' % case_id), 2)
            self.assertNotRegex(plans, r'KhbsSoLan\(string caseId\)\{return [^;]*caseId=="%s"' % case_id)
        self.assertEqual(body.count('new string[]{"01-1/BK-TTS"},new string[]{"01|Tờ khai","01-1|01-1/BK-TTS"}'), 2)
        self.assertEqual(body.count('new string[]{"01-2/BK-TTS"},new string[]{"01|Tờ khai","01-2|01-2/BK-TTS"}'), 2)
        # The workbook and control of the lần đầu plans (the same bytes in HTKK 5.8.5).
        self.assertEqual(body.count('"InterfaceTemplates/excel/01_TTS_TT40_283.xls","2b7a1c4614ddeb155c751a8e7e2bc70f71071d3b8721ac05e84990068507b785","InterfaceTemplates/xml/01_TTS_TT40_283.xml","c3aa4916775e3db6d44a33144ebad5bf2e6701b745fbde72ae3fe30f11d7456e",'), 4)
        self.assertIn('return Tts01KhbsPlan(caseId);', plans)


if __name__ == '__main__':
    unittest.main()
