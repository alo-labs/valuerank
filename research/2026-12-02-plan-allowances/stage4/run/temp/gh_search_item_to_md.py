"""Extract one issue (by number) from an archived GitHub search-API JSON into a markdown note body.

Usage: python3 -I gh_search_item_to_md.py <raw-json> <issue-number> <out.md> <manifest>
"""
import json
import os
import sys


def main():
    raw, num, out, manifest = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    base = os.path.basename(raw)
    row = ""
    for line in open(manifest, encoding="utf-8"):
        if base in line:
            row = line.rstrip("\n")
    parts = row.split("\t") if row else []
    d = json.load(open(raw, encoding="utf-8"))
    for it in d.get("items", []):
        if it.get("number") == num:
            body = [
                "> PROVENANCE: issue body extracted verbatim from archived GitHub search-API JSON " + base +
                ((" (url " + parts[0] + ", fetched " + parts[1] + " UTC, sha256 " + parts[2] + ")") if len(parts) > 2 else "") +
                ". Comments not included (per-issue API denied by session proxy policy).",
                "",
                "# " + it.get("title", ""),
                "",
                "- URL: " + it.get("html_url", ""),
                "- Author: " + (it.get("user") or {}).get("login", ""),
                "- Created: " + it.get("created_at", ""),
                "- State: " + it.get("state", ""),
                "",
                it.get("body") or "",
            ]
            open(out, "w", encoding="utf-8").write("\n".join(body) + "\n")
            print(it.get("title"), it.get("html_url"), it.get("created_at"))
            return
    print("not found")


if __name__ == "__main__":
    main()
