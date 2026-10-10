---
title: "Product & Engineering"
type: work-item.area
drive: https://drive.google.com/drive/folders/<folder-id>
tags: []
owner: "[[John Smith]]"
created: 2026-01-05
created_by: "[[Jane Doe]]"
---
# Product & Engineering

> [!info]- What lives here (click to expand)
> One of the areas every piece of work resolves to ([[work-item-rules]]). It never finishes:
> planned work sits in its **Features**, everything else carries just `area:`.
>
> **What lives here:** building the product and the code: features, the platform, APIs, dashboards, databases, tooling, and security bugs in product behaviour.

## Features
```base
filters:
  and:
    - type == "work-item.feature"
    - area.linksTo(this.file)
formulas:
  status_rank: if(status == "doing", 0, if(status == "todo", 1, if(status == "blocked", 2, if(status == "done", 3, 4))))
  titled: file.asLink(title)
  prio: if(priority == 1, "🔴 P1", if(priority == 2, "🟡 P2", if(priority == 3, "🟢 P3", "— unset")))
  phase: if(status == "doing", "① doing", if(status == "todo", "② todo", if(status == "blocked", "③ blocked", if(status == "done", "④ done", "⑤ abandoned"))))
  open_n: file.backlinks.filter(value.asFile().properties.feature.toString().contains(file.basename) && ["todo", "doing", "blocked"].contains(value.asFile().properties.status)).length
  closed_n: file.backlinks.filter(value.asFile().properties.feature.toString().contains(file.basename) && ["done", "abandoned"].contains(value.asFile().properties.status)).length
  progress: formula.closed_n + " / " + (formula.open_n + formula.closed_n)
properties:
  formula.titled:
    displayName: Title
  priority:
    displayName: Prio
  formula.open_n:
    displayName: Open
  formula.progress:
    displayName: Closed / all
views:
  - type: table
    name: Features
    groupBy:
      property: formula.phase
      direction: ASC
    order:
      - formula.titled
      - assignee
      - formula.open_n
      - formula.progress
    sort:
      - property: formula.status_rank
        direction: ASC
    columnSize:
      formula.titled: 300
```

## Tasks
```base
filters:
  and:
    - type.startsWith("work-item")
    - type != "work-item.feature"
    - type != "work-item.area"
    - area.linksTo(this.file)
formulas:
  titled: file.asLink(title)
  prio: if(priority == 1, "🔴 P1", if(priority == 2, "🟡 P2", if(priority == 3, "🟢 P3", "— unset")))
  phase: if(status == "doing", "① doing", if(status == "todo", "② todo", if(status == "blocked", "③ blocked", if(status == "done", "④ done", "⑤ abandoned"))))
  feature_t: if(feature, feature.asFile().asLink(feature.asFile().properties.title), "")
properties:
  formula.titled:
    displayName: Title
  priority:
    displayName: Prio
  formula.feature_t:
    displayName: Feature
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
      - formula.feature_t
    sort:
      - property: priority
        direction: ASC
    columnSize:
      formula.titled: 594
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
      - formula.feature_t
    sort:
      - property: closed
        direction: DESC
    columnSize:
      formula.titled: 360

```

## Recently closed
```base
filters:
  and:
    - type.startsWith("work-item")
    - type != "work-item.feature"
    - type != "work-item.area"
    - area.linksTo(this.file)
    - or:
        - status == "done"
        - status == "abandoned"
    - closed > now() - "14d"
formulas:
  titled: file.asLink(title)
  feature_t: if(feature, feature.asFile().asLink(feature.asFile().properties.title), "")
properties:
  formula.titled:
    displayName: Title
  formula.feature_t:
    displayName: Feature
views:
  - type: table
    name: Recently closed
    order:
      - formula.titled
      - status
      - closed
      - assignee
      - formula.feature_t
    sort:
      - property: closed
        direction: DESC
    columnSize:
      formula.titled: 360
```
