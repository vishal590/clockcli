# AGENTS.md

## Assignment Context

Build an alarm clock as a Python CLI application for a Senior Software Engineer 30-minute build exercise.

The evaluators care more about engineering judgment than feature volume. The submission should show how requirements were clarified, how scope was chosen, how AI was directed, how output was reviewed, and how the result was validated.

## Hard Requirements

- Build a Python CLI application.
- CLI only.
- Do not build a web UI.
- Do not use React.
- Do not use a database.
- Include source code in a GitHub repository.
- Include a README.
- Prepare a screen recording with narration explaining the process.

## Suggested Product Scope

Implement a small, reliable alarm clock CLI with focused behavior:

- Let the user set an alarm for a specific time.
- Support a clear time format, such as `HH:MM` in local time.
- Wait until the alarm time.
- Notify the user in the terminal when the alarm fires.
- Allow cancellation with `Ctrl+C`.
- Provide helpful validation errors for invalid times.

Optional features only if time permits:

- Alarm labels.
- Relative alarms, such as `--in 10m`.
- Multiple alarms.
- Snooze.
- Sound or terminal bell.
- Tests for time parsing and scheduling behavior.

Prefer a complete simple implementation over a broad incomplete one.

## Engineering Priorities

1. Keep the interface obvious and documented.
2. Use standard library Python unless a dependency clearly improves the result.
3. Separate parsing, scheduling, and CLI concerns enough to make the code testable.
4. Validate inputs explicitly.
5. Handle interrupts cleanly.
6. Avoid over-engineering features that do not improve the assignment signal.

## Recommended CLI Shape

Example commands:

```bash
python alarm.py --at 07:30
python alarm.py --at 14:05 --label "Standup"
python alarm.py --in 10m
```

If implementing only one mode, choose `--at HH:MM` first.

## Recommended Implementation Plan

1. Clarify requirements and define a small MVP.
2. Design the CLI contract and document examples.
3. Implement input parsing and validation.
4. Implement alarm scheduling with local system time.
5. Add terminal notification output.
6. Add focused tests for parsing and next-alarm calculation.
7. Write README with usage, decisions, tradeoffs, and validation steps.
8. Record a short narrated walkthrough showing requirements, AI usage, code review, and manual validation.

## Suggested File Structure

```text
clockcli/
  alarm.py
  README.md
  tests/
    test_alarm.py
```

If the project remains very small, a single `alarm.py` plus README is acceptable.

## README Expectations

The README should include:

- Problem statement.
- Chosen scope.
- Installation or setup instructions.
- Usage examples.
- Validation and test instructions.
- Design decisions.
- Known limitations and possible next steps.
- Brief note on AI-assisted workflow.

## Validation Checklist

Before submission, verify:

- Valid alarm time schedules correctly.
- Invalid time formats fail with useful errors.
- Past `HH:MM` values are handled intentionally, such as scheduling for tomorrow or rejecting with a clear message.
- `Ctrl+C` exits cleanly.
- README commands match the actual implementation.
- Tests pass with `python -m unittest discover -s tests`, if tests are included.

## Screen Recording Outline

Keep the recording concise and narrate:

1. The assignment requirements.
2. The AI-assisted requirement refinement and scope choice.
3. The implementation plan.
4. The code structure and important decisions.
5. The validation steps.
6. Tradeoffs and what would be improved with more time.

## Submission Email

Send the assignment to:

```text
akanksha.gadia@bettrhq.com
```

Subject:

```text
Senior Software Engineer - Assignment
```

Include:

- GitHub repository link.
- Screen recording link or attachment.
- CV.
- GitHub profile.
- LinkedIn profile.

## Email Draft

```text
Hi Akanksha,

Please find my Senior Software Engineer assignment submission below:

GitHub repository: <repo link>
Screen recording: <recording link>
CV: <CV link or attached>
GitHub: <GitHub profile link>
LinkedIn: <LinkedIn profile link>

Regards,
<Your Name>
```
