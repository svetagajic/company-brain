# Modules — how the parts of the brain fit together

The brain has three layers. **Core** is what the company knows: documents, people and partners,
files. **Modules** are kinds of records that change over time. **Toolkit** is what Claude can do
beyond the brain (production access, dev skills) — optional, and not part of this template.

This page is the abstract model. **Work** (the board) and **Sales** (the pipeline) ship as two
examples; they are not special. A module is whatever recurring thing your team needs to track —
hiring, support cases, vendors, experiments, content — once someone has figured out how it moves.

## What a module is

A module is a **kind of record with a lifecycle**: each record moves through a closed list of
states, and people need to see where every record is.

| Test | Module | Core |
|---|---|---|
| Does each record have a state that moves (todo → done, new → won)? | yes | no |
| Do people need a view of "where is everything"? | yes | rarely |
| Is it finished one day? | each record, yes | a document is updated, not finished |

A spec, a meeting note or a person page is **core**: it has no lifecycle. A task or a sales account
is a **module record**.

## The contract — every module has the same eight parts

| Part | Work (example) | Sales (example) | Your module |
|---|---|---|---|
| **1. One folder** | `work/` | `sales/` (+ `accounts/`, `contacts/`) | `<module>/` |
| **2. Its types** | `work-item.area · feature · task · ticket` | `sales.account · contact` | `<module>.<thing>` in [[types]] |
| **3. One lifecycle field, a closed list** | `status`: todo · doing · blocked · done · abandoned | `stage` (accounts), `state` (contacts) | e.g. `stage` |
| **4. A rules file, loaded only there** | `.claude/rules/work.md` (`paths: work/**`) | `.claude/rules/sales.md` (`paths: sales/**`) | `.claude/rules/<module>.md` |
| **5. A "why" page** | [[work-item-rules]] | [[sales-rules]] | `system/<module>-rules.md` |
| **6. Skills with its prefix** | `work-item`, `work-review` | `sales-touchpoint` | `<module>-…` |
| **7. Views and bookmarks** | the board views in `work/*.base` | pipeline, today, contacts in `sales/*.base` | `<module>/*.base` + a bookmark group |
| **8. A checker section** | `C…` in `scripts/check-brain.py` | `SA…` | its own prefix |

Each part has one job: the folder and types make records **findable**, the lifecycle makes them
**trackable**, the rules file makes Claude **write them correctly**, the why page keeps the reasons,
the skills hold the **procedure**, the views let people **see** it, and the checker makes sure all of
it stays true.

## How modules depend on each other

Modules connect, but only in one direction, and always the same way.

```
          ┌─────────── Core ───────────┐
          │ documents · subjects · assets
          └──────────────▲─────────────┘
                         │ any module may point at the core
       ┌─────────────────┼──────────────────┐
     Sales  ◄────────── Work            your module
  (accounts)   account:   (tasks, tickets)
```

**1. Dependencies point one way, and you declare the direction.** The record that *acts on*
another points at it: a ticket serves an account, so Work points at Sales. Never the reverse —
otherwise two records hold the same link and drift apart. Write the direction into
[[CLAUDE]] (*The shape*), e.g. *Core ← Sales ← Work*.

**2. A reference is a frontmatter field named after what it points at.** `account:` on a work item
points at a `sales.account`. A hiring module would add `candidate:` pointing at a
`hiring.candidate`. One link or a list. Links in the page body are see-also and never count as a
dependency.

**3. The target shows its referrers through a view, never by storing links back.** An account page
has a *Work* view listing every work item that names it; the account itself stores nothing. One
place to edit, always current.

**4. A check guards both ends.**
- The referring side: the field may only point at the right type (here C17: `account:` must link a
  `sales.account`).
- The target side: the target never carries the other module's fields and never links back in its
  frontmatter (here SA4: a sales page carries no `status`, `area:` or work links).

**5. The core may point at module records too.** A meeting note (a document) carries `account:` so
it lands on the account's page. The core never needs a module, but it may reference one.

## Adding a module — the recipe

Do this once the team has actually figured out how the thing moves — a module is a description of
a working habit, not a plan for one.

1. **Name the record and its lifecycle.** What is one record? What closed list of states does it
   move through? Which states are terminal (they get `closed:`)?
2. **Decide the dependencies.** Which existing records does it act on (it points at them)? Which act
   on it (they point at it)? Keep the arrows one-way.
3. **Create the parts:** the folder; the types in [[types]]; `.claude/rules/<module>.md` with
   `paths: <module>/**`; `system/<module>-rules.md`; the views and a bookmark group.
4. **Add the references:** the frontmatter field on the referring side, the back-view on the target
   page, and two checks — the field points at the right type, the target points at nothing.
5. **Add a skill** for the daily procedure (log, move, review) — or start without one and add it
   when the same steps keep repeating.
6. **Register it** in [[CLAUDE]] (*The shape*) and the [[README]], with a dated note in
   `system/history/`. It is a system change: approval first.

## A third module, sketched — Hiring

| Part | Hiring |
|---|---|
| Folder, types | `hiring/` · `hiring.role`, `hiring.candidate` |
| Lifecycle | `stage`: applied · screen · interview · offer · hired │ rejected · withdrawn |
| Dependencies | Work → Hiring (an interview task carries `candidate:`); a meeting note may carry `candidate:`; a candidate points at nothing |
| Back-view | each candidate page lists its interviews (work) and meeting notes |
| Checks | `HI1` closed lists · `HI2` `candidate:` links only a `hiring.candidate` · `HI3` a candidate carries no work fields |
| Rules, why, skill | `.claude/rules/hiring.md` · `system/hiring-rules.md` · `hiring-log` |
| Views | pipeline by stage, open roles, this week's interviews |

Nothing in the core changes when a module is added. That is the point of the contract.
