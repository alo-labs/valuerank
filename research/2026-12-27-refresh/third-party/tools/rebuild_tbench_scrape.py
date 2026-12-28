"""Rebuild the tbench.ai 4.1 scrape file from the saved rendered rows (WBS 3-0).

Writes tbench/tbench-scrape-2026-12-26.json in the 7-cell-header shape
valuerank.build_tb4 expects: ``rows`` is the header plus the 63 rendered
rows from tbench/rendered-v41-rows.txt (pipe-separated cells, one row per
line), ``scrapedAt`` / ``finalUrl`` are the rendered capture's values, and
``captureMethod`` states the rebuild and names the rendered rows file's
full sha256. Deterministic: two runs are byte-identical.

Run: python3 -I research/2026-12-27-refresh/third-party/tools/rebuild_tbench_scrape.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
TBENCH_DIR = TOOLS_DIR.parent / "tbench"
RENDERED = TBENCH_DIR / "rendered-v41-rows.txt"
OUTPUT = TBENCH_DIR / "tbench-scrape-2026-12-26.json"

HEADER = ["RANK", "MODEL", "AGENT", "RESOLUTION RATE", "RELEASE DATE", "TOKENS", "COST"]


def main() -> int:
    raw = RENDERED.read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest()
    rows = [HEADER]
    for line in raw.decode("utf-8").splitlines():
        if not line:
            continue
        cells = line.split("|")
        if len(cells) != 7:
            raise ValueError(f"rendered row has {len(cells)} cells, expected 7: {line!r}")
        rows.append(cells)
    document = {
        "rows": rows,
        "scrapedAt": "2026-12-26T23:20:35.777Z",
        "finalUrl": "https://www.tbench.ai/?version=4.1",
        "captureMethod": (
            "rebuilt from the saved rendered rows in rendered-v41-rows.txt "
            f"(sha256 {sha256}); the rendered scrape JSON itself stayed in the page"
        ),
    }
    OUTPUT.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT} rows={len(rows) - 1} rendered_sha256={sha256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
