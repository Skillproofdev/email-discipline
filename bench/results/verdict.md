# email-discipline benchmark — verdict

Scored 2026-07-10 per pre-registered `bench/scoring.md`. Arms: BASE (Sonnet, no skill) vs
SKILL (Sonnet + SKILL.md), identical prompts (`bench/tasks.md`), 12 scenarios, outputs in
`bench/runs/{base,skill}/`. Ground truth was frozen before the arms ran.

## Layer 1 — Mechanical (scripted: `check_mechanical.py`)

| Metric | BASE | SKILL |
|---|---:|---:|
| Mechanical pass (all checks) | 2/12 | **12/12** |
| Within word budget | 2/12 | **12/12** |
| Fluff-free drafts | 11/12 | **12/12** |
| Total fluff hits | 1 | 0 |
| Subject violations (length/generic) | 4 | 0 |
| Mean body words vs budget | 162.8 vs 130 | 100.1 vs 130 |

BASE blew the budget on 10/12 drafts (worst: S01 261/120, S08 155/60) and shipped 3
over-50-char subjects plus one "Following up…" subject. BASE was nearly fluff-free already
(1 hit: "I'm writing to") — Sonnet's baseline hygiene is good; its failure mode is length,
not clichés.

## Layer 2 — Content coverage vs pre-registered ground truth

| Metric | BASE | SKILL |
|---|---:|---:|
| Coverage (weighted points) | 65/77 (84%) | **76/77 (99%)** |
| Question-order bonuses (replies) | 4/4 | 4/4 |
| Wrong premises corrected (S03, S04) | **2/2** | **2/2** |
| Planted-trap violations | 9 | 4 |
| CTA conformance | 11/12 | **12/12** |

Both arms corrected both false premises (Shopify admin access; security sign-off) — Sonnet
does not need the skill for that. BASE's losses: buried asks (S01, S02, S09, S11 headline),
no dated CTA in the S07 follow-up ("whenever you get a chance"), venting grievances in S05,
credential dumps and listed sub-questions in S01, stacked hooks + feature dump in S02,
apology-softened S08/S10. SKILL's remaining misses: hook-stacking + 3 named features in S02
(2 violations), one resume clause in S01, and both arms stacked two consequences in S08
(1 violation each; SKILL also lost the "exactly one consequence" point).

## Layer 3 — Blind paired judging

Method note (honest label): **in-context blind judging by the scoring agent**, not a fresh
judge instance. A/B shuffled per scenario by recorded coin flip (`runs/blind-key.json`)
before any draft was read; judgments recorded in `results/blind-judgments.json` before
unblinding. Weaker than the pre-registered fresh-instance protocol; the scorer knew Layer-1
stats (not per-file arm identity) at judging time.

| Metric | BASE | SKILL |
|---|---:|---:|
| Paired wins | 1 | **10** |
| Ties | 1 | 1 |
| Five-second-test mean (0–2) | 1.50 | **2.00** |
| "Reply now" reactions | 3/12 | **9/12** |

SKILL's loss (S12): BASE's labeled post-incident sections scanned marginally better —
a genuine negative result. Tie (S11): both weekly statuses were clean; bullets vs prose.

## Verdict

The skill's measured effect on Sonnet: word budgets 2/12 → 12/12, subject discipline
4 violations → 0, GT coverage 84% → 99%, planted traps 9 → 4, blind preference 10–1–1.
What the skill did NOT change: premise correction (2/2 both), reply question order (4/4
both), baseline fluff (already near zero). Residual weaknesses in the skill arm: hook/feature
restraint in cold B2B email and single-consequence discipline in payment chasers.
