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
