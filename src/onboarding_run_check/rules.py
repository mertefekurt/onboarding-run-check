from __future__ import annotations

from onboarding_run_check.models import Rule

PROJECT_NAME = 'onboarding-run-check'
SUMMARY = 'Check onboarding task lists for environment, test, and rollback coverage.'
SAMPLE_RISK = 'setup env missing test command missing rollback none'
SAMPLE_CLEAN = 'setup env documented test command pytest rollback git revert'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='missing-env',
        severity='high',
        pattern='env\\s+(missing|none|unknown)',
        message='environment setup missing',
        recommendation='document environment setup',
    ),
    Rule(
        code='missing-test-command',
        severity='medium',
        pattern='test command\\s+(missing|none|unknown)',
        message='test command missing',
        recommendation='add verification command',
    ),
    Rule(
        code='missing-rollback',
        severity='low',
        pattern='rollback\\s+(none|missing|unknown)',
        message='rollback note missing',
        recommendation='add recovery step',
    ),
)
