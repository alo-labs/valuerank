"""WBS 3a apply script: merge this release's leaf searches into data/leaf_evidence.json.

    python3 -I research/2026-12-27-refresh/coverage/apply_leaf_evidence.py [--data-dir PATH]

Idempotent: entries are keyed (modelId, leaf); an entry already present with identical content is kept,
a differing entry for the same pair is replaced (this release's search supersedes), and the result is
written with the same formatting as data/leaf_evidence.json (indent 2). Running it twice leaves the file
byte-identical. It touches only the "searches" list; the sourceRegistry, cognitionCapture and supplements
are unchanged (no candidate was registered: every open-web candidate was rejected, see open-web-search.md;
3d's Cognition capture and supplements stay intact).

Paths are repo-relative and resolved from this file, so it runs from any cwd. --data-dir exists for the
scratch-copy proof (the brief's acceptance: proven in a scratch copy and discarded).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load_searches(path: Path) -> list[dict]:
    doc = json.loads(path.read_text())
    searches = doc["searches"] if isinstance(doc, dict) else doc
    for s in searches:
        assert s["searchedOn"] >= "2026-12-27", s
        assert s.get("openWeb", {}).get("queries"), s
        for c in s["openWeb"].get("candidates", []):
            assert c.get("resolution") in ("register", "reject") and c.get("reason"), c
    return searches


def merge(existing: list[dict], new: list[dict]) -> tuple[list[dict], dict]:
    by_key = {(s["modelId"], s["leaf"]): s for s in existing}
    added, replaced, kept = [], [], []
    for s in new:
        key = (s["modelId"], s["leaf"])
        if key not in by_key:
            by_key[key] = s
            added.append(key)
        elif by_key[key] == s:
            kept.append(key)
        else:
            by_key[key] = s
            replaced.append(key)
    # preserve the existing order, append newly added at the end in leaf-searches order
    out, seen = [], set()
    for s in existing:
        key = (s["modelId"], s["leaf"])
        out.append(by_key[key]); seen.add(key)
    for s in new:
        key = (s["modelId"], s["leaf"])
        if key not in seen:
            out.append(by_key[key]); seen.add(key)
    return out, {"added": sorted(added), "replaced": sorted(replaced), "keptIdentical": sorted(kept)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=str(ROOT / "data"), help="directory holding leaf_evidence.json")
    args = ap.parse_args()
    data_dir = Path(args.data_dir)
    target = data_dir / "leaf_evidence.json"
    document = json.loads(target.read_text())
    new = load_searches(HERE / "leaf-searches.json")
    merged, report = merge(document.get("searches", []), new)
    document["searches"] = merged
    text = json.dumps(document, indent=2, ensure_ascii=False) + "\n"
    target.write_text(text)
    print(json.dumps({"target": str(target), "searchesBefore": len(document["searches"]) - len(report["added"]),
                      "searchesAfter": len(merged), "added": len(report["added"]),
                      "replaced": len(report["replaced"]), "keptIdentical": len(report["keptIdentical"])}, indent=1))


if __name__ == "__main__":
    main()
