"""WBS 2.3 objection M1 (2026-12-27 refresh): the Coding Agent manifest `other` reasons are
recomputed from the current cohort, and build_inputs.py's previous-manifest input is pinned under
research/2026-12-27-refresh/aa/pins/ (byte-exact `git show 303f73b8:data/aa/coding_agents_manifest.json`, sha256 b459d0d7...a36),
so a post-apply rerun is idempotent instead of reading the applied manifest back as "previous".

Red first (pre-fix): `manifest_other_reason` does not exist in build_inputs.py, and the two stale rows
keep "another effort or variant of a cohort model, not a cohort configuration" though Claude Haiku 5.5
and Claude Opus 5.5 are no longer cohort families.
"""

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AA = ROOT / "research/2026-12-27-refresh/aa"
PINS = AA / "pins"
DEC17 = "research/2026-12-17-ember-1-1-admission"
ERRATUM = ROOT / "research/2026-12-27-refresh/notes/wbs2.2-erratum.md"
PREV_MANIFEST_SHA = "b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36"
# v-f-w22-post M1 (M1-rung2): inventory + footnote-register pins are the exact 303f73b8 data blobs.
PREV_INVENTORY_SHA = "e64b87506cd39a1b9ea5cadfc55d0e71baec32bfa9d0b86f1d680cec88e95bf6"  # 303f73b8:data/aa_reconciliation_inventory.json
PREV_REGISTER_SHA = "9d4f3f2f92ea8c86d2c7f68310d6f20e0bc29b2e9979d07950a98efc7c121eda"  # 303f73b8:data/aa/aa_footnote_register.json
PREV_COHORT_SHA = "5b52f23259ae9785394b9ccb0a61dd79df486410d499d966e7581f62b7446287"  # 303f73b8:research/2026-12-17-ember-1-1-admission/aa/cohort.json
PINNED_INPUTS = [(PINS / "coding_agents_manifest.json", PREV_MANIFEST_SHA),
                 (PINS / "aa_reconciliation_inventory.json", PREV_INVENTORY_SHA),
                 (PINS / "footnote_register.json", PREV_REGISTER_SHA),
                 (PINS / "previous_cohort.json", PREV_COHORT_SHA)]
GENERATED_REASONS = {
    "several models in one row (E267)",
    "another effort or variant of a cohort model, not a cohort configuration",
    "model outside the cohort (O51)",
}


