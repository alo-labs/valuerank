"""WBS 7.2 (v3.14.0, anchors a15): re-freeze every ranking's anchors on the 41-id cohort inside the
score build, then build. Modelled on research/2026-12-17-ember-1-1-admission/e4c/refreeze.py.

    PYTHONPATH=. python3 research/2026-12-27-refresh/release/refreeze.py
    (real clock: the release cutoff is the build instant, O65; run exactly once)

Guard (PLAN.md WBS 7.2/7.2b): the default run refuses to write anything if any on-disk frozen file
already carries an `-a15` anchorVersion or if ANCHOR_POLICY["version"] != 15. The only admitted
bypasses are the two explicit recovery paths, each in its own state, and a pinned rehearsal in a
scratch worktree (never the real tree):

    --rehearsal --pin <ISO instant>            scratch tree only; outputs are discarded
    --recover-before-stamp                     not all three at -a15 (none, or a crash mid-freeze): restore a14
                                               from previous-anchors/, rerun unpinned
    --recover-after-stamp <stamp>              all three at -a15 with frozenAt == stamp's date: re-freeze pinned to it

<stamp> is the `observedAt` of data/ranking_summary.json (the instant the real-clock build stamped), as an
ISO instant with a time component (a bare date, which would pin midnight, is refused for it and for --pin);
only what datetime.fromisoformat parses is accepted, and only its UTC date (a naive instant is UTC) is compared
with frozenAt.
The plain run prints the clock.utcnow() instant just before the build, so a stamp-day instant is on record
even if the build dies before ranking_summary.json is written. `run` and `--recover-before-stamp` refuse
to start with VALUERANK_NOW set in the environment (the cutoff build is unpinned); every action refuses
unless valuerank.paths.ROOT/DATA are the tree this script's guard inspected.

Pre-build DATE assertion (PLAN 4.3 slip mechanism): every action refuses unless valuerank.release.DATE,
parsed as "%B %d, %Y", equals the build's UTC day -- the current UTC day for `run` and
`--recover-before-stamp` (the same clock valuerank.clock.utcnow uses, VALUERANK_NOW honoured there),
the --pin's UTC day for `--rehearsal`, and the stamp's UTC day for `--recover-after-stamp`.

Any other combination (a recovery flag in the other state, both flags, a recovery flag with
--rehearsal, --pin without --rehearsal, unknown flags) is refused. Importing this module runs
nothing: the build happens only in main(), after decide() admits the run.
"""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

EXPECTED_POLICY_VERSION = 15
REAL_TREE = Path("/Users/shafqat/projects/valuerank-refresh")
FROZEN_FILES = ("v3_frozen.json", "v3_frozen_common.json", "v3_frozen_aicd.json")
_ANCHOR_VERSION_RE = re.compile(r"-a(\d+)(?:-|$)")


class RefreezeRefused(Exception):
    """The guard refused the run; nothing was written."""


def anchor_version_number(anchor_version):
    """The `a<N>` number freeze() stamps into anchorVersion (`v3-<frozen_at>-a<N>[-<track>]`), or None."""
    if not anchor_version:
        return None
    match = _ANCHOR_VERSION_RE.search(str(anchor_version))
    return int(match.group(1)) if match else None


def _get(source, name, default=None):
    return source.get(name, default) if isinstance(source, dict) else getattr(source, name, default)


def _is_bare_date(stamp):
    """True when the stamp parses as a date alone (no time component): VALUERANK_NOW would read it as midnight."""
    try:
        date.fromisoformat(str(stamp).strip())
    except ValueError:
        return False
    return True


def _stamp_date(stamp):
    """The frozenAt date (freeze stamps release_day.isoformat(), a UTC date) for an ISO instant stamp, taken as the
    stamp's UTC date (an offset is normalised to UTC, a naive instant is UTC); None for anything
    datetime.fromisoformat rejects and for a bare date (no time component, which would pin midnight)."""
    if not stamp:
        return None
    text = str(stamp).strip()
    if _is_bare_date(text):
        return None
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:  # a naive instant is UTC, as valuerank/clock.py utcnow() treats VALUERANK_NOW
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc).date().isoformat()


