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
