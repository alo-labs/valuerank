#!/usr/bin/env python3
"""Fetch and normalize the pinned official LiveBench release for ValueRank.

The release is pinned deliberately: LiveBench is a moving leaderboard, while a
ValueRank publication needs a reproducible snapshot.  The script keeps the
official task rows and cost-per-successful-task values for the current DeepSWE
cohort, preserves officially evaluated models outside that cohort as explicit
supplemental rows, derives the published category/overall means, and records
the release commit and hashes for the fetched source files.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import urllib.request
from collections.abc import Callable
from pathlib import Path

from valuerank.clock import iso_z


from valuerank.paths import DATA, ROOT
RELEASE = "2026_06_25"
BASE_URL = "https://livebench.ai"
RELEASE_DATA_COMMIT = "7be9f746f36a6f007dd78461f67cb7d06cfe2304"
RELEASE_DATA_BASE_URL = (
    f"https://raw.githubusercontent.com/LiveBench/new-livebench/{RELEASE_DATA_COMMIT}/public"
)
URLS = {
    "table": f"{RELEASE_DATA_BASE_URL}/table_{RELEASE}.csv",
    "cost": f"{RELEASE_DATA_BASE_URL}/cost_{RELEASE}.csv",
    "categories": f"{RELEASE_DATA_BASE_URL}/categories_{RELEASE}.json",
}

# LiveBench uses "IF" in the release JSON; the publication uses the full
# label so the field is self-explanatory outside the source repository.
CATEGORY_LABELS = {
    "Reasoning": "Reasoning",
    "Coding": "Coding",
    "Agentic Coding": "Agentic Coding",
    "Mathematics": "Mathematics",
    "Data Analysis": "Data Analysis",
    "Language": "Language",
    "IF": "Instruction Following",
}

COHORT_MAP = {
    # O132 (2026-10-30): the AA Intelligence Index v5 cohort. O223/O145 (2026-12-03): the two configurations that kept
    # verified exact rows in the pinned release (GPT-6 Astra and GPT-6 Luna at max) left the cohort, so every cohort
    # configuration is unmatched in the pinned legacy release (released after it, or no exact effort row verified).
    **{model_id: None for model_id in (
        "gpt-6-luna-low", "gpt-6-luna-medium", "gpt-6-luna-high",
        "gpt-6.1-terra-medium", "gpt-6.2-sol-low", "gpt-6.1-terra-high",
        "gpt-6.2-sol-medium", "gpt-6.2-sol-high", "gpt-6.2-sol-xhigh", "gpt-6.2-sol",
        "gpt-6.2-astra-high", "gpt-6.2-astra-xhigh", "gpt-6.2-astra", "claude-fable-5-2-xhigh", "claude-fable-5-2",
        "claude-fable-5-2-high", "gemini-4-neon", "gemini-4-neon-high",
        "gpt-6.2-astra-medium", "gemini-4-neon-medium", "gpt-6.1-sol", "gpt-6.1-terra-xhigh",
        # WBS 1.4 prune (2026-12-27 cohort): claude-haiku-5-5, -low, -medium, claude-opus-5-5, gemini-4-carbon,
        # gpt-6-luna-xhigh, gpt-6.1-sol-medium, muse-ember and muse-ember-xhigh left the cohort and are removed, so the
        # key set equals aa/cohort.json exactly.
        # E4a (2026-12-17 cohort): no verified exact row in the pinned legacy release for the new configurations.
        "gpt-6.3-astra", "gpt-6.3-astra-medium", "gpt-6.3-astra-high", "gpt-6.3-astra-xhigh", "gpt-6.3-astra-persistent",
        "muse-ember-1-1", "tencent-hy4-flash",
        # WBS 1.4 (2026-12-27 cohort, PLAN.md): the pinned legacy release (2026_06_25) predates these configurations;
        # no verified exact row exists there, so each is explicitly unmatched (never a bare-name assignment, O135/O66).
        "claude-opus-5-6-low", "claude-opus-5-6-medium", "claude-opus-5-6-high", "claude-opus-5-6-xhigh", "claude-opus-5-6",
        "claude-sonnet-5-6-low", "claude-sonnet-5-6-medium", "claude-sonnet-5-6-high", "claude-sonnet-5-6",
        "muse-ember-1-1-high", "muse-ember-1-1-xhigh", "gpt-6.3-astra-low",
    )},
}

# Keep officially evaluated models outside the ranked DeepSWE cohort visible in
# the benchmark-specific views without silently changing the primary ranking
# population.  These rows are stored separately as `supplementalModels`.
SUPPLEMENTAL_MAP: dict[str, tuple[str, str]] = {
    # Claude Fable 5.1 moved into the cohort on 2026-10-21 (owner decision O31).
}


def fetch(url: str) -> tuple[bytes, dict[str, str]]:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "ValueRank/1.4 official-source-refresh"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = response.read()
        return payload, {
            "url": url,
            "status": str(response.status),
            "contentType": response.headers.get("Content-Type", ""),
            "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        }


def number(value, label: str) -> float | None:
    if value is None:
        return None
    text = str(value).strip().replace(",", "")
    if not text or text.lower() in {"n/a", "na", "null", "-", "—"}:
        return None
    for token in ("$", "%"):
        text = text.replace(token, "")
    try:
        parsed = float(text)
    except ValueError as exc:
        raise ValueError(f"non-numeric LiveBench value for {label}: {value!r}") from exc
    if not math.isfinite(parsed):
        raise ValueError(f"non-finite LiveBench value for {label}")
    return parsed


def mean(values: list[float], label: str) -> float:
    if not values:
        raise ValueError(f"empty LiveBench category: {label}")
    if any(not math.isfinite(value) for value in values):
        raise ValueError(f"non-finite LiveBench category: {label}")
    return round(sum(values) / len(values), 6)


def pareto_ids(rows: dict[str, dict]) -> list[str]:
    usable = [
        row for row in rows.values()
        if row.get("matched") and row.get("overallScore") is not None and row.get("costPerSuccessfulTaskUsd") is not None
    ]
    frontier = []
    for row in usable:
        dominated = any(
            other["modelId"] != row["modelId"]
            and other["costPerSuccessfulTaskUsd"] <= row["costPerSuccessfulTaskUsd"]
            and other["overallScore"] >= row["overallScore"]
            and (
                other["costPerSuccessfulTaskUsd"] < row["costPerSuccessfulTaskUsd"]
                or other["overallScore"] > row["overallScore"]
            )
            for other in usable
        )
        if not dominated:
            frontier.append(row)
    return [row["modelId"] for row in sorted(frontier, key=lambda row: row["costPerSuccessfulTaskUsd"])]


def build_record(
    model_id: str,
    display_name: str,
    livebench_model: str | None,
    table_by_model: dict[str, dict],
    cost_by_model: dict[str, dict],
    task_categories: dict[str, list[str]],
    cost_key: str,
) -> dict:
    table_row = table_by_model.get(livebench_model) if livebench_model else None
    cost_row = cost_by_model.get(livebench_model) if livebench_model else None
    record = {
        "modelId": model_id,
        "name": display_name,
        "livebenchModel": livebench_model,
        "matched": bool(table_row and cost_row),
        "matchStatus": (
            "matched" if table_row and cost_row
            else "no_exact_match_in_pinned_release" if livebench_model
            else "no_verified_exact_mapping"
        ),
        "coverageNote": (
            None if table_row and cost_row
            else "No exact mapped task-and-cost result in the pinned LiveBench snapshot; no score is imputed."
        ),
        "tasks": {},
        "categoryScores": {},
        "overallScore": None,
        "instructionFollowingScore": None,
        "costPerSuccessfulTaskUsd": None,
    }
    if not record["matched"]:
        return record
    expected_tasks = {task for tasks in task_categories.values() for task in tasks}
    for task in sorted(expected_tasks):
        record["tasks"][task] = number(table_row.get(task), f"{model_id}.{task}")
    for category, tasks in task_categories.items():
        values = [record["tasks"].get(task) for task in tasks]
        if any(value is None for value in values):
            raise ValueError(f"incomplete LiveBench category for {model_id}: {category}")
        record["categoryScores"][category] = mean(values, f"{model_id}.{category}")
    record["overallScore"] = mean(list(record["categoryScores"].values()), f"{model_id}.overall")
    record["instructionFollowingScore"] = record["categoryScores"]["Instruction Following"]
    record["costPerSuccessfulTaskUsd"] = number(
        cost_row[cost_key], f"{model_id}.{cost_key}"
    )
    if record["costPerSuccessfulTaskUsd"] is None or record["costPerSuccessfulTaskUsd"] <= 0:
        raise ValueError(f"missing/non-positive LiveBench cost for {model_id}")
    return record


def main(
    *,
    data: Path = DATA,
    fetch_url: Callable[[str], tuple[bytes, dict[str, str]]] = fetch,
) -> int:
    aa_document = json.loads((data / "aa_metrics.json").read_text())
    cohort = [(model_id, item["displayName"]) for model_id, item in aa_document["models"].items()]
    if not cohort:
        raise ValueError("LiveBench mapping expects a non-empty AA comparison cohort")
    if set(COHORT_MAP) != {model_id for model_id, _ in cohort}:
        raise ValueError("LiveBench cohort mapping does not exactly match the AA model map")

    table_bytes, table_source = fetch_url(URLS["table"])
    cost_bytes, cost_source = fetch_url(URLS["cost"])
    category_bytes, category_source = fetch_url(URLS["categories"])
    table_rows = list(csv.DictReader(io.StringIO(table_bytes.decode("utf-8-sig"))))
    cost_rows = list(csv.DictReader(io.StringIO(cost_bytes.decode("utf-8-sig"))))
    categories_source = json.loads(category_bytes)
    if not table_rows or not cost_rows:
        raise ValueError("LiveBench source files returned no rows")
    expected_categories = set(CATEGORY_LABELS)
    if set(categories_source) != expected_categories:
        raise ValueError(f"unexpected LiveBench categories: {sorted(categories_source)}")
    task_categories = {
        CATEGORY_LABELS[key]: list(tasks) for key, tasks in categories_source.items()
    }
    expected_tasks = {task for tasks in task_categories.values() for task in tasks}
    missing_tasks = expected_tasks - set(table_rows[0])
    if missing_tasks:
        raise ValueError(f"LiveBench table is missing tasks: {sorted(missing_tasks)}")
    cost_key = "cost_per_successful_task"
    if cost_key not in cost_rows[0]:
        raise ValueError(f"LiveBench cost file is missing {cost_key}")
    table_by_model = {row.get("model"): row for row in table_rows}
    cost_by_model = {row.get("model"): row for row in cost_rows}
    if None in table_by_model or None in cost_by_model:
        raise ValueError("LiveBench source contains an empty model key")

    models: dict[str, dict] = {}
    missing_models = []
    for model_id, display_name in cohort:
        livebench_model = COHORT_MAP[model_id]
        record = build_record(
            model_id,
            display_name,
            livebench_model,
            table_by_model,
            cost_by_model,
            task_categories,
            cost_key,
        )
        if not record["matched"]:
            missing_models.append(display_name)
        models[model_id] = record

    supplemental_models: dict[str, dict] = {}
    for model_id, (display_name, livebench_model) in SUPPLEMENTAL_MAP.items():
        if model_id in models:
            raise ValueError(f"LiveBench supplemental model overlaps cohort: {model_id}")
        record = build_record(
            model_id,
            display_name,
            livebench_model,
            table_by_model,
            cost_by_model,
            task_categories,
            cost_key,
        )
        if not record["matched"]:
            raise ValueError(f"LiveBench supplemental model is missing from release: {livebench_model}")
        supplemental_models[model_id] = record

    all_models = {**models, **supplemental_models}
    matched_supplemental = [record for record in supplemental_models.values() if record["matched"]]
    observed_at = iso_z()
    document = {
        "schemaVersion": "valuerank-livebench-v1",
        "release": RELEASE,
        "observedAt": observed_at,
        "source": {
            "publisher": "LiveBench",
            "homepage": BASE_URL + "/",
            "repository": "https://github.com/livebench/new-livebench",
            "releaseDataCommit": RELEASE_DATA_COMMIT,
            "releaseDate": "2026-06-25",
            "urls": URLS,
            "files": {
                "table": table_source,
                "cost": cost_source,
                "categories": category_source,
            },
        },
        "categories": task_categories,
        "cohortN": len(cohort),
        "matchedN": len(cohort) - len(missing_models),
        "missingModels": missing_models,
        "models": models,
        "supplementalN": len(supplemental_models),
        "supplementalMatchedN": len(matched_supplemental),
        "publishedN": len(table_rows),
        "representedN": len([record for record in all_models.values() if record["matched"]]),
        "supplementalModels": supplemental_models,
    }
    document["pareto"] = pareto_ids(all_models)
    (data / "livebench.json").write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "release": RELEASE,
        "cohortN": document["cohortN"],
        "matchedN": document["matchedN"],
        "publishedN": document["publishedN"],
        "supplementalModels": list(document["supplementalModels"]),
        "missingModels": document["missingModels"],
        "pareto": document["pareto"],
        "output": "data/livebench.json",
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
