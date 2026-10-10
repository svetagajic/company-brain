#!/usr/bin/env python3
"""What exists in the brain: one line per page. Run from the brain root.

    python3 scripts/catalog.py                    every document, subject, feature, area and sales page
    python3 scripts/catalog.py northwind email    pages matching ALL the words (slug/title/tags/summary)
    python3 scripts/catalog.py --type spec        one kind: spec | notes | sop | hub | subject | feature | area
                                                  | account | contact      (sales knowledge: --tag sales)
    python3 scripts/catalog.py --tag northwind    pages carrying a tag

Read this BEFORE answering a question or designing something new (the brain-query and
brain-ingest skills do): it is how Claude knows what the brain already holds before it searches.
It is generated from the pages every time, so it cannot go stale — the job the hand-kept
index.md was meant to do (Karpathy's LLM Wiki: "the LLM reads the index first").
Tasks and tickets are not listed: the board and scripts/work-report.py cover them. Sales contacts
are listed only with --type contact (they run into the hundreds); their account lists them.
"""
import argparse, glob, os, re

KINDS = {
    "spec": "document.spec", "notes": "document.notes", "sop": "document.sop",
    "hub": "document.hub", "subject": "subject.", "feature": "work-item.feature",
    "area": "work-item.area", "account": "sales.account", "contact": "sales.contact",
}
ORDER = ["document.hub", "document.spec", "document.sop", "document.notes",
         "subject.person", "subject.partner", "subject.merchant",
         "work-item.area", "work-item.feature",
         "sales.account", "sales.contact"]


def read(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.S)
    fm, body = (m.group(1), m.group(2)) if m else ("", raw)
    d = {}
    lines = fm.split("\n")
    for i, line in enumerate(lines):
        mm = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if not mm:
            continue
        k, v = mm.group(1), mm.group(2).strip()
        if k == "tags" and not v:                       # block list: "tags:\n  - x"
            items, j = [], i + 1
            while j < len(lines) and re.match(r"^\s+-\s", lines[j]):
                items.append(lines[j].split("-", 1)[1].strip()); j += 1
            v = "[" + ", ".join(items) + "]"
        d[k] = v.strip('"')
    return d, body


def summary(body):
    """First real sentence of the body: skip the H1, callouts, headings, tables, code, embeds.
    Pages wrap at ~100 columns, so a paragraph's lines are joined before cutting the sentence."""
    in_code, para = False, []
    for line in body.split("\n") + [""]:
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code; continue
        if in_code:
            continue
        skip = s.startswith(("#", ">", "|", "!", "<", "---", "*Part of"))
        if not s or skip:
            if para:
                text = clean(" ".join(para))
                if len(text) >= 12:
                    cut = re.split(r"(?<=[.!?])\s", text, maxsplit=1)[0]
                    return (cut[:157] + "…") if len(cut) > 160 else cut
                para = []
            continue
        para.append(s)
    return ""


def clean(s):
    s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)      # [[slug|Alias]] -> Alias
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)                  # [[slug]] -> slug
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)             # [text](url) -> text
    return re.sub(r"[*_`]", "", s).lstrip("-• ").strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words", nargs="*", help="keep pages matching all of these words")
    ap.add_argument("--type", choices=sorted(KINDS), help="one kind of page")
    ap.add_argument("--tag", help="pages carrying this tag")
    a = ap.parse_args()

    paths = (glob.glob("documents/*.md") + glob.glob("subjects/*.md") + glob.glob("work/*.md")
             + glob.glob("sales/**/*.md", recursive=True))
    rows = []
    for p in sorted(paths):
        d, body = read(p)
        ty = d.get("type", "")
        if p.startswith("work/") and ty not in ("work-item.feature", "work-item.area"):
            continue
        if ty == "sales.contact" and a.type != "contact":
            continue
        if a.type and not ty.startswith(KINDS[a.type]):
            continue
        tags = [t.strip().strip("\"'") for t in d.get("tags", "").strip("[]").split(",") if t.strip()]
        if a.tag and a.tag not in tags:
            continue
        slug = os.path.basename(p)[:-3]
        title = d.get("title") or slug
        summ = summary(body)
        hay = " ".join([slug, title, " ".join(tags), summ]).lower()
        if any(w.lower() not in hay for w in a.words):
            continue
        rows.append((ty, slug, title, tags, summ, d.get("status", "") or d.get("stage", "")))

    if not rows:
        print("catalog: nothing matches — the brain may not know this yet.")
        return
    rank = {t: i for i, t in enumerate(ORDER)}
    rows.sort(key=lambda r: (rank.get(r[0], 99), r[1]))
    cur = None
    for ty, slug, title, tags, summ, st in rows:
        if ty != cur:
            n = sum(1 for r in rows if r[0] == ty)
            print(f"\n## {ty or '(no type)'}  ({n})")
            cur = ty
        extra = f" [{st}]" if st else ""
        tg = f"  #{' #'.join(tags)}" if tags else ""
        print(f"- [[{slug}]] {title}{extra}{tg}" + (f" — {summ}" if summ else ""))
    print(f"\n{len(rows)} pages.")


if __name__ == "__main__":
    main()
