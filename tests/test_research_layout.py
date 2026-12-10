"""Research layout: every research item lives in its own research/<research-title>/ directory."""

from __future__ import annotations

import re
from pathlib import Path

from valuerank.paths import ROOT

RESEARCH = ROOT / "research"

# Top-level folders that used to hold research outside research/ (moved 2026-12-10).
FORMER_RESEARCH_HOMES = ("benchmarks", "coding-agents-valuerank", "projects")

# Research moved on 2026-12-10, old path relative to the repository root -> new path.
MOVED = {
    "research/2026-10-05-allowance-research-index.md": "research/2026-10-05-allowance-research-index/2026-10-05-allowance-research-index.md",
    "research/2026-10-07-semianalysis-subscription-update.md": "research/2026-10-07-semianalysis-subscription-update/2026-10-07-semianalysis-subscription-update.md",
    "research/2026-10-08-plan-multiples-update.md": "research/2026-10-08-plan-multiples-update/2026-10-08-plan-multiples-update.md",
    "benchmarks/c25-vs-mimo25p/README.md": "research/c25-vs-mimo25p/README.md",
    "projects/nz-egg-market/README.md": "research/nz-egg-market/README.md",
    "coding-agents-valuerank/README.md": "research/coding-agents-valuerank/README.md",
    "perplexity-load-fail-1.png": "research/2026-10-19-methodology-codesign/perplexity/perplexity-load-fail-1.png",
    "perplexity-load-fail-2.png": "research/2026-10-19-methodology-codesign/perplexity/perplexity-load-fail-2.png",
}

_MD_LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")


def test_research_root_holds_only_titled_directories():
    loose = sorted(p.name for p in RESEARCH.iterdir() if p.is_file() and p.name != ".gitkeep")
    assert loose == [], f"research files must sit in research/<research-title>/, found loose: {loose}"


def test_no_research_remains_in_former_homes():
    left = [name for name in FORMER_RESEARCH_HOMES if (ROOT / name).exists()]
    assert left == [], f"research must live under research/, still found: {left}"


def test_moved_research_is_at_its_new_path():
    for old, new in MOVED.items():
        assert not (ROOT / old).exists(), old
        assert (ROOT / new).is_file(), new


def test_no_research_images_at_repository_root():
    images = sorted(p.name for p in ROOT.iterdir() if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp"})
    assert images == [], f"research evidence belongs in research/<research-title>/, found at root: {images}"


def test_relative_links_in_moved_research_still_resolve():
    broken = []
    for new in MOVED.values():
        if not new.endswith(".md"):
            continue
        doc = ROOT / new
        for target in _MD_LINK.findall(doc.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("mailto:"):
                continue
            if not (doc.parent / target).exists():
                broken.append(f"{new} -> {target}")
    assert broken == []


def test_layout_doc_describes_the_research_rule():
    layout = (ROOT / "docs" / "repository-layout.md").read_text(encoding="utf-8")
    assert "research/<research-title>/" in layout
    for name in FORMER_RESEARCH_HOMES:
        assert f"`{name}/`" not in layout.split("## Path map for historical references")[0]
