#!/usr/bin/env python3
"""Bootstrap a newly cloned project from the `seed` repository template.

Removes itself and its unit test after bootstrapping.

Usage:
    python3 tools/init-project.py --name my-project --lang cpp
    python3 tools/init-project.py --name my-project --lang rust --clean-example
    python3 tools/init-project.py --name my-project --lang both
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from collections.abc import Iterable
from pathlib import Path

VALID_NAME_RE = re.compile(r"^[a-z][a-z0-9_-]*$")


def replace_in_file(path: Path, replacements: list[tuple[str, str]]) -> None:
    if not path.is_file():
        return
    content = path.read_text(encoding="utf-8")
    updated = content
    for old, new in replacements:
        updated = updated.replace(old, new)
    if updated != content:
        path.write_text(updated, encoding="utf-8")


def replace_in_paths(paths: Iterable[Path], replacements: list[tuple[str, str]]) -> None:
    for entry in paths:
        candidates = entry.rglob("*") if entry.is_dir() else [entry]
        for path in candidates:
            if path.is_file():
                replace_in_file(path, replacements)


def update_requirement_targets(req_file: Path, langs: list[str]) -> None:
    if not req_file.is_file():
        return
    text = req_file.read_text(encoding="utf-8")
    targets_str = "[" + ", ".join(langs) + "]"
    updated = re.sub(r"^targets:.*$", f"targets: {targets_str}", text, flags=re.MULTILINE)
    req_file.write_text(updated, encoding="utf-8")


def _clear_files(*dirs: Path, pattern: str = "*") -> None:
    for directory in dirs:
        if directory.is_dir():
            for path in directory.glob(pattern):
                if path.is_file():
                    path.unlink()


def write_clean_starter(repo_root: Path, pkg_name: str, langs: list[str]) -> None:
    req_dir = repo_root / "docs" / "requirements"
    _clear_files(req_dir, pattern="REQ-*.md")
    _clear_files(repo_root / "docs" / "design", pattern="DES-*.md")

    req_dst = req_dir / "REQ-001.md"
    shutil.copyfile(repo_root / "docs" / "templates" / "requirement.template.md", req_dst)
    replace_in_file(
        req_dst,
        [("REQ-XXX", "REQ-001"), ("Short Imperative Title", "Initial Core Capability")],
    )

    if "cpp" in langs:
        inc_dir = repo_root / "cpp" / "include" / pkg_name
        tests_dir = repo_root / "cpp" / "tests"
        _clear_files(inc_dir, tests_dir)

        (inc_dir / "core.hpp").write_text(
            f"""#pragma once

#include <string_view>

namespace {pkg_name} {{

// @req REQ-001
[[nodiscard]] inline constexpr std::string_view version() noexcept {{
  return "0.1.0";
}}

}}  // namespace {pkg_name}
""",
            encoding="utf-8",
        )
        (tests_dir / "test_core.cpp").write_text(
            f"""#include <gtest/gtest.h>

#include "{pkg_name}/core.hpp"

// @verifies REQ-001
TEST(CoreTest, ReportsVersion) {{
  EXPECT_FALSE({pkg_name}::version().empty());
}}
""",
            encoding="utf-8",
        )

    if "rust" in langs:
        lib_rs = repo_root / "rust" / "crates" / f"{pkg_name}_core" / "src" / "lib.rs"
        lib_rs.write_text(
            """//! Core crate starter module.

// @req REQ-001
#[must_use]
pub fn version() -> &'static str {
    env!("CARGO_PKG_VERSION")
}

