# Types

Closed registry of every `type:` value used in the brain. Exactly one `type:` per page,
drawn from this list. Skills hard-reject unknown values on write.

The pillars — Work Items, Documents, Subjects — the sales model, and the flavors of each.

## At a glance

| Family         | Type                | What it is                                 | Lives in          | Bookmark                  |
| -------------- | ------------------- | ------------------------------------------ | ----------------- | ------------------------- |
| **Work items** | `work-item.area`    | a part of the company — never finished     | `work/`           | *Areas*                   |
|                | `work-item.feature` | a plan with an end, made of tasks          | `work/`           | *Work → Features*         |
|                | `work-item.task`    | planned work inside a feature, ½–5 days    | `work/`           | *Work → Tasks by feature* |
|                | `work-item.ticket`  | the flow — everything not in a feature     | `work/`           | *Work → Tickets (flow)*   |
| **Documents**  | `document.hub`      | a page that gathers other pages on a topic | `documents/`      | *Documents → Hubs*        |
|                | `document.spec`     | what a thing is and how it works           | `documents/`      | *Documents → Specs*       |
|                | `document.sop`      | how we do a recurring task                 | `documents/`      | *Documents → SOPs*        |
|                | `document.notes`    | a meeting or a dated record                | `documents/`      | *Documents → Notes*       |
| **Subjects**   | `subject.person`    | a teammate                                 | `subjects/`       | *People*                  |
|                | `subject.partner`   | a partner                                  | `subjects/`       | *Partners*                |
|                | `subject.merchant`  | an opt-in active merchant                  | `subjects/`       | *Partners*                |
| **Sales**      | `sales.account`     | a company we sell to                       | `sales/accounts/` | *Sales → Pipeline*        |
|                | `sales.contact`     | a person at an account                     | `sales/contacts/` | *Sales → Today, Contacts* |

Sales knowledge — the ICP, the sequence, sales meetings — is documents tagged `sales`, linked from
[[sales]]. The details of every type are below.

## Work Item

Lives in `work/`. This is the **work pillar** — all of it, containers included.

The work-item flavors divide twice. First: **containers vs items.** A Feature and an Area
hold work; a Task and a Ticket *are* work. Second, and this is the one that matters:

> **Can it be finished?**
>
> Yes → it has `status` and reaches `done`. No → it has `owner:` and never carries `status`.

That question is the whole model. One type used for both answers would force its `status` to
lie, so `work-item.feature` has **one** meaning — a container that ends — and `work-item.area`
takes the "no" answer, with a name of its own rather than being a feature with a missing field.

| `type:` | What it answers | Validation notes |
|---------|-----------------|------------------|
| `work-item.ticket` | *What else needs doing?* — **the flow: everything not in a feature.** Something from outside (a partner or merchant asked), a bug we found, something we noticed, ops and admin, a sales call, a one-off review. | Must have `status`, `priority`, `assignee` (who is handling it). **Worked directly**, whatever its size; may carry `branch:` and `pr:`; **never `feature:`** (C16) — in a feature, it is a Task. Grows into planned work → a Task inside a feature carrying `ticket: "[[<this-ticket>]]"`, and the ticket closes when it lands. Auto-joins [[tickets]] by `type`. |
| `work-item.task` | *What are we building, step by step?* — **planned work, always inside a feature.** One person's work, **half a day to five days**, with a finish someone else can verify. | Must have `status`, `priority`, `assignee` and **`feature:`** (C15) — no feature means it is a Ticket. Below half a day it is a checklist item inside another task; over five days, split it. **If the finish is the sum of other people's work it is not a task** — that is a container, or a `document.spec` when the page is design. |
| `work-item.feature` | *What are we building?* — a **container that ends**, and a thing exists at the end you can point at. Planned work, made of Tasks. Teams that plan in periods may give it `cycle`, `appetite`, `starts`, `ends` — [[planning]]. | `status` + `assignee` + **`area:`** (no `priority`) (the one Area it belongs to — never `feature:`) + a `**Done when:**` line; it may hold a single task. A goal is an *outcome* and a Feature is a *thing you build*, so they do not map one to one. Gate before creating one: the `work-item` skill. |
| `work-item.area` | *What part of the company is this?* — a **container that never ends.** The areas — listed in `.claude/rules/work.md` — are where work arrives forever. | **Never `status:` and never `priority:`** — it cannot be finished, so both fields would lie. Must have `owner:` (`[[Full Name]]`) — who keeps the area healthy, not who finishes it. Top-level. Same `## Tasks` block as a feature. |

**The lifecycle fields.** Anything that can be finished carries `status` (`todo | doing | blocked |
done | abandoned` — five values, closed). Tasks and Tickets also carry `priority` (`1 | 2 | 3`,
1 = highest, 2 = the default). Features carry no priority; Areas carry neither. `abandoned` is the second
*terminal* status alongside `done`: we decided not to do it, and the record stays. Full rules and
the abandoned-vs-blocked-vs-delete cut: [[work-item-rules]] R6 / R7.

**Areas are deliberately few and stable**, covering the whole company — the table is in
`.claude/rules/work.md`. Features come and go; areas don't. **Every open Task and Ticket resolves to one
Area** — every Task and Ticket carries `area:`; every Task also carries `feature:`, and a Ticket never does. Closing writes `closed: YYYY-MM-DD`. Full rules: [[work-item-rules]] R1, R3, R8.

