# seed

Minimal **C++20** / **Rust** template repository with a **Requirements -> Design -> Code -> Tests -> CI Report** workflow.

## Structure

```text
seed/
├── AGENTS.md           # Traceability tags, agent rules, workspace skills
├── Makefile            # Build, test, and report targets
├── .agents/skills/     # Drafting & review skills (req, design, impl/test)
├── .github/            # PR template & auto-detecting C++/Rust CI
├── docs/
│   ├── guidelines/     # Doc, design & coding standards
│   ├── templates/      # Blank REQ and DES templates
│   ├── requirements/   # Example: REQ-001..003
│   └── design/         # Example: DES-001
├── cpp/                # C++20 CMake + GoogleTest workspace
├── rust/               # Rust Cargo workspace
├── tools/              # Traceability reporter + init-project.py
└── reports/            # Generated reports (gitignored)
```

## Prerequisites & Quickstart

Requires **CMake 3.21+** + **C++20 compiler** + **clang-tidy** (C++), **Rust/Cargo** (Rust), and **Python 3.9+**.

```bash
make cpp-check       # Run clang-tidy (C++ Core Guidelines)
make cpp-test        # Build & run C++ tests (writes reports/cpp-junit.xml)
make rust-check      # cargo fmt --check + clippy
make rust-test       # Run Rust tests (writes reports/rust-test-output.txt)
make tools-test      # Run Python tooling unit tests
make report          # Generate reports/traceability.md & .json
make report-strict   # Same, exiting non-zero on missing links or failures
```

**Example:** Zero-allocation `RingBuffer` traced end-to-end: [REQ-001](docs/requirements/REQ-001.md)–[REQ-003](docs/requirements/REQ-003.md) -> [DES-001](docs/design/DES-001.md) -> [ring_buffer.hpp](cpp/include/seed/ring_buffer.hpp) / [lib.rs](rust/crates/seed_core/src/lib.rs) -> [test_ring_buffer.cpp](cpp/tests/test_ring_buffer.cpp) -> `reports/traceability.md`.

## Bootstrap a New Project

- **1-click single-language templates** (auto-published from `seed`): [seed-cpp](https://github.com/edisonvallejo/seed-cpp) (C++20) or [seed-rust](https://github.com/edisonvallejo/seed-rust) (Rust).
- **Polyglot or custom bootstrap:** Click **Use this template** on `seed` (or `git clone`), then run:

```bash
python3 tools/init-project.py --name my-project --lang cpp                  # C++ only
python3 tools/init-project.py --name my-project --lang rust --clean-example # Rust only, blank starter
python3 tools/init-project.py --name my-project --lang both --clean-example # C++ + Rust, blank starter
```

See [AGENTS.md](AGENTS.md) for traceability conventions and skills, and `docs/guidelines/` ([docs](docs/guidelines/docs.md), [design](docs/guidelines/design.md), [coding](docs/guidelines/coding.md)) for standards.
