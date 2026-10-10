#!/usr/bin/env python3
"""Rename a brain page and rewrite every reference to it. Run from the brain root.

    python3 scripts/rename-page.py <old-slug> <new-slug> [--title "New Title"] [--dry-run]

Rewrites, across every .md in the vault:
  - `[[old-slug]]`            -> `[[new-slug]]`
  - `[[old-slug|Alias]]`      -> `[[new-slug|Alias]]`
  - `[[old-slug#Heading]]`    -> `[[new-slug#Heading]]`
  - `area: "[[old-slug]]"` / `feature: "[[old-slug]]"` -> the new slug   (same wikilink rule)
"""
import os, re, sys, glob, subprocess

args = [a for a in sys.argv[1:] if not a.startswith("--")]
flags = {a for a in sys.argv[1:] if a.startswith("--")}
if len(args) < 2:
    sys.exit(__doc__)
old, new = args[0], args[1]
dry = "--dry-run" in flags
new_title = None
if "--title" in sys.argv:
    new_title = sys.argv[sys.argv.index("--title") + 1]

# locate the file
matches = [p for p in glob.glob("**/*.md", recursive=True)
           if os.path.splitext(os.path.basename(p))[0] == old and ".obsidian" not in p]
if len(matches) != 1:
    sys.exit(f"expected exactly 1 file named {old}.md, found {len(matches)}: {matches}")
src = matches[0]
dst = os.path.join(os.path.dirname(src), new + ".md")
if os.path.exists(dst):
    sys.exit(f"refusing to overwrite existing {dst}")

# a wikilink to `old`, preserving any |alias or #heading tail
pat = re.compile(r"\[\[" + re.escape(old) + r"(?=[\]|#])")
touched = []
for p in sorted(glob.glob("**/*.md", recursive=True)):
    if ".obsidian" in p:
        continue
    raw = open(p, encoding="utf-8").read()
    out = pat.sub("[[" + new, raw)
    if out != raw:
        n = len(pat.findall(raw))
        touched.append((p, n))
        if not dry:
            open(p, "w", encoding="utf-8").write(out)

# retitle if asked
if new_title and not dry:
    raw = open(src, encoding="utf-8").read()
    raw = re.sub(r'^(title:\s*).*$', lambda m: m.group(1) + f'"{new_title}"', raw, count=1, flags=re.M)
    raw = re.sub(r'^#\s+.*$', "# " + new_title, raw, count=1, flags=re.M)
    open(src, "w", encoding="utf-8").write(raw)

print(f"{'[dry-run] ' if dry else ''}{src}  ->  {dst}")
if new_title:
    print(f"  title -> {new_title!r}")
print(f"  references rewritten in {len(touched)} file(s), {sum(n for _, n in touched)} link(s):")
for p, n in touched:
    print(f"    {n:>3}  {p}")
if not dry:
    subprocess.run(["git", "mv", src, dst], check=True)
    print("  git mv done")
