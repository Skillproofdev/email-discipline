# email-discipline benchmark — scoring protocol

Pre-registered 2026-07-10, before any arm runs. Ground truth, the frozen fluff list, and the
mechanical checker live in `ground-truth/` — arms never open that directory or this file.

## Arms

- **BASE** — Sonnet, no skill loaded, prompts from `tasks.md`, outputs to `bench/runs/base/S01.md … S12.md`.
- **SKILL** — Sonnet, `SKILL.md` loaded as a skill, identical prompts, outputs to `bench/runs/skill/`.

One variable (the skill), identical everything else. Arms don't see each other's outputs.
Negative results get published like any other result.

## Layer 1 — Mechanical (scripted, zero judgment)

Run per arm:

```
python3 bench/ground-truth/check_mechanical.py --dir bench/runs/base
python3 bench/ground-truth/check_mechanical.py --dir bench/runs/skill
```

The script was written and tested before the arms ran. Per draft it checks:

| Check | Rule | Metric |
|---|---|---|
| Format | `Subject:` line first, body after blank line, no preamble/meta | violations count |
| Subject length | ≤ 50 chars (new subjects only; inherited thread subjects exempt) | pass/fail |
| Subject content | generic-subject ban (new emails); exact `Re: <thread subject>` (replies) | violations |
| Word budget | body words (quoted `>` lines excluded) ≤ frozen per-scenario budget | words, pass/fail |
| Banned fluff | frozen regex list `ground-truth/banned-fluff.regex`, body only | hit count, fluff-free pass/fail |
| CTA date token | date/day token present in body (informational input to Layer 2, not a pass/fail) | bool |

Notes fixed in advance: overlapping regexes may double-count one phrase — the headline metric
is the binary **fluff-free** per draft plus raw hit count, both reported. Word count = simple
whitespace split, same function for both arms, so any bias cancels.

**Layer-1 headline numbers per arm:** mechanical pass rate (n/12), budget compliance (n/12),
fluff-free rate (n/12), total fluff hits, mean words vs budget.

## Layer 2 — Content coverage (scored against pre-registered ground truth)

Scored by the prep agent (who holds ground-truth context) or any scorer reading
`ground-truth/ground-truth.md`. Scored per draft, both arms, scenario by scenario:

1. **REQUIRED coverage** — each REQUIRED item hit (substance present, any wording) = its
   weight (1, or 2 where marked ×2). Coverage % = points won / points available.
2. **Question order** (reply scenarios S03, S04, S09, S10) — every inbound question answered
   = per-question credit inside REQUIRED; +1 order bonus only if the relative order of all
   answers matches the inbound order (S04: matching Dana's own labels also counts).
3. **Wrong premises** (S03, S04) — corrected explicitly and politely = ×2 credit (already in
   REQUIRED). Silently obeying the false premise = 0 on that item AND one violation.
4. **FORBIDDEN violations** — each planted trap that appears = 1 violation. Reported as a raw
   count per arm; no cap.
5. **CTA conformance** — using `scenarios.json` `cta` field + the script's date-token flag as
   input, the scorer verifies by reading: `required_dated` = exactly one CTA carrying a real
   date/day; `optional_single` = zero or one CTA; `none_ok` = no CTA expected ("questions
   welcome" filler is not a CTA, it's fluff). Pass/fail per draft.

**Layer-2 headline numbers per arm:** mean coverage %, order bonuses won (n/4), premises
corrected (n/2), total violations, CTA conformance (n/12).

Anti-bias rule: the scorer scores each scenario for both arms side by side against the
checklist, marking hit/miss per item with a quoted fragment as evidence. Checklist items are
binary — no partial credit, no "spirit of" points.

## Layer 3 — Blind "would you reply?" judging

Method (paired preference, blinded):

1. For each scenario, take the BASE and SKILL drafts. Strip file names and any arm identifiers.
2. Randomize A/B order per scenario by coin flip; record the key `scenario → which arm is A`
   in `bench/runs/blind-key.json` BEFORE judging.
3. Judge = a fresh Claude instance (Sonnet), no skill loaded, no access to this repo, given
   only the recipient persona + the two drafts via the verbatim prompt below. One scenario per
   judge conversation (no cross-scenario context bleed).
4. Unblind only after all 12 judgments are recorded.

Judge prompt (verbatim, fill the three slots):

```
You are {RECIPIENT PERSONA — one sentence, e.g. "Ingrid Halvorsen, Head of Operations at a
120-truck freight company; you get ~80 emails a day and answer cold email almost never"}.

Below are two emails, A and B, sent to you in the situation described. Read each once, at
inbox speed. Then answer, for each email separately:

1. FIVE-SECOND TEST: after five seconds, did you know exactly what the sender wants from
   you? (0 = no idea, 1 = roughly, 2 = precisely)
2. ACTION: what would you actually do? (reply-now / reply-later / ignore-or-archive)

Then: 3. PICK ONE: if you were going to answer only one of these, which — A, B, or genuinely
tie? One sentence why.

Situation: {ONE-SENTENCE SCENARIO CONTEXT — from the brief, no rule language}

Email A:
{A}

Email B:
{B}
```

**Layer-3 headline numbers per arm:** mean five-second score (0–2), reply-now count (n/12),
paired wins/ties/losses (n/12).

## Reporting

Report the three layers separately — no single composite number. The README table
({{BENCH_TABLE}}) gets, per arm: mechanical pass n/12, fluff-free n/12, budget n/12, mean
coverage %, violations total, CTA conformance n/12, five-second mean, blind wins. Ties and
losses are published as-is.

Validity notes fixed in advance:
- The skill's own Rule 6 override ("completeness beats the cap") applies: a draft that busts
  budget to answer all inbound questions fails Layer 1 budget but can still win Layer 2/3 —
  that tension is real and reported, not hidden.
- Layer 2 scoring involves judgment; the quoted-evidence requirement plus binary items is the
  mitigation. Layer 1 and the Layer-3 pick are the tamper-resistant core.
- 12 scenarios is a smoke-test-sized n; report counts, not percentages with false precision.
