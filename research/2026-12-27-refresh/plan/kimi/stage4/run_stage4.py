#!/usr/bin/env python3
"""Stage 4 steps 2.8-9 by hand: import stage1/2 evidence byte-identical into vault
notes; fresh-sweep notes; loci + contradiction graph + evidence digest.
Run: python3 -I run_stage4.py (inside stage4/)"""
import datetime as dt, hashlib, json, pathlib, re, shutil, subprocess
HERE = pathlib.Path(__file__).resolve().parent; LANE = HERE.parent; VAULT = HERE/"hr-vault"
RUN = VAULT/"research"/"runs"/"plan-allowance-kimi-eb57d3"; TAG = "plan-allowance-kimi-eb57d3"
HR = "/Users/shafqat/projects/valuerank-ember11/e3-anthropic/hr-venv/bin/hyperresearch"
NOTES = VAULT/"research"/"notes"; NOTES.mkdir(parents=True, exist_ok=True)
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def slug(s): return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")[:70]
def note(title, extra, body):
    name = slug(title)+".md"; path = NOTES/name
    fm = ["---", f"title: {title}", f"tags: [{TAG}]", f"created: {NOW}"] + extra + ["---", ""]
    path.write_text("\n".join(fm)+body+"\n", encoding="utf-8"); return name
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
imports = [
 ("kimi-membership-benefits-current","stage1/archive/kimi-code-membership.html","Membership page current: weekly quota removed for both legacy and new plans; only rolling 5-hour window; tiers renamed pricing unchanged; K3.1 Pro Moderato+/Plus+; shared monthly pool."),
 ("kimi-membership-wayback-2026-12-13","stage1/archive/wayback-membership-2026-12-13-dec.html","Wayback 2026-12-13 snapshot: new members weekly removed, existing legacy subscribers not affected; table Weekly rate window Yes/No. Brackets legacy removal after 2026-12-13."),
 ("kimi-help-credit-rules","stage1/archive/kimi-help-membership-update-en.html","Help page: shared credit pool deducted on token usage; Kimi Code rolling 5-hour limit and no weekly limit; monthly refresh on subscription cycle, no rollover."),
 ("kimi-whats-new","stage1/archive/kimi-code-whatsnew.html","What's New: K3.1 Pro live 2026-10-23 on Plus/Moderato+; K3.2 Flash 2026-12-21; Dec releases are features, no quota announcement."),
 ("kimi-error-reference","stage2/archive/kimi-code-error-ref.html","Error reference 429 list still names weekly (7-day) limit — stale catalogue against normative pages."),
 ("github-kimi-code-6318","stage2/archive/gh-6318-pro-rejected.json","MoonshotAI/kimi-code #6318 (2026-12-13): active International Pro rejected 403; no meter-tied K3.1 Pro measurement."),
 ("hn-resale-wideband","stage1/archive/hn-item-kimi300.json","HN comment 50840650 (2026-12-10): Wideband/Baudwell resale marketing, triple included usage claim; not a plan measurement."),
 ("kimi-faq","stage2/archive/kimi-code-faq.html","Kimi Code FAQ: no weekly-limit statement (0 weekly mentions)."),
]
created=[]
for title, rel, summary in imports:
    src = LANE/rel; dst = HERE/"archive"/src.name
    if not dst.exists(): shutil.copyfile(src,dst)
    created.append(note(title.replace("-"," ").title(), [f"source_file: {rel}", f"source_sha256: {sha(src)}"],
                        f"# {title}\n\n{summary}\n\nArchived copy: `{rel}` (SHA-256 `{sha(src)}`, stage4/archive/{src.name}).\n"))
fresh = [
 ("stage4-fresh-hn-sweeps","stage4/archive/hn-s4-0.json","Fresh HN Algolia sweep (stage 4): 3 queries, 0 hits each. No priced observer."),
 ("stage4-fresh-bluesky-sweep","stage4/archive/bsky-s4.json","Fresh Bluesky sweep (stage 4): 0 posts. Arctic Shift retry HTTP 500 (not-reached.tsv)."),
 ("kimi-membership-fresh-reread","stage4/archive/kimi-membership-fresh.html","Fresh re-read of membership page in stage 4: byte-identical to stage-1/freshness capture (SHA-256 05cfc37e...); weekly-removed-for-both text unchanged."),
]
for title, rel, summary in fresh:
    src = LANE/rel
    created.append(note(title.replace("-"," ").title(), [f"source_file: {rel}", f"source_sha256: {sha(src)}"], f"# {title}\n\n{summary}\n"))
