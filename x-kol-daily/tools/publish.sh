#!/usr/bin/env bash
# Commit and push only x-kol-daily changes.
# Usage: publish.sh [YYYY-MM-DD] [--dry-run]
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
DATE="${1:-$(TZ=Asia/Shanghai date +%F)}"
DRY_RUN=0
for arg in "$@"; do
  [ "$arg" = "--dry-run" ] && DRY_RUN=1
done
case "$DATE" in
  --*) DATE="$(TZ=Asia/Shanghai date +%F)" ;;
esac

export GIT_TERMINAL_PROMPT=0

cd "$REPO_DIR" || { echo "publish: repo not found: $REPO_DIR" >&2; exit 1; }
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "publish: not a git repo" >&2; exit 1; }

git add -- x-kol-daily || { echo "publish: git add failed" >&2; exit 1; }
STAGED="$(git diff --cached --name-only -- x-kol-daily | wc -l | tr -d ' ')"
if [ "$STAGED" -gt 0 ]; then
  echo "publish: staged $STAGED file(s)"
  if [ "$DRY_RUN" -eq 0 ]; then
    git commit -F - -- x-kol-daily <<EOF
chore(x-kol-daily): update daily report $DATE

Co-authored-by: CommandCodeBot <noreply@commandcode.ai>
EOF
    [ $? -eq 0 ] || { echo "publish: commit failed" >&2; exit 1; }
  else
    echo "publish: dry-run, skip commit"
    exit 0
  fi
else
  echo "publish: no new changes under x-kol-daily"
fi

UPSTREAM="$(git rev-parse --abbrev-ref --symbolic-full-name '@{u}' 2>/dev/null || true)"
if [ -z "$UPSTREAM" ]; then
  echo "publish: no upstream configured, skip push" >&2
  exit 0
fi

AHEAD="$(git rev-list --count '@{u}..HEAD' 2>/dev/null || echo 0)"
if [ "$AHEAD" -eq 0 ]; then
  echo "publish: already up to date with $UPSTREAM"
  exit 0
fi

for attempt in 1 2 3; do
  echo "publish: push attempt $attempt ($AHEAD commit(s) ahead of $UPSTREAM)"
  if git push; then
    echo "publish: pushed to $UPSTREAM"
    exit 0
  fi
  if [ "$attempt" -lt 3 ]; then
    sleep $((attempt * 10))
  fi
done

echo "publish: push failed after 3 attempts; local commit kept for next run" >&2
exit 1
