---
title: "Work overview"
type: document.hub
tags: []
created: 2026-01-05
created_by: "[[Jane Doe]]"
---
# Work overview

Start the day here: the areas, their features and what is moving. How we plan: [[planning]].
The flow: [[tickets]].

## Areas
```base
filters:
  and:
    - type == "work-item.area"
formulas:
  status_rank: if(status == "doing", 0, if(status == "todo", 1, if(status == "blocked", 2, if(status == "done", 3, 4))))
  titled: file.asLink(title)
  open_n: file.backlinks.filter(value.asFile().properties.area.toString().contains(file.basename) && ["todo", "doing", "blocked"].contains(value.asFile().properties.status) && value.asFile().properties.type != "work-item.feature").length
  features_n: file.backlinks.filter(value.asFile().properties.type == "work-item.feature" && value.asFile().properties.area.toString().contains(file.basename)).length
properties:
  formula.titled:
    displayName: Title
  formula.features_n:
    displayName: Features
  formula.open_n:
    displayName: Open
views:
  - type: table
    name: Areas
    order:
      - formula.titled
      - owner
      - formula.features_n
      - formula.open_n
    sort:
      - property: formula.titled
        direction: ASC
    columnSize:
      formula.titled: 260
```