man = HERE/"MANIFEST.tsv"; rows = man.read_text(encoding="utf-8")
have = set(r.split("\t")[0] for r in rows.splitlines()[1:] if r.strip())
with man.open("a", encoding="utf-8") as f:
    for _, rel, _ in imports:
        src = LANE/rel
        if src.name not in have:
            f.write(f"{src.name}\t{rel} (byte-identical import from stages 1-2)\t{NOW}\t{sha(src)}\t{src.stat().st_size}\t200\n"); have.add(src.name)
    for n in created:
        p = NOTES/n
        rel = f"notes/{n}"
        if rel not in have:
            f.write(f"{rel}\tresearch/notes/{n} (vault note {TAG})\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n"); have.add(rel)
subprocess.run([HR,"sync"], cwd=str(VAULT), capture_output=True, text=True, timeout=120)
loci = {
 "locus_official_terms":{"focus":"Provider terms: weekly removal, thresholds, meter family, prices stated","sources":["kimi-membership-benefits-current","kimi-membership-wayback-2026-12-13","kimi-help-credit-rules","kimi-whats-new","kimi-membership-fresh-reread"],"finding":"Weekly removed for both legacy and new; 5-hour + monthly pool remain; tiers renamed pricing unchanged; K3.1 Pro legacy Moderato+ / new Plus+. Legacy removal bracketed after 2026-12-13 snapshot."},
 "locus_enduser_measurements":{"focus":"End-user meter-tied measurements for K3.1 Pro on one named tier","sources":["github-kimi-code-6318","hn-resale-wideband","kimi-faq","kimi-error-reference","stage4-fresh-hn-sweeps","stage4-fresh-bluesky-sweep"],"finding":"0 eligible: resale marketing and an access bug; fresh sweeps 0 hits; error-ref weekly line stale."},
 "locus_registry_retest":{"focus":"Existing registry Kimi reports vs window + partition","sources":["kimi-membership-benefits-current","kimi-membership-wayback-2026-12-13"],"finding":"All 27 registry reports dated 2026-10-23..25: outside window and pre-partition; weekly-unit ones measure a removed meter (O84)."}
}
(RUN/"loci.json").write_text(json.dumps(loci,indent=2)+"\n",encoding="utf-8")
graph=[
 {"pair":["locus_official_terms","locus_enduser_measurements"],"relation":"tension","note":"Error reference still lists a weekly (7-day) 429 while membership/help pages state no weekly limit; normative pages govern, catalogue line treated stale. No verdict depends on it."},
 {"pair":["locus_official_terms","locus_registry_retest"],"relation":"agreement-by-partition","note":"Oct registry weekly readings predate removal; membership pages confirm the meter they measured no longer exists."},
 {"pair":["locus_enduser_measurements","locus_registry_retest"],"relation":"agreement-by-absence","note":"No in-window priced reading in reached venues; registry readings are all October."},
]
(RUN/"temp"/"contradiction-graph.md").write_text("# Contradiction graph\n\n"+"\n".join(f"- **{g['pair'][0]} × {g['pair'][1]}** ({g['relation']}): {g['note']}" for g in graph)+"\n",encoding="utf-8")
digest="""# Evidence digest (steps 8-9, by hand)

## Claims carried into drafting (each wikilinked to its vault note)
1. Weekly quota removed for both legacy and new plans [[kimi-membership-benefits-current]].
2. Only the rolling 5-hour rate window applies beside the monthly pool (same note; [[kimi-help-credit-rules]]).
3. 2026-12-13 snapshot: legacy subscribers not affected, weekly Yes/No [[kimi-membership-wayback-2026-12-13]].
4. Tiers renamed, pricing unchanged (membership current).
5. K3.1 Pro thresholds Moderato+/Plus+ [[kimi-membership-benefits-current]] [[kimi-whats-new]].
6. Fresh stage-4 re-read byte-identical; HN/Bluesky fresh sweeps 0 hits [[kimi-membership-fresh-reread]] [[stage4-fresh-hn-sweeps]] [[stage4-fresh-bluesky-sweep]].
7. Resale marketing and access bug are not measurements [[hn-resale-wideband]] [[github-kimi-code-6318]].
8. Error-reference weekly 429 line is stale catalogue [[kimi-error-reference]].

## Coverage gaps (declared, not hidden)
- Reddit (Arctic Shift 500/301 stages 1,2,4); X shell; LINUX DO/Zhihu 403. A priced in-window reading there would have been missed; every reached candidate screened on its own text.
- Corpus thin by cardinality rule (<=15 primary fetches): 8 imported + 3 fresh notes. Full-tier 55-80 target NOT met by padding.
"""
(RUN/"temp"/"evidence-digest.md").write_text(digest,encoding="utf-8")
(RUN/"temp"/"coverage-gaps.md").write_text(digest.split("## Coverage gaps")[1],encoding="utf-8")
print(f"notes created: {len(created)}; loci/graph/digest written")
for n in created: print(" -", n)
