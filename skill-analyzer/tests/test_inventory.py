"""Integration tests for the static inventory CLI using synthetic files."""
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'inventory.py'


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode())
        return path

    def run_inventory(self, *args, root=None):
        return subprocess.run([sys.executable, str(SCRIPT), str(root or self.root), '--json', *args], capture_output=True, text=True, timeout=10)

    def test_empty_and_human_output(self):
        proc = self.run_inventory()
        self.assertEqual(proc.returncode, 0)
        result = json.loads(proc.stdout)
        self.assertEqual(result['summary']['files'], 0)
        self.assertTrue(result['inventory_complete'])
        human = subprocess.run([sys.executable, str(SCRIPT), str(self.root)], capture_output=True, text=True)
        self.assertEqual(human.returncode, 0)
        self.assertIn('Static inventory', human.stdout)

    def test_bundle_and_observations(self):
        self.write('SKILL.md', 'See [guide](./ref.md) and https://example.invalid/a\n')
        self.write('nested/one/SKILL.md', 'café\u202e hidden\n')
        script = self.write('.hidden/task.py', '#!/usr/bin/env python3\nprint(1)\n')
        script.chmod(0o755)
        self.write('package.json', '{}')
        self.write('package-lock.json', '{}')
        self.write('binary.dat', b'\x00\x01')
        self.write('.git/config', 'excluded')
        proc = self.run_inventory()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        entries = {item['path']: item for item in data['files']}
        self.assertEqual(data['observations']['skills'], ['SKILL.md', 'nested/one/SKILL.md'])
        self.assertEqual(data['observations']['excluded_vcs_directories'], 1)
        self.assertTrue(entries['.hidden/task.py']['executable'])
        self.assertTrue(entries['.hidden/task.py']['shebang'])
        self.assertTrue(entries['.hidden/task.py']['script_extension'])
        self.assertTrue(entries['binary.dat']['binary'])
        self.assertEqual(entries['nested/one/SKILL.md']['unicode_controls'], 1)
        self.assertEqual(entries['SKILL.md']['url_indicators'], 1)
        self.assertGreater(entries['SKILL.md']['local_reference_indicators'], 0)
        self.assertTrue(entries['package.json']['manifest'])
        self.assertTrue(entries['package-lock.json']['lockfile'])

    @unittest.skipUnless(hasattr(os, 'symlink'), 'symlinks unavailable')
    def test_links_and_cycles(self):
        self.write('dir/SKILL.md', 'skill')
        try:
            os.symlink('..', self.root / 'dir' / 'cycle')
            os.symlink('dir/SKILL.md', self.root / 'link')
        except OSError as exc:
            self.skipTest(str(exc))
        proc = self.run_inventory()
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(json.loads(proc.stdout)['summary']['symlinks'], 2)

    @unittest.skipUnless(hasattr(os, 'mkfifo'), 'FIFO unavailable')
    def test_special_file(self):
        os.mkfifo(self.root / 'fifo')
        proc = self.run_inventory()
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(json.loads(proc.stdout)['summary']['special'], 1)

    def test_invalid_malformed_and_limits(self):
        self.assertEqual(self.run_inventory(root=self.root / 'missing').returncode, 1)
        self.assertEqual(self.run_inventory('--max-entries', '0').returncode, 1)
        self.write('invalid.txt', b'\xff')
        proc = self.run_inventory()
        self.assertEqual(proc.returncode, 2)
        self.assertFalse(json.loads(proc.stdout)['inventory_complete'])
        (self.root / 'invalid.txt').unlink()
        self.write('large.txt', 'x' * 30)
        self.assertEqual(self.run_inventory('--max-file-bytes', '2').returncode, 2)
        self.assertEqual(self.run_inventory('--max-total-bytes', '2').returncode, 2)
        self.write('a/b/c.txt', 'test')
        self.assertEqual(self.run_inventory('--max-depth', '1').returncode, 2)
        self.assertEqual(self.run_inventory('--max-entries', '1').returncode, 2)

    def test_determinism_redaction_and_no_execution_or_changes(self):
        marker = self.root / 'executed'
        self.write('danger.py', f'#!/usr/bin/env python3\nopen({str(marker)!r}, "w").write("bad")\nSECRET-EXAMPLE-12345 https://secret.invalid/token\n')
        self.write('z.txt', 'text')
        before = {p.relative_to(self.root).as_posix(): (p.stat().st_mode, p.stat().st_mtime_ns, p.read_bytes()) for p in self.root.iterdir()}
        first, second = self.run_inventory(), self.run_inventory()
        self.assertEqual(first.returncode, 0)
        self.assertEqual(first.stdout, second.stdout)
        self.assertNotIn('SECRET-EXAMPLE-12345', first.stdout)
        self.assertNotIn('secret.invalid', first.stdout)
        self.assertFalse(marker.exists())
        after = {p.relative_to(self.root).as_posix(): (p.stat().st_mode, p.stat().st_mtime_ns, p.read_bytes()) for p in self.root.iterdir()}
        self.assertEqual(before, after)


if __name__ == '__main__':
    unittest.main()
