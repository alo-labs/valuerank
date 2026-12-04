"""Record the 2026-12-02 four-stage search (O222) in the registry's search log. A targeted search of named cells: it
neither sets the search cutoff nor counts as all-provider. Idempotent."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PATH = ROOT / "data" / "plan_cost_routes.json"
B = "research/2026-12-02-plan-allowances/"
ENTRY = {
    "searchedOn": "2026-12-02",
    "targetedCells": True,
    "scope": "The five cohort models with no plan route (GPT-6.2 Sol, GPT-6.2 Astra, Gemini 4 Neon, Gemini 4 Carbon, Muse Ember) on every "
             "plan that offers them (ChatGPT Plus and Pro 100/200/500; Google AI Pro and Ultra 5x/20x in Antigravity and the Gemini app; "
             "Muse Code Everyday/High/Power/Maximum), in the four O222 stages",
    "record": B,
    "providers": ["OpenAI", "Google", "Meta"],
    "models": ["GPT-6.2 Sol", "GPT-6.2 Astra", "Gemini 4 Neon", "Gemini 4 Carbon", "Muse Ember"],
    "reached": "web search; provider help centres, pricing pages, release notes and staff X posts; Reddit via Arctic Shift; Hacker News; "
               "Bluesky; X posts by id via fxtwitter; the Google AI developer forum and OpenAI community (Discourse JSON); V2EX; GitHub "
               "issue search for openai/codex and antigravity-cli (stage 4); aicodingdaily.com; SearchInformed's charts",
    "unreachable": "reddit.com directly (HTTP 403; the mirror keeps first-captured text); GitHub issue pages in stages 1-3 (session "
                   "policy); LINUX DO and Zhihu (Cloudflare, not automated); X search; YouTube; meta.ai's Muse Code pricing page (401)",
    "changesFound": B + "README.md: OpenAI's GPT-6.2 billing correction (adverse, model-scoped, E360), Google AI Pro's bucket merge "
                    "(benign), Google's caching and custom-agent metering records; post-cutoff changes queued",
    "qualifyingNewReports": 0,
    "qualifyingNewReportsNote": "no in-window concordant weekly or monthly pair; pairs measured after the 2026-11-26 cutoff are queued in "
                                + B + "reports.json",
    "stages": [
        {"stage": "plain web search", "actualStage": "plain web search", "record": B + "stage1/README.md",
         "outcome": "38 web searches and 83 API queries, 144 archived files; per-cell verdicts in stage1/README.md"},
        {"stage": "Claude's Deep Research", "actualStage": "Claude's Deep Research", "record": B + "stage2/README.md",
         "outcome": "anthropic-skills:deep-research (researcher loop by hand); about 5,144 Reddit items, 2,664 HN hits, 1,169 Bluesky posts, "
                    "forum, V2EX and X sweeps; 345 archived files"},
        {"stage": "Silver Bullet's Deep Research", "actualStage": "Silver Bullet's Deep Research", "record": B + "stage3/README.md",
         "outcome": "silver-deep-research, deep mode; 43 sources, 103 verified quotes, 47 claims (0 unsupported); 86 archived files"},
        {"stage": "HyperResearch", "actualStage": "HyperResearch", "record": B + "stage4/final_report.md",
         "outcome": "hyperresearch 0.13.3, full tier, 16 steps, run verify passed; about 230 sources, 316 archived pages; agrees with "
                    "stages 1-3 on every cell"},
    ],
}

data = json.loads(PATH.read_text())
log = data["evidencePolicy"]["searchLog"]
if not any(entry.get("searchedOn") == ENTRY["searchedOn"] and entry.get("targetedCells") for entry in log):
    log.append(ENTRY)
PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("ok")
