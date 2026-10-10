---
title: ""
type: work-item.feature
area: "[[]]"
status: todo
assignee: "[[]]"
tags: []
cycle:
appetite:
starts:
ends:
created: {{date:YYYY-MM-DD}}
created_by: "[[]]"
---
# 

**Serves:** which goal it moves ([[strategy]]).
**Why:** the problem, and why now.
**Done when:** a finish someone else can check.
**In / Out:** the tasks in it · what is explicitly not in it — the owner decides.
**Sketch:** roughly how it will be built — the owner writes it.
**Risks:** what could make it run long — the owner writes it.
**Depends on:** who or what it waits for.

## Tasks

Every Task and Ticket with `feature:` pointing here. **Open** first, grouped by status; the full
history is under **Closed** in the view dropdown.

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

<!--
HOW TO USE — delete this block when done.
1. New note in work/, named as a short kebab-case slug. Every slug word must appear in the title.
2. Cmd+P → "Templates: Insert template" → new-feature.
3. A feature is something we BUILD, with an end and a Done when line. It may hold a single task.
   status: todo until someone starts building it, then doing.
4. cycle / appetite / starts / ends are OPTIONAL — only if your team plans in periods. Leave all
   four empty otherwise; fill all four if you use them (cycle: 2026-Q1 · appetite: 20d, a limit
   in working days · starts / ends: YYYY-MM-DD). Only a feature carries them. How we plan: [[planning]].
5. area — REQUIRED, one of the areas; no priority on a feature.
-->
