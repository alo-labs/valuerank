"""WBS 7.1: outgoing v3.13.0 API-basis ranks recorded; version bumped to v3.14.0.

Derivation (proved against v3120): {row['id']: row['api']['rank']} over
data/scores.json v3.rows (ValueRank/common track) in rows order, api rank not None.
No git calls (CI clones at depth 1); literals only.
"""
import json
from pathlib import Path

from valuerank.release import DATE, SHORT_DATE, VERSION

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ROOT / "data/ranking_history_v1.5.json"

EARLIER_KEYS = ['sourceVersion', 'capturedBeforeRefresh', 'v150', 'v190', 'v191', 'v192', 'v193', 'v194', 'v195', 'v196', 'v197', 'v198', 'v200', 'v300', 'v310', 'v320', 'v330', 'v340', 'v350', 'v360', 'v370', 'v380', 'v390', 'v3100', 'v3110', 'v3120']

V3130 = {
    'gpt-6.2-astra-xhigh': 2,
    'gpt-6.2-astra-high': 3,
    'gpt-6.2-astra': 9,
    'gemini-4-neon-high': 11,
    'gemini-4-neon': 12,
    'claude-fable-5-2': 16,
    'gpt-6.2-astra-medium': 8,
    'gpt-6.2-sol': 4,
    'gpt-6.2-sol-xhigh': 6,
    'gpt-6.2-sol-high': 5,
    'claude-fable-5-2-xhigh': 18,
    'claude-fable-5-2-high': 17,
    'gemini-4-neon-medium': 13,
    'gpt-6.2-sol-medium': 7,
    'claude-opus-5-5': 21,
    'muse-ember-1-1': 1,
    'gpt-6.1-sol': 10,
    'gpt-6.1-sol-medium': 14,
    'gpt-6.1-terra-xhigh': 19,
    'gpt-6.2-sol-low': 15,
    'gpt-6.1-terra-high': 20,
    'gpt-6.1-terra-medium': 22,
    'gpt-6-luna-xhigh': 23,
    'claude-haiku-5-5': 24,
    'claude-haiku-5-5-medium': 26,
    'gpt-6-luna-high': 25,
    'claude-haiku-5-5-low': 28,
    'gpt-6-luna-low': 29,
    'gpt-6-luna-medium': 27,
}


def test_v3130_appended_last_and_exact():
    hist = json.loads(HISTORY.read_text())
    assert list(hist.keys()) == EARLIER_KEYS + ["v3130"]
    assert list(hist["v3130"].items()) == list(V3130.items())


def test_earlier_keys_unchanged_v3120_literal():
    hist = json.loads(HISTORY.read_text())
    assert list(hist.keys())[: len(EARLIER_KEYS)] == EARLIER_KEYS
    # last earlier entry unchanged (spot literal, full check via key list + v3130 test)
    assert hist["v3120"]["gpt-6.2-astra-xhigh"] == 1
    assert hist["v3120"]["gpt-6-luna-medium"] == 27
    assert len(hist["v3120"]) == 28


def test_release_constants():
    assert VERSION == "v3.14.0"
    assert DATE == "December 31, 2026"
    assert SHORT_DATE == "Dec 31"


def test_package_versions():
    assert json.loads((ROOT / "package.json").read_text())["version"] == "3.14.0"
    for line in (ROOT / "pyproject.toml").read_text().splitlines():
        if line.startswith("version ="):
            assert line.strip() == 'version = "3.14.0"'
            break
    else:
        raise AssertionError("no version in pyproject.toml")
