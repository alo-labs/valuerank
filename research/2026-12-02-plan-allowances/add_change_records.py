"""Register the plan changes the 2026-12-02 four-stage search (O222) found up to the 2026-11-26 cutoff. Idempotent.

- OpenAI's GPT-6.2 billing correction (limit, adverse; model-scoped under E360): "you will reach your limits 40% faster on
  GPT-6.2 Astra and 25% faster on Sol" (factors 1/1.40 and 1/1.25); the emails say no rate-limit change for other models.
  Dated 2026-11-24, the earliest day the change shows: IndividualPlus2011's retest that day and OpenAI's first email,
  which the community thread of 2026-11-25T03:41Z answers; the follow-up email (2026-11-25) and Sottiaux's X post
  (2026-11-26T02:50Z) give the factors.
- Google AI Pro's separate Argon bucket merged into the general Gemini weekly bucket on 2026-11-23 (Varun Mohan, X; users
  mcD0m and gabriel_GAGRA read the pool moving from $105 to $120 of API value): a limit change, benign for the other
  models, factor unstated. It had stayed out of the splits while it rested on one observer (O79); the provider statement
  and a second observer now register it.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PATH = ROOT / "data" / "plan_cost_routes.json"
CHATGPT = ["ChatGPT Plus", "ChatGPT Pro 100", "ChatGPT Pro 200", "ChatGPT Pro 500"]
BASE = "research/2026-12-02-plan-allowances/"
RECORDS = [
    {"provider": "OpenAI", "plans": CHATGPT, "modelIds": ["gpt-6.2-sol"], "date": "2026-11-24", "type": "limit", "direction": "adverse",
     "announcedFactor": 0.8,
     "basis": "provider announcement (O77, O101): OpenAI's GPT-6.2 billing correction, \"We made a billing mistake at launch of GPT-6.2 that "
              "incorrectly discounted GPT-6.2 Astra and Sol usage ... you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on Sol\" "
              "(Sottiaux, X, 2026-11-26T02:50Z; follow-up email of 2026-11-25 as quoted in OpenAI community topic 1420514, which also quotes "
              "\"no rate-limit changes for GPT-6.1 Sol, GPT-6 Astra, or other models\"); factor 1/1.25 for Sol; dated from the first email and "
              "IndividualPlus2011's retest of 2026-11-24 (the community thread answering the first email opens 2026-11-25T03:41Z); scoped to "
              "GPT-6.2 Sol (E360). " + BASE + " (stage 1-3 Part A)"},
    {"provider": "OpenAI", "plans": CHATGPT, "modelIds": ["gpt-6.2-astra"], "date": "2026-11-24", "type": "limit", "direction": "adverse",
     "announcedFactor": round(1 / 1.4, 4),
     "basis": "provider announcement (O77, O101): the same GPT-6.2 billing correction, \"you will reach your limits 40% faster on GPT-6.2 Astra\"; "
              "factor 1/1.40; scoped to GPT-6.2 Astra (E360). " + BASE + " (stage 1-3 Part A)"},
    {"provider": "Google", "plans": ["Google AI Pro"], "date": "2026-11-23", "type": "limit", "direction": "benign",
     "basis": "provider announcement (O77, O101) with two observers (O79): the separate Argon bucket moved \"to the general Gemini bucket\" "
              "for paid Google AI Pro (Varun Mohan, X, 2026-11-23); mcD0m and gabriel_GAGRA read the weekly pool moving from $105 to $120 "
              "of API value; benign for the models on the general bucket, factor unstated. " + BASE + " (stage 1-3 Part A)"},
    {"provider": "Google", "plans": ["Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x"], "date": "2026-11-25", "type": "metering",
     "basis": "Varun Mohan, X, 2026-11-25: \"We've increased the cache hit rate for Neon in Antigravity again by another 4.5%. This means you can "
              "complete 28% more tasks within quota ... increased Neon usage on the subscription by close to 75% through caching and harness "
              "improvements\"; a caching and harness change, logged, not split (O99), like the 2026-11-21 record. " + BASE},
    {"provider": "Google", "plans": ["Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x"], "date": "2026-11-26", "type": "metering",
     "basis": "Antigravity CLI 1.5.17/1.5.18 charged custom agents (--agent) 4x the quota of the default agent for the same tokens (Kevin13 and "
              "12HCL, Google AI developer forum topics 206231 and 206181; Antigravity issue #1890), from about 2026-11-26 until the team reverted it "
              "on 2026-11-30; default-agent metering unchanged in a side-by-side test, so it is logged as metering (O99), not an accounting fault. " + BASE},
]

data = json.loads(PATH.read_text())
splits = data["evidencePolicy"]["reportEligibilityProfile"]["partitionSplits"]
have = {(r["provider"], r["date"], r["type"], tuple(r.get("modelIds") or ())) for r in splits}
added = 0
for record in RECORDS:
    key = (record["provider"], record["date"], record["type"], tuple(record.get("modelIds") or ()))
    if key not in have:
        splits.append(record)
        added += 1
PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("added", added)
