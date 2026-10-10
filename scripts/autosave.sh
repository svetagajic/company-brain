#!/usr/bin/env bash
# Auto-commit + push the brain at the end of a Claude Code session.
# Called from the Claude Code `Stop` hook (scripts/session-end.sh, wired in the brain's
# .claude/settings.json; a code repo that clones the brain inside it can wire it the same way).
# Safe to run from anywhere and on any machine: it no-ops cleanly if the brain repo or its
# remote isn't present, and never blocks or fails the session.
set -uo pipefail

# The brain is this script's parent folder — true whether Claude runs from the code repo
# (brain/ cloned inside it) or from the brain itself. Deriving it from CLAUDE_PROJECT_DIR
# assumed the first case and silently no-op'd in the second.
BRAIN="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Bail quietly unless this is a real brain checkout with a remote.
[ -d "$BRAIN/.git" ] || exit 0
cd "$BRAIN" || exit 0
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0
git remote get-url origin >/dev/null 2>&1 || exit 0

# Commit any pending edits (Claude's or yours), then sync with the shared remote.
if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -q -m "brain: session autosave $(date +%Y-%m-%dT%H:%M)" || exit 0
fi
git pull --rebase --autostash -q 2>/dev/null || exit 0
git push -q 2>/dev/null || exit 0
