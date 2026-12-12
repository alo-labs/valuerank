#!/usr/bin/env python3
"""Screen every archived Arctic Shift response (run-1 as-*.json and repair-2 r2-as-*.json) for items that name
Ember or Muse Code AND carry a percentage. Prints counts and candidate ids; a human reads each candidate.
Read-only on archive/. Output goes to stdout (redirect to repair2/screen_candidates.tsv)."""
import glob, json, os, re, sys
STAGE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TERM = re.compile(r"\bember\b|\bmuse[\s-]*code\b", re.I)
PCT = re.compile(r"\d+(?:\.\d+)?\s*%")
files = sorted(glob.glob(f"{STAGE}/archive/as-*.json") + glob.glob(f"{STAGE}/archive/r2-as-*.json"))
seen, n_files, n_items, cands, termed = set(), 0, 0, [], 0
for f in files:
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception:
        continue
    if not isinstance(d, dict) or not isinstance(d.get("data"), list):
        continue
    n_files += 1
    for it in d["data"]:
        iid = it.get("id") or it.get("name")
        if iid in seen:
            continue
        seen.add(iid); n_items += 1
        text = " ".join(str(it.get(k) or "") for k in ("title", "selftext", "body"))
        if TERM.search(text):
            termed += 1
            if PCT.search(text):
                cands.append((iid, it.get("subreddit"), it.get("created_utc"), os.path.basename(f), text[:160].replace("\n", " ")))
print(f"#files_with_data_list\t{n_files}\n#unique_items\t{n_items}\n#items_with_term\t{termed}\n#items_with_term_and_percent\t{len(cands)}")
for c in cands:
    print("\t".join(str(x) for x in c))
