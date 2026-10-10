---
title: "Globex"
type: sales.account
stage: in-contact
owner: "[[Jane Doe]]"
country: "Germany"
drive:
revisit:
next_step: "Maria Garcia · E2"
next_date: 2026-01-20
created: 2026-01-09
created_by: "[[Jane Doe]]"
---
# Globex

## Account plan
**Why them:** a fictional prospect, here to show how the pipeline works.
**Approach:** start with the champion, [[maria-garcia]].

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
- 2026-01-12 · first touch to [[maria-garcia]]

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
