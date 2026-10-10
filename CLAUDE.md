# Brain — the core rules

Acme's LLM-maintained knowledge base — an Obsidian vault and its own git repo, optionally cloned
into the code repo's `brain/`. You own it: you read the code repo and write here.

**This page holds what is true for every page.** Each module's rules load when you work in it.

| Looking for | Go to |
|---|---|
| Work rules — status, areas, features, tickets | `.claude/rules/work.md` (loads under `work/`) · why: [[work-item-rules]] |
| Sales rules — stages, states, the two logs | `.claude/rules/sales.md` (loads under `sales/`) · why: [[sales-rules]] |
| The `type:` flavors · the tag registry | [[types]] · [[tags]] |
| The brain explained for people | [[README]] |
| How to do a thing | the skill that owns it — browse `.claude/skills/` |

## The shape — core, modules, toolkit

```
CORE      what we know              documents/ · subjects/ · assets/
MODULES   records with a lifecycle  Work  work/    status   the board
                                    Sales sales/   stage    the pipeline
TOOLKIT   what Claude can do        your own MCP servers and dev- skills (optional, not shipped)
```

**Layering: Core ← Sales ← Work.** Modules may link the core. Work items and documents may point at
a sales account (`account:` — a sales meeting note shows on its account); a sales page points at
nothing — no `status`, `area:`, `feature:` or work links on it.

**The module contract** — every module has: one folder · its `type:` family · one lifecycle field
· a rules file `.claude/rules/<module>.md` · a "why" page in `system/` · skills with its prefix ·
its bookmarks and views · a checker section. A new module adds one of each.

## What lives where — the source of truth

> **This brain is *state*, not *diff*.** It holds how things are *now* and what they mean; outside
> systems hold artifacts and raw data. **Link, never copy.**

| Truth lives in | for | the brain holds |
|---|---|---|
| the brain | knowledge, decisions, work status, sales records | the page |
| the code repo | code; design plans | a living page linking the plan |
| the commit message | why a change happened | nothing |
| the reading layer (Google Docs here) | a document written **for people** | an explainer + `external_doc:` |
| the file store (a Drive mirroring the areas) · email · LinkedIn | meetings, threads, profiles, a company's files | `drive:` links; a meeting note |
| production data and logs | live numbers | never copied in |

**Two readers, two layers.** Brain pages are written for Claude and are hard for people to read.
A page people read and comment on — strategy, OKRs, a proposal, anything for a partner — goes to the
**reading layer** (here Google Docs) with `brain-publish`: that document becomes the truth, because
Claude can create it but barely edit it; the brain page keeps an explainer **plus the decisions and
facts Claude needs**, with `external_doc:` + `external_doc_mode:`. Specs, SOPs and notes stay
brain-only. **Never two edited copies.**

## Where things go

| Ask | Answer |
|---|---|
| Is it loaded without being told where it is? | **root** — `CLAUDE.md`, `README.md` (RT1 lists the rest) |
| Does it describe **the brain itself**? | **`system/`** — freeform, no mandatory frontmatter |
| Does it describe **the company** — product, code, partner, customer? | **`documents/`** |
| Is it work someone owns? | **`work/`** |
| Is it a person or entity whose opinions we track? | **`subjects/`** |
| Is it a sales **record** — an account or a contact? | **`sales/`** — sales *knowledge* is `documents/`, tag `sales` |

**No sub-folders in the pillars** — links resolve by filename. Exceptions, each a class of file that
grows per event and still resolves: `assets/presentations/` and `sales/accounts/`, `sales/contacts/`
(SA3 keeps filenames unique).

**Personal, never pushed:** `CLAUDE.local.md` (gitignored) and skills in `~/.claude/skills/my-*`.

## Changing the system — only with explicit approval

**Content** — `documents/`, `work/`, `subjects/`, `sales/`, `assets/` — Claude writes freely under
these rules. **System** — the files that decide how the brain works:

```
CLAUDE.md · README.md · .claude/rules/ · .claude/skills/ · .claude/settings.json
system/ (except history/) · scripts/ · .gitignore · .obsidian/
the views: every *.base file, and the base blocks inside area, feature, hub, person and account pages
what an area covers: the "What lives here" callout on each area page
```

- **Never change a system file without explicit approval in chat for that change** — propose what,
  why and every file touched; wait for a yes. Sleep and review passes **report** system drift,
  never fix it.
