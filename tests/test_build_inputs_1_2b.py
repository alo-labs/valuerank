"""WBS 1.2b (2026-12-27 refresh): build_inputs.py leaf readers, CritPt removal, header date, pre-flight guard.

Red first. The leaf readers follow the 1.2 rule (E368/E369/E367): FrontierCode 2.0 reads the new field
`frontiercode20` first, then the old `frontierCode20`, and never the bare `frontiercode`;
AutomationBench reads `automationbenchPartialScore` only (the old `automationBenchPartialScore` never
fills it); the dead CritPt v2 entry is dropped from leaves_cfg; the footnote-register header date is
taken from aa-pages.json `capturedAt`, not the CLEAN_DATE literal. The pre-flight guard at the top of
main() exits non-zero, writing nothing, when the data manifest already holds every capture id.
"""

import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
AA = ROOT / "research/2026-12-27-refresh/aa"
COHORT_SHA = "ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002"


def load(path):
    return json.loads(Path(path).read_text())


def load_build_inputs():
    spec = importlib.util.spec_from_file_location("build_inputs_1_2b", AA / "build_inputs.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def leaf_value(leaves_cfg, model_id, label):
    field = next(field for name, field in leaves_cfg if name == label)
    page = load(AA / "aa-pages.json")["pages"]
    model = next(page_["model"] for page_ in page if page_["id"] == model_id)
    return model.get(field)


def test_build_inputs_leaf_readers_use_v511_names():
    """1.2b: the leaves_cfg field names are the v5.1.1 names reachable through the 1.2 fallback rule."""
    source = (AA / "build_inputs.py").read_text()
    assert "critptAgenticHard" not in source.split("leaves_cfg")[1].split("]")[0], "dead CritPt v2 entry still in leaves_cfg"
    assert "CritPt v2" not in source.split("leaves_cfg")[1].split("]")[0]
    assert '"frontiercode20"' in source or "'frontiercode20'" in source
    assert '"automationbenchPartialScore"' in source or "'automationbenchPartialScore'" in source
    # the old spellings as the leaves_cfg primary fields are gone (an old-spelling fallback for
    # FrontierCode only is allowed; AutomationBench is new-field-only)
    leaves_block = source.split("leaves_cfg")[1].split("]")[0]
    assert '("FrontierCode 2.0", "frontierCode20")' not in leaves_block
    assert '("AutomationBench-AA", "automationBenchPartialScore")' not in leaves_block


def test_frontiercode_and_automationbench_readers_never_take_bare_or_old_only_fields(tmp_path):
    """The reader logic itself (imported helper or leaves_cfg evaluation): new field wins, FrontierCode
    falls back to the old spelling, bare `frontiercode` never fills, AutomationBench old-only is missing."""
    module = load_build_inputs()
    read = getattr(module, "leaf_field_value", None)
    assert read is not None, "build_inputs.py exposes no leaf_field_value helper for the 1.2b readers"
    # FrontierCode 2.0: new first, then old, never bare
    assert read({"frontiercode20": 0.5, "frontierCode20": 0.9, "frontiercode": 0.1}, "FrontierCode 2.0") == 0.5
    assert read({"frontierCode20": 0.9, "frontiercode": 0.1}, "FrontierCode 2.0") == 0.9
    assert read({"frontiercode": 0.1}, "FrontierCode 2.0") is None
    # AutomationBench: new only
    assert read({"automationbenchPartialScore": 0.7, "automationBenchPartialScore": 0.2}, "AutomationBench-AA") == 0.7
    assert read({"automationBenchPartialScore": 0.2}, "AutomationBench-AA") is None


def test_header_capture_date_comes_from_aa_pages_capturedAt():
    """1.2b: the footnote register header date (:270-271) is aa-pages.json `capturedAt`'s date, not CLEAN_DATE."""
    source = (AA / "build_inputs.py").read_text()
    register_line = next(line for line in source.splitlines() if "new_register" in line)
    assert "CLEAN_DATE" not in register_line
    assert "capturedAt" in source.split("new_register")[0].rsplit("pages_doc", 1)[-1] or "capturedAt" in register_line


def test_cohort_json_sha_is_the_recorded_literal():
    assert hashlib.sha256((AA / "cohort.json").read_bytes()).hexdigest() == COHORT_SHA


def test_preflight_guard_exits_nonzero_and_writes_nothing_when_manifest_already_current(tmp_path):
    """1.2b pre-flight: a data manifest that already holds every capture id -> exit non-zero, no writes.

    Runs build_inputs.py in a copied tree whose data manifest is the capture itself."""
    work = tmp_path / "tree"
    (work / "research/2026-12-27-refresh/aa").mkdir(parents=True)
    (work / "data/aa").mkdir(parents=True)
    (work / "research/2026-12-17-ember-1-1-admission/aa").mkdir(parents=True)
    (work / "research/2026-12-17-ember-1-1-admission/aa/cohort.json").write_bytes(
        (ROOT / "research/2026-12-17-ember-1-1-admission/aa/cohort.json").read_bytes())
    # every input main() reads before its first write, so a run without the guard would write outputs
    for name in ["chart-capture.json", "cohort.json", "aa-pages.json", "urls.json",
                 "previous-frontier-capture.json", "coding_agents_capture.json", "cost_charts_capture.json",
                 "build_inputs.py"]:
        (work / "research/2026-12-27-refresh/aa" / name).write_bytes((AA / name).read_bytes())
    for rel in ["data/aa_reconciliation_inventory.json", "data/aa/aa_footnote_register.json"]:
        (work / rel).parent.mkdir(parents=True, exist_ok=True)
        (work / rel).write_bytes((ROOT / rel).read_bytes())
    # value_v3/basket imports resolve from the copied tree only if the package is reachable; point
    # PYTHONPATH at the real root for imports while HERE/DATA stay inside the copied tree.
    (work / "valuerank").mkdir(parents=True)
    (work / "valuerank/__init__.py").write_text("")
    capture = load(AA / "coding_agents_capture.json")
    (work / "data/aa/coding_agents_manifest.json").write_text(json.dumps(
        {**load(ROOT / "data/aa/coding_agents_manifest.json"),
         "rows": {row["id"]: {"label": row["label"]} for row in capture["configurations"]}}))
    (work / "data/aa/coding_agents_capture.json").write_text(json.dumps(capture))
    before = {str(path.relative_to(work)): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in (work / "research/2026-12-27-refresh/aa").iterdir()}
    result = subprocess.run([sys.executable, "-I", str(work / "research/2026-12-27-refresh/aa/build_inputs.py")],
                            cwd=work, capture_output=True, text=True, timeout=120)
    assert result.returncode != 0, result.stdout[-2000:]
    after = {str(path.relative_to(work)): hashlib.sha256(path.read_bytes()).hexdigest()
             for path in (work / "research/2026-12-27-refresh/aa").iterdir()}
    assert before == after, "pre-flight guard wrote files before exiting"


def test_missing_leaves_header_names_the_pages_capture_date_not_the_cohort_date():
    """L1 (Verifier): missing-aa-leaves.md's preamble says the pages were captured on aa-pages.json
    `capturedAt` (date part); the 2026-12-17 date there is only the cohort comparison clause."""
    captured = load(AA / "aa-pages.json")["capturedAt"][:10]
    header = (AA / "missing-aa-leaves.md").read_text().splitlines()[2]
    assert f"(captured {captured})" in header
    assert "(captured 2026-12-17)" not in header
    assert "not in the 2026-12-17 cohort" in header
    source = (AA / "build_inputs.py").read_text()
    assert "(captured 2026-12-17)" not in source
    assert "pages_doc['capturedAt'][:10]" in source or 'pages_doc["capturedAt"][:10]' in source
