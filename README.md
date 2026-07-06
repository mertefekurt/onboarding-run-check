# Onboarding Run Check

Check onboarding task lists for environment, test, and rollback coverage.

## First impression

![Onboarding Run Check cover](assets/readme-cover.svg)

When this tool reports something, I want the finding to be boringly explicit: what matched, how severe it is, and what a reviewer should clean up.

## Tripwires

- `missing-env` (high): environment setup missing. Fix: document environment setup.
- `missing-test-command` (medium): test command missing. Fix: add verification command.
- `missing-rollback` (low): rollback note missing. Fix: add recovery step.

## Runbook

```bash
git clone https://github.com/mertefekurt/onboarding-run-check.git
cd onboarding-run-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Then:

```bash
onboarding-run-check examples/sample.txt
onboarding-run-check examples/sample.txt --json
```

## Development note

The policy lives in `rules.py`; parsing and rendering stay separate so the rule list is easy to audit.
