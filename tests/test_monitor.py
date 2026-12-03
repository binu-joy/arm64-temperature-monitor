import contextlib
import io
import pathlib
import unittest
from unittest import mock

import monitor

SAMPLE = str(pathlib.Path(__file__).resolve().parent.parent / "samples" / "telemetry.csv")


class AlertRule(unittest.TestCase):
    def setUp(self):
        self.readings = monitor.load(SAMPLE)

    def test_reading_exactly_at_threshold_alerts(self):
        self.assertIn((10, 26.0), monitor.alerts(self.readings, 26))

    def test_reading_just_below_threshold_does_not_alert(self):
        self.assertNotIn((10, 26.0), monitor.alerts(self.readings, 26.1))

    def test_default_threshold_finds_two_alerts(self):
        self.assertEqual(monitor.alerts(self.readings, 28), [(15, 29.2), (20, 28.1)])


class ArchitectureGuard(unittest.TestCase):
    def run_guarded(self, machine):
        stdout, stderr = io.StringIO(), io.StringIO()
        with mock.patch("platform.system", return_value="Linux"), \
             mock.patch("platform.machine", return_value=machine), \
             contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = monitor.main(["--require-arm64", SAMPLE])
        return code, stdout.getvalue(), stderr.getvalue()

    def test_x86_64_is_refused(self):
        code, _, stderr = self.run_guarded("x86_64")
        self.assertEqual(code, 2)
        self.assertIn("expected Arm64 Linux, found Linux/x86_64", stderr)

    def test_aarch64_is_accepted(self):
        code, stdout, _ = self.run_guarded("aarch64")
        self.assertEqual(code, 0)
        self.assertIn("Readings: 5 | Alerts: 2 | Threshold: 28 C", stdout)


if __name__ == "__main__":
    unittest.main()