#[cfg(test)]
mod tests {
    // @verifies REQ-001
    #[test]
    fn reports_version() {
        assert!(!super::version().is_empty());
    }
}
""",
            encoding="utf-8",
        )


def init_project(
    repo_root: Path,
    name: str,
    lang: str,
    clean_example: bool,
) -> None:
    if not VALID_NAME_RE.match(name):
        raise ValueError(
            f"Invalid project name '{name}'. Use lowercase letters, digits, '-' or '_', starting with a letter."
        )

    pkg_name = name.replace("-", "_")
    upper_name = pkg_name.upper()
    langs = ["cpp", "rust"] if lang == "both" else [lang]

    # 1. Remove unselected language workspace.
    for workspace in ("cpp", "rust"):
        if workspace not in langs and (repo_root / workspace).exists():
            shutil.rmtree(repo_root / workspace)

    # 2. Rename C++ paths & identifiers.
    if "cpp" in langs:
        old_inc = repo_root / "cpp" / "include" / "seed"
        new_inc = repo_root / "cpp" / "include" / pkg_name
        if old_inc.exists() and old_inc != new_inc:
            old_inc.rename(new_inc)

        cmake_replacements = [
            ("project(seed", f"project({pkg_name}"),
            ("SEED_BUILD_TESTS", f"{upper_name}_BUILD_TESTS"),
            ("SEED_USE_SYSTEM_GTEST", f"{upper_name}_USE_SYSTEM_GTEST"),
            ("seed_core", f"{pkg_name}_core"),
            ("seed_tests", f"{pkg_name}_tests"),
            *(
                [("tests/test_ring_buffer.cpp", "tests/test_core.cpp")]
                if clean_example
                else []
            ),
        ]
        replace_in_file(repo_root / "cpp" / "CMakeLists.txt", cmake_replacements)
        if not clean_example:
            replace_in_paths(
                [repo_root / "cpp" / "include", repo_root / "cpp" / "tests"],
                [
                    ("namespace seed", f"namespace {pkg_name}"),
                    ("seed::", f"{pkg_name}::"),
                    ('"seed/', f'"{pkg_name}/'),
                ],
            )

    # 3. Rename Rust paths & identifiers.
    if "rust" in langs:
        old_crate = repo_root / "rust" / "crates" / "seed_core"
        new_crate = repo_root / "rust" / "crates" / f"{pkg_name}_core"
        if old_crate.exists() and old_crate != new_crate:
            old_crate.rename(new_crate)

        rust_targets = (
            [repo_root / "rust" / "Cargo.toml", new_crate / "Cargo.toml"]
            if clean_example
            else [repo_root / "rust" / "Cargo.toml", repo_root / "rust" / "crates"]
        )
        replace_in_paths(rust_targets, [("seed_core", f"{pkg_name}_core")])

    # 4. Update requirement templates, specs, and starter files.
    update_requirement_targets(
        repo_root / "docs" / "templates" / "requirement.template.md", langs
    )

    if clean_example:
        write_clean_starter(repo_root, pkg_name, langs)
    else:
        for req_file in (repo_root / "docs" / "requirements").glob("REQ-*.md"):
            update_requirement_targets(req_file, langs)
        replace_in_paths(
            [repo_root / "docs" / "design"],
            [
                ("seed_core", f"{pkg_name}_core"),
                ("include/seed/", f"include/{pkg_name}/"),
                ("(`seed`)", f"(`{pkg_name}`)"),
            ],
        )

    lang_summary = " & ".join("C++20" if lang_id == "cpp" else "Rust" for lang_id in langs)
    cmds = [
        *(["make cpp-check && make cpp-test"] if "cpp" in langs else []),
        *(["make rust-check && make rust-test"] if "rust" in langs else []),
        "make report-strict",
    ]
    cmds_block = "\n".join(cmds)
    (repo_root / "README.md").write_text(
        f"""# {name}

Spec-driven {lang_summary} project bootstrapped from `seed`.

## Quickstart

```bash
{cmds_block}
```

See [AGENTS.md](AGENTS.md) for traceability conventions and skills, and `docs/guidelines/` ([docs](docs/guidelines/docs.md), [design](docs/guidelines/design.md), [coding](docs/guidelines/coding.md)) for standards.
""",
        encoding="utf-8",
    )

    # 5. Remove template-only files so bootstrapped repos stay clean and pass CI.
    for template_file in (
        "tools/init-project.py",
        "tools/test_init_project.py",
        ".github/workflows/publish-templates.yml",
    ):
        path = repo_root / template_file
        if path.is_file():
            path.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Initialize a cloned `seed` repository for a new project."
    )
    parser.add_argument(
        "--name",
        required=True,
        help="New project name (lowercase letters, digits, '-' or '_').",
    )
    parser.add_argument(
        "--lang",
        choices=["cpp", "rust", "both"],
        required=True,
        help="Target language workspace(s) to keep.",
    )
    parser.add_argument(
        "--clean-example",
        action="store_true",
        help="Remove the example RingBuffer specs/code/tests and create a minimal starter.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root directory (default: auto-detected).",
    )
    args = parser.parse_args(argv)

    try:
        init_project(
            repo_root=args.repo_root.resolve(),
            name=args.name,
            lang=args.lang,
            clean_example=args.clean_example,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print(
        f"Initialized project '{args.name}' (lang={args.lang}, clean_example={args.clean_example}) "
        f"in {args.repo_root.resolve()}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
