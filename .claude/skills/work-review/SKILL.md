---
name: work-review
description: Use for a pass over the whole board. Triggers - daily review, weekly review, Tuesday review, standup, what's done, what closed this week, what's in progress, what's stale or blocked, close finished tasks, reconcile the board, how is <area or feature> going, what did <person> do, are we on track, close the period, rules review. Closes what finished, asks about what went quiet, reports. For one item use work-item.
---

# work-review

Sweeps the whole board: closes what finished, asks about what went quiet, and writes the report.
For one item use `work-item`. For whether the brain is filed correctly (links, tags, dates) use
`brain-sleep`.

**The rules are `.claude/rules/work.md`** (the why is [[work-item-rules]]). Read them before writing
if they are not in context. This skill is only the procedure.

## Repair dates

1. `git pull --rebase --autostash`
2. `python3 scripts/reconcile-work.py --fix`. It writes a missing `closed:` on done or abandoned
   items, removes `closed:` from reopened ones, and prints two lists for the next step: merged PRs
   whose item is still open, and `doing` items with no work-log entry in 14 days.

## Close what finished

1. **Merged PR, item still open.** Read its work log. The merge is the finish line: propose closing.
   Something comes after (a deploy, a check, findings): leave it and say what it waits on. Unclear:
   ask the owner. A merged PR is never proof on its own.
2. **Stale `doing`.** Ask which it is. Done: close it. Waiting: `status: blocked` plus a `Blocked on`
   bullet. Still going: a dated work-log bullet saying where it is.
3. Ask all of it in one message, not one question per item.
4. Close only what the user confirms. Closing is `status: done`, `closed:`, and a last work-log line
   (the Close op in `work-item`). If it was a Feature's last open item, ask about the Feature.

## Weekly report

1. Run the report:
   ```bash
   python3 scripts/work-report.py                        # last 7 days
   python3 scripts/work-report.py --days 1               # daily
   python3 scripts/work-report.py --area customer-success
   python3 scripts/work-report.py --person "John Smith"
   ```
2. Lead with what closed, per area.
3. Then what needs a decision: P1s nobody started, P1s open more than two days, blockers, anything
   with no area, anyone with more than three items in `doing`.
4. One line per open Feature in `doing`: its tasks closed out of all, the latest work-log line, and
   the days left to `ends:` if it has one.
5. Keep each item to one line. Point people at [[work-overview]] for the live views.
6. Posting the summary to Slack or email is sending a message for the user. Draft it and ask first.

## Brain-health line

One line every week. The brain is judged by use, not by structure.

| Measure | How |
|---|---|
| meetings filed | meetings held this week against `document.notes` pages with `meeting_date:` in the week |
| work created by others | items created this week whose `created_by:` is not the reviewer |
| unlogged sales touches | contacts with `last_touch:` this week and no `## Log` line that day |
| broken checks | any non-zero check in `python3 scripts/check-brain.py` that is not informational |

Example: "meetings 5/7 filed · 6 of 11 items by others · 0 unlogged touches · C4, C10 open". A low
number is a habit to raise with the team, not a reason for a new rule.

## End-of-period close (optional)

For teams that plan in periods ([[planning]]).

1. `python3 scripts/check-brain.py` lists every Feature past its `ends:`.
2. Ask the owner of each: done, abandoned (with the reason), or back to later (`status: todo`,
   remove the four period fields). Nothing rolls into the next period by itself.
3. Its open tasks never float. Done: each leftover task is abandoned ("Cut.") or becomes a Ticket.
   Back to later: the tasks stay, any `doing` one goes to `todo`. Abandoned: each task is abandoned
   too, or becomes a Ticket if still worth doing alone. Ask the owner which.
4. Flow triage: each open Ticket keeps its priority, drops to 3, or is abandoned with a reason.

## Rules review, delete first

At the end of each period (or each quarter): from that period's commits, list the skills nobody
invoked and the rules nobody hit. Propose deleting them before proposing anything new. The
brain-health lines are the evidence. Any change to a system file waits for a yes ([[CLAUDE]]).

## Check and save

`python3 scripts/check-brain.py` (every C check must be 0), then
`git add -A && git commit -m "review: <n> closed, <n> blocked" && git push`. The commit message is
the record; write a `system/history/` note only if the review changed a rule.

## Never

- Close another person's work without the user confirming it.
- Treat a merged PR as done without reading the work log.
- Let a Feature roll into the next period silently.
- Fix system drift during a review. Report it.
- Post the summary anywhere without asking.
