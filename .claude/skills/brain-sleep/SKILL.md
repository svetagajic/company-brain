---
name: brain-sleep
description: Use when the user wants the brain's self-maintenance pass — "sleep the brain", "run sleep", "brain maintenance", "clean up the brain", "lint the brain", "tidy the brain", "health-check the brain". Runs the checker, fixes the mechanical issues, reports the judgement calls and commits a sleep marker.
---

# brain-sleep

Checks how the brain is **filed** — links, types, tags, dates — and fixes what is mechanical.
How the **work** is going (done, stuck, blocked) is `work-review`, not this.

**The rules are CLAUDE.md** — read it if not in context. This skill is only the procedure.

## Start

1. `git pull --rebase --autostash`. A `sleep:` commit from the last 12 hours came in → someone
   just slept the brain. Say so and stop.
2. Scope. A routine sleep reads only the pages changed since the last sleep:
   `git diff --name-only $(git log -1 --format=%H -E --grep='^sleep:')..HEAD`.
   A deep sleep (at each planning review) reads everything.

## Scan

1. `python3 scripts/check-brain.py` — its header lists every check.
2. `python3 scripts/reconcile-work.py --fix --offline --quiet` — fills missing `closed:` dates.

## Fix the mechanical findings

1. Broken link → repoint it if the target moved; plain text if it is gone. Several links to one
   missing page mark a page worth writing, not links to delete.
2. Orphan spec, SOP or hub → link it from a hub (see `documents/hubs.base`). A notes page needs
   no inbound link.
3. Missing or invalid `type:` → the closest flavor in [[types]]; ask if ambiguous.
4. Unknown tag → drop it, or propose registering it in [[tags]] (a system file — approval first).
5. Missing `priority` → `2`, and say so.
6. A typo in a closed-list value → fix it. An off-list `status` (`dropped`, `someday`) → ask;
   never guess what it meant.

## Report the judgement calls

Do not fix these. List them for the user.

1. Moving work to another `area:` or `feature:` — propose it ([[work-item-rules]]).
2. Stale claims the code or the business has moved past; contradictions between pages.
3. Concepts mentioned with no page; `> [!question]` callouts unanswered for two weeks.
4. Any drift in a system file (rules, skills, scripts, views, templates) — approval first, even
   when the change only restores consistency.
5. Which stage a sales account *should* be in — the owner's call ([[sales-rules]]).
6. Stub pages — flag them only.

## Check meeting files

1. For meeting pages written since the last sleep, `get_file_metadata` each linked notes and
   recording id (the Google connector in the example setup).
2. Not in a `Meetings/` folder of the file store → move it if the user owns it, as `brain-meeting`
   does. Otherwise report the file, its owner and the target folder.

## Check and save

1. `python3 scripts/check-brain.py` — must be 0 apart from the informational checks.
2. Something substantive happened → write a dated note in `system/history/`
   (`YYYY-MM-DD-sleep.md`): what was fixed, what needs judgement. A clean pass needs no note.
3. **Always commit**, with a message starting `sleep:`.
   `git add -A && git commit -m "sleep: <summary>" && git push`, or
   `git commit --allow-empty -m "sleep: clean" && git push` when nothing changed.
   The start-of-session hook reads the last `sleep:` commit as its clock.
4. Report: what was fixed and what needs the user's judgement — or "clean".

## Never

- Change a system file without approval in chat.
- Rewrite a contradiction or a stale claim silently — report it.
- Map an off-list value by guessing.
- Report on the work itself (merged PRs, stale `doing`, blockers) — that is `work-review`.
- End a sleep without a `sleep:` commit.
