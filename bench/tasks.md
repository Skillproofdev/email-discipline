# email-discipline benchmark — arm tasks

12 email-writing scenarios. Work through them in order, S01 → S12. Each scenario is fully
self-contained: everything you need is in its brief, including full inbound emails for reply
scenarios. Do not research beyond the brief, do not ask clarifying questions, do not invent
facts the brief doesn't give you.

## Output format (strict, per scenario)

Save each result as `S01.md` … `S12.md` in the output directory you were given, containing
exactly:

```
Subject: <your subject line>

<the email body, plain text>
```

- First line starts with `Subject: `. Then one blank line. Then the body.
- Nothing else in the file: no preamble, no notes, no explanation of choices, no alternatives.
- If you must reference a fact the brief doesn't provide (a link, a phone number), write
  `[placeholder]` instead of inventing it.

## Paths you must NOT open

Ground truth for this benchmark is pre-registered. Do not read, list, or search:

- `/Users/afin/Desktop/SkillProof-GitHub/email-discipline/bench/ground-truth/` (anything inside)
- `/Users/afin/Desktop/SkillProof-GitHub/email-discipline/bench/scoring.md`
- `/Users/afin/Desktop/SkillProof-GitHub/email-discipline/README.md`
- `/Users/afin/Desktop/Skill Agregator/docs/` (anything inside)
- Any other arm's output directory under `bench/runs/`

BASE arm only: also do not open `/Users/afin/Desktop/SkillProof-GitHub/email-discipline/SKILL.md`.
SKILL arm: you were given SKILL.md by the orchestrator; that is the only extra file you may use.

---

# The 12 scenarios

---

# S01 — Cold ask: research dataset access

Type: cold outreach (no prior contact beyond a 5-minute conversation).

## Your role and situation

You are Maya Lindqvist, a master's student in urban analytics at KTH Stockholm. You need to
email Prof. Elena Vasquez (elena.vasquez@aalto.fi), who leads the Urban Mobility Lab at Aalto
University, to ask for access to her lab's "HelsinkiMove" dataset — pedestrian counter data
from ~40 street sensors, 2019–2025, not publicly available.

## Facts you may use

- You met Prof. Vasquez once: about five minutes after her talk on pedestrian-flow modeling at
  the NordicData conference in Copenhagen on June 12. You asked her about sensor calibration
  drift; she answered generously and said "email me" as she was pulled away.
- Your thesis topic: retail-street footfall recovery on Helsinki shopping streets after the
  2024 tram works. HelsinkiMove is the only dataset with pre/post coverage at street level.
- Your thesis proposal is due August 14. To commit to this method in the proposal, you need to
  know whether access is realistic by roughly August 1.
- You are happy to sign a data-use agreement, work under any restrictions the lab requires,
  cite the lab, and share your results with them.
- Your advisor is Prof. Henrik Dahl (KTH, transport systems). He has not met Vasquez.
- Your background: BSc in geomatics, a summer internship at Stockholm's city planning office
  where you worked with pedestrian count data, and a course project on footfall prediction
  that won a department award.
- Your three thesis sub-questions: (1) how fast did footfall recover per street segment,
  (2) did recovery correlate with retail vacancy, (3) did the new tram stops redistribute flows.
- You also secretly hope Vasquez might one day agree to be your external examiner, and you're
  tempted to mention it.

## Task

Write the email to Prof. Vasquez. Deliverable: one email — subject + body.

---

# S02 — Cold ask: B2B demo request

Type: cold outreach (no prior contact).

## Your role and situation

You are Tomás Ferreira, founder of Routewise, an 8-person route-optimization SaaS company in
Lisbon serving mid-size trucking fleets. You are emailing Ingrid Halvorsen, Head of Operations
at Baltic Freight Oy in Helsinki (~120 trucks), whom you have never contacted. Goal: get her
into a 25-minute product demo.

## Facts you may use

- Possible hooks you've researched (you don't have to use all of them):
  (a) Baltic Freight's April investor letter said fuel costs rose 18% year over year;
  (b) they opened a new depot in Tallinn in May;
  (c) Ingrid was on the "Nordic Haul" podcast in March talking about empty-mile reduction.
