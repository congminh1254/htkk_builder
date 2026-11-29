"""Expected-refusal native cases (mode period-refusal-observe): registry, web record, manifest, compiled plans, driver and probe."""
import hashlib, importlib.util, json, pathlib, re, unittest

ROOT = pathlib.Path(__file__).parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module


registry = load('refusal_test_registry', 'htkk_native_cases.py')
refusal = registry.refusal
reader = load('refusal_test_reader', 'fetch-htkk-web-input.py')
PLANS = (ROOT / 'HtkkDeclarationCasePlans.cs').read_text(encoding='utf-8')
DRIVER = (ROOT / 'HtkkDeclarationWebImport.cs').read_text(encoding='utf-8')
PROBE = (ROOT / 'probe-htkk-windows.ps1').read_text(encoding='utf-8')
FORMATS = (ROOT / 'HtkkNativeCaseFormats.ps1').read_text(encoding='utf-8')
CASES = registry.DECLARATION_REFUSAL_CASES


def manifest(case, body=None):
    body = refusal.expected_record(case) if body is None else body
    value = {'format': registry.CASES[case]['format'], 'sourceRepository': reader.REPO, 'sourceCommit': 'a' * 40, 'sourceVersion': '0.9.2', 'caseId': case,
             'inputsSynthetic': True, 'producerSha256': 'c' * 64, 'xmlSha256': hashlib.sha256(body).hexdigest(), 'bytes': len(body),
             'htkkVersion': registry.htkk_version(case), **refusal.manifest_fields(case)}
    return value


def plan_block(case):
    start = PLANS.index('case "%s":return new HtkkDeclarationCasePlan(' % case)
    return PLANS[start:PLANS.index(');', start)]


class Registry(unittest.TestCase):
    def test_four_reviewed_refusals_on_htkk_585_never_gating(self):
        self.assertEqual(CASES, ('01GTGT-TT80-refused-M01-2027', '01GTGT-TT80-refused-Q1-2027', '02NTNN-TT80-refused-to-07-10-2026', '04NTNN-TT89-refused-to-06-10-2026'))
        self.assertEqual(set(CASES), set(refusal.CASES))
        for case in CASES:
            c = registry.CASES[case]
            self.assertIs(c['releaseGate'], False); self.assertNotIn('notBefore', c)
            self.assertEqual(registry.htkk_version(case), '5.8.5')
            self.assertEqual(registry.driver(case), registry.DECLARATION_DRIVER)
            self.assertEqual(registry.input_mode(case), registry.REFUSAL_MODE)
            self.assertEqual(registry.ADAPTERS[c['adapterId']]['producer'], refusal.PRODUCER)
            self.assertNotIn(case, registry.DECLARATION_ENTRY_CASES + registry.DECLARATION_TICK_CASES + registry.GEOGRAPHY_CASES)
        # The expected messages: the literal of CheckToKhaiHetHieuLuc (no catalogue id) and Message.xml 0719 / 0718.
        self.assertEqual([refusal.expected_message(c) for c in CASES], [(9999, 'Tờ khai hiệu lực đến tháng 12/2026'), (9999, 'Tờ khai hiệu lực đến quý 4/2026'),
                                                                        (719, 'Tờ khai hiệu lực đến ngày 06/10/2026'), (718, 'Tờ khai hiệu lực từ ngày 07/10/2026')])

    def test_generated_lists_carry_the_catalogue_ids(self):
        line = next(l for l in FORMATS.splitlines() if l.startswith('$HtkkDeclarationRefusalCases='))
        self.assertEqual(dict(re.findall(r"'([^']+)'=([0-9]+)", line)), {c: str(refusal.expected_message(c)[0]) for c in CASES})
        self.assertTrue(all("'" + c + "'" in next(l for l in FORMATS.splitlines() if l.startswith('$HtkkDeclarationCases=')) for c in CASES))


class WebRecord(unittest.TestCase):
    def test_only_the_exact_app_refusal_record_is_accepted(self):
        for case in CASES:
            body = refusal.expected_record(case)
            self.assertIn(refusal.expected_message(case)[1].encode('utf-8'), body)
            self.assertEqual(reader.names(case), ('period-refusal.xml', 'manifest.json'))
            self.assertEqual(reader.validate_web_xml(body, case_id=case, manifest=reader.validate_manifest(json.dumps(manifest(case), ensure_ascii=False).encode()))['appMessageMatched'], True)
            text = body.decode('utf-8')
            for bad in (text.replace(refusal.expected_message(case)[1], refusal.expected_message(case)[1] + '.'),   # another app text
                        text.replace('<appMessage>', '<appMessage> '),                                            # a whitespace variant
                        text.replace('</HtkkPeriodRefusal>', '<!-- x --></HtkkPeriodRefusal>'),                    # a comment
                        text.replace(registry.refusal.CASES[case]['period'][2], '02/01/2026'),                     # another period
                        text.replace(case, CASES[(CASES.index(case) + 1) % len(CASES)])):                           # another case's record
                with self.subTest(case=case), self.assertRaises(reader.InputError):
                    reader.validate_web_xml(bad.encode('utf-8'), case_id=case)
            with self.assertRaises(reader.InputError):reader.validate_web_xml(body, case_id=CASES[(CASES.index(case) + 1) % len(CASES)])

    def test_manifest_shape_is_fixed(self):
        case = CASES[0]; good = manifest(case)
        self.assertEqual(reader.validate_manifest(json.dumps(good, ensure_ascii=False).encode())['caseId'], case)
        for key, value in (('producer', 'scripts/generate-htkk-declaration-reference.mjs'), ('exporter', 'lib/htkk-xml.ts'), ('htkkVersion', '5.8.4'), ('menuId', 'Z5'), ('nativeQualified', True), ('extra', 1)):
            with self.subTest(key=key), self.assertRaises(reader.InputError):
                reader.validate_manifest(json.dumps({**good, key: value}, ensure_ascii=False).encode())


