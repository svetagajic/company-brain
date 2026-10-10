#!/usr/bin/env python3
"""Brain conformance checker. Runs from anywhere — it changes into the brain root itself.

THIS HEADER IS THE ONE LIST OF CHECKS. Rule files and skills point here instead of copying it;
every check also prints its own one-line rule above its findings.

C1-C17 Work Items  — area:/feature: legality, naming, duplicate titles, feature status,
                     YAML (C5 — pyyaml, else Ruby's parser), off-list type/status, priority,
                     external_doc, blocked blocker,
                     work log, area resolution (C12), closed: date (C13), the optional
                     period fields (C14), every open Task in a feature (C15), no open
                     Ticket in a feature (C16), account: links only sales accounts (C17).
                     C9 (ticket carrying work) is retired: tickets are the flow.
B1-B4  Brain pages — broken wikilinks, orphan documents, stubs, registry.
                     B1 and B3 have a non-zero steady state by design (forward links, marked
                     stubs); every other check must be 0.
SA1-SA4 Sales      — closed lists, account: links, unique filenames, a sales page points at nothing.
S1-S3  Skills      — name: matches folder, brain paths and wikilinks resolve.
RT1    The root    — only the allowlisted files and folders sit at the top of the vault.

Types and tags are READ FROM THE REGISTRIES (system/types.md, system/tags.md), never
hardcoded — a second copy in code is a copy free to drift from the rule it enforces.
"""
import os, re, glob, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the brain root

PREFIXES = ("rec-", "fe-", "be-")           # permitted slug namespaces
STATUSES = {"todo", "doing", "blocked", "done", "abandoned"}   # C6: closed set, no others
CLOSED = {"done", "abandoned"}              # terminal — off the board, not open work
PRIORITIES = {"1", "2", "3"}                # C7: closed set, 1 = highest

STOP = {"the","a","an","of","to","for","and","in","on","at","is","it","by","or",
        "via","with","from","s","be","as","not","this","its","just"}