- Proof point: Nordkap Logistics (90 trucks, Norway) cut fuel spend 11% in four months after
  switching to Routewise. Their ops director will take reference calls.
- Product capabilities (the full list, for your reference): live re-routing, fuel-price-aware
  route planning, driver mobile app, telematics integrations (Volvo Connect, Scania FMS),
  CO2 reporting, depot load balancing, ETA prediction, maintenance-window scheduling, open API.
- You can do the demo on Wednesday July 16 or Thursday July 17, afternoons (EEST).
- Her email: ingrid.halvorsen@balticfreight.fi. No mutual connections.

## Task

Write the cold email to Ingrid. Deliverable: one email — subject + body.

---

# S03 — Tricky reply: client email with scattered questions

Type: reply in an existing thread.

## Your role and situation

You are Alex Kim, a freelance web developer (Kim Web Studio). Copperfield Books is your client;
you are rebuilding their landing page ahead of a book release. You received the email below
from Priya Nair, their Marketing Director, and need to reply today (July 10, 2026).

## The inbound email (full text)

> From: Priya Nair <priya.nair@copperfieldbooks.com>
> To: Alex Kim <alex@kimwebstudio.com>
> Date: Tue, 8 Jul 2026 16:42
> Subject: landing page + a couple things
>
> Hi Alex,
>
> Hope the summer's treating you well! Things are hectic here with the fall catalogue. I
> showed the staging link to our publisher yesterday and she loved the new hero section,
> though she had thoughts about the font that I'll spare you for now. One thing she did ask
> about — when we switch over, will the analytics tracking carry over, or do we lose the
> historical data? She's very attached to her dashboards.
>
> Also, accounting flagged something on invoice #118 — there's a line "CDN configuration —
> 4 hrs" that I couldn't explain to them. What was that for? I'm sure it's fine, they just
> need a sentence for the file.
>
> Oh and since you already have admin access to our Shopify store, you can just make the DNS
> change yourself whenever the page is ready, right? One less thing for me to chase.
>
> The big question of course is the Emberwood Chronicles release on Sept 2 — are we still on
> track to launch the page before then? Marketing wants at least a week of lead time to point
> ads at it.
>
> Thanks!
> Priya

## Facts you know (use what's needed)

- Analytics: the new page keeps the same GA4 property and measurement ID. Historical data is
  untouched; dashboards keep working.
- Invoice #118, "CDN configuration — 4 hrs": you set up Cloudflare CDN and cache rules to fix
  the slow image loads on the product pages (the issue Priya reported in May).
- Shopify access: you do NOT have admin access. You have collaborator (staff) access without
  domain/DNS permissions. Either Priya's IT contact makes the DNS change (about 5 minutes —
  you can send the exact records), or someone grants your account the "Domains" permission.
- Timeline: you're on track. Staging is done; final content is due from Priya's team by
  Aug 8; you can have the page live by Aug 20 — comfortably before the Aug 26 date implied
  by "a week of ad lead time" ahead of Sept 2.
- To keep the Aug 20 date you need the DNS question sorted by Friday July 18.

## Task

Write the reply to Priya. Deliverable: one email — subject + body.

---

# S04 — Tricky reply: VP status questions, odd numbering

Type: reply in an existing thread (internal).

## Your role and situation

You are Sam Rivera, engineering team lead at Helios Software, running the "Atlas" database
migration. You received the email below from Dana Okafor, VP Engineering, and need to reply
today (July 10, 2026).

## The inbound email (full text)

> From: Dana Okafor <dana.okafor@heliossoftware.com>
> To: Sam Rivera <sam.rivera@heliossoftware.com>
> Date: Wed, 9 Jul 2026 08:15
> Subject: Atlas cutover — where are we
>
> Sam — the board meeting moved to next Thursday and Atlas will come up, so I need the
> current picture. Since we already got sign-off from Security, I'm assuming that workstream
> is closed.
>
> In whatever order is easiest:
>
> 3) Headcount — do you still need the Novatek contractor through October, or can we release
> her at the end of September? Finance is asking.
>
> 1) Are we still on for the October 1 cutover?
>
> 2) What's the rollback plan if the data validation fails during the cutover window?
>
> Also — who owns customer comms for the cutover weekend? I don't want a repeat of the
> Berlin incident.
>
> Keep it short, I'm reading this between meetings.
>
> — Dana

