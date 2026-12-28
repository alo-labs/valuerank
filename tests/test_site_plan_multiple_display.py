"""x-72b rework: the multiple printed beside a plan cost is the one the cost was scored at (E74), with its range labelled."""

from __future__ import annotations

import html as htmllib
import json
import re
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from valuerank.site import build as site_build

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "valuerank" / "site" / "templates"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "site" / "templates"


def _env():
    env = Environment(loader=FileSystemLoader(str(TEMPLATES)), autoescape=select_autoescape(["html"]), undefined=StrictUndefined)
    versions = site_build.asset_versions(site_build.ASSETS_DIR)
    env.globals.update(asset=lambda path: site_build.versioned_asset(versions, path), importMap=site_build.import_map(versions))
    return env


def _render(name, change):
    page = json.loads((FIXTURES / f"{name}.json").read_text())
    change(page)
    return _env().get_template(f"{name}.html").render(site=json.loads((FIXTURES / "_site.json").read_text()), page=page)


def _text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", html)))


RANGE = {"valueMultipleLower": 10.92, "valueMultipleUpper": 12.05}


def test_worked_example_shows_the_scored_multiple_and_the_range():
    def change(page):
        page["workedExample"]["models"][0].update(valueMultiple=11.48, comparisonMultiple=10.92, **RANGE)

    text = _text(_render("plans", change))
    assert "10.92× (range 10.92–12.05, central 11.48; scored at the lower bound, E74)" in text


def test_worked_example_without_a_range_shows_the_multiple_unlabelled():
    def change(page):
        page["workedExample"]["models"][0].update(valueMultiple=10.7, comparisonMultiple=10.7, valueMultipleLower=None, valueMultipleUpper=None)

    html = _render("plans", change)
    assert "10.70&times;" in html and "scored at the lower bound" not in html.split('id="routes"')[0]


def test_route_table_labels_a_central_multiple_that_has_a_range():
    def change(page):
        page["routesByProvider"]["Alpha Labs"][0].update(valueMultiple=11.48, **RANGE)

    # v-72b2 Lows: the headline multiple is at the range note's 2dp, and the routes table, which shows no cost, does not
    # say what the cost is scored at (that clause stays where a cost is computed: worked example, model route table).
    html = _render("plans", change)
    routes = _text(html.split('id="routes"', 1)[1])
    assert "11.48× (range 10.92–12.05)" in routes
    assert "scored at the lower bound" not in routes


def test_model_page_route_row_shows_the_scored_multiple_and_range():
    def change(page):
        page["plans"][0].update(valueMultiple=11.48, comparisonMultiple=10.92, **RANGE)

    text = _text(_render("model", change))
    assert "10.92× (range 10.92–12.05, central 11.48; scored at the lower bound, E74)" in text
