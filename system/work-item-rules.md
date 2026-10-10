---
title: "Work Item Rules"
type: document.spec
tags: [documentation]
created: 2026-01-05
created_by: "[[Jane Doe]]"
---
# Work Item Rules

> [!important] **The why behind the Work module.** The rules themselves are
> `.claude/rules/work.md`, loaded whenever Claude works under `work/`. This page keeps the
> reasoning. Where the two disagree, the rules file and `scripts/check-brain.py` win. How modules
> fit together in general: `system/modules.md`.

## The model in one picture

```
AREA      where work belongs, forever        owner · never finishes
  └── FEATURE   a plan we chose to build     ends · done-when · carries area:
  │     └── Task, Task, Task                 planned work — area: + feature:
  └── Ticket, Ticket                         flow work    — area: only
```

## Why it is shaped this way

- **The board tracks all work.** Engineering, sales, admin, a domain renewal. If something anyone
  does is not on the board, it is the thing that gets forgotten.
- **Two containers, because work comes in two kinds.** An **Area** never finishes — work keeps
  arriving. A **Feature** ends and leaves something behind. One type for both would carry a
  `status` that can never be `done`, and a field that lies teaches people to ignore the board.
- **Task vs Ticket is planned vs flow.** A Task is part of a feature: we chose it. A Ticket is
  everything else: a bug, a partner's ask, ops, a sales call. Being in a feature and being a Task
  are the same thing, so the checker can enforce it.
- **Closed lists for `status` and `priority`.** Every board view is a formula over these values; an
  off-list value falls through the formula and the item silently disappears while its file still
  looks open.
- **`blocked` means waiting on something named.** "Nobody is on it" is `todo`. Without the named
  blocker, `blocked` becomes a place to hide work.
- **Closing is three things together** — the status, the `closed:` date and a last log line saying
  what finished it — so "what closed this week" is always answerable.
- **The brain does not pick a planning method.** It needs only planned work (Features made of
  Tasks) and flow (Tickets). Teams that plan in periods add four optional fields to a Feature, and
  the checker makes sure an unfinished one is decided on rather than rolling over ([[planning]]).
- **Slugs are handles, titles are names.** Every slug word appears in the title, and drift is fixed
  by retitling, never by renaming the file — renaming breaks every link to it.

Related: [[CLAUDE]] · [[types]] · [[tags]] · [[sales-rules]].
