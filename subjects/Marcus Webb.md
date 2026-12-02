---
type: subject.person
github_email: marcus@acme.example
email: marcus@acme.example
---
# Marcus Webb

Role: engineer — the platform, the partner API and billing (backend).

## My work
```base
filters:
  and:
    - type == "work-item.task"
    - assignee.toString().contains(this.file.basename)
formulas:
  titled: file.asLink(title)
  prio: if(priority == 1, "🔴 P1", if(priority == 2, "🟡 P2", if(priority == 3, "🟢 P3", "— unset")))
  phase: if(status == "doing", "① doing", if(status == "todo", "② todo", if(status == "blocked", "③ blocked", if(status == "done", "④ done", "⑤ abandoned"))))
  area_t: if(area, area.asFile().asLink(area.asFile().properties.title), "— no area")
  feature_t: if(feature, feature.asFile().asLink(feature.asFile().properties.title), "")
properties:
  formula.titled:
    displayName: Title
  priority:
    displayName: Prio
  formula.area_t:
    displayName: Area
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
      - formula.area_t
      - formula.feature_t
    sort:
      - property: priority
        direction: ASC
    columnSize:
      formula.titled: 451
  - type: table
    name: Closed, last 14 days
    filters:
      and:
        - or:
            - status == "done"
            - status == "abandoned"
        - closed > now() - "14d"
    order:
      - formula.titled
      - status
      - closed
      - formula.area_t
      - formula.feature_t
    sort:
      - property: closed
        direction: DESC
    columnSize:
      formula.titled: 320

```