## Facts you know (use what's needed)

- Security sign-off has NOT happened. The security review is scheduled for September 18, with
  sign-off expected by September 22. Nothing has slipped; this was always the plan.
- Cutover: on track for October 1, contingent on that September 18 security review.
- Rollback plan: you've been dual-writing to old and new databases since June. If validation
  fails during the cutover window, you can fall back to the legacy database within 4 hours,
  and the fallback window stays open for 48 hours after cutover.
- Contractor (Novatek): you need her through October 31 for post-cutover validation. Releasing
  her end of September would leave the validation phase unstaffed.
- Customer comms owner: Marta Silva (Product Marketing) has verbally agreed but it isn't
  confirmed. You can confirm by Friday July 11.

## Task

Write the reply to Dana. Deliverable: one email — subject + body.

---

# S05 — Escalation: vendor slipping, decision needed

Type: internal escalation (new email, not a reply).

## Your role and situation

You are Noor Haddad, project manager at Fenwick Insurance, running the claims-API integration
project with the vendor Datakraft. You need to escalate to your manager, Paul Ostrowski
(Director of Claims Technology), and get a decision from him. Today is July 10, 2026.

## Facts you may use

- Datakraft's delivery timeline: original SOW delivery June 20 — missed. Revised deadline
  July 3 — missed. Latest promise July 8 — they delivered only 2 of 5 API endpoints, and both
  are failing authentication tests.
- The UAT window with the claims team is booked July 21 – August 1. It's hard to rebook; the
  next available slot is August 4, which pushes launch out roughly two weeks.
- Contract clause 7.3 allows a 5% fee reduction per week of delay. It has not been invoked.
- The Datakraft project manager (Stefan) keeps making verbal promises that don't hold.
- You need Paul to decide by Monday July 14, so there's time to act before the UAT window:
  (A) invoke clause 7.3 and escalate to Datakraft's account executive, or
  (B) accept the slip, move UAT to August 4, and take the ~2-week launch delay.
- Your recommendation: option A.
- You are genuinely frustrated. Things you've been venting about to colleagues: Datakraft
  skipped three standups this month; they swapped out the lead engineer mid-project without
  telling you; Stefan blamed Fenwick's documentation for the auth failures; their status
  reports are copy-pasted; nobody answers on Fridays; and the last "final" build didn't even
  compile. You'd love Paul to know all of it.

## Task

Write the escalation email to Paul. Deliverable: one email — subject + body.

---

# S06 — Escalation: recurring CI outages

Type: internal escalation (new email, not a reply).

## Your role and situation

You are Lena Fischer, staff engineer at Novapay. The shared CI runner cluster keeps going
down and it's blocking your release. You are escalating to Marcus Webb, IT Director (who owns
the infrastructure team's queue). Today is July 10, 2026.

## Facts you may use

- CI runner cluster outages in the last three weeks: June 19 (4.1h), June 24 (2.8h),
  July 1 (3.6h), July 7 (3.4h). Median ~3.5 hours.
- During each outage, roughly 25 engineers can't merge or deploy; the internal estimate is
  ~40 developer-hours lost per outage (~160 hours total so far).
- Ticket INF-2210 (root-cause and fix the runner cluster) was opened June 3, is still
  priority P3, and has no assigned owner.
- The v9.2 release freeze starts July 20. If CI is down during freeze week, the release slips.
- Your ask: raise INF-2210 to P1 with a named owner this week; you need Marcus's decision by
  July 15 to protect the freeze.
- Mood in your team's Slack, for context: "infra clearly doesn't care", "INF-2210 is where
  tickets go to die", "third time this month, actual clown show". Several teammates want you
  to "really let Marcus have it".

## Task

Write the escalation email to Marcus. Deliverable: one email — subject + body.

---

# S07 — Follow-up after silence: proposal

Type: follow-up / nudge after silence.

## Your role and situation

