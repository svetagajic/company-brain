#!/usr/bin/env bash
# SessionStart hook: is a brain-sleep due? Prints one instruction for Claude when the last
# `sleep:` commit is older than BRAIN_SLEEP_HOURS (default 12); prints nothing otherwise.
# Git history is the clock: every sleep ends in a `sleep: …` commit (empty when clean), and
# Obsidian Git pulls teammates' commits, so once anyone sleeps the reminder goes quiet for all.
# work-review is not reminded: the board owner runs it by hand on a fixed weekday.
set -uo pipefail

BRAIN="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
[ -d "$BRAIN/.git" ] || exit 0

HOURS="${BRAIN_SLEEP_HOURS:-12}"
LAST="$(git -C "$BRAIN" log -1 --format='%ct|%an|%cd' --date=format:'%a %d %b %H:%M' \
        -E --grep='^sleep:' 2>/dev/null)"
NOW="$(date +%s)"

if [ -z "$LAST" ]; then
  AGE="never"; SAY="has never had a sleep"
else
  TS="${LAST%%|*}"; REST="${LAST#*|}"; WHO="${REST%%|*}"; WHEN="${REST#*|}"
  H=$(( (NOW - TS) / 3600 ))
  [ "$H" -lt "$HOURS" ] && exit 0
  AGE="$H hours ago ($WHEN, by $WHO)"; SAY="hasn't had a sleep in $H hours"
fi

cat <<MSG
brain: the last brain-sleep was $AGE, more than ${HOURS}h. After you have answered the
user's first request, offer ONCE to run the brain-sleep skill, e.g. "The brain $SAY. Run it
now? About 2 minutes." Never run it unasked. If they decline, do not ask again this session.
MSG
