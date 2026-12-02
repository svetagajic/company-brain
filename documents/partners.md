---
title: "Partners"
type: document.hub
tags: [partner]
created: 2026-11-12
created_by: "[[Elena Rossi]]"
---
# Partners

The companies that give Acme to their own customers — [[northwind]] and [[contoso]] — and
everything written about working with them. Any page that links this hub joins the table below;
the partners' own work is on the [[customer-success]] area page, grouped by partner tag.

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
