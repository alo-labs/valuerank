"""E4a: the post-apply fixup names each near family's smallest-gap point as its primary configuration (E193, O51)."""

import importlib.util
import json
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "research/2026-12-17-ember-1-1-admission/e4a/post_apply_fixups.py"
spec = importlib.util.spec_from_file_location("post_apply_fixups", PATH)
fix = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fix)


def near(name, gap, cost, slug, required):
    return {"name": name, "family": "Gemini 4 Neon", "intelligenceGap": gap, "totalCostUsd": cost,
            "sourceUrl": f"https://artificialanalysis.ai/models/{slug}", "requiredFamilyModelId": required}


def test_fixup_points_the_family_at_its_smallest_gap_cheapest_near_point_and_is_idempotent(tmp_path, monkeypatch, capsys):
    (tmp_path / "data").mkdir()
    rows = [near("Gemini 4 Neon (medium)", 2, 1865.54, "gemini-4-neon-medium", "gemini-4-neon"),
            near("Gemini 4 Neon (xhigh)", 2, 7787.91, "gemini-4-neon", "gemini-4-neon")]
    path = tmp_path / "data/aa_reconciliation_inventory.json"
    path.write_text(json.dumps({"nearFrontierRows": rows}))
    monkeypatch.setattr("sys.argv", ["x", "--root", str(tmp_path)])
    assert fix.main() == 0
    assert json.loads(capsys.readouterr().out)["changedRows"] == 2
    assert {r["requiredFamilyModelId"] for r in json.loads(path.read_text())["nearFrontierRows"]} == {"gemini-4-neon-medium"}
    assert fix.main() == 0
    assert json.loads(capsys.readouterr().out)["changedRows"] == 0
