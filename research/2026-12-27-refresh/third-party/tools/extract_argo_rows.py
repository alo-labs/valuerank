"""Extract Argo-Bench's leaderboard rows from the captured data chunk into rows.json (O231).

    Adapted from research/2026-12-17-ember-1-1-admission/third-party/tools/extract_argo_rows.py (same method; data-chunk selection hardened).
    python3 -I research/2026-12-27-refresh/third-party/tools/extract_argo_rows.py [argo-dir]
"""

import json
import re
from pathlib import Path

import sys
HERE = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent / "argo"
EFFORTS = {"low": "low", "medium": "medium", "high": "high", "xhigh": "xhigh"}  # "default" is no cohort effort
SETTINGS = {"low": "Low", "medium": "Medium", "high": "High", "xhigh": "Extra high"}


def main() -> None:
    capture = json.loads((HERE / "capture.json").read_text())
    # the data chunk is the one carrying the JSON.parse('[{"id"...}]') literal; find it by content
    chunk = None; text = None
    for item in capture["files"]:
        if not item["file"].endswith(".js"):
            continue
        cand = (HERE / item["file"]).read_text()
        if "JSON.parse(" in cand and '[{"id"' in cand:
            chunk, text = item, cand; break
    if chunk is None:
        raise SystemExit("no Argo data chunk (JSON.parse literal) among captured .js files")
    literal = re.search(r"JSON\.parse\('(\[\{\"id\".*?\}\])'\)", text, re.S).group(1)
    models = json.loads(literal.encode().decode("unicode_escape") if "\\u" in literal else literal)
    updated = re.findall(r"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d", text)
    rows = []
    for model in models:
        for rung in model["rungs"]:
            if rung["effort"] not in EFFORTS:
                continue
            rows.append({"model": model["name"], "id": model["id"], "effort": EFFORTS[rung["effort"]], "setting": SETTINGS[rung["effort"]],
                         "score": round(rung["score"], 4), "solved": round(rung["solved"], 4), "cost": rung["cost"], "n": rung["n"]})
    out = {"source": f"{chunk['url']} (sha256 {chunk['sha256'][:12]}, fetched {chunk.get('fetched_at_utc') or chunk.get('fetchedAt')})",
           "capturedAt": chunk.get("fetched_at_utc") or chunk.get("fetchedAt"), "boardUpdated": updated[0][:10] if updated else None,
           "updatedBasis": f"the board data's own update time {updated[0]} (v1.4.3; the changelog dates it Nov 2026)" if updated else "v1.4.3, Nov 2026",
           "models": len(models), "rows": rows}
    (HERE / "rows.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(len(models), "models,", len(rows), "rows; updated", out["boardUpdated"])


if __name__ == "__main__":
    main()
