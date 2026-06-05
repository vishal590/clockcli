---
title: Test Plan
description: Manual and automated validation checklist for the Alarm Clock CLI.
tags:
  - validation
  - testing
  - manual-tests
  - automated-tests
  - alarm-clock-cli
related:
  - ../planning/requirements.md
  - ../architecture/cli-contract.md
  - ../submission/screen-recording.md
---

# Test Plan

## Manual Validation

- Set an alarm one minute in the future and confirm it fires.
- Set an alarm ten seconds in the future with `--in 10s` and confirm it fires.
- Try an invalid hour, such as `25:00`.
- Try an invalid minute, such as `09:99`.
- Try a malformed value, such as `soon`.
- Try a past time and confirm it schedules for tomorrow.
- Press `Ctrl+C` while waiting and confirm clean shutdown.

## Automated Validation

Recommended tests:

- Parse valid `HH:MM` values.
- Reject invalid `HH:MM` values.
- Parse valid relative durations.
- Reject invalid relative durations.
- Calculate today's alarm when the time is still upcoming.
- Calculate tomorrow's alarm when the time has already passed.

Suggested command:

```bash
python -m unittest discover -s tests
```

## Review Criteria

- Behavior matches the CLI contract.
- Error messages are useful.
- Tests focus on deterministic logic rather than long waits.
- The app remains simple and readable.
