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
