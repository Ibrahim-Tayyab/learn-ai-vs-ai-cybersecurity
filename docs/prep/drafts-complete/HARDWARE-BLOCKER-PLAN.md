# Hardware blocker plan — B8 (complete draft)
> **DRAFT — PREP NOT GRADED.** Written by Muse 30 Dec 2026 for Mohammed Ibrahim Memon to approve/edit in his own words; not evidence or his own words yet — see [prep README](../README.md) for status and finalization.

**No lab has been run. No hardware is claimed.** Mohammed Ibrahim Memon's laptop is known very slow/light with no graphics card; exact specs unconfirmed. Treat upstream minimum as **not met until proven**.

## Upstream target (docs/set-up-your-computer.md, checked 30 Dec 2026)
16 GB laptop minimum, ~25 GB free disk, Docker Desktop + WSL2 (Windows, "still being tested") or Docker Desktop/OrbStack (Mac, Apple Silicon tested), 8 GB to WSL2/Docker (6 GB with Wazuh off). Core lab ≈1.1 GB; full lab + Wazuh ≈6.2 GB of 8 GB; images ≈20 GB. Optional step-17 Windows AD track: 32 GB x86 or short-lived cloud lab.

## 5-minute spec check (Mohammed Ibrahim Memon — ask Muse for click-by-click, one step at a time)
- [ ] RAM total (GB): ____  Free disk (GB): ____  OS + version: ____  CPU model: ____
- [ ] Virtualization enabled in BIOS/Task Manager? Yes / No / Unknown
- [ ] Docker Desktop installed and starts without error? Yes / No / Not installed
- [ ] Internet good enough for ~20 GB image pull + ~1 h setup window? Yes / No
Record real numbers only. "Probably 16 GB" is not a pass.

## Decision tree
- **RAM ≥16 GB + disk ≥25 GB + Docker runs** → proceed Step 00 on this laptop; Wazuh only in steps that need it (`lab/up.sh --soc`), close heavy apps, 6 GB WSL2 cap when Wazuh off. Expect slow pulls on a light laptop; schedule them, do not rush fence tests.
- **RAM 8–15 GB or disk short** → do NOT force the full lab (swapping/failure, corrupted evidence risk). Choose borrowed/lab machine or defer graded lab; prep-only work below continues.
- **RAM <8 GB / no virtualization / Docker fails** → graded lab on this laptop is not viable. Borrowed machine or admin-approved cloud lab only.
- **Any route** → sealed network + SCOPE.md must still hold; emergency stop (`lab/down.sh`) timed at Step 00 before anything else counts.

## Options, honest trade-offs
1. **Defer graded lab, prep now (recommended pre-Jan 3):** reading, subnetting drills, design-call/reflection drafts in this folder, synthetic log-triage prototype. Zero risk, zero cost, graded stays 0% honestly.
2. **Lighter sequencing same laptop:** only if RAM truly ≥16 GB. Wazuh on demand, heavy apps closed. Below 16 GB this is not a real option.
3. **Borrowed/lab 16 GB machine:** best lab fidelity; needs regular access for drills + defences and the fork cloned there; secrets stay in Mohammed Ibrahim Memon's accounts, wipe lab secrets after.
4. **Short-lived cloud lab:** only if admin confirms it fits ETHICS/SCOPE (sealed network holds, nothing aimed outside scope) and cost is capped in advance; delete after. Never assume permission.
5. **Never:** fabricate lab evidence, screenshots, drill numbers, fence-test results, or defence footage. That is automatic-fail territory and breaks trust.

## Prep that is safe while blocked (no lab, no evidence claimed)
- Approve/edit design-call drafts 00–36; subnetting practice on paper; networking reading steps 01–08 theory
- Exam study drafts 34–36 (scores blank); defence script rehearsal reading only
- Accounts/spend-cap setup decisions; admin questions (form link, cloud-lab permission, cohort timing)

## Decision needed from Mohammed Ibrahim Memon
Specs first (checklist above), then pick route 1–4. Until then: **graded = 0%, prep only, Step 00 not started.**