def date_in_sync(release_date, build_day):
    """True when release_date ("%B %d, %Y", e.g. valuerank.release.DATE) names build_day (an ISO date
    string or a date). False for an unparseable release date or a missing/non-date build day."""
    if not release_date or build_day is None:
        return False
    try:
        parsed = datetime.strptime(str(release_date).strip(), "%B %d, %Y").date()
    except ValueError:
        return False
    if isinstance(build_day, datetime):
        build_day = build_day.date()
    if not isinstance(build_day, date):
        try:
            build_day = date.fromisoformat(str(build_day).strip())
        except ValueError:
            return False
    return parsed == build_day


def _check_release_date(state, args):
    """The pre-build DATE assertion, when the caller supplies both halves.

    state carries release_date (valuerank.release.DATE) and build_day (the UTC day this run would
    stamp: the current UTC day for run/recover-before-stamp, the pin's UTC day for rehearsal, the
    stamp's UTC day for recover-after-stamp). decide() historically takes state without either half:
    when either is absent the check is skipped here and main() enforces it before admitting a run
    (and before writing anything), so the pure guard tests stay valid unchanged."""
    release_date = _get(state, "release_date")
    build_day = _get(state, "build_day")
    if release_date is None or build_day is None:
        return
    if not date_in_sync(release_date, build_day):
        raise RefreezeRefused(
            f"valuerank.release.DATE {release_date!r} is not the build's UTC day {build_day!r}; "
            "re-set DATE/SHORT_DATE (and re-run 4.3) for the slipped build day before building; refusing")


