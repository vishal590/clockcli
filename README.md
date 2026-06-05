# Alarm Clock CLI

Python CLI alarm clock built for a 30-minute Senior Software Engineer exercise.

The goal is to deliver a small, reliable command-line application while showing clear engineering decisions: requirement refinement, scoped design, AI-assisted planning, review, and validation.

## Assignment

Build an alarm clock as a Python CLI application.

Constraints:

- CLI only.
- No web UI.
- No React.
- No database.
- Include source code and README in a GitHub repository.
- Include a narrated screen recording of the process.

## Implemented Scope

This implementation is a simple terminal alarm clock:

- Accept an alarm time in `HH:MM` local time.
- Accept a relative duration such as `10s`, `5m`, or `1h`.
- Accept an optional alarm label.
- Validate user input.
- Wait until the target time.
- Print a clear alarm notification when the alarm fires.
- Exit cleanly when interrupted with `Ctrl+C`.

Past `HH:MM` values schedule for the next day. For example, if the current time is `14:00`, then `--at 13:30` schedules the alarm for `13:30` tomorrow.

The app uses only the Python standard library.

## Requirements

- Python 3.10 or newer.

## Usage

```bash
python alarm.py --at 07:30
python alarm.py --at 14:05 --label "Standup"
python alarm.py --in 10s
python alarm.py --in 5m --label "Stretch break"
```

Show help:

```bash
python alarm.py --help
```

## Design Decisions

- Use Python standard library first.
- Keep the CLI contract small and easy to explain.
- Separate time parsing from waiting logic so core behavior can be tested.
- Treat invalid input as a first-class user experience problem.
- Prefer a complete minimal implementation over many incomplete features.
- Include `--in` duration support so the screen recording can demonstrate a real alarm without waiting for a full clock minute.

## Validation

Manual checks:

- Run a valid alarm a few seconds in the future.
- Confirm invalid time formats fail with helpful messages.
- Confirm past `HH:MM` values schedule for tomorrow.
- Confirm `Ctrl+C` exits cleanly.
- Confirm README examples match the actual CLI.

Run automated tests:

```bash
python -m unittest discover -s tests
```

## AI-Assisted Workflow

AI is used before coding to refine requirements, define scope, compare implementation tradeoffs, and produce an implementation plan. Generated suggestions should be reviewed against the assignment constraints before being accepted.

Key review questions:

- Does the implementation stay CLI-only?
- Is the feature set small enough for the time box?
- Are edge cases handled clearly?
- Can the result be explained in a short screen recording?

## Submission

Email:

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
