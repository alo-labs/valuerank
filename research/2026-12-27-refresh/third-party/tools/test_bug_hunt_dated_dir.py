"""WBS 3b: dated Bug Hunt ranking capture dir for the 2026-12-27 refresh."""
import hashlib, re
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
DIR = ROOT / "research" / "2026-12-26-bug-hunt-ranking"
PINNED = ROOT / "research" / "2026-12-27-refresh" / "third-party" / "bughunt" / "benchmark.json"
FULL = "f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb"

def test_dated_dir_files_and_contents():
    for n in ("benchmark.json", "ls-remote.txt", "readAt.txt"):
        assert (DIR / n).is_file(), n
    at = (DIR / "readAt.txt").read_text().strip()
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", at), at
    assert datetime.strptime(at, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    assert FULL in (DIR / "ls-remote.txt").read_text()
    assert hashlib.sha256((DIR / "benchmark.json").read_bytes()).hexdigest() == hashlib.sha256(PINNED.read_bytes()).hexdigest()