- **Done only when every layer carries it, in one commit:** the rule (stated once, here or in the
  module's rules), every skill acting on it, the template, the checker if checkable, and a
  `system/history/` note naming the approver.
- **No counts in rule files** — the registries and the checker say what exists.

## Types, naming, frontmatter

**`type:`** — the closed list is [[types]]; the checker reads it, and nothing else is legal. Each
module's other closed lists are in its rules.

Filenames are kebab-case slugs (people: `Full Name.md`); `title:` is **unique across the vault**;
fix drift by retitling, never by lengthening the slug. Documents carry `title`, `type`, `tags`,
`created`, `created_by`; subjects `type` and, for people, `github_email` / `email`. `created*`,
`branch`, `pr` are **set by Claude**.

## Conventions

- **Wikilinks** for every internal reference; link liberally — a missing page marks one to write.
- **Tags are topical and flat**, registered in [[tags]]; reuse before invent. Kind words are `type:`.
- **One topic per page.** A third or fourth `## H2`? Ask whether each deserves its own page.
- **A `notes` needs no inbound link**; a `spec` / `sop` / `hub` must be linked from somewhere.
- **Stubs** carry a `> [!warning] Stub` callout under the `# H1`.
- **Brain operations are dated notes** in `system/history/YYYY-MM-DD-<slug>.md`, one per
  substantive operation. Routine churn is not written down: the commit message is the record.

## Ingest and query

- **Ingest** (`brain-ingest`) — outside material coming in. Keep the original or a link; update at
  least one page; write a new note only for an event or word-for-word material. An ingest nobody
  wires into existing pages is a file, not knowledge.
- **Every meeting is filed** — raw on Drive, the note in the brain. The organiser says *file my
  meetings*: the notes, transcript and video move to the right `Meetings/` folder, and Claude
  summarises the transcript into one `document.notes` page — decisions, tasks, links (`brain-meeting`).
- **Query** (`brain-query`) — answer from the brain only unless asked for live code or data; cite
  every page; say how current it is and when the brain does not know.
- **Before answering or designing, look at what exists:** `python3 scripts/catalog.py [words]`.

## Sync

A shared repo worked like a team wiki: everyone commits to `main`, no PR. Humans via Obsidian Git,
you via the CLI.

```bash
git pull --rebase --autostash          # BEFORE touching the brain
git add -A && git commit -m "<op>: <summary>" && git push   # AFTER
```

Commit small and often. **Never leave brain edits uncommitted at the end of a turn** (the Stop
hook autosaves as a backstop). A conflict: resolve in place, keep both intents, push.

## Skills — the families

```
brain-    the core — documents, hubs, subjects, ingest, meeting, query, publish, sleep
work-     the Work module — work-item, work-review
sales-    the Sales module — sales-touchpoint
design-   a crafted artifact for an audience (add your own)   TOOLKIT
dev-      everything technical (add your own)                 TOOLKIT
```

- **Skills own procedure; scripts own verification.** Writing a file directly instead of through
  its skill bypasses the skill's checks.
- **The description is the matching surface**: short trigger phrases people actually say.
- A skill that **writes to production** starts its description with `Production — writes.` (plain — a
  leading `*` breaks the YAML).

## Rhythm and verification

- **Sleep — at most every 12 hours.** When the start-of-session hook says it is due, answer the
  first request, then offer `brain-sleep` once; never run it unasked.
- **At each planning review** (whenever your team looks back, e.g. the end of a quarter): the deep
  sleep (the whole brain) and the rules review — **delete first**: a skill nobody invoked since the
  last review, a rule nobody hit (judge by the commits); then propose what to change.
- **After any write:** `python3 scripts/check-brain.py` — every check must be 0 except the
  informational ones its header names.

## What this brain does *not* do

- **No hierarchical tags. No ADR genre** (decisions live in commits or the spec). **No status on
  documents. No vector RAG** — grep scales fine at a small team's size.
- **No company-admin knowledge.** Domains, seats, subscriptions, the card are work in [[company-ops]].
- **No private data on contacts.** A sales contact page holds business contact data only — work
  email, phone, LinkedIn, role; never an opinion about the person, never their private life.

## When in doubt

Start the page, pick the most plausible `type:`, link it to one hub, and push. `brain-sleep` will
surface a wrong flavor. **Do not let "which flavor is this" stop you writing it down.**
