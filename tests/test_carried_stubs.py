"""WBS 2.1 (2026-12-27 refresh): the five carried-page stubs (E370).

Each `error` entry in aa/aa-pages.json is replaced on disk (before apply_aa.py) by an exact-shape stub
written by research/2026-12-27-refresh/aa/write_carried_stubs.py; build_inputs.py no longer copies whole
Dec-17 `model` payloads. Red tests first against the readers that touch `model`
(build_aa_metrics snapshot entry + identity checks; value_v3 pages assembly, leaf_evidence,
incomplete_configurations, check_surface_notes, aa_state_reconciliation, check_regime_bounds,
check_cognition_fills).
"""

import copy
import importlib.util
import json
from pathlib import Path

import pytest

from valuerank import build_aa_metrics as bam
from valuerank import value_v3 as v

ROOT = Path(__file__).resolve().parents[1]
AA = ROOT / "research/2026-12-27-refresh/aa"
PREV = ROOT / "research/2026-12-17-ember-1-1-admission/aa/aa-pages.json"
CARRIED = ["gpt-6.2-astra-xhigh", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-astra-medium", "gpt-6.2-astra-high"]


def load(path):
    return json.loads(Path(path).read_text())


def mapping_row(model_id):
    return next(row for row in load(ROOT / "data/aa_mapping.json") if row["id"] == model_id)


def prev_page(model_id):
    return next(page for page in load(PREV)["pages"] if page["id"] == model_id)


def stub_model(model_id):
    """The exact plan-2.1 stub `model` payload for one carried id."""
    row = mapping_row(model_id)
    return {"slug": row["aaSlug"], "effort": {"slug": row["aaVariant"]}, "notes": []}


def stub_page(model_id):
    row = mapping_row(model_id)
    return {"id": model_id, "url": row["urls"][0], "requestedName": row["displayName"], "carried": True,
            "capture": {"observedAt": load(PREV)["capturedAt"]}, "model": stub_model(model_id)}


def load_writer():
    path = AA / "write_carried_stubs.py"
    assert path.exists(), "write_carried_stubs.py does not exist yet (WBS 2.1)"
    spec = importlib.util.spec_from_file_location("write_carried_stubs", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------- write_carried_stubs

def test_writer_builds_exact_stub_shape_from_mapping_and_dec17_page():
    writer = load_writer()
    current = load(AA / "aa-pages.json")
    built = writer.build_stubs(copy.deepcopy(current), load(ROOT / "data/aa_mapping.json"), load(PREV))
    by_id = {page["id"]: page for page in built["pages"]}
    for model_id in CARRIED:
        page = by_id[model_id]
        prev = prev_page(model_id)
        assert set(page) == {"id", "url", "requestedName", "carried", "capture", "model"}, model_id
        assert page["carried"] is True and "error" not in page
        assert page["requestedName"] == mapping_row(model_id)["displayName"]
        assert page["capture"] == {"observedAt": load(PREV)["capturedAt"]}
        assert page["capture"]["observedAt"].startswith("2026-12-17T")
        # exactly slug/effort/notes: no metrics, no costs, no other model keys (no Dec-17 value copied)
        assert set(page["model"]) == {"slug", "effort", "notes"}
        assert page["model"]["slug"] == mapping_row(model_id)["aaSlug"] == prev["model"]["slug"]
        assert page["model"]["effort"] == {"slug": mapping_row(model_id)["aaVariant"]}
        assert page["model"]["effort"]["slug"] == prev["model"]["effort"]["slug"]
        assert page["model"]["notes"] == []
    # non-carried pages and the document stamp are untouched
    assert built["capturedAt"] == current["capturedAt"] and built["benchmarkVersion"] == current["benchmarkVersion"]
    for page in current["pages"]:
        if page["id"] not in CARRIED:
            assert by_id[page["id"]] == page


def test_writer_is_idempotent_on_an_already_stubbed_document():
    writer = load_writer()
    once = writer.build_stubs(copy.deepcopy(load(AA / "aa-pages.json")), load(ROOT / "data/aa_mapping.json"), load(PREV))
    twice = writer.build_stubs(copy.deepcopy(once), load(ROOT / "data/aa_mapping.json"), load(PREV))
    dump = lambda doc: json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
    assert dump(twice) == dump(once)


def test_writer_rebuilds_and_revalidates_a_corrupted_existing_stub():
    """L2 (Verifier): an existing stub is never kept unvalidated: a corrupted one (wrong slug, extra
    metrics) is rebuilt to the exact mapping/Dec-17-derived shape on rerun."""
    writer = load_writer()
    mapping = load(ROOT / "data/aa_mapping.json")
    good = load(AA / "aa-pages.json")
    bad = copy.deepcopy(good)
    entry = next(page for page in bad["pages"] if page["id"] == "gpt-6.1-sol")
    entry["model"]["slug"] = "wrong-slug"
    entry["model"]["intelligenceIndex"] = 99
    rebuilt = writer.build_stubs(bad, mapping, load(PREV))
    assert next(page for page in rebuilt["pages"] if page["id"] == "gpt-6.1-sol") == next(page for page in good["pages"] if page["id"] == "gpt-6.1-sol")


def test_aa_pages_on_disk_has_five_exact_stubs_after_writer_runs():
    doc = load(AA / "aa-pages.json")
    assert doc["capturedAt"].startswith("2026-12-26T")  # document stamp stays new (v5.1.1 capture)
    by_id = {page["id"]: page for page in doc["pages"]}
    assert [pid for pid, page in by_id.items() if page.get("carried")] == CARRIED or \
        sorted(pid for pid, page in by_id.items() if page.get("carried")) == sorted(CARRIED)
    for model_id in CARRIED:
        page = by_id[model_id]
        assert set(page) == {"id", "url", "requestedName", "carried", "capture", "model"}
        assert set(page["model"]) == {"slug", "effort", "notes"}
        assert "error" not in page


# ---------------------------------------------------------------- build_aa_metrics reader

def test_build_aa_metrics_takes_a_carried_stub_and_publishes_no_aa_leaf_or_cost(tmp_path, monkeypatch):
    """build_aa_metrics.py:273/:284-290: snapshot_entry['model'] + identity checks pass on the stub;
    every metric (hence every AA leaf and the AA cost) stays None (E370)."""
    model_id = "gpt-6.2-astra-xhigh"
    snapshot = {"capturedAt": "2026-12-26T23:04:25Z",
                "pages": [{**stub_page(model_id), "capture": {"status": 200}}]}
    (tmp_path / "snapshot.json").write_text(json.dumps(snapshot))
    (tmp_path / "mapping.json").write_text(json.dumps([mapping_row(model_id)]))
    (tmp_path / "extract.json").write_text(json.dumps([{"id": model_id, "displayName": "GPT-6.2 Astra (xhigh)",
                                                         "url": stub_page(model_id)["url"]}]))
    (tmp_path / "provider_claims.json").write_text(json.dumps({"claims": [], "policy": None}))
    monkeypatch.setattr(bam, "SNAPSHOT_PATH", tmp_path / "snapshot.json")
    monkeypatch.setattr(bam, "MAPPING_PATH", tmp_path / "mapping.json")
    monkeypatch.setattr(bam, "EXTRACT_PATH", tmp_path / "extract.json")
    monkeypatch.setattr(bam, "OUTPUT_PATH", tmp_path / "aa_metrics.json")
    monkeypatch.setattr(bam, "COVERAGE_PATH", tmp_path / "coverage.json")
    monkeypatch.setattr(bam, "DATA", tmp_path)
    monkeypatch.setattr(bam, "ROOT", tmp_path)  # SNAPSHOT_PATH.relative_to(ROOT) in main()
    assert bam.main() == 0
    model = load(tmp_path / "aa_metrics.json")["models"][model_id]
    assert model["aaSlug"] == mapping_row(model_id)["aaSlug"]
    assert model["aaVariant"] == mapping_row(model_id)["aaVariant"]
    assert all(value is None for value in model["metrics"].values()), model["metrics"]
    assert all(value is None for value in model["supplemental"].values()), model["supplemental"]
    assert model["intelligenceIndexStatus"] == "missing"


# ---------------------------------------------------------------- value_v3 readers

def test_value_v3_pages_assembly_and_leaf_evidence_take_the_stub():
    """value_v3.py pages assembly (:315/:1113 by model.slug) and leaf_evidence (the :1443-area readers):
    the stub loads, publishes no AA-sourced leaf, and its basket cost is None (E370)."""
    pages = {page["model"]["slug"]: page["model"] for page in [stub_page("gpt-6.1-sol")]}
    assert pages["gpt-6-1-sol"] == stub_model("gpt-6.1-sol")
    evidence = v.leaf_evidence("gpt-6.1-sol", "max", stub_model("gpt-6.1-sol"), [], None, {}, {})
    assert evidence["observations"] == {} and evidence["provenance"] == {}
    components, reconciliation = v.row_components(stub_model("gpt-6.1-sol"), None, {})
    assert components == {} and reconciliation["publishedTotalUsd"] is None
    assert v.basket.row_cost(components, ["frontiercode-2-0"])["costUsd"] is None


def test_incomplete_configurations_lists_a_carried_stub_with_only_the_cognition_fill(tmp_path):
    """value_v3.incomplete_configurations: a stub configuration is listed (not ranked), missing every
    leaf except frontierCode, which the O153 supplement fills."""
    documents = {"snapshot": {"pages": [stub_page("gpt-6.1-sol")]},
                 "bugHunt": {"models": []}, "tb4": {"rows": [], "providerClaims": []},
                 "leafEvidence": load(ROOT / "data/leaf_evidence.json"), "sweTracks": {"sources": {}, "records": []}}
    configuration = {"id": "gpt-6.1-sol", "name": "GPT-6.1 Sol (max)", "effort": "max", "aaSlug": "gpt-6-1-sol"}
    (entries,) = v.incomplete_configurations([configuration], documents)
    assert entries["id"] == "gpt-6.1-sol"
    assert "frontierCode" not in entries["missing"]
    assert {"terminalBench", "automationBench", "frontierPhysics"} <= set(entries["missing"])


def test_check_surface_notes_and_aa_state_reconciliation_take_the_stub():
    snapshot = {"capturedAt": "2026-12-26T23:04:25Z", "pages": [stub_page("gpt-6.1-sol")]}
    v.check_surface_notes({"snapshot": snapshot}, {"notes": []})  # notes: [] on the stub model
    result = v.aa_state_reconciliation([], [stub_page("gpt-6.1-sol")])
    assert result["reconciled"] == 0


def test_check_regime_bounds_tolerates_a_carried_stub_without_release_date():
    """A carried stub has no releaseDate; a route's modelLaunchedOn cannot be checked against it and
    must not stop the build when its id is named in carried_ids. A full page with a wrong releaseDate still stops."""
    routes = [{"id": "chatgpt-pro500-gpt61sol-semianalysis", "modelIds": ["gpt-6.1-sol"], "modelLaunchedOn": "2026-09-29"}]
    v.check_regime_bounds(routes, {"gpt-6.1-sol": stub_model("gpt-6.1-sol")}, [], carried_ids={"gpt-6.1-sol"})  # must not raise
    full_page = {**stub_model("gpt-6.1-sol"), "releaseDate": "2026-01-01"}
    with pytest.raises(ValueError, match="modelLaunchedOn"):
        v.check_regime_bounds(routes, {"gpt-6.1-sol": full_page}, [], carried_ids=set())


def test_check_regime_bounds_does_not_exempt_a_full_page_missing_release_date():
    """H1 (Verifier): only ids named in carried_ids are exempt; a non-carried page lacking releaseDate stops."""
    routes = [{"id": "r", "modelIds": ["gpt-6.1-sol"], "modelLaunchedOn": "1999-01-01"}]
    full = {**stub_model("gpt-6.1-sol"), "intelligenceIndex": 50}  # no releaseDate, not carried
    with pytest.raises(ValueError, match="is not AA's release date"):
        v.check_regime_bounds(routes, {"gpt-6.1-sol": full}, [])  # default carried_ids: nothing exempt
    with pytest.raises(ValueError, match="is not AA's release date"):
        v.check_regime_bounds(routes, {"gpt-6.1-sol": full}, [], carried_ids=set())
    v.check_regime_bounds(routes, {"gpt-6.1-sol": stub_model("gpt-6.1-sol")}, [], carried_ids={"gpt-6.1-sol"})
    v.check_regime_bounds(routes, {}, [])  # a model absent from pages is still skipped


def test_check_cognition_fills_with_the_five_stubs_present_fraction_contract():
    """E370/O153 + D-units: with the five stubs present, check_cognition_fills passes only while each
    stub's O153 supplement is recorded at the fraction contract (unit fraction, value = Cognition
    percent/100). Red first: a stub without its supplement stops the build. If the parallel
    f-w3d-units lane has not landed, this fails only on unit/value and goes green when it lands."""
    cog = load(ROOT / "data/cognition_frontiercode.json")
    documents = {"leafEvidence": load(ROOT / "data/leaf_evidence.json"), "tb4": {"providerClaims": []}}
    chosen = v.leaf_supplements(documents)

    def rows_with(chosen_):
        rows = []
        for model_id in CARRIED:
            evidence = v.leaf_evidence(model_id, mapping_row(model_id)["aaVariant"], stub_model(model_id), [], None, chosen_)
            rows.append({"id": model_id, "configurationId": model_id, "evidence": evidence})
        return rows

    for model_id in CARRIED:
        entry = next(item for item in documents["leafEvidence"]["supplements"]
                     if item.get("modelId") == model_id and item.get("leaf") == "frontierCode")
        assert entry["unit"] == "fraction", model_id
        assert entry["value"] == pytest.approx(v.cognition_score(cog, model_id) / 100)
    rows = rows_with(chosen)
    v.check_cognition_fills(rows, cog)  # passes with the five stubs + supplements present
    assert all(set(row["evidence"]["observations"]) == {"frontierCode"} for row in rows)
    reduced = copy.deepcopy(documents)
    reduced["leafEvidence"]["supplements"] = [
        item for item in reduced["leafEvidence"]["supplements"]
        if not (item.get("modelId") == CARRIED[0] and item.get("leaf") == "frontierCode")]
    with pytest.raises(ValueError, match="O153"):
        v.check_cognition_fills(rows_with(v.leaf_supplements(reduced)), cog)


# ---------------------------------------------------------------- build_inputs Dec-17 copy (2.1 part)

def test_build_inputs_no_longer_copies_dec17_model_payloads_and_asserts_stubs():
    """2.1: build_inputs.py :48-50 (whole Dec-17 `model` payloads merged into `pages`) is deleted;
    replaced by asserts that every cohort id is in pages and the 5 carried ids are exact stubs."""
    source = (AA / "build_inputs.py").read_text()
    assert "PREV_PAGES" not in source
    assert "carried" in source
