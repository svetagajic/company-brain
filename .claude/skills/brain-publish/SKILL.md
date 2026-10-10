---
name: brain-publish
description: Use when a brain page needs to be read by people — "share this doc", "send this to Jane", "send this to the team", "publish this to Drive", "make a Google Doc of this", "lock this doc", "open this for comments", "link this page to its Google Doc", "pull the comments back", "what did they comment on X". Links an existing document, publishes a page as a new one, or harvests comments back.
---

# brain-publish

Moves a page people read into the reading layer (Google Docs in the example setup), links it, and
brings comments back. That document becomes the truth; the brain keeps a short explainer.

**The rules are CLAUDE.md** — read it if not in context. This skill is only the procedure.

**First question, always: is this page for people at all?** Strategy, OKRs, a proposal, anything
for a partner — yes. Specs, SOPs and notes stay brain-only; people ask Claude about them.

## Facts about the example tools

- The connector can **create** a Doc but cannot rewrite its content afterwards. Words must be
  right the first time. A rewrite is a new Doc at a new URL; the old one goes to Archive.
- **Tables do not survive** Markdown → Doc conversion. Turn every table into a list first.
- Wikilinks do not survive either.
- A file can be moved into the shared drive only by its **owner**. Moving a file already in the
  shared drive is refused — tell a person what to drag where.
- `share_file` only raises a role and shares per email; anything else is done by hand.

## The file store

A shared drive mirroring the areas. A document goes in its page's area.

| Folder | ID | Holds |
|---|---|---|
| `Strategy` | `<folder-id>` | strategy, OKRs, metrics |
| `Product and Engineering` | `<folder-id>` | specs and guides for people |
| `Customer Success` | `<folder-id>` | one folder per partner — `Northwind`, `Contoso` |
| `Sales & Marketing` | `<folder-id>` | `Accounts/` — one folder per prospect |
| `Company Ops` | `<folder-id>` | policies, handoffs |
| `Archive` | `<folder-id>` | superseded files |

- The root holds only these folders. Inside a company folder, only `Meetings/` and `Data/`.
- Dated files are `YYYY-MM-DD — <title>`. No "(draft)", no "Copy of", no .docx copies.
- Superseded → `Archive`. A prospect that signs moves to `Customer Success`.

## Link an existing document

1. `get_file_metadata` → confirm it resolves to a Google Doc; note its folder.
2. `read_file_content` (with comments) — read the Doc itself.
3. Choose the mode from `get_file_permissions`: everyone but the owner is `reader` → `locked`;
   otherwise `comment`.
4. Compare the Doc with the brain page. A contradiction → never overwrite either side. Quote both
   to the user and add a `> [!warning] Divergence` callout saying what the Doc needs. The user
   fixes the Doc by hand; then drop the callout.
5. Add the frontmatter:
   ```yaml
   external_doc: https://docs.google.com/document/d/<id>/edit
   external_doc_mode: comment        # comment | locked
   ```
6. Put this callout directly under the `# H1`:
   ```markdown
   > [!note] Source of truth is the Google Doc — read, update and comment there, not here.
   > https://docs.google.com/document/d/<id>/edit
   > This page: what it is, why it exists, and what it changes for day-to-day decisions.
   ```
7. Trim the body to an explainer — what it is, why it exists, what it changes — and keep the
   decisions and numbers Claude needs to answer questions. Example: [[how-billing-works]].

## Publish a page as a new document

1. Ask who reads it and what we want from them (read, comment by a date, decide). Never guess.
2. Strip the frontmatter and wikilinks (use plain words). Turn every table into a list.
3. Open with four lines: **For** · **What this is** · **What we need from you** · **From** (owner, date).
4. Rewrite for that reader. Say each fact once. Never cut a fact without asking.
5. Show the user the text and wait for a yes.
6. `create_file` — `title`, `parentId` (the area folder), `contentMimeType: text/markdown`,
   `textContent`.
7. `read_file_content` on the new Doc — confirm it landed and no `[[` leaked.
8. `share_file` each reader — `commenter` for `comment`, `reader` for `locked`.
9. Link the brain page as in *Link*, steps 5–7.

## Harvest comments

1. `read_file_content` with comments.
2. Summarise the threads and attribute them — who raised what.
3. A decision → update the relevant spec, not the explainer. A follow-up → a task via
   `work-item`, linked from the explainer. A question about the text → answer in the Doc.

## Check and save

1. `python3 scripts/check-brain.py` — must stay 0.
2. `git pull --rebase --autostash` before; `git add -A && git commit -m "publish: <page>" && git push` after.

## Never

- Keep two edited copies — the Doc is the truth.
- Claim you updated a Doc's content.
- Publish a table, a wikilink or brain frontmatter into a Doc.
- Publish before the user has seen the text.
- Edit someone else's Doc — suggest the change to its author.
