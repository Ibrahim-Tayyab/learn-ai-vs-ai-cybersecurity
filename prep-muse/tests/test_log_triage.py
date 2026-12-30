"""Tests for the synthetic defensive log-triage prototype.
PREP NOT GRADED. Run: python3 -m unittest discover -s tests -v
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "prototype"))
from log_triage import load_events, triage  # noqa: E402

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "sample",
                      "synthetic-logs.jsonl")


def ev(**kw):
    base = {"time": "10:00", "event": "login_success",
            "user": "synthetic.user", "role": "staff",
            "source": "192.0.2.10", "host": "synthetic-host"}
    base.update(kw)
    return base


class TriageTests(unittest.TestCase):
    def test_sample_file_loads_and_flags(self):
        findings = triage(load_events(SAMPLE))
        rules = {f["rule"] for f in findings}
        self.assertIn("failed_login_burst", rules)
        self.assertIn("off_hours_admin_login", rules)
        self.assertIn("security_tool_silent", rules)
        self.assertIn("repeated_denied_egress", rules)

    def test_quiet_day_no_findings(self):
        self.assertEqual(triage([ev(), ev(time="11:00")]), [])

    def test_burst_threshold(self):
        four = [ev(event="login_failure") for _ in range(4)]
        five = [ev(event="login_failure") for _ in range(5)]
        self.assertEqual(triage(four), [])
        self.assertEqual(len(triage(five)), 1)

    def test_off_hours_only_for_admin(self):
        self.assertEqual(triage([ev(time="03:00")]), [])
        findings = triage([ev(time="03:00", role="admin")])
        self.assertEqual(findings[0]["rule"], "off_hours_admin_login")

    def test_high_severity_first(self):
        events = [ev(time="02:00", role="admin"),
                  ev(event="security_tool_heartbeat_missed", tool="synthetic-edr")]
        findings = triage(events)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_auto_action_language(self):
        findings = triage(load_events(SAMPLE))
        for f in findings:
            self.assertTrue(f["action"].startswith("Human:"))


if __name__ == "__main__":
    unittest.main()
