---
title: "Set up the outbound sales process"
type: work-item.feature
area: "[[sales-marketing]]"
tags: [sales]
status: done
assignee: "[[Tom Okafor]]"
created: 2026-10-01
created_by: "[[Jane Doe]]"
closed: 2026-10-30
---
# Set up the outbound sales process

**Serves:** a steady flow of first meetings without the founders writing every email.
**Done when:** a sequence, a warmed-up sending domain and the first list are in place and the first
touches have gone out. **In / Out:** the sequence, the domain, the ideal customer profile / paid ads.

The front page: [[sales]]. The sequence: [[outbound-sequence]].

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
- 2026-10-05 — Started.
- 2026-10-30 — Done: first touches out to Globex, Initech and the October list.
