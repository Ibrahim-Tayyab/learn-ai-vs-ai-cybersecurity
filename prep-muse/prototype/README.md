# Prototype: synthetic defensive log triage (PREP NOT GRADED)

Deterministic, stdlib-only, human-in-the-loop. Flags failed-login
bursts, off-hours admin logins, silent security tools, and repeated
denied egress in synthetic logs; prints a review queue; takes no
action. This rehearses Sentinel-style detection thinking (steps
14/22/31) without a lab, a model bill, or any offensive capability.

```bash
python3 prototype/log_triage.py sample/synthetic-logs.jsonl
python3 -m unittest discover -s tests -v
```

Limits, honestly: fixed thresholds, no ML, no real telemetry, sample
is invented. Graded Sentinel is TypeScript on Cloudflare per upstream
— this Python sketch is prep only and must not be submitted as it.
