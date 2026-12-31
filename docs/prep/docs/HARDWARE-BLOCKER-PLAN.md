# Hardware blocker plan (PREP NOT GRADED)

Upstream target (`docs/set-up-your-computer.md`, checked 30 Dec 2026):
16 GB laptop minimum, ~25 GB free disk, Docker Desktop + WSL2
(Windows, "still being tested") or Docker Desktop/OrbStack (Mac,
Apple Silicon tested), 8 GB to WSL2/Docker (6 GB with Wazuh off).
Core lab ≈1.1 GB; full lab + Wazuh ≈6.2 GB of 8 GB; images ≈20 GB.
Optional step-17 Windows AD track: 32 GB x86 or short-lived cloud lab.

Mohammed Ibrahim Memon's laptop: very slow/light, no GPU — specs unconfirmed. Treat
16 GB as **not met until proven**.

## Check (Mohammed Ibrahim Memon, 5 minutes, click-by-click on request)
- [ ] RAM total, free disk, OS + version, CPU model
- [ ] Virtualization on? Docker Desktop installed/runs?
- [ ] Good connection for ~20 GB image pull, ~1 h setup window

## If under spec — options, honest trade-offs
1. **Defer graded lab, prep now** (recommended pre-Jan 3): reading,
   subnetting drills, quizzes, this prototype. Zero risk, zero cost.
2. **Lighter sequencing on the same laptop:** Wazuh only in steps
   that need it (`lab/up.sh --soc`), close heavy apps, 6 GB WSL2 cap.
   Only if RAM ≥16 GB really; below that expect swapping/failure.
3. **Borrowed/lab 16 GB machine:** best lab fidelity; needs regular
   access for drills + defences, and the fork cloned there.
4. **Short-lived cloud lab:** only if admin confirms it fits
   ETHICS/SCOPE (sealed network must still hold) and cost is capped;
   delete after. Never assume permission.
5. **Never:** fabricate lab evidence, screenshots, drill numbers, or
   fence-test results. That fails the bootcamp and breaks trust.

## Decision needed from Mohammed Ibrahim Memon
Specs first, then pick 1–4. Until then: graded = 0%, prep only.