def load_build_inputs():
    spec = importlib.util.spec_from_file_location("build_inputs_manifest_reason", AA / "build_inputs.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load(path):
    return json.loads(Path(path).read_text())


def test_on_disk_manifest_reasons_match_current_cohort():
    """M1 rows: Haiku 5.5 (Max) / Opus 5.5 (Medium) left the cohort -> "model outside the cohort (O51)";
    every retained `other` reason is the reason recomputed for the current cohort."""
    module = load_build_inputs()
    recompute = module.manifest_other_reason
    manifest = load(AA / "coding_agents_manifest.json")
    mapping = load(AA / "aa_mapping.json")
    cohort_models = {row["family"] for row in mapping}
    from valuerank import value_v3 as v

    for row_id, row in manifest["rows"].items():
        if row["classification"] != "other":
            continue
        parsed = v.parse_agent_label(row["label"])
        model = (parsed or {}).get("model") or ""
        assert row["reason"] == recompute(row["label"], model, parsed is None, cohort_models), row["label"]
    by_label = {row["label"]: row for row in manifest["rows"].values()}
    for label in ("Claude Code - Claude Haiku 5.5 (Max)", "Claude Code - Claude Opus 5.5 (Medium, Default Fallback)"):
        assert by_label[label]["reason"] == "model outside the cohort (O51)", label


def test_recompute_ignores_a_stale_generated_previous_reason_but_keeps_a_hand_written_one():
    module = load_build_inputs()
    recompute = module.manifest_other_reason
    cohort = {"Claude Opus 5.6", "GPT-6 Luna"}
    # model no longer in the cohort: a stale generated "another effort..." must not survive
    assert recompute("Claude Code - Claude Haiku 5.5 (Max)", "Claude Haiku 5.5", False, cohort,
                     previous_reason="another effort or variant of a cohort model, not a cohort configuration") \
        == "model outside the cohort (O51)"
    # multi-model row: generated "several models..." wins
    assert recompute("Devin - A Max + B High", "A Max + B High", True, cohort,
                     previous_reason="model outside the cohort (O51)") == "several models in one row (E267)"
    # cohort family, wrong effort: generated "another effort..."
    assert recompute("Codex - GPT-6 Luna (Max)", "GPT-6 Luna", False, cohort,
                     previous_reason="model outside the cohort (O51)") \
        == "another effort or variant of a cohort model, not a cohort configuration"
    # a hand-written previous reason (not one of the generated ones) is kept
    assert recompute("Codex - GPT-6 Luna (Max)", "GPT-6 Luna", False, cohort,
                     previous_reason="editor note: reviewed by hand") == "editor note: reviewed by hand"


def test_previous_manifest_input_is_pinned_under_aa_pins():
    """Idempotence: prev_mani is read from the pinned copy under aa/pins/ (sha256 recorded), not data/."""
    assert hashlib.sha256((PINS / "coding_agents_manifest.json").read_bytes()).hexdigest() == PREV_MANIFEST_SHA
    source = (AA / "build_inputs.py").read_text()
    assert hashlib.sha256((AA / "build_inputs.py").read_bytes()).hexdigest()  # the file under test exists
    assert "coding_agents_manifest.json" in source
    assert PREV_MANIFEST_SHA in source, "pinned previous-manifest sha256 not recorded in build_inputs.py"
    assert "PREV_MANIFEST_PATH" in source
    # the pinned copy is still the v3.13.0 manifest (81 rows: 26 new + 1 relabelled + 0 vanished vs capture)
    prev = load(PINS / "coding_agents_manifest.json")
    capture = load(AA / "coding_agents_capture.json")
    cap_ids = {row["id"] for row in capture["configurations"]}
    assert len(cap_ids - set(prev["rows"])) == 26
    assert [row["id"] for row in capture["configurations"] if row["id"] in prev["rows"]
            and prev["rows"][row["id"]]["label"] != row["label"]] and len(prev["rows"]) == 81
    assert not (set(prev["rows"]) - cap_ids)
    assert GENERATED_REASONS  # referenced for readers; the recompute rule itself is tested above


def test_previous_inputs_are_pinned_to_exact_303f73b8_bytes():
    """v-f-w22-post M1 (M1-rung2): inventory + register pins are byte-exact 303f73b8 blobs,
    recorded as sha256 constants in build_inputs.py (not comments only), and the false
    'byte-identical' claim about the old Dec-17 inventory copy is gone."""
    for path, sha in PINNED_INPUTS:
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sha, path.name
    module = load_build_inputs()
    assert module.PREV_INVENTORY_SHA256 == PREV_INVENTORY_SHA
    assert module.PREV_REGISTER_SHA256 == PREV_REGISTER_SHA
    assert module.PREV_MANIFEST_SHA256 == PREV_MANIFEST_SHA
    source = (AA / "build_inputs.py").read_text()
    # History-free (CI depth-1 safe): no live `git show 303f73b8`. Each pin file must also hash to a
    # literal sha256 written here, proven equal to the 303f73b8 blob at pin creation, so the check is
    # independent of the PREV_* constants above and of build_inputs.py.
    expected_303f73b8_sha256 = {
        # 303f73b8:data/aa/coding_agents_manifest.json
        "coding_agents_manifest.json": "b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36",
        # 303f73b8:data/aa_reconciliation_inventory.json
        "aa_reconciliation_inventory.json": "e64b87506cd39a1b9ea5cadfc55d0e71baec32bfa9d0b86f1d680cec88e95bf6",
        # 303f73b8:data/aa/aa_footnote_register.json
        "footnote_register.json": "9d4f3f2f92ea8c86d2c7f68310d6f20e0bc29b2e9979d07950a98efc7c121eda",
        # 303f73b8:research/2026-12-17-ember-1-1-admission/aa/cohort.json
        "previous_cohort.json": "5b52f23259ae9785394b9ccb0a61dd79df486410d499d966e7581f62b7446287",
    }
    assert {path.name for path, _ in PINNED_INPUTS} == set(expected_303f73b8_sha256)
    for path, sha in PINNED_INPUTS:
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == sha == expected_303f73b8_sha256[path.name], path.name
    assert "byte-identical to the 303f73b8" not in source
    assert "values the applied copies carry, so the pin changes no output bytes" not in source


def test_pinned_inventory_header_fields_match_current_output_headers():
    """Output-neutrality guard for the M1-rung2 pin swap: build_inputs reads only the 5 header
    fields from the pinned inventory; they must equal the current output's headers, so swapping
    the Dec-17 proposal copy for the exact 303f73b8 blob changes no output byte."""
    pinned = load(PINS / "aa_reconciliation_inventory.json")
    current = load(AA / "aa_reconciliation_inventory.json")
    for key in ("mode", "intelligenceIndexPrecision", "nearFrontierPolicy", "requiredFamilyPolicy", "nearFrontierFamilyPolicy"):
        assert pinned[key] == current[key], key


def test_every_pinned_previous_input_lives_under_aa_pins():
    """Verifier H: build_inputs.py reads each previous-release input only from research/2026-12-27-refresh/aa/pins/
    (byte-exact 303f73b8 copies), never from the closed research/2026-12-17-ember-1-1-admission/ folder."""
    module = load_build_inputs()
    for path, _sha in module.PINNED_PREVIOUS_INPUTS:
        assert Path(path).resolve().is_relative_to(PINS.resolve()), (
            f"{Path(path).name} is pinned at {path}, not under {PINS.relative_to(ROOT)}/")
    assert sorted((Path(p).name, s) for p, s in module.PINNED_PREVIOUS_INPUTS) == sorted(
        (Path(p).name, s) for p, s in PINNED_INPUTS)


def test_dec17_release_folder_has_no_diff_from_head():
    """Verifier H: the closed 2026-12-17 release folder is not edited: no tracked change against HEAD
    and no untracked file."""
    diff = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", f"{DEC17}/"], cwd=ROOT)
    stat = subprocess.run(["git", "diff", "--stat", "HEAD", "--", f"{DEC17}/"], cwd=ROOT,
                          capture_output=True, text=True).stdout
    assert diff.returncode == 0, f"{DEC17}/ differs from HEAD:\n{stat}"
    untracked = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "--", f"{DEC17}/"],
                               cwd=ROOT, capture_output=True, text=True, check=True).stdout
    assert untracked == "", f"untracked files in {DEC17}/: {untracked}"


def test_erratum_names_the_chart_circle_field_the_source_carries():
    """Verifier M: erratum line 26 names the chart's circle-count field as chart-capture.json carries it."""
    text = ERRATUM.read_text()
    assert "chartCount" not in text
    named = re.search(r"circles from chart-capture\.json `?(\w+)", text)
    assert named is not None, "erratum no longer names the chart circle field"
    chart_keys = set(load(AA / "chart-capture.json"))
    assert named.group(1) in chart_keys, f"erratum names {named.group(1)!r}; chart-capture.json does not carry it"


def test_provenance_note_carries_the_full_head_sha_of_the_dec17_inventory():
    """Verifier L: build_inputs.py's provenance note names the closed Dec-17 inventory's real sha256
    (git show HEAD:<path> | sha256), not the abbreviated typo `aefa7170...v7896`."""
    blob = subprocess.check_output(["git", "show", f"HEAD:{DEC17}/aa/aa_reconciliation_inventory.json"], cwd=ROOT)
    head_sha = hashlib.sha256(blob).hexdigest()
    source = (AA / "build_inputs.py").read_text()
    assert "aefa7170...v7896" not in source
    assert head_sha in source, f"provenance note does not carry the HEAD sha256 {head_sha}"
