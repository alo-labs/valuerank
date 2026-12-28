"""Derive the 2026-12-27 cohort (O51, O145) from the chart capture: rendered frontier (dotted path
vertices, never recomputed), O51 near gap (public rounded Index within 3 of the frontier's Index at
cost), and O145 retention of previous-release (2026-12-17, v3.13.0) PLOTTED cohort rows that leave
(rows retained at 2026-12-17 have had their one release and leave unless plotted again; E306).

    python3 research/2026-12-27-refresh/aa/build_cohort.py

Pattern: research/2026-12-17-ember-1-1-admission/aa/build_cohort.py. Family slugs come from the
chart payload's familyUrl (AA point urls are family-level since the v5.1.1 chart).
Writes cohort.json (2026-12-03 schema), urls.json (every plotted point -> model-page URL or null),
unmapped-circles.md (every plotted circle not mapped to a cohort page, with reason), cohort-diff.md.
"""
from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent.parent
GAP = 3


def parse_tooltip(text: str) -> dict:
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    head = lines[0]
    starred = head.endswith("*")
    name = head.rstrip("*").strip()
    cost = float(re.search(r"\$([\d,]+(?:\.\d+)?)", text).group(1).replace(",", ""))
    index = int(lines[lines.index("Artificial Analysis Intelligence Index") + 1])
    footnote = next((line[2:].strip() for line in lines if line.startswith("* ")), None) if starred else None
    match = re.fullmatch(r"(.+?) \((.+)\)", name)
    family, variant = (match.group(1), match.group(2)) if match else (name, None)
    fallback = "with fallback" if variant and variant.endswith("with fallback") else None
    effort = variant.replace("with fallback", "").strip() if variant else None
    return {"model_name": name, "family": family, "effort": effort or None, "fallback": fallback,
            "intelligence_index_display": index, "total_cost_usd": cost, "footnote": footnote}


def fetch(url: str) -> str:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
        return r.read().decode("utf-8", "replace").replace('\\"', '"')


def family_catalog(seed: str) -> dict:
    page = fetch("https://artificialanalysis.ai/models/" + seed)
    return {name.lower(): slug for slug, name in re.findall(r'"slug":"([a-z0-9.\-]+)","name":"([^"]+)","releaseDate"', page)}


def variants(family_slug: str) -> dict:
    page = fetch("https://artificialanalysis.ai/models/" + family_slug)
    pairs = re.findall(r'"slug":"([a-z0-9.\-]+)","name":"([^"]+)","shortName":"([^"]+)"', page)
    plain = lambda t: re.sub(r", default fallback", "", t.lower())
    return {plain(s): sl for sl, n, s in pairs} | {plain(n): sl for sl, n, s in pairs}


# Explicit slug overrides verified against AA pages on 2026-12-17 (chart name -> slug); kept for 2026-12-27.
# Tencent Hy4 Flash is plotted bare (no effort in the chart name) at slug tencent-hy4-flash.
SLUG_OVERRIDES = {
    "Tencent Hy4 Flash": "tencent-hy4-flash",
    "Muse Ember 1.1 (max)": "muse-ember-1-1",
    "GPT-6.3 Astra (max)": "gpt-6-3-astra",
    "GPT-6.3 Astra (persistent)": "gpt-6-3-astra-persistent",
    "GPT-6.3 Astra (low)": "gpt-6-3-astra-low",
    "GPT-6.3 Astra (medium)": "gpt-6-3-astra-medium",
    "GPT-6.3 Astra (high)": "gpt-6-3-astra-high",
    "GPT-6.3 Astra (xhigh)": "gpt-6-3-astra-xhigh",
}