def decide(state, args):
    """Pure guard: map (on-disk state, flag combination) to an action, or raise RefreezeRefused.

    state: anchor_versions (the three anchorVersion fields, None when a file is absent),
           frozen_ats (the three frozenAt fields), policy_version, repo_root (script's resolved root),
           optionally unreadable (three booleans: the file exists but could not be read/parsed).
    args:  rehearsal, pin, recover_before_stamp, recover_after_stamp.
           Optionally (the slip's DATE assertion) state carries release_date and build_day; when
           both are supplied a mismatch refuses here, otherwise main() enforces it before admitting.
    Returns one of "run", "rehearsal", "recover-before-stamp", "recover-after-stamp".
    """
    _check_release_date(state, args)
    anchor_versions = tuple(_get(state, "anchor_versions") or ())
    frozen_ats = tuple(_get(state, "frozen_ats") or ())
    policy_version = _get(state, "policy_version")
    repo_root = _get(state, "repo_root")
    rehearsal = bool(_get(args, "rehearsal"))
    pin = _get(args, "pin")
    recover_before = bool(_get(args, "recover_before_stamp"))
    recover_after = _get(args, "recover_after_stamp")
    unreadable = tuple(bool(flag) for flag in (_get(state, "unreadable") or (False,) * len(FROZEN_FILES)))

    if len(anchor_versions) != len(FROZEN_FILES):
        raise RefreezeRefused(f"expected {len(FROZEN_FILES)} frozen anchor versions, got {anchor_versions!r}")
    if recover_before and recover_after:
        raise RefreezeRefused("both --recover-before-stamp and --recover-after-stamp given; admit exactly one recovery path")
    if rehearsal and (recover_before or recover_after):
        raise RefreezeRefused("--rehearsal does not combine with a recovery flag")
    if pin and not rehearsal:
        raise RefreezeRefused("--pin is only admitted with --rehearsal (recovery pins via --recover-after-stamp <stamp>)")
    if policy_version != EXPECTED_POLICY_VERSION:
        raise RefreezeRefused(
            f"ANCHOR_POLICY['version'] is {policy_version!r}, expected {EXPECTED_POLICY_VERSION}: "
            "bump the policy before refreezing (freeze() stamps a{version} at runtime)")

    numbers = [anchor_version_number(version) for version in anchor_versions]
    has_a15 = [number == EXPECTED_POLICY_VERSION and not bad for number, bad in zip(numbers, unreadable)]
    any_a15 = any(has_a15)
    unreadable_names = [name for name, bad in zip(FROZEN_FILES, unreadable) if bad]

    if recover_before:
        # N1-b: an unreadable (truncated) file counts as not-a15 only when some readable file is not -a15
        # (a14 or absent). That state cannot follow the stamp (--recover-after-stamp rewrites a15 over a15),
        # so the restore may overwrite it. If every readable file is -a15 the state may be a crash inside a
        # --recover-after-stamp rewrite, so it stays refused.
        if unreadable_names and not any(not bad and not a15 for bad, a15 in zip(unreadable, has_a15)):
            raise RefreezeRefused(
                f"frozen file(s) {unreadable_names} are unreadable and every readable file carries -a15 "
                f"({anchor_versions!r}); this may be a crash after the stamp, so --recover-before-stamp is refused. "
                "Inspect data/ by hand (see release/README.md)")
        # A partial a15 state (some but not all three files at -a15) can only come from a crash part-way
        # through the first a14->a15 freeze loop, before ranking_summary.json is written: no a15 stamp
        # exists, so it is a failure before the stamp. A complete a15 stamp stays protected.
        if all(has_a15):
            raise RefreezeRefused(
                "--recover-before-stamp is only admitted when the a15 stamp is incomplete: not all three files "
                "carry -a15 (failure before the stamp, including a crash part-way through the freeze); "
                f"anchorVersions on disk: {anchor_versions!r}. Recovery after the stamp is --recover-after-stamp <stamp>")
        return "recover-before-stamp"

    if unreadable_names:
        raise RefreezeRefused(f"frozen file(s) {unreadable_names} are unreadable; only --recover-before-stamp "
                              "admits an unreadable frozen file (and overwrites it from previous-anchors/)")

    if recover_after:
        if not all(has_a15):
            raise RefreezeRefused(
                "--recover-after-stamp is only admitted when all three files carry -a15 (failure after the stamp); "
                f"anchorVersions on disk: {anchor_versions!r}")
        if _is_bare_date(recover_after):
            raise RefreezeRefused(
                f"--recover-after-stamp {recover_after!r} has no time component (it would pin midnight); pass the full "
                "observedAt instant of data/ranking_summary.json")
        stamp_date = _stamp_date(recover_after)
        if stamp_date is None or len(frozen_ats) != len(FROZEN_FILES) or any(at != stamp_date for at in frozen_ats):
            raise RefreezeRefused(
                f"--recover-after-stamp {recover_after!r} does not match the frozenAt stamp on disk {frozen_ats!r}; refusing")
        return "recover-after-stamp"

    if rehearsal:
        if not pin:
            raise RefreezeRefused("--rehearsal needs --pin <ISO instant>")
        if _is_bare_date(pin):
            raise RefreezeRefused(f"--pin {pin!r} has no time component (it would pin midnight); pass a full ISO instant")
        if _stamp_date(pin) is None:
            raise RefreezeRefused(f"--pin {pin!r} is not an ISO instant")
        if repo_root is None or Path(repo_root).resolve() == REAL_TREE.resolve():
            raise RefreezeRefused(
                "--rehearsal is refused in the real tree (its outputs would stamp the real frozen files); "
                "run it in a scratch worktree")
        if any_a15:
            raise RefreezeRefused(f"an -a15 anchor file is already on disk: {anchor_versions!r}; refusing")
        return "rehearsal"

    if any_a15:
        raise RefreezeRefused(
            f"an -a15 anchor file is already on disk ({anchor_versions!r}); refusing a plain rerun. "
            "Recovery after a failed build is --recover-after-stamp <stamp>")
    return "run"


