---
title: ""
type: work-item.ticket
area: "[[]]"
status: todo
priority: 2
assignee: "[[]]"
tags: []
created: {{date:YYYY-MM-DD}}
created_by: "[[]]"
---
# 

What arrived or what needs doing, and how someone would know it is finished.

## Work log
- {{date:YYYY-MM-DD}} — created

<!--
HOW TO USE — delete this block when done.
A ticket is FLOW: everything that is not part of a feature — a bug, a partner ask, support,
ops and admin, a sales call, a one-off review. Part of a feature? Use new-task instead.
1. New note in work/, named as a short kebab-case slug (e.g. renew-company-domain).
   Every slug word must appear in the title.
2. Cmd+P → "Templates: Insert template" → new-ticket.
3. title: the human name. assignee / created_by: a person page, e.g. [[John Smith]].
4. area — REQUIRED, one of the areas:
       [[product-engineering]]  our software is wrong, platform, infrastructure
       [[customer-success]]     a partner's or customer's problem, onboarding, partner campaigns
       [[sales-marketing]]      sales calls, follow-ups, outreach, website, our own marketing
       [[company-ops]]          domains, seats, subscriptions, card, accounts
       [[strategy]]             OKRs, product & GTM strategy, pricing
   tags — topical, from system/tags.md. If it is for a partner add its tag:
       northwind or contoso (both when both). ALWAYS in customer-success.
   account — only for sales work: add  account: "[[globex]]"  (or a list) naming the sales
       accounts it serves — pages in sales/accounts/, nothing else.
5. status: todo | doing | blocked | done | abandoned — nothing else.
   blocked = waiting on something outside us; say what in the work log.
   priority: 1 = now (the only thing that interrupts planned work) | 2 = soon | 3 = someday.
6. Work it directly. If it grows past ~5 days or needs shaping, it becomes a Task inside a
   feature carrying ticket: pointing back at this page. How we plan: [[planning]].
7. Closing: status done (or abandoned) + closed: YYYY-MM-DD + a last work-log line.
   Forget the date and the end-of-session hook fills it in from git.
-->
