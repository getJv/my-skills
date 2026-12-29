"""Test catalog freshness, relationship validation, and link installation in temporary directories."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(script, *args, root=ROOT):
    return subprocess.run([sys.executable, "-I", str(root / "scripts" / script), *map(str, args)],
                          capture_output=True, text=True)


class CatalogTests(unittest.TestCase):
    def test_valid_catalog(self):
        result = run("validate-catalog.py")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_catalog_validation_rejects_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "node_modules"))
            index = root / "skill-hub/references/capabilities.md"
            index.write_text("stale\n")
            result = run("validate-catalog.py", root=root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Stale generated index", result.stderr)
            self.assertEqual(run("validate-catalog.py", "--generate", root=root).returncode, 0)
            self.assertEqual(run("validate-catalog.py", root=root).returncode, 0)
            caps = root / "capabilities.yaml"
            original = caps.read_text()
            data = yaml.safe_load(original)
            data["skills"]["skill-hub"]["related"] = ["missing-skill"]
            caps.write_text(yaml.safe_dump(data))
            self.assertIn("Unknown/self relation", run("validate-catalog.py", root=root).stderr)
            data = yaml.safe_load(original)
            data["skills"]["skill-hub"].pop("related", None)
            data["skills"]["skill-hub"]["required"] = ["skill-maintainer"]
            data["skills"]["skill-maintainer"]["required"] = ["skill-hub"]
            caps.write_text(yaml.safe_dump(data))
            self.assertIn("Activation cycle", run("validate-catalog.py", root=root).stderr)

    def test_provenance_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "node_modules"))
            ledger = root / "provenance.yaml"
            original = ledger.read_text()
            data = yaml.safe_load(original)
            data["skills"].pop("skill-hub")
            ledger.write_text(yaml.safe_dump(data))
            self.assertIn("Provenance must cover", run("validate-catalog.py", root=root).stderr)
            data = yaml.safe_load(original)
            data["skills"]["humanizer"]["sources"] = ["unknown-source"]
            ledger.write_text(yaml.safe_dump(data))
            self.assertIn("Unknown provenance source", run("validate-catalog.py", root=root).stderr)
            data = yaml.safe_load(original)
            data["skills"]["humanizer"]["notices"].append("missing-license")
            ledger.write_text(yaml.safe_dump(data))
            self.assertIn("Missing or unsafe notice", run("validate-catalog.py", root=root).stderr)
            ledger.write_text(original)
            (root / "ATTRIBUTIONS.md").write_text("stale\n")
            self.assertIn("Stale generated index", run("validate-catalog.py", root=root).stderr)
            self.assertEqual(run("validate-catalog.py", "--generate", root=root).returncode, 0)
            self.assertEqual(run("validate-catalog.py", root=root).returncode, 0)

    def test_profile_resolution(self):
        data = json.loads((ROOT / "skill-hub/references/install-index.json").read_text())
        self.assertEqual(data["profiles"]["hub-only"], ["skill-hub"])
        self.assertNotIn("fal-visual-media", data["profiles"]["game-dev"])
        self.assertIn("technical-writing", data["profiles"]["skill-curator"])
        self.assertEqual(set(data["skills"]), set(data["profiles"]["full"]))
        self.assertNotIn("clonedeps", data["skills"])
        self.assertNotIn("release", data["skills"])
        self.assertEqual(len([p for p in data["skills"] if p == "humanizer"]), 1)

    def test_install_preview_migration_and_prune(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            dest.mkdir()
            (dest / "sharpen").symlink_to(ROOT / "bundle-agent-tooling/skills/sharpen")
            (dest / "release").symlink_to(ROOT / "quarantine/release")
            (dest / "external").symlink_to(Path(tmp) / "unrelated")
            (dest / "custom").mkdir()
            args = ("--profile", "minimal", "--dest", dest, "--prune")
            result = run("install-skills.py", *args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("update", result.stdout)
            self.assertFalse((dest / "skill-hub").exists())
            result = run("install-skills.py", *args, "--apply")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((dest / "sharpen").resolve(), ROOT / "bundle-core/skills/sharpen")
            self.assertFalse((dest / "release").is_symlink())
            self.assertTrue((dest / "external").is_symlink())
            self.assertTrue((dest / "custom").is_dir())
            self.assertTrue((dest / "skill-hub/SKILL.md").is_file())
            result = run("install-skills.py", *args, "--apply")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn("update", result.stdout)

    def test_collision_is_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            (dest / "sharpen").mkdir()
            (dest / "sharpen/SKILL.md").write_text("custom")
            result = run("install-skills.py", "--profile", "minimal", "--dest", dest, "--apply")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual((dest / "sharpen/SKILL.md").read_text(), "custom")
            self.assertFalse((dest / "skill-hub").exists())

    def test_full_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            result = run("install-skills.py", "--dest", dest, "--apply")
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads((ROOT / "skill-hub/references/install-index.json").read_text())
            self.assertEqual(len(list(dest.iterdir())), len(data["skills"]))
            self.assertTrue((dest / "humanizer/SKILL.md").is_file())
            self.assertTrue((dest / "skill-hub/references/capabilities.md").is_file())


if __name__ == "__main__":
    unittest.main()
