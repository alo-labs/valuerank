"""A-ROOTCAUSE-r249 item 3: no published enumeration of the non-AA leaf boards may omit a board
its scope includes (O230 VulcanBench in every ranking; O231 Argo-Bench in the AI Coding Daily
ranking). The registry in ``valuerank.leaf_names`` is held complete against ``quality.TRACKS``;
every sentence in the corpus that enumerates the boards must name exactly one of
``leaf_names.scope_sets()`` unless it is allowlisted history or a deliberate property subset.

Known limits of this scan (T-CONFIRM5-r249 L10, recorded 2026-12-27; strengthen-only):
sentence-level union (boards are pooled over a whole period-ended sentence, so a revert
inside one parenthesis of a multi-parenthesis sentence can still pass), membership not
truth (a sentence passes when its board set is any scope set, whichever ranking it is
about), and a corpus without ``scores.md``/``raw-data.md``. The added-leaves union is
deliberately not admitted to ``scope_sets()`` (rejected in the same triage), and a
per-parenthesis pass is deferred to v3.15.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from valuerank import leaf_names
from valuerank import quality as q
from valuerank.draft_figures import HISTORY_HEADING
from valuerank.paths import ROOT
from valuerank.site import viewmodel

REGISTRY_KEYS = frozenset(leaf_names.NON_AA_BOARDS)
# Adding a leaf fails until each allowlist exception is re-reviewed against the new registry.
# A frozen literal, never an alias of the registry: it is updated only in the commit that
# re-reviews every ALLOWLIST entry against the new leaf (O1, V-CONFIRM4-r249-fixes).
ALLOWLIST_REVIEWED_FOR = frozenset({"bugHunt", "livebench2Overall", "aiCodingDaily", "vulcanBench", "argoBench"})

# (file, first 60 chars of the sentence) -> (frozenset named, one-line reason)
ALLOWLIST: dict[tuple[str, str], tuple[frozenset[str], str]] = {
    ("draft-src", "**Common-leaf diagnostic ranking (owner decision O121, 2026-"): (
        frozenset({"aiCodingDaily", "bugHunt", "livebench2Overall", "vulcanBench"}),
        "history/mixed scope: the sentence scopes the cheaper efforts LiveBench and AI Coding Daily never run, then the common ranking's own set"),
    ("draft-src", "**Board re-read (owner decision O68, 2026-10-25)**: with the"):
        (frozenset({"aiCodingDaily", "bugHunt", "livebench2Overall"}),
         "history: the boards either ranking then used, re-read on 2026-10-25 under O68, before O230/O231"),
    ("draft-src", "Every board was re-read on 2026-11-01 for the 37-configurati"): (
        frozenset({"aiCodingDaily", "bugHunt", "livebench2Overall"}),
        "history: the 2026-11-01 and 2026-10-30 re-reads under O68, before O230/O231"),
    ("draft-src", "**Kimi K3.1 Pro at max (owner decision O66, 2026-10-25)**: A"): (
        frozenset({"aiCodingDaily", "bugHunt", "livebench2Overall"}),
        "history: Kimi K3.1 Pro's O66 max rule, the boards then holding its max rows; the rule has no instance today"),
    ("draft-src", "An S2 specification-stress branch applies a harness-mismatch"): (
        frozenset({"aiCodingDaily", "bugHunt", "vulcanBench"}),
        "property subset: the agent-run leaves the S2 branch registers, beside the Terminal-Bench gap fill it does stress"),
    ("draft-src", "Full-utilisation Plan cost overstates value for light users "): (
        frozenset({"aiCodingDaily", "bugHunt", "vulcanBench"}),
        "property subset: the model+harness-stack leaves (Bug Hunt, AI Coding Daily, VulcanBench and a tbench.ai gap fill)"),
    ("methodology.md", "The **Frontier Leaders ranking** (the max-effort ranking unt"): (
        frozenset({"aiCodingDaily", "argoBench", "livebench2Overall"}),
        "multi-ranking description: the Frontier Leaders addition and the AI Coding Daily ranking's additions in one sentence, with VulcanBench stated in the next"),
}

_AA_ANCHORED = re.compile(r"\b(?:AA|Artificial Analysis)'s? (?:own )?(?:leaves|benchmarks)\b")
_SPLIT = re.compile(r"(?<=[.])\s+(?=[A-Z*(])")
_TAG = re.compile(r"<[^>]+>")


def _strip_ranking_name(text: str) -> str:
    # "AI Coding Daily ranking" is a ranking's name; the leaf pattern already refuses it, and the
    # strip keeps the AA-anchored and count logic from reading the ranking name as the leaf.
    return text.replace("AI Coding Daily ranking", "AI Coding ranking")


def named(text: str) -> frozenset[str]:
    return leaf_names.named_boards(_strip_ranking_name(text))


def sentences_of(label: str, text: str) -> list[tuple[str, int, str]]:
    """(label, line number, sentence) for prose lines (table rows skipped), period-split only."""

    found = []
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("|"):
            continue
        for sentence in _SPLIT.split(line):
            if sentence.strip():
                found.append((label, number, sentence.strip()))
    return found


def corpus() -> list[tuple[str, int, str]]:
    entries: list[tuple[str, int, str]] = []
    src = (ROOT / "research/2026-10-19-methodology-codesign/draft-r249.src.md").read_text()
    entries += sentences_of("draft-src", src.split(HISTORY_HEADING)[0])
    for name in ("methodology.md", "README.md"):
        entries += sentences_of(name, (ROOT / name).read_text())
    for track, lead in sorted(viewmodel.TRACK_LEADS.items()):
        entries += sentences_of(f"viewmodel:TRACK_LEADS[{track}]", lead)
    for question, answer in viewmodel.FAQ_TEMPLATE:
        entries += sentences_of("viewmodel:FAQ_TEMPLATE", f"{question} {answer}")
    for template in sorted((ROOT / "valuerank/site/templates").rglob("*.html")):
        entries += sentences_of(f"templates/{template.name}", _TAG.sub(" ", template.read_text()))
    return entries


def failures() -> list[tuple[str, int, str, frozenset[str]]]:
    """Enumerations (≥3 boards, or ≥1 board under an AA-anchored phrase) outside scope_sets()
    and not allowlisted, plus allowlist entries that no longer match."""

    scopes = leaf_names.scope_sets()
    problems = []
    matched_allowlist: set[tuple[str, str]] = set()
    for label, number, sentence in corpus():
        boards = named(sentence)
        if len(boards) < 3 and not (boards and _AA_ANCHORED.search(_strip_ranking_name(sentence))):
            continue
        key = (label, sentence[:60])
        if key in ALLOWLIST:
            matched_allowlist.add(key)
            recorded, _reason = ALLOWLIST[key]
            if boards != recorded:
                problems.append((label, number, f"allowlisted set {sorted(recorded)} but sentence names {sorted(boards)}", boards))
            continue
        if boards not in scopes:
            problems.append((label, number, sentence, boards))
    for key in ALLOWLIST:
        if key not in matched_allowlist:
            problems.append((key[0], 0, f"stale allowlist entry (no matching sentence): {key[1]!r}", frozenset()))
    return problems


def test_registry_keys_are_exactly_the_non_aa_track_leaves():
    assert REGISTRY_KEYS == {leaf.key for track in q.TRACKS.values() for leaf in track if leaf.source != "aa"}


def test_every_registered_key_except_bug_hunt_has_a_swe_tracks_source():
    """O5 (replaces a tautological membership check, a strengthening): every registered board but
    Bug Hunt must have a data/swe_tracks.json source. Bug Hunt is exempt because its source is its
    own publication (data/bug_hunt.json, the owner's URL), not a swe_tracks capture."""

    sources = json.loads((ROOT / "data/swe_tracks.json").read_text())["sources"]
    missing = (REGISTRY_KEYS - {"bugHunt"}) - set(sources)
    assert not missing, sorted(missing)


def test_allowlist_reviewed_for_the_current_registry():
    assert ALLOWLIST_REVIEWED_FOR == REGISTRY_KEYS


def test_no_stale_allowlist_entries():
    """Guard (a): every entry still matches a sentence naming exactly the recorded set."""

    scopes = leaf_names.scope_sets()
    sentences = corpus()
    for (label, prefix), (recorded, reason) in ALLOWLIST.items():
        assert reason.strip(), (label, prefix)
        assert recorded not in scopes, (label, prefix, "allowlisted set is admissible; remove the entry")
        hits = [sentence for entry_label, _number, sentence in sentences if entry_label == label and sentence.startswith(prefix) and named(sentence) == recorded]
        assert hits, (label, prefix, "stale allowlist entry")


def test_published_enumerations_name_a_scope_set():
    problems = failures()
    assert not problems, "\n".join(f"{label}:{number} names {sorted(boards)}: {sentence[:220]}" for label, number, sentence, boards in problems)
