---
paths:
  - "work/**"
---

# Work module — the rules

The board: everything anyone does, as a page in `work/`. These are the enforceable rules; the
reasoning and worked examples are [[work-item-rules]]. The procedure is the `work-item` skill (one
item) and `work-review` (the sweep). `check-brain.py` verifies — its header lists every check.

**The board tracks all work** — engineering, sales, admin, a domain warm-up. Nothing is too small
or too non-technical: a Task in a feature, or a Ticket in the flow.

## The closed lists — nothing outside these is legal

The `work-item.*` types are in [[types]]. The rest:

```
status   todo · doing · blocked · done · abandoned       done and abandoned are terminal
priority 1 · 2 · 3      1 = drop other things · 2 = default · 3 = whenever
```

- **An Area carries no status, ever.** Anything that can be finished carries `status`; Tasks and
  Tickets also carry `priority`, always written out. A Feature has no priority: the goal it
  serves ranks it.
- **An off-list value falls through every board formula's final `else`** — the item silently
  leaves the board while its file still reads as open. It has happened repeatedly: `someday`,
  `dropped`, `in-progress` twice.
- `blocked` = waiting on something outside us, named in the body (a work-log line starting
  **`Blocked on`**). Nobody on it is `todo`, not blocked. There is no `paused`.
- `abandoned` = we decided not to do it, and the record stays — the reason in the work log. Delete
  only an item with no decision in it: a duplicate, a typo.

## What each type is

```
Area      where work belongs, forever             owner, never status/priority
Feature   something we build, with an end —       a Done when line, carries area:,
          planned work, made of Tasks             may hold a single task
Task      one person, half a day to five days,    ALWAYS in a feature — planned work
          a finish someone else can verify
Ticket    FLOW — everything not in a feature:     worked directly; may carry
          a bug, a partner ask, support, ops,     branch/pr; NEVER feature:
          a sales call, a one-off review
```

- Below half a day is a checklist item in another task. Over five days, split it.
- **Every Task is in a feature; anything without one is a Ticket** (C15). **A Ticket never carries
  `feature:`** (C16).
- A ticket that grows into planned work (past ~five days, or it needs shaping) becomes a Task in a
  feature carrying `ticket: "[[the-ticket]]"`; the ticket closes when the Task lands.
- **A finish that is the sum of other people's work is not a Task** — it is a container, or a
  `document.spec` when the page is design. Creating a container has a gate: the `work-item` skill.
- A task that has acquired children was a feature all along: promote it.

## Placing work — `area:` and `feature:`

```
task      area: (required while open)  ·  feature: (required)
ticket    area: (required while open)  ·  never feature:
feature   area: (required)             ·  never feature:
area      neither — top-level
```

**The areas** — the only legal `area:` targets; each page's `owner:` and *What lives here* say more:

| Area | What goes there |
|---|---|
| [[product-engineering]] | the product and the code: features, the platform, APIs, dashboards, databases, security bugs, tooling |
| [[customer-success]] | partner and customer **issues and onboarding**: integration support, partner requests and bugs |
| [[sales-marketing]] | preparing sales (process, decks, site, outreach domains), doing sales (outreach, meetings, deals), marketing |
| [[company-ops]] | running the company: domains and DNS, mailboxes and seats, subscriptions, the card, accounts and access, the cloud bill, secrets and keys |
| [[strategy]] | direction: OKRs, product and go-to-market strategy, pricing decisions, product boundaries |

- **Builds vs issues.** A feature a customer asked for is a build → Product & Engineering. A customer
  whose integration breaks is an issue → Customer Success, even when the fix is code. **Deals are flow, the
  sales process is planned:** "prepare the Globex pitch" is a ticket; "warm up the outreach domain" is a
  task in the sales-process feature.
- A task carries **its feature's** area (C12). Never point either field at a task or a document.
- `area:` and `feature:` alone populate the area and feature tables; body links are see-also.
- `part_of:` is retired (C1). Closed history with no area is grandfathered.
- Domains, seats, subscriptions, the card are **Tasks/Tickets in [[company-ops]]**, not documents.

## Work → Sales — the one cross-module link

Work may depend on Sales; Sales never depends on Work.

```yaml
account: "[[globex]]"            # or a list: account: ["[[globex]]", "[[initech]]"]
```

- A Ticket, Task or Feature that serves sales accounts names them in `account:` — **only
  `sales.account` pages** (C17). Body links to accounts are see-also.
- A sales page never carries `status`, `priority`, `area:`, `feature:` and never links a work item
  in its frontmatter. An account never carries `status`; a ticket never carries `stage`.

## Planning — use your own method ([[planning]])

- **A Feature is planned work:** it has an end and a `**Done when:**` line in its body. `todo` =
  not started, `doing` = someone is building it now. Its owner decides which tasks are in it.
- **Flow is the tickets**, by priority: **1 now** (the only thing that interrupts planned work),
  **2 soon**, **3 someday**.
- **At most three items in `doing` per person.**
- **Optional — periods.** A team that plans in fixed periods (sprints, cycles, quarters) gives a
  Feature it commits to four fields. Only a Feature carries them. Teams that don't, leave them out.

```yaml
cycle: 2026-Q1          # the period's name
appetite: 20d           # a limit in working days, not an estimate
starts: 2026-01-05
ends: 2026-03-27
```

  Once a Feature has one of them it needs all four; it goes to `doing` on `starts:`; an open one
  past `ends:` is decided on (close, abandon, or take it out of the period) instead of rolling
  over. C14 checks all of it.

## Naming and frontmatter

- Slug words must all appear in the title (C2), after stripping `rec-` · `fe-` · `be-`. Fix drift
  by retitling, never by lengthening the slug.

```yaml
---
title: "Short imperative title"
type: work-item.task                 # or .ticket / .feature / .area
status: doing
priority: 2                          # Tasks and Tickets only
assignee: "[[John Smith]]"        # a subject.person only
area: "[[product-engineering]]"      # required while open (and on every Feature)
feature: "[[launch-self-serve-onboarding]]" # required on a Task, never on a Ticket
account: "[[globex]]"                # optional — sales accounts this work serves
tags: [onboarding]                   # topical only, from [[tags]]
created: 2026-01-05                  # set by Claude on creation
created_by: "[[John Smith]]"      # set by Claude on creation
branch: task/<slug>                  # set by Claude when work starts
pr: https://github.com/.../pull/N    # set by Claude when the PR opens
closed: 2026-01-28                   # set on done/abandoned; removed if reopened
---
```

- An Area has `owner:` instead of `status` + `priority` + `assignee`, and `drive:` — its Drive folder.
- **Closing** is three things together: `status` → `done`/`abandoned`, `closed:` → today, and a last
  work-log line saying what finished it (C13 catches a missing date; the Stop hook fills it).
- **Repo tags:** `frontend` for the signed-in dashboards, `website` for the marketing site;
  backend-only work gets neither.
- **Partner tags:** one per partner (`northwind`, `contoso`) on work for that partner (both when both),
  always decided in Customer Success. Work for every partner gets none.

## Rhythm

- **Review — once a week**, by hand, [[Jane Doe]] (`work-review`).
- **Planning** — whenever your method says; the brain only records the result ([[planning]]).

## Verification

After any write under `work/`: `python3 scripts/check-brain.py` — every C check must be 0.
