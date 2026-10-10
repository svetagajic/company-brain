---
name: work-item
description: Use to create or change one piece of work on the board. Triggers - create a task or ticket, add a task for <person>, file this as a task, my tasks, what am I working on, start <task>, it's blocked on, unblock, drop or abandon <task>, make it a P1, reassign or move <task>, I finished <task>, close or reopen <task>, create a feature, a PR opened. For a sweep of the whole board use work-review.
---

# work-item

Creates and changes one Work Item in `work/`: a Task, a Ticket or a Feature. For a pass over the
whole board (what finished, what is stale, the weekly report) use `work-review`.

**The rules are `.claude/rules/work.md`** (the why is [[work-item-rules]]). Read them before writing
if they are not in context: the closed lists, the areas, what each type is, the frontmatter. This
skill is only the procedure.

## Before any operation

1. Resolve "me": the `subjects/` person whose `github_email:` or `email:` matches
   `git config user.email` (or the session's signed-in email). None: ask.
2. Find the item: `ls work | grep <word>`. Features: `python3 scripts/catalog.py --type feature`.

## Create

1. Part of a feature: a `work-item.task` with `feature:` and the feature's `area:`. Anything else
   is a `work-item.ticket` with an `area:`. Unclear: ask "which area, and is it part of a feature?".
2. Slug: short kebab-case. The title contains every slug word.
3. Start from `system/templates/new-task.md` or `system/templates/new-ticket.md`. Set `status: todo`,
   `priority: 2` unless the user names another, `assignee` if named, `created` today, `created_by` me.
4. Tags from [[tags]]: repo and partner tags where they apply. Sales work names its `account:`.
5. Body: what needs doing and how someone else would know it is finished. Then `## Work log`.

## My work

1. List my open items: doing, blocked, todo; P1 first; with area, feature, PR and blocker.
2. Run `python3 scripts/reconcile-work.py` and show what it flags of mine. Ask, never close.

## Start

1. `status: doing`. Assign to me if nobody is on it.
2. Code work begins: create the branch in the code repo and set `branch: task/<slug>`.
3. If the parent Feature is still `todo`, set it to `doing`.

## Log

Append a dated bullet to `## Work log`: what changed, what was decided.

## Block and unblock

- Block: `status: blocked` plus a work-log bullet starting `Blocked on` that names who or what.
  "Pause it" with nothing named means `todo`.
- Unblock: `status: doing` plus a bullet saying what resolved it.

## PR opened

Write `pr:` and put `Task: work/<slug>.md` in the PR body.

## Close

1. `status: done`, `closed:` today (the merge date when a PR finished it), and a last work-log line
   saying what finished it: "Merged in PR 123", "Sent to Globex".
2. A merged PR is evidence, not proof. Close on merge only when the merge is the finish line.
   Otherwise ask.
3. If it was a Feature's last open item, ask whether the Feature is done too.

## Abandon

`status: abandoned`, `closed:` today, and a bullet starting `Abandoned.` with the reason. No reason
given: ask for one line. A duplicate or a typo is deleted instead.

## Reopen

`status` back to `todo` or `doing`, remove `closed:`, and a bullet saying why.

## Reprioritise, reassign, move

- Priority: 1, 2 or 3 only. A P1 gets a bullet on what breaks if it waits.
- Assignee: another person page (`brain-subject` creates one).
- Taken out of its feature: it becomes a Ticket (`type: work-item.ticket`, remove `feature:`).
  Put into a feature: it becomes a Task (`type: work-item.task`, set `feature:` and its area).
- A Feature moving area: change the `area:` of every one of its tasks too.

## Create a feature

The default answer is no. A Feature needs all three: something exists at the end you can point at,
a `**Done when:**` line someone else can check, and one owner (a person).

1. Check the existing features first; it may fit one.
2. Propose it in chat (title, area, owner, Done when) and wait for a yes.
3. Write it from `system/templates/new-feature.md`: `status: todo`, `area:`, `assignee:`, no
   `priority`, no `feature:`. Keep the `## Tasks` block from the template.
4. A task that has grown children was a feature all along: promote it.

A new area is a system change ([[CLAUDE]]): propose it, never create it unasked.

## Commit a feature to a period (optional)

If your team plans in periods, a Feature you commit to for a period gets `cycle`, `appetite`,
`starts`, `ends`. See [[planning]] and the *Planning* section of `.claude/rules/work.md`.

1. Add the four fields. It stays `todo` until `starts:`, then goes to `doing`.
2. Never put them on a Task. One task committed on its own still gets a Feature.
3. After `ends:`, the end-of-period close in `work-review` decides what happens.

## Check and save

`git pull --rebase --autostash` before. After the write, `python3 scripts/check-brain.py` (every C
check must be 0), then `git add -A && git commit -m "work: <slug> <what>" && git push`.

## Never

- Write a value outside the closed lists, a Task without a feature, or a Ticket with one.
- Invent a priority 1 or 3 from the tone of a request.
- Close someone else's work on inference alone.
- Put the period fields on a Task.
- Leave a brain edit uncommitted.
