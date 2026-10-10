---
name: sales-touchpoint
description: Use when something happened with a sales contact, or to see what outreach is due. Triggers - emailed <name>, sent E1 to <name>, connected on LinkedIn, called <name>, voicemail, <name> replied, <name> wants a call, meeting booked with <account>, not now, not interested, asked to be removed, email bounced, out of office, log a touch, what's due today, who do I call today. Records the log line, sequence fields and account stage. Never sends.
---

# sales-touchpoint

Records what happened with a sales contact, and shows what outreach is due. It records only: it
never sends an email or a LinkedIn message. For an outreach list use `brain-ingest`; for a sales
meeting use `brain-meeting`.

**The rules are `.claude/rules/sales.md`** (the why is [[sales-rules]]). Read them before writing if
they are not in context: the stages, the contact states, the two logs. This skill is only the
procedure.

## Before any operation

1. `git pull --rebase --autostash`
2. Find the contact: `python3 scripts/catalog.py --type contact <name>`. Two matches or none: ask.
3. Read the contact page, its account (`account:`) and its sequence (`sequence:`, for example
   [[outbound-sequence]]).

## Log a touch

1. Add a line at the top of the contact's `## Log`:
   `- YYYY-MM-DD · <channel> · <step> · <code> — <outcome>`.
   Example: `- 2026-01-19 · call · 3 · C1 — voicemail`. A skipped step: `— skipped: <why>`.
   A call always has an outcome: connected, voicemail, no-answer, wrong-number.
2. In the same edit, update the fields:
   - `step:` the step just done; `state: active` if it was `ready`;
   - `last_touch:` today;
   - `next_step:` the next step's code from the sequence ("L1 + E1" when two fall on one day);
   - `next_date:` the planned date of the next step, counted in business days from `start:`, never
     from today. A step that waits on a missing channel says so: "E1 (waits for email)".
3. First touch at that company: set the account's `stage: in-contact` and add a line at the top of
   its `## Timeline`.
4. A message outside the steps (a thank-you, an answer): log it with step `—`, update only
   `last_touch:`.

## Log a reply

1. Log it: `- YYYY-MM-DD · <channel> · — · reply — <their answer in one line>`. Set `last_touch:`.
2. Follow the reply table on the sequence page. If it has none, use this:

| Reply | Contact | Account | Then |
|---|---|---|---|
| Positive | `state: replied` | `stage: qualified` | stop the company; a P1 Ticket for the account owner to answer within a day |
| Meeting booked | `state: replied` | `stage: deal-open` | stop the company; timeline line with the date |
| Referral | `state: replied` | unchanged | a new contact page for that person, `state: ready` |
| Not now | unchanged | `stage: bad-timing` + `revisit:` | stop the company |
| Not interested | unchanged | `stage: not-a-fit` + `closed:` | stop the company; reason on the timeline |
| Unclear | unchanged | unchanged | change nothing; show the user the reply |

3. Every account change gets a line at the top of its `## Timeline` and a new `next_step` and
   `next_date`. Tickets go through `work-item` (area [[sales-marketing]], `account:` set,
   `assignee:` the account owner).

## Stop the company

A positive reply or a meeting from anyone stops the sequence for everyone at that company. For every
other contact there in `active` or `ready`:

1. `next_step: "stopped — <Account> <stage>"` and clear `next_date:`.
2. Add a log line: `- YYYY-MM-DD · — · — · sequence stopped — <name> replied`.
3. Leave their `state` as it is.

## Remove a contact

They asked to be removed. Same day: `state: do-not-contact`, clear `email`, `phone`, `linkedin`,
`next_step` and `next_date`, and log one line. Never contact them again. Full erasure from git
history is a rewrite: ask the brain owner.

## Bounce or out of office

- Bounced or left the company: `state: bad-data`, clear `next_step` and `next_date`, and tell the
  user a replacement is needed.
- Out of office: set `next_date:` to their return date if given. Nothing else changes.

## What's due today

Read only. List every contact in `active` or `ready` whose `next_date` is today or earlier, overdue
first, grouped by `next_step`, with the account and its owner. It is the same list as
`sales/sales-today.base`. Offer to draft each one from the sequence's copy: the email, the LinkedIn
message, the call brief.

## Check and save

`python3 scripts/check-brain.py` (SA checks must stay 0), then
`git add -A && git commit -m "sales: <name> <what>" && git push`. Tell the user in one line per
contact what was logged, especially a stopped company or a new ticket.

## Never

- Log a touch without updating its fields, or update fields without a log line.
- Guess which contact. Ask.
- Write an opinion about a person or anything private.
- Invent a fact, a number or a quote in a draft.
- Send an email or a LinkedIn message from here.
