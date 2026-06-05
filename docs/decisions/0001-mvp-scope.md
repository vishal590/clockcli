---
title: "ADR 0001: MVP Scope"
description: Decision record for keeping the first alarm clock version small and CLI-focused.
tags:
  - adr
  - decision
  - mvp
  - scope
  - alarm-clock-cli
related:
  - ../planning/requirements.md
  - ../planning/implementation-plan.md
  - ../architecture/cli-contract.md
---

# ADR 0001: MVP Scope

## Status

Proposed

## Context

The assignment is a 30-minute build exercise. The evaluator is looking for engineering judgment, requirement refinement, AI direction, review, and validation more than feature count.

## Decision

Prioritize a small CLI alarm clock that supports a local `HH:MM` alarm, relative demo-friendly durations, optional labels, input validation, terminal notification, and clean cancellation.

## Consequences

Benefits:

- Keeps the implementation explainable.
- Leaves time for validation and README quality.
- Avoids unnecessary dependencies and platform-specific behavior.
- Makes the screen recording easier to validate with `--in 10s`.

Tradeoffs:

- No persistent alarm storage.
- No background daemon.
- No recurring alarms.
- No graphical or OS-native notifications.

## Related Documents

- [Requirements](../planning/requirements.md)
- [Implementation Plan](../planning/implementation-plan.md)
- [CLI Contract](../architecture/cli-contract.md)
