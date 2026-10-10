---
name: brain-hub
description: Use for "create a hub for X", "a page where I can see all the docs about X", "an index for X", "gather everything on X". Writes a document.hub in documents/ with an embedded Bases view that collects pages by link or tag, links a few existing pages so it is not empty, and syncs the brain.
---

# brain-hub

A hub is a page that gathers other pages for reading. It holds no work and owns nothing. A part of
the company where work keeps arriving is an area in `work/` — use `work-item`. A plain page is
`brain-doc`.

**The rules are CLAUDE.md** (types: [[types]], tags: [[tags]]) — read them if not in context. This
skill is only the procedure.

## Hub or area?

Would tasks and tickets live under it? Yes → an area (`work-item`). No, it only shows pages → a hub.
Nothing's `area:` or `feature:` ever points at a hub.

## Create a hub

1. Ask for the title, a one-line description, and how it gathers: by inbound link (default) or by
   a tag from [[tags]].
2. Pick a kebab-case slug from the title. Look first: `python3 scripts/catalog.py --type hub`. If
   `documents/<slug>.md` exists, ask before overwriting.
3. Resolve `created_by`: `git config user.email` → the `subject.person` page in `subjects/` whose
   `github_email` or `email` matches → `"[[Full Name]]"`.
4. Write `documents/<slug>.md` — frontmatter, a short intro, at least one base block:

   ````markdown
   ---
   title: "Billing"
   type: document.hub
   tags: [billing]
   created: 2026-01-20
   created_by: "[[Jane Doe]]"
   ---
   # Billing

   Everything about pricing and invoices. The main page: [[how-billing-works]].
   Any page that links this hub joins the table below.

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
   ````

   To gather by tag instead, swap `file.hasLink(this.file)` for `tags.contains("billing")`. To show
   work, use `type.startsWith("work-item")` and add `status` and `assignee` to `order`.
5. Fill it so it is not empty: find candidates with
   `grep -ril "<topic>" documents work`, show the list, and on the user's yes add
   `*Part of [[<slug>]].*` to the end of each page that does not link it yet. Never change a work
   item's `area:` or `feature:` to do this.
6. Tell the user what it lists. It appears in `documents/hubs.base` and the catalog by itself.

## Check and save

`git pull --rebase --autostash` before. After: `python3 scripts/check-brain.py` (must stay 0), then
`git add -A && git commit -m "hub: add <slug>" && git push`.

## Never

- A hub that holds work or carries `status:`, `owner:`, `area:` or `feature:`.
- A hub without a base block.
- A hand-written list of members in the prose — the base does that.
- A tag outside [[tags]].
- Adding the hub to `README.md` without the user's approval (a system file).