def restore_previous_anchors(data_dir, previous_dir):
    """Restore the three a14 files from previous-anchors/ byte-for-byte (7.2b, failure before the stamp).

    Verifies, before writing anything, that every previous file carries -a14, then copies the bytes
    and verifies each restored file's sha256 against the manifest computed from previous-anchors/
    and that it still carries -a14. Returns the {filename: sha256} manifest.
    """
    data_dir, previous_dir = Path(data_dir), Path(previous_dir)
    manifest = {}
    for name in FROZEN_FILES:
        source = previous_dir / name
        if not source.is_file():
            raise RefreezeRefused(f"previous anchor {source} is missing; cannot restore")
        document = json.loads(source.read_text())
        if anchor_version_number(document.get("anchorVersion")) != 14:
            raise RefreezeRefused(f"previous anchor {source} does not carry -a14 ({document.get('anchorVersion')!r}); refusing to restore")
        manifest[name] = hashlib.sha256(source.read_bytes()).hexdigest()
    for name in FROZEN_FILES:
        (data_dir / name).write_bytes((previous_dir / name).read_bytes())
    for name in FROZEN_FILES:
        restored = data_dir / name
        digest = hashlib.sha256(restored.read_bytes()).hexdigest()
        document = json.loads(restored.read_text())
        if digest != manifest[name] or anchor_version_number(document.get("anchorVersion")) != 14:
            raise RefreezeRefused(f"restored {restored} failed verification (sha256 {digest[:12]}..., anchorVersion {document.get('anchorVersion')!r})")
    return manifest


def read_on_disk_state(data_dir, policy_version, repo_root, *, tolerate_unreadable=False):
    """State for decide(): the anchorVersion/frozenAt fields freeze() wrote, per frozen file.

    An existing file that cannot be read or parsed (e.g. truncated by a crash inside write_text) raises
    RefreezeRefused, unless tolerate_unreadable (used only for --recover-before-stamp), in which case it
    is reported in `unreadable` with anchorVersion/frozenAt None and decide() rules on it."""
    anchor_versions, frozen_ats, unreadable = [], [], []
    for name in FROZEN_FILES:
        path = Path(data_dir) / name
        if not path.exists():
            anchor_versions.append(None)
            frozen_ats.append(None)
            unreadable.append(False)
            continue
        try:
            document = json.loads(path.read_text())
            if not isinstance(document, dict):
                raise ValueError(f"top level is {type(document).__name__}, not an object")
        except (OSError, ValueError) as exc:
            if not tolerate_unreadable:
                raise RefreezeRefused(f"cannot read frozen file {path}: {exc}") from exc
            anchor_versions.append(None)
            frozen_ats.append(None)
            unreadable.append(True)
            continue
        anchor_versions.append(document.get("anchorVersion"))
        frozen_ats.append(document.get("frozenAt"))
        unreadable.append(False)
    return {"anchor_versions": tuple(anchor_versions), "frozen_ats": tuple(frozen_ats),
            "policy_version": policy_version, "repo_root": str(repo_root), "unreadable": tuple(unreadable)}


def run_build(pin=None):
    """The e4c pattern: freeze each ranking inside the score build, then build. Lazy imports so
    that importing this module (and the guard) never triggers a build."""
    if pin:
        os.environ["VALUERANK_NOW"] = pin
    from valuerank import build_scores, quality as q, value_v3 as v

    original = v.build_tracks

    def refreeze_then_build(configurations, data, *, release_day):
        documents = v.load_documents(data)
        for track in q.TRACKS:
            with q.active_track(track):
                document = v.freeze(v.assemble(configurations, documents, release_day=release_day), frozen_at=release_day.isoformat())
                (data / v.track_file(v.FROZEN_FILE, track)).write_text(json.dumps(document, indent=2, ensure_ascii=False, default=v._json_default) + "\n")
        return original(configurations, data, release_day=release_day)

    v.build_tracks = refreeze_then_build
    build_scores.main()


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="WBS 7.2: guarded a15 refreeze inside the score build (run once, real clock)")
    parser.add_argument("--rehearsal", action="store_true", help="pinned rehearsal in a scratch worktree only; outputs discarded")
    parser.add_argument("--pin", help="ISO instant for --rehearsal (sets VALUERANK_NOW before importing/building)")
    parser.add_argument("--recover-before-stamp", action="store_true",
                        help="failure before the stamp: restore the three a14 files from previous-anchors/, then run unpinned")
    parser.add_argument("--recover-after-stamp", metavar="STAMP",
                        help="failure after the stamp: re-freeze in place pinned to the stamped instant; STAMP is the "
                             "observedAt of data/ranking_summary.json (ISO instant)")
    return parser.parse_args(argv)


