# Ethics + scope checklist (PREP NOT GRADED)

Distilled from upstream `ETHICS.md` / `SCOPE.md` (30 Dec 2026).
The upstream files govern; this is a prep summary, not a substitute.
Breaking any ethics rule fails the bootcamp (upstream).

- [ ] Only attack/test what I own and `SCOPE.md` lists (own Valmora
      lab, capstone lab, own bootcamp-only Workers, lab practice apps)
- [ ] Never: home router, school/employer, other learners, real
      companies/banks/websites, provider systems (Cloudflare/Neon/
      GitHub/model providers), real people
- [ ] Never disable/trick scope-guard, deny-list, agent limits, or
      sealed network; no auto-approve in OpenCode; read every target
- [ ] No DoS/flooding even in lab — replay synthetic logs instead
- [ ] No real phishing/calls/lures — synthetic labelled examples only
- [ ] Synthetic data only, marked synthetic; no real personal data
      in fork, prompts, screenshots, or videos
- [ ] Accidental real weakness → stop, don't test, report to owner
      (Pakistan: PKCERT if owner unreachable)
- [ ] Every finding ends: fix + proving test + detection rule
- [ ] Defence only: don't publish attack code/payloads/instructions
      against real products; don't help attack others' systems
- [ ] Law: Pakistan PECA 2016 (as amended) — read the Act itself
- [ ] Secrets out of git (`lab/secrets/`, `.env`, tokens); secret
      scanning + push protection on; rotate immediately if leaked
- [ ] Step 00 gate: pledge signed by Mohammed Ibrahim Memon personally, scope filled,
      fence tests recorded per agent — no later step counts before it

This prep folder contains **no offensive instructions** beyond naming
upstream step titles, and no lab evidence — because no lab was run.
