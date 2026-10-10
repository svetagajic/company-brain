---
paths:
  - "sales/**"
---

# Sales module — the rules

The pipeline: the companies we sell to and the people there, as pages in `sales/`. These are the
enforceable rules; the reasoning is [[sales-rules]]. The procedure for a touch, a reply or what's due
is the `sales-touchpoint` skill; lists and outreach imports are `brain-ingest` § 7; a sales meeting is
`brain-meeting`. `check-brain.py` verifies — its header lists every check.

## The model

```
account (company) ─ stage ─►  new → in-contact → qualified → deal-open → won │ lost
  │                           side exits: bad-timing (+ revisit:) · no-response · not-a-fit
  │
  ├── contact (person) ─ state ─►  needs-data → ready → active → replied │ finished
  │       │                        side: backup (not enrolled) · bad-data · do-not-contact
  │       └── on a sequence:  start · step · next_step · next_date · last_touch
  │
  └── meeting (document.notes, tag sales, account:) ── listed on the account
```

## Pages and types

| Where | Type | One page per |
|---|---|---|
| `sales/accounts/` | `sales.account` | company we sell to |
| `sales/contacts/` | `sales.contact` | person at an account |
| `documents/`, tag `sales` | `document.sop` / `spec` / `hub` | a sequence ([[outbound-sequence]]), the ICP and playbook, the front page [[sales]] |
| `documents/`, tag `sales` + `account:` | `document.notes` | a sales meeting — `YYYY-MM-DD-<account>-<what>.md` |

- `sales/` holds only accounts and contacts; no `sales.*` page lives anywhere else.
- Filenames are kebab-case and **unique across the whole vault** — the sub-folders are allowed only
  because the checker guarantees `[[globex]]` means one page.
- **A sales page points at nothing.** Accounts and contacts never carry `status`, `priority`,
  `area:`, `feature:` or `tags:`, and never link a work item in their frontmatter. Work items and
  documents point at an account with `account:` — the one-way link ([[CLAUDE]], *The shape*).
- **An account page** has, in order: the summary fields, `## Account plan`, `## Contacts` (view),
  `## Timeline`, `## Meetings` (view), `## Work` (view: the work that names the account). Copy an
  existing account page for a new one.

## Where things go

| What | Goes |
|---|---|
| A touch with a person — email, LinkedIn, call, their reply | one line on the **contact's `## Log`** |
| A meeting, a stage change, a decision about the company | one line on the **account's `## Timeline`**; a meeting also gets a `document.notes` page, tag `sales`, `account:` |
| Work someone has to do — the week's outreach, a follow-up, a proposal | a **Ticket** in [[sales-marketing]], naming the accounts in `account:` |
| The account plan doc, the decks we sent (as PDF; the editable source stays wherever you build decks), proposals, research, meeting recordings | the **account's Drive folder** — linked, never copied |
| Email threads, LinkedIn profiles | Gmail, LinkedIn — linked from the page |

Once a meeting is booked, the conversation lives on the account; the contact's log points to it.

**The account's Drive folder:** Shared Drive → *Sales & Marketing* → *Accounts* → `<Account name>`,
created with the account's first material and linked from the page's `drive:`. Inside:
`Account Plan — <Name>` (from the account plan template), `Meetings/`, and what we
prepared or sent, titled `YYYY-MM-DD — <what>`. A won account's folder moves to *Customer Success*.
The account page keeps only the **working summary** of the plan — why them, the approach, a hook per
contact, the risks; the Drive doc is the full plan.

## The closed lists — nothing outside these is legal

**`stage`** — on an account

| Value | Means | Moves on when |
|---|---|---|
| `new` | on the list, nobody touched yet | the first touch to anyone there → `in-contact` |
| `in-contact` | a sequence is running | a positive reply → `qualified`; a meeting → `deal-open` |
| `qualified` | someone there said yes to talking | a meeting is booked → `deal-open` |
| `deal-open` | in a meeting cycle: demo, proposal, pilot | signed → `won`; ended → `lost` |
| `won` | signed | the page moves to `subjects/` as a `subject.partner`, history kept |
| `lost` | a deal that ended without signing | — (reason on the timeline) |
| `bad-timing` | "not now" | `revisit:` is reached → back to `in-contact` |
| `no-response` | every contact finished the sequence, no reply | 90 days later, a new angle (`revisit:`) |
| `not-a-fit` | they or we decided no | — (reason on the timeline) |

`won`, `lost` and `not-a-fit` are terminal and get `closed: YYYY-MM-DD`. `bad-timing` and
`no-response` always carry `revisit:`.

**`state`** — on a contact

| Value | Means |
|---|---|
| `needs-data` | can't start: `missing:` says what (surname, email, linkedin, phone, identity) |
| `ready` | has a `start:` date, nothing sent yet |
| `active` | in the sequence; `next_step` and `next_date` say what is due |
| `replied` | answered — the account's stage says how it went |
| `finished` | did every step, no reply |
| `backup` | a P3, not enrolled — used only when every P1 and P2 at the account finished without a reply |
| `bad-data` | bounced or left the company — find a replacement |
| `do-not-contact` | asked to be removed — never contacted again, no `next_date` |

**`rank`** `P1 · P2 · P3` — the P1 champion first, P2s any time after it (the daily email cap spaces
them), P3s are backups. **`persona`** `champion · champion-buyer · buyer · second-thread ·
door-opener · backup`. **`missing`** `surname · email · linkedin · phone · identity` — a step on a
missing channel waits; nothing reachable on any channel means `needs-data`.

The checker holds a copy of these lists (`SALES_LISTS`): change both in one commit.

## The two logs

```
contact  ## Log        - YYYY-MM-DD · channel · step · what — outcome / what they said
account  ## Timeline   - YYYY-MM-DD · what — detail
```

- **No touch without a log line, the same day.** The contact's log is the truth. Newest first.
- After every touch, the contact's `step`, `last_touch`, `next_step` and `next_date` change in the
  same edit; after a stage change, the account's `next_step` and `next_date`.

## Working a company

- **One company, one conversation.** A positive reply or a meeting from anyone stops the sequence
  for **every** contact at that company: each other `active` or `ready` contact keeps its `state`,
  loses its `next_date`, gets `next_step: "stopped — <Account> <stage>"` and a log line.
- **Business days** in the contact's time zone. A step that waits on data goes out the day the data
  arrives; the next step keeps its **planned** date.
- The sequence page owns its own steps, copy and reply table.
- **Never invent** a fact about a prospect, a client result, a number or a quote.
- **LinkedIn is sent by a person**, never automated.

## Personal data

Contact pages hold **business contact data only** — work email, work phone, LinkedIn, role. Never an
opinion about the person, never anything about their private life. Someone who asks to be removed:
`state: do-not-contact` and clear their contact fields the same day. A full erasure from git history
is a rewrite — ask [[Jane Doe]].
