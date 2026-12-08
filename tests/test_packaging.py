"""Offline packaging tests; never contact services or execute skill actions."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import install
from validate_catalog import CatalogError, file_inventory, validate


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.root = self.base / "package"
        self.root.mkdir()
        self.destination = self.base / "agent" / "skills"
        self.catalog = {"schema_version": 1, "name": "muse-dot-ai-skills", "version": "1.0.0", "license": "MIT",
                        "groups": {g: {"description": g + " tools", "skills": []} for g in ("animation", "seo", "support")}, "skills": []}
        for name, group in [("muse-animation-demo", "animation"), ("muse-seo-demo", "seo"), ("dot-support-demo", "support")]:
            folder = self.root / "skills" / name
            (folder / "references").mkdir(parents=True)
            (folder / "scripts").mkdir()
            (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: A useful demonstration skill.\n---\n\n# Demo\n\nRead [guide](references/guide.md).\n")
            (folder / "references" / "guide.md").write_text("# Guide\n\nUse the supported workflow.\n")
            (folder / "scripts" / "sample.py").write_text("print('not executed by installation')\n")
            entry = {"name": name, "display_name": name.replace("-", " "), "description": "A useful demonstration skill.",
                     "group": group, "path": f"skills/{name}", "files": [], "file_count": 0}
            self.catalog["groups"][group]["skills"].append(name)
            self.catalog["skills"].append(entry)
        self.refresh()

    def tearDown(self):
        self.temp.cleanup()

    def refresh(self):
        for skill in self.catalog["skills"]:
            files = file_inventory(self.root / skill["path"])
            skill["files"] = [{"path": p, "sha256": checksum} for p, checksum in sorted(files.items())]
            skill["file_count"] = len(files)
        self.write_catalog()

    def write_catalog(self):
        (self.root / "catalog.json").write_text(json.dumps(self.catalog))

    def chosen(self, group="all"):
        catalog, _ = validate(self.root)
        return install.selection(catalog, group, None)

    def test_validate_compiles_without_running_or_caches(self):
        _, report = validate(self.root)
        self.assertEqual((report["skills"], report["files"], report["python_files_compiled"]), (3, 9, 3))
        self.assertFalse(list(self.root.rglob("__pycache__")))

    def test_dry_run_creates_nothing(self):
        result = install.install(self.root, self.destination, self.chosen(), True)
        self.assertEqual(len(result["would_install"]), 3)
        self.assertFalse(self.destination.exists())

    def test_selected_group_copies_complete_skill(self):
        result = install.install(self.root, self.destination, self.chosen("seo"))
        self.assertEqual(result["installed"], ["muse-seo-demo"])
        self.assertEqual(file_inventory(self.destination / "muse-seo-demo"), file_inventory(self.root / "skills/muse-seo-demo"))

    def test_all_install_is_idempotent(self):
        first = install.install(self.root, self.destination, self.chosen())
        second = install.install(self.root, self.destination, self.chosen())
        self.assertEqual(len(first["installed"]), 3)
        self.assertEqual(second["installed"], [])
        self.assertEqual(len(second["unchanged"]), 3)

    def test_single_skill_selection_and_unknown(self):
        chosen = install.selection(self.catalog, None, ["muse-seo-demo", "muse-seo-demo"])
        self.assertEqual(len(chosen), 1)
        with self.assertRaises(install.InstallError):
            install.selection(self.catalog, None, ["missing"])

    def test_conflicting_destination_fails_before_copy(self):
        target = self.destination / "muse-seo-demo"
        target.mkdir(parents=True)
        (target / "SKILL.md").write_text("My existing work")
        with self.assertRaises(install.InstallError):
            install.install(self.root, self.destination, self.chosen())
        self.assertEqual((target / "SKILL.md").read_text(), "My existing work")
        self.assertEqual([p.name for p in self.destination.iterdir()], ["muse-seo-demo"])

    def test_tampered_source_rejected(self):
        (self.root / "skills/muse-seo-demo/SKILL.md").write_text("tampered")
        with self.assertRaises(CatalogError):
            validate(self.root)

    def test_traversal_manifest_rejected(self):
        self.catalog["skills"][0]["files"][0]["path"] = "../../outside.txt"
        self.write_catalog()
        with self.assertRaises(CatalogError):
            validate(self.root)

    def test_source_symlink_rejected(self):
        outside = self.base / "outside.txt"
        outside.write_text("outside")
        (self.root / "skills/muse-seo-demo/references/link.txt").symlink_to(outside)
        with self.assertRaises(CatalogError):
            validate(self.root)

    def test_destinations_source_managed_traversal_symlink_rejected(self):
        selected = self.chosen()
        link = self.base / "linked"
        link.symlink_to(self.root, target_is_directory=True)
        for destination in [self.root / "installed", self.base / "remote-skills", self.base / "a/../target", link / "skills"]:
            with self.subTest(destination=destination), self.assertRaises(install.InstallError):
                install.install(self.root, destination, selected)

    def test_extra_existing_file_is_conflict(self):
        install.install(self.root, self.destination, self.chosen("seo"))
        (self.destination / "muse-seo-demo/private.txt").write_text("preserve")
        with self.assertRaises(install.InstallError):
            install.install(self.root, self.destination, self.chosen("seo"))

    def test_failed_promotion_rolls_back_only_new_folders(self):
        self.destination.mkdir(parents=True)
        marker = self.destination / "keep.txt"
        marker.write_text("preserve")
        original = install.os.replace
        calls = 0
        def fail_second(source, target):
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError("Simulated interrupted publication")
            return original(source, target)
        with patch.object(install.os, "replace", side_effect=fail_second), self.assertRaises(OSError):
            install.install(self.root, self.destination, self.chosen())
        self.assertEqual([p.name for p in self.destination.iterdir()], ["keep.txt"])
        self.assertEqual(marker.read_text(), "preserve")

    def test_missing_resource_rejected(self):
        (self.root / "skills/muse-seo-demo/references/guide.md").unlink()
        self.refresh()
        with self.assertRaises(CatalogError):
            validate(self.root)

    def test_bad_python_and_name_rejected(self):
        script = self.root / "skills/muse-seo-demo/scripts/sample.py"
        script.write_text("def broken(:\n")
        self.refresh()
        with self.assertRaises(CatalogError):
            validate(self.root)
        script.write_text("pass\n")
        skill = self.root / "skills/muse-seo-demo/SKILL.md"
        skill.write_text(skill.read_text().replace("name: muse-seo-demo", "name: different"))
        self.refresh()
        with self.assertRaises(CatalogError):
            validate(self.root)

    def test_existing_lock_is_not_removed(self):
        self.destination.mkdir(parents=True)
        lock = self.destination / ".muse-dot-install.lock"
        lock.write_text("another writer")
        with self.assertRaises(install.InstallError):
            install.install(self.root, self.destination, self.chosen())
        self.assertEqual(lock.read_text(), "another writer")

    def test_cli_list_without_destination_and_install_requires_it(self):
        cmd = [sys.executable, "-B", str(REPO / "scripts/install.py"), "--root", str(self.root)]
        listed = subprocess.run(cmd + ["--group", "seo", "--list"], capture_output=True, text=True)
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertEqual(json.loads(listed.stdout)["selected"], 1)
        missing = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(missing.returncode, 2)


if __name__ == "__main__":
    unittest.main()
