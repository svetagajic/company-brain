---
title: "Launch self-serve onboarding"
type: work-item.feature
area: "[[product-engineering]]"
tags: [onboarding]
status: todo
assignee: "[[John Smith]]"
created: 2026-01-05
created_by: "[[Jane Doe]]"
---
# Launch self-serve onboarding

**Serves:** new customers go live without our help. **Why:** every new customer today needs a call
with us to get started. **Done when:** a new customer signs up and sees their first results with no
human involved. **In / Out:** sign-up, setup checklist, first-run screen / billing changes.
**Sketch:** the owner writes it. **Risks:** single sign-on. **Depends on:** nothing.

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
- 2026-01-05 — Created; starts once the sign-up flow is agreed.
