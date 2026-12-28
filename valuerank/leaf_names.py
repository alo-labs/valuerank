"""The non-AA leaf boards, named once (A-ROOTCAUSE-r249 design items 1-2).

Every ranking's leaves that AA did not run, with the prose name generated text uses and the
alias pattern prose may use instead ("LiveBench" for LiveBench 2.0 Overall, "TextQL" for
Argo-Bench). Kept out of ``valuerank.quality.Leaf`` so the scoring module stays untouched:
``tests/test_leaf_enumerations.py`` holds the registry to ``quality.TRACKS`` and fails any
published enumeration whose named boards are not one of ``scope_sets()``.
"""

from __future__ import annotations

import re

from valuerank import quality as q

# leafKey -> (prose name, alias pattern). "AI Coding Daily ranking" is a ranking's name, not
# the leaf, so the leaf's pattern refuses the word "ranking" after it.
NON_AA_BOARDS: dict[str, tuple[str, str]] = {
    "bugHunt": ("Bug Hunt", r"Bug Hunt"),
    "livebench2Overall": ("LiveBench 2.0 Overall", r"LiveBench\b"),
    "aiCodingDaily": ("AI Coding Daily", r"AI Coding Daily(?! ranking)"),
    "vulcanBench": ("VulcanBench", r"VulcanBench"),
    "argoBench": ("Argo-Bench", r"Argo-Bench|TextQL"),
}
_PATTERNS = {key: re.compile(pattern) for key, (_name, pattern) in NON_AA_BOARDS.items()}


def scope_sets() -> set[frozenset[str]]:
    """Admissible named sets: each ranking's non-AA boards, their union, each of those minus
    Bug Hunt, and each ranking's added set (the ranking minus the common ranking's)."""

    per_ranking = [frozenset(leaf.key for leaf in leaves if leaf.source != "aa") for leaves in q.TRACKS.values()]
    union = frozenset.union(*per_ranking)
    common = frozenset(leaf.key for leaf in q.TRACKS[q.DEFAULT_TRACK] if leaf.source != "aa")
    sets = set(per_ranking) | {union}
    sets |= {boards - {"bugHunt"} for boards in list(sets)}
    sets |= {boards - common for boards in per_ranking}
    return {boards for boards in sets if boards}


def prose_name(key: str) -> str:
    return NON_AA_BOARDS[key][0]


def board_keys_in_track_order(keys) -> list[str]:
    """The given leaf keys in the order the tracks first name them (common, then max, then aicd)."""

    wanted = set(keys)
    ordered = []
    for leaves in q.TRACKS.values():
        for leaf in leaves:
            if leaf.key in wanted and leaf.key not in ordered:
                ordered.append(leaf.key)
    return ordered


def added_boards(track: str) -> list[str]:
    """A ranking's added non-AA boards: its non-AA leaves beyond the common ranking's, in track order."""

    common = {leaf.key for leaf in q.TRACKS[q.DEFAULT_TRACK] if leaf.source != "aa"}
    added = [leaf.key for leaf in q.TRACKS[track] if leaf.source != "aa" and leaf.key not in common]
    return board_keys_in_track_order(added)


def named_boards(text: str) -> frozenset[str]:
    """The registered boards a piece of prose names (aliases included)."""

    return frozenset(key for key, pattern in _PATTERNS.items() if pattern.search(text))
