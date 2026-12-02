---
title: "Fix login timeout on slow networks"
type: work-item.ticket
area: "[[product-engineering]]"
tags: [platform]
status: done
priority: 1
assignee: "[[John Smith]]"
created: 2026-01-15
created_by: "[[Jane Doe]]"
closed: 2026-01-19
---
# Fix login timeout on slow networks

Reported by [[northwind]] on 2026-01-15: logins time out after 10 seconds on mobile networks. A P1
because their launch was the next week.

## Work log
- 2026-01-15 — Created from the [[2026-01-15-northwind-kickoff]] meeting.
- 2026-01-19 — Done: timeout raised to 30 seconds with a retry; released before their launch.
