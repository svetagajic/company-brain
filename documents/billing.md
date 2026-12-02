---
title: "Billing"
type: document.hub
tags: [billing]
created: 2026-10-28
created_by: "[[Jane Doe]]"
---
# Billing

Everything about pricing and invoices. The main page: [[how-billing-works]]; how usage is counted:
[[usage-metering]]. Any page that links this hub joins the tables below.

## Documents
```base
filters:
  and:
    - type.startsWith("document")
    - file.hasLink(this.file)
formulas:
  titled: file.asLink(title)
views:
  - type: table
    name: Documents
    order:
      - formula.titled
      - created
```

## Work
```base
filters:
  and:
    - type.startsWith("work-item")
    - file.hasLink(this.file)
formulas:
  titled: file.asLink(title)
views:
  - type: table
    name: Work
    order:
      - formula.titled
      - status
      - assignee
```
