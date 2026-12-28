"""Render every site template against hand-written fixture view models and check the DOM contract."""

from __future__ import annotations

import json
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from valuerank.site import build as site_build

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "valuerank" / "site" / "templates"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "site" / "templates"

FULL_PAGES = [
    "index", "rankings", "model", "models", "plans", "benchmarks",
    "benchmark_tb4", "ranking_bughunt", "methodology", "changelog", "data",
]
VOID = {"meta", "link", "img", "br", "hr", "input", "source", "col", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children, self.text = [], ""

    def walk(self):
        yield self
        for c in self.children:
            yield from c.walk()

    def all_text(self):
        return self.text + "".join(c.all_text() for c in self.children)


class Dom(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [], None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.text += data

    def find_all(self, tag=None, **attrs):
        out = []
        for n in self.root.walk():
            if tag and n.tag != tag:
                continue
            if all((k.replace("_", "-") in n.attrs and (v is True or n.attrs[k.replace("_", "-")] == v)) for k, v in attrs.items()):
                out.append(n)
        return out

    def one(self, tag=None, **attrs):
        found = self.find_all(tag, **attrs)
        assert len(found) == 1, f"expected exactly one {tag} {attrs}, found {len(found)}"
        return found[0]


@pytest.fixture(scope="module")
def env():
    environment = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html"]),
        undefined=StrictUndefined,
    )
    # The same asset helpers the generator installs (versioned stylesheet and script links, the module import map).
    versions = site_build.asset_versions(site_build.ASSETS_DIR)
    environment.globals.update(asset=lambda path: site_build.versioned_asset(versions, path), importMap=site_build.import_map(versions))
    return environment


def load(name):
    return json.loads((FIXTURES / f"{name}.json").read_text())


def render(env, name, template=None):
    site = load("_site")
    page = load(name)
    html = env.get_template(f"{template or name}.html").render(site=site, page=page)
    dom = Dom()
    dom.feed(html)
    return html, dom, page


@pytest.fixture(scope="module")
def pages(env):
    return {n: render(env, n) for n in FULL_PAGES}


@pytest.mark.parametrize("name", FULL_PAGES)
def test_exactly_one_h1_and_ordered_headings(pages, name):
    _, dom, _ = pages[name]
    heads = [int(n.tag[1]) for n in dom.root.walk() if re.fullmatch(r"h[1-6]", n.tag)]
    assert heads.count(1) == 1
    assert heads[0] == 1
    for prev, cur in zip(heads, heads[1:]):
        assert cur <= prev + 1, f"heading jump {prev}->{cur} in {name}"


@pytest.mark.parametrize("name", FULL_PAGES)
def test_head_meta_and_skip_link(pages, name):
    html, dom, page = pages[name]
    assert dom.one("title").all_text().strip() == page["title"]  # page titles carry the product name; no suffix is appended
    assert dom.one("link", rel="canonical").attrs["href"] == page["canonical"]
    names = {n.attrs.get("name") or n.attrs.get("property") for n in dom.find_all("meta")}
    assert {"description", "og:title", "og:description", "og:image", "og:url", "twitter:card"} <= names
    skip = dom.one("a", **{"class": "skip-link"})
    target = skip.attrs["href"].lstrip("#")
    mains = dom.find_all("main")
    assert len(mains) == 1 and mains[0].attrs["id"] == target
    assert "data-theme" in html and "localStorage" in html  # theme init snippet


@pytest.mark.parametrize("name", FULL_PAGES)
def test_chrome_nav_theme_footer(pages, name):
    html, dom, page = pages[name]
    btn = dom.one("button", id="menu-toggle")
    assert btn.attrs["aria-controls"] == "site-nav-links" and btn.attrs["aria-expanded"] == "false"
    ul = dom.one("nav", id="site-nav-links")
    labels = [a.all_text().strip() for a in ul.walk() if a.tag == "a" and "menu-only" not in a.attrs.get("class", "")]
    assert labels == ["Rankings", "Models", "Plans", "Benchmarks", "Methodology", "Changelog", "Data"]
    assert ul.walk() and [a.attrs["href"] for a in ul.walk() if a.tag == "a"][1] == "/models/"
    assert dom.one("button", id="theme-toggle").attrs["aria-label"] == "Toggle theme"
    assert dom.find_all("footer")
    srcs = [n.attrs.get("src", "") for n in dom.find_all("script", type="module")]
    assert [src.split("?v=")[0] for src in srcs] == page["scripts"]  # each page loads exactly its boot module
    assert all(re.fullmatch(r"[^?]+\?v=[0-9a-f]{12}", src) for src in srcs)  # by content-hashed address
    import_map = json.loads(dom.one("script", type="importmap").text)["imports"]
    assert all(import_map[src.split("?v=")[0]] == src for src in srcs)  # the import map names the same addresses
    assert dom.one("body").attrs["data-page"] == page["key"]
    assert "data-nav-toggle" in btn.attrs and "data-theme-toggle" in dom.one("button", id="theme-toggle").attrs
    assert "vr-theme" in html  # the inline snippet reads the key the scripts write


@pytest.mark.parametrize("name", FULL_PAGES)
def test_images_have_alt_and_no_inline_handlers(pages, name):
    html, dom, _ = pages[name]
    for img in dom.find_all("img"):
        assert "alt" in img.attrs
    for n in dom.root.walk():
        for a in n.attrs:
            assert not a.startswith("on"), f"inline handler {a} on {n.tag}"
    assert "javascript:" not in html


@pytest.mark.parametrize("name", FULL_PAGES)
def test_untrusted_strings_escaped(pages, name):
    html, _, _ = pages[name]
    assert "<b>x</b>" not in html
    if name not in ("rankings", "methodology", "data", "benchmarks"):
        assert "&lt;b&gt;x&lt;/b&gt;" in html


# template -> (view-model key, id of the embedded <script type="application/json">):
# rankings-data is rankings.json (answer page, instrument); page-data is the page's own document
EMBED = {
    "index": ("rankingsJson", "rankings-data"), "rankings": ("rankingsJson", "rankings-data"), "plans": ("plansJson", "page-data"),
    "benchmarks": ("benchmarksJson", "page-data"), "benchmark_tb4": ("tb4Json", "page-data"), "changelog": ("changelogJson", "page-data"),
    "ranking_bughunt": ("bugHuntJson", "page-data"),
}


@pytest.mark.parametrize("name,spec", sorted(EMBED.items()))
def test_embedded_json_equals_fixture(pages, name, spec):
    key, element_id = spec
    _, dom, page = pages[name]
    data = dom.one("script", id=element_id)
    assert data.attrs["type"] == "application/json"
    assert json.loads(data.all_text()) == page[key]
    assert "<" not in data.all_text()  # tojson must not emit raw tags


def test_basis_toggle_and_headlines(pages):
    for name in ("index", "rankings"):
        _, dom, _ = pages[name]
        group = dom.one("div", id="basis-toggle")
        assert "basis-toggle" in group.attrs["class"]
        assert group.attrs["role"] == "group" and group.attrs["aria-label"] == "Cost basis"
        btns = [n for n in group.walk() if n.tag == "button"]
        assert [(b.attrs["data-basis"], b.attrs["aria-pressed"]) for b in btns] == [("plan", "true"), ("api", "false")]
        assert [b.all_text().strip() for b in btns] == ["Plan ranking", "API ranking"]
        assert dom.find_all(**{"data-basis-label": True})
    _, dom, page = pages["index"]
    text = "".join(n.all_text() for n in dom.find_all(**{"data-basis-only": True}))
    assert page["headline"]["plan"] in text and page["headline"]["api"] in text


def test_cost_slider(pages):
    for name in ("index", "rankings"):
        _, dom, _ = pages[name]
        r = dom.one("input", id="cost-weight")
        assert r.attrs["type"] == "range" and r.attrs["min"] == "0" and r.attrs["max"] == "100" and r.attrs["step"] == "0.1"
        assert r.attrs["value"] == "25.0" and r.attrs["aria-describedby"] == "cost-weight-note"
        assert dom.one("output", id="cost-weight-value").attrs["for"] == "cost-weight"
        assert dom.one(id="cost-weight-note")


def test_rankings_instrument(pages):
    _, dom, page = pages["rankings"]
    table = dom.one("table", id="rankings-table")
    assert table.attrs["data-basis"] == "plan"
    head = dom.one("thead", id="rankings-head")  # server-rendered skeleton: default columns only; the script refills it
    ths = [n for n in head.walk() if n.tag == "th"]
    # evidence is footnoted, so the default grade column is never drawn
    assert [t.attrs["data-col"] for t in ths] == [c["key"] for c in page["columns"] if c["default"] and c["key"] != "grade"]
    for th in ths:
        assert th.attrs["scope"] == "col" and "aria-sort" in th.attrs
        assert any(c.tag == "button" and "sort-btn" in c.attrs.get("class", "") for c in th.walk())
    assert dom.one("th", **{"data-col": "overall"}).attrs["aria-sort"] == "descending"
    assert dom.one("tbody", id="rankings-body")
    assert dom.find_all(**{"data-state": "loading"})
    assert "hidden" in dom.one(id="rankings-empty").attrs and dom.one(id="rankings-error").attrs["role"] == "alert"
    assert not dom.find_all("template")  # rows are built by assets/js/rankings.js
    form = dom.one("form", id="filters")
    assert form.attrs["method"] == "get"
    names = {}
    for n in form.walk():
        if n.tag == "input":
            names.setdefault(n.attrs.get("name"), []).append(n)
    assert len(names["provider"]) == 3 and len(names["grade"]) == 5
    assert not any("checked" in n.attrs for n in names["provider"] + names["grade"])  # none selected = no filter
    assert {r.attrs["value"] for r in names["route"]} == {"all", "eligible", "unranked"}
    assert names["cov"][0].attrs["type"] == "range" and names["q"]
    assert dom.one("output", id="filter-cov-value")
    picker = dom.one("fieldset", id="column-picker")
    assert any(n.attrs.get("id") == "column-picker-list" for n in picker.walk())
    assert len(dom.find_all(**{"data-action": "reset-filters"})) == 2
    drawer = dom.one(id="compare-drawer")
    assert any(n.attrs.get("id") == "compare-body" for n in drawer.walk())
    assert any(n.attrs.get("id") == "compare-clear" for n in drawer.walk())
    assert dom.one("a", id="export-csv") and dom.one("a", id="export-json")
    assert dom.one("button", **{"data-share": True})
    notes = dom.one("section", id="evidence-notes")
    assert any(n.tag == "ol" and n.attrs.get("id") == "rankings-evidence" for n in notes.walk())  # filled by the script
    tabs = [n.attrs["data-chart-tab"] for n in dom.find_all("button", role="tab")]
    assert tabs == ["pareto", "decomposition", "displacement", "frontier2", "bubble", "heatmap"]
    for key in tabs:
        panel = dom.one("div", **{"data-chart-panel": key})
        assert any(n.attrs.get("data-chart") == key for n in panel.walk())  # the summary sits beside the chart in its panel
        assert any("data-chart-summary" in n.attrs for n in panel.walk())


def test_models_index(pages):
    _, dom, page = pages["models"]
    rows = [n for n in dom.one("tbody").walk() if n.tag == "tr"]
    assert [r.attrs["data-slug"] for r in rows] == [m["slug"] for m in page["models"]]
    links = [n.attrs["href"] for n in dom.one("tbody").walk() if n.tag == "a" and "model-name" in n.attrs.get("class", "")]
    assert links == [f"/models/{m['slug']}/" for m in page["models"]]
    assert "not ranked" in rows[2].all_text()
    assert [c.tag for c in dom.one("tr", **{"data-slug": "gamma"}).children].count("td") == 4
    notes = [n for n in dom.one("section", id="evidence-notes").walk() if n.tag == "li"]
    assert [n.attrs["id"] for n in notes] == [f"ev-{m['slug']}" for m in page["models"]]
    assert [n.attrs["class"] for n in notes[0].walk() if "badge" in n.attrs.get("class", "")] == [f"badge badge-{page['models'][0]['grade']}"]


def test_answer_page(pages):
    _, dom, page = pages["index"]
    picks = dom.one("section", id="picks")
    arts = [n for n in picks.walk() if n.tag == "article"]
    assert [a.attrs["data-pick"] for a in arts] == ["value", "other", "budget"]
    for a in arts:
        for hook in ("data-pick-label", "data-pick-name", "data-pick-reason", "data-pick-score"):
            assert any(hook in n.attrs for n in a.walk()), hook
    plan = page["picks"]["plan"]
    labels = [n.all_text().strip() for n in picks.walk() if "data-pick-label" in n.attrs]
    assert labels == [plan[kind]["label"] for kind in ("value", "other", "budget")]
    assert len(set(labels)) == 3
    scores = [n.all_text().strip() for n in picks.walk() if "data-pick-score" in n.attrs]
    assert scores == [f"{plan[kind]['score']:.1f}{plan[kind]['unit']}" for kind in ("value", "other", "budget")]
    table = dom.one("table", id="answer-table")
    assert [t.attrs["scope"] for t in table.walk() if t.tag == "th"]
    assert not dom.find_all("template")
    assert dom.one("tbody", id="index-body")
    assert all("data-col" in n.attrs and "data-label" in n.attrs for n in table.walk() if n.tag == "td")
    chart = dom.one("div", **{"data-chart": "pareto"})
    assert chart.attrs["role"] == "img" and chart.attrs["aria-label"]
    assert chart.attrs["data-chart-summary-target"] == "pareto-summary"
    summary = dom.one("p", id="pareto-summary")
    assert "data-chart-summary" in summary.attrs
    tabs = dom.one("div", **{"class": "chart-tabs"})  # O226: the track tabs are a second tablist
    tab = [n for n in tabs.walk() if n.tag == "button"][0]
    assert len(dom.find_all("a", **{"data-pick-name": True})) == 3  # the script rewrites the name link in place
    assert tab.attrs["role"] == "tab" and tab.attrs["data-chart-tab"] == "pareto" and tab.attrs["aria-selected"] == "true"
    # server-rendered fallback rows, plan order, names escaped
    assert "Alpha <b>x</b> One" in "".join(n.all_text() for n in table.walk())


def test_changelog_links_only_models_with_a_page_and_names_the_rest_as_plain_text(pages):
    """O8: a rank change names a model that left the roster (no /models/<slug>/ page); it must not link a 404."""

    _, dom, page = pages["changelog"]
    assert page["modelSlugs"] == ["alpha-one"] and [c["slug"] for c in page["changelogJson"]["versions"][0]["rankChanges"]] == ["alpha-one", "departed-two"]
    items = dom.one("ul", **{"class": "delta-list"}).children
    assert len(items) == 2
    linked, plain = items
    anchor = [n for n in linked.walk() if n.tag == "a"]
    assert [(n.attrs["href"], n.all_text()) for n in anchor] == [("/models/alpha-one/", "Alpha <b>x</b> One")]
    assert not [n for n in plain.walk() if n.tag == "a"]
    assert "Departed <i>Two</i>" in plain.all_text() and "#5 → #4" in plain.all_text().replace("\u2192", "→")
    assert "/models/departed-two/" not in "".join(n.attrs.get("href", "") for n in dom.root.walk())
    assert "<i>Two</i>" not in "".join(n.tag for n in plain.walk())  # the name stays escaped text, never markup


def test_changelog_omits_a_null_date_and_dimension_count(env):
    """Finding 8a (val-r1): a historic entry with no recorded date or dimension
    count must not render the literal text "None"."""

    page = {"title": "Changelog", "description": "d", "canonical": "https://example.test/changelog/", "ogImage": "https://example.test/og.png",
            "changelogJson": {"versions": [{"version": "v1.5.0", "date": None, "models": 3, "dimensions": None,
                                             "summary": "3 models ranked.", "note": None, "rankChanges": [],
                                             "removed": [], "added": []}]},
            "modelSlugs": []}
    html = env.get_template("changelog.html").render(site=load("_site"), page=page)
    assert "None" not in html
    dom = Dom()
    dom.feed(html)
    heads = [n.all_text().strip() for n in dom.find_all("h2")]
    assert any("v1.5.0" in h for h in heads)
    assert "3 models" in "".join(n.all_text() for n in dom.find_all("p"))


def test_badge_partial(env):
    t = env.from_string('{% from "partials/badge.html" import badge %}{{ badge("claim") }}{{ badge("missing") }}')
    dom = Dom()
    dom.feed(t.render())
    spans = dom.find_all("span")
    assert [s.attrs["class"] for s in spans] == ["badge badge-claim", "badge badge-missing"]
    assert all(s.attrs["title"] for s in spans)


def test_model_page(pages):
    _, dom, page = pages["model"]
    table = dom.one("table", id="dimension-table")
    heads = [t.all_text().strip() for t in table.walk() if t.tag == "th" and t.attrs.get("scope") == "col"]
    assert heads == ["Dimension", "Value", "Unit", "Normalised", "Source and date", "Weight"]
    assert not [n for n in table.walk() if "badge" in n.attrs.get("class", "").split()]  # grades live in the notes
    assert any(n.tag == "a" and n.attrs.get("href") == "https://example.test/deepswe" for n in table.walk())
    notes = dom.one("section", id="evidence-notes")
    badges = [n.attrs["class"] for n in notes.walk() if n.tag == "span" and "badge" in n.attrs.get("class", "")]
    assert "badge badge-measured" in badges and "badge badge-missing" in badges
    dim1 = dom.one("li", id="ev-dim-1")
    assert any(n.tag == "dl" for n in dim1.walk()) and "Evaluated variant" in dim1.all_text()
    refs = [n.all_text() for n in dom.find_all("sup", **{"class": "fn-ref"})]
    assert refs == [str(i) for i in range(1, len(refs) + 1)]  # one numbering through the dimension, component and route tables
    assert len(refs) == len(page["dimensions"]) + len(page["cost"]["components"]) + len(page["plans"])
    assert dom.one("section", id="plan-routes") and dom.one("section", id="rank-history")


def test_methodology_and_faq(pages):
    _, dom, page = pages["methodology"]
    faqs = dom.find_all("details", **{"class": "faq"})
    assert len(faqs) == len(page["faq"])
    assert dom.one("section", id="worked-example")
    assert "75.7" in dom.one("section", id="worked-example").all_text()
    assert dom.one("section", id="limitations")


def test_data_page_lists_files(pages):
    _, dom, page = pages["data"]
    hrefs = [n.attrs["href"] for n in dom.find_all("a")]
    for f in page["files"]:
        assert f["path"] in hrefs


def test_tb4_sections(pages):
    _, dom, _ = pages["benchmark_tb4"]
    for sid in ("score-vs-cost", "official-rows", "provider-claims", "coverage"):
        assert dom.one("section", id=sid)
    assert dom.one("div", **{"data-chart": "tb4"})


def test_tb4_plan_api_basis_toggle_and_rows(pages):
    _, dom, page = pages["benchmark_tb4"]
    toggle = dom.one("div", id="basis-toggle")
    assert {b.attrs["data-basis"] for b in toggle.walk() if b.tag == "button"} == {"plan", "api"}
    chart_section = dom.one("section", id="score-vs-cost")
    assert "1 of 2 rows have a plan route" in chart_section.all_text()
    assert "Plan basis" in chart_section.all_text()
    rows = [n for n in dom.one("section", id="official-rows").walk() if n.tag == "tr"][1:]
    assert len(rows) == len(page["tb4Json"]["rows"])
    assert rows[1].attrs.get("data-basis-only") == "api", "an unrouted row hides in Plan mode"
    assert "data-basis-only" not in rows[0].attrs
    first_cells = [n.all_text().strip() for n in rows[0].walk() if n.tag == "td"]
    assert "$330" in first_cells[-1] and "$3,300" in first_cells[-1]
    assert "Plan frontier" in rows[0].all_text()


def test_tb4_row_without_a_published_cost_renders_not_published(env):
    page = load("benchmark_tb4")
    page["tb4Json"]["rows"][1]["costUsd"] = None
    html = env.get_template("benchmark_tb4.html").render(site=load("_site"), page=page)
    dom = Dom()
    dom.feed(html)
    cells = [n.all_text().strip() for n in dom.one("section", id="official-rows").walk() if n.tag == "td" and "cell-num" in n.attrs.get("class", "")]
    assert "Not published" in cells and any("$3,300" in cell for cell in cells)


def test_home_bug_hunt_tab(pages):
    """The Bug Hunt ranking is the fourth home tab: its own table, chart and link, and the value controls are marked."""

    _, dom, page = pages["index"]
    tabs = [n.attrs["data-track-tab"] for n in dom.find_all("button", role="tab") if "data-track-tab" in n.attrs]
    assert tabs[-1] == "bughunt" and len(tabs) == len(page["tracks"]) + 1
    tab = dom.one("button", id="track-tab-bughunt")
    assert tab.attrs["aria-selected"] == "false" and tab.attrs["tabindex"] == "-1"
    assert tab.all_text().split() == ["Bug", "Hunt", str(page["bugHunt"]["liveRows"])]
    panel = dom.one("div", id="track-panel-bughunt")
    assert "hidden" in panel.attrs and panel.attrs["aria-labelledby"] == "track-tab-bughunt"
    # It has no ranking body, so the script leaves it to the static rows; its chart has no chart tab of its own.
    assert not [n for n in panel.walk() if "data-track-body" in n.attrs or "data-chart-tab" in n.attrs]
    assert [n.attrs["data-chart"] for n in panel.walk() if "data-chart" in n.attrs] == ["bughunt"]
    body_rows = [n for n in panel.walk() if n.tag == "tr"][1:]
    assert len(body_rows) == len(page["bugHunt"]["rows"]) + len(page["bugHunt"]["planRows"])
    cells = [n.all_text().strip() for n in body_rows[0].walk() if n.tag == "td"]
    assert cells == ["1", "Codex CLI", "50.3", "40.0", "90.3", "$4.50"]
    unpriced = [n.all_text().strip() for n in body_rows[2].walk() if n.tag == "td"]
    assert unpriced[-1] == "Cost not published"
    assert "on the cost frontier" in body_rows[0].all_text() and "on the cost frontier" not in body_rows[1].all_text()
    assert any(n.attrs.get("href") == "/rankings/bug-hunt/" for n in panel.walk() if n.tag == "a")
    data = dom.one("script", id="bughunt-data")
    assert json.loads(data.all_text()) == page["bugHunt"]["json"] and "<" not in data.all_text()
    marked = [n for n in dom.root.walk() if "data-value-only" in n.attrs]
    assert {n.tag for n in marked} == {"p", "details", "section"}
    assert any(n.attrs.get("aria-labelledby") == "chart-title" for n in marked if n.tag == "section")


def test_bug_hunt_ranking_page(pages, env):
    _, dom, page = pages["ranking_bughunt"]
    for sid in ("score-vs-cost", "all-rows"):
        assert dom.one("section", id=sid)
    assert dom.one("div", **{"data-chart": "bughunt"})
    rows = [n for n in dom.one("section", id="all-rows").walk() if n.tag == "tr"][1:]
    assert len(rows) == len(page["bugHunt"]["rows"])
    first = [n.all_text().strip() for n in rows[0].walk() if n.tag == "td"]
    assert first == ["1", "Codex CLI", "50.3", "40.0", "90.3", "1", "$4.50$0.45", "FrontierPlan frontier"]
    assert "3 runs" in rows[0].all_text() and "1 run" in rows[1].all_text()
    assert [n.all_text().strip() for n in rows[3].walk() if n.tag == "td"][6] == "Served free"
    assert "2 rows without a positive cost are listed below but not plotted." in dom.one("section", id="score-vs-cost").all_text()
    for unpriced, text in ((["One"], "1 row without a positive cost is listed below"), ([], None)):
        changed = load("ranking_bughunt")
        changed["bugHunt"]["unpricedRows"] = unpriced
        html = env.get_template("ranking_bughunt.html").render(site=load("_site"), page=changed)
        assert (text in html) if text else ("without a positive cost" not in html)


def test_redirect_stub(env):
    _, dom, page = render(env, "redirect")
    meta = [n for n in dom.find_all("meta") if n.attrs.get("http-equiv", "").lower() == "refresh"]
    assert len(meta) == 1 and meta[0].attrs["content"] == "0; url=" + page["target"]
    assert dom.one("link", rel="canonical").attrs["href"] == page["canonical"]
    assert any(n.attrs.get("href") == page["target"] for n in dom.find_all("a"))


def test_archive_banner_names_date(env):
    _, dom, page = render(env, "archive_banner")
    text = dom.one(**{"class": "archive-banner"}).all_text()
    assert "2026-07-15" in text or "July 15, 2026" in text
    assert dom.one("a", href="/benchmarks/")


def render_with(env, name, change):
    page = load(name)
    change(page)
    html = env.get_template(f"{name}.html").render(site=load("_site"), page=page)
    dom = Dom()
    dom.feed(html)
    return html, dom


def test_model_page_shows_the_aa_tier_badge_and_footnote(pages):
    _, dom, page = pages["model"]
    tier = dom.one("span", **{"data-aa-tier": "near"})
    assert tier.all_text().strip() == "Near frontier"  # text, not colour alone
    assert "Alpha Three (high)" in tier.attrs["title"] and "2 Index points" in tier.attrs["title"]
    note = dom.one("p", id="aa-footnote")
    assert page["frontier"]["footnote"] in note.all_text()
    assert dom.one("section", id="plan-routes").walk() and any(n is note for n in dom.one("section", id="plan-routes").walk())


def test_model_page_frontier_tier_labels_and_absence(env):
    _, dom = render_with(env, "model", lambda p: p["frontier"].update(tier="frontier", intelligenceGap=0))
    badge = dom.one("span", **{"data-aa-tier": "frontier"})
    assert badge.all_text().strip() == "AA frontier" and "on the rendered AA frontier" in badge.attrs["title"]
    _, dom = render_with(env, "model", lambda p: p["frontier"].update(tier=None, configuration=None, intelligenceGap=None, footnote=None))
    assert not dom.find_all("span", **{"data-aa-tier": "near"}) and not dom.find_all(id="aa-footnote")
    assert not [n for n in dom.root.walk() if "data-aa-tier" in n.attrs]


def test_rankings_legend_explains_the_frontier_badge(pages):
    _, dom, _ = pages["rankings"]
    legend = dom.one("section", id="frontier-legend")
    text = legend.all_text()
    assert "AA frontier" in text and "Near frontier" in text and "within 3 Index points" in text


def test_rankings_legend_gap_follows_the_view_model(env):
    _, dom = render_with(env, "rankings", lambda p: p.update(nearFrontierGap="4"))
    assert "within 4 Index points" in dom.one("section", id="frontier-legend").all_text()


def test_methodology_model_inclusion_section(pages, env):
    _, dom, page = pages["methodology"]
    section = dom.one("section", id="model-inclusion")
    text = section.all_text()
    for expected in ("Frontier rule text.", "Near rule text within 3 points.", "Policy sentence.", "Chart observed 2026-10-17T18:48:27Z.",
                     "2 required, 0 deferred", "GPT-6 Luna (max)", "Gemini 4 Argon (high)", "2 Index points below", "Pricing footnote.", "Alpha Three"):
        assert expected in text, expected
    assert any(a.attrs.get("href") == "#model-inclusion" for a in dom.find_all("a"))
    empty = {"frontierRule": "R.", "nearFrontierRule": "N.", "policyText": None, "observation": None, "nearFrontierStatus": None,
             "frontierFamilies": [], "nearFrontierFamilies": [], "footnotes": []}
    _, bare = render_with(env, "methodology", lambda p: p.update(modelInclusion=empty))
    bare_text = bare.one("section", id="model-inclusion").all_text()
    assert "R." in bare_text and "families" not in bare_text and "footnote" not in bare_text.lower()


def test_tier_badge_uses_singular_wording_for_a_one_point_gap(env):
    macros = env.get_template("partials/badge.html").module
    assert "within 1 Index point of the rendered AA frontier" in str(macros.tier_badge("near", "Alpha (low)", 1))
    assert "within 2 Index points of the rendered AA frontier" in str(macros.tier_badge("near", "Alpha (low)", 2))


def test_plans_page_states_the_claude_shared_plan_assumption(env):
    _, dom, page = render(env, "plans")
    policy = dom.one("details", id="evidence-policy")
    text = policy.all_text()
    assert "Claude models" in text and page["plansJson"]["policy"]["claudeApplication"] in text


def test_model_page_types_the_plan_amount_and_marks_unevaluable_streams(pages, env):
    """E166: the selected route's amount is labelled by what it measures; E167: transfers-off streams read unevaluable."""

    _, dom, page = pages["model"]
    routes = dom.one("section", id="plan-routes").all_text()
    assert "$2,140" in routes and "per month" in routes and "assumed API-equivalent consumption (owner-named transfer)" in routes
    assert "r0-donor" in routes and "not a promise of what your own usage will reach" in routes
    scenarios = dom.one("section", id="scenarios").all_text()
    assert "Unevaluable: owner-named transfer: unevaluable with transfers off" in scenarios
    _, bare = render_with(env, "model", lambda p: p["cost"].update(planAmount=None))
    assert "Selected route's amount" not in bare.one("section", id="plan-routes").all_text()
    _, unpriced = render_with(env, "model", lambda p: p["cost"]["planAmount"].update(amountUsd=None, grossCashUsd=None, donorRouteId=None))
    text = unpriced.one("section", id="plan-routes").all_text()
    assert "fee not established" in text and "per month" not in text and "transferred from" not in text


# --- evidence footnotes (owner request 2026-10-21: no Evidence column; evidence is footnoted at the bottom) ---

FOOTNOTED = ["rankings", "models", "model", "plans", "benchmark_tb4"]


@pytest.mark.parametrize("name", FULL_PAGES)
def test_no_table_has_an_evidence_column(pages, name):
    if name == "index":  # O226: the home page's short ranking tables carry an Evidence badge column, not footnotes
        return
    _, dom, _ = pages[name]
    for table in dom.find_all("table"):
        heads = [n.all_text().strip() for n in table.walk() if n.tag == "th" and n.attrs.get("scope") == "col"]
        assert "Evidence" not in heads, f"{name} still has an Evidence column"
        assert not [n for n in table.walk() if n.attrs.get("data-col") == "grade"]


@pytest.mark.parametrize("name", FOOTNOTED)
def test_evidence_footnotes_link_both_ways(pages, name):
    _, dom, _ = pages[name]
    ids = [n.attrs["id"] for n in dom.root.walk() if "id" in n.attrs]
    assert len(ids) == len(set(ids)), "duplicate ids"
    section = dom.one("section", id="evidence-notes")
    assert section.attrs["aria-labelledby"] == "evidence-notes-title" and dom.one(id="evidence-notes-title").all_text().strip() == "Evidence"
    # the Evidence section closes the page
    blocks = [n for n in dom.one("main").walk() if n.tag == "section" and n.parent.tag in ("main", "div") and "block" in n.attrs.get("class", "")]
    assert blocks[-1] is section
    refs = [a for sup in dom.find_all("sup", **{"class": "fn-ref"}) for a in sup.children if a.tag == "a"]
    items = [n for n in section.walk() if n.tag == "li" and "fn-item" in n.attrs.get("class", "")]
    for a in refs:  # every marker is a real link to an entry
        assert a.attrs["href"].startswith("#ev-") and a.attrs["href"][1:] in [i.attrs["id"] for i in items]
        assert a.attrs["aria-label"].startswith(f"Evidence note {a.all_text()} for ")
    for item in items:  # every entry links back to an element on the page
        back = [n for n in item.walk() if n.tag == "a" and "fn-back" in n.attrs.get("class", "")]
        assert len(back) == 1 and back[0].attrs["href"][1:] in ids and back[0].attrs["aria-label"]
    if name != "rankings":  # rankings' markers and entries are built by the script
        assert refs and items
        assert sorted({int(a.all_text()) for a in refs}) == list(range(1, len(items) + 1))


def test_answer_page_rows_follow_the_tracks(pages):
    # O226: one tab per ranking; the default (ValueRank) track's rows fill #index-body, with an Evidence badge per row
    _, dom, page = pages["index"]
    default = next(t for t in page["tracks"] if t["default"])
    rows = [n for n in dom.one("tbody", id="index-body").walk() if n.tag == "tr"]
    assert [r.attrs["data-slug"] for r in rows] == [m["slug"] for m in default["models"]]
    for row, m in zip(rows, default["models"]):
        grade = [n for n in row.walk() if n.tag == "td" and n.attrs.get("data-col") == "grade"]
        assert grade and f"badge-{m['grade']}" in "".join(n.attrs.get("class", "") for n in grade[0].walk())
    tabs = [n for n in dom.one("div", **{"class": "track-tabs"}).walk() if n.tag == "button"]
    # The Bug Hunt ranking's tab follows the value rankings' (test_home_bug_hunt_tab).
    assert [t.attrs["data-track-tab"] for t in tabs] == [t["key"] for t in page["tracks"]] + ["bughunt"]
    assert [t.attrs["aria-selected"] for t in tabs] == ["true" if t["default"] else "false" for t in page["tracks"]] + ["false"]
    embeds = dom.find_all("script", **{"data-track-data": True})
    assert [e.attrs["data-track-data"] for e in embeds] == [t["key"] for t in page["tracks"] if t["json"]]
    assert not dom.find_all("section", id="evidence-notes")
    assert dom.one("section", **{"aria-labelledby": "legend-title"})  # the grade legend stays


def test_plans_and_tb4_footnotes(pages):
    _, dom, page = pages["plans"]
    n_routes = sum(len(r) for r in page["routesByProvider"].values())
    n_measurements = sum(len(e["measurements"]) for e in page["plansJson"]["allowanceEvidence"])
    assert len(dom.find_all("li", **{"class": "fn-item"})) == n_routes + n_measurements
    assert dom.one("section", **{"aria-labelledby": "legend-title"})  # the grade legend stays
    _, dom, page = pages["benchmark_tb4"]
    official = dom.one("li", id="ev-tb4-official")
    assert "Measured" in official.all_text()
    refs = [n for n in dom.one("section", id="official-rows").walk() if n.tag == "a" and n.attrs.get("href") == "#ev-tb4-official"]
    assert len(refs) == len(page["tb4Json"]["rows"]) and len({r.attrs["id"] for r in refs}) == len(refs)
    claims = [n for n in dom.find_all("li", **{"class": "fn-item"}) if n.attrs["id"].startswith("ev-tb4-claim-")]
    assert len(claims) == len(page["tb4Json"]["providerClaims"])


# --- landscape handoff (research/2026-10-17): positioning, plan-basis caveats, allowance evidence by measurer ---


def body_rows(table):
    return [n for n in table.walk() if n.tag == "tr" and n.parent.tag == "tbody"]


def test_plans_page_states_the_claim_the_caveats_and_the_allowance_evidence(pages):
    _, dom, page = pages["plans"]
    positioning = dom.one("section", id="positioning").all_text()
    assert "Claim <b>x</b> sentence." in positioning and page["positioning"]["conflictOfInterest"] in positioning
    assert "How ValueRank differs" in positioning and page["positioning"]["contrast"] in positioning
    assert page["positioning"]["differs"] not in positioning  # the list carries the neighbours; the paragraph is not repeated
    for neighbour in page["positioning"]["neighbours"]:
        assert neighbour["sites"] in positioning and neighbour["difference"] in positioning
    notes = page["basisNotes"]
    worked = dom.one("section", id="worked-example").all_text()
    assert notes["failureRate"] in worked and notes["unitClaim"] in worked
    assert notes["aaDependence"] in dom.one("p", id="upstream-note").all_text()
    section = dom.one("section", id="allowance-evidence")
    entries = page["plansJson"]["allowanceEvidence"]
    tables = [n for n in section.walk() if n.tag == "table"]
    assert len(tables) == len(entries)
    rows = body_rows(tables[0])
    assert len(rows) == len(entries[0]["measurements"])
    first = rows[0].all_text()
    assert "Measurer <b>x</b> One" in first and "2030-01-05" in first and "$1,700" in first and "34.0" in first
    assert any(n.tag == "a" and n.attrs.get("href") == "https://example.test/m1" for n in section.walk())
    summary = dom.one(**{"data-allowance-range": "Alpha Pro"}).all_text()
    for fragment in ("$1,000", "$1,700", "20.0", "34.0", "2 measurers", "2029-12-01", "2030-01-05", "prices 1 route on this plan"):
        assert fragment in summary, fragment
    assert "measured:" not in summary  # the fixture route r1 is an assumption, so no measured route is named
    # the measurements are footnoted like the routes: markers in the table, graded entries at the foot, numbered on
    refs = [a for sup in section.find_all("sup", **{"class": "fn-ref"}) for a in sup.children if a.tag == "a"] if hasattr(section, "find_all") else []
    markers = [n for n in section.walk() if n.tag == "a" and n.attrs.get("href", "").startswith("#ev-allow-")]
    n_routes = sum(len(r) for r in page["routesByProvider"].values())
    assert [int(m.all_text()) for m in markers] == list(range(n_routes + 1, n_routes + 1 + len(entries[0]["measurements"])))
    items = [n for n in dom.one("section", id="evidence-notes").walk() if n.tag == "li" and n.attrs.get("id", "").startswith("ev-allow-")]
    badges = [c.attrs["class"] for item in items for c in item.walk() if c.tag == "span" and "badge" in c.attrs.get("class", "")]
    assert badges == ["badge badge-measured", "badge badge-estimate"]
    assert "research source grade B2" in items[0].all_text()


def test_model_page_plan_section_carries_the_caveats_and_the_allowance_range(env, pages):
    _, dom, page = pages["model"]
    section = dom.one("section", id="plan-routes")
    text = section.all_text()
    notes = page["basisNotes"]
    assert notes["failureRate"] in text and notes["unitClaim"] in text and notes["aaDependence"] in text and "Costs and Index values come from" not in text
    summary = dom.one(**{"data-allowance-range": "Alpha Pro"}).all_text()
    assert "$1,000" in summary and "$1,700" in summary and "2 measurers" in summary and "prices 1 route on this plan" in summary
    assert any(n.tag == "a" and n.attrs.get("href") == "/plans/#allowance-evidence" for n in section.walk())
    # an exact controlled measurement on the plan is named with its multiple, but only when it is one of this model's routes
    exact = [{"id": "r1", "planLabel": "Pro $200", "valueMultiple": 10.7}, {"id": "r-absent", "planLabel": "Other", "valueMultiple": 3.0}]
    _, measured = render_with(env, "model", lambda p: p["allowanceEvidence"][0].update(measuredRoutes=exact))
    summary = measured.one(**{"data-allowance-range": "Alpha Pro"}).all_text()
    assert "measured on the exact model: Pro $200 at 10.70×" in summary and "Other" not in summary
    # a model whose plans no measurer has studied says so instead of showing nothing
    html = env.get_template("model.html").render(site=load("_site"), page={**page, "allowanceEvidence": []})
    assert "No independent allowance measurement" in html and "data-allowance-range" not in html


def test_model_page_shows_the_indicative_block_for_a_listed_model(env, pages):
    """O41 (val-r1 finding 1): a listed-but-not-ranked model page renders the indicative
    block under the O41 label, and its plan routes as listed (not the false
    "No subscription route names this model" empty state)."""

    _, dom, page = pages["model"]
    listed = json.loads(json.dumps(page))
    listed["summary"].update(rankingEligible=False, quality=None, qualityRank=None,
                               overall={"api": None, "plan": None}, rank={"api": None, "plan": None})
    listed["indicative"] = {
        "label": "not ranked, not comparable: quality on the leaves the configuration has, renormalised, with no imputation (O41)",
        "quality": 72.4, "coverage": 0.9,
        "api": {"costUsd": 6201.76, "costScore": 2.5, "value": 54.9},
        "plan": {"costUsd": 139.63, "costScore": 13.9, "value": 57.8},
    }
    html = env.get_template("model.html").render(site=load("_site"), page=listed)
    assert "not ranked, not comparable" in html
    assert "listed, not ranked" in html
    # The fixture plans name routes, so the empty state must not appear.
    assert listed["plans"]
    assert "No subscription route names this model" not in html
    # A ranked page (no indicative block) must not gain the block.
    ranked_html = env.get_template("model.html").render(site=load("_site"), page=json.loads(json.dumps(page)))
    assert "not ranked, not comparable" not in ranked_html


def test_methodology_states_positioning_plan_basis_and_licensing(pages):
    _, dom, page = pages["methodology"]
    toc = [a.attrs["href"] for a in dom.one("nav", **{"class": "toc"}).walk() if a.tag == "a"]
    assert {"#positioning", "#plan-basis", "#licensing"} <= set(toc)
    positioning = dom.one("section", id="positioning").all_text()
    assert page["positioning"]["claim"] in positioning and page["positioning"]["conflictOfInterest"] in positioning
    assert "How ValueRank differs" in positioning
    basis = dom.one("section", id="plan-basis").all_text()
    for key in ("unitClaim", "failureRate", "aaDependence", "maximumRule"):
        assert page["basisNotes"][key] in basis, key
    assert page["licensing"] in dom.one("section", id="licensing").all_text()


def test_badge_label_reads_user_measured(env):
    macros = env.get_template("partials/badge.html").module
    assert ">Measured<" in str(macros.badge("measured")) and "Owner-measured" not in str(macros.legend())
    assert str(macros.describe("bogus")) == str(macros.describe("missing"))
