---
title: "Initech"
type: sales.account
stage: bad-timing
owner: "[[Jane Doe]]"
country: "Netherlands"
drive:
revisit: 2027-02-01
next_step:
next_date:
created: 2026-10-24
created_by: "[[Tom Okafor]]"
---
# Initech

## Account plan
**Why them:** a marketplace with 300 sellers and a reporting page nobody maintains.
**Approach:** [[lee-chen]] is the champion. Come back with the usage-billing story once it ships.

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
- 2026-11-21 · [[lee-chen]]: not before their new budget in February — stage → bad-timing
- 2026-10-27 · first touch to [[lee-chen]]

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
