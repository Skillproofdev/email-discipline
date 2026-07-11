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
