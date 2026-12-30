# AGENTS.md

Lifecycle: **Requirements -> Design/Docs -> TDD (Red -> Green -> Refine) -> CI Traceability Report**.

## Traceability Tags

| Artifact | Location | Convention |
| :--- | :--- | :--- |
| Requirements | `docs/requirements/REQ-XXX.md` | YAML frontmatter: `id`, `title`, `status` (`draft` \| `approved` \| `deprecated`), `priority`, `targets` |
| Design Specs | `docs/design/DES-XXX.md` | YAML frontmatter: `satisfies: [REQ-XXX, ...]` |
| Code | source files | `// @req REQ-XXX` |
| Tests | test files | `// @verifies REQ-XXX` directly above each test case |

## Workspace Skills (`.agents/skills/`)

| Stage | Draft | Review |
| :--- | :--- | :--- |
| Requirements | `req-draft` | `req-review` |
| Design Specs | `design-draft` | `design-review` |
| Code & Tests | `impl-and-test` | `code-review` |

## Commands (`Makefile`)

```bash
make tools-test      # Run traceability tool unit tests
make report          # Generate reports/traceability.md & .json
```

## Standing Rules

- Follow `docs/guidelines/{docs,design,coding}.md` and `docs/templates/`.
- Keep `seed` language-agnostic: language-specific code, guidelines, and CI live in downstream templates (`seed-cpp`, `seed-rust`).
- Run `make tools-test` after modifying tooling or specs.
