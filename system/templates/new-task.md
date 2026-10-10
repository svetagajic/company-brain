---
title: ""
type: work-item.task
area: "[[]]"
feature: "[[]]"
status: todo
priority: 2
assignee: "[[]]"
tags: []
created: {{date:YYYY-MM-DD}}
created_by: "[[]]"
---
# 

What needs doing, and how someone else would know it is finished.

## Work log
- {{date:YYYY-MM-DD}} — created

<!--
HOW TO USE — delete this block when done.
1. New note in work/, named as a short kebab-case slug (e.g. renew-company-domain).
   Every slug word must appear in the title.
2. Cmd+P → "Templates: Insert template" → new-task.
3. title: the human name. assignee / created_by: a person page, e.g. [[John Smith]].
4. area — REQUIRED, one of the areas:
       [[product-engineering]]  platform, code, dashboards, infrastructure
       [[customer-success]]     partner & customer issues, onboarding, partner campaigns
       [[sales-marketing]]      sales prep, deals, outreach, website, our own marketing
       [[company-ops]]          domains, seats, subscriptions, card, accounts
       [[strategy]]             OKRs, product & GTM strategy, pricing
   feature — REQUIRED. Every Task is part of a feature, e.g. "[[launch-self-serve-onboarding]]".
       Its area must be the feature's area. No feature? Then it is flow — use the
       new-ticket template instead.
   tags — topical, from system/tags.md. If the work is for a partner add its tag:
       northwind or contoso (both when both). ALWAYS in customer-success.
5. status: todo | doing | blocked | done | abandoned — nothing else.
   blocked = waiting on something outside us; say what in the work log.
   priority: 1 (drop everything) | 2 (normal) | 3 (whenever).
6. Not part of a feature (a bug, a partner ask, ops, a sales call)? It is a ticket —
   new-ticket template. How we plan: [[planning]].
7. Closing: status done (or abandoned) + closed: YYYY-MM-DD + a last work-log line.
   Forget the date and the end-of-session hook fills it in from git.
-->