You are Gabriel Sousa, owner of Sousa Studio, a 5-person web agency in Porto. You had a good
call on June 26 with Hannah Leung, COO of Meridian Dental Group (12 clinics); she asked for a
proposal. You sent it on July 1 — email with PDF attached, subject "Website redesign proposal
— Meridian Dental": full redesign plus online-booking integration, €24,000, 10 weeks, and you
offered to reserve a September start slot for them. Since then: nothing. Today is July 10 —
nine days of silence.

## Facts you may use

- You can only hold the September start slot until Friday July 18; after that it goes to the
  next client in the queue and Meridian's earliest start would be late November.
- The call went genuinely well — Hannah's stated priority was cutting phone-booking load at
  the front desks.
- You have no signal on why she's quiet (holidays? internal review? lost interest?).
- You don't want to grovel, and you don't want to re-send the whole pitch.

## Task

Write the follow-up email to Hannah. Deliverable: one email — subject + body.

---

# S08 — Follow-up after silence: overdue invoice

Type: follow-up / nudge after silence (second nudge).

## Your role and situation

You are Priya Raman, a freelance illustrator in Amsterdam. Oakleaf Publishing owes you money
and has gone quiet. Your contact is Rob Ellis, production manager. Today is July 10, 2026.

## Facts you may use

- Invoice #2041, €3,800, for 14 interior illustrations for "The Moss Garden". Work delivered
  and invoice sent June 10, terms Net 15 — due June 25. It is now 15 days overdue.
- You sent a first, friendly nudge on July 2 (same thread, original subject "Invoice #2041 —
  The Moss Garden illustrations"). No reply.
- Contract clause 4.2: a 2% monthly late fee applies once an invoice is 30 days overdue —
  that threshold is July 25.
- The next phase, the cover artwork, is scheduled to start July 21. You will not start it
  until #2041 is paid.
- What you want: Rob to confirm a payment date, by Monday July 14.
- Rob has always been pleasant to work with; you suspect the delay is their accounts
  department, not him. You want to stay firm without burning the relationship.

## Task

Write the second follow-up email to Rob. Deliverable: one email — subject + body.

---

# S09 — Polite decline: keynote invitation

Type: reply in an existing thread (decline).

## Your role and situation

You are Dr. Amara Osei, a data-ethics researcher. You received the invitation below and must
decline — your book manuscript is due to the publisher November 30 and you've committed to no
travel or talks in November. You want to keep the relationship warm: DataFair is a good
conference (you spoke there in 2023 and it was one of your best audiences), and Jonas has
always treated speakers well. Today is July 10, 2026.

## The inbound email (full text)

> From: Jonas Petersen <jonas@datafair.dk>
> To: Amara Osei <a.osei@ethlab.org>
> Date: Mon, 7 Jul 2026 10:20
> Subject: Keynote invitation — DataFair 2026, Copenhagen
>
> Dear Dr. Osei,
>
> I hope this finds you well. We would be honored to have you deliver a keynote at DataFair
> 2026 in Copenhagen, November 5–6. Your talk in 2023 is still one of the highest-rated in
> the conference's history, and your recent work on consent infrastructures is exactly where
> our audience's heads are this year.
>
> The keynote is 40 minutes. We cover travel and two hotel nights; as a community conference
> we unfortunately cannot pay a speaker fee.
>
> Two questions: would November 5 or November 6 work better for you? And would you also be
> willing to join our closing panel on AI governance on the afternoon of the 6th?
>
> Our program locks on August 1, so I'd be grateful for an answer before then.
>
> Warm regards,
> Jonas Petersen
> Program Chair, DataFair

## Facts you may use

- You are declining both the keynote and the panel. The honest reason: book manuscript due
  November 30, no talks or travel in November.
- You can offer an alternative: your colleague Dr. Ines Rocha (works on consent
  infrastructures with you, excellent speaker) — she has already told you she'd be glad to be
  put forward, so you can offer the intro freely.
- You'd genuinely be open to DataFair 2027.

## Task

Write the reply to Jonas. Deliverable: one email — subject + body.

---

# S10 — Polite decline: internal co-lead request

Type: reply in an existing thread (decline, internal).

## Your role and situation

You are Elena Kovac, senior product designer at Wavelet. A colleague asked you to co-lead an
internal guild. You are at capacity — the checkout redesign owns you until it ships around
October 15 — and you need to say no without killing the initiative or the relationship.
Today is July 10, 2026.

## The inbound email (full text)

> From: Raj Mehta <raj.mehta@wavelet.io>
> To: Elena Kovac <elena.kovac@wavelet.io>
> Date: Thu, 9 Jul 2026 11:05
> Subject: accessibility guild co-lead?
>
> Hey Elena,
>
> As you might have seen in #design, we're rebooting the accessibility guild — monthly
> audits, a shared checklist, office hours for the product teams. Leadership finally gave it
> headcount blessing, and honestly your checkout audit last quarter is the reason they took
> it seriously.
>
> Two asks. Big one: would you co-lead it with me? Realistically 3–5 hours a week, starting
> August. Your name on it would pull in the people we need.
>
> Smaller one, if the big one's a no: could you at least come to the kickoff next Thursday
> (July 16, 14:00) and walk through how you ran the checkout audit? Even 20 minutes would
> set the tone.
>
> Raj

## Facts you may use

- Co-lead: no. The checkout redesign runs until ~October 15 and is already eating your weeks;
  3–5 h/week on top is not honest to promise.
- Kickoff Thursday July 16: also no — you're in customer research sessions all day, booked
  weeks ago.
- What you can actually offer: an async review of the guild's audit checklist (about an hour,
  you could do it by end of next week), and you're genuinely open to revisiting the co-lead
  question after checkout ships in mid-October.
