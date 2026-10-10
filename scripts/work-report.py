#!/usr/bin/env python3
"""What happened and what is open, by area. Run from the brain root.

    python3 scripts/work-report.py                     the last 7 days, whole company
    python3 scripts/work-report.py --days 14
    python3 scripts/work-report.py --area sales-marketing
    python3 scripts/work-report.py --person "Jane Doe"

Reads the board the same way the Obsidian views do: every Task carries `area:` and, when it is
planned work, `feature:` (R1), and "closed in the window" reads `closed:` (R8). The
work-review skill turns this into the daily / weekly summary; the Bases views show the same
data live.
"""
import datetime, glob, re, sys
from collections import defaultdict

def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

DAYS = int(arg("--days", 7))
AREA = arg("--area")
PERSON = arg("--person")
SINCE = (datetime.date.today() - datetime.timedelta(days=DAYS)).isoformat()

def fm(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---(.*)$", raw, re.S)
    d = {}
    if m:
        for line in m.group(1).split("\n"):
            mm = re.match(r"^([a-z_]+):\s*(.*)$", line)
            if mm:
                d[mm.group(1)] = mm.group(2).strip().strip('"')
        d["_body"] = m.group(2)
    return d

def link(v):
    m = re.search(r"\[\[([^\]|#]+)", v or "")
    return m.group(1).strip() if m else None

items = {p[len("work/"):-3]: fm(p) for p in sorted(glob.glob("work/*.md"))}
title = lambda s: items.get(s, {}).get("title", s)

def area_of(slug):
    return link(items[slug].get("area"))

def feature_of(slug):
    return link(items[slug].get("feature"))

def blocker(body):
    for line in body.split("\n"):
        if re.search(r"on hold|blocked on|waiting on", line, re.I):
            return re.sub(r"^\s*-\s*", "", line).strip()[:110]
    return "(no blocker stated)"

rows = []
for slug, d in items.items():
    if d.get("type") not in ("work-item.task", "work-item.ticket"):
        continue
    a = area_of(slug)
    if AREA and a != AREA:
        continue
    if PERSON and PERSON not in (d.get("assignee") or ""):
        continue
    rows.append((slug, d, a))

def who(d):
    return (link(d.get("assignee")) or "unassigned").split(" ")[0]

def line(slug, d, extra=""):
    f = feature_of(slug)
    prio = f"P{d.get('priority', '?')}"
    return f"    {prio}  {title(slug)}  — {who(d)}" + (f"  · {title(f)}" if f else "") + (f"  · {extra}" if extra else "")

sections = [
    (f"Closed in the last {DAYS} days", lambda d: d.get("status") in ("done", "abandoned") and (d.get("closed") or "") >= SINCE,
     lambda s, d: d.get("status") if d.get("status") == "abandoned" else ""),
    ("Doing", lambda d: d.get("status") == "doing", lambda s, d: ""),
    ("P1 waiting", lambda d: d.get("status") == "todo" and d.get("priority") == "1", lambda s, d: ""),
    ("Blocked", lambda d: d.get("status") == "blocked", lambda s, d: blocker(d.get("_body", ""))),
    (f"New in the last {DAYS} days", lambda d: (d.get("created") or "") >= SINCE and d.get("status") not in ("done", "abandoned"),
     lambda s, d: d.get("type", "").split(".")[-1]),
]

scope = " · ".join(x for x in [f"area {AREA}" if AREA else "", PERSON or ""] if x) or "whole company"
print(f"Work report — {scope} — since {SINCE}\n")
for name, pred, extra in sections:
    hits = [(s, d, a) for s, d, a in rows if pred(d)]
    print(f"{name}  ({len(hits)})")
    by_area = defaultdict(list)
    for s, d, a in hits:
        by_area[title(a) if a else "— no area"].append((s, d))
    for a in sorted(by_area):
        print(f"  {a}")
        for s, d in sorted(by_area[a], key=lambda x: (x[1].get("priority", "9"), title(x[0]))):
            print(line(s, d, extra(s, d)))
    print()
