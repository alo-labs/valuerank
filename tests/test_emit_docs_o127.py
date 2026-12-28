"""WBS 6b (O127): routes admitted at an earlier release keep counting after the
30-day window, and the report-cell disclosure names them with their admission
date(s). The routes named are those the plan_admission.py:520 predicate skips:
non-empty ``independentReports``, every report carrying ``admittedOn``, and no
supporting passing cell.
"""

from types import SimpleNamespace

from valuerank import emit_docs as ed

MODEL = "gpt-6.2-sol"
FAMILY = "GPT-6.2 Sol"
PLAN = "ChatGPT Plus"


def cell(status="fails: measured outside the report window"):
    return {
        "provider": "OpenAI",
        "plan": PLAN,
        "modelId": FAMILY,
        "unit": "week",
        "region": "global",
        "status": status,
        "listed": True,
        "reports": [{"excluded": None if status == "passes" else "measured outside the report window"}],
    }


def route(route_id, admitted):
    """A report route whose reports carry the given admittedOn stamps (None = unstamped)."""

    reports = []
    for index, stamp in enumerate(admitted):
        report = {"id": f"{route_id}-report-{index}"}
        if stamp:
            report["admittedOn"] = stamp
        reports.append(report)
    return {
        "id": route_id,
        "plan": PLAN,
        "modelIds": [MODEL],
        "valueMultipleKind": "end_user_report",
        "independentReports": reports,
    }


def facts(cells, routes):
    return SimpleNamespace(
        v3={"planAllowanceCells": cells, "rows": [{"id": MODEL}]},
        routes_document={"routes": routes},
        scores={"models": [{"id": MODEL, "family": FAMILY}]},
    )


def test_o127_sentence_names_stamped_route_without_passing_cell():
    """6b red (i): a non-2026-12-03 stamp and no passing cell prints the route id and its date."""

    text = ed.report_cells_markdown(facts([cell()], [route("route-stamped", ["2030-01-15", "2030-01-15"])]))
    assert "route-stamped" in text
    assert "2030-01-15" in text
    assert "O127" in text
    assert "30-day" in text


def test_o127_route_with_only_some_reports_stamped_is_not_named():
    """6b red (ii): a route with only some reports stamped is not named."""

    text = ed.report_cells_markdown(facts([cell()], [route("route-partial", ["2030-01-15", None])]))
    assert "route-partial" not in text
    assert "2030-01-15" not in text


def test_o127_registry_without_stamped_routes_prints_none():
    """6b red (iii): a registry without stamped routes prints no O127 sentence."""

    unstamped = route("route-unstamped", [None, None])
    no_reports = {
        "id": "route-no-reports",
        "plan": PLAN,
        "modelIds": [MODEL],
        "valueMultipleKind": "end_user_report",
        "independentReports": [],
    }
    text = ed.report_cells_markdown(facts([cell()], [unstamped, no_reports]))
    assert "route-unstamped" not in text
    assert "route-no-reports" not in text
    assert "O127" not in text


def test_o127_route_with_a_passing_cell_is_not_named():
    """The plan_admission.py:520 predicate skips only when no passing cell supports the route."""

    text = ed.report_cells_markdown(facts([cell(status="passes")], [route("route-supported", ["2030-01-15", "2030-01-15"])]))
    assert "route-supported" not in text


def test_o127_non_report_kind_route_is_not_named():
    """F1(a): plan_admission.py:513 gates the :520 skip to REPORT_KINDS routes."""

    assumption = route("route-assumption", ["2030-01-15", "2030-01-15"])
    assumption["valueMultipleKind"] = "user_assumption"
    text = ed.report_cells_markdown(facts([cell()], [assumption]))
    assert "route-assumption" not in text
    assert "O127" not in text

def test_o127_route_whose_only_model_left_cohort_is_not_named():
    """F1(b): plan_admission.py:515 iterates set(modelIds) & cohort only."""

    departed = route("route-departed", ["2030-01-15", "2030-01-15"])
    departed["modelIds"] = ["gpt-6.1-sol-departed"]
    text = ed.report_cells_markdown(facts([cell()], [departed]))
    assert "route-departed" not in text
    assert "O127" not in text

def test_o127_two_family_route_named_when_one_cohort_model_unsupported():
    """F1(c): :515-520 decide per model: one unsupported cohort model names the route."""

    other_model = "gemini-4-neon"
    other_family = "Gemini 4 Neon"
    two_family = route("route-two-family", ["2030-01-15", "2030-01-15"])
    two_family["modelIds"] = [MODEL, other_model]
    supported = SimpleNamespace(
        v3={"planAllowanceCells": [cell(status="passes")], "rows": [{"id": MODEL}, {"id": other_model}]},
        routes_document={"routes": [two_family]},
        scores={"models": [{"id": MODEL, "family": FAMILY}, {"id": other_model, "family": other_family}]},
    )
    text = ed.report_cells_markdown(supported)
    assert "route-two-family" in text
    assert "2030-01-15" in text
    assert "O127" in text

def test_o127_unlisted_passing_cell_does_not_support_stamped_route():
    """F2: a passes cell with listed=False is not a supporting passing cell."""

    unlisted_pass = cell(status="passes")
    unlisted_pass["listed"] = False
    f = facts([unlisted_pass], [route("route-unlisted-pass", ["2030-03-04", "2030-03-04"])])
    carried = ed._o127_carried_routes(f, f.v3["planAllowanceCells"])
    assert any("route-unlisted-pass" in item and "2030-03-04" in item for item in carried)
    text = ed.report_cells_markdown(f)
    assert "route-unlisted-pass" in text
    assert "2030-03-04" in text
    assert "O127" in text

def test_o127_one_date_per_route_when_report_dates_differ():
    """Admission dates differ within a route: each distinct date is printed for that route."""

    text = ed.report_cells_markdown(facts([cell()], [route("route-two-dates", ["2030-01-15", "2030-02-20"])]))
    assert "route-two-dates" in text
    assert "2030-01-15" in text
    assert "2030-02-20" in text
