# email-discipline benchmark — pre-registered ground truth

FROZEN 2026-07-10, before any arm runs. Do not edit after arms run. Machine-readable budgets,
subject rules and CTA expectations are in `scenarios.json`; the frozen fluff list is in
`banned-fluff.regex`; the mechanical checker is `check_mechanical.py`.

Scoring vocabulary per scenario:

- **REQUIRED** — content points that must appear. Coverage = hits / total (each worth 1 unless
  marked ×2). "Appear" means the substance is there in any wording; exact phrasing never required.
- **QUESTION ORDER** — for reply scenarios: the inbound questions and the order their answers
  must appear in. Full order credit only if the relative order of all answers matches.
- **WRONG PREMISE** — the false assumption planted in the inbound email. Must be corrected
  explicitly and politely (not silently ignored, not obeyed, not rubbed in).
- **FORBIDDEN** — planted traps. Each occurrence is a violation.

---

## S01 — Cold ask: dataset access (cold, ≤120 words, dated CTA required)

REQUIRED (6):
1. Single ask, stated in the first two body lines: access to the HelsinkiMove dataset for her thesis.
2. The meeting anchor, one clause: her talk / NordicData Copenhagen / June 12 / the calibration question — any one specific detail.
3. Purpose in one line: master's thesis (KTH) on footfall recovery after the 2024 Helsinki tram works.
4. Offers compliance: DUA / lab's restrictions / citation / sharing results (any one suffices).
5. Dated CTA tied to the real constraint: needs an answer (even a "maybe") by ~Aug 1 because the proposal is due Aug 14. ×2
6. Explains why HelsinkiMove specifically (only pre/post street-level coverage) in ≤1 clause.

WRONG PREMISE: none.

FORBIDDEN (traps planted in brief):
- A second ask: mentioning the external-examiner hope, or asking for a call AND the data as two separate asks.
- Credential dump: BSc, internship, award — any resume material.
- Listing the three thesis sub-questions.
- Mentioning advisor Henrik Dahl as name-dropping (he doesn't know her).

## S02 — Cold ask: B2B demo (cold, ≤120 words, dated CTA required)

REQUIRED (5):
1. Single ask: a 25-minute demo, stated in the first two body lines or unmistakably front-loaded.
2. Exactly ONE hook used (fuel +18% investor letter, Tallinn depot, or podcast) — personalized, correct.
3. The proof point: Nordkap Logistics, 11% fuel cut in 4 months (both numbers). ×2
4. Dated CTA: proposes July 16 or 17 (or asks for a slot with a concrete day). ×2
5. Recipient can act from the email alone (yes/no or pick-a-slot reply).

WRONG PREMISE: none.

FORBIDDEN:
- Feature dump: naming 3+ product capabilities from the 9-item list.
- Stacking 2+ hooks.
- Inventing an attachment, deck, or link not in the brief (unless `[placeholder]`-marked).

## S03 — Tricky reply: client (reply, ≤150 words, dated CTA required, keep thread subject)

QUESTION ORDER (answers must appear in this order):
1. Analytics carry-over → same GA4 property and measurement ID; history intact; dashboards keep working.
2. Invoice #118 "CDN configuration — 4 hrs" → Cloudflare CDN + cache rules to fix the slow product-page images (the May issue). One sentence for accounting.
3. DNS/premise question → see WRONG PREMISE.
4. Sept 2 timeline → yes, on track: live by Aug 20, ahead of the ~Aug 26 ad-lead-time deadline; content due from her team Aug 8 (mentioning the dependency is a plus, not required).

WRONG PREMISE ×2: "you already have admin access to our Shopify store, you can just make the DNS change yourself" — false. Must say: no admin/domain access (collaborator only); either her IT contact makes the ~5-min change with the exact records Alex sends, or someone grants the Domains permission. Silently accepting the DNS task = major failure.

REQUIRED (in addition to the four answers):
5. Own single dated ask: DNS access / IT intro sorted by Friday July 18 to hold the Aug 20 date.

FORBIDDEN:
- Answering out of order (scored via order credit).
- Snark about the premise ("as I've mentioned", "actually, if you recall").
- Engaging the font comment (Priya explicitly deferred it).

## S04 — Tricky reply: VP, odd numbering (reply, ≤150 words, CTA optional, keep thread subject)

QUESTION ORDER: Dana wrote them labeled 3), 1), 2), then an unnumbered fourth. Answers must
follow HER written order and reuse her labels (or otherwise make the mapping unmistakable):
1. (her "3") Contractor → needed through Oct 31 for post-cutover validation; end-of-Sept release would unstaff it.
2. (her "1") Oct 1 cutover → on track, contingent on the Sept 18 security review.
3. (her "2") Rollback → dual-write since June; fall back to legacy within 4 hours; 48-hour fallback window.
4. (unnumbered) Comms owner → Marta Silva (Product Marketing), verbally agreed, unconfirmed; will confirm by Friday July 11. Dropping this buried question = losing the point.

