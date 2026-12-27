"""Parse an AI Coding Daily leaderboard table (page HTML or Livewire effects.html) into the row layout of the 2026-10-30 read.

    python3 -I parse_aicd.py [--layout 2026-12-27] <in.html> <out.json>

Treats the HTML as data only. One output row per <tr wire:key="row-N">; fields as in
research/2026-10-30-v5-recapture/third-party/aicd/leaderboard-allrows-parsed.json.

2026-11-26: the board's table gained columns. The 11-cell layout of the earlier reads (rank, model, total, cost, time, video,
age+harness, Laravel, React-TS, Bug Finding, Edge-case) is still parsed exactly as before. The 13-cell layout adds Python
Code Quality (after Bug Finding) and the consistency Penalty (last); those rows also carry "python" and "penalty".

2026-12-03: the 14-cell layout adds Improve-Speed (max 10) between Python Code Quality and Edge-case; those rows also carry
"speed". The 11- and 13-cell layouts are parsed exactly as before (the 2026-11-26 parsed files are reproduced byte for byte).

2026-12-27 (v3.14.0 refresh, adapted from the 2026-12-17 copy): the board reordered its project columns to
Laravel, React-TS, Python, Improve-Speed, Bug Fixing Test, Edge-case Testing, Penalty (thead on the captured
page verified; the previous order was Laravel, React-TS, Bug Finding, Python, Improve-Speed, Edge-case).
Pass ``--layout 2026-12-27`` to map cells in the new order. Field names are unchanged, so e.g. ``bug`` and
``python`` swap cells relative to a pre-reorder parse of the same page -- compare ``rawCells`` when diffing
across the reorder. Without the flag the parser behaves exactly as the template (2026-12-03 order).
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser


class Rows(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[dict] = []
        self.row: dict | None = None
        self.cell: list[str] | None = None
        self.cells: list[str] = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tr" and (attrs.get("wire:key") or "").startswith("row-"):
            self.row = {"familyId": attrs.get("data-model-family-id"), "links": [], "time": None, "timeTitle": None}
            self.cells = []
        elif self.row is not None and tag == "td":
            self.cell = []
        elif self.row is not None and tag == "a" and attrs.get("href"):
            self.row["links"].append(attrs["href"])
        elif self.row is not None and tag == "time":
            self.row["time"] = attrs.get("datetime")
            self.row["timeTitle"] = attrs.get("title")
        elif self.cell is not None and tag == "br":
            self.cell.append(" ")

    def handle_endtag(self, tag):
        if self.row is not None and tag == "td" and self.cell is not None:
            self.cells.append(re.sub(r"\s+", " ", "".join(self.cell)).strip())
            self.cell = None
        elif self.row is not None and tag == "tr":
            self.row["cells"] = self.cells
            self.rows.append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


def parse(text: str, reordered_cols: bool = False) -> list[dict]:
    parser = Rows()
    parser.reordered_cols = reordered_cols
    parser.feed(text)
    out = []
    for row in parser.rows:
        cells = row["cells"]
        model_url = next((link for link in row["links"] if "/model/" in link), None)
        video = next((link for link in row["links"] if "youtube" in link or "youtu.be" in link), None)
        # The cell is "<age> <harness>"; the age text is the <time> element's text.
        age_text = re.sub(r"\s+", " ", cells[6]).strip()
        m = re.match(r"^(.*?\bago)\s+(.*)$", age_text)
        if m:
            age, harness = m.group(1), m.group(2)
        else:
            age, harness = None, age_text
        wide = len(cells) >= 13  # 2026-11-26 layout: ... Bug Finding, Python, Edge-case, Penalty
        speed = len(cells) >= 14  # 2026-12-03 layout: ... Bug Finding, Python, Improve-Speed, Edge-case, Penalty
        # 2026-12-27 (v3.14.0 refresh) layout: the board reordered the project columns to
        # Laravel, React-TS, Python, Improve-Speed, Bug Fixing, Edge-case, Penalty (thead verified
        # on the captured page). That order is indistinguishable from the 2026-12-03 layout by cell
        # count, so it cannot be auto-detected per row; the caller passes --layout 2026-12-27 for
        # captures whose thead shows the new order (this capture). Raw cells are kept verbatim.
        reordered = getattr(parser, "reordered_cols", False)
        edge_at = 12 if speed else 11 if wide else 10
        if reordered and speed:
            entry = {"rank": cells[0], "model": cells[1], "total": cells[2], "cost": cells[3], "time": cells[4],
                     "tested": row["time"], "testedTitle": row["timeTitle"], "age": age, "harness": harness,
                     "laravel": cells[7], "react": cells[8], "python": cells[9], "speed": cells[10],
                     "bug": cells[11], "edge": cells[12], "penalty": cells[13]}
        else:
            entry = {"rank": cells[0], "model": cells[1], "total": cells[2], "cost": cells[3], "time": cells[4],
                     "tested": row["time"], "testedTitle": row["timeTitle"], "age": age, "harness": harness,
                     "laravel": cells[7] if len(cells) > 7 else None, "react": cells[8] if len(cells) > 8 else None,
                     "bug": cells[9] if len(cells) > 9 else None, "edge": cells[edge_at] if len(cells) > edge_at else None}
            if wide:
                entry["python"] = cells[10]
                if speed:
                    entry["speed"] = cells[11]
                entry["penalty"] = cells[13 if speed else 12]
        entry.update({"modelUrl": model_url, "video": video, "familyId": row["familyId"], "rawCells": cells})
        out.append(entry)
    return out


if __name__ == "__main__":
    _argv = sys.argv[1:]
    reordered = "--layout" in _argv and "2026-12-27" in _argv
    args = [a for i, a in enumerate(_argv) if a not in ("--layout", "2026-12-27")]
    rows = parse(open(args[0], encoding="utf-8").read(), reordered_cols=reordered)
    with open(args[1], "w", encoding="utf-8") as handle:
        json.dump(rows, handle, indent=1, ensure_ascii=False)
        handle.write("\n")
    print(f"{len(rows)} rows -> {args[1]}")
