---
title: Requirements
description: Refined requirements for the Python CLI alarm clock assignment.
tags:
  - requirements
  - planning
  - scope
  - assignment
  - alarm-clock-cli
related:
  - implementation-plan.md
  - ../architecture/cli-contract.md
  - ../validation/test-plan.md
---

# Requirements

## Source Prompt

Build an alarm clock as a Python CLI application for a 30-minute Senior Software Engineer exercise.

## Hard Constraints

- Must be a Python command-line application.
- Must not include a web UI.
- Must not use React.
- Must not use a database.
- Must include source code and README in a GitHub repository.
- Must include a narrated screen recording of the process.

## Refined MVP

The minimum useful product is a terminal alarm that:

- Accepts a target time in local `HH:MM` format.
- Accepts a relative duration such as `10s`, `5m`, or `1h` for quick demos.
- Accepts an optional label.
- Validates the supplied time.
- Calculates the next alarm occurrence.
- Waits until the scheduled time.
- Prints a visible terminal notification.
- Exits cleanly on `Ctrl+C`.

## Success Criteria

- A reviewer can run the application from the README.
- Invalid input produces clear feedback.
- Past `HH:MM` values schedule for tomorrow and are documented.
- The implementation is small enough to explain in a short recording.
- Tradeoffs are explicit rather than hidden.

## Out Of Scope

- Web interface.
- Persistent storage.
- User accounts.
- Background services.
- Cross-device sync.
- Complex recurring schedules.
