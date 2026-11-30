import pathlib
import unittest

ROOT = pathlib.Path(__file__).parent


class BoundedCompilerContract(unittest.TestCase):
    def test_all_compilers_use_same_bounded_capture_without_pipe_waits(self):
        for name in ('Test-HtkkTaxIdOracle.ps1', 'Test-HtkkProfileAliasOracle.ps1',
                     'Test-HtkkCommonHeaderOracle.ps1', 'New-HtkkX86ReferenceHost.ps1'):
            with self.subTest(name=name):
                source = (ROOT / name).read_text()
                invocation = source.index('$compilerRun=Invoke-HtkkBoundedCompiler')
                cleanup_gate = source.index('if(-not $compilerRun.jobCleanupVerified', invocation)
                prepared_check = source.index('if($safe.compilerExitCode -ne 0', invocation)
                self.assertLess(invocation, cleanup_gate)
                self.assertLess(cleanup_gate, prepared_check)
                self.assertIn('-TimeoutMilliseconds 30000', source[invocation:cleanup_gate])
                self.assertIn('$safe.compilerErrorCodes=$compilerRun.compilerErrorCodes', source)
                self.assertNotIn('GetAwaiter', source)
                self.assertNotIn('ReadToEndAsync', source)
                self.assertNotIn('$compilerProcess', source)
                self.assertIn("$safe.status='compile-timeout'", source)

    def test_a_cold_compiler_or_oracle_timeout_is_retried_once_only_after_verified_cleanup(self):
        # Runs 46309196490, 46297227390, 46481087852 (compile) and 46309268358 (tax-id oracle) timed out on cold runners.
        source = (ROOT / 'Invoke-HtkkBoundedCompiler.ps1').read_text()
        self.assertIn('[switch]$RetryVerifiedTimeoutOnce', source)
        self.assertIn("if($first.status -cne 'process-timeout' -or -not $first.timedOut -or -not $first.jobCleanupVerified -or -not $first.processStopped){return $first}", source)
        self.assertEqual(source.count('Invoke-HtkkBoundedCompiler -Executable $Executable -WorkingDirectory $WorkingDirectory -Arguments $Arguments -TimeoutMilliseconds $TimeoutMilliseconds'), 2)
        for name in ('Test-HtkkTaxIdOracle.ps1', 'Test-HtkkProfileAliasOracle.ps1', 'Test-HtkkCommonHeaderOracle.ps1', 'New-HtkkX86ReferenceHost.ps1'):
            with self.subTest(name=name):
                line = next(l for l in (ROOT / name).read_text().splitlines() if '$compilerRun=Invoke-HtkkBoundedCompiler' in l)
                self.assertTrue(line.rstrip().endswith('-TimeoutMilliseconds 30000 -RetryVerifiedTimeoutOnce'), line[-80:])
        tests = (ROOT / 'Test-HtkkBoundedCompiler.ps1').read_text()
        self.assertIn('Compiler timeout retry policy mismatch', tests)
        self.assertIn("@('timeout','process-timeout',2),@('normal','exited',1),@('cleanup','cleanup-not-verified',1)", tests)
        oracle = (ROOT / 'Test-HtkkTaxIdOracle.ps1').read_text()
        retry = oracle.index("if($oracleRun.timedOut -and $oracleRun.status -ceq 'process-timeout' -and $oracleRun.jobCleanupVerified){")
        self.assertLess(oracle.index('$oracleRun=Invoke-HtkkBoundedJobProcess'), retry)
        block = oracle[retry:oracle.index('$safe.oracleJobCleanupVerified=$oracleRun.jobCleanupVerified')]
        self.assertLess(block.index('Remove-Item -LiteralPath $outputFile'), block.index('$oracleRun=Invoke-HtkkBoundedJobProcess'))
        self.assertIn("if(Test-Path -LiteralPath $outputFile){$safe.status='host-or-tool-failure';return $safe}", block)
        self.assertEqual(oracle.count('$oracleRun=Invoke-HtkkBoundedJobProcess'), 2)
        # The verdict checks after the run are unchanged: 30 of 30 vectors, exit code 0.
        self.assertIn("$result.cases -eq 30 -and $result.matched -eq 30", oracle)

    def test_capture_has_size_limit_cleanup_gate_and_actual_behavioral_tests(self):
        source = (ROOT / 'Invoke-HtkkBoundedCompiler.ps1').read_text()
        tests = (ROOT / 'Test-HtkkBoundedCompiler.ps1').read_text()
        self.assertIn('[ValidateRange(1,1048576)]', source)
        self.assertIn('if($stream.Length -gt $MaximumBytes)', source)
        self.assertIn("$safe.status -eq 'exited' -and $safe.jobCleanupVerified", source)
        self.assertEqual(source.count('$owner.Dispose()'), 1)
        self.assertNotIn('$owner.Stop(', source)
        self.assertNotIn('GetAwaiter', source)
        self.assertIn("'\\bCS[0-9]{4}\\b'", source)
        self.assertIn('Select-Object -First 10', source)
        self.assertIn('$previousHelpersStopped -and $safe.jobCleanupVerified', source)
        for marker in ('Actual compiler diagnostic capture failed', 'Compiler output was read before verified cleanup',
                       "$script:fixture -eq 'oversize'", "$script:fixture -eq 'limit'",
                       'Later compiler success erased unsafe cleanup'):
            self.assertIn(marker, tests)
        self.assertIn('CS1525', tests)
        self.assertIn('Win32 integration NOT RUN', tests)
