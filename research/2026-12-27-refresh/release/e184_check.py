"""WBS 7.2 regen.sh E184 pre-check (explicit, never an automatic skip).

    python3 e184_check.py <previous-anchors dir> <data dir>        (E184_TRACKS in the environment)

For each ranking (max, common, aicd) compare the a14 `mainWorkload` in previous-anchors/ with the
current frozen file's. Prints one `run:<track>` or `skip:<track>` per ranking on stdout and exits 0, or
prints one `E184: ...` line on stderr and exits 1 (regen.sh then stops under `set -e`, before any step ran):

  differs, track not listed in E184_TRACKS -> stop (record the disclosure, then list the track)
  differs, track listed                    -> skip:<track> (regen.sh echoes `E184: no dual run for <track>`)
  same, track listed                       -> stop (stale listing)
  same, not listed                         -> run:<track>
"""
import json
import os
import re
import sys
from pathlib import Path

TRACK_FILES = (("max", "v3_frozen.json"), ("common", "v3_frozen_common.json"), ("aicd", "v3_frozen_aicd.json"))


def _main_workload(path):
    """The file's `mainWorkload`, or ValueError (an E184 stop) if the file or the key cannot be read."""
    try:
        return json.loads(Path(path).read_text())["mainWorkload"]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise ValueError(f"E184: cannot read mainWorkload from {path}: {exc!r}") from exc


def check(previous_dir, data_dir, listed_text):
    """Return [(action, track)] or raise ValueError with the E184 stop message."""
    listed = [item for item in re.split(r"[\s,]+", listed_text or "") if item]
    known = {track for track, _ in TRACK_FILES}
    unknown = [item for item in listed if item not in known]
    if unknown:
        raise ValueError(f"E184: E184_TRACKS names unknown track(s) {unknown!r}; known: {sorted(known)!r}")
    plan = []
    for track, name in TRACK_FILES:
        previous = _main_workload(Path(previous_dir) / name)
        current = _main_workload(Path(data_dir) / name)
        if previous != current and track not in listed:
            raise ValueError(f"E184: {track} main workload changed (a14 {previous}, a15 {current}); "
                             "list it in E184_TRACKS after recording the disclosure")
        if previous == current and track in listed:
            raise ValueError(f"E184: {track} is listed in E184_TRACKS but its main workload is unchanged "
                             f"(a14 {previous}, a15 {current}); stale listing, remove it")
        plan.append(("skip" if previous != current else "run", track))
    return plan


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print("usage: e184_check.py <previous-anchors dir> <data dir>", file=sys.stderr)
        return 2
    try:
        plan = check(argv[0], argv[1], os.environ.get("E184_TRACKS", ""))
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    for action, track in plan:
        print(f"{action}:{track}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
