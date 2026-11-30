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


if __name__ == '__main__':
    unittest.main()
