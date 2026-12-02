import json
import os

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
allf = []
for k in "abc":
    p = B + "cite-check-findings-" + k + ".json"
    d = json.load(open(p, encoding="utf-8"))
    items = d.get("findings", d) if isinstance(d, dict) else d
    for f in items:
        f["_checker"] = k
        allf.append(f)

NOTE = ("ORCHESTRATOR VERIFIED FALSE POSITIVE — reject: the cited note body contains this text as JSON-escaped HTML "
        "(e.g. \\u003c...), which the checker did not decode. Verified with grep on the note file and on the byte-exact archived JSON.")
for f in allf:
    s = json.dumps(f, ensure_ascii=False).lower()
    if ("rebbanpalli" in s) or ("1.5.20" in s and "kevin13" in s) or ("acp --agent" in s and "12hcl" in s):
        f["orchestrator_verdict"] = NOTE
    if "haowang" in s:
        f["orchestrator_verdict"] = ("ACCEPT, fix as: lead with the text-backed post figures (four windows USD 11.93 / 10.91 / 11.51 / 11.18, "
                                     "average USD 11.38, about 80.89M input, all labelled Plus in the post text) and label the W1/W2 Sol-only "
                                     "subtotals and the Business chips on W3-W4 as 'per archived screenshot images (not in page text)'. Keep it compact.")
json.dump(allf, open(B + "cite-check-findings.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(allf), sum(1 for f in allf if "FALSE POSITIVE" in f.get("orchestrator_verdict", "")))