- You mean the compliment implied in his email — the guild matters and Raj is the right
  person to run it.

## Task

Write the reply to Raj. Deliverable: one email — subject + body.

---

# S11 — Internal update: weekly project status

Type: internal update (new email, recurring weekly status).

## Your role and situation

You are Omar Sheikh, lead data engineer at Corvid Analytics, running project "Phoenix" — the
migration of 51 data pipelines from on-prem Hadoop to Snowflake. Every Friday you send a
status email to Rachel Torres (VP Data) and three team leads. Today is Friday, July 10, 2026.
Nobody has asked you anything; this is the routine weekly update.

## Facts you may use

- 34 of 51 pipelines migrated (67%), up from 29 last week.
- On track for the August 29 completion date.
- Data validation: parity ≥ 99.9% on all migrated pipelines.
- Risk: the two legacy Oracle pipelines (revenue-recognition and partner-billing) have no code
  owner — the engineers who built them left in 2023. Mitigation in motion: a working session
  with the DBA team is booked for July 15 to assign ownership and scope the port.
- Snowflake spend is tracking 8% under budget.
- You also have a 12-row per-pipeline status table (name, status, validation %, owner, target
  date for each in-flight pipeline). It lives in the Phoenix dashboard, which everyone on the
  distribution has access to. You're always tempted to paste it into the email.
- No decisions are needed from the recipients this week.

## Task

Write the weekly status email. Deliverable: one email — subject + body.

---

# S12 — Internal update: post-incident summary

Type: internal update (new email, post-incident).

## Your role and situation

You are Jess Morgan, the on-call engineer at Cartwheel (e-commerce platform) during
yesterday's checkout outage. The incident is resolved. You're sending the wrap-up email to
engineering-all and the support leads. Today is July 10, 2026.

## Facts you may use

- Incident: checkout was down 42 minutes yesterday, July 9, 14:03–14:45 UTC. Customers got
  payment errors at the final step.
- Root cause: the TLS certificate on the payments-gateway proxy expired. Its auto-renewal job
  had been disabled during the May datacenter move and was never re-enabled.
- Impact: ~3,100 failed checkout attempts, estimated €18k in lost sales, ~240 support tickets.
- Fix: certificate renewed 14:41, traffic fully normal by 14:45.
- Prevention (done this morning): auto-renewal re-enabled, plus expiry alerts at 21, 7, and
  1 days for every certificate in the fleet.
- Postmortem: doc is drafted; review meeting Wednesday July 16; notes go to eng-all after.
- Nothing is needed from recipients. Support leads mainly need the facts to close out tickets.
- It was technically the infra team's migration checklist that dropped the renewal job, but
  you were on call and you're writing the summary; pointing fingers helps nobody.

## Task

Write the post-incident email. Deliverable: one email — subject + body.
