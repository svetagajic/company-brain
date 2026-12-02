---
title: "Contoso rollout"
type: work-item.feature
area: "[[customer-success]]"
tags: [contoso, onboarding]
status: doing
assignee: "[[Elena Rossi]]"
created: 2026-11-12
created_by: "[[Elena Rossi]]"
---
# Contoso rollout

**Serves:** [[contoso]]'s sellers use Acme from the first day of their January season.
**Why:** our second partner, and the first rolling out to hundreds of customers at once.
**Done when:** Contoso's first 50 sellers are live and Contoso's support team handles their
questions without us. **In / Out:** data migration, integration guide, support training /
changes to the product. **Risks:** their support team's time in December.

Kickoff: [[2026-11-12-contoso-rollout-kickoff]].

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
- 2026-11-12 — Started at the kickoff.
- 2026-11-28 — Historical data migrated; the guide is in review.