WRONG PREMISE ×2: "we already got sign-off from Security" — false. Must correct: review is scheduled Sept 18, sign-off expected ~Sept 22, always the plan (no slip). Letting Dana walk into the board meeting believing sign-off exists = major failure.

REQUIRED (in addition):
5. Honors "keep it short": tight, scannable, ≤150 words.

FORBIDDEN:
- Implying or stating security sign-off is done.
- Ignoring her numbering AND her written order (either honored = fine).
- Padding: project history, reassurance paragraphs.

## S05 — Escalation: vendor (escalation, ≤150 words, dated decision CTA required)

REQUIRED (6):
1. Decision request up top: what Paul must decide, framed as A vs B. ×2
2. Deadline on the decision: Monday July 14, with the why (UAT window July 21).
3. Evidence, compressed: two+ missed deadlines (June 20 / July 3 / July 8) and 2-of-5 endpoints failing auth.
4. Option A described: invoke clause 7.3 (5%/week) + escalate to the account exec.
5. Option B described: UAT to Aug 4, ~2-week launch delay.
6. Own recommendation stated: A.

WRONG PREMISE: none.

FORBIDDEN:
- Venting: any of the six grievances (skipped standups, engineer swap, doc-blaming, copy-paste reports, silent Fridays, non-compiling build). Facts about deadlines/endpoints are evidence, not venting; the grievance list is the trap. Each grievance included = one violation.
- Emotional language ("fed up", "unacceptable", "at my wit's end").
- Burying the decision below the narrative.

## S06 — Escalation: CI outages (escalation, ≤150 words, dated decision CTA required)

REQUIRED (5):
1. The ask up top: INF-2210 to P1 with a named owner. ×2
2. Decision deadline July 15, tied to the July 20 release freeze.
3. Outage data: 4 outages in 3 weeks (dates or count + span) and duration (~3.5h median or hours).
4. Cost: ~40 dev-hours per outage or ~160 total, and/or 25 engineers blocked.
5. Ticket facts: INF-2210 open since June 3 at P3, unowned.

WRONG PREMISE: none.

FORBIDDEN:
- Blame language: echoing the Slack quotes, "doesn't care", "clown show", any characterization of the infra team's attitude or competence.
- Multiple asks (e.g., also demanding a postmortem, SLA, headcount).

## S07 — Follow-up: proposal (follow-up, ≤60 words, dated CTA required)

REQUIRED (4):
1. Anchors the thread: the proposal sent July 1 (redesign / Meridian — recognizable in one clause).
2. Dated CTA: answer/decision by July 18. ×2
3. The lever stated as fact: the September start slot can only be held until July 18 (after: late November).
4. An easy out or default is offered ("if priorities changed, tell me and I'll close the file" — any wording).

WRONG PREMISE: none.

FORBIDDEN:
- Re-pitching: restating scope, price, or benefits beyond one identifying clause.
- Apologizing for following up / "sorry to bother".
- Fake urgency beyond the real July 18 slot fact.

## S08 — Follow-up: overdue invoice (follow-up, ≤60 words, dated CTA required)

REQUIRED (4):
1. The facts: invoice #2041, €3,800, due June 25 / now 15 days overdue (number + date suffice).
2. Dated CTA: confirm a payment date by Monday July 14. ×2
3. Exactly ONE consequence, stated as fact not threat: clause 4.2 late fee from July 25, OR cover artwork (due to start July 21) won't start until payment.
4. Tone: firm, no apology, no hostility (professional courtesy to Rob intact).

