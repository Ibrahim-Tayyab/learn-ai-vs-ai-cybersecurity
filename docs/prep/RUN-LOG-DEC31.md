# Run log — B8 AI vs AI Cybersecurity prep prototype verification

> **PREP / SYNTHETIC VERIFICATION ONLY — NOT Mohammed Ibrahim Memon's graded run evidence.**
> Re-run by Muse on 2026-12-31 (Asia/Karachi, early morning PKT) against fork main at `2d5064a` to confirm the
> preparation prototype in `docs/prep/` actually executes. All data is invented/
> synthetic. This log claims no bootcamp step done, no score, no defence and
> no submission readiness. Graded evidence for this bootcamp remains 0% until
> Mohammed Ibrahim Memon does the real steps himself.

Result summary: 6 unit tests plus synthetic log triage: 13 events read, 4 findings (security tool silent, failed-login burst, off-hours admin login, repeated denied egress), each routed to a human with no auto-action language.

## Command

```text
cd docs/prep
python3 -m unittest discover -s tests -v
```

Exit status: 0

```text
test_burst_threshold (test_log_triage.TriageTests.test_burst_threshold) ... ok
test_high_severity_first (test_log_triage.TriageTests.test_high_severity_first) ... ok
test_no_auto_action_language (test_log_triage.TriageTests.test_no_auto_action_language) ... ok
test_off_hours_only_for_admin (test_log_triage.TriageTests.test_off_hours_only_for_admin) ... ok
test_quiet_day_no_findings (test_log_triage.TriageTests.test_quiet_day_no_findings) ... ok
test_sample_file_loads_and_flags (test_log_triage.TriageTests.test_sample_file_loads_and_flags) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
```

## Command

```text
cd docs/prep
python3 prototype/log_triage.py sample/synthetic-logs.jsonl
```

Exit status: 0

```text
PREP NOT GRADED - synthetic defensive log triage
events read: 13  findings: 4
[HIGH] security_tool_silent: synthetic-edr heartbeat missed on synthetic-ws3
  -> Human: check host health; treat missing telemetry as unknown, not as safe.
[HIGH] failed_login_burst: 6 failed logins for synthetic.bilal from 198.51.100.7
  -> Human: verify account owner, enforce MFA / rate-limit review; do not auto-lock without policy.
[MEDIUM] off_hours_admin_login: admin synthetic.admin logged in at 03:12
  -> Human: confirm with the person out-of-band; review session activity before trusting it.
[MEDIUM] repeated_denied_egress: 3 denied egress attempts from synthetic-ws1
  -> Human: identify the process and destination owner; keep deny rule until explained.
```
