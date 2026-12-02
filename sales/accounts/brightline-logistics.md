---
title: "Brightline Logistics"
type: sales.account
stage: lost
owner: "[[Tom Okafor]]"
country: "Spain"
drive: https://drive.google.com/drive/folders/<folder-id>
revisit:
next_step:
next_date:
closed: 2026-11-25
created: 2026-10-24
created_by: "[[Tom Okafor]]"
---
# Brightline Logistics

## Account plan
**Why them:** a freight broker that wanted shipment reports for its customers.
**Approach:** Pilot with [[frank-osei]]'s team.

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
- 2026-11-25 · they chose to build it in-house after the pilot — stage → lost
- 2026-11-03 · two-week pilot started
- 2026-10-29 · intro call with [[frank-osei]] — stage → deal-open
- 2026-10-27 · first touch to [[frank-osei]]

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
