#!/bin/bash
# Repair run 2, step 1 (v2): Arctic Shift weekly grid for one subreddit.
# usage: grid_arctic_shift.sh <subreddit>
# Order: kind outer (posts-title, posts-selftext, comments-body), then window, then term; posts are complete before comments.
# Windows: nine one-week after/before slices from 2026-10-13. The last slice runs to 2026-12-13 (exclusive) so 2026-12-12 is included (5 days).
# Terms: Ember, "Muse Code", weekly. limit=25 (at-limit-25 flagged when a window returns 25 items; not paginated).
# Spacing: 5 s before every call. A failed call (non-200, or 200 with an error body) is retried after 20 s and 45 s (3 tries in total).
# Resumable: a key (subreddit, kind, term, after, before) already OK in arctic_shift_grid.tsv is skipped.
# Every 200 response goes through arch.sh (raw bytes archived, MANIFEST.tsv appended); non-200 failures are logged by arch.sh to not-reached.tsv; 200-with-error bodies are logged here as ERR-BODY.
# No cookies, tokens or credentials are used or written.
set -u
SUB="$1"
STAGE="/Users/shafqat/projects/scratch/vr-muse/research/2026-12-12-muse-code-four-stage/stage3"
ARCH="/Users/shafqat/projects/scratch/bin/arch.sh"
LOG="$STAGE/repair2/arctic_shift_grid.tsv"
BASE="https://arctic-shift.photon-reddit.com/api"
[ -f "$LOG" ] || printf "utc\tsubreddit\tkind\tterm\tafter\tbefore\tstatus\tbytes\titems\tnote\tarchive\n" > "$LOG"

WINDOWS="2026-10-13:2026-10-20 2026-10-20:2026-10-27 2026-10-27:2026-11-03 2026-11-03:2026-11-10 2026-11-10:2026-11-17 2026-11-17:2026-11-24 2026-11-24:2026-12-01 2026-12-01:2026-12-08 2026-12-08:2026-12-13"
TERMS="Ember:ember Muse%20Code:musecode weekly:weekly"
KINDS="${KINDS:-posts-title posts-selftext comments-body}"  # override via env: posts first, comments in a second pass

# fetch <name> <url>: one archived call. Prints item count on success (0 = OK, empty).
# Returns 1 if arch.sh failed (non-200), 3 if the body is not a data list (error body).
fetch() {
  "$ARCH" "$STAGE" "$1" "$2" >/dev/null 2>&1 || return 1
  python3 - "$STAGE/archive/$1" <<'PY'
import json, sys
try:
    d = json.load(open(sys.argv[1], encoding="utf-8"))
except Exception:
    sys.exit(3)
if not isinstance(d, dict) or d.get("error") or not isinstance(d.get("data"), list):
    sys.exit(3)
print(len(d["data"]))
PY
}

ok=0; fail=0; skip=0; with_items=0
for K in $KINDS; do
  for W in $WINDOWS; do
    A="${W%%:*}"; B="${W##*:}"
    for T in $TERMS; do
      Q="${T%%:*}"; SLUG="${T##*:}"
      case "$K" in
        posts-selftext) EP="posts/search";    FIELD="selftext" ;;
        posts-title)    EP="posts/search";    FIELD="title" ;;
        comments-body)  EP="comments/search"; FIELD="body" ;;
      esac
      if awk -F'\t' -v s="$SUB" -v k="$K" -v t="$SLUG" -v a="$A" -v b="$B" '$2==s && $3==k && $4==t && $5==a && $6==b && $7=="OK"{f=1} END{exit !f}' "$LOG"; then
        skip=$((skip+1)); continue
      fi
      URL="$BASE/$EP?subreddit=$SUB&$FIELD=$Q&after=$A&before=$B&limit=25"
      NAME="r2-as-$SUB-$K-$SLUG-$(echo "$A" | tr -d -).json"
      NOTE=""
      sleep 5
      ITEMS=$(fetch "$NAME" "$URL"); RC=$?
      for WAIT in 20 45; do
        [ $RC -eq 0 ] && break
        [ $RC -eq 3 ] && printf "%s\t%s\tERR-BODY\t\t\n" "$URL" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$STAGE/not-reached.tsv"
        sleep "$WAIT"
        ITEMS=$(fetch "$NAME" "$URL"); RC=$?
        NOTE="retry-after-${WAIT}s"
      done
      if [ $RC -eq 0 ]; then
        STATUS="OK"; ok=$((ok+1))
        BYTES=$(wc -c < "$STAGE/archive/$NAME" | tr -d ' ')
        [ "$ITEMS" -gt 0 ] 2>/dev/null && with_items=$((with_items+1))
        [ "$ITEMS" = "25" ] && NOTE="${NOTE:+$NOTE;}at-limit-25"
      else
        [ $RC -eq 3 ] && printf "%s\t%s\tERR-BODY\t\t\n" "$URL" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$STAGE/not-reached.tsv"
        STATUS="FAIL"; fail=$((fail+1)); BYTES=0; ITEMS="-"; NAME="-"
      fi
      TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
      printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" "$TS" "$SUB" "$K" "$SLUG" "$A" "$B" "$STATUS" "$BYTES" "$ITEMS" "$NOTE" "archive/$NAME" >> "$LOG"
      printf -- "- %s r2 grid | %s | %s | window %s..%s | limit=25 | %s | items=%s | %s\n" "$TS" "$SUB" "$K" "$A" "$B" "$STATUS" "$ITEMS" "$URL" >> "$STAGE/queries.md"
    done
  done
done
echo "subreddit=$SUB ok=$ok fail=$fail skipped_done=$skip calls_with_items=$with_items"
