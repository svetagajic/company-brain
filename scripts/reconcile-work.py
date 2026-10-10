#!/usr/bin/env python3
"""Reconcile the board with reality. Run from the brain root.

    python3 scripts/reconcile-work.py            report only
    python3 scripts/reconcile-work.py --fix      also repair closed: dates (R8)
    python3 scripts/reconcile-work.py --offline  skip the GitHub PR lookup
    python3 scripts/reconcile-work.py --quiet    print nothing when there is nothing to say

What it does — the mechanical half of closing work (the judgement half is the work-review skill):

  1. closed: dates (R8). A done/abandoned item with no `closed:` gets the date of the commit
     that moved it to a terminal status, or today if that change is not committed yet — the
     usual case is a person closing a task in Obsidian. An open item carrying `closed:` was
     reopened; the field is removed. Only with --fix.
  2. Merged PR, still open. It REPORTS these and never closes them: a merged PR often still
     leaves work (a deploy to run, findings to follow up). Merge is evidence; the owner decides.
     Needs the GitHub CLI (`gh`, authenticated). A `pr:` holding a full PR URL is looked up
     as is; a bare PR number needs BRAIN_CODE_REPO set to the code repo ("owner/repo", e.g.
     `export BRAIN_CODE_REPO=acme/acme-app`). Without `gh`, or for a bare number with
     BRAIN_CODE_REPO unset, the lookup is skipped — same as --offline for that item.
  3. Stale doing. `doing` with no dated work-log entry in 14 days — either finished and never
     closed, or stuck and not marked blocked.
"""
import datetime, glob, json, os, re, shutil, subprocess, sys

FIX, OFFLINE, QUIET = "--fix" in sys.argv, "--offline" in sys.argv, "--quiet" in sys.argv
TERM = {"done", "abandoned"}
OLD_TERM = TERM | {"dropped", "wontfix"}      # legacy spellings of abandoned, still in git history
CODE_REPO = os.environ.get("BRAIN_CODE_REPO", "").strip()   # "owner/repo" — for bare PR numbers
OFFLINE = OFFLINE or shutil.which("gh") is None             # no GitHub CLI: skip the PR lookup
STALE_DAYS = 14
TODAY = datetime.date.today()

def norm(v):
    return v.strip().strip("\"'").lower()

def split(path):
    s = open(path, encoding="utf-8").read()
    if not s.startswith("---\n") or "\n---" not in s[3:]:
        return None, None
    i = s.index("\n---", 3)
    return s[:i], s[i:]

def field(head, name):
    m = re.search(rf"^{name}:\s*(.*)$", head, re.M)
    return norm(m.group(1)) if m else None

def close_date(path):
    """The commit date on which status last became terminal. None if never committed as such."""
    log = subprocess.run(["git", "log", "--follow", "--format=@@%cs", "-p", "--", path],
                         capture_output=True, text=True).stdout
    commits = []
    for line in log.split("\n"):
        if re.match(r"@@\d{4}-\d\d-\d\d$", line):
            commits.append([line[2:], []])
        elif commits and (m := re.match(r"^\+status:\s*(.*)$", line)):
            commits[-1][1].append(norm(m.group(1)))
    prev, closed = None, None
    for date, vals in reversed(commits):              # --follow ignores --reverse
        for v in vals:
            if v != prev:
                if v in OLD_TERM and (prev is None or prev not in OLD_TERM):
                    closed = date
                prev = v
    return closed

def last_progress(head, rest):
    """The latest dated `## Work log` entry, else `created:`. Not the file's last commit — bulk
    edits (renames, backfills, re-homing) touch hundreds of files and would hide real staleness."""
    dates = []
    if "## Work log" in rest:
        log = rest.split("## Work log", 1)[1]
        dates = re.findall(r"^\s*-\s*\**(\d{4}-\d{2}-\d{2})", log, re.M)
    cr = field(head, "created")
    if cr and re.match(r"\d{4}-\d{2}-\d{2}$", cr):
        dates.append(cr)
    return max(datetime.date.fromisoformat(d) for d in dates) if dates else None

def uncommitted(path):
    return bool(subprocess.run(["git", "status", "--porcelain", "--", path],
                               capture_output=True, text=True).stdout.strip())

fixed, merged_open, stale = [], [], []
for p in sorted(glob.glob("work/*.md")):
    head, rest = split(p)
    if head is None:
        continue
    ty, st, cl = field(head, "type"), field(head, "status"), field(head, "closed")
    slug = p[len("work/"):-3]
    if ty == "work-item.area" or st is None:
        continue

    # 1 — closed: dates
    if st in TERM and not cl:
        date = None if uncommitted(p) else close_date(p)
        date = date or TODAY.isoformat()
        fixed.append((slug, f"closed: {date}  (was missing)"))
        if FIX:
            open(p, "w", encoding="utf-8").write(head + f"\nclosed: {date}" + rest)
    elif st not in TERM and cl:
        fixed.append((slug, f"removed closed: {cl}  (status is {st})"))
        if FIX:
            head = re.sub(r"^closed:.*\n?", "", head, flags=re.M).rstrip("\n")
            open(p, "w", encoding="utf-8").write(head + rest)

    # 2 — merged PR on open work
    pr = field(head, "pr")
    is_url = bool(pr) and pr.startswith("http")
    if st in ("todo", "doing", "blocked") and pr and not OFFLINE and (is_url or CODE_REPO):
        cmd = ["gh", "pr", "view", pr, "--json", "state,mergedAt"]
        if not is_url:                                  # a bare number needs the repo named
            cmd += ["--repo", CODE_REPO]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            j = json.loads(r.stdout)
            if j.get("state") == "MERGED":
                merged = j["mergedAt"][:10]
                days = (TODAY - datetime.date.fromisoformat(merged)).days
                merged_open.append((slug, st, pr.rsplit("/", 1)[-1], merged, days))

    # 3 — stale doing
    if st == "doing" and ty != "work-item.feature":    # a Feature's progress is its children
        lc = last_progress(head, rest)
        if lc and (TODAY - lc).days > STALE_DAYS:
            stale.append((slug, lc.isoformat(), (TODAY - lc).days))

if QUIET and not (fixed or merged_open or stale):
    sys.exit(0)

print(f"closed: dates {'repaired' if FIX else 'to repair (run with --fix)'}  ({len(fixed)})")
for s, why in fixed:
    print(f"  {s}  —  {why}")
if not OFFLINE:
    print(f"\nPR merged, item still open  ({len(merged_open)})   the owner decides — merge is not always done")
    for s, st, n, merged, days in sorted(merged_open, key=lambda x: -x[4]):
        print(f"  {s}  —  #{n} merged {merged} ({days}d ago), status {st}")
print(f"\ndoing, no work-log entry for over {STALE_DAYS} days  ({len(stale)})   finished and never closed, or stuck and not blocked?")
for s, lc, days in sorted(stale, key=lambda x: -x[2]):
    print(f"  {s}  —  last entry {lc} ({days}d)")
