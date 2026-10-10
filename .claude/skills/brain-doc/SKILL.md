---
name: brain-doc
description: Use for "create a document", "add a doc", "new spec / SOP / note about X", "write up X", "file this as a doc", "capture this brainstorm", "save this conversation as a doc". Writes documents/<slug>.md with the right type, tags and frontmatter, links it from a hub, and syncs the brain.
---

# brain-doc

Create one page in `documents/`. A meeting is `brain-meeting`; outside material (an article, a
partner request, a thread) is `brain-ingest`; a person or partner is `brain-subject`; a page that
gathers pages is `brain-hub`; work is `work-item`.

**The rules are CLAUDE.md** (types: [[types]], tags: [[tags]]) — read them if not in context. This
skill is only the procedure.

## Pick the flavor

| The page answers | `type:` |
|---|---|
| How does this thing work, or what did we decide about it? | `document.spec` — the default |
| How do we do this recurring task? | `document.sop` |
| What happened on a date? (a dated record, a brainstorm) | `document.notes` |
| What pages are about X? | a hub — use `brain-hub` |

"Concept", "explainer" and "proposal" are all `document.spec`. Notes are frozen once written; when
a brainstorm settles, write a new spec that starts *"Distilled from [[<notes-slug>]]."* and leave
the notes as the record.

## Create a document

1. Ask for the title and content if not given. Pick a short kebab-case slug; every slug word must
   appear in the title. Dated notes use `YYYY-MM-DD-<topic>`.
2. Look first: `python3 scripts/catalog.py <words>`. If a page already covers it, update that page
   instead. If `documents/<slug>.md` exists, ask before overwriting.
3. Pick tags from [[tags]] only — topical, reuse before invent. A new tag needs the user's approval
   (the registry is a system file); without it, use the closest existing tag.
4. Find the hub it belongs to: `python3 scripts/catalog.py --type hub` (or
   `documents/hubs.base`). No hub fits → offer `brain-hub`, or link it from the nearest related doc.
5. Resolve `created_by`: `git config user.email` → the `subject.person` page in `subjects/` whose
   `github_email` or `email` matches → `"[[Full Name]]"`. No match → ask.
6. Write `documents/<slug>.md`:

   ```markdown
   ---
   title: "Release process"
   type: document.sop
   tags: [platform]
   created: 2026-01-20
   created_by: "[[John Smith]]"
   ---
   # Release process

   Body. Link freely with [[<page>]].

   *Part of [[<hub>]].*
   ```

   `title` matches the `# H1`. Unfinished → put `> [!warning] Stub` right under the H1.
7. Tell the user which hub it now shows in. It appears in `documents/all-documents.base` and the
   catalog by itself.

## Check and save

`git pull --rebase --autostash` before. After: `python3 scripts/check-brain.py` (must stay 0), then
`git add -A && git commit -m "doc: add <slug>" && git push`.

## Never

- A `type:` or tag outside [[types]] and [[tags]], or a kind word (`spec`, `notes`, `doc`) as a tag.
- `status:`, `area:` or `feature:` on a document.
- A sub-folder in `documents/`.
- A spec or SOP linked from nowhere.
- Renaming notes into a spec — write a new page.
- A chat transcript — capture how things are now, not the conversation.
