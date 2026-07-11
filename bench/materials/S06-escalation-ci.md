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
