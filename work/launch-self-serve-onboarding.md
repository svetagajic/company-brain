---
title: "Launch self-serve onboarding"
type: work-item.feature
area: "[[product-engineering]]"
tags: [onboarding]
status: doing
assignee: "[[John Smith]]"
created: 2026-10-20
created_by: "[[John Smith]]"
---
# Launch self-serve onboarding

**Serves:** new customers go live without our help. **Why:** every new customer today needs a call
with us to get started, which caps how many partners' customers we can take on. **Done when:** a
new customer signs up and sees their first results with no human involved. **In / Out:** sign-up,
setup checklist, single sign-on, first-run screen / billing changes ([[usage-based-invoicing]]).
**Risks:** single sign-on depends on partners' identity providers. **Depends on:** nothing.

The how-to for customers: [[onboarding]].

## Tasks
```base
filters:
  and:
    - type.startsWith("work-item")
    - type != "work-item.feature"
    - type != "work-item.area"
    - feature.linksTo(this.file)
formulas:
  titled: file.asLink(title)
  prio: if(priority == 1, "🔴 P1", if(priority == 2, "🟡 P2", if(priority == 3, "🟢 P3", "— unset")))
  phase: if(status == "doing", "① doing", if(status == "todo", "② todo", if(status == "blocked", "③ blocked", if(status == "done", "④ done", "⑤ abandoned"))))
properties:
  formula.titled:
    displayName: Title
  priority:
    displayName: Prio
views:
  - type: table
    name: Open
    filters:
      and:
        - status != "done"
        - status != "abandoned"
    groupBy:
      property: formula.phase
      direction: ASC
    order:
      - formula.titled
      - priority
      - status
      - assignee
    sort:
      - property: priority
        direction: ASC
    columnSize:
      formula.titled: 360
  - type: table
    name: Closed
    filters:
      and:
        - or:
            - status == "done"
            - status == "abandoned"
    order:
      - formula.titled
      - status
      - closed
      - assignee
    sort:
      - property: closed
        direction: DESC
    columnSize:
      formula.titled: 360
```

## Work log
- 2026-11-02 — Started; [[Priya Patel]] takes the screens, [[Marcus Webb]] single sign-on.
- 2026-11-24 — Guided tour dropped: the checklist covers it ([[add-guided-product-tour]]).
- 2026-11-26 — Sign-up flow shipped behind a flag; [[northwind]] testing it.
