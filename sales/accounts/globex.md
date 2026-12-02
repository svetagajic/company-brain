---
title: "Globex"
type: sales.account
stage: deal-open
owner: "[[Jane Doe]]"
country: "Germany"
drive: https://drive.google.com/drive/folders/<folder-id>
revisit:
next_step: "Demo with the CFO's team"
next_date: 2026-12-04
created: 2026-10-24
created_by: "[[Tom Okafor]]"
---
# Globex

## Account plan
**Why them:** a distributor with about 200 business customers who get a hand-built monthly spreadsheet — the [[ideal-customer-profile]] exactly.
**Approach:** [[maria-garcia]] is the champion; the CFO's team signs. Lead with partner dashboards, then invoicing by usage.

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
- 2026-12-04 · demo booked, CFO's team invited
- 2026-11-18 · discovery call — [[2026-11-18-globex-discovery-call]]; stage → deal-open
- 2026-11-12 · [[maria-garcia]] replied to E2 and asked for a call; sequence stopped for everyone
- 2026-10-27 · first touch to [[maria-garcia]]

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
