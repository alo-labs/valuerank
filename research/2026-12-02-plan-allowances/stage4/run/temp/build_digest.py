"""Build evidence-digest.md from claims-*.json + consensus + contradiction graph + verified Part B rows.

Run: python3 -I build_digest.py
"""
import glob
import json
import os

B = os.path.dirname(os.path.abspath(__file__))

GROUPS = [
    ("Part A — OpenAI (GPT-6.2 Sol / Astra × Plus, Pro 100/200/500)",
     ["openai", "gpt-6.2", "chatgpt", "codex", "pro 100", "pro 200", "pro 500", "plus", "astra", "sol", "ultrafast"]),
    ("Part A — Google (Gemini 4 Neon / Carbon × AI Pro, Ultra 5x, Ultra 20x; Antigravity + Gemini app)",
     ["google", "gemini", "neon", "carbon", "antigravity", "ultra", "argon", "hydrogen"]),
    ("Part A — Meta (Muse Ember × Muse Code Everyday / High / Power / Maximum)",
     ["meta", "muse", "ember", "everyday", "maximum"]),
]
PARTB = ["observer", "user", "reported", "measured", "issue", "forum", "%", "meter", "tokens"]


def group_of(c):
    text = " ".join([c.get("claim", ""), c.get("stance_target", ""), " ".join(c.get("entities", []) or [])]).lower()
    best, score = "Ungrouped", 0
    for name, keys in GROUPS:
        s = sum(1 for k in keys if k in text)
        if s > score:
            best, score = name, s
    if best != "Ungrouped" and any(k in text for k in ("observer", "user report", "measured", "poster")):
        best = best.replace("Part A", "Part B (user measurement)")
    return best


def main():
    claims = []
    for f in sorted(glob.glob(os.path.join(B, "claims-*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        c = d.get("claims", d) if isinstance(d, dict) else d
        for x in c:
            if isinstance(x, dict) and x.get("claim"):
                claims.append(x)
    seen, kept = set(), []
    for c in claims:
        k = c["claim"].strip()
        if k in seen:
            continue
        seen.add(k)
        kept.append(c)
    groups = {}
    for c in kept:
        groups.setdefault(group_of(c), []).append(c)
    out = ["# Evidence digest — plan-allowance-model-evidence-e73309", "",
           "Built from %d claims JSON records (%d unique) + consensus + contradiction graph + verified Part B rows (from interim notes)." % (len(claims), len(kept)), ""]
    for g in sorted(groups):
        out.append("### " + g)
        out.append("")
        for c in groups[g]:
            nums = ", ".join(str(n) for n in (c.get("numbers") or []))
            out.append("- %s (%s; %s%s)" % (c["claim"], c.get("evidence_type", "?"), c.get("confidence", "?"),
                                              ("; numbers: " + nums) if nums else ""))
            q = (c.get("quoted_support") or "").strip()
            if q:
                out.append("  > " + q.replace("\n", " "))
            out.append("  [%s]" % c.get("source_note_id", "?"))
        out.append("")
    cons = json.load(open(os.path.join(B, "consensus-claims.json"), encoding="utf-8"))
    out.append("### Consensus claims")
    out.append("")
    for c in cons:
        out.append("- [consensus] %s — sources: %s" % (c["claim"], "; ".join(c["independent_sources"])))
    out.append("")
    cg = json.load(open(os.path.join(B, "contradiction-graph.json"), encoding="utf-8"))
    out.append("### Contested claims (top clusters)")
    out.append("")
    for cl in cg[:6]:
        out.append("- **%s** — %s (relevance %s; %s)" % (cl["cluster_id"], cl["fight"], cl["decision_relevance"], cl["scope_overlap"]))
        out.append("  - A: %s — %s" % (cl["side_a"]["position"], "; ".join(cl["side_a"]["sources"])))
        for q in cl["side_a"].get("claims", [])[:2]:
            out.append("    > " + q)
        out.append("  - B: %s — %s" % (cl["side_b"]["position"], "; ".join(cl["side_b"]["sources"])))
        for q in cl["side_b"].get("claims", [])[:2]:
            out.append("    > " + q)
    out.append("")
    open(os.path.join(B, "evidence-digest.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(len(kept), "claims;", {k: len(v) for k, v in groups.items()})


if __name__ == "__main__":
    main()
