---
title: "Usage-based invoicing"
type: work-item.feature
area: "[[product-engineering]]"
tags: [billing]
status: doing
assignee: "[[Marcus Webb]]"
created: 2026-10-28
created_by: "[[Jane Doe]]"
---
# Usage-based invoicing

**Serves:** we bill what [[how-billing-works]] says — a platform fee plus usage — without a
spreadsheet. **Why:** invoices are assembled by hand each month, and the second partner doubled
the work. **Done when:** on the 1st of the month every customer gets a correct invoice with no
manual step. **In / Out:** daily usage counts, invoice generation, usage in the dashboard / new
prices ([[decide-2027-pricing-tiers]]). **Risks:** usage counted twice on re-syncs.

Part of [[billing]].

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
- 2026-11-03 — Started.
- 2026-11-20 — Usage counting is live; invoices next.
