---
title: "Count daily usage per customer"
type: work-item.task
area: "[[product-engineering]]"
feature: "[[usage-based-invoicing]]"
tags: [billing, platform]
status: done
priority: 2
assignee: "[[Marcus Webb]]"
created: 2026-10-28
created_by: "[[Marcus Webb]]"
branch: task/count-daily-usage-per-customer
pr: https://github.com/acme-example/app/pull/398
closed: 2026-11-20
---
# Count daily usage per customer

A nightly job that writes one usage row per customer per day; re-syncs replace, never add.

## Work log
- 2026-11-03 — Started.
- 2026-11-20 — Done: running nightly; a month of history backfilled.
