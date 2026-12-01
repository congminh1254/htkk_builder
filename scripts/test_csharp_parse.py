"""Parse every driver C# file before it reaches the Windows runner.

A syntax error in one .cs file stops the x86 reference host from compiling, which blocks every
native case of a release (release 46301645697: CS1001/CS1022/CS1518 from one extra brace).
Mono's `mcs --parse` checks syntax only, needs no HTKK reference, and runs in about a second.
Skipped where mcs is not installed; install it with `apt-get install -y mono-mcs`.
"""
import pathlib, shutil, subprocess, unittest

SCRIPTS = pathlib.Path(__file__).resolve().parent


@unittest.skipUnless(shutil.which('mcs'), 'mcs (mono-mcs) not installed')
class CSharpParseTests(unittest.TestCase):
    def test_every_driver_file_parses(self):
        files = sorted(SCRIPTS.glob('*.cs'))
        self.assertTrue(files)
        errors = []
        for path in files:
            result = subprocess.run(['mcs', '--parse', str(path)], capture_output=True, text=True, timeout=120)
            lines = [line for line in (result.stdout + result.stderr).splitlines() if 'error CS' in line]
            if result.returncode != 0 or lines:
                errors.append(path.name + ': ' + (lines[0] if lines else 'exit %d' % result.returncode))
        self.assertEqual(errors, [])

    def test_each_windows_compile_set_has_no_errors_beyond_missing_references(self):
        # Parsing alone misses semantic errors: release 46655772907 failed on every Windows case with
        # CS0111 (a member defined twice across two files of the same compile set). Compile each set the
        # runner compiles (HtkkNativeCompileInputs.ps1) and allow only the errors that come from the HTKK and
        # framework assemblies this machine does not have.
        import re
        missing_reference = {'CS0006', 'CS0012', 'CS0234', 'CS0246'}
        text = (SCRIPTS / 'HtkkNativeCompileInputs.ps1').read_text(encoding='utf-8')
        sets = {tuple(re.findall(r"'([\w.]+\.cs)'", body)) for body in re.findall(r"@\(([^)]*)\)", text)}
        sets = [s for s in sets if s]
        self.assertTrue(sets)
        problems = []
        for files in sets:
            with __import__('tempfile').TemporaryDirectory() as tmp:
                result = subprocess.run(['mcs', '-target:library', '-out:' + tmp + '/x.dll'] + [str(SCRIPTS / f) for f in files],
                                        capture_output=True, text=True, timeout=300)
            codes = set(re.findall(r'error (CS\d{4})', result.stdout + result.stderr))
            unexpected = sorted(codes - missing_reference)
            if unexpected:
                lines = [l for l in (result.stdout + result.stderr).splitlines() if any(c in l for c in unexpected)]
                problems.append(lines[0] if lines else ','.join(unexpected))
        self.assertEqual(problems, [])


if __name__ == '__main__':
    unittest.main()
