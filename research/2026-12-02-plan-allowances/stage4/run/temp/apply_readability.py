"""Apply selected readability recommendations (exact-string replacements) and blank lines between Sources entries."""
import json
import os
import re

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
REPORT = "/home/user/hr-vault/research/notes/final_report_plan-allowance-model-evidence-e73309.md"
CHOSEN = ["rec-1", "rec-2", "rec-3", "rec-4", "rec-5", "rec-11"]

recs = json.load(open(RUN + "readability-recommendations.json", encoding="utf-8"))["recommendations"]
t = open(REPORT, encoding="utf-8").read()
before = len(t)
applied, failures = [], []
for r in recs:
    if r["id"] not in CHOSEN:
        continue
    if t.count(r["current"]) == 1:
        t = t.replace(r["current"], r["recommended"])
        applied.append(r["id"])
    else:
        failures.append({"id": r["id"], "reason": "old_string did not match the draft exactly once"})

i = t.find("\n## Sources")
head, src = t[:i], t[i:]
src = re.sub(r"\n(\[\d+\] [^\n]*)\n(?=\[\d+\] )", r"\n\1\n\n", src)
src = re.sub(r"\n(\[\d+\] [^\n]*)\n(?=\[\d+\] )", r"\n\1\n\n", src)
t = head + src
open(REPORT, "w", encoding="utf-8").write(t)

skipped = [{"id": r["id"], "reason": "split-sentence at semicolon in neutral survey prose; rhythm acceptable and no word saving"}
           for r in recs if r["id"] not in CHOSEN]
json.dump({"total_recommendations": len(recs), "applied": applied + ["orchestrator: blank lines between Sources entries (rendering)"],
           "skipped": skipped, "edit_failures": failures, "net_char_delta_actual": len(t) - before},
          open(RUN + "readability-decisions.json", "w", encoding="utf-8"), indent=1)
print(applied, failures, len(t) - before)
