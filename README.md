# onboarding-run-check

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check onboarding-run-check`. This repository is archived.

Check onboarding task lists for environment, test, and rollback coverage.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `missing-env` | high | Environment setup missing | Document environment setup |
| `missing-test-command` | medium | Test command missing | Add verification command |
| `missing-rollback` | low | Rollback note missing | Add recovery step |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/onboarding-run-check.git
cd onboarding-run-check
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
setup env missing test command missing rollback none
```

```bash
onboarding-run-check examples/sample.txt
```

```text
# onboarding-run-check report

risk level: **high**
score: `9`
records scanned: `1`

## Findings

- **high** `missing-env` in `line:1`: environment setup missing
  - recommendation: document environment setup
- **medium** `missing-test-command` in `line:1`: test command missing
  - recommendation: add verification command
- **low** `missing-rollback` in `line:1`: rollback note missing
  - recommendation: add recovery step
```

A record that passes every check looks like this:

```text
setup env documented test command pytest rollback git revert
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/onboarding_run_check/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
