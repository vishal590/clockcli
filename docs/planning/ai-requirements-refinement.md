---
title: AI Requirements Refinement
description: Pre-coding requirement refinement, scope decisions, and implementation plan for the Alarm Clock CLI assignment.
tags:
  - ai-assisted-workflow
  - requirements-refinement
  - planning
  - scope
  - alarm-clock-cli
related:
  - requirements.md
  - implementation-plan.md
  - ../architecture/cli-contract.md
  - ../decisions/0001-mvp-scope.md
---

# AI Requirements Refinement

## Original Requirement Summary

Build an alarm clock as a Python CLI application for a 30-minute Senior Software Engineer exercise.

Constraints:

- CLI only.
- No web UI.
- No React.
- No database.
- Submit a GitHub repository with source and README.
- Submit a screen recording with narration.
- Show requirement refinement, design, implementation planning, review, and validation.

## Refined Problem Statement

Create a small terminal alarm clock that demonstrates practical engineering decisions more clearly than it demonstrates feature count.

The application should be easy for a reviewer to run, validate, and understand from the README and screen recording.

## Chosen MVP

- `--at HH:MM` schedules the next local occurrence of a 24-hour clock time.
- Past `HH:MM` values schedule for tomorrow.
- `--in 10s`, `--in 5m`, and `--in 1h` support short demos and manual validation.
- `--label` adds optional context to the alarm notification.
- Invalid input exits with a clear error.
- `Ctrl+C` cancels the wait cleanly.

## Rejected Or Deferred Features

- Persistent alarms.
- Multiple concurrent alarms.
- Recurring alarms.
- Snooze.
- OS-native notifications.
- Web UI.
- Database storage.

These were deferred because they add complexity that is not necessary to satisfy the time-boxed assignment or demonstrate the core engineering process.

## Design Direction

- Use only the Python standard library.
- Keep CLI parsing, input validation, scheduling, and waiting behavior clearly separated.
- Test deterministic logic without sleeping.
- Use a short live alarm for manual validation and screen recording.

## Validation Direction

Automated tests should cover:

- Valid and invalid `HH:MM` parsing.
- Valid and invalid relative duration parsing.
- Today-versus-tomorrow scheduling behavior.
- Alarm request construction.

Manual validation should cover:

- Help output.
- Invalid input messages.
- A short `--in 1s` or `--in 10s` alarm.
- Cancellation with `Ctrl+C`.

