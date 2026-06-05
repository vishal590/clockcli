---
title: CLI Contract
description: Planned command-line interface, arguments, examples, and error behavior.
tags:
  - cli
  - interface
  - usage
  - architecture
  - alarm-clock-cli
related:
  - overview.md
  - ../planning/requirements.md
  - ../validation/test-plan.md
---

# CLI Contract

## Primary Command

```bash
python alarm.py --at 07:30
```

## Additional Command Shapes

```bash
python alarm.py --at 14:05 --label "Standup"
python alarm.py --in 10m
python alarm.py --in 10s --label "Demo"
```

## Input Rules

- `--at` accepts `HH:MM` in 24-hour local time.
- `--in` accepts a positive duration with `s`, `m`, or `h` units.
- Hours must be `00` through `23`.
- Minutes must be `00` through `59`.
- Past `HH:MM` values schedule for tomorrow.

## Output Expectations

The CLI should print:

- The scheduled alarm time.
- Optional label, if provided.
- A clear notification when the alarm fires.
- A short cancellation message when interrupted.

## Error Behavior

Invalid input should exit non-zero and explain what needs to change.

Examples:

```text
Invalid time '25:99'. Expected HH:MM in 24-hour format.
Invalid duration '10'. Expected a positive duration like 10s, 5m, or 1h.
```
