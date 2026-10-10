---
name: brain-query
description: Use for "what do we know about X", "how does X work", "why did we choose X", "what did we agree with Northwind", "is there anything in the brain about X", "where is X documented", "explain X". Answers from the brain only, cites every page, says how current it is, and offers to file a good answer back.
---

# brain-query

Answer a question from what the brain already knows. A board question ("my tasks", "what's on
John") is `work-item`; "what closed", "what's stuck" is `work-review`; adding material is
`brain-ingest`.

**The rules are CLAUDE.md** (types: [[types]], tags: [[tags]]) — read them if not in context. This
skill is only the procedure.

## Find the pages

1. `python3 scripts/catalog.py <two or three words>` — one line per page, always current.
   Narrow with `--tag northwind` or `--type spec` (also `sop`, `notes`, `hub`, `account`, …).
2. Grep for what the catalog cannot see: `grep -ril "<term>" documents subjects work sales`.
3. Read them, in this order: spec or SOP → partner or person page → dated notes → work items.
   A newer note that disagrees with a spec means the spec may be stale — say so.

## Answer

1. Cite every page used as `[[<slug>]]`, next to the claim it supports.
2. Say how current it is: `git log -1 --format=%cs -- <file>`.
3. Say plainly what the brain does not know. "The brain has nothing on X" is a good answer.
4. Answer from the brain only. If it does not know, or looks out of date, offer to check the live
   code or data — and do so only on a yes. "Check the code" or "look in prod" is the yes.

## File it back

Offer once; write only on a yes.

| The answer is | File it as |
|---|---|
| new knowledge about something a page covers | update that page |
| lasting knowledge with no page yet | a new spec via `brain-doc` |
| a one-off analysis tied to a date | a dated notes page via `brain-doc` |

Report anything stale or contradictory you saw; do not fix it silently.

## Check and save

Only when filing back: `git pull --rebase --autostash` before; after,
`python3 scripts/check-brain.py` (must stay 0), then `git add -A && git commit && git push`.

## Never

- Guess and present it as what the brain knows.
- Touch code or production data without the user's yes.
- File an answer without asking.
- Answer board questions — those are `work-item` and `work-review`.
