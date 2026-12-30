---
name: impl-and-test
description: >-
  Use this skill when implementing code and automated tests in C++ and/or Rust
  from an approved DES-XXX design spec using TDD and verifying traceability and CI checks.
---

# Implement and Test (`impl-and-test`)

Implement `docs/design/DES-XXX.md` following `docs/guidelines/coding.md` (TDD + language standards) and `AGENTS.md` (tags + commands).

## Steps

1. **Read specs**: Read `DES-XXX.md` and every `REQ-XXX.md` in its `satisfies:` frontmatter.
2. **Red**: Write a failing test covering an acceptance criterion or edge case, tagged per `AGENTS.md`.
3. **Green**: Implement the minimal code matching `DES-XXX.md` to pass, tagged per `AGENTS.md`.
4. **Refine**: Simplify while keeping tests green and compliant with `docs/guidelines/coding.md`.
5. **Verify**: Run active toolchain tests and `make report-strict`; confirm `reports/traceability.md` shows `PASS` for all `approved` requirements.
6. **Next**: Recommend `code-review` before opening/merging a PR.
