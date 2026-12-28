"""WBS 1.2b (2026-12-27 refresh): build_inputs.py leaf readers, CritPt removal, header date, pre-flight guard.

Red first. The leaf readers follow the 1.2 rule (E368/E369/E367): FrontierCode 2.0 reads the new field
`frontiercode20` first, then the old `frontierCode20`, and never the bare `frontiercode`;
AutomationBench reads `automationbenchPartialScore` only (the old `automationBenchPartialScore` never
fills it); the dead CritPt v2 entry is dropped from leaves_cfg; the footnote-register header date is
taken from aa-pages.json `capturedAt`, not the CLEAN_DATE literal. Post-apply (f-w22-post, v-f-w22-post
M2): the old 1.2b pre-flight guard (refuse when data/ already holds every capture id) is replaced by
sha256 pins on the three previous-release inputs; a copied tree carrying the pins must refuse on a
mutated pin (naming it, writing nothing) and rerun idempotently when they are intact.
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


PIN_FILES = ["coding_agents_manifest.json", "aa_reconciliation_inventory.json", "footnote_register.json",
             "previous_cohort.json"]


def _copied_tree(tmp_path):
    """Copied tree with the pinned previous-release inputs under aa/pins/ (WBS 2.3 M1; Verifier H moved them
    out of research/2026-12-17-*). No research/2026-12-17-* folder is created, so a run that still reads it fails."""
    work = tmp_path / "tree"
    (work / "research/2026-12-27-refresh/aa/pins").mkdir(parents=True)
    for name in PIN_FILES:
        (work / "research/2026-12-27-refresh/aa/pins" / name).write_bytes((AA / "pins" / name).read_bytes())
    # every input main() reads, so a run without the pin assert would write outputs
    for name in ["chart-capture.json", "cohort.json", "aa-pages.json", "urls.json",
                 "previous-frontier-capture.json", "coding_agents_capture.json", "cost_charts_capture.json",
                 "build_inputs.py"]:
        (work / "research/2026-12-27-refresh/aa" / name).write_bytes((AA / name).read_bytes())
    # data/ manifest already current (all capture ids): post-pin this must NOT refuse.
    (work / "data/aa").mkdir(parents=True, exist_ok=True)
    capture = load(AA / "coding_agents_capture.json")
    (work / "data/aa/coding_agents_manifest.json").write_text(json.dumps(
        {**load(ROOT / "data/aa/coding_agents_manifest.json"),
         "rows": {row["id"]: {"label": row["label"]} for row in capture["configurations"]}}))
    # valuerank imports resolve from the real package (PYTHONPATH order puts the copied
    # tree's empty stub first, so no stub valuerank/ is created here).
    return work


def _tree_shas(work):
    aa_dir = work / "research/2026-12-27-refresh/aa"
    return {str(path.relative_to(work)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in aa_dir.iterdir() if path.is_file()}


def _run_copied(work):
    # -I ignores PYTHONPATH, so valuerank resolves via build_inputs.py's own sys.path insert
    # (ROOT = copied tree). Symlink the real package in as `valuerank` so value_v3/basket load;
    # HERE/DATA still point inside the copied tree (build_inputs derives them from __file__).
    link = work / "valuerank"
    if not link.exists():
        link.symlink_to(ROOT / "valuerank", target_is_directory=True)
    return subprocess.run([sys.executable, "-I", str(work / "research/2026-12-27-refresh/aa/build_inputs.py")],
                          cwd=work, capture_output=True, text=True, timeout=300)


@pytest.mark.parametrize("pin_name", PIN_FILES)
def test_mutated_pin_refuses_naming_the_pin_and_writes_nothing(tmp_path, pin_name):
    """M2(a): one flipped byte in any pinned previous input -> non-zero exit naming that pin,
    no output written. The pin must be present (copied) so the assert, not FileNotFoundError,
    is what fires."""
    work = _copied_tree(tmp_path)
    pin = work / "research/2026-12-27-refresh/aa/pins" / pin_name
    data = bytearray(pin.read_bytes()); data[100] ^= 1; pin.write_bytes(bytes(data))
    before = _tree_shas(work)
    result = _run_copied(work)
    assert result.returncode != 0, result.stdout[-2000:]
    assert pin_name in (result.stdout + result.stderr), result.stderr[-2000:]
    assert "FileNotFoundError" not in (result.stdout + result.stderr)
    assert _tree_shas(work) == before, "pin refusal wrote files before exiting"


def test_intact_pins_rerun_idempotently_in_copied_tree(tmp_path):
    """M2(b): intact pins + a data/ manifest that already holds every capture id rerun
    idempotently (exit 0, identical output sha256s on the second run)."""
    work = _copied_tree(tmp_path)
    assert not (work / "research/2026-12-17-ember-1-1-admission").exists()
    first = _run_copied(work)
    assert first.returncode == 0, first.stderr[-3000:]
    first_shas = _tree_shas(work)
    second = _run_copied(work)
    assert second.returncode == 0, second.stderr[-3000:]
    assert _tree_shas(work) == first_shas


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
