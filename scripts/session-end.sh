#!/usr/bin/env bash
# Stop-hook companion: report brain conformance, then save the brain.
# Safe to run from anywhere; no-ops quietly if the brain isn't present.
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRAIN="$(dirname "$HERE")"
[ -d "$BRAIN/work" ] || exit 0

# 1. Verification — scripts own this, not skills.
if [ -f "$BRAIN/scripts/check-brain.py" ]; then
  # The SUMMARY block, however many lines it grows to — a fixed `tail -3` once dropped the
  # C line and hid every work-item failure.
  OUT="$(cd "$BRAIN" && python3 scripts/check-brain.py 2>&1 | sed -n '/^SUMMARY/,$p')"
  # A tripwire that is always on is off. B1 (broken links) and B3 (stubs) have a non-zero
  # steady state BY DESIGN: CLAUDE.md encourages forward references, and a stub is a marked
  # intention. brain-sleep reports those; this hook alerts only on unambiguous breakage.
  FAILS="$(printf '%s\n' "$OUT" | grep -oE '\b(C|B|SA|S|RT)[0-9]+=[0-9]+' | grep -v '=0$' | grep -vE '^B[13]=' | tr '\n' ' ')"
  if [ -n "$FAILS" ]; then
    # As a systemMessage, so the person sees it: a Stop hook's plain stdout stays in the
    # transcript and reaches no one. Stdout carries nothing else.
    python3 -c 'import json,sys; print(json.dumps({"systemMessage": sys.argv[1]}))' \
      "brain: conformance failures — ${FAILS% }. Run the brain-sleep skill, or: python3 scripts/check-brain.py (from the brain)."
  fi
fi

# 2. closed: dates (R8) — offline, silent unless it repaired something. People close tasks in
#    Obsidian and skip the date; this fills it from git so the "recently closed" views are right.
if [ -f "$BRAIN/scripts/reconcile-work.py" ]; then
  (cd "$BRAIN" && python3 scripts/reconcile-work.py --fix --offline --quiet >/dev/null 2>&1) || true
fi

# 3. Never leave brain edits uncommitted at the end of a turn.
[ -x "$BRAIN/scripts/autosave.sh" ] && "$BRAIN/scripts/autosave.sh" || true