def main() -> None:
    capture = json.loads((HERE / "chart-capture.json").read_text())
    path = capture["paretoPaths"][0]["d"]
    vertices = [tuple(map(float, p)) for p in re.findall(r"([\d.]+)[ ,]([\d.]+)", path)]
    points = [{**parse_tooltip(h["tooltip"]), "cx": h["cx"], "cy": h["cy"], "familySlug": h["familyUrl"].rsplit("/", 1)[-1]} for h in capture["hovers"]]
    if len(points) != capture["circleCount"]:
        raise ValueError(f"hovers {len(points)} != circles {capture['circleCount']}")
    frontier, seen = [], set()
    for x, y in vertices:
        m = [p for p in points if abs(p["cx"] - x) < 1e-6 and abs(p["cy"] - y) < 1e-6]
        if len(m) != 1:
            raise ValueError(f"vertex ({x},{y}) matches {len(m)} circles")
        if m[0]["model_name"] not in seen:
            seen.add(m[0]["model_name"]); frontier.append(m[0])
    fset = {p["model_name"] for p in frontier}
    near = []
    for p in points:
        if p["model_name"] in fset:
            continue
        reach = [f for f in frontier if f["total_cost_usd"] <= p["total_cost_usd"]]
        best = max(reach, key=lambda f: f["intelligence_index_display"]) if reach else None
        if best and best["intelligence_index_display"] - p["intelligence_index_display"] <= GAP:
            near.append(p)
    near.sort(key=lambda p: p["total_cost_usd"])
    # O145: previous release cohort = 2026-12-17 cohort (38 rows: 16 frontier, 13 near, 9 retained).
    # Only its plotted cohort (frontier/near) can be retained; its retained rows leave (one release per exit, E306).
    prev_all = json.loads((ROOT / "research" / "2026-12-17-ember-1-1-admission" / "aa" / "cohort.json").read_text())["configurations"]
    prev_cohort = [r for r in prev_all if r["chartTier"] in ("frontier", "near")]
    prev_left = [r for r in prev_all if r["chartTier"] == "retained"]
    now_names = fset | {p["model_name"] for p in near}
    by_name = {p["model_name"]: p for p in points}
    retained_rows, gone_entirely = [], []
    for item in prev_cohort:
        if item["displayName"] in now_names:
            continue
        if item["displayName"] in by_name:
            retained_rows.append(item)
        else:
            gone_entirely.append(item)
    # Slug resolution.
    families: dict = {}

    def resolve(p: dict):
        if p["model_name"] in SLUG_OVERRIDES:
            return SLUG_OVERRIDES[p["model_name"]]
        fam = p["family"]
        if fam not in families:
            slug = p["familySlug"]
            try:
                families[fam] = variants(slug); families[fam]["__slug"] = slug
            except Exception:
                families[fam] = {}
        vmap = families[fam]
        label = re.sub(r" with fallback\)$", ")", p["model_name"].lower())
        if label not in vmap and p["effort"]:
            label = f"{p['family'].lower()} ({p['effort'].lower()})"
        slug = vmap.get(label)
        if slug is None and p["effort"] is None:
            slug = vmap.get("__slug")
        return slug

    urls = {}
    for p in points:
        s = resolve(p)
        urls[p["model_name"]] = f"https://artificialanalysis.ai/models/{s}" if s else None
    (HERE / "urls.json").write_text(json.dumps(urls, indent=2) + "\n")

    # Stored ids: previous cohort keeps its id (by url); new GPT rows follow GPT-6.2 convention
    # (gpt-6.3-astra-*); Ember 1.1 ids are muse-ember-1-1 / muse-ember-1-1-<effort> (brief; O234 binds muse-ember-1-1).
    prev_ids = {r["url"]: r["id"] for r in prev_all}

    def cohort_id(slug: str, display: str) -> str:
        url = f"https://artificialanalysis.ai/models/{slug}"
        if url in prev_ids:
            return prev_ids[url]
        if display.startswith("Muse Ember 1.1"):
            return "muse-ember-1-1" if slug == "muse-ember-1-1" else f"muse-ember-1-1-{display.split('(')[-1].rstrip(')').strip()}"
        return re.sub(r"^gpt-6-3-", "gpt-6.3-", slug)

    out = []
    tier_of = {}
    for tier, group in (("frontier", frontier), ("near", near)):
        for p in group:
            slug = resolve(p)
            if not slug:
                raise ValueError(f"unresolved cohort point {p['model_name']}")
            out.append({"id": cohort_id(slug, p["model_name"]), "displayName": p["model_name"],
                        "url": urls[p["model_name"]], "chartTier": tier,
                        "intelligenceIndex": p["intelligence_index_display"], "totalCostUsd": p["total_cost_usd"]})
            tier_of[p["model_name"]] = tier
    for item in retained_rows:
        p = by_name[item["displayName"]]
        out.append({"id": item["id"], "displayName": item["displayName"], "url": item["url"],
                    "chartTier": "retained", "intelligenceIndex": p["intelligence_index_display"],
                    "totalCostUsd": p["total_cost_usd"]})
        tier_of[item["displayName"]] = "retained"
    for item in gone_entirely:
        # O145 retained even if AA no longer plots it (chartPoint None downstream); keep previous chart values.
        out.append({"id": item["id"], "displayName": item["displayName"], "url": item["url"],
                    "chartTier": "retained", "intelligenceIndex": item["intelligenceIndex"],
                    "totalCostUsd": item["totalCostUsd"]})
        tier_of[item["displayName"]] = "retained"
    if len({r["id"] for r in out}) != len(out):
        raise ValueError("cohort ids not unique")
    (HERE / "cohort.json").write_text(json.dumps({"capturedFrom": "chart-capture.json", "configurations": out}, indent=2) + "\n")

    def fmt(r):
        return f"| {r['id']} | {r['displayName']} | {r['chartTier']} | {r['intelligenceIndex']} | {r['totalCostUsd']} |"

    prev_by_name = {r["displayName"]: r for r in prev_cohort}
    entered = [r for r in out if r["chartTier"] in ("frontier", "near") and r["displayName"] not in prev_by_name]
    moved = [r for r in out if r["chartTier"] in ("frontier", "near") and r["displayName"] in prev_by_name and prev_by_name[r["displayName"]]["chartTier"] != r["chartTier"]]
    retained_new = [r for r in out if r["chartTier"] == "retained"]
    kept_same = [r for r in out if r["chartTier"] in ("frontier", "near") and r["displayName"] in prev_by_name and prev_by_name[r["displayName"]]["chartTier"] == r["chartTier"]]
    lines = ["# Cohort diff: 2026-12-17 -> 2026-12-27 (chart payload read 2026-12-26T22:54:29Z)", "",
             f"Frontier (rendered dotted path vertices): {len(frontier)}. Near (O51 gap<=3): {len(near)}. Retained (O145): {len(retained_new)}. Total cohort rows: {len(out)}.", "",
             "## Entered (frontier or near now, absent from the 2026-12-17 plotted cohort)", "",
             "| id | displayName | tier | Index (rounded) | cost USD |", "|---|---|---|---|---|"]
    lines += [fmt(r) for r in entered]
    lines += ["", "## Tier-changed (in both cohorts, tier differs)", "", "| id | displayName | tier | Index (rounded) | cost USD |", "|---|---|---|---|---|"]
    lines += [fmt(r) + f" (was {prev_by_name[r['displayName']]['chartTier']} {prev_by_name[r['displayName']]['intelligenceIndex']} ${prev_by_name[r['displayName']]['totalCostUsd']}) |" for r in moved]
    lines += ["", "## Retained under O145 (left frontier and near gap; kept one release, flagged 'left cohort')", "",
              "Values come from the current chart where the configuration is still plotted; otherwise (GPT-6.2 Astra, GPT-6.1 Sol: unplotted stubs) from the 2026-12-17 chart.", "",
              "| id | displayName | tier | Index (rounded; current chart, else 2026-12-17 chart) | cost USD (same source) |", "|---|---|---|---|---|"]
    lines += [fmt(r) for r in retained_new]
    lines += ["", "## Left (retained at 2026-12-17 under O145; one release served, now out unless plotted again)", "", "| id | displayName | 2026-12-17 tier | Index | cost USD | plotted now? |", "|---|---|---|---|---|---|"]
    lines += [f"| {r['id']} | {r['displayName']} | retained | {r['intelligenceIndex']} | {r['totalCostUsd']} | {'yes' if r['displayName'] in by_name else 'no'} |" for r in prev_left]
    lines += ["", "## Retained at same tier", "", "| id | displayName | tier | Index (rounded) | cost USD |", "|---|---|---|---|---|"]
    lines += [fmt(r) for r in kept_same]
    # Unmapped circles file: every plotted point not in cohort (frontier/near/retained)
    cohort_names = {r["displayName"] for r in out}
    unmapped = []
    for p in sorted(points, key=lambda x: x["total_cost_usd"]):
        if p["model_name"] not in cohort_names:
            slug = resolve(p)
            unmapped.append((p, slug))
    ulines = ["# Chart circles mapped or explicitly unmapped (2026-12-27 capture)", "",
              f"Plotted circles: {len(points)}. Cohort-mapped circles: {len(points) - len(unmapped)} (frontier {len(frontier)}, near {len(near)}, retained-still-plotted {sum(1 for r in retained_new if r['displayName'] in by_name)}). "
              f"Explicitly unmapped (dominated, not in cohort): {len(unmapped)}; of those, a model-page slug was resolvable for {sum(1 for _, s in unmapped if s)} and none for {sum(1 for _, s in unmapped if not s)}.",
              "Every dominated circle is explicitly unmapped with reason 'dominated (gap>3 or cheaper than frontier reach); not a cohort configuration (O51)'. "
              "Slug resolvability is recorded so E4 can audit; unmapped does not mean unplotted.", "",
              "| displayName | Index | cost USD | resolved slug (audit) | mapped? | reason |", "|---|---|---|---|---|---|"]
    for p, s in unmapped:
        ulines.append(f"| {p['model_name']} | {p['intelligence_index_display']} | {p['total_cost_usd']} | {s or '-'} | no | dominated, not in cohort (O51) |")
    for r in out:
        if r["displayName"] in by_name:
            ulines.append(f"| {r['displayName']} | {r['intelligenceIndex']} | {r['totalCostUsd']} | {r['url'].rsplit('/',1)[-1]} | yes ({r['chartTier']}) | see cohort.json |")
    (HERE / "cohort-diff.md").write_text("\n".join(lines) + "\n")
    (HERE / "unmapped-circles.md").write_text("\n".join(ulines) + "\n")
    print(json.dumps({"frontier": len(frontier), "near": len(near), "retained": len(retained_new),
                      "gone_entirely_retained": [r["displayName"] for r in retained_new if r["displayName"] not in by_name],
                      "entered": [r["displayName"] for r in entered], "tier_changed": [r["displayName"] for r in moved],
                      "left": [r["displayName"] for r in prev_left], "total": len(out), "unresolved_points": [n for n, u in urls.items() if not u]}, indent=1))


if __name__ == "__main__":
    main()
