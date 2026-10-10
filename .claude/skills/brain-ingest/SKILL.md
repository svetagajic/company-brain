---
name: brain-ingest
description: Use for "ingest this", "add this to the brain", "read this and file it", "Northwind asked…", "Contoso wants…", "log this request", "add this prospect list", a pasted URL, Slack thread, Notion page, transcript or document. Keeps the original or a link, updates every page it affects, and turns action items into tasks and tickets.
---

# brain-ingest

Bring outside material into the brain and wire it into the pages it changes. A meeting is
`brain-meeting`; a page written from scratch is `brain-doc`; a question is `brain-query`; a
prospect's reply or a touch is `sales-touchpoint`.

**The rules are CLAUDE.md** (types: [[types]], tags: [[tags]]) — read them if not in context. This
skill is only the procedure.

## Ingest anything — the core

1. Look first: `python3 scripts/catalog.py <words>`, and grep for the source's URL or id. Already
   in the brain → update that page; never write a second one.
2. Get the source (the section for its kind below says how).
3. Discuss it with the user before writing: 3–5 takeaways and the pages you think it changes.
4. Keep the original, or a link to it.
5. Land it — this is the step that matters. Find every page it touches
   (`grep -ril "<name>" documents subjects work sales`), show the user the list, update each, and
   link each back to the source.
6. Action items → `work-item`. An existing task or ticket covers it → add a checklist item and a
   work-log line `- <today> — From [[<source>]].` Part of a feature → a task in that feature.
   Otherwise → a ticket. An external owner → note it, nothing on the board.
7. Write a new note only for an event (a partner request) or material kept word for word. End any
   note with `## Where this lands` — the pages and tasks it changed.
8. Report the note written, every page updated, and the tasks made or ticked.

## A partner request

One `document.notes` per request, tagged with the partner (`northwind`, `contoso`), with
`request_kind:` (`bug` · `feature` · `question` · `data`), `requester:` and `outcome:`. Quote the
ask. A bug or feature becomes a ticket; a question or data ask usually needs only the answer.

## Word-for-word material

A decision thread, a partner's written spec, a page that may change or vanish.

1. Fetch it with the matching connector (Slack, Notion, Drive). Clean a raw transcript first
   (punctuation, speakers, names) and say so.
2. Write `documents/YYYY-MM-DD-<slug>.md` as `document.notes` with `source: <URL>`, and under the
   H1: `> [!note] Verbatim source — do not edit.`
3. Land it (core step 5). Corrections go on the pages it feeds, never on the note.

## An article or public docs

No note. Fetch it, discuss it, and update the spec it informs, citing the URL next to the claim.
No spec covers it and it matters → write one with `brain-doc`.

## A procedure, a system or a person

A procedure → the SOP it changes, or a new one via `brain-doc`. A new system or concept → the spec
it changes, or a new one via `brain-doc`. A person, partner or merchant → `brain-subject`. Each
still gets core steps 3 and 5.

## A prospect list

Follow `.claude/rules/sales.md`. Check `python3 scripts/catalog.py --type account` and
`--type contact` first. Then one `sales.account` per company (`stage: new`, `owner:`) and one
`sales.contact` per person (`account:`, `state:`, `rank:`, `persona:`), with one import line on
each contact's log. Decks and proposals stay in the account's Drive folder, linked from `drive:`.

## Check and save

`git pull --rebase --autostash` before. After: `python3 scripts/check-brain.py` (must stay 0), then
`git add -A && git commit -m "ingest: <what> — <n> pages updated" && git push`.

## Never

- Write a second page for something already in the brain.
- Write a note and update nothing else — that is a file, not knowledge.
- Edit a verbatim note after it is written.
- Paste a transcript or copy a recording, deck or proposal into the brain — link it.
- Send, share or email anything to anyone; ingest only reads.
