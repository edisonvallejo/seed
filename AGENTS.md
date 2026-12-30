# AGENTS.md

Lifecycle: **Requirements -> Design/Docs -> TDD (Red -> Green -> Refine) -> CI Traceability Report**.

## Traceability Tags

| Artifact | Location | Convention |
| :--- | :--- | :--- |
| Requirements | `docs/requirements/REQ-XXX.md` | YAML frontmatter: `id`, `title`, `status` (`draft` \| `approved` \| `deprecated`), `priority`, `targets` |
| Design Specs | `docs/design/DES-XXX.md` | YAML frontmatter: `satisfies: [REQ-XXX, ...]` |
| Code | `cpp/`, `rust/` | `// @req REQ-XXX` |
| Tests | `cpp/`, `rust/` | `// @verifies REQ-XXX` directly above `TEST(...)`/`TEST_F(...)` (C++) or `#[test]` (Rust) |

## Workspace Skills (`.agents/skills/`)

| Stage | Draft | Review |
| :--- | :--- | :--- |
| Requirements | `req-draft` | `req-review` |
| Design Specs | `design-draft` | `design-review` |
| Code & Tests | `impl-and-test` | `code-review` |

## Commands (`Makefile`)

```bash
make cpp-check && make cpp-test && make rust-check && make rust-test && make tools-test
make report          # or: make report-strict (CI gate)
```

## Standing Rules

- Follow `docs/guidelines/{docs,design,coding}.md` and `docs/templates/`.
- New requirements start as `status: draft`; never mark `approved` without user confirmation.
- Enforce bidirectional traceability: every `approved` requirement requires a linked `DES-XXX`, `@req` implementation, and passing `@verifies` test per active target language—and all production code/tests map back to requirements.
- Run relevant tests and `make report` (or `make report-strict`) after spec, code, or test changes.
