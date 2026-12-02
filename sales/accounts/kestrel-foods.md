---
title: "Kestrel Foods"
type: sales.account
stage: in-contact
owner: "[[Tom Okafor]]"
country: "Ireland"
drive:
revisit:
next_step: "Ana Silva · E2"
next_date: 2026-12-03
created: 2026-10-24
created_by: "[[Tom Okafor]]"
---
# Kestrel Foods

## Account plan
**Why them:** a food wholesaler with 120 restaurant customers on a self-built portal.
**Approach:** Start with [[ana-silva]]; [[ben-carter]] follows two days later.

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
- 2026-11-25 · first touch to [[ana-silva]]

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
