#!/usr/bin/env python3
"""Unit tests for tools/init-project.py (template-only; removed on bootstrap)."""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
INIT_PATH = REPO_ROOT / "tools" / "init-project.py"

spec = importlib.util.spec_from_file_location("init_project_mod", INIT_PATH)
assert spec and spec.loader
init_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(init_mod)

sys.path.insert(0, str(REPO_ROOT / "tools"))
import generate_report as tr  # noqa: E402


def _copy_template_repo(dst: Path) -> Path:
    shutil.copytree(
        REPO_ROOT,
        dst,
        ignore=shutil.ignore_patterns(".git", "build", "target", "__pycache__", "reports"),
    )
    return dst


class InitProjectTests(unittest.TestCase):
    def _assert_bootstrapped_tools_tests_pass(self, root: Path) -> None:
        self.assertFalse((root / "tools/init-project.py").exists())
        self.assertFalse((root / "tools/test_init_project.py").exists())
        self.assertFalse((root / ".github/workflows/publish-templates.yml").exists())
        proc = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", str(root / "tools"), "-v"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_seed_template_baseline_traceability(self) -> None:
        report = tr.build_report(REPO_ROOT)
        self.assertEqual(report["summary"]["approved_requirements"], 3)
        self.assertEqual(report["summary"]["approved_with_design"], 3)
        self.assertEqual(report["summary"]["approved_with_code"], 3)
        self.assertEqual(report["summary"]["approved_with_tests"], 3)
        md = tr.render_markdown(report)
        self.assertIn("REQ-001", md)
        self.assertIn("DES-001", md)

    def test_both_languages_keeps_example_and_renames_all_tokens(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _copy_template_repo(Path(tmp) / "proj")
            init_mod.init_project(root, name="my-app", lang="both", clean_example=False)

            self.assertTrue((root / "cpp/include/my_app/ring_buffer.hpp").is_file())
            self.assertFalse((root / "cpp/include/seed").exists())
            self.assertTrue((root / "rust/crates/my_app_core/src/lib.rs").is_file())
            self.assertFalse((root / "rust/crates/seed_core").exists())

            cmake = (root / "cpp/CMakeLists.txt").read_text(encoding="utf-8")
            self.assertIn("project(my_app", cmake)
            self.assertIn("MY_APP_BUILD_TESTS", cmake)
            self.assertNotIn("seed_core", cmake)

            des = (root / "docs/design/DES-001.md").read_text(encoding="utf-8")
            self.assertIn("cpp/include/my_app/ring_buffer.hpp", des)
            self.assertIn("rust/crates/my_app_core/src/lib.rs", des)
            self.assertIn("(`my_app`)", des)
            self.assertNotIn("seed_core", des)

            report = tr.build_report(root)
            self.assertEqual(report["summary"]["approved_requirements"], 3)
            self.assertEqual(report["summary"]["approved_with_design"], 3)
            self.assertEqual(report["summary"]["approved_with_code"], 3)
            self.assertEqual(report["summary"]["approved_with_tests"], 3)
            self._assert_bootstrapped_tools_tests_pass(root)

    def test_cpp_clean_example_removes_rust_and_writes_starter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _copy_template_repo(Path(tmp) / "proj")
            init_mod.init_project(root, name="fast-queue", lang="cpp", clean_example=True)

            self.assertFalse((root / "rust").exists())
            self.assertEqual(list((root / "docs/design").glob("DES-*.md")), [])
            self.assertTrue((root / "cpp/include/fast_queue/core.hpp").is_file())
            self.assertTrue((root / "cpp/tests/test_core.cpp").is_file())
            self.assertIn(
                "tests/test_core.cpp",
                (root / "cpp/CMakeLists.txt").read_text(encoding="utf-8"),
            )
            req = (root / "docs/requirements/REQ-001.md").read_text(encoding="utf-8")
            self.assertIn("id: REQ-001", req)
            self.assertNotIn("REQ-XXX", req)
            self.assertIn("targets: [cpp]", req)
            self.assertTrue(tr.build_report(root)["summary"]["strict_pass"])
            readme = (root / "README.md").read_text(encoding="utf-8")
            self.assertIn("make cpp-test", readme)
            self.assertNotIn("rust-test", readme)
            self._assert_bootstrapped_tools_tests_pass(root)

    def test_rust_clean_example_removes_cpp_and_writes_starter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = _copy_template_repo(Path(tmp) / "proj")
            init_mod.init_project(root, name="net_io", lang="rust", clean_example=True)

            self.assertFalse((root / "cpp").exists())
            crate_toml = (root / "rust/crates/net_io_core/Cargo.toml").read_text(encoding="utf-8")
            self.assertIn('name = "net_io_core"', crate_toml)
            lib_rs = (root / "rust/crates/net_io_core/src/lib.rs").read_text(encoding="utf-8")
            self.assertIn("pub fn version()", lib_rs)
            req = (root / "docs/requirements/REQ-001.md").read_text(encoding="utf-8")
            self.assertIn("id: REQ-001", req)
            self.assertNotIn("REQ-XXX", req)
            self.assertTrue(tr.build_report(root)["summary"]["strict_pass"])
            readme = (root / "README.md").read_text(encoding="utf-8")
            self.assertIn("make rust-check && make rust-test", readme)
            self.assertNotIn("cpp-test", readme)
            self._assert_bootstrapped_tools_tests_pass(root)

    def test_invalid_project_name_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rc = init_mod.main(["--name", "BadName!", "--lang", "cpp", "--repo-root", tmp])
            self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
