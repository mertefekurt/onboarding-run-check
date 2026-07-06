# Onboarding Run Check

![Onboarding Run Check cover](assets/readme-cover.svg)

Check onboarding task lists for environment, test, and rollback coverage.

## Before the fix

```text
risky: setup env missing test command missing rollback none
clean: setup env documented test command pytest rollback git revert
```

## Review notes

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `missing-env` | high | environment setup missing | document environment setup |
| `missing-test-command` | medium | test command missing | add verification command |
| `missing-rollback` | low | rollback note missing | add recovery step |

## Finding map

![Workflow diagram](assets/readme-diagram.svg)

## Command path

```bash
git clone https://github.com/mertefekurt/onboarding-run-check.git
cd onboarding-run-check
python -m pip install -e ".[dev]"
onboarding-run-check examples/sample.txt
```
