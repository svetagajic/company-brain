---
name: brain-subject
description: Use to add a person or an organisation to subjects. Triggers - add a person, add a teammate, add <name>, create a person page, add a partner, register <partner>, add merchant <name> as a subject. Creates the subject page with the right type, so a person can be assigned work and a partner can be linked.
---

# brain-subject

Adds a subject to `subjects/`: a teammate (`subject.person`), a partner (`subject.partner`) or a
merchant who gives us input (`subject.merchant`). A company we are selling to is a sales account,
not a subject. Rich context about a partner belongs in documents or a hub (`brain-hub`), not here.

**The rules are [[CLAUDE]] and [[types]]**. Read them before writing if they are not in context.
This skill is only the procedure.

## Before any operation

1. `git pull --rebase --autostash`
2. Ask for whatever is missing. Never guess an email or an ID.
3. Check it does not exist: look for the file in `subjects/`, and for a person also
   `grep -rlE "(github_email|email): <email>" subjects/`. Found: stop and say so.

## Create a person

1. Inputs: full name, the email on their git commits (`github_email`), their work email (`email`).
2. Create `subjects/<Full Name>.md`, Title Case with spaces, so `[[Full Name]]` resolves:
   ```markdown
   ---
   type: subject.person
   github_email: <git email>
   email: <work email>
   ---
   # <Full Name>

   Role: <one line, facts only>.
   ```
3. Copy the whole `## My work` section, unchanged, from an existing person page such as
   [[Jane Doe]]. It lists their work live.
4. Tell the user they can now be assigned with `assignee: "[[<Full Name>]]"`.

## Create a partner or merchant

1. Inputs: display name, a kebab-case slug, and optionally an ID from our system and a Drive folder.
2. Create `subjects/<slug>.md` in the shape of [[northwind]]:
   ```markdown
   ---
   type: subject.partner        # or subject.merchant
   drive: <folder link, if any>
   ---
   # <Display Name>

   One short paragraph: who they are, region, ID if known.
   ```
3. A new partner usually also needs its partner tag registered in [[tags]]. That is a system
   change: propose it and wait for a yes.

## Resolve "me"

1. Run `git config user.email` and find the person page whose `github_email:` or `email:` matches.
2. No match: try the signed-in work email from the session.
3. Still none: ask which page is theirs, and add the missing `email:` to it.

## Check and save

`python3 scripts/check-brain.py` (must stay 0), then
`git add -A && git commit -m "subject: add <name>" && git push`.

## Never

- Write an opinion about a person: strengths, weaknesses, how good they are. Role and facts only.
- Give a subject `tags:`, `area:`, `feature:` or `status:`.
- Assign work to a partner or merchant. Only a person can be an assignee.
- Kebab-case a person's filename, or Title Case a partner's.
- Create a duplicate.
