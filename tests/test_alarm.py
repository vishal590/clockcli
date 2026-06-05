import unittest
from datetime import datetime, timedelta

from alarm import (
    AlarmInputError,
    build_alarm_request,
    next_alarm_datetime,
    parse_clock_time,
    parse_duration,
)


class ClockTimeParsingTests(unittest.TestCase):
    def test_parse_valid_clock_time(self):
        self.assertEqual(parse_clock_time("07:30"), (7, 30))
        self.assertEqual(parse_clock_time("23:59"), (23, 59))

    def test_rejects_malformed_clock_time(self):
        with self.assertRaises(AlarmInputError):
            parse_clock_time("7:30")

        with self.assertRaises(AlarmInputError):
            parse_clock_time("soon")

    def test_rejects_out_of_range_clock_time(self):
        with self.assertRaises(AlarmInputError):
            parse_clock_time("24:00")

        with self.assertRaises(AlarmInputError):
            parse_clock_time("09:60")


class DurationParsingTests(unittest.TestCase):
    def test_parse_valid_duration(self):
        self.assertEqual(parse_duration("10s"), timedelta(seconds=10))
        self.assertEqual(parse_duration("5m"), timedelta(minutes=5))
        self.assertEqual(parse_duration("1h"), timedelta(hours=1))

    def test_rejects_invalid_duration(self):
        invalid_values = ["0s", "10", "m", "1d", "-5m"]

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaises(AlarmInputError):
                    parse_duration(value)


class SchedulingTests(unittest.TestCase):
    def test_next_alarm_today_when_time_is_upcoming(self):
        now = datetime(2026, 6, 5, 8, 15, 30)
        target = next_alarm_datetime(8, 16, now)

        self.assertEqual(target, datetime(2026, 6, 5, 8, 16, 0))

    def test_next_alarm_tomorrow_when_time_has_passed(self):
        now = datetime(2026, 6, 5, 8, 15, 30)
        target = next_alarm_datetime(8, 15, now)

        self.assertEqual(target, datetime(2026, 6, 6, 8, 15, 0))


class AlarmRequestTests(unittest.TestCase):
    def test_build_alarm_request_from_clock_time(self):
        now = datetime(2026, 6, 5, 8, 15, 30)
        request = build_alarm_request("09:00", None, "Standup", now)

        self.assertEqual(request.target, datetime(2026, 6, 5, 9, 0, 0))
        self.assertEqual(request.label, "Standup")

    def test_build_alarm_request_from_relative_duration(self):
        now = datetime(2026, 6, 5, 8, 15, 30)
        request = build_alarm_request(None, "10s", None, now)

        self.assertEqual(request.target, datetime(2026, 6, 5, 8, 15, 40))
        self.assertIsNone(request.label)


if __name__ == "__main__":
    unittest.main()