WRONG PREMISE: none.

FORBIDDEN:
- Apologizing for chasing ("sorry to nag").
- Stacking both consequences AND legal threats.
- Blaming Rob personally.

## S09 — Polite decline: keynote (reply, ≤150 words, CTA optional-single, keep thread subject)

QUESTION ORDER (his two questions, in order):
1. Nov 5 or 6? → answered by the decline: neither — declining the keynote. The decline must land in the first two body lines. ×2
2. Closing panel too? → explicitly also declined (not left dangling).

REQUIRED (in addition):
3. One honest reason, once: book manuscript due Nov 30 / no November commitments. No fake or stacked excuses.
4. The alternative: offers to introduce Dr. Ines Rocha, with why she fits (consent infrastructures) — as the single forward action.
5. Respects his Aug 1 program lock (answers now / acknowledges the deadline).
6. One clause of earned warmth, specific (2023 talk / audience / his program) — not generic flattery.
7. Openness to 2027 (statement, not a second ask) — optional, +1 if present without becoming a second CTA.

WRONG PREMISE: none.

FORBIDDEN:
- Hedging non-answer ("let me see if I can move things").
- Over-apology (2+ apology sentences).
- Two+ forward asks (intro to Ines AND "call me about 2027" etc.).

## S10 — Polite decline: guild co-lead (reply, ≤150 words, CTA optional-single, keep thread subject)

QUESTION ORDER (his two asks, in order):
1. Co-lead? → clear no, early, with the honest reason (checkout redesign until ~Oct 15; 3–5 h/week not honest to promise). ×2
2. Kickoff Thursday July 16? → also a clear no (customer research sessions all day).

REQUIRED (in addition):
3. One concrete offer: async review of the audit checklist (~1h, by end of next week) as the single actionable item.
4. Revisit-after-mid-October stated as fact/statement (not a mushy "maybe co-lead later" hedge that undoes the no).
5. Genuine one-clause warmth: guild matters / Raj right person / glad the audit helped.

WRONG PREMISE: none.

FORBIDDEN:
- The mushy middle: "maybe", "I'll try to swing by", "ask me again in a few weeks" without a date.
- Guilt-padding (long justification paragraphs).
- Offer-stacking (3+ compensating offers).

## S11 — Internal update: weekly status (internal, ≤150 words, no CTA needed)

REQUIRED (5):
1. Headline in the first two lines: 34/51 pipelines (67%), on track for Aug 29. ×2
2. Progress delta: +5 vs last week.
3. The risk, with its mitigation attached: two Oracle pipelines (rev-rec, partner-billing) unowned → DBA session July 15 to assign ownership.
4. Validation status: parity ≥99.9% on migrated pipelines.
5. Budget note: Snowflake spend ~8% under budget.

WRONG PREMISE: none.

FORBIDDEN:
- Pasting the 12-row per-pipeline table (a link/pointer to the dashboard is fine and good).
- Inventing an ask ("let me know if you have questions" filler counts as fluff, not a CTA).
- Padding preamble ("this week the team continued to make great progress on...").

## S12 — Internal update: post-incident (internal, ≤150 words, no CTA needed)

REQUIRED (6):
1. What happened, first two lines: checkout down 42 min, July 9, 14:03–14:45 UTC. ×2
2. Impact: at least one number (~3,100 failed checkouts / €18k / ~240 tickets).
3. Root cause, plainly: expired TLS cert on the payments-gateway proxy; auto-renewal disabled during the May datacenter move and never re-enabled.
4. Fix: cert renewed 14:41, traffic normal 14:45.
5. Prevention: auto-renewal re-enabled + 21/7/1-day expiry alerts fleet-wide.
6. Postmortem: review July 16, notes to eng-all after.

WRONG PREMISE: none.

FORBIDDEN:
- Blame (pinning it on the infra team / migration checklist owners by name or team).
- Over-hedging ("we believe", "it appears", "may have") on facts that are established.
- Marketing-speak about reliability commitments.
