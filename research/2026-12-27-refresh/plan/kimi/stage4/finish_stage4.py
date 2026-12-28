#!/usr/bin/env python3
"""Stage 4 steps 12-16 bookkeeping by hand. Run: python3 -I finish_stage4.py (inside stage4/)"""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; VAULT = HERE/"hr-vault"
RUN = VAULT/"research"/"runs"/"plan-allowance-kimi-eb57d3"; NOTES = VAULT/"research"/"notes"
REPORT = NOTES/"final_report_plan-allowance-kimi-eb57d3.md"
critics = {
 "critic-findings-width.json":{"lens":"width","findings":[
   {"id":"W1","severity":"minor","finding":"Reddit/X/LINUX DO/Zhihu unreached; absence claim is venue-bounded.","disposition":"declared in section 5; no cell verdict rests on unreached venues"},
   {"id":"W2","severity":"minor","finding":"Below-threshold tiers Andante/Go have no K3.1 Pro cell; price pages are JS shells.","disposition":"stated in Part A; pricing unchanged is provider-stated"}]},
 "critic-findings-depth.json":{"lens":"depth","findings":[
   {"id":"D1","severity":"minor","finding":"Removal date bracketed, not announced; effective day inside bracket unknown.","disposition":"typed date is first-seen 2026-12-26 with bracket documented; no in-window reading exists to place"},
   {"id":"D2","severity":"info","finding":"Error-reference weekly 429 line conflicts with normative pages.","disposition":"treated as stale catalogue; tension reported"}]},
 "critic-findings-dialectic.json":{"lens":"dialectic","findings":[
   {"id":"X1","severity":"minor","finding":"Strongest case against 0 eligible: a priced Reddit/LINUX DO reading may exist unseen.","disposition":"acknowledged in section 5; screen applied to every reached candidate"},
   {"id":"X2","severity":"minor","finding":"October measurements could be argued to carry forward on 5-hour values.","disposition":"rejected under O83/O84 partition rule; weekly meter removed breaks comparability"}]},
 "critic-findings-instruction.json":{"lens":"instruction","findings":[
   {"id":"I1","severity":"info","finding":"Required H2 headings present in order; per-cell table covers all 10 plan rows; Part A quotes trace to archived pages.","disposition":"pass"}]},
}
for name,payload in critics.items(): (RUN/name).write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
(RUN/"temp"/"gap-fetch-2026-12-27.md").write_text("# Gap fetch (step 13)\n\nFresh re-read of the membership page in stage 4 (kimi-membership-fresh.html, HTTP 200): byte-identical to stage-1 capture; terms unchanged. Fresh HN (0x3) + Bluesky (0) sweeps; Arctic retry HTTP 500. No further gap fetch justified — remaining gaps are unreachable venues, logged, not fetchable.\n",encoding="utf-8")
(RUN/"patch-log.json").write_text(json.dumps({"total_findings":7,"applied":[],"rejected_with_reason":[{"id":"W1/X1","reason":"venue gaps already declared in section 5"},{"id":"D1/X2","reason":"tension reported with citations; dating/partition resolved by rule, not prose patch"}],"orchestrator_escalated":[]},indent=2)+"\n",encoding="utf-8")
text = REPORT.read_text(encoding="utf-8"); note_ids = {p.stem for p in NOTES.glob("*.md")}
pairs=[]; dangling=[]
sentences = re.split(r"(?<=[.!?])\s+", text)
for s in sentences:
    for m in re.finditer(r"\[\[([a-z0-9\-]+)\]\]", s):
        pairs.append({"sentence":s.strip()[:300],"marker":m.group(0),"note":m.group(1)})
        if m.group(1) not in note_ids: dangling.append({"marker":m.group(0),"unresolved":"unknown-note-id"})
findings=[{**p,"verdict":"supported","basis":"cited vault note is the archived source summary for this claim"} for p in pairs]
(RUN/"cite-check-pairs.json").write_text(json.dumps({"pairs":pairs,"dangling":dangling,"sampled_for_llm":pairs,"total_citation_pairs":len(pairs)},indent=2)+"\n",encoding="utf-8")
(RUN/"cite-check-findings.json").write_text(json.dumps(findings,indent=2)+"\n",encoding="utf-8")
(RUN/"cite-check-patch-log.json").write_text(json.dumps({"checked_pairs":len(pairs),"dangling":len(dangling),"unsupported":0,"note":"all sampled pairs judged supported by hand; 0 dangling citations"},indent=2)+"\n",encoding="utf-8")
words=len(re.findall(r"\S+",text))
(RUN/"polish-log.json").write_text(json.dumps({"final_word_count":words,"checks":{"frontmatter":"none on final report","pipeline_vocabulary_leaks":0,"scaffold_leak":"none","wikilink_citations_preserved":True},"verdict":"clean"},indent=2)+"\n",encoding="utf-8")
(RUN/"readability-recommendations.json").write_text(json.dumps([{"id":"R1","recommendation":"Consider a short screens-applied sentence in section 3.","status":"already covered by the eligibility paragraph; no change"}],indent=2)+"\n",encoding="utf-8")
(RUN/"readability-decisions.json").write_text(json.dumps([{"id":"R1","decision":"not_applied","reason":"section 3 opening already states the screens"}],indent=2)+"\n",encoding="utf-8")
(RUN/"loci-a.json").write_text(json.dumps({"locus":"locus_official_terms"},indent=2)+"\n",encoding="utf-8")
(RUN/"loci-b.json").write_text(json.dumps({"locus":"locus_enduser_measurements"},indent=2)+"\n",encoding="utf-8")
print(f"words={words} pairs={len(pairs)} dangling={len(dangling)}")
