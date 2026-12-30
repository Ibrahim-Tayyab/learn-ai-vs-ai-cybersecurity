#!/usr/bin/env python3
"""Synthetic defensive log-triage prototype. PREP NOT GRADED.

Reads invented JSONL log events and prints a human-review queue.
Defensive only: no network calls, no scanning, no blocking, no
automatic action. A named human approves every response.
Stdlib only, so it runs on a slow laptop.
"""
import json
import sys
from collections import Counter, defaultdict

FAILED_LOGIN_BURST = 5          # failures per user+source in the file
DENIED_EGRESS_REPEAT = 3        # denied egress events per host
OFF_HOURS = range(0, 6)         # 00:00-05:59 local, synthetic clock


def load_events(path):
    events = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#"):
                events.append(json.loads(line))
    return events


def triage(events):
    """Return a list of findings dicts, highest severity first."""
    findings = []
    failures = Counter()
    denied = Counter()
    for e in events:
        if e.get("event") == "login_failure":
            failures[(e.get("user", "?"), e.get("source", "?"))] += 1
        if e.get("event") == "egress_denied":
            denied[e.get("host", "?")] += 1
        if e.get("event") == "login_success" and e.get("role") == "admin":
            hour = int(str(e.get("time", "12:00"))[:2])
            if hour in OFF_HOURS:
                findings.append({
                    "severity": "medium",
                    "rule": "off_hours_admin_login",
                    "detail": f"admin {e.get('user')} logged in at {e.get('time')}",
                    "action": "Human: confirm with the person out-of-band; "
                              "review session activity before trusting it.",
                })
        if e.get("event") == "security_tool_heartbeat_missed":
            findings.append({
                "severity": "high",
                "rule": "security_tool_silent",
                "detail": f"{e.get('tool')} heartbeat missed on {e.get('host')}",
                "action": "Human: check host health; treat missing "
                          "telemetry as unknown, not as safe.",
            })
    for (user, source), count in sorted(failures.items()):
        if count >= FAILED_LOGIN_BURST:
            findings.append({
                "severity": "high",
                "rule": "failed_login_burst",
                "detail": f"{count} failed logins for {user} from {source}",
                "action": "Human: verify account owner, enforce MFA / "
                          "rate-limit review; do not auto-lock without policy.",
            })
    for host, count in sorted(denied.items()):
        if count >= DENIED_EGRESS_REPEAT:
            findings.append({
                "severity": "medium",
                "rule": "repeated_denied_egress",
                "detail": f"{count} denied egress attempts from {host}",
                "action": "Human: identify the process and destination "
                          "owner; keep deny rule until explained.",
            })
    order = {"high": 0, "medium": 1, "low": 2}
    return sorted(findings, key=lambda f: order[f["severity"]])


def main(argv):
    if len(argv) != 2:
        print("usage: log_triage.py <synthetic-logs.jsonl>", file=sys.stderr)
        return 2
    events = load_events(argv[1])
    findings = triage(events)
    print("PREP NOT GRADED - synthetic defensive log triage")
    print(f"events read: {len(events)}  findings: {len(findings)}")
    for f in findings:
        print(f"[{f['severity'].upper()}] {f['rule']}: {f['detail']}")
        print(f"  -> {f['action']}")
    if not findings:
        print("No findings. Absence of alerts is not proof of safety.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
