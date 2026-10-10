---
title: "Tickets"
type: document.hub
tags: []
created: 2026-01-05
created_by: "[[Jane Doe]]"
---
# Tickets

The flow — everything that is not part of a feature: bugs, partner asks, ops, sales calls.

## Tasks
```base
filters:
  and:
    - file.inFolder("work")
    - type == "work-item.ticket"
formulas:
  titled: file.asLink(title)
  prio: 'if(priority == 1, "🔴 P1", if(priority == 2, "🟡 P2", if(priority == 3, "🟢 P3", "— unset")))'
  phase: 'if(status == "doing", "① doing", if(status == "todo", "② todo", if(status == "blocked", "③ blocked", if(status == "done", "④ done", "⑤ abandoned"))))'
views:
  - type: table
    name: Tickets
    groupBy:
      property: formula.phase
      direction: ASC
    order:
      - formula.titled
      - priority
      - status
      - assignee
      - created
    sort:
      - property: priority
        direction: ASC
    columnSize:
      formula.titled: 417
      priority: 70
      note.assignee: 135

```

## Documents
```base
filters:
  and:
    - type.startsWith("document")
    - file.hasLink(this.file)
formulas:
  titled: file.asLink(title)
views:
  - type: table
    name: Documents
    order:
      - formula.titled
      - created
```
