"""WBS 6 wording (2026-12-27 refresh): VulcanBench dated facts, the AI Coding
Daily sixth-column exclusion on the not-confirmed branch (E376/O236), and the
AGENTS.md leaf sentences (E367, E368, Index v5.1.1)."""

from pathlib import Path

from valuerank import emit_docs as ed
from valuerank.paths import ROOT

BANNED_METHODOLOGY = (
    "v5 board is draft data",
    "runs v4 only on request",
    "v4 runs only on request",
    "excluded because it overlaps",
)


def generated_methodology():
    """The emitter's methodology text, rendered without writing methodology.md."""

    return ed.methodology(ed.Facts(ROOT / "data"))


def test_generated_methodology_uses_dated_vulcanbench_and_aicd_facts():
    text = generated_methodology()
    for banned in BANNED_METHODOLOGY:
        assert banned not in text, banned
    # VulcanBench: dated facts at the 2026-12-26 capture and the 2026-12-27 v5-status read.
    assert "archived" in text and "2026-12-05" in text
    assert "2026-12-26" in text
    assert "2026-12-27" in text
    assert "307" in text
    # AI Coding Daily: the sixth project column and the consistency penalty (O236),
    # with both dated column titles and no present-tense overlap claim.
    assert "sixth project column" in text
    assert "'Bug Finding Test' until the 2026-12-17 capture" in text
    assert "'Bug Fixing Test' at 2026-12-26" in text
    assert "consistency penalty" in text and "O236" in text
    # Leaf table: the archived-board wording is dated.
    assert "Frontier v4 board, archived 2026-12-05; O230" in text


def test_third_party_readme_vulcanbench_wording_is_dated():
    text = (ROOT / "research/2026-12-27-refresh/third-party/README.md").read_text()
    for banned in BANNED_METHODOLOGY:
        assert banned not in text, banned
    assert "Frontier v4 board, archived 2026-12-05" in text


def test_agents_md_names_frontierphysics_leaf_and_current_index():
    text = (ROOT / "AGENTS.md").read_text()
    # E367: FrontierPhysics is the leaf at CritPt v2's former weight; CritPt v2 is
    # no longer named as a scored leaf. Historical mentions dated in the past
    # ("replaces CritPt", "was a leaf") may remain; the present-tense scored
    # listing must not.
    assert "FrontierPhysics" in text
    assert "CritPt v2 at 3⅓ each" not in text
    assert "CritPt v2 (hard subset) replaces CritPt" not in text
    # E368: the basket names AutomationBench-AA v1.5 where AGENTS.md names the basket.
    assert "AutomationBench-AA v1.5" in text
    # The current Index is v5.1.1 where AGENTS.md states it.
    assert "Intelligence Index v5.1.1" in text
    # The AGENTS.md:19 VulcanBench clause is owned by 7.2c and untouched here.
    assert "v4 runs only on request" in text
    assert isinstance(Path(ROOT / "AGENTS.md"), Path)