def fm(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---", raw, re.S)
    d = {}
    if m:
        for line in m.group(1).split("\n"):
            mm = re.match(r"^([a-z_]+):\s*(.*)$", line)
            if mm:
                d[mm.group(1)] = mm.group(2).strip().strip('"')
    return d

def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

# Light stemmer. R6 asks that slug and title name the SAME THING — not that they use the
# same word form. "timeout" vs "times out", "detection" vs "detect", "beds" vs "bed" are
# the same word; flagging them buries the handful of real mismatches in noise.
_SUFFIXES = ("ations", "ation", "ments", "ment", "ities", "ity", "ings", "ing", "ions",
             "ion", "ives", "ive", "ers", "er", "ies", "ied", "ance", "ence", "ures",
             "ure", "als", "al", "ly", "ed", "es", "s")

def stem(w):
    for suf in _SUFFIXES:
        if len(w) - len(suf) >= 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w

# Contractions and abbreviations the stemmer can't reach. Slug form -> what it may match.
_ALIASES = {
    "cannot": ("cant", "cannot"),
    "e2e": ("endtoend", "e2e"),
    "ab": ("ab",),
    "nonprod": ("nonproduction",),
}

def matches(slug_word, title_words, title_norm):
    """True if slug_word names the same thing as something in the title."""
    if slug_word in title_norm:                     # substring: absorbs hyphenation
        return True
    for alias in _ALIASES.get(slug_word, ()):       # cannot/can't, e2e/end-to-end
        if alias in title_norm:
            return True
    sw = stem(slug_word)
    if len(sw) >= 4 and sw in title_norm:           # stemmed substring: timeout/times out
        return True
    for tw in title_words:                          # shared stem, either direction
        tws = stem(tw)
        if sw == tws:                               # exact stem match: beds/bed, ids/id
            return True
        if len(sw) >= 4 and len(tws) >= 4 and (sw.startswith(tws) or tws.startswith(sw)):
            return True
    return False

def slug_tokens(slug):
    s = slug
    for p in PREFIXES:
        if s.startswith(p):
            s = s[len(p):]
            break
    # normalize each token the same way titles are normalized, so a slug like
    # `tagger-v5.7-...` compares as "v57" against a title reading "v5.7"
    return [norm(w) for w in s.split("-") if w and w not in STOP and norm(w)]

items, docs = {}, {}
for p in sorted(glob.glob("work/*.md")):
    items[os.path.basename(p)[:-3]] = fm(p)
for p in sorted(glob.glob("documents/*.md")):
    docs[os.path.basename(p)[:-3]] = fm(p)

def link(v):
    m = re.search(r"\[\[([^\]|#]+)", v or "")
    return m.group(1).strip() if m else None

c1, c2, c3, c4, c5, childless = [], [], [], [], [], []

# --- C5: frontmatter must actually parse as YAML --------------------------
def _c5_with_ruby():
    """Fallback when pyyaml is missing (Homebrew's Python refuses pip, PEP 668): macOS ships
    Ruby, whose YAML parser is as strict. One process for every file. None if no Ruby."""
    import shutil, subprocess
    ruby = shutil.which("ruby")
    if not ruby:
        return None
    rb = r'''
require "yaml"; require "date"
def load(s)
  YAML.safe_load(s, permitted_classes: [Date, Time])
rescue ArgumentError
  YAML.safe_load(s, [Date, Time])
end
ARGV.each do |p|
  m = File.read(p, encoding: "UTF-8").match(/\A---\n(.*?)\n---/m)
  unless m then puts "#{p}\tno frontmatter block"; next end
  begin
    puts "#{p}\tfrontmatter is empty" if load(m[1]).nil?
  rescue => e
    puts "#{p}\t#{e.message.lines.first.to_s.strip[0, 80]}"
  end
end'''
    files = sorted(glob.glob("work/*.md")) + sorted(glob.glob("documents/*.md"))
    out = subprocess.run([ruby, "-Eutf-8", "-e", rb, *files], capture_output=True, text=True)
    if out.returncode != 0:
        return None
    return [tuple(l.split("\t", 1)) for l in out.stdout.splitlines() if "\t" in l]

# The regex reader above is forgiving; Obsidian Bases is not. A stray body line inside the
# `---` block makes every field on the page unreadable, so the item silently vanishes from
# the board while still looking fine in the editor.
try:
    import yaml
    for p in sorted(glob.glob("work/*.md")) + sorted(glob.glob("documents/*.md")):
        raw = open(p, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---", raw, re.S)
        if not m:
            c5.append((p, "no frontmatter block"))
            continue
        try:
            if yaml.safe_load(m.group(1)) is None:
                c5.append((p, "frontmatter is empty"))
        except Exception as e:
            c5.append((p, str(e).split("\n")[0][:80]))
except ImportError:
    c5 = _c5_with_ruby()                        # no pyyaml: Ruby's parser, else skip

# --- C1: area: / feature: legality -------------------------------------------
# Two fields place work: `area:` — required on open Tasks/Tickets and on every
# Feature — must point at a work-item.area; `feature:` — optional, Tasks/Tickets only — must point
# at a work-item.feature. Neither ever points at a Task or a Document. `part_of:` is retired.
for slug, d in items.items():
    ty = d.get("type", "")
    if "part_of" in d:
        c1.append((slug, ty, d.get("part_of") or "(empty)", "part_of: is retired — use area: (+ feature: if planned)"))
    for fld, want in (("area", "work-item.area"), ("feature", "work-item.feature")):
        raw = d.get(fld, None)
        if raw is None:
            continue
        tgt = link(raw)
        if not tgt:
            if fld == "feature" and not raw.strip():
                continue                        # the New task template leaves feature: "" — means none
            c1.append((slug, ty, f"{fld}: (empty)", f"empty {fld}: — delete the line or fill it"))
            continue
        ttype = items.get(tgt, {}).get("type") or docs.get(tgt, {}).get("type")
        if ttype is None:
            c1.append((slug, ty, f"{fld}: {tgt}", "target does not exist"))
        elif ttype != want:
            c1.append((slug, ty, f"{fld}: {tgt}", f"target is {ttype}; {fld}: must point at a {want}"))
    if "partner" in d:                          # retired field: partners are tags, not a field
        c1.append((slug, ty, d.get("partner") or "(empty)", "partner: is retired — use the partner's tag from system/tags.md"))
    if ty == "work-item.area" and ("area" in d or "feature" in d):
        c1.append((slug, ty, "", "an area is top-level — no area:/feature:"))
    if ty == "work-item.feature" and "feature" in d:
        c1.append((slug, ty, d["feature"], "features do not nest — no feature: on a feature"))

# --- C2: title / slug correspondence -------------------------------------
for slug, d in items.items():
    t = d.get("title", "")
    if not t:
        c2.append((slug, "", ["<no title>"])); continue
    nt = norm(t)
    tw = [w for w in re.sub(r"[^a-z0-9]+", " ", t.lower()).split() if w]
    miss = [w for w in slug_tokens(slug) if not matches(w, tw, nt)]
    if miss:
        c2.append((slug, t, miss))

# --- C3: duplicate titles vault-wide -------------------------------------
seen = {}
for coll, pre in ((items, "work"), (docs, "documents")):
    for slug, d in coll.items():
        t = d.get("title", "").strip()
        if t:
            seen.setdefault(t, []).append(f"{pre}/{slug}.md")
c3 = [(t, ps) for t, ps in sorted(seen.items()) if len(ps) > 1]

# --- C4: feature status vs children --------------------------------------
for slug, d in items.items():
    if d.get("type") != "work-item.feature":
        continue                                    # Areas have no status — nothing to contradict
    kids = [k for k, kd in items.items() if link(kd.get("feature", "")) == slug]
    st = [items[k].get("status") for k in kids]
    fs = d.get("status")
    roll = {s: st.count(s) for s in set(st)}
    if not kids:
        # Not a violation: a roadmap initiative that isn't broken down yet legitimately has
        # no children. Reported separately as info so it doesn't inflate the failure count.
        if fs != "done":
            childless.append((slug, fs))
        else:
            c4.append((slug, fs, "marked done with no children at all", roll))
    elif fs == "todo" and "doing" in st:
        # A `todo` feature is not started; it may keep finished children as history. A child
        # in `doing` means the feature has started without anyone saying so.
        c4.append((slug, fs, "feature in todo with work in doing — set the feature to doing, or make the work a ticket (no feature:)", roll))
    elif fs == "done" and any(s not in CLOSED for s in st):
        # An `abandoned` child is closed, not open — a Feature can legitimately be `done`
        # with children we decided not to do. Only todo/doing/blocked contradict it.
        c4.append((slug, fs, "children still open", roll))

# --- C6: type + status must be in the closed lists ------------------------
# A value like "someday" is not a sixth option — every board formula ends in a bare else, so
# an unknown status silently renders as "abandoned" and the item leaves the board. A *missing*
# status does the same thing. An off-list type is worse: the item vanishes from the Work lists
# entirely rather than landing in the wrong group.
#
# `abandoned` is the fifth legal value and the second terminal one: work we decided not to do,
# kept for the record. It is NOT a synonym for deferred — waiting is `blocked` (R6). An
# unnamed terminal state (e.g. `dropped`) reads as `done` everywhere, which is the argument for
# naming the state rather than banning it.
#
# An Area is the one exception, and it is the inverse: it must have NO status. That is the
# entire reason the type exists. An Area with a status is the `work-item.feature` bug coming
# back under a new name — a container that can never be `done` carrying a field that claims
# it can. Areas are never rows on the board (the views filter them out as group headers), so
# the "renders as done" hazard does not apply to them.
def _registry(path, pattern):
    try:
        return set(re.findall(pattern, open(path, encoding="utf-8").read(), re.M))
    except FileNotFoundError:
        print(f"!! registry missing: {path}", file=sys.stderr)
        return set()

# Only rows that DEFINE a type (`| `x.y` |`) — prose mentions retired flavors like
# document.explainer, and picking those up would re-legalise them.
ALL_TYPES = _registry("system/types.md", r"^\|\s*`((?:work-item|document|subject|sales)\.[a-z]+)`\s*\|")
TAGS = _registry("system/tags.md", r"^\|\s*`([a-z][a-z0-9-]*)`")
TYPES = {t for t in ALL_TYPES if t.startswith("work-item.")}
c6 = []
for slug, d in items.items():
    ty, st = d.get("type"), d.get("status")
    if ty not in TYPES:
        c6.append((slug, "type", ty if ty is not None else "(missing)",
                   f"not in {sorted(TYPES)} — vanishes from the Board"))
    if ty == "work-item.area":
        if st is not None:
            c6.append((slug, "status", st, "an area must NEVER carry status — it cannot be finished (R4)"))
        if not d.get("owner"):
            c6.append((slug, "owner", "(missing)", "an area must have owner: — who keeps it healthy"))
    elif st is None:
        c6.append((slug, "status", "(missing)", "no status — renders as done and drops off the board"))
    elif st not in STATUSES:
        c6.append((slug, "status", st, "renders as done and drops off the board"))
# Documents are never lifecycle-tracked, and are never `part_of` parents either — the Roadmap
# gathers its Features by inbound wikilink, not by owning them.
for slug, d in docs.items():
    if "status" in d:
        c6.append((slug, "status", d.get("status"), f"a {d.get('type')} must never carry status (R4)"))

# --- C7: priority must be 1, 2 or 3 on every Task and Ticket ---------------
# `priority` ranks the WORK, so every Task and Ticket carries one. A *missing* priority is a real
# failure, not a shrug — the board sorts on this field, and a blank sorts last on some views and
# first on others, so one unset row silently misrepresents the queue. 2 is the default; write it.
# Areas and Features never carry one (on a Feature it just sits at the default and does not
# flow to or from its tasks; the goal a feature serves is what ranks it).
PRIO_DOC = "priority must be 1 | 2 | 3 (1 = highest, 2 = default) — the board sorts on it"
c7 = []
for slug, d in items.items():
    ty, pr = d.get("type"), d.get("priority")
    if ty in ("work-item.area", "work-item.feature"):
        if pr is not None:
            c7.append((slug, pr, f"a {ty.split('.')[-1]} never carries priority — tasks do (R7)"))
    elif pr is None:
        c7.append((slug, "(missing)", PRIO_DOC))
    elif pr not in PRIORITIES:
        c7.append((slug, pr, PRIO_DOC))
for slug, d in docs.items():
    if "priority" in d:
        c7.append((slug, d.get("priority"), f"a {d.get('type')} must never carry priority (R7)"))

# --- C8: external_doc conformance ----------------------------------------
# The rule: anything sent to a person to read lives in a Google Doc, and the Doc is the source
# of truth for reading/updating/commenting. A page declares that with TWO frontmatter keys plus
# a callout under its H1 — and it needs all three, for different readers. The keys are what
# Bases and this script can see; the callout is the only part a human notices before they start
# typing into the wrong copy. A page with the keys and no callout is the dangerous shape: it
# looks canonical in the editor while something else outranks it.
#
# The reverse shape matters too: a callout with no keys means no view can answer "which pages
# have a Doc?" and nothing checks it.
#
# URL resolution is deliberately NOT here — it needs Google Drive access, which a static script
# does not have. The `brain-sleep` skill can resolve each id as a separate step.
MODES = {"comment", "locked"}
CALLOUT = "Source of truth is the Google Doc"
c8 = []
for p in sorted(glob.glob("documents/*.md")) + sorted(glob.glob("work/*.md")):
    slug = os.path.basename(p)[:-3]
    d = fm(p)
    raw = open(p, encoding="utf-8").read()
    body = raw[raw.index("\n---", 3) + 4:] if raw.startswith("---") and "\n---" in raw[3:] else raw
    doc, mode = d.get("external_doc"), d.get("external_doc_mode")
    has_callout = CALLOUT in body
    if "shareable_google_doc" in d:
        c8.append((slug, "shareable_google_doc", "retired — rename to external_doc "
                                                 "(it encoded brain-is-truth, which the rule reverses)"))
    if doc:
        if not has_callout:
            c8.append((slug, "callout", f"has external_doc but no '> [!note] {CALLOUT}' under the H1 "
                                        "— reads as canonical to a human"))
        if mode is None:
            c8.append((slug, "external_doc_mode", "(missing) — must be 'comment' or 'locked'"))
        elif mode not in MODES:
            c8.append((slug, "external_doc_mode", f"{mode!r} not in {sorted(MODES)}"))
        if not re.match(r"^https://docs\.google\.com/document/d/[\w-]+", doc):
            c8.append((slug, "external_doc", f"{doc!r} is not a Google Doc URL"))
    else:
        if mode is not None:
            c8.append((slug, "external_doc_mode", f"{mode!r} set but no external_doc to describe"))
        if has_callout:
            c8.append((slug, "external_doc", "(missing) — body claims a Google Doc is the source "
                                             "of truth but no key records which one"))

# ==========================================================================
# B1-B4 — BRAIN PAGES.  Everything above is Work Items; the vault is bigger.
# ==========================================================================
SKIP   = (".obsidian", "node_modules", ".claude/plugins")
PILLARS = ("documents/", "work/", "subjects/", "sales/")

all_md = [f for f in glob.glob("**/*.md", recursive=True)
          if not any(x in f for x in SKIP)]
scan   = all_md

# Link targets: every page, plus attachments — [[deck.pdf]] resolves in Obsidian.
targets = {os.path.splitext(os.path.basename(f))[0] for f in all_md}
targets |= {os.path.basename(a) for a in glob.glob("assets/**", recursive=True)
            if os.path.isfile(a)}   # nested too: assets/presentations/<deck>.html
targets |= {os.path.basename(b) for b in glob.glob("**/*.base", recursive=True)}   # views linked or embedded: [[features.base]]

def strip_code(t):
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    return re.sub(r"`[^`]*`", "", t)          # inline code is an example, not a link

b1, b3, b4 = [], [], []
inbound = {t: 0 for t in targets}
for f in scan:
    raw  = open(f, encoding="utf-8").read()
    body = strip_code(raw)
    me   = os.path.splitext(os.path.basename(f))[0]
    for m in re.findall(r"\[\[([^\]]+)\]\]", body):
        tgt = m.split("|")[0].split("#")[0].strip()
        if not tgt:                      # [[#heading]] — an in-page anchor, not a link
            continue
        if tgt not in targets:
            b1.append((f, tgt))
        elif tgt != me:
            inbound[tgt] += 1
    # The callout sits "right under the # H1" — only the head of the file counts. Pages that
    # merely DOCUMENT the convention (CLAUDE.md, README.md) mention it far below and are not stubs.
    if re.search(r">\s*\[!warning\]\s*Stub", "\n".join(raw.split("\n")[:15])):
        b3.append(f)
    # type + tag validation across ALL THREE pillars (C6/C7 only cover work/)
    if f.startswith(PILLARS):
        d = fm(f)
        ty = d.get("type")
        if not ty:
            b4.append((f, "type", "(missing)"))
        elif ty not in ALL_TYPES:
            b4.append((f, "type", ty))
        raw_tags = re.search(r"^tags:\s*\[(.*?)\]", raw, re.M)
        if raw_tags:
            for tg in [x.strip() for x in raw_tags.group(1).split(",") if x.strip()]:
                if tg not in TAGS:
                    b4.append((f, "tag", tg))

# B2 — orphans. A document.notes is a RECORD: found by its date and by search, never by
# being referenced. "Nothing links it" is what a record looks like, not a defect. Only
# living knowledge (spec / sop / hub) rots unnoticed when nothing reaches it.
INFRA = {"README", "CLAUDE"}
b2 = []
for f in scan:
    if not f.startswith("documents/"):
        continue
    name = os.path.splitext(os.path.basename(f))[0]
    if name in INFRA or inbound.get(name, 0) > 0:
        continue
    if fm(f).get("type") != "document.notes":
        b2.append(f)

# --- SA1-SA3: the sales pillar ---------------------------------------------------------
# sales/ is the one pillar with sub-folders, so a filename must still be unique across the whole
# vault — [[globex]] has to mean one page. The closed lists are the board's lesson again: an
# off-list stage drops an account out of every pipeline view while its page reads as live.
# The lists live in system/sales-rules.md; this is their enforcement.
SALES_LISTS = {
    "sales.account": {"stage": {"new", "in-contact", "qualified", "deal-open", "won", "lost",
                                "bad-timing", "no-response", "not-a-fit"}},
    "sales.contact": {"state": {"needs-data", "ready", "backup", "active", "replied", "finished",
                                "bad-data", "do-not-contact"},
                      "rank": {"P1", "P2", "P3"},
                      "persona": {"champion", "champion-buyer", "buyer", "second-thread",
                                  "door-opener", "backup"}},
}
sales_md = sorted(glob.glob("sales/**/*.md", recursive=True))
sales_fm = {f: fm(f) for f in sales_md}
accounts = {os.path.basename(f)[:-3] for f, d in sales_fm.items() if d.get("type") == "sales.account"}
sa1, sa2, sa3 = [], [], []
for f, d in sales_fm.items():
    ty = d.get("type", "")
    if ty not in ("sales.account", "sales.contact"):
        sa1.append((f, "type", ty or "(missing)", "sales/ holds only sales.account and sales.contact"))
    for field, legal in SALES_LISTS.get(ty, {}).items():
        if d.get(field) not in legal:
            sa1.append((f, field, d.get(field) or "(missing)", f"not in {sorted(legal)}"))
    if ty == "sales.contact" and link(d.get("account", "")) not in accounts:
        sa2.append((f, d.get("account") or "(missing)"))
    if ty == "sales.account":
        terminal = d.get("stage") in ("won", "lost", "not-a-fit")
        if terminal and not d.get("closed"):
            sa1.append((f, "closed", "(missing)", "won / lost / not-a-fit get closed: YYYY-MM-DD"))
        if not terminal and d.get("closed"):
            sa1.append((f, "closed", d.get("closed"), "only won / lost / not-a-fit carry closed:"))
        if d.get("stage") in ("bad-timing", "no-response") and not d.get("revisit"):
            sa1.append((f, "revisit", "(missing)", "bad-timing / no-response always carry revisit:"))
    if ty == "sales.contact" and d.get("state") == "do-not-contact" and d.get("next_date"):
        sa1.append((f, "next_date", d.get("next_date"), "do-not-contact never has a next step"))
for f in all_md:
    if f.startswith("sales/") or any(x in f for x in ("system/", "README", "CLAUDE")):
        continue
    d_ = fm(f)
    if d_.get("type", "").startswith("sales."):
        sa1.append((f, "type", d_.get("type"), "a sales.* page lives in sales/"))
    # a sales meeting or any other document; work items are C17's (it reads lists too)
    if d_.get("account") and not f.startswith("work/") and link(d_["account"]) not in accounts:
        sa2.append((f, d_["account"]))

# --- SA4: a sales page points at nothing ------------------------------------------------
# Work items and documents point at an account; a sales page never carries the board's fields and
# never links a work item in its frontmatter — the one-way layering in CLAUDE.md, *The shape*.
_work_slugs = {os.path.basename(p_)[:-3] for p_ in glob.glob("work/*.md")}
sa4 = []
for f in sales_md:
    m_ = re.match(r"^---\n(.*?)\n---", open(f, encoding="utf-8").read(), re.S)
    if not m_:
        continue
    for k_ in sorted(set(re.findall(r"^([a-z_]+):", m_.group(1), re.M)) & {"status", "priority", "area", "feature", "tags"}):
        sa4.append((f, f"{k_}: is a board field"))
    for t_ in re.findall(r"\[\[([^\]|#]+)", m_.group(1)):
        if t_.strip() in _work_slugs:
            sa4.append((f, f"links [[{t_.strip()}]], a work item"))

# --- C17: Work → Sales — account: on a work item links only sales.account pages ----------
# Work may depend on Sales, never the reverse. A ticket, task or feature names the accounts it
# serves in account: — one link, an inline list or a block list. SA2 leaves work items to this
# check, which reads every link, lists included.
def fm_links(path, key):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---", raw, re.S)
    if not m:
        return []
    block = re.search(rf"^{key}:(.*(?:\n[ \t]+-.*)*)", m.group(1), re.M)
    return re.findall(r"\[\[([^\]|#]+)", block.group(1)) if block else []

_sa2_files = {f for f, _ in sa2}
c17 = []
for p in sorted(glob.glob("work/*.md")):
    if p in _sa2_files:
        continue
    for t_ in fm_links(p, "account"):
        if t_.strip() not in accounts:
            c17.append((os.path.basename(p)[:-3], t_.strip()))

_names = {}
for f in all_md:
    _names.setdefault(os.path.basename(f), []).append(f)
sa3 = [(n, fs) for n, fs in sorted(_names.items())
       if len(fs) > 1 and any(x.startswith("sales/") for x in fs)]

# --- C15: every open Task is in a feature ------------------------------------------------
# A Task is planned work, and planned work lives in a feature. Everything else — bugs, support,
# ops, sales calls, one-off reviews — is flow, and flow is a Ticket. A feature-less Task was the
# second place flow could hide, next to the tickets; this leaves one list. Closed history with
# no feature is grandfathered (only open Tasks are checked). Replaces the retired C9 (a ticket
# never carries branch/pr): a ticket is worked directly.
c15 = []
for slug, d in items.items():
    if d.get("type") != "work-item.task" or d.get("status") not in ("todo", "doing", "blocked"):
        continue
    if not link(d.get("feature", "")):
        c15.append(slug)

# --- C16: no open Ticket is in a feature -------------------------------------------------
# The other half of C15: in a feature and being a Task are the same thing. A ticket that names a
# feature is planned work filed as flow — make it a Task, or drop the feature. Closed history is
# grandfathered.
c16 = []
for slug, d in items.items():
    if d.get("type") != "work-item.ticket" or d.get("status") not in ("todo", "doing", "blocked"):
        continue
    if link(d.get("feature", "")):
        c16.append((slug, link(d.get("feature", ""))))

# --- C10: `blocked` must name its blocker -----------------------------------
# blocked means WAITING ON SOMETHING OUTSIDE US. "Nobody is working on it" is what todo means.
# Accept any wording that states a blocker — the rule is that one exists, not which word
# introduces it. Without this, urgent work can sit in `blocked` with nothing actually blocking it.
BLOCKER = re.compile(r"(on hold|paused|blocker|blocked on|waiting on|waits on)", re.I)
c10 = []
for p_ in sorted(glob.glob("work/*.md")):
    slug = os.path.basename(p_)[:-3]
    if items.get(slug, {}).get("status") != "blocked":
        continue
    body = re.sub(r"^---\n.*?\n---\n", "", open(p_, encoding="utf-8").read(), flags=re.S)
    if not BLOCKER.search(body):
        c10.append(slug)

# --- C11: work in flight should leave a trace -------------------------------
# A Work Item that is `doing` AND has a branch is far enough along to have something to
# record. Without this, state leaks to wherever is easiest to append to (a shared log file,
# a chat thread) instead of the item itself.
c11 = []
for slug, d in items.items():
    if d.get("status") == "doing" and d.get("branch"):
        if not re.search(r"^## Work log", open(f"work/{slug}.md", encoding="utf-8").read(), re.M):
            c11.append(slug)

# --- C12: every open Task/Ticket has an area:, and it agrees with its feature (R1, R3) ------
# The `— No parent` group was where work went to be forgotten. With five areas covering the
# whole company there is always a right answer. A task under a feature must carry the SAME area
# as the feature — otherwise the area page and the feature page disagree about where it lives.
# Closed history with no area is grandfathered.
OPEN = {"todo", "doing", "blocked"}
c12 = []
for slug, d in items.items():
    ty = d.get("type")
    a = link(d.get("area", ""))
    if ty == "work-item.feature" and not a:
        c12.append((slug, "feature has no area: — which of the five areas does this plan belong to?"))
    if ty in ("work-item.task", "work-item.ticket"):
        if d.get("status") in OPEN and not a:
            c12.append((slug, "open, with no area: — every open task/ticket belongs to one of the five"))
        f = link(d.get("feature", ""))
        if f and a and items.get(f, {}).get("type") == "work-item.feature":
            fa = link(items[f].get("area", ""))
            if fa and fa != a:
                c12.append((slug, f"area: [[{a}]] but its feature [[{f}]] is in [[{fa}]] — make them agree"))

# --- C13: closed: is the date an item became done/abandoned (R8) --------------------------
# Without it, "done" has no time attached and no board can say "closed this week". Required
# on terminal items, forbidden on open ones (reopening removes it), never on an Area.
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
c13 = []
for slug, d in items.items():
    st, cl, ty = d.get("status"), d.get("closed"), d.get("type")
    if ty == "work-item.area":
        if cl is not None:
            c13.append((slug, "an area never closes — remove closed:"))
    elif st in CLOSED:
        if not cl:
            c13.append((slug, f"{st} with no closed: — run scripts/reconcile-work.py --fix"))
        elif not DATE.match(cl):
            c13.append((slug, f"closed: {cl!r} is not YYYY-MM-DD"))
        elif (d.get("created") or "") > cl:
            c13.append((slug, f"closed: {cl} is before created: {d.get('created')}"))
    elif cl is not None:
        c13.append((slug, f"{st} but carries closed: {cl} — reopened? remove it"))

# --- C14: planning periods — optional ---------------------------------------------------
# Teams that plan in periods put cycle + appetite + starts + ends on a Feature they commit to
# ([[planning]]). Teams that don't, leave all four out and this check stays silent. Once a
# Feature carries any of them it must carry all four, and an open one past its `ends` is flagged
# so a period never rolls over unnoticed. Only a Feature carries them.
import datetime
APPETITE = re.compile(r"^\d+(\.\d+)?d$")
TODAY = datetime.date.today().isoformat()
PERIOD_FIELDS = ("cycle", "appetite", "starts", "ends")
c14 = []
for slug, d in items.items():
    ty, st = d.get("type"), d.get("status")
    have = [k for k in PERIOD_FIELDS if d.get(k)]
    if not have:
        continue
    if ty != "work-item.feature":
        c14.append((slug, "only a feature carries the period fields — put them on its feature and remove them here"))
        continue
    missing = [k for k in PERIOD_FIELDS if not d.get(k)]
    if missing:
        c14.append((slug, "a feature in a period needs all four fields — missing " + ", ".join(missing)))
        continue
    if not APPETITE.match(str(d["appetite"])):
        c14.append((slug, f"appetite: {d['appetite']!r} must be working days, e.g. 8d"))
    if not (DATE.match(str(d["starts"])) and DATE.match(str(d["ends"]))):
        c14.append((slug, "starts: and ends: must be YYYY-MM-DD"))
    elif d["ends"] <= d["starts"]:
        c14.append((slug, f"ends: {d['ends']} is not after starts: {d['starts']}"))
    elif st in ("todo", "doing", "blocked") and d["ends"] < TODAY:
        c14.append((slug, f"its period ended on {d['ends']} — close it, abandon it, or take it out of the period (remove the four fields)"))
    elif st == "todo" and d["starts"] <= TODAY:
        c14.append((slug, f"its period started on {d['starts']} — set it to doing"))

# ==========================================================================
# S1-S3 — THE SKILLS.  Python's ** glob skips hidden directories, so .claude/skills/
# is globbed explicitly. Skills name brain paths and pages; when a page moves or is
# deleted, a skill silently keeps sending Claude to nothing unless this checks it.
# ==========================================================================
SKILL_FILES = sorted(glob.glob(".claude/skills/*/SKILL.md"))

# Only paths this repo can resolve. Skills legitimately name code-repo paths
# (docs/presentations/..., src/App/...) and bare example filenames, which are not ours.
# A `brain/…` prefix is the skill asserting the file is in THIS repo, so check all of those.
# Otherwise require a known brain folder, or one of the three root files. Everything else
# (docs/…, src/…, bare example filenames) belongs to the code repo or to nobody.
OURS = re.compile(r"^(?:brain/[A-Za-z0-9_.\-/]+"
                  r"|(?:system|documents|work|subjects|sales|scripts|assets)/[A-Za-z0-9_.\-/]+"
                  r"|\.claude/(?:rules|skills)/[A-Za-z0-9_.\-/]+"
                  r"|CLAUDE\.md|README\.md|index\.md)$")
PLACEHOLDER = re.compile(r"YYYY|<[a-z-]+>|\*")

s1, s2, s3 = [], [], []
for f_ in SKILL_FILES:
    folder = os.path.basename(os.path.dirname(f_))
    raw = open(f_, encoding="utf-8").read()
    fmm = re.match(r"^---\n(.*?)\n---", raw, re.S)
    body = strip_code(raw)

    nm = re.search(r"^name:\s*(\S+)", fmm.group(1), re.M) if fmm else None
    if not nm:
        s1.append((folder, "(missing)"))
    elif nm.group(1) != folder:
        s1.append((folder, nm.group(1)))

    for path in set(re.findall(r"`([A-Za-z0-9_.\-/]+\.(?:md|py|sh|json|base))`", raw)):
        if PLACEHOLDER.search(path) or not OURS.match(path):
            continue
        real = path[len("brain/"):] if path.startswith("brain/") else path
        if not os.path.exists(real):
            s2.append((folder, path))

    # Schema examples legitimately contain stand-ins — `assignee: "[[Full Name]]"` teaches the
    # shape, it does not link a person. Anything angle-bracketed or on this list is a template.
    STANDIN = {"Full Name", "Person", "this-hub", "the-hub", "parent-slug", "other-doc",
               "a task", "the-task", "the-ticket", "links", "slug", "account-slug"}
    for m_ in re.findall(r"\[\[([^\]]+)\]\]", body):
        t_ = m_.split("|")[0].split("#")[0].strip()
        if not t_ or "<" in t_ or t_ in STANDIN:
            continue
        if t_ not in targets:
            s3.append((folder, t_))

# ---------------------------------------------------------------------------
# RT1. The root holds only what is listed here. Autosave runs `git add -A`, so anything
# dropped at the top of the vault (a data export, a scratch file) is pushed to everyone.
# Gitignored files (CLAUDE.local.md, canvases) are not seen: the list comes from git,
# tracked plus untracked-not-ignored.
# ---------------------------------------------------------------------------
import subprocess
ROOT_ALLOWED = {"CLAUDE.md", "README.md", ".gitignore", "LICENSE",
                ".claude", ".obsidian", "documents", "work", "subjects", "sales",
                "system", "assets", "scripts"}
try:
    _git = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                          capture_output=True, text=True, check=True).stdout.split("\n")
except Exception:
    _git = []
r1 = sorted({p.split("/")[0] for p in _git if p} - ROOT_ALLOWED)

def head(n, t):
    print(f"\n{'='*72}\n{n}. {t}\n{'='*72}")

head("C1", f"ILLEGAL area: / feature:  ({len(c1)})")
for s, ty, p, why in c1:
    print(f"  {s}\n      [{ty.replace('work-item.','')}] {p} -> {why}")
head("C2", f"TITLE / SLUG OUT OF SYNC  ({len(c2)} of {len(items)})")
for s, t, m in c2:
    print(f"  {s}\n      title: {t}\n      slug words absent: {m}")
head("C3", f"DUPLICATE TITLES  ({len(c3)})")
for t, ps in c3:
    print(f"  {t!r}: {ps}")
head("C4", f"FEATURE STATUS vs CHILDREN  ({len(c4)})")
for s_, fs, why, roll in c4:
    print(f"  {s_}: status={fs} -> {why}  {roll}")
if childless:
    print(f"\n  info, NOT a violation — {len(childless)} feature(s) with no children yet:")
    for s_, fs in childless:
        print(f"    {s_} (status={fs}) — initiative not broken down yet; renders as an empty board header")
head("C5", "UNPARSEABLE FRONTMATTER  " + ("(skipped — neither pyyaml nor ruby)" if c5 is None else f"({len(c5)})"))
for p, why in (c5 or []):
    print(f"  {p}\n      {why}")
head("C6", f"OFF-LIST type / status  ({len(c6)})")
for s_, field, val, why in c6:
    print(f"  {s_}\n      {field}={val!r} -> {why}")
head("C7", f"MISSING / OFF-LIST priority  ({len(c7)})")
for s_, val, why in c7:
    print(f"  {s_}\n      priority={val!r} -> {why}")
head("C8", f"external_doc CONFORMANCE  ({len(c8)})")
for s_, field, why in c8:
    print(f"  {s_}\n      {field} -> {why}")
head("B1", f"BROKEN WIKILINKS  ({len(b1)})")
for f, t in b1:
    print(f"  [[{t}]]  <- {f}")
head("B2", f"ORPHAN DOCUMENTS  ({len(b2)})   spec/sop/hub only — a notes needs no inbound link")
for f in b2:
    print(f"  {f}")
head("B3", f"STUBS  ({len(b3)})   informational")
for f in b3:
    print(f"  {f}")
head("B4", f"OFF-REGISTRY type / tag, all pillars  ({len(b4)})")
for f, field, val in b4:
    print(f"  {f}\n      {field}={val!r} -> not in the registry")
head("C10", f"BLOCKED WITH NO BLOCKER  ({len(c10)})   blocked = waiting on something; 'nobody is on it' is todo")
for s_ in c10:
    print(f"  {s_}\n      no blocker stated in the body -> say what it waits on, or move it to todo")
head("C11", f"DOING + BRANCH, NO WORK LOG  ({len(c11)})   far enough along to have something to record")
for s_ in c11:
    print(f"  {s_}\n      add a `## Work log` -> or the state leaks somewhere easier to append to")
head("C12", f"AREA MISSING OR DISAGREEING  ({len(c12)})   every open task/ticket has an area, matching its feature")
for s_, why in c12:
    print(f"  {s_}\n      {why}")
head("C13", f"closed: DATE  ({len(c13)})   set when done/abandoned, removed when reopened")
for s_, why in c13:
    print(f"  {s_}\n      {why}")
head("C14", f"PERIODS  ({len(c14)})   optional — a feature in a period carries cycle · appetite · starts · ends")
for s_, why in c14:
    print(f"  {s_}\n      {why}")
head("C15", f"OPEN TASK WITHOUT FEATURE  ({len(c15)})   a task is planned work; flow is a ticket")
for s_ in c15:
    print(f"  {s_}\n      no feature: -> pull it into a feature, or make it a ticket (type: work-item.ticket)")
head("C16", f"OPEN TICKET IN A FEATURE  ({len(c16)})   in a feature means it is a task")
for s_, fe_ in c16:
    print(f"  {s_}\n      feature: [[{fe_}]] -> make it a task (type: work-item.task), or remove feature:")
head("C17", f"account: ON WORK THAT IS NOT A sales.account  ({len(c17)})   work may link sales accounts, nothing else")
for s_, t_ in c17:
    print(f"  {s_}\n      account: [[{t_}]] -> link a page in sales/accounts/, or move it to the body")
head("SA1", f"SALES — OFF-LIST type / stage / state / rank / persona, closed: / revisit:  ({len(sa1)})")
for f, field, val, why in sa1:
    print(f"  {f}\n      {field}={val!r} -> {why}")
head("SA2", f"SALES — account: DOES NOT LINK A sales.account (contacts, meetings, tickets)  ({len(sa2)})")
for f, val in sa2:
    print(f"  {f}\n      account={val!r}")
head("SA3", f"SALES — FILENAME NOT UNIQUE IN THE VAULT  ({len(sa3)})   a wikilink would be ambiguous")
for n, fs in sa3:
    print(f"  {n}: {fs}")
head("SA4", f"SALES — A SALES PAGE POINTS AT SOMETHING  ({len(sa4)})   it points at nothing; work points at it")
for f, why in sa4:
    print(f"  {f}\n      {why}")
head("S1", f"SKILL name: DOES NOT MATCH ITS FOLDER  ({len(s1)})")
for fo, nm_ in s1:
    print(f"  {fo}\n      name: {nm_!r} -> the model matches on this; it must be the folder name")
head("S2", f"SKILL NAMES A BRAIN PATH THAT DOES NOT EXIST  ({len(set(s2))})")
for fo, pa in sorted(set(s2)):
    print(f"  {fo}\n      `{pa}` -> moved or deleted; the skill will send Claude to nothing")
head("S3", f"SKILL WIKILINK THAT DOES NOT RESOLVE  ({len(set(s3))})")
for fo, t_ in sorted(set(s3)):
    print(f"  {fo}\n      [[{t_}]]")
head("RT1", f"NOT ALLOWED AT THE ROOT  ({len(r1)})   autosave would push it to everyone")
for p_ in r1:
    print(f"  {p_}\n      move it into a pillar, gitignore it, or delete it")
print(f"\nSUMMARY  C1={len(c1)}  C2={len(c2)}  C3={len(c3)}  C4={len(c4)}"
      f"  C5={'skip' if c5 is None else len(c5)}  C6={len(c6)}  C7={len(c7)}  C8={len(c8)}  C10={len(c10)}  C11={len(c11)}  C12={len(c12)}  C13={len(c13)}  C14={len(c14)}  C15={len(c15)}  C16={len(c16)}  C17={len(c17)}"
      f"   (+{len(childless)} childless feature(s), informational)")
print(f"         B1={len(b1)}  B2={len(b2)}  B3={len(b3)}  B4={len(b4)}"
      f"   ({len(scan)} pages scanned, {len(ALL_TYPES)} types and {len(TAGS)} tags from the registries)")

print(f"         SA1={len(sa1)}  SA2={len(sa2)}  SA3={len(sa3)}  SA4={len(sa4)}   ({len(sales_md)} sales pages)")
print(f"         S1={len(s1)}  S2={len(set(s2))}  S3={len(set(s3))}"
      f"   ({len(SKILL_FILES)} skills checked)")
print(f"         RT1={len(r1)}   (the root)")