def main(argv=None, *, repo_root=None, data_dir=None, previous_dir=None):
    parsed = parse_args(argv)
    script_dir = Path(__file__).resolve().parent
    root = Path(repo_root).resolve() if repo_root else Path(__file__).resolve().parents[3]
    data = Path(data_dir) if data_dir else root / "data"
    previous = Path(previous_dir) if previous_dir else script_dir / "previous-anchors"
    args = {"rehearsal": parsed.rehearsal, "pin": parsed.pin,
            "recover_before_stamp": parsed.recover_before_stamp, "recover_after_stamp": parsed.recover_after_stamp}

    pin = args["pin"] if args["rehearsal"] else args["recover_after_stamp"]
    unpinned = not args["rehearsal"] and not args["recover_after_stamp"]
    if unpinned and os.environ.get("VALUERANK_NOW", "").strip():
        print("refreeze.py: refused: VALUERANK_NOW is set in the environment; the real-clock cutoff build runs unpinned. "
              "Unset it and rerun; nothing was written.", file=sys.stderr)
        return 1
    from valuerank import paths
    if paths.ROOT.resolve() != root or paths.DATA.resolve() != data.resolve():
        print(f"refreeze.py: refused: valuerank.paths ROOT={paths.ROOT} DATA={paths.DATA} is not the tree this script guards "
              f"(root {root}, data {data}); run with PYTHONPATH set to that tree. Nothing was written.", file=sys.stderr)
        return 1
    if pin:
        os.environ["VALUERANK_NOW"] = pin
    from valuerank.value_v3 import ANCHOR_POLICY

    # Pre-build DATE assertion (PLAN 4.3): DATE must name this run's UTC build day. The clock has
    # VALUERANK_NOW pinned for the pinned modes already; for the unpinned modes VALUERANK_NOW was
    # refused above, so utcnow() is the real current UTC day (the same source build_scores uses).
    from valuerank import clock as _clock
    from valuerank import release as _release
    if args["rehearsal"]:
        build_day = _stamp_date(args["pin"])
    elif args["recover_after_stamp"]:
        build_day = _stamp_date(args["recover_after_stamp"])
    else:
        build_day = _clock.utcnow().date().isoformat()
    # An unparseable pin/stamp (build_day None) is refused by decide() with its own message below;
    # the DATE assertion compares days, so it only fires on a day the run would actually stamp.
    if build_day is not None and not date_in_sync(_release.DATE, build_day):
        print(f"refreeze.py: refused: valuerank.release.DATE {_release.DATE!r} is not the build's UTC day "
              f"{build_day!r}; re-set DATE/SHORT_DATE (and re-run 4.3) for the slipped build day before "
              "building. Nothing was written.", file=sys.stderr)
        return 1

    state = read_on_disk_state(data, ANCHOR_POLICY["version"], root,
                               tolerate_unreadable=bool(args["recover_before_stamp"]) and not args["recover_after_stamp"]
                               and not args["rehearsal"])
    state = {**state, "release_date": _release.DATE, "build_day": build_day}
    try:
        action = decide(state, args)
    except RefreezeRefused as exc:
        print(f"refreeze.py: refused: {exc}", file=sys.stderr)
        return 1

    if action == "recover-before-stamp":
        manifest = restore_previous_anchors(data, previous)
        print("refreeze.py: restored a14 anchors from previous-anchors/: "
              + ", ".join(f"{name} sha256={digest[:12]}..." for name, digest in manifest.items()))
        run_build()
    elif action == "rehearsal":
        print(f"refreeze.py: rehearsal in {root} pinned to {args['pin']} (outputs discarded)")
        run_build(pin=args["pin"])
    elif action == "recover-after-stamp":
        print(f"refreeze.py: recovery after stamp {args['recover_after_stamp']}: re-freezing in place pinned to it")
        run_build(pin=args["recover_after_stamp"])
    else:
        from valuerank import clock
        print(f"refreeze.py: real-clock build starting at {clock.utcnow().isoformat()} (record this instant; "
              "it is the --recover-after-stamp fallback if the build dies before ranking_summary.json is written)")
        run_build()
    return 0


if __name__ == "__main__":
    sys.exit(main())
