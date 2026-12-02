---
title: "Halcyon Health"
type: sales.account
stage: qualified
owner: "[[Tom Okafor]]"
country: "United Kingdom"
drive:
revisit:
next_step: "David Kim · book the call"
next_date: 2026-12-03
created: 2026-10-24
created_by: "[[Tom Okafor]]"
---
# Halcyon Health

## Account plan
**Why them:** a distributor of medical supplies whose clinic customers ask for usage reports.
**Approach:** [[david-kim]] said yes to a call; book it for the week of 2026-12-07.

## Contacts
```base
filters:
  and:
    - type == "sales.contact"
    - account.linksTo(this.file)
formulas:
  titled: file.asLink(title)
properties:
  formula.titled:
    displayName: Contact
views:
  - type: table
    name: Contacts
    order:
      - formula.titled
      - role
      - rank
      - persona
      - state
      - step
      - next_step
      - next_date
      - last_touch
      - missing
    sort:
      - property: rank
        direction: ASC
    columnSize:
      formula.titled: 200
```

## Timeline
- 2026-11-27 · [[david-kim]] replied yes to a call — stage → qualified
- 2026-11-04 · first touch to [[david-kim]]

## Meetings
```base
filters:
  and:
    - type == "document.notes"
    - account.linksTo(this.file)
formulas:
  titled: file.asLink(title)
properties:
  formula.titled:
    displayName: Meeting
views:
  - type: table
    name: Meetings
    order:
      - formula.titled
      - meeting_date
    sort:
      - property: meeting_date
        direction: DESC
```

## Work
```base
filters:
  and:
    - file.inFolder("work")
    - file.hasLink(this.file)
formulas:
  titled: file.asLink(title)
properties:
  formula.titled:
    displayName: Work
  assignee:
    displayName: Owner
views:
  - type: table
    name: Work
    order:
      - formula.titled
      - status
      - assignee
      - priority
    sort:
      - property: status
        direction: ASC
```