## Document

Lives in `documents/`. Descriptive, **never lifecycle-tracked** — no `status:` on any document,
including hubs. Never carries `area:`/`feature:`, and is never their *target* either: work relates to
documents by wikilink. Joins hubs through content tags and body wikilinks.

There is deliberately no separate "explainer" flavor. Splitting *should be* (spec) from *is*
(explainer) is time-directional: every spec that ships silently becomes wrong about its own type,
and one topic needs two pages or one page that lies. One flavor covers the whole arc: a
`document.spec` proposes before the thing exists and describes after it lands.

| `type:` | What it answers | Validation notes |
|---------|-----------------|------------------|
| `document.notes` | *What happened on date X?* — dated capture (call, meeting, decision). Also: verbatim external material (ingested Slack thread, Notion page). | Dated title convention (`YYYY-MM-DD-<slug>`) for meeting-style; verbatim sources carry a `> [!note] Verbatim source — do not edit.` callout at top. |
| `document.spec` | *What is this thing, and what should it do?* — the canonical page for a system, concept, contract or proposal. Descriptive **and** prescriptive. Default flavor. | Living page — it proposes before the thing exists and describes once it ships, without changing type. Not dated (that's `notes`). |
| `document.sop` | *How do we do this recurring task?* — procedure. | Step-by-step; edited over time. |
| `document.hub` | *What's in this area / from this angle?* — **a view page.** An intro plus Bases blocks that gather other pages by content tag or wikilink. | Holds no work and has no `owner:` — a permanent area of *work* is a `work-item.area`, not a hub. **Never a placement target:** a Work Item's `area:`/`feature:` always points at an area or a feature, never a hub. A hub that wants to show work gathers it with `file.hasLink(this.file)` — the way a roadmap hub lists its features. |

**Having a Google Doc is a property, not a flavor.** A page whose artifact lives in a Doc
(`external_doc:` + `external_doc_mode:`) keeps its normal `type:` — a spec with a Doc is still
a `document.spec`. There is no `document.external`, and adding one would split the same topic
across two types the way `document.explainer` did. The rule itself:
the `brain-publish` skill. People find every such page in one place — the *Docs to read* view
(`documents/docs-to-read.base`): title, **In review** (`comment`) or **Final** (`locked`), the Doc.

### Notes → Spec promotion

A Notes hardens into a Spec by creating a **new file**, never by renaming. The Notes stays as the
dated receipt; the Spec is the living version.

```
documents/2026-01-15-northwind-kickoff.md   (document.notes — fixed, dated)
        ↓ distilled into
documents/onboarding.md                     (document.spec — evolves)
```

The Spec's first line says *"Distilled from `[[2026-01-15-northwind-kickoff]]`."* — no schema
field needed.

## Subject

Lives in `subjects/`. An opinion-holder / entity we track. Never carries `area:`/`feature:` or
content tags (subjects are pointed *at* by other pages via body wikilinks).

| `type:` | What it answers | Validation notes |
|---------|-----------------|------------------|
| `subject.person` | A teammate. | Filename is `Full Name.md` (Title Case). Must have `github_email`. **Only `subject.person` pages can be task assignees.** |
| `subject.partner` | A partner entity (e.g. `[[northwind]]`). | Filename kebab-case. |
| `subject.merchant` | An opt-in active merchant. | Filename kebab-case. |

## Sales

Lives in `sales/accounts/` and `sales/contacts/` — the sales **records**, the only pages with a
sales lifecycle. Every page in `sales/` is one of these two; no `sales.*` page lives anywhere else.
Never carries `area:`/`feature:`/`status:`/`tags:`; the work is Tickets in [[sales-marketing]].
Sales **knowledge** — sequences, the ICP and playbook, sales meetings — is ordinary documents tagged
`sales` ([[tags]]). The closed lists and the two logs are in [[sales-rules]].

| `type:` | What it answers | Validation notes |
|---------|-----------------|------------------|
| `sales.account` | A company we sell to — stage, owner, account plan, timeline. | `sales/accounts/`, filename kebab-case. `stage:` from the closed list. A won account moves to `subjects/` as a `subject.partner`. |
| `sales.contact` | A person at an account — contact data, sequence state, log. | `sales/contacts/`, filename kebab-case of the name. `account:` must link a `sales.account`. `state:`, `rank:`, `persona:` from the closed lists. Business contact data only. |

## How `type:` interacts with the other mechanisms

| Mechanism | Answers | Cardinality |
|-----------|---------|-------------|
| `type:` | *What kind of thing is this?* | Exactly one (this file) |
| content tags (`tags:`) | *What topics is it about?* | 0..N — topical-only, drawn from `tags.md` |
| `area:` | *Which part of the company does this belong to?* | Exactly 1 on open Tasks/Tickets and on every Feature (closed history may have none); never on an Area |
| `feature:` | *Which plan is this part of?* | Exactly 1 on an open Task (C15), never on a Ticket (C16) — a `work-item.feature` whose `area:` matches |
| body wikilinks | *References, provenance, "see also"* | Unlimited, free-form |

See [[work-item-rules]] for the full authoring rules and [[tags|tags.md]] for the
topical tag registry.
