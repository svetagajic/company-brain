---
title: "Usage metering"
type: document.spec
tags: [billing, platform]
created: 2026-10-28
created_by: "[[Marcus Webb]]"
---
# Usage metering

How we count usage for [[how-billing-works]]. Built by [[count-daily-usage-per-customer]].

- **The unit:** one synced record per customer per day.
- **When:** a nightly job at 02:00 UTC counts the previous day.
- **Re-syncs replace, never add** — a day counted twice keeps the later count.
- **Where it shows:** invoices ([[generate-monthly-invoices]]); later the dashboard
  ([[show-usage-in-dashboard]]).

Part of [[billing]].
