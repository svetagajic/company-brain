# Tag registry

**Every content tag used in the structured pillars (`documents/`, `work/`, `subjects/`)
is defined here.** If a tag isn't in the table below, don't use it there — skills refuse
unknown tags. This file is the source of truth for what each tag means and who owns its
definition.

**Kind information is captured by `type:`, not by tags.** The closed list of every
`type:` value lives in [[types]]. Tags are **topical only** — they answer *"what topic
is this page about?"*, never *"what kind of page is this?"*.

**Kind-ish words are `type:` values, never tags:** `doc`, `spec`, `notes`, `overview`,
`source`, `sop`, `task`, `subject`, `ticket`, `concept`, `planning`, `meta`. The subject
flavors `person` / `partner` / `merchant` are `subject.person` / `subject.partner` /
`subject.merchant` — but `partner` **is also a topical tag** (a doc/task *about* partners).

**`system/` is exempt.** Files in `brain/system/` are freeform — they can carry any tags,
none, or a mix. The registry only governs the structured pillars.

## The rules

1. **Registered-only.** `brain-doc`, `work-item`, `brain-subject`, `brain-hub` all
   read this file before writing frontmatter. An unknown tag is a bug, not a shortcut.
2. **First-come-first-served on meaning.** Whoever registers a tag owns its definition.
   To change what an existing tag means, talk to its owner — don't silently redefine it
   underneath other pages that already use it.
3. **Reuse before invent.** Before proposing a new tag, look through the table and ask:
   *does an existing tag cover ≥80% of what I mean?* If yes, use it. Near-duplicates
   fragment search and defeat the point of a registry.
4. **New tag = approval, then same-commit registration.** This file is a system file, so a new
   tag needs explicit approval in chat first ([[CLAUDE]], *Changing the system*). If a new tag
   genuinely belongs and is approved, add a row to
   the table (owner = you, one-line prescriptive description) in the **same commit** as
   the first page that uses it. Never introduce a tag without registering it.

## Registry (topical tags only)

| Tag             | Owner          | When to use it |
| --------------- | -------------- | -------------- |
| `analytics`     | [[John Smith]] | On a doc or task about the analytics surface — metrics definitions, dashboards, reports. Does **not** cover platform observability (logging, tracing, alerting) — that is `platform`. |
| `billing`       | [[Jane Doe]]   | On a doc or task about pricing, fees, invoicing, payments or anything that computes a currency amount. Not for one customer's deal — that lives on their page. |
| `documentation` | [[Jane Doe]]   | On a doc or task about **external written material** — the public API reference, integration guides, help-center articles. **Not** internal brain pages — those are typed, not tagged. |
| `frontend`      | [[John Smith]] | On a task or doc for **the signed-in product UI** (the app's dashboards). **Required** on any task whose branch lives in a frontend repo. **Not** the public marketing site — that is `website`. |
| `onboarding`    | [[Jane Doe]]   | On a doc or task about getting a new customer set up — sign-up, integration setup, the first sync. Not what happens to an account after it is live. |
| `partner`       | [[John Smith]] | Topical tag for content *about* partners as a class — integrations, partner-side data flows, partner deliverables. **Distinct from `type: subject.partner`** (a partner's own identity page). Use `partner-api` when the topic is the API surface itself. |
| `partner-api`   | [[Jane Doe]]   | On a doc or task about the public partner API — routes, payloads, auth, the OpenAPI spec. The wire contract, not partner-specific data flows (those are `partner`). |
| `platform`      | [[John Smith]] | On a doc or task that is **platform substrate** — cross-cutting infrastructure: logging, observability, alerting, database, deployment, secrets, reliability. |
| `sales`         | [[Jane Doe]]   | On a document about **selling** — a sequence, the ICP and playbook, a meeting with a prospect (which also carries `account:`). The records — accounts and contacts — are `sales.*` types in `sales/` and carry no tags ([[sales-rules]]). |
| `website`       | [[John Smith]] | On a doc or task about **the public marketing site** — its repo, hosting, domain, copy and visual identity. Distinct from `frontend` (the signed-in product). |
| `northwind`     | [[Jane Doe]]   | Work or a page **for [[northwind]]** specifically: its customers, requests, bugs, integrations. **Always on Customer Success work that is for Northwind** — the area's *By partner* view groups on it. Add `contoso` too when it is for both. |
| `contoso`       | [[Jane Doe]]   | Work or a page **for [[contoso]]** specifically. Same rule as `northwind`. |

## Adding a new tag — the workflow

1. **Read the table above.** Is there a tag that already covers ≥80% of your meaning?
2. **If yes → use it.** Don't invent a near-duplicate.
3. **If no → propose it to the user explicitly.** Name the closest existing tag(s) you
   considered, and why they don't fit. Wait for confirmation.
4. **Add a row** to the table — owner = current user (resolved via `git config user.email`
   → `subjects/<Full Name>.md`), plus a one-line **prescriptive** description that tells
   the next person *when to use this tag* and *when not to*.
5. **Commit both together.** The `tags.md` change and the first page using the tag land
   in the same commit — a reviewer sees "why this tag exists" alongside "where it's used."

## Anti-patterns — what NOT to do

- **Don't reintroduce kind-ish tags.** `doc`, `spec`, `notes`, `overview`, `source`,
  `sop`, `task`, `subject`, `person`, `ticket`, `concept`, `planning`, `meta` — these
  are `type:` values now, not tags. See [[types]].
- **Don't create synonyms.** `bug` when we have `work-item.ticket`. `plan` when we have
  `document.spec`. Adds noise, splits search results, defeats the registry.
- **Don't use tags as folders.** Deep tag hierarchies (`billing/invoices/eu`) don't
  belong here — the brain is flat + wikilinks, not a taxonomy tree.
- **Don't add a tag for something with one instance.** If only one page needs it, it's a
  section header or a wikilink, not a tag. Tags exist to *group* pages.
- **Don't tag with an entity name — except the partner tags.** A merchant, a person or a
  prospect is a page you link to, not a tag. **Exception:** `northwind` and
  `contoso` are tags, because work *for* a partner has to be grouped by partner
  (Customer Success reads per partner; a goal may count partner-specific work) and a body link
  can't be grouped on. Link the partner page as well when you mention it. `partner` stays the
  topical tag for content about partners in general.
- **Don't skip the description.** A row with only a tag name + owner is useless.
