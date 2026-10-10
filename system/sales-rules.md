# Sales Rules

> [!important] **The why behind the Sales module.** The rules themselves — closed lists, the two
> logs, where things go — are `.claude/rules/sales.md`, loaded whenever Claude
> works under `sales/`. This page keeps the reasoning; where the two disagree, the rules file and
> `check-brain.py` win. The procedure is the `sales-touchpoint` skill (touches, replies, what's due).

The **sales model** is the pipeline: the companies we sell to and the people there, as pages in
`sales/`, front page [[sales]]. The board's equivalent is `.claude/rules/work.md`, with
[[work-item-rules]] as its why page. [[CLAUDE]] (*The shape*) says where the model sits.

## Why the pipeline is in the brain

The pipeline lives in the brain rather than in a separate CRM. One place for the
records, the outreach work and the meetings means Claude can log a touch, move a stage and stop a
company's sequence in one edit, and a ticket for the week's outreach can name the accounts it serves.
The material people read — the account plan, decks we sent, proposals — stays in the account's Drive
folder, because that is where people read and comment; the account page keeps the working summary
Claude needs to write to them.

## Why it is shaped this way

- **Own types only where there is own data.** An account has a stage and a contact has a sequence
  state; nothing else does. The sequence, the ICP, the playbook and the meetings are ordinary
  documents tagged `sales`, so they behave like every other document.
- **Sub-folders, but unique filenames.** Accounts and contacts grow per prospect into the hundreds,
  so `sales/` is the one pillar with sub-folders. The checker keeps every filename unique across the
  vault, so `[[globex]]` still means one page.
- **A sales page points at nothing.** Work items and meeting notes point at an account; the account
  page shows them through its views. If records also pointed back, there would be two places to keep
  in sync — and a sales page carrying `status` or `area:` would show up on the board as if it were work.
- **Closed lists for `stage` and `state`.** The board learned it first: an off-list value drops the
  page out of every view while the file still reads as live.
- **`rank`, not `priority`.** `priority` already ranks work on the board; the same word meaning two
  things would make every board formula ambiguous.

## Why the habits

- **One company, one conversation.** A positive reply from one person at a company while their
  colleague still gets automated follow-ups is the fastest way to look careless.
- **A log line the same day.** The contact's log is the only record of what was sent and said; a
  touch logged tomorrow is a touch half-remembered.
- **Business days in the contact's time zone, planned dates kept.** A late step does not drag the
  rest of the sequence with it.
- **LinkedIn by a person, never invented facts.** Both are trust: an automated LinkedIn message or a
  made-up proof point costs more than the meeting it was meant to win.
- **Business contact data only.** The brain is shared and in git; a person's private life or our
  opinion of them has no place in it, and is hard to erase once committed.
