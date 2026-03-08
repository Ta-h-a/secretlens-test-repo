# SecretLens Test Repo

This repository is used to test the [SecretLens](https://github.com/Ta-h-a/secretlens-test-repo)
Rust-based pre-commit secret detection engine.

## What it tests

- AWS access key detection (SEC-001)
- Generic API key detection (SEC-002)
- Hardcoded passwords (SEC-004)
- Python `eval()` / `exec()` AST detection (AST-PY-001/002)
- JavaScript `eval()` AST detection (AST-JS-001)
- Weak crypto `md5` (AST-JS-002)

## Setup

See `hooks/` for the pre-commit hook installation instructions.
