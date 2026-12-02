"""Convert an archived Discourse topic JSON (raw bytes) into a markdown note body with verbatim posts.

Usage: python3 -I discourse_json_to_md.py <raw-json-file> <out.md> <manifest-file>
"""
import html
import json
import os
import re
import sys


def main():
    raw, out, manifest = sys.argv[1:4]
    base = os.path.basename(raw)
    row = ""
    for line in open(manifest, encoding="utf-8"):
        if base in line:
            row = line.rstrip("\n")
    parts = row.split("\t") if row else []
    d = json.load(open(raw, encoding="utf-8"))
    slug, tid = d.get("slug", ""), d.get("id", "")
    lines = []
    lines.append("> PROVENANCE: built from archived Discourse JSON " + base +
                 (" (url " + parts[0] + ", fetched " + parts[1] + " UTC, sha256 " + parts[2] + ")" if len(parts) > 2 else "") +
                 ". Post text verbatim (HTML stripped).")
    lines.append("")
    lines.append("# " + d.get("title", ""))
    lines.append("")
    for p in d["post_stream"]["posts"]:
        txt = re.sub(r"<br\s*/?>", "\n", p.get("cooked", ""))
        txt = re.sub(r"</p>|</li>", "\n", txt)
        txt = html.unescape(re.sub(r"<[^>]+>", "", txt)).strip()
        link = "https://discuss.ai.google.dev/t/%s/%s/%s" % (slug, tid, p.get("post_number"))
        lines.append("## Post %s — %s — %s (staff=%s)" % (p.get("post_number"), p.get("username"), p.get("created_at"), p.get("staff")))
        lines.append(link)
        lines.append("")
        lines.append(txt)
        lines.append("")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(d.get("title", ""), len(d["post_stream"]["posts"]))


if __name__ == "__main__":
    main()
