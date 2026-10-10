# Company Brain

**A pattern for running a small company with an AI agent as the operator of its knowledge.** The
brain is a git repo of Markdown pages that the agent (here, Claude Code) reads, writes, checks and
keeps tidy. People talk to the agent, browse the pages in Obsidian, and read finished documents in
a tool made for reading. It replaces the usual spread of wiki + task tracker + CRM + meeting notes
with one structure the agent can operate end to end.

**Inspired by Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
idea** — an LLM that maintains a knowledge base through *ingest*, *query* and *lint*. This brain takes
that idea into a running company: the same three operations (here `brain-ingest`, `brain-query`,
`brain-sleep`), plus a work board, a sales pipeline, a checker that enforces the rules, and a
reading layer for people.

**Stack:** Markdown + git · [Obsidian](https://obsidian.md) to browse · [Claude Code](https://claude.com/claude-code)
as the operator · Python 3 for the checker · optionally Google Docs and Drive as the reading layer
and file store.

```bash
git clone <your copy of this template> brain && cd brain
python3 scripts/check-brain.py      # every check at 0 (B1 counts forward links, by design)
claude                              # then try: "what's on the board?" or "create a ticket for Jane"
```

Built by [Svetislav Gajic](https://github.com/svetagajic), who runs a small startup on it every
day. This is that brain with the company taken out.

This repo is a **template**: the structure, the rules, the agent's procedures (skills), the scripts
that verify it all, and a few fictional example pages (a company called *Acme*, people *Jane Doe*
and *John Smith*, partners *Northwind* and *Contoso*, prospects *Globex* and *Initech*). Replace the
examples with your own; keep the ideas.

## The ideas, in one screen

1. **The brain is the agent's memory, not a document for people.** It is written to be precise,
   linked and machine-checkable. That makes it hard for people to read — which is fine, because
   people mostly don't read it; they ask the agent.
2. **State, not history.** A page says how things are *now*. Why something changed lives in the
   commit message. Old versions live in git.
3. **Link, never copy.** Every fact has one home. Everything else points at it.
4. **Core, modules, toolkit.** What we know (core) is separate from records that move through a
   lifecycle (modules) and from what the agent can do (toolkit). Modules follow one contract, so a
   new one can be added without touching the rest — see [`system/modules.md`](system/modules.md).
5. **Rules are short; scripts enforce them.** Each rule is written once. Anything checkable is
   checked by `scripts/check-brain.py` on every change. A rule only a prompt states will drift.
6. **The agent owns procedure, people own decisions.** Skills hold the step-by-step; changing the
   system itself (rules, skills, scripts, views) needs a human yes.
7. **Bring your own planning method.** The board needs only planned work (features made of tasks)
   and flow (tickets). Sprints, cycles, quarters or none: periods are optional fields — see
   [`documents/planning.md`](documents/planning.md).
8. **Judge it by use.** Adoption, not structure, is what makes it work. Measure it, and delete what
   nobody uses.

## Two readers, two layers

The single most useful lesson from running this: **pages written for the agent are not readable for
people in most cases.** They are dense, full of fields and links, and organised for lookup, not for
reading. So a team needs two layers:

| | The brain | The reading layer |
|---|---|---|
| Written for | the agent | people |
| Holds | everything, as current state | documents people read and comment on: strategy, plans, specs for a partner, proposals |
| Edited by | the agent, all the time | people, and rarely by the agent |
| Example tool | Markdown in git, viewed in Obsidian | **Google Docs** at Acme — could equally be Notion, Confluence, a published site |

**The trade-off:** an agent edits Markdown easily but a document tool poorly — at Acme the agent
can create a Google Doc but not rewrite one afterwards. So when a document moves to the reading
layer, **the reading layer becomes its source of truth**, and the brain keeps only a short explainer:
what it is, why it exists, and the decisions and numbers the agent needs to answer questions without
opening it. **Never two edited copies.** Where the document falls behind the brain, the brain page
carries a *Divergence* note saying what the document needs. The procedure is the `brain-publish`
skill — swap its Google-specific steps for your own tool.

## Where the truth lives

| Truth lives in | For | The brain holds |
|---|---|---|
| **the brain** | knowledge, decisions, work status, records | the page itself |
| **the reading layer** | documents written for people | an explainer + a link (`external_doc:`) |
| **the file store** | recordings, transcripts, data files, what was sent to a partner | a link per area, partner or account (`drive:`) |
| **the code repo** | code and design plans | a living page linking the plan |
| **live systems** | live numbers | nothing — the agent looks them up |

At Acme the file store is a Google Shared Drive organised like the brain's areas: one folder per
area, one per partner, one per prospect, plus an Archive. Use whatever you have; keep the mirror.

## The shape

| Layer | What | Where |
|---|---|---|
| **Core** | knowledge: specs, procedures (SOPs), meeting notes, hubs · people and partners · files | `documents/` · `subjects/` · `assets/` |
| **Modules** | records with a lifecycle — two examples ship: **Work** (areas, features, tasks, tickets; `status`) and **Sales** (accounts, contacts; `stage`) | `work/` · `sales/` |
| **Toolkit** | production access and technical skills — add your own | not shipped |
| **Machinery** | rules, skills, hooks · the checker and reports · registries, why pages, templates | `.claude/` · `scripts/` · `system/` |

**Modules depend in one direction.** The record that acts on another points at it (a ticket names
the account it serves); the target shows its referrers through a view and never links back; a check
guards both ends. Work and Sales are examples — add hiring, support, vendors, whatever your team has
figured out how to run. The model and a recipe: [`system/modules.md`](system/modules.md).

## How people use it

| Surface | For |
|---|---|
| **The agent** (Claude Code) | doing anything — "create a task for John", "file my meetings", "what do we know about billing?", "Maria replied" |
| **Obsidian** | seeing — bookmarks open live views: the board, the pipeline, people, *Docs to read* |
| **The reading layer** | reading and commenting on documents written for people |
| **git** | nobody touches it — Obsidian Git and the agent sync everything |

**After every meeting, the organiser says "file my meetings":** the raw notes, transcript and
recording move into the right folder in the file store, and the agent writes one summary page —
decisions, who does what — and turns action items into tasks. Raw in the file store, the note in the
brain.

## What the agent reads, and when

1. **Session start** — `CLAUDE.md` (the core rules), the person's private `CLAUDE.local.md`, and
   every skill's one-line description.
2. **Start hook** — `scripts/brain-due.sh` offers the tidy-up (`brain-sleep`) when it is overdue.
3. **Touching a module's folder** — that module's rules load on their own (`.claude/rules/work.md`,
   `.claude/rules/sales.md`).
4. **A matching request** — the skill's full procedure loads.
5. **Turn end** — the Stop hook runs the checker (and warns if something broke), fills missing
   `closed:` dates from git, and commits and pushes what's left.

## What's in the box

```
CLAUDE.md                 core rules, loaded every session
README.md                 this page
.claude/rules/            module rules, loaded only inside their folder
.claude/skills/           the procedures: brain-* (core), work-*, sales-*
.claude/settings.json     the start and stop hooks
scripts/                  check-brain.py (the checker), catalog, reconcile, report, rename, hooks
system/                   modules.md, why pages, types and tags registries, templates, history/
documents/ subjects/      fictional example content + document views
work/ sales/              fictional example records + module views
.obsidian/                bookmarks and templates config
```

**Skills shipped:** `brain-doc`, `brain-hub`, `brain-subject`, `brain-ingest`, `brain-meeting`,
`brain-query`, `brain-publish`, `brain-sleep`, `work-item`, `work-review`, `sales-touchpoint`.

**The checker** (`python3 scripts/check-brain.py`) verifies the work items (C…), pages and links
(B…), sales records (SA…), skills (S…) and the root folder (RT1). Its header lists every check.

## Start using it

1. **Copy the template** into a new repo of your own (use it as a template, don't fork a real brain —
   git history keeps everything ever written).
2. **Open it in Obsidian** (*Open folder as vault*) and install the community plugin **Git** with
   auto pull and auto backup on, so people's edits sync on their own.
3. **Run Claude Code inside the folder** (`claude`). The hooks in `.claude/settings.json` start
   working; skills load by description.
   > **Heads-up — it saves itself.** At the end of every Claude session the Stop hook runs the
   > checker, then **commits and pushes** whatever changed (`scripts/autosave.sh`). That is the
   > point for a team brain, but it includes test runs and half-finished edits. To turn it off,
   > delete the `Stop` entry in `.claude/settings.json`, or remove the `autosave.sh` line from
   > `scripts/session-end.sh` to keep the checker without the push.
4. **Make it yours:** edit the areas in `.claude/rules/work.md`, the tags in `system/tags.md`, the
   reading-layer and file-store steps in `brain-publish` and `brain-meeting`, then replace the
   example pages. Keep `python3 scripts/check-brain.py` at zero as you go.
5. **Add modules only for habits you already have** — follow the recipe in `system/modules.md`.

Requirements: git, Python 3, Obsidian, Claude Code. Optional: Ruby or PyYAML, so the checker can
validate YAML (macOS ships Ruby).

**Without Google Workspace:** two skills use the Google Drive connector — `brain-publish` (the
reading layer) and `brain-meeting` (moving recordings and transcripts). Everything else works
without it. Either rewrite their tool steps for what you use (Notion, Confluence, SharePoint), or
delete the two skills and keep meeting notes and documents in the brain only.

## Credits

The idea of an LLM-maintained wiki: Andrej Karpathy,
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

## License

MIT — see [LICENSE](LICENSE).
