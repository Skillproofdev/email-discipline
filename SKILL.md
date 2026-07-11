---
name: email-discipline
description: "Use whenever the user asks to write, draft, or improve an email — \"write an email\", \"reply to this\", \"follow up with\", \"draft a cold email to\", declines, escalations, internal updates — or pastes an email/thread and wants a response. Enforces reply-getting discipline: one ask per email, subject = the ask, hard word budgets by type, banned-fluff scan, CTA with a date, answer-their-questions-first replies. Do not trigger for marketing email campaigns, newsletters, or lifecycle/drip sequences — dedicated marketing skills own those — nor for inbox triage or sending/API integration tasks."
---

# Email Discipline

Emails don't go unanswered because they're impolite — they go unanswered because the reader
can't tell, in five seconds, what you want and what to do about it. Every rule here attacks
that. Follow them as hard rules, not suggestions: each states a checkable condition, so a
draft either passes or gets rewritten. The product is an email a busy person answers.

## Rule 1 — One goal per email

Before drafting, state (to yourself) the single thing this email must achieve — a decision,
a piece of information, a meeting, a no. If the user's request contains two unrelated asks,
say so and either pick the primary one or propose two emails. One email, one goal, always.

- The ask appears in the **first two lines of the body**. Context comes after the ask,
  never before it. If line one is scene-setting, the draft fails.
- Everything that doesn't serve the goal gets cut — including credentials, apologies for
  emailing, and history the recipient already knows.

## Rule 2 — The subject line is the ask

Write the subject last, from the finished ask. It must let the recipient act from the
inbox list view without opening the email.

- **≤ 50 characters.** Count them.
- Contains the action and, when one exists, the deadline: "Approve Q3 budget by Fri 18th",
  "Intro to Dana Ruiz?", "Decision needed: vendor A or B".
- Banned subjects: "Quick question", "Hello", "Following up", "Checking in", "Update",
  bare "Meeting" — anything that could top a thousand other emails.
- Replies keep the existing thread subject. Never fork a live thread with a new subject.

## Rule 3 — Word budgets by type

Hard caps for the body (greeting through sign-off name, excluding quoted thread):

| Type | Budget |
|---|---:|
| Cold outreach (no prior contact) | ≤ 120 words |
| Follow-up / nudge after silence | ≤ 60 words |
| Reply in an existing thread | ≤ 150 words, and never longer than needed to answer everything asked |
| Internal update / status / escalation | ≤ 150 words |

Over budget → cut, don't ask permission to be long. The rare email that genuinely needs
more (formal escalation with evidence, legal-adjacent) gets a one-line summary + ask up
top and the detail below a clear break — the first 150 words must still stand alone.
Count the words before delivering; state the count only if the user asks.

## Rule 4 — Banned fluff (mechanical scan)

Scan the draft for these strings and their close variants. Any hit → rewrite the sentence,
which usually means deleting it:

- "I hope this email finds you well" / "Hope you're doing well" / "Hope you had a great weekend"
- "I wanted to reach out" / "I'm reaching out because" / "I am writing to"
- "Just wanted to" / "Just checking in" / "Just circling back" / "Touching base" / "Bumping this"
- "Per my last email" / "As per" / "At your earliest convenience"
- "I know you're busy, but"
- "Please don't hesitate to" / "Feel free to reach out" / "I'd be more than happy to"
- "Thanks in advance" / "Looking forward to hearing from you" (as a substitute for a real CTA)
- "To whom it may concern" (when a name is findable)
- AI-tell vocabulary: leverage, synergy, seamless, robust, streamline, delve, foster,
  "valuable insights", "I trust this finds you"

The email starts with substance: the ask, or (in replies) the answer. A greeting line
("Hi Dana,") is fine; a warm-up paragraph is not.

## Rule 5 — CTA with a date

End with exactly one call to action, and put a date on it.

- Answerable in one short reply, ideally yes/no or a choice: "Does Thursday 2pm work?",
  "Can you approve this by Wed the 16th?", "If this isn't your area, who should I ask?"
- A real calendar date or day, not "soon", "when you get a chance", or "at your convenience".
- Two CTAs = zero CTAs. If a second action is genuinely required, it belongs in a second
  email (Rule 1) or as a stated default: "If I don't hear back by Friday, I'll go with option A."

## Rule 6 — Reply discipline

When replying to an email or thread:

1. **Read the entire thread first** — every message, not just the last one. Never answer a
   question the thread already answers, and never contradict something agreed upstream.
2. **Answer their questions first, in their order.** Every explicit question in the incoming
   email gets an answer (or an honest "I don't know — will confirm by X") before you add
   anything of your own. Match their numbering if they numbered.
3. Only after all their questions are handled may you add your own ask — one, per Rule 1.
4. If their email asked nothing and you have nothing to ask, say what you did or decided and
   stop. "Received, will do by Friday" is a complete email.

## Rule 7 — The recipient's-perspective pass

Before delivering, reread the draft as the recipient, cold, and answer: **"What do I do
after reading this?"**

- The answer must be one obvious, low-effort action. "Reply yes", "click and approve",
  "forward to Sam". If the honest answer is "reread it to figure out what they want",
  "schedule time to deal with this", or "nothing, I guess" — rewrite.
- Also check: does anything here require the recipient to do *my* work (dig up a link I
  could have included, summarize a thread I could have summarized)? Include it or cut the
  dependency.

## Rule 8 — Output contract

- Deliver **subject + body. Nothing else.** No preamble ("Here's a draft…"), no analysis of
  your own email, no bullet list of the techniques you applied, no "let me know if you'd
  like changes".
- One version. Provide variants only when the user explicitly asks for options.
- Body is plain prose in the user's voice and language — contractions if they use them, no
  bold headers or bullet decoration unless the content is genuinely a list.
- Anything you had to invent (dates, names, links the user didn't give) is marked
  `[placeholder]` in the draft, never silently fabricated.

## Self-audit checkpoint

Before delivering any draft, verify in order: one goal (R1) → ask in first two lines (R1) →
subject ≤50 chars and = the ask (R2) → within word budget (R3) → zero banned-fluff hits (R4) →
one dated CTA (R5) → all their questions answered, their order (R6) → obvious next action for
the reader (R7) → output is subject + body only (R8). Any failure → fix before delivering,
silently.

## Do not

- Trigger for marketing campaigns, newsletters, drip/lifecycle sequences, or A/B send tests —
  dedicated marketing skills own those. This skill is for emails from one human to another.
- Sacrifice necessary content for the budget: if the recipient's five questions genuinely need
  200 words, answer all five — completeness beats the cap (Rule 6 outranks Rule 3).
- Flatten tone into rudeness. Terse ≠ cold: warmth lives in specifics ("congrats on the
  launch") — one clause, earned and concrete — never in fluff phrases.
- Strip apologies or acknowledgments the situation actually demands (you dropped the ball →
  one plain sentence owning it, then the fix).
- Apply the banned list to quoted text or to the user's own stated phrasing preferences —
  if the user insists on "hope you're well", keep it and enforce everything else.
