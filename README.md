# onboarding-run-check

> Check onboarding task lists for environment, test, and rollback coverage.

## Runbook Overview

Check onboarding task lists for environment, test, and rollback coverage. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 26

Accepts onboarding checklist. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 26

```bash
python -m pip install -e ".[dev]"
onboarding-run-check examples/sample.txt
onboarding-run-check examples/sample.txt --json --fail-on medium
python -m onboarding_run_check --help
```

## Rule Surface 26

| Rule | Severity | Meaning |
|---|---:|---|
| `missing-env` | high | environment setup missing |
| `missing-test-command` | medium | test command missing |
| `missing-rollback` | low | rollback note missing |

## Validation Notes 26

```bash
ruff check .
pytest
python -m onboarding_run_check --help
```

Example risky input:

```text
setup env missing test command missing rollback none
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
