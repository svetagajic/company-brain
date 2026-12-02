---
title: "Fix duplicate webhook deliveries to Northwind"
type: work-item.ticket
area: "[[customer-success]]"
tags: [northwind, partner-api]
status: doing
priority: 1
assignee: "[[Marcus Webb]]"
created: 2026-12-01
created_by: "[[Elena Rossi]]"
branch: ticket/fix-duplicate-webhook-deliveries
---
# Fix duplicate webhook deliveries to Northwind

[[northwind]] reports that some sync-finished webhooks arrive two or three times, so their
customers get duplicate emails. A P1: customers are noticing. The fix is code, but it is their
issue, so it lives in Customer Success.

## Work log
- 2026-12-01 — Reported by Northwind; [[Elena Rossi]] confirmed it in the delivery logs.
- 2026-12-02 — Cause found: retries fire before the first delivery times out. Fixing.
