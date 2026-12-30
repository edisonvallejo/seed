# seed

Minimal, language-agnostic template core for a **Requirements -> Design -> TDD -> CI Traceability Report** workflow.

## Language Templates (Start Here)

- **C++20:** [edisonvallejo/seed-cpp](https://github.com/edisonvallejo/seed-cpp)
- **Rust:** [edisonvallejo/seed-rust](https://github.com/edisonvallejo/seed-rust)

Shared guidelines, spec templates, agent skills, PR template, and traceability tooling live here and sync automatically to downstream language templates via pull requests (`.github/workflows/sync-downstream.yml`).

## Structure

```text
seed/
├── AGENTS.md           # Traceability conventions, agent rules, workspace skills
├── Makefile            # Tooling tests and report shortcuts
├── .agents/skills/     # Drafting & review skills (req, design, impl/test)
├── .github/            # PR template, CI, and downstream template sync workflow
├── docs/
│   ├── guidelines/     # Shared doc, design & coding standards
│   └── templates/      # Blank REQ and DES templates
├── tools/              # Shared traceability reporter + unit tests
└── reports/            # Generated reports (gitignored)
```

## Quickstart

Requires **Python 3.9+**.

```bash
make tools-test   # Run traceability tool unit tests
make report       # Generate reports/traceability.md & .json
```

See [AGENTS.md](AGENTS.md) for conventions and skills, and `docs/guidelines/` ([docs](docs/guidelines/docs.md), [design](docs/guidelines/design.md), [coding](docs/guidelines/coding.md)) for standards.
