"""A small Python CLI alarm clock."""

from __future__ import annotations

import argparse
import re
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timedelta


TIME_PATTERN = re.compile(r"^(?P<hour>\d{2}):(?P<minute>\d{2})$")
RELATIVE_PATTERN = re.compile(r"^(?P<amount>\d+)(?P<unit>[smh])$")


class AlarmInputError(ValueError):
    """Raised when the user provides an invalid alarm argument."""


@dataclass(frozen=True)
class AlarmRequest:
    target: datetime
    label: str | None = None


def parse_clock_time(value: str) -> tuple[int, int]:
    """Parse HH:MM in 24-hour local time."""

    match = TIME_PATTERN.fullmatch(value)
    if not match:
        raise AlarmInputError(
            f"Invalid time '{value}'. Expected HH:MM in 24-hour format."
        )

    hour = int(match.group("hour"))
    minute = int(match.group("minute"))

    if hour > 23 or minute > 59:
        raise AlarmInputError(
            f"Invalid time '{value}'. Hours must be 00-23 and minutes must be 00-59."
        )

    return hour, minute


def parse_duration(value: str) -> timedelta:
    """Parse a relative duration like 10s, 5m, or 1h."""

    match = RELATIVE_PATTERN.fullmatch(value)
    if not match:
        raise AlarmInputError(
            f"Invalid duration '{value}'. Expected a positive duration like 10s, 5m, or 1h."
        )

    amount = int(match.group("amount"))
    if amount <= 0:
        raise AlarmInputError("Duration must be greater than zero.")

    unit = match.group("unit")
    if unit == "s":
        return timedelta(seconds=amount)
    if unit == "m":
        return timedelta(minutes=amount)
    if unit == "h":
        return timedelta(hours=amount)

    raise AlarmInputError(
        f"Invalid duration '{value}'. Supported units are s, m, and h."
    )


def next_alarm_datetime(hour: int, minute: int, now: datetime | None = None) -> datetime:
    """Return the next local datetime for the requested HH:MM."""

    current = now or datetime.now()
    target = current.replace(hour=hour, minute=minute, second=0, microsecond=0)

    if target <= current:
        target += timedelta(days=1)

    return target


def build_alarm_request(
    at: str | None,
    relative: str | None,
    label: str | None,
    now: datetime | None = None,
) -> AlarmRequest:
    """Create a validated alarm request from parsed CLI values."""

    current = now or datetime.now()

    if at:
        hour, minute = parse_clock_time(at)
        target = next_alarm_datetime(hour, minute, current)
        return AlarmRequest(target=target, label=label)

    if relative:
        target = current + parse_duration(relative)
        return AlarmRequest(target=target, label=label)

    raise AlarmInputError("Provide either --at HH:MM or --in DURATION.")


def format_alarm(request: AlarmRequest) -> str:
    label = f" ({request.label})" if request.label else ""
    return f"{request.target.strftime('%Y-%m-%d %H:%M:%S')}{label}"


def wait_until(target: datetime) -> None:
    """Wait until target using short sleeps so Ctrl+C remains responsive."""

    while True:
        remaining = (target - datetime.now()).total_seconds()
        if remaining <= 0:
            return
        time.sleep(min(remaining, 1.0))


def ring(request: AlarmRequest) -> None:
    label = f" - {request.label}" if request.label else ""
    print(f"\nALARM{label}")
    print("\a", end="")


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Set a terminal alarm for a local time or relative duration."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--at",
        metavar="HH:MM",
        help="set an alarm for the next occurrence of HH:MM in local 24-hour time",
    )
    mode.add_argument(
        "--in",
        dest="relative",
        metavar="DURATION",
        help="set an alarm after a duration, such as 10s, 5m, or 1h",
    )
    parser.add_argument("--label", help="optional text shown when the alarm fires")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = create_parser()
    args = parser.parse_args(argv)

    try:
        request = build_alarm_request(args.at, args.relative, args.label)
    except AlarmInputError as exc:
        parser.error(str(exc))

    print(f"Alarm scheduled for {format_alarm(request)}")
    print("Press Ctrl+C to cancel.")

    try:
        wait_until(request.target)
    except KeyboardInterrupt:
        print("\nAlarm cancelled.")
        return 130

    ring(request)
    return 0


if __name__ == "__main__":
    sys.exit(main())
