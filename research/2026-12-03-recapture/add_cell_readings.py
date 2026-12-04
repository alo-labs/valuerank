"""O223 review H3 (2026-12-03): every reading the 2026-12-02 search found for the three cells O223 admits is tabulated
with its E270 flags, or listed in notTabulated with the reason, so the engine (not the recorder) decides each one.

Cells: GPT-6.2 Sol x ChatGPT Plus, GPT-6.2 Astra x ChatGPT Plus, Gemini 4 Neon x Google AI Pro. Rows are copied from the
stage READMEs (research/2026-12-02-plan-allowances/stage1-3/README.md, stage4/final_report.md); each archive hash is
recomputed from the archived file and must equal the stage manifest's. Idempotent.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEARCH = ROOT / "research" / "2026-12-02-plan-allowances"
TABLE = ROOT / "data" / "plan_reports.json"
FLAGS = ("provisional", "mixedModel", "modelUnstated", "tierUnstated", "lowerBound", "aggregator", "challenged", "derived", "anomaly")


def manifest_row(stage: str, file: str) -> dict:
    with open(SEARCH / stage / "archive" / "MANIFEST.tsv", encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if (row.get("file") or row.get("local_path")) == file:
                return row
    raise KeyError(f"{stage}: {file} not in the manifest")


def archive(stage: str, file: str, span: str) -> dict:
    row = manifest_row(stage, file)
    path = SEARCH / stage / "archive" / file
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == row["sha256"], f"{file}: hash differs from the manifest"
    # Confirmation review N6: the quoted span must occur in the archived text (JSON-escaped or not).
    text = path.read_bytes().decode("utf-8", "replace")
    flat = re.sub(r"\s+", " ", text)  # a forum table's cells are padded with spaces
    assert span in text or json.dumps(span)[1:-1] in text or span in flat, f"{file}: span not in the archived text: {span!r}"
    return {"url": row["url"], "fetchedAt": row["fetched_utc"], "sha256": digest, "file": str(path.relative_to(ROOT)), "span": span}


def row(ident, provider, plan, model, stage, observer, url, date, unit, low, high, note, why, arch, window=None, **flags):
    out = {"id": ident, "provider": provider, "plan": plan, "modelId": model, "stage": stage,
           "windowStart": window[0] if window else None, "windowStated": bool(window)}
    out.update({flag: bool(flags.pop(flag, False)) for flag in FLAGS})
    out.update({"observer": observer, "effort": flags.pop("effort", None), "url": url, "reportDate": date,
                "windowEnd": window[1] if window else date, "unit": unit, "valueLower": low, "valueUpper": high, "note": note,
                "source": [str((SEARCH / "README.md").relative_to(ROOT)), str((SEARCH / flags.pop("readme")).relative_to(ROOT))],
                "recorderReading": {"eligibleInPartition": flags.pop("eligible", False), "why": why}, "archive": arch})
    out.update(flags)
    return out


SOL, ASTRA, NEON = "gpt-6.2-sol", "gpt-6.2-astra", "gemini-4-neon"
ROWS = [
    row("individualplus2011-plus-sol62-5h-1126", "OpenAI", "ChatGPT Plus", SOL, "S1", "IndividualPlus2011",
        "https://www.reddit.com/r/codex/comments/1y62rne/", "2026-11-26", "5h", 7.80, 7.80,
        "\"GPT 6.2 Sol usage has been reduced from $11.75 to $9.40 (-17%) to $7.80 (another -17%) per 5-hour window\"; \"It's measured on a Plus account\".",
        "single model, Plus stated, token-counted at API price; a five-hour unit, which O82 does not convert to a weekly or monthly allowance",
        archive("stage1", "arcticshift-codex-ids-batch1.json", "(another -17%) per 5-hour window"),
        window=("2026-11-26", "2026-11-26"), readme="stage1/README.md", eligible=True),
    row("individualplus2011-plus-astra62-5h-1126", "OpenAI", "ChatGPT Plus", ASTRA, "S1", "IndividualPlus2011",
        "https://www.reddit.com/r/codex/comments/1y62rne/", "2026-11-26", "5h", 5.80, 5.80,
        "\"Astra is only $5.80 per 5 hours.\" Same post as the Sol reading; Plus.",
        "single model, Plus stated; a five-hour unit (O82)",
        archive("stage1", "arcticshift-codex-ids-batch1.json", "Astra is only $5.80 per 5 hours"),
        window=("2026-11-26", "2026-11-26"), readme="stage1/README.md", eligible=True),
    row("finaleditor5344-plus-sol62-wk-launch", "OpenAI", "ChatGPT Plus", SOL, "S1", "FinalEditor5344",
        "https://www.reddit.com/r/codex/comments/1y753sp/", "2026-11-27", "week", 71.0, 71.0,
        "\"a week of Plus covered about $71 of 6.2 Sol work at launch and about $53 now\". The $53 reading is the admitted SearchInformed row; this is the launch figure, before the 2026-11-26 correction, with no stated window.",
        "pre-correction launch figure; the launch window is not stated (O194)",
        archive("stage1", "arcticshift-author-FinalEditor5344-posts.json", "a week of Plus covered about $71 of 6.2 Sol work at launch and about $53 now"),
        readme="stage1/README.md", provisional=True),
    row("sukazu-plus-sol62-5h", "OpenAI", "ChatGPT Plus", SOL, "S1", "sukazu",
        "https://www.reddit.com/r/codex/comments/1y4fuap/", "2026-11-24", "5h", 11.70, 11.70,
        "\"endep [sic] up at 11.70 for sol 6.2, (and close to that for 6.2 astra but this one wasn't a live reading)\"; measured \"thursday\" (2026-11-19); plan and unit from the thread.",
        "plan tier inferred from the thread (T); a five-hour unit",
        archive("stage1", "arcticshift-codex-comments-1y4fuap.json", "endep up at 11.70 for sol 6.2"),
        window=("2026-11-19", "2026-11-19"), readme="stage1/README.md", tierUnstated=True),
    row("egomarker-plus-sol62-5h", "OpenAI", "ChatGPT Plus", SOL, "S1", "egomarker",
        "https://www.reddit.com/r/codex/comments/1y62rne/", "2026-11-26", "5h", 9.23, 13.33,
        "\"The lowest i got for 5hr is $9.23 and the highest is $13.33\"; five Plus accounts over two days; the model is not named in the comment (Sol from the thread).",
        "model not stated in the comment (M); window not stated",
        archive("stage1", "arcticshift-codex-comments-1y62rne.json", "The lowest i got for 5hr is $9.23 and the highest is $13.33"),
        readme="stage1/README.md", modelUnstated=True),
    row("egomarker-plus-wk-1130", "OpenAI", "ChatGPT Plus", None, "S3", "egomarker",
        "https://www.reddit.com/r/codex/comments/1y8njch/", "2026-11-30", "week", 80.0, 80.0,
        "\"$12 per 15% of weekly limit (5hr). Which is like $80 per week.\" Model not stated.",
        "model not stated (M)",
        archive("stage3", "reddit_comments_1y8njch.json", "Which is like $80 per week."),
        readme="stage3/README.md", modelUnstated=True),
    row("appropriateranger401-plus-wk", "OpenAI", "ChatGPT Plus", None, "S2", "AppropriateRanger401",
        "https://www.reddit.com/r/codex/comments/1y8njch/that_discounting_bug_fix_hit_codex_usage_harder/", "2026-11-29", "week", 110.0, 110.0,
        "\"one weekly limit on the Plus plan was worth ~$190 ... decrease to the current $110\"; model not stated; several machines.",
        "model not stated (M)",
        archive("stage3", "reddit_post_1y8njch.json", "decrease to the current $110"),
        readme="stage2/README.md", modelUnstated=True),
    row("daichiyukine-plus-astra62-5h", "OpenAI", "ChatGPT Plus", ASTRA, "S3", "daichiyukine",
        "https://www.reddit.com/r/codex/comments/1y9cp9c/", "2026-11-30", "5h", 5.55, 5.88,
        "\"Run 1: $5.88 * Run 2: $5.55 * Average 5-hour allowance: $5.72\"; two exhausted five-hour windows, GPT-6.2 Astra medium, Plus; dates of the runs not stated (\"as of 30 November 2026\").",
        "single model, Plus; run dates not stated (O194); a five-hour unit",
        archive("stage3", "reddit_post_1y9cp9c.json", "Run 1: $5.88"), readme="stage3/README.md", effort="medium"),
    row("daichiyukine-plus-astra62-wk", "OpenAI", "ChatGPT Plus", ASTRA, "S3", "daichiyukine",
        "https://www.reddit.com/r/codex/comments/1y9cp9c/", "2026-11-30", "week", 36.89, 36.89,
        "\"Weekly allowance (extrapolated): $36.89\": the observer's own extrapolation from the two runs (15% and 16% of the week). Run dates not stated.",
        "the observer's weekly extrapolation from two meter readings; run dates not stated (O194)",
        archive("stage3", "reddit_post_1y9cp9c.json", "Weekly allowance (extrapolated): $36.89"), readme="stage3/README.md", effort="medium"),
    row("zachattackrandom-aipro-neon-wk", "Google", "Google AI Pro", NEON, "S1", "Zachattackrandom",
        None, "2026-11-26", "week", 113.0, 113.0,
        "Reddit comment 19t71kw8ssjic on r/google_antigravity post 1y4a3gx (archived through Arctic Shift): \"neon 30% of weekly is 34$~ of API value. A little over $30 per 5h window. ... (This is for AI pro)\"; $34 / 0.30 = about $113 a week. No measurement window stated.",
        "single model, AI Pro stated; window not stated (O194), so timing-unresolved",
        archive("stage1", "arcticshift-ag-comments-1y4a3gx.json", "neon 30% of weekly is 34$"), readme="stage1/README.md"),
    row("12hcl-aipro-neon-wk", "Google", "Google AI Pro", NEON, "S2", "12HCL",
        "https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181", "2026-11-27", "week", 110.0, 110.0,
        "23-25 Nov: \"per 1% of the weekly limit about $1.10\"; \"full weekly limit about $110\" (Neon High, agy CLI; 1.5.18 at posting). Paid AI Pro at a student discount. The window begins on the day of the Argon-bucket merge (2026-11-23).",
        "single model, paid AI Pro (student discount); the window spans the 2026-11-23 bucket merge",
        archive("stage2", "pages/googleforum_206181.json", "per 1% of the weekly limit about $1.10"),
        window=("2026-11-23", "2026-11-25"), readme="stage2/README.md", effort="high", planVariant="paid, student discount"),
    row("12hcl-aipro-neon-wk-1125", "Google", "Google AI Pro", NEON, "S2", "12HCL",
        "https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181", "2026-11-27", "week", 114.94, 114.94,
        "\"25 Nov: $18.39 of Neon used 16% of the weekly limit\" (Neon High, agy CLI through a custom agent, before the 1.5.17 custom-agent rate reached the observer on 26 Nov, so at the standard rate); $18.39 / 0.16 = $114.94 a week. Paid AI Pro at a student discount; same forum thread as Kevin13, who replied with his own measurement.",
        "single model, two days after the 2026-11-23 split; a whole-percent meter reading (15.5-16.5% would give about $111-$119); the observer's own work",
        archive("stage2", "pages/googleforum_206181.json", "25 Nov: $18.39 of Neon used 16% of the weekly limit"),
        window=("2026-11-25", "2026-11-25"), readme="stage2/README.md", effort="high", planVariant="paid, student discount", eligible=True),
]

SOURCE = ["research/2026-12-02-plan-allowances/README.md"]
NOT_TABULATED = [
    ("haowang", "GPT-6.2 Sol on Plus, four five-hour windows before the 2026-11-26 correction; the LINUX DO page served a Cloudflare challenge, so no hashed copy exists (O165)", "research/2026-12-02-plan-allowances/stage4/final_report.md"),
    ("masik19772097-ux", "GPT-6.2 Sol on Plus, a token count (\"more than three million\") for part of a five-hour window, no dollar figure; GitHub issue pages were not archived", "research/2026-12-02-plan-allowances/stage4/final_report.md"),
    ("aungaung99", "GPT-6.2 Sol on Plus, one 17-second task moving the five-hour meter 2 points: a token count, too coarse to scale", "research/2026-12-02-plan-allowances/stage4/final_report.md"),
    ("Tenriffa", "GPT-6.2 Sol on Plus, a token log over about three exhausted five-hour windows with no dollar figure; Astra readings are percentage points only", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("kerwin1874", "GPT-6.2 Sol on Plus, 40M-50M tokens per five hours, unit and window inferred (U), no dollar figure", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("Subcision", "Plus, Sol and Astra subagents mixed in one five-hour window (M), tokens only", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("MrHangOut", "Pro 200, Sol (fast) and Astra mixed, percent of the week only", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("wokey.ai", "aggregator of mixed-model traffic across accounts (A, M): Plus about $47 a week, AI Pro about $92 a week", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("ConnectMongoose857", "Gemini 4 Neon on AI Pro, $8.43 for 10% of the week measured before the 2026-11-21 caching change (P); the $337 headline does not follow from its own figures and the author calls the numbers \"not in anyway rigorous\"", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("Viper1", "Gemini 4 Neon on AI Pro, about $110 a week in an account-resale listing; method not stated", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("gabriel_GAGRA", "AI Pro shared Gemini pool $105 to $120 a week after the Argon merge: several models pooled, tier from the thread (T, M)", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("xulongwu4", "AI Pro, $120 a week for the pooled Neon and Hydrogen quota (M), tier from the thread", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("povlhp", "AI Pro, $22.5 used with 75% of the week left, Argon, Neon and Hydrogen mixed (M)", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("AdamHoltererer", "a tracker's multiples (Neon: AI Pro 21x, 24x $100 Ultra 5x, 48x $200 Ultra 20x; Sol: 15x $20 Plus), aggregator (A)", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("FinalEditor5344", "GPT-6.2 Astra on Plus, $66 a week before the 2026-11-26 correction (Nov 18-25): the figure is read from a chart image, which the archive keeps but whose text cannot be quoted", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("IndividualPlus2011", "GPT-6.2 Sol on Plus, \"6.2 Sol gives $250\" a month: derived from his five-hour figure by his own 1/6 ratio, not a monthly measurement", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("egomarker", "Plus, \"around $12 per 5 hour window\" (2026-11-30), model not stated; the same comment's weekly figure is tabulated", "research/2026-12-02-plan-allowances/stage3/README.md"),
    ("AppropriateRanger401", "Plus, the \"~$190\", \"$50\", \"$180\" and \"$100\" figures for other days and earlier weeks, model not stated; the current $110 is tabulated", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("Zachattackrandom", "Neon on AI Pro, \"A little over $30 per 5h window\": a five-hour unit (O82) with no window; the weekly figure is tabulated", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("aicodingdaily.com", "the five-hour readings beside the tabulated weekly ones (Sol, Astra and Neon): a five-hour figure never converts to a billing period (O82)", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("Kevin13", "Neon on AI Pro, the five-hour readings (1.87% of the five-hour limit for $0.562) and the custom-agent figures ($0.30 per 1%): five-hour units (O82) and a custom-agent rate, not the plan's standard rate", "research/2026-12-02-plan-allowances/stage4/final_report.md"),
    ("12HCL", "Neon on AI Pro, the five-hour figures and the after-26-Nov figures (about $8 per five hours, $31 a week): five-hour units (O82), and after 26 Nov a custom agent's 4x rate", "research/2026-12-02-plan-allowances/stage2/README.md"),
    ("mcD0m", "AI Pro shared Gemini pool $105 to $120 a week after the Argon merge (with gabriel_GAGRA): several models pooled, tier from the thread (T, M)", "research/2026-12-02-plan-allowances/stage1/README.md"),
    ("crwddy", "plan not stated", "research/2026-12-02-plan-allowances/stage3/README.md"),
    ("Jiarong_Van", "AI Pro, Neon then Carbon with subagents in one day (M), poster-priced", "research/2026-12-02-plan-allowances/stage3/README.md"),
]


def main() -> None:
    table = json.loads(TABLE.read_text(encoding="utf-8"))
    # Rows this script owns are replaced by id; the Astra launch row moved to notTabulated (confirmation review N6).
    owned = {r["id"] for r in ROWS} | {"finaleditor5344-plus-astra62-wk-launch"}
    table["reports"] = [r for r in table["reports"] if r["id"] not in owned] + ROWS
    # Review M1: Kevin13's paid AI Pro is the student variant (reports.json flag "paid student AI Pro (discounted fee)").
    for report in table["reports"]:
        if report["id"] == "kevin13-aipro-neon-wk":
            report["planVariant"] = "paid, student discount"
    listed = {(n["observer"], n["reason"]) for n in table["notTabulated"]}
    for observer, reason, source in NOT_TABULATED:
        if (observer, reason) not in listed:
            table["notTabulated"].append({"observer": observer, "reason": reason, "source": [source]})
    TABLE.write_text(json.dumps(table, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
