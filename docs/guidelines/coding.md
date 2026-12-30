# Coding Guidelines

**Goal:** Write minimal, verifiable code that traces bidirectionally to requirements.

## Workflow

```mermaid
flowchart LR
    R[REQ-XXX] --> D["DES-XXX & Docs"]
    D --> Red["Red: Failing Test"]
    Red --> Green["Green: Minimal Code"]
    Green --> Ref[Refine]
    Ref --> Red
    Ref --> T[make report-strict]
```

1. **Spec before code:** Align on `REQ-XXX.md` and update `DES-XXX.md` and affected docs first.
2. **Test-Driven Development (TDD):** Add a failing test for one acceptance criterion (**Red**), write the minimal code to pass (**Green**), then simplify while keeping tests green (**Refine**).
3. **Bidirectional traceability:** Tag code and tests per `AGENTS.md`—every `approved` requirement has code and passing tests, and every production feature and test maps back to a requirement (no untraceable code or orphan tests).

## C++ Guidelines
- Follow the [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) — enforced automatically via `cpp/.clang-tidy` (`make cpp-check` and CI).
- **Ownership & Resource Acquisition Is Initialization (RAII):** Prefer value semantics and smart pointers (`std::unique_ptr`); avoid owning raw pointers (Rule of Zero).
- **Memory:** Prefer fixed/stack storage (`std::array`, `constexpr`) over unnecessary dynamic allocation.
- **Types & Safety:** Use `std::optional`, `std::span`, `const`, `noexcept`, and `[[nodiscard]]`; avoid undefined behavior (UB) and compile warning-free (`-Wall -Wextra -Wpedantic` / `/W4`).

## Rust Guidelines
- Keep `cargo fmt --check` and `cargo clippy -- -D warnings` clean.
- Handle errors explicitly with `Option`/`Result`; avoid unexpected `unwrap()`/`panic!()` in library code.

## Review Criteria
- **Traceability:** Bidirectional `REQ <-> Code <-> Tests` verified by `make report-strict`?
- **TDD & Coverage:** Tests cover acceptance criteria, boundaries, and failure paths?
- **Language Standards:** Zero warnings; complies with C++ Core Guidelines / Rust lints?
- **Simplicity:** Minimal, readable, and free of dead code?