class CompiledPlansAndDriver(unittest.TestCase):
    def test_plans_carry_the_same_period_id_and_text(self):
        for case in CASES:
            block = plan_block(case); c = refusal.CASES[case]; message_id, text = refusal.expected_message(case)
            self.assertIn('"%s","%s"' % (c['menuId'], c['pbanTKhaiXML']), block)
            self.assertIn('"%s","%s"' % (c['period'][2], c['period'][3]), block)
            self.assertTrue(block.endswith('%d,"%s"' % (message_id, text)), case)

    def test_driver_reads_the_record_and_stops_without_import_or_export(self):
        self.assertIn('if(HtkkDeclarationCasePlans.PeriodRefusal(plan)){if(DeclarationKhbsMode())throw new InvalidOperationException();VerifyPeriodRefusalRecord(plan);webInputVerified=true;Record();return;}', DRIVER)
        names = re.search(r'string\[\] names=new string\[\]\{("caseId"[^}]*)\}', DRIVER).group(1)
        self.assertEqual(tuple(re.findall(r'"([^"]+)"', names)), refusal.FIELDS)
        self.assertIn('private const string PeriodRefusalNamespace="%s";' % refusal.NS, DRIVER)
        # The message decides; a sheet that opens instead ends at its own terminal before any check, import or export.
        message = DRIVER.index('declarationPeriodRefusalTextMatched=HtkkDeclarationCasePlans.RefusalMatched(declarationPlan,periodMessageId,periodText)')
        opened = DRIVER.index('if(forms.Count>0&&HtkkDeclarationCasePlans.PeriodRefusal(declarationPlan)){DeclarationTerminal(HtkkAutomationStage.DeclarationPeriodRefusalNotObserved);return;}')
        self.assertLess(message, opened); self.assertLess(opened, DRIVER.index('SetStage(HtkkAutomationStage.DeclarationWebInputChecking);Record();VerifyDeclarationWebInput();\n  // Native-case mode original-entry-export'))
        self.assertIn('if(!PeriodRefusal(plan)||text==null||messageId!=plan.RefusalMessageId)return false;', PLANS)

    def test_probe_pass_rule(self):
        rule = PROBE[PROBE.index('if($declarationRefusalCase){'):PROBE.index('}else{', PROBE.index('if($declarationRefusalCase){'))]
        for part in ("$lastGui.stage -eq 'declaration-period-original-message-rejected'", '$lastGui.declarationPeriodMatched', '$lastGui.declarationAnnexMatched', '$lastGui.periodConfirmInvoked',
                     '-not $lastGui.declarationSheetObserved', '$lastGui.webInputVerified', '$lastGui.declarationPeriodRejectedMessageId -eq $HtkkDeclarationRefusalCases[$env:EXPECTED_WEB_CASE_ID]',
                     '$lastGui.declarationPeriodRefusalTextMatched', '-not $lastGui.roundtripImportCommandInvoked', '-not $lastGui.exportCommandInvoked', '-not $lastGui.exportFileExists'):
            self.assertIn(part, rule)
        # Every other declaration case must not report a refusal match.
        self.assertIn('$matched=$matched -and -not $lastGui.declarationPeriodRefusalTextMatched -and $lastGui.stage -eq', PROBE)

    def test_nothing_is_retained(self):
        web_out = load('refusal_test_web_out', 'publish-htkk-web-native-output.py')
        declaration_out = load('refusal_test_declaration_out', 'publish-htkk-declaration-native-output.py')
        self.assertTrue(set(CASES).isdisjoint(web_out.BRANCHES)); self.assertTrue(set(CASES).isdisjoint(declaration_out.BRANCHES))
        # The declaration export is staged only for its own terminal stages; the refusal terminal is not one of them.
        staging = PROBE[PROBE.index("$report.guiReferenceAutomation.stage -cin @('declaration-web-import-inspected'"):][:200]
        self.assertNotIn('declaration-period-original-message-rejected', staging)


if __name__ == '__main__':
    unittest.main()


class Qtt05PartialYear(unittest.TestCase):
    """05QTT-dissolution-M06-2026: B9 đến tháng 06/2026 with trường hợp 05 (same driver, a reviewed cboTruongHopQT choice)."""
    def test_months_settlement_and_plan(self):
        declaration = reader.declaration; support = load('refusal_test_declaration_support', 'declaration_test_support.py')
        case = '05QTT-dissolution-M06-2026'
        self.assertEqual(declaration.QTT05_MONTHS[case], ('01/2026', '06/2026'))
        body = support.declaration_fixture(case)
        self.assertTrue(declaration.validate_web_input(body, case, support.declaration_manifest(body, case)))
        for bad in (b'<kyKKhaiDenThang>12/2026<', b'<kyKKhaiDenThang>05/2026<'):
            with self.subTest(bad=bad), self.assertRaises(declaration.DeclarationWebCaseError):
                declaration.validate_web_input(body.replace(b'<kyKKhaiDenThang>06/2026<', bad), case)
        self.assertIn('internal static string SettlementCase(string caseId){return caseId=="05QTT-dissolution-M06-2026"?"05":null;}', PLANS)
        self.assertIn('"year","12","2026","","01/2026","06/2026"', plan_block(case))
        self.assertIn('declarationPeriodMatched=periodDateMatched&&periodFirstMatched&&periodGeographyMatched&&settlementMatched;', DRIVER)
        self.assertEqual(registry.htkk_version(case), '5.8.5'); self.assertNotIn('notBefore', registry.CASES[case])
