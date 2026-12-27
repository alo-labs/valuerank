"""Parse an AI Coding Daily leaderboard table (page HTML or Livewire effects.html) into the row layout of the 2026-10-30 read.

    python3 -I parse_aicd.py [--layout 2026-12-27] <in.html> <out.json>

Treats the HTML as data only. One output row per <tr wire:key="row-N">; fields as in
research/2026-10-30-v5-recapture/third-party/aicd/leaderboard-allrows-parsed.json.

2026-11-26: the board's table gained columns. The 11-cell layout of the earlier reads (rank, model, total, cost, time, video,
age+harness, Laravel, React-TS, Bug Finding, Edge-case) is still parsed exactly as before. The 13-cell layout adds Python
Code Quality (after Bug Finding) and the consistency Penalty (last); those rows also carry "python" and "penalty".

2026-12-03: the 14-cell layout adds Improve-Speed (max 10) between Python Code Quality and Edge-case; those rows also carry
"speed". The 11- and 13-cell layouts are parsed exactly as before (the 2026-11-26 parsed files are reproduced byte for byte).

2026-12-27 (v3.14.0 refresh, WBS 1.5 / E376): the board reordered its project columns to
Laravel, React-TS, Python, Improve-Speed, Bug Fixing Test, Edge-case Testing, Penalty (previous order:
Laravel, React-TS, Bug Finding, Python, Improve-Speed, Edge-case). The five O236 columns (Laravel,
React-TS, Python, Improve-Speed, Edge-case) are now bound by <thead> header text, not position, in both
layout branches, so the result is correct whichever order the HTML has and --layout is no longer needed
(it is still accepted for compatibility and has no effect when a thead is present). Every other project
column is recorded per row as "excludedProjects": [{"header": <thead text>, "value": <cell>}, ...]
(today "Bug Fixing Test" / previously "Bug Finding Test"). The excluded bug column's cell is also kept
in the legacy "bug" field so the output shape is unchanged for existing consumers. If a <thead> is
present but any of the five O236 headers is missing, parsing fails with ValueError. Only headerless
HTML falls back to the pre-reorder positional layout, with no excludedProjects to record. Raw cells
are kept verbatim in "rawCells".
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser

# The five O236 project columns (O236: Laravel 10 + React-TS 10 + Python 20 +
# Improve-Speed 20 + Edge-case 20 = 80 points), matched by header-text prefix.
O236_HEADERS = {
    "laravel": "Laravel",
    "react": "React-TS",
    "python": "Python",
    "speed": "Improve-Speed",
    "edge": "Edge-case",
}


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


class Rows(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[dict] = []
        self.row: dict | None = None
        self.cell: list[str] | None = None
        self.cells: list[str] = []
        self.in_thead = False
        self.header_cell: list[str] | None = None
        self.header_row: list[str] = []
        self.header_rows: list[list[str]] = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "thead":
            self.in_thead = True
        elif self.in_thead and tag == "th":
            self.header_cell = []
        elif self.in_thead and tag == "br" and self.header_cell is not None:
            self.header_cell.append(" ")
        elif tag == "tr" and (attrs.get("wire:key") or "").startswith("row-"):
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
        if self.in_thead and tag == "th" and self.header_cell is not None:
            self.header_row.append(_clean("".join(self.header_cell)))
            self.header_cell = None
        elif self.in_thead and tag == "tr":
            self.header_rows.append(self.header_row)
            self.header_row = []
        elif self.in_thead and tag == "thead":
            self.in_thead = False
        elif self.row is not None and tag == "td" and self.cell is not None:
            self.cells.append(_clean("".join(self.cell)))
            self.cell = None
        elif self.row is not None and tag == "tr":
            self.row["cells"] = self.cells
            self.rows.append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.header_cell is not None:
            self.header_cell.append(data)
        elif self.cell is not None:
            self.cell.append(data)


def _project_columns(header_rows):
    """Return (project header texts in cell order, {field: project index}).

    The project columns are the <th> cells of the header row that follows the
    colspan "Points per project" banner (the last header row); with a single
    header row they are that row's cells after the seven fixed columns. Raises
    ValueError if any of the five O236 headers is missing.
    """
    if not header_rows:
        return [], {}
    row = header_rows[-1]
    if "Points per project" in header_rows[0]:
        projects = row
    else:
        projects = row[7:]
        if projects and projects[-1].startswith("Penalty"):
            projects = projects[:-1]
    index = {}
    for field, prefix in O236_HEADERS.items():
        matches = [i for i, header in enumerate(projects) if header.startswith(prefix)]
        if len(matches) != 1:
            raise ValueError(
                f"missing O236 project header {prefix!r} in <thead> project headers {projects!r} "
                f"(field {field!r} matched {len(matches)})"
            )
        index[field] = matches[0]
    return projects, index


def parse(text: str, reordered_cols: bool = False) -> list[dict]:
    parser = Rows()
    parser.reordered_cols = reordered_cols
    parser.feed(text)
    parser.close()
    # Header binding (WBS 1.5): when a <thead> is present the five O236 columns
    # bind by header text, whichever order the board uses; --layout is then
    # ignored. Headerless HTML keeps the legacy positional layouts below.
    has_header = bool(parser.header_rows)
    projects, o236_index = _project_columns(parser.header_rows) if has_header else ([], {})
    bound = set(o236_index.values())
    excluded = [i for i in range(len(projects)) if i not in bound]
    out = []
    for row in parser.rows:
        cells = row["cells"]
        model_url = next((link for link in row["links"] if "/model/" in link), None)
        video = next((link for link in row["links"] if "youtube" in link or "youtu.be" in link), None)
        # The cell is "<age> <harness>"; the age text is the <time> element's text.
        age_text = _clean(cells[6])
        m = re.match(r"^(.*?\bago)\s+(.*)$", age_text)
        if m:
            age, harness = m.group(1), m.group(2)
        else:
            age, harness = None, age_text
        if has_header:
            # Project cells start after the seven fixed columns; the penalty
            # is the last cell. Every non-O236 project column is excluded.
            def project(field):
                i = 7 + o236_index[field]
                return cells[i] if i < len(cells) else None

            bug = None
            excluded_projects = []
            for i in excluded:
                cell_index = 7 + i
                value = cells[cell_index] if cell_index < len(cells) else None
                excluded_projects.append({"header": projects[i], "value": value})
                if projects[i].lower().startswith("bug") and bug is None:
                    bug = value
            entry = {"rank": cells[0], "model": cells[1], "total": cells[2], "cost": cells[3], "time": cells[4],
                     "tested": row["time"], "testedTitle": row["timeTitle"], "age": age, "harness": harness,
                     "laravel": project("laravel"), "react": project("react"), "python": project("python"),
                     "speed": project("speed"), "bug": bug, "edge": project("edge"),
                     "penalty": cells[-1] if cells else None, "excludedProjects": excluded_projects}
        else:
            wide = len(cells) >= 13  # 2026-11-26 layout: ... Bug Finding, Python, Edge-case, Penalty
            speed = len(cells) >= 14  # 2026-12-03 layout: ... Bug Finding, Python, Improve-Speed, Edge-case, Penalty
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
            entry["excludedProjects"] = []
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
