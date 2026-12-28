"""WBS 3c (2026-12-27 refresh): data/tb4.json built from the 2026-12-26 scrape."""
import hashlib
import json
from pathlib import Path
from valuerank.build_tb4 import EXACT_ALIAS
ROOT = Path(__file__).resolve().parents[1]
# data/tb4-scrape.json is a gitignored local working copy (.gitignore: "Refresh scratch and browser captures"; it is the default
# output of `npm run capture:tb4`, so a clean checkout never has it). The canonical evidence is this tracked capture; the
# test reads it and proves it is the very capture data/tb4.json was built from by its sha256.
CAPTURE = ROOT / "research/2026-12-27-refresh/third-party/tbench/tbench-scrape-2026-12-26.json"

def test_tb4_20261227():
    doc = json.loads((ROOT/"data/tb4.json").read_text())
    raw = CAPTURE.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == doc["source"]["captureSha256"]  # the committed capture is the build input
    scrape = json.loads(raw)
    assert len(scrape["rows"]) - 1 == 63
    assert doc["source"]["capturePath"] == "data/tb4-scrape.json"
    assert doc["source"]["capturedAt"].startswith("2026-12-26")
    assert doc["source"]["capturedAt"] == scrape["scrapedAt"]
    # iso_z() truncates microseconds: pinned VALUERANK_NOW=...35.777Z -> ...35Z
    assert doc["observedAt"] == "2026-12-26T23:20:35Z"
    rendered = {r[1] for r in scrape["rows"][1:]}
    aa = json.loads((ROOT/"data/aa_metrics.json").read_text())["models"]
    expected = {v for k, v in EXACT_ALIAS.items() if k in rendered and v in aa}
    assert doc["rowN"] == 63
    assert set(doc["cohortRows"]) == expected
    assert doc["matchedN"] == len(expected)
    # Low-1 literal pins (2026-12-27 build): independent of EXACT_ALIAS derivation above
    assert doc["cohortN"] == 41
    assert doc["rowsWithoutCostN"] == 0
    assert set(doc["cohortRows"]) == {"claude-fable-5-2", "claude-opus-5-6", "claude-sonnet-5-6", "gemini-4-neon", "gpt-6.1-sol", "gpt-6.2-astra", "gpt-6.2-sol", "gpt-6.3-astra", "muse-ember-1-1-xhigh"}
