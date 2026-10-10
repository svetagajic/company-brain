---
name: brain-meeting
description: Use after any meeting — "file my meetings", "file today's meetings", "file the Globex call", "notes from the call with X", "add the meeting with X to the brain", "summarise the meeting", "what did we agree with X" (when no page exists yet), a sales call with a prospect. Moves the raw notes, transcript and recording into the right Meetings/ folder and writes one dated summary page with the decisions and who does what.
---

# brain-meeting

Files a meeting — raw files in the file store, one summary page in the brain. For any other
outside material (an email, a thread, a list) use `brain-ingest`.

**The rules are CLAUDE.md** — read it if not in context. This skill is only the procedure.

The example setup is Google Workspace: Meet writes the organiser's notes doc (with a transcript
tab) and the recording; the file store is a shared drive mirroring the areas. Worked example:
[[2026-01-15-northwind-kickoff]].

## Find the meetings

1. Search the organiser's notes since a date: `search_files` with
   `title contains 'Notes by Gemini' and createdTime > '<since>T00:00:00Z'`.
   Add `and fullText contains '<X>'` for "the meeting with X".
2. No date given? Use the newest `meeting_date:` among pages that carry a `notes_doc:`.
3. Find the recording: `search_files` with `parentId = '<notes doc parent>'`, look for `video/mp4`.
   None → leave `recording:` out. An expected meeting missing → say so (it may not be shared).

## Check nobody filed it

1. `git pull --rebase --autostash` first.
2. Grep for the meeting three ways — its file ids, its date, the partner or person:
   ```bash
   grep -rlE "<notes-id>|<transcript-id>|<recording-id>" documents/ work/
   grep -rl "meeting_date: YYYY-MM-DD" documents/; ls documents/ | grep "^YYYY-MM-DD"
   grep -rliE "<partner>|<person>|<title word>" documents/ | xargs grep -l "YYYY-MM-DD"
   ```
3. A page links this notes doc → filed. Skip it (still check its files sit in `Meetings/`).
4. A page for the same meeting, written another way → show it and its `created_by:`; offer to
   fill it in. Unsure → ask the user.

## Read it

1. One meeting → read it yourself with `read_file_content`.
2. Several → one subagent each, returning only the summary, decisions, owners, numbers,
   attendees and the transcript tab URL. Never the transcript text.
3. Distrust the notes where they are weak. A non-English call comes out as a keyword list; names
   are misheard ("North Wind" for Northwind). Fix names; flag a weak call on the page.
4. List only the people who attended, not everyone invited.

## Move the raw files

1. Move the notes doc, the recording and any separate transcript into the right `Meetings/` folder:
   - partner → `Customer Success/<Partner>/Meetings/`
   - prospect → `Sales & Marketing/Accounts/<Account>/Meetings/`
   - internal → the area's folder, e.g. `Company Ops/Meetings/`
2. Rename each `YYYY-MM-DD — <who> — <topic>`, plus `— Recording` or `— Transcript`.
3. Use `update_file` (`parentId` + `title`). Ids do not change, so links survive.
4. Only the owner can move a file into the shared drive. Not the owner → tell the user which
   file goes to which folder for the organiser to move, and link the originals.
5. Folder ids are in `brain-publish`. No `Meetings/` folder yet → `create_file`.

## Write the page

One `document.notes` page: `documents/YYYY-MM-DD-<who>-<what>.md`, title `"<Who> <what> — YYYY-MM-DD"`.

```yaml
---
title: "Northwind kickoff — 2026-01-15"
type: document.notes
tags: [partner, northwind]
meeting_date: 2026-01-15
participants:
  - "[[Jane Doe]]"                      # our people, by subject page (grep their email)
  - Sam Rivera — Head of Product, Northwind (sam@northwind.example)
notes_doc: https://docs.google.com/document/d/<id>/edit
transcript: https://docs.google.com/document/d/<id>/edit?tab=t.<tab>
recording: https://drive.google.com/file/d/<id>/view   # omit if none
created: 2026-01-15
created_by: "[[Jane Doe]]"
---
```

1. Body: one intro line (what it was for, the work it serves), a source callout linking the
   files, then `## Summary` (5–10 bullets), `## Decisions`, `## Who does what`
   (owner · action · carried by), `## Next` (next meeting, whose move).
2. Weak notes → replace the source callout with
   `> [!warning] Low-confidence summary — use the recording` and say why.
3. Recurring internal meeting (standup, weekly sync) → short page: Decisions and Who does what
   only. Nothing decided → one line: *Held; nothing decided, no actions.*
4. Sales meeting with a prospect → add `tags: [sales]`, `account: "[[<account>]]"`, and one line
   on the account's `## Timeline` ([[sales-rules]]).

## Land it

1. Every row in *Who does what* becomes a task or ticket via `work-item` (e.g.
   [[write-onboarding-checklist]]), or "— (external)".
2. Update every page the meeting changes (a spec, a partner page), as `brain-ingest` does.

## Check and save

1. Pull again and re-run the id grep. A teammate filed it meanwhile → keep theirs, merge yours in.
2. `python3 scripts/check-brain.py` — must stay 0.
3. `git pull --rebase --autostash` before; `git add -A && git commit -m "meeting: <list>" && git push` after.
4. Report: pages written, files the organiser must still move, weak pages, actions with no task.

## Never

- Paste a transcript, or copy notes or a recording into the brain.
- Write a second page for one meeting.
- Leave files in a personal drive without telling the organiser what to move.
- Send, share or email anything to attendees.
