# Bootcamp 8 — AI vs AI Cybersecurity: PREP (NOT GRADED)

> **PREP NOT GRADED.** Prepared 30 Dec 2026 by Muse for Mohammed Ibrahim Memon.
> Nothing here is graded evidence, lab evidence, a signed pledge, a
> reflection, a drill result, or a defence. No lab was run. No system
> was scanned or attacked. All data is synthetic and labelled so.

- Official upstream: https://github.com/panaversity/learn-ai-vs-ai-cybersecurity
- Mohammed Ibrahim Memon's fork: https://github.com/Ibrahim-Tayyab/learn-ai-vs-ai-cybersecurity
- Shape (upstream README, checked 30 Dec 2026): **37 steps** — Step 00
  (required, ungraded), 33 build steps in **7 milestones**, 3 exam
  steps (34–36, pass/fail). Grades /1000 by milestone. **7 recorded
  defences** at steps **8, 14, 18, 22, 27, 30, 33** (≤5 min, own voice).
  Prepares for PCCD-F, Cisco CCNA, CompTIA SecAI+. Standalone: no other
  bootcamp required, networking taught from zero.
- Submission form: upstream `SUBMITTING.md` says the link "will be
  added here before the first cohort starts" — **no form link and no
  deadline published yet** (checked 30 Dec 2026). Do not invent one.
- Estimated effort upstream: ~300–360 h if new to networking/code,
  ~220–280 h otherwise. This is the biggest bootcamp in the set.

## ⚠️ THE BLOCKER — read first: 16 GB laptop target vs Mohammed Ibrahim Memon's laptop

Upstream `docs/set-up-your-computer.md` target minimum:
**16 GB laptop, ~25 GB free disk**, Docker Desktop + WSL2 (Windows) or
Docker Desktop/OrbStack (Mac), give WSL2/Docker **8 GB** (6 GB when
Wazuh is off). Core lab ≈1.1 GB; whole lab with servers + IDS + Wazuh
(step 14+) ≈6.2 GB of Docker's 8 GB. Lab images ≈20 GB. Windows track
is "still being tested" upstream; Mac Apple Silicon tested.
Optional Windows AD track (step 17) needs 32 GB x86 or a short-lived
cloud lab.

Mohammed Ibrahim Memon's laptop is very slow/light with no graphics card (known
constraint). **Do not assume it meets 16 GB / 25 GB free / WSL2+Docker.**
Until Mohammed Ibrahim Memon confirms specs, graded lab work (Step 00 fence tests,
lab up/down, drills) **cannot honestly start**. Prep that needs no lab
— reading, subnetting practice, this synthetic log-triage prototype —
can start now. Options are in `docs/HARDWARE-BLOCKER-PLAN.md`:
confirm specs → lighter sequencing (Wazuh only when needed, close
heavy apps) → borrowed/lab machine → short-lived cloud lab only if
upstream scope/ethics and admin allow it (ask first; never assume).
Never fake lab evidence to work around hardware.

## Sealed lab + ethics (non-negotiable, upstream ETHICS.md / SCOPE.md)

- Attack/test **only** what you own and `SCOPE.md` lists: your own
  Valmora HQ lab, capstone lab, your own bootcamp-only Workers.
  Never home router, school/employer network, another learner's lab,
  or any real company/bank/website.
- Never disable/trick the scope-guard hook, deny-list, agent limits,
  or the sealed lab network. No DoS/flooding even in lab. No real
  phishing/calls/lures. Synthetic data only, marked synthetic.
- Every attack ends in a fix + a test proving it + a detection rule
  (the loop). Keep learning for defence; don't publish attack code.
- Pakistan law named upstream: PECA 2016 (as amended). Step 00 =
  sign pledge in `ETHICS.md`, fill `SCOPE.md`, record fence tests per
  agent. **Mohammed Ibrahim Memon signs personally — Muse must not sign for him.**
- Secrets/real data never in git; bootcamp-only Cloudflare/Neon/model
  accounts with a spending cap; secret scanning + push protection on.

Full checklist: `docs/ETHICS-AND-SCOPE.md`.

## What's in this prep folder

| File | What |
|---|---|
| `CARLO-INPUTS.md` | Decisions/specs only Mohammed Ibrahim Memon/admin can give, in order |
| `STEP-CHECKLISTS.md` | All 37 steps, milestones, defence steps, honest status |
| `DEFENCE-OUTLINES.md` | 7 defence outlines (prompts only, no script, own voice) |
| `docs/HARDWARE-BLOCKER-PLAN.md` | 16 GB blocker: checks + options |
| `docs/ETHICS-AND-SCOPE.md` | Ethics/scope checklist distilled from upstream |
| `prototype/log_triage.py` | Synthetic defensive log-triage prototype (stdlib only) |
| `tests/test_log_triage.py` | Unit tests — run before trusting any change |
| `sample/synthetic-logs.jsonl` | Invented sample logs, labelled synthetic |
| `assets/README.md` | Asset notes (no fabricated screenshots/evidence) |

## Prototype (defensive only, PREP NOT GRADED)

A tiny deterministic triage helper: reads synthetic JSONL auth/system
logs, flags defensive patterns (failed-login bursts, off-hours admin
login, repeated denied egress to a documentation-range address,
disabled security tool heartbeat), and prints a human-review queue.
It **takes no action** — no blocking, no scanning, no network calls.
Human approves every response. Runs anywhere Python 3 runs, including
a slow laptop.

```bash
cd docs/prep
python3 prototype/log_triage.py sample/synthetic-logs.jsonl
python3 -m unittest discover -s tests -v
```

## Honest status

- Fork created 30 Dec 2026. Prep pushed under `docs/prep/` only;
  upstream step files untouched. Tag `prep-cyber-core-ready` marks
  this prep snapshot — it is **not** a `step-NN-done` tag.
- Graded progress: **0%**. Step 00 not started (pledge unsigned,
  fence tests not run, lab not started — hardware unconfirmed).

## Status, attribution and finalization

- **Status: prep only, not graded (0%).** Nothing in `docs/prep/` is step
  evidence, a lab result, a signed pledge, a drill result, or a defence.
  Graded work belongs in the official step folders, which this prep does
  not replace.
- **Attribution:** these drafts were written by Muse (30 Dec 2026) as
  starting drafts for Mohammed Ibrahim Memon. DRAFT labels, the bracketed CARLO
  prompts and placeholder markers stay until Mohammed Ibrahim Memon
  approves/edits each item in his own words; do not copy drafts verbatim
  into `NOTES.md`, and Mohammed Ibrahim Memon signs the ethics pledge
  personally.
- **Limitation that stays labelled:** no lab was run for this prep. The
  upstream 16 GB laptop / Docker lab target is unmet and unconfirmed on
  Mohammed Ibrahim Memon's current laptop, all data here is synthetic, and
  no system was scanned or attacked. Lab evidence needs a real sealed-lab
  run by Mohammed Ibrahim Memon on a capable machine.
- **Finalization:** confirm hardware first, then for each step Mohammed
  Ibrahim Memon makes the design call, runs the real lab/step work inside
  the sealed-lab scope, fills or deletes every bracketed CARLO prompt with
  what actually happened, records defences in his own voice, and only then
  tags the step.
