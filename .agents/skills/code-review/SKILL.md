---
name: code-review
description: >-
  Use this skill when reviewing C++ or Rust code and test changes for
  correctness, requirement alignment, language standards, and traceability coverage.
---

# Review Code and Tests (`code-review`)

Audit code and test changes against linked specs, `docs/guidelines/coding.md`, and `AGENTS.md`.

## Checklist

1. **Spec & Bidirectional Traceability**: Every `REQ-XXX` criterion and `DES-XXX` invariant is met, and all production code/tests trace back to requirements with meaningful tags (per `AGENTS.md`).
2. **TDD & Edge Cases**: Tests exercise happy paths, boundaries, and failure modes—no skipped or weakened criteria.
3. **Standards & Simplicity**: Complies with `docs/guidelines/coding.md` (language rules, zero warnings, minimal/dead-code-free).
4. **Verification**: Active toolchain tests and `make report-strict` pass (per `AGENTS.md`).

## Output

List findings by severity (`Critical`, `Major`, `Minor`) with `file:line`, plus **Verdict** (`Approve` | `Request Changes`).
