"""WBS 7.2: the a15 refreeze-in-build guard (research/2026-12-27-refresh/release/refreeze.py).

Pure guard tests only: fake frozen files in tmp_path, no build, no real data/ writes.
The module is loaded from its research/ location so importing it can never trigger a build.
"""

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
REFREEZE_PY = REPO_ROOT / "research/2026-12-27-refresh/release/refreeze.py"
PREVIOUS_ANCHORS = REPO_ROOT / "research/2026-12-27-refresh/release/previous-anchors"
REAL_TREE = "/Users/shafqat/projects/valuerank-refresh"
SCRATCH_TREE = "/tmp/wbs72-scratch-worktree"

A14_IDS = ("v3-2026-12-17-a14", "v3-2026-12-17-a14-common", "v3-2026-12-17-a14-aicd")
A15_IDS = ("v3-2026-12-27-a15", "v3-2026-12-27-a15-common", "v3-2026-12-27-a15-aicd")
FROZEN_FILES = ("v3_frozen.json", "v3_frozen_common.json", "v3_frozen_aicd.json")


def load_refreeze():
    spec = importlib.util.spec_from_file_location("wbs72_refreeze", REFREEZE_PY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


refreeze = load_refreeze()


def state(anchor_versions=A14_IDS, frozen_ats=("2026-12-17", "2026-12-17", "2026-12-17"),
          policy_version=15, repo_root=REAL_TREE):
    return {
        "anchor_versions": tuple(anchor_versions),
        "frozen_ats": tuple(frozen_ats),
        "policy_version": policy_version,
        "repo_root": repo_root,
    }


def args(rehearsal=False, pin=None, recover_before_stamp=False, recover_after_stamp=None):
    return {
        "rehearsal": rehearsal,
        "pin": pin,
        "recover_before_stamp": recover_before_stamp,
        "recover_after_stamp": recover_after_stamp,
    }


# --- default run -------------------------------------------------------------

def test_default_run_admitted_on_clean_a14_state():
    assert refreeze.decide(state(), args()) == "run"


@pytest.mark.parametrize("index", [0, 1, 2])
def test_plain_rerun_with_any_a15_on_disk_refused(index):
    ids = list(A14_IDS)
    ids[index] = A15_IDS[index]
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(anchor_versions=ids), args())


def test_all_a15_on_disk_plain_rerun_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(anchor_versions=A15_IDS), args())


@pytest.mark.parametrize("version", [14, 16, None])
def test_policy_version_not_15_refused(version):
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(policy_version=version), args())


# --- recovery flags: admitted in their own state ------------------------------

def test_recover_before_stamp_admitted_when_no_a15_on_disk():
    assert refreeze.decide(state(), args(recover_before_stamp=True)) == "recover-before-stamp"


def test_recover_after_stamp_admitted_when_all_a15_and_stamp_matches():
    stamp = "2026-12-27T09:31:00Z"
    admitted = state(anchor_versions=A15_IDS, frozen_ats=("2026-12-27",) * 3)
    assert refreeze.decide(admitted, args(recover_after_stamp=stamp)) == "recover-after-stamp"


# --- recovery flags: refused in the other state --------------------------------

def test_recover_before_stamp_refused_when_a15_on_disk():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(anchor_versions=A15_IDS), args(recover_before_stamp=True))


def test_recover_after_stamp_refused_when_still_a14():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(), args(recover_after_stamp="2026-12-27T09:31:00Z"))


def test_recover_after_stamp_refused_when_only_some_a15():
    ids = [A15_IDS[0], A14_IDS[1], A15_IDS[2]]
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(
            state(anchor_versions=ids, frozen_ats=("2026-12-27",) * 3),
            args(recover_after_stamp="2026-12-27T09:31:00Z"),
        )


def test_recover_after_stamp_with_wrong_stamp_refused():
    admitted_shape = state(anchor_versions=A15_IDS, frozen_ats=("2026-12-27",) * 3)
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(admitted_shape, args(recover_after_stamp="2026-12-26T09:31:00Z"))


def test_both_recovery_flags_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(
            state(),
            args(recover_before_stamp=True, recover_after_stamp="2026-12-27T09:31:00Z"),
        )


# --- rehearsal -----------------------------------------------------------------

def test_rehearsal_in_real_tree_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(
            state(repo_root=REAL_TREE),
            args(rehearsal=True, pin="2026-12-27T09:31:00Z"),
        )


def test_rehearsal_in_scratch_tree_admitted():
    assert refreeze.decide(
        state(repo_root=SCRATCH_TREE),
        args(rehearsal=True, pin="2026-12-27T09:31:00Z"),
    ) == "rehearsal"


def test_rehearsal_with_recover_before_stamp_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(
            state(repo_root=SCRATCH_TREE),
            args(rehearsal=True, pin="2026-12-27T09:31:00Z", recover_before_stamp=True),
        )


def test_rehearsal_with_recover_after_stamp_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(
            state(repo_root=SCRATCH_TREE, anchor_versions=A15_IDS,
                  frozen_ats=("2026-12-27",) * 3),
            args(rehearsal=True, pin="2026-12-27T09:31:00Z",
                 recover_after_stamp="2026-12-27T09:31:00Z"),
        )


def test_rehearsal_with_a15_on_disk_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(
            state(repo_root=SCRATCH_TREE, anchor_versions=A15_IDS),
            args(rehearsal=True, pin="2026-12-27T09:31:00Z"),
        )


def test_rehearsal_without_pin_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(repo_root=SCRATCH_TREE), args(rehearsal=True))


def test_pin_without_rehearsal_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(), args(pin="2026-12-27T09:31:00Z"))


# --- recover-before-stamp restore ----------------------------------------------

def _write_fake(directory, name, anchor_version, frozen_at="2026-12-17", marker=""):
    document = {"anchorVersion": anchor_version, "frozenAt": frozen_at, "marker": marker}
    path = directory / name
    path.write_text(json.dumps(document, indent=2) + "\n")
    return path


def test_recover_before_stamp_restores_files_matching_previous_anchors(tmp_path):
    previous = tmp_path / "previous-anchors"
    data = tmp_path / "data"
    previous.mkdir()
    data.mkdir()
    for name, anchor_id in zip(FROZEN_FILES, A14_IDS):
        _write_fake(previous, name, anchor_id, marker=f"previous-{name}")
        _write_fake(data, name, "v3-2026-12-17-a13", marker=f"stale-{name}")

    manifest = refreeze.restore_previous_anchors(data, previous)

    for name, anchor_id in zip(FROZEN_FILES, A14_IDS):
        restored = json.loads((data / name).read_text())
        assert restored["anchorVersion"] == anchor_id
        assert refreeze.anchor_version_number(restored["anchorVersion"]) == 14
        expected_sha = hashlib.sha256((previous / name).read_bytes()).hexdigest()
        assert hashlib.sha256((data / name).read_bytes()).hexdigest() == expected_sha
        assert manifest[name] == expected_sha
    assert set(manifest) == set(FROZEN_FILES)


# --- previous-anchors deliverable ------------------------------------------------

def test_previous_anchors_hold_the_three_a14_objects():
    expected = {
        "v3_frozen.json": "v3-2026-12-17-a14",
        "v3_frozen_common.json": "v3-2026-12-17-a14-common",
        "v3_frozen_aicd.json": "v3-2026-12-17-a14-aicd",
    }
    for name, anchor_id in expected.items():
        path = PREVIOUS_ANCHORS / name
        assert path.is_file(), f"missing previous anchor {path}"
        assert json.loads(path.read_text())["anchorVersion"] == anchor_id


# === Triager-accepted fixes (t-w72-r1): F1, F2, F3, F6, F7 ====================================

import os
import shutil
import stat
import subprocess
import sys
from datetime import datetime, timezone

from valuerank import paths as vr_paths

RELEASE_DIR = REPO_ROOT / "research/2026-12-27-refresh/release"
PIN = "2026-12-27T09:31:00Z"
STAMP_OBSERVED = "2026-12-17T08:32:22Z"


def _write_state(data, versions, frozen_at):
    data.mkdir(parents=True, exist_ok=True)
    for name, anchor_id in zip(FROZEN_FILES, versions):
        _write_fake(data, name, anchor_id, frozen_at=frozen_at, marker=f"on-disk-{name}")


def _snapshot(directory):
    return {p.name: p.read_bytes() for p in sorted(Path(directory).iterdir())}


@pytest.fixture
def tree(tmp_path, monkeypatch):
    """A scratch tree: a14 frozen files, previous-anchors copies, valuerank.paths pointed at it,
    refreeze.run_build recorded instead of run, VALUERANK_NOW absent (and restored afterwards)."""
    root = tmp_path / "scratch"
    data = root / "data"
    previous = tmp_path / "previous-anchors"
    _write_state(data, A14_IDS, "2026-12-17")
    previous.mkdir()
    for name, anchor_id in zip(FROZEN_FILES, A14_IDS):
        _write_fake(previous, name, anchor_id, marker=f"previous-{name}")
    monkeypatch.setattr(vr_paths, "ROOT", root)
    monkeypatch.setattr(vr_paths, "DATA", data)
    monkeypatch.setenv("VALUERANK_NOW", "restore-marker")  # records the original state for teardown
    monkeypatch.delenv("VALUERANK_NOW")
    calls = []
    monkeypatch.setattr(refreeze, "run_build", lambda pin=None: calls.append(pin))

    class Tree:
        pass

    t = Tree()
    t.root, t.data, t.previous, t.calls, t.monkeypatch = root, data, previous, calls, monkeypatch

    def run(argv):
        return refreeze.main(argv, repo_root=root, data_dir=data, previous_dir=previous)

    t.run = run
    return t


ACTION_ARGV = {
    "run": [],
    "recover-before-stamp": ["--recover-before-stamp"],
    "rehearsal": ["--rehearsal", "--pin", PIN],
    "recover-after-stamp": ["--recover-after-stamp", PIN],
}


def _prepare(tree, action):
    if action == "recover-after-stamp":
        _write_state(tree.data, A15_IDS, "2026-12-27")
    return ACTION_ARGV[action]


# --- F1: ambient VALUERANK_NOW refused for the unpinned actions ------------------

@pytest.mark.parametrize("action", ["run", "recover-before-stamp"])
def test_f1_ambient_valuerank_now_refused_and_nothing_written(tree, action, capsys):
    argv = _prepare(tree, action)
    tree.monkeypatch.setenv("VALUERANK_NOW", "2026-01-01T00:00:00Z")
    before = _snapshot(tree.data)
    assert tree.run(argv) == 1
    assert tree.calls == []
    assert _snapshot(tree.data) == before
    assert "VALUERANK_NOW" in capsys.readouterr().err


def test_f1_blank_ambient_valuerank_now_is_not_a_pin(tree):
    tree.monkeypatch.setenv("VALUERANK_NOW", "   ")
    assert tree.run([]) == 0
    assert tree.calls == [None]


# --- F7: the build's package root/data must be the tree the guard inspected ------------

@pytest.mark.parametrize("action", ["run", "recover-before-stamp", "rehearsal", "recover-after-stamp"])
@pytest.mark.parametrize("which", ["root", "data", "both"])
def test_f7_package_paths_mismatch_refused_for_every_action(tree, tmp_path, action, which):
    argv = _prepare(tree, action)
    elsewhere = tmp_path / "other-tree"
    if which in ("root", "both"):
        tree.monkeypatch.setattr(vr_paths, "ROOT", elsewhere)
    if which in ("data", "both"):
        tree.monkeypatch.setattr(vr_paths, "DATA", elsewhere / "data")
    before = _snapshot(tree.data)
    assert tree.run(argv) == 1
    assert tree.calls == []
    assert _snapshot(tree.data) == before
    assert "VALUERANK_NOW" not in os.environ


@pytest.mark.parametrize("action", ["run", "rehearsal", "recover-after-stamp"])
def test_f7_matching_paths_admitted(tree, action):
    argv = _prepare(tree, action)
    assert tree.run(argv) == 0
    assert len(tree.calls) == 1


# --- F6(a): _stamp_date accepts only what datetime.fromisoformat parses ------------------

@pytest.mark.parametrize("bad", ["2026-12-27GARBAGE", "2026-12-27 garbage", "2026-12-27T", "nope", ""])
def test_f6a_stamp_date_rejects_non_iso(bad):
    assert refreeze._stamp_date(bad) is None


@pytest.mark.parametrize("good,date", [("2026-12-27T09:31:00Z", "2026-12-27"),
                                       ("2026-12-27T09:31:00+00:00", "2026-12-27")])
def test_f6a_stamp_date_accepts_iso(good, date):
    assert refreeze._stamp_date(good) == date


# N2 (t-w72-r3): a bare date (no time component) would pin midnight; it is now refused (was accepted above).
@pytest.mark.parametrize("bare", ["2026-12-27", " 2026-12-27 ", "20261227"])
def test_n2_stamp_date_refuses_bare_date(bare):
    assert refreeze._stamp_date(bare) is None


def test_f6a_garbage_recover_after_stamp_refused():
    admitted_shape = state(anchor_versions=A15_IDS, frozen_ats=("2026-12-27",) * 3)
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(admitted_shape, args(recover_after_stamp="2026-12-27GARBAGE"))


def test_f6a_garbage_rehearsal_pin_refused():
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(repo_root=SCRATCH_TREE), args(rehearsal=True, pin="2026-12-27GARBAGE"))


# --- F6(c): the run action prints the clock.utcnow() instant just before run_build() ------

def test_f6c_run_prints_clock_instant_before_build(tree, capsys):
    from valuerank import clock
    tree.monkeypatch.setattr(clock, "utcnow", lambda: datetime(2026, 12, 27, 9, 31, 4, tzinfo=timezone.utc))
    seen = []

    def build(pin=None):
        seen.append(capsys.readouterr().out)

    tree.monkeypatch.setattr(refreeze, "run_build", build)
    assert tree.run([]) == 0
    assert len(seen) == 1
    assert "2026-12-27T09:31:04+00:00" in seen[0]


# --- F6(b): the stamp is documented as ranking_summary.json observedAt ----------------------

def test_f6b_help_and_docstring_name_observed_at(capsys):
    assert "observedAt" in refreeze.__doc__
    with pytest.raises(SystemExit):
        refreeze.parse_args(["--help"])
    assert "observedAt" in capsys.readouterr().out.replace("\n", " ")


# --- F2: regen.sh E184 pre-check (explicit E184_TRACKS), run in a stubbed scratch tree ------

MAX_OLD, COMMON_OLD, AICD_OLD = "2774ca1a24867d8c", "9c122a3ecb672aae", "9c122a3ecb672aae"
NEW = "ffffffffffffffff"
TRACK_FILES = {"max": "v3_frozen.json", "common": "v3_frozen_common.json", "aicd": "v3_frozen_aicd.json"}


@pytest.fixture
def regen_tree(tmp_path):
    """tmp/research/2026-12-27-refresh/release/{regen.sh,helper,previous-anchors} + tmp/data, with python3 -m and
    npm stubbed so nothing real runs. Returns a runner."""
    release = tmp_path / "research/2026-12-27-refresh/release"
    (release / "previous-anchors").mkdir(parents=True)
    data = tmp_path / "data"
    data.mkdir()
    shutil.copy(RELEASE_DIR / "regen.sh", release / "regen.sh")
    for helper in RELEASE_DIR.glob("e184_check.py"):
        shutil.copy(helper, release / helper.name)
    (data / "ranking_summary.json").write_text(json.dumps({"observedAt": STAMP_OBSERVED}))
    log = tmp_path / "calls.log"
    stubs = tmp_path / "stubs"
    stubs.mkdir()
    py3 = stubs / "python3"
    py3.write_text(f'#!/bin/bash\nif [ "$1" = "-m" ]; then echo "$@" >> "{log}"; exit 0; fi\nexec "{sys.executable}" "$@"\n')
    npm = stubs / "npm"
    npm.write_text(f'#!/bin/bash\necho "npm $@" >> "{log}"\nexit 0\n')
    for stub in (py3, npm):
        stub.chmod(stub.stat().st_mode | stat.S_IXUSR)

    def configure(previous_hashes, current_hashes):
        for track, name in TRACK_FILES.items():
            (release / "previous-anchors" / name).write_text(json.dumps({"mainWorkload": previous_hashes[track]}))
            (data / name).write_text(json.dumps({"mainWorkload": current_hashes[track]}))

    def run(e184_tracks=None):
        env = {k: v for k, v in os.environ.items() if k not in ("E184_TRACKS", "VALUERANK_NOW")}
        env["PATH"] = f"{stubs}:{env['PATH']}"
        if e184_tracks is not None:
            env["E184_TRACKS"] = e184_tracks
        log.write_text("")
        result = subprocess.run(["bash", str(release / "regen.sh")], capture_output=True, text=True, env=env, cwd=tmp_path)
        return result, log.read_text().splitlines()

    class RegenTree:
        pass

    r = RegenTree()
    r.configure, r.run = configure, run
    return r


def _dual_run_lines(lines):
    return [line for line in lines if "dual-run" in line]


def _dual_run_tracks(lines):
    """The --track value of each logged dual-run invocation, in order; each line must carry exactly one."""
    tracks = []
    for line in _dual_run_lines(lines):
        words = line.split()
        assert words.count("--track") == 1, f"dual-run without exactly one --track: {line!r}"
        tracks.append(words[words.index("--track") + 1])
    return tracks


SAME = {"max": MAX_OLD, "common": COMMON_OLD, "aicd": AICD_OLD}


def test_f2_all_hashes_match_runs_all_three_dual_runs(regen_tree):
    regen_tree.configure(SAME, SAME)
    result, lines = regen_tree.run()
    assert result.returncode == 0, result.stderr
    assert len(_dual_run_lines(lines)) == 3
    assert _dual_run_tracks(lines) == ["max", "common", "aicd"]
    for line, (track, name) in zip(_dual_run_lines(lines), TRACK_FILES.items()):
        assert f"--track {track} " in line + " " and line.endswith(f"previous-anchors/{name}")
    assert any("valuerank.build_scores" in line for line in lines)


def test_f2_mismatch_not_listed_stops_with_message_before_anything_runs(regen_tree):
    regen_tree.configure(SAME, {**SAME, "common": NEW})
    result, lines = regen_tree.run()
    assert result.returncode != 0
    assert (f"E184: common main workload changed (a14 {COMMON_OLD}, a15 {NEW}); "
            "list it in E184_TRACKS after recording the disclosure") in result.stderr
    assert not any("build_scores" in line or "scenarios" in line for line in lines)
    assert not any("--track common" in line for line in _dual_run_lines(lines))


def test_f2_mismatch_listed_skips_that_track_only(regen_tree):
    regen_tree.configure(SAME, {**SAME, "common": NEW})
    result, lines = regen_tree.run(e184_tracks="common")
    assert result.returncode == 0, result.stderr
    assert "E184: no dual run for common" in result.stdout
    dual = _dual_run_lines(lines)
    assert len(dual) == 2
    assert _dual_run_tracks(lines) == ["max", "aicd"]
    assert not any("--track common" in line for line in dual)
    assert any("--track aicd" in line for line in dual)
    assert any("valuerank.build_scores" in line for line in lines)


def test_f2_listed_but_hashes_match_stops_as_stale(regen_tree):
    regen_tree.configure(SAME, SAME)
    result, lines = regen_tree.run(e184_tracks="aicd")
    assert result.returncode != 0
    assert "E184" in result.stderr and "aicd" in result.stderr and "stale" in result.stderr
    assert not any("build_scores" in line for line in lines)


def test_f2_mismatch_in_one_track_does_not_excuse_another_unlisted_one(regen_tree):
    regen_tree.configure(SAME, {**SAME, "max": NEW, "aicd": NEW})
    result, lines = regen_tree.run(e184_tracks="max")
    assert result.returncode != 0
    assert "E184: aicd main workload changed" in result.stderr
    assert not any("build_scores" in line for line in lines)


def test_f2_unknown_listed_track_stops(regen_tree):
    regen_tree.configure(SAME, SAME)
    result, lines = regen_tree.run(e184_tracks="commn")
    assert result.returncode != 0
    assert "commn" in result.stderr
    assert not any("build_scores" in line for line in lines)


# --- F3 (retrospective coverage: header edit, no new behaviour) -------------------------------

def test_f3_header_lists_only_the_refreeze_line_and_body_runs_dual_runs_once():
    text = (RELEASE_DIR / "regen.sh").read_text()
    header = text.split("set -e", 1)[0]
    assert "refreeze.py" in header
    assert "value_v3 dual-run" not in header
    body = text.split("set -e", 1)[1]
    assert body.count("python3 -m valuerank.value_v3 dual-run") == 1  # the one place, inside the dual_run() helper
    assert [line.split()[0:2] for line in body.splitlines() if line.startswith("dual_run ")] == [["dual_run", t] for t in ("max", "common", "aicd")]


# --- F2-r2 C: e184_check reports an unreadable mainWorkload as an E184 stop, not a traceback ---------

def _load_e184_check():
    spec = importlib.util.spec_from_file_location("wbs72_e184_check", RELEASE_DIR / "e184_check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("defect", ["missing_file", "missing_key"])
@pytest.mark.parametrize("side", ["previous", "data"])
def test_c_unreadable_main_workload_is_an_e184_stop(tmp_path, capsys, defect, side):
    e184 = _load_e184_check()
    dirs = {"previous": tmp_path / "previous-anchors", "data": tmp_path / "data"}
    for d in dirs.values():
        d.mkdir()
        for name in TRACK_FILES.values():
            (d / name).write_text(json.dumps({"mainWorkload": MAX_OLD}))
    broken = dirs[side] / "v3_frozen_common.json"
    if defect == "missing_file":
        broken.unlink()
    else:
        broken.write_text(json.dumps({"anchorVersion": "x"}))
    with pytest.raises(ValueError, match=r"^E184: cannot read mainWorkload from .*v3_frozen_common\.json: "):
        e184.check(dirs["previous"], dirs["data"], "")
    assert e184.main([str(dirs["previous"]), str(dirs["data"])]) == 1
    err = capsys.readouterr().err
    assert err.startswith("E184: cannot read mainWorkload from ") and str(broken) in err


# === Triager-accepted round-3 fixes (t-w72-r3): N1, N1-b, N2 ====================================

# --- N1: a crash part-way through the freeze loop (partial -a15) is a before-stamp failure ----------

PARTIAL_A15 = [
    (A15_IDS[0], A14_IDS[1], A14_IDS[2]),
    (A15_IDS[0], None, A14_IDS[2]),
    (A14_IDS[0], A15_IDS[1], A15_IDS[2]),
    (None, None, A15_IDS[2]),
]


@pytest.mark.parametrize("ids", PARTIAL_A15)
def test_n1_recover_before_stamp_admitted_on_partial_a15(ids):
    assert refreeze.decide(state(anchor_versions=ids), args(recover_before_stamp=True)) == "recover-before-stamp"


def test_n1_recover_before_stamp_still_refused_when_all_three_a15():
    with pytest.raises(refreeze.RefreezeRefused, match="not all three"):
        refreeze.decide(state(anchor_versions=A15_IDS, frozen_ats=("2026-12-27",) * 3), args(recover_before_stamp=True))


@pytest.mark.parametrize("ids", PARTIAL_A15)
def test_n1_plain_run_still_refused_on_partial_a15(ids):
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(anchor_versions=ids), args())


def test_n1_partial_a15_tree_restored_byte_for_byte_then_rebuilt_unpinned(tree):
    _write_fake(tree.data, FROZEN_FILES[0], A15_IDS[0], frozen_at="2026-12-27", marker="partial-a15")
    (tree.data / FROZEN_FILES[1]).unlink()
    assert tree.run(["--recover-before-stamp"]) == 0
    assert tree.calls == [None]
    for name in FROZEN_FILES:
        assert (tree.data / name).read_bytes() == (tree.previous / name).read_bytes()
        assert refreeze.anchor_version_number(json.loads((tree.data / name).read_text())["anchorVersion"]) == 14


# --- N1-b: a truncated/unreadable frozen file (crash inside write_text) --------------------------------
# Under --recover-before-stamp only, an unreadable file counts as not-a15 when at least one readable file
# is not -a15 (a14 or absent): that state is unreachable after the stamp, because --recover-after-stamp
# rewrites a15 over a15. If every readable file is -a15 the state is ambiguous (a crash on the last file of
# the first freeze, or inside a --recover-after-stamp rewrite) and stays refused, so a complete stamp is
# never overwritten.

TRUNCATED = '{\n  "anchorVersion": "v3-2026-12-27-a15-common",\n  "frozenAt": "2026-12-27",\n  "anc'


@pytest.mark.parametrize("layout", [
    (A14_IDS[0], "truncated", A14_IDS[2]),       # crash writing the first file (common; quality.TRACKS order)
    ("truncated", A15_IDS[1], A14_IDS[2]),       # crash writing the second file (max)
    ("truncated", A14_IDS[1], A14_IDS[2]),
    (A15_IDS[0], "truncated", None),
])
def test_n1b_recover_before_stamp_overwrites_truncated_frozen_file(tree, layout):
    for name, entry in zip(FROZEN_FILES, layout):
        path = tree.data / name
        if entry is None:
            path.unlink()
        elif entry == "truncated":
            path.write_text(TRUNCATED)
        else:
            _write_fake(tree.data, name, entry, frozen_at="2026-12-27", marker="on-disk")
    assert tree.run(["--recover-before-stamp"]) == 0
    assert tree.calls == [None]
    for name in FROZEN_FILES:
        assert (tree.data / name).read_bytes() == (tree.previous / name).read_bytes()


@pytest.mark.parametrize("layout", [
    (A15_IDS[0], A15_IDS[1], "truncated"),       # ambiguous: crash writing aicd (last), first freeze or recover-after
    ("truncated", "truncated", "truncated"),
])
def test_n1b_recover_before_stamp_refuses_truncated_file_when_rest_could_be_a_complete_stamp(tree, layout, capsys):
    for name, entry in zip(FROZEN_FILES, layout):
        if entry == "truncated":
            (tree.data / name).write_text(TRUNCATED)
        else:
            _write_fake(tree.data, name, entry, frozen_at="2026-12-27", marker="on-disk")
    before = _snapshot(tree.data)
    assert tree.run(["--recover-before-stamp"]) == 1
    assert tree.calls == []
    assert _snapshot(tree.data) == before
    assert "unreadable" in capsys.readouterr().err


def test_n1b_recover_before_stamp_with_truncated_file_and_bad_previous_anchor_writes_nothing(tree):
    (tree.data / FROZEN_FILES[1]).write_text(TRUNCATED)
    _write_fake(tree.previous, FROZEN_FILES[2], A15_IDS[2], marker="wrong-previous")
    before = _snapshot(tree.data)
    with pytest.raises(refreeze.RefreezeRefused, match="does not carry -a14"):
        tree.run(["--recover-before-stamp"])
    assert tree.calls == []
    assert _snapshot(tree.data) == before


@pytest.mark.parametrize("action", ["run", "rehearsal", "recover-after-stamp"])
def test_n1b_other_actions_still_refuse_an_unreadable_frozen_file(tree, action):
    argv = _prepare(tree, action)
    (tree.data / FROZEN_FILES[1]).write_text(TRUNCATED)
    before = _snapshot(tree.data)
    with pytest.raises(refreeze.RefreezeRefused, match="cannot read frozen file"):
        tree.run(argv)
    assert tree.calls == []
    assert _snapshot(tree.data) == before


def test_n1b_read_on_disk_state_strict_by_default(tmp_path):
    _write_state(tmp_path, A14_IDS, "2026-12-17")
    (tmp_path / FROZEN_FILES[0]).write_text(TRUNCATED)
    with pytest.raises(refreeze.RefreezeRefused, match="cannot read frozen file"):
        refreeze.read_on_disk_state(tmp_path, 15, tmp_path)


def test_n1b_decide_refuses_unreadable_entries_outside_recover_before():
    unreadable = {**state(), "unreadable": (False, True, False)}
    for flags in (args(), args(rehearsal=True, pin=PIN)):
        with pytest.raises(refreeze.RefreezeRefused, match="unreadable"):
            refreeze.decide({**unreadable, "repo_root": SCRATCH_TREE}, flags)
    assert refreeze.decide(unreadable, args(recover_before_stamp=True)) == "recover-before-stamp"


# --- N2: --recover-after-stamp and --pin must carry a time component (a bare date pins midnight) -------

@pytest.mark.parametrize("bare", ["2026-12-27", "20261227"])
def test_n2_bare_date_recover_after_stamp_refused(bare):
    admitted_shape = state(anchor_versions=A15_IDS, frozen_ats=("2026-12-27",) * 3)
    with pytest.raises(refreeze.RefreezeRefused, match="time component"):
        refreeze.decide(admitted_shape, args(recover_after_stamp=bare))


@pytest.mark.parametrize("bare", ["2026-12-27", "20261227"])
def test_n2_bare_date_rehearsal_pin_refused(bare):
    with pytest.raises(refreeze.RefreezeRefused, match="time component"):
        refreeze.decide(state(repo_root=SCRATCH_TREE), args(rehearsal=True, pin=bare))


def test_n2_bare_date_recover_after_stamp_refused_end_to_end(tree, capsys):
    _write_state(tree.data, A15_IDS, "2026-12-27")
    before = _snapshot(tree.data)
    assert tree.run(["--recover-after-stamp", "2026-12-27"]) == 1
    assert tree.calls == []
    assert _snapshot(tree.data) == before
    assert "time component" in capsys.readouterr().err


@pytest.mark.parametrize("instant", ["2026-12-27T09:31:00Z", "2026-12-27T09:31:00.123456+00:00", "2026-12-27T09:31"])
def test_n2_full_instants_still_admitted(instant):
    admitted_shape = state(anchor_versions=A15_IDS, frozen_ats=("2026-12-27",) * 3)
    assert refreeze.decide(admitted_shape, args(recover_after_stamp=instant)) == "recover-after-stamp"
    assert refreeze.decide(state(repo_root=SCRATCH_TREE), args(rehearsal=True, pin=instant)) == "rehearsal"


# --- L1 (t-w72-r4): _stamp_date compares the stamp's UTC date (a naive stamp is UTC, as in clock.py) ------

@pytest.mark.parametrize("stamp,utc_date", [("2026-12-27T01:00:00+05:00", "2026-12-26"),
                                            ("2026-12-26T22:00:00-05:00", "2026-12-27"),
                                            ("2026-12-27T01:00:00", "2026-12-27")])
def test_l1_stamp_date_is_the_utc_date(stamp, utc_date):
    assert refreeze._stamp_date(stamp) == utc_date


def test_l1_offset_recover_after_stamp_compared_on_utc_date():
    stamp = "2026-12-27T01:00:00+05:00"  # 2026-12-26T20:00:00Z
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide(state(anchor_versions=A15_IDS, frozen_ats=("2026-12-27",) * 3),
                        args(recover_after_stamp=stamp))
    assert refreeze.decide(state(anchor_versions=A15_IDS, frozen_ats=("2026-12-26",) * 3),
                           args(recover_after_stamp=stamp)) == "recover-after-stamp"


# === Slip to 2026-12-28: the pre-build DATE assertion (PLAN 4.3 slip mechanism) ====================

# refreeze.main refuses (non-zero exit, nothing written) when valuerank.release.DATE, parsed as
# "%B %d, %Y", is not the build's UTC day: run / recover-before-stamp -> the current UTC day (via
# valuerank.clock.utcnow, VALUERANK_NOW honoured as there); --rehearsal --pin -> the pin's UTC day;
# --recover-after-stamp -> the stamp's UTC day. The decide() guard below is unit-tested directly.

import valuerank.clock as vr_clock
import valuerank.release as vr_release

SLIP_DATE = "December 28, 2026"
SLIP_PIN = "2026-12-28T09:31:00Z"


@pytest.fixture(autouse=True)
def _align_release_date_to_authored_build_day(request, monkeypatch):
    """Keep the pre-existing guard tests on their authored 2026-12-27 build day.

    Those tests predate the DATE assertion and pin 2026-12-27 instants throughout; without this
    their main() runs would trip the new (correct) DATE check for the wrong reason. The slip tests
    below override release.DATE explicitly. No existing test is edited or weakened.
    """
    # tree deletes VALUERANK_NOW, so clock.utcnow would fall back to the real wall clock; pin it to
    # the same authored 2026-12-27 day as DATE, so these tests pass on any run date (before this pin
    # they only passed while the wall clock read 2026-12-27). Tests that mock clock.utcnow (the slip
    # tests, test_f6c) set their own day afterwards and still override this pin.
    # Scoped to tree-using tests only: non-tree tests (regen/e184check) never call main().
    if "tree" not in request.fixturenames:
        yield
        return
    monkeypatch.setattr(vr_release, "DATE", "December 27, 2026")
    monkeypatch.setattr(vr_clock, "utcnow", lambda: datetime(2026, 12, 27, 9, 31, 4, tzinfo=timezone.utc))
    yield


def _slip_state(action_args):
    """An otherwise-admissible on-disk state for the given args."""
    if action_args.get("recover_after_stamp"):
        return state(anchor_versions=A15_IDS, frozen_ats=("2026-12-28",) * 3)
    return state()


def test_slip_date_check_helper_matches_and_mismatches():
    """Unit: the DATE/build-day predicate itself (the seam main() and decide() share)."""
    assert refreeze.date_in_sync(SLIP_DATE, "2026-12-28") is True
    assert refreeze.date_in_sync(SLIP_DATE, "2026-12-27") is False
    assert refreeze.date_in_sync(SLIP_DATE, "2026-12-31") is False


@pytest.mark.parametrize("action", ["run", "recover-before-stamp", "rehearsal", "recover-after-stamp"])
def test_slip_decide_refuses_mismatched_date(tree, action):
    """decide() refuses a DATE that is not the build's UTC day, in every mode.

    run / recover-before-stamp: the harness clock reads 2026-12-27, so the slip's Dec-28 DATE is a
    mismatch today. rehearsal / recover-after-stamp: the pin/stamp day IS 2026-12-28, so the old
    Dec-31 DATE mismatches it."""
    wrong = SLIP_DATE if action in ("run", "recover-before-stamp") else "December 31, 2026"
    with pytest.raises(refreeze.RefreezeRefused):
        refreeze.decide({**_slip_state(args()), "release_date": wrong,
                         "build_day": refreeze._stamp_date(SLIP_PIN) if action in ("rehearsal", "recover-after-stamp") else "2026-12-27"},
                        {"rehearsal": action == "rehearsal",
                         "pin": SLIP_PIN if action == "rehearsal" else None,
                         "recover_before_stamp": action == "recover-before-stamp",
                         "recover_after_stamp": SLIP_PIN if action == "recover-after-stamp" else None})


@pytest.mark.parametrize("action", ["run", "recover-before-stamp"])
def test_slip_main_refuses_mismatched_date(tree, action, capsys):
    """main() exits non-zero, writes nothing and never builds when DATE != current UTC day."""
    from valuerank import clock as vr_clock
    tree.monkeypatch.setattr(vr_clock, "utcnow", lambda: datetime(2026, 12, 28, 9, 31, 4, tzinfo=timezone.utc))
    tree.monkeypatch.setattr(vr_release, "DATE", "December 27, 2026")
    _prepare(tree, action) if action == "recover-before-stamp" else _prepare(tree, "run")
    before = _snapshot(tree.data)
    argv = ACTION_ARGV[action]
    assert tree.run(argv) == 1
    assert tree.calls == []
    assert _snapshot(tree.data) == before
    assert "DATE" in capsys.readouterr().err


def test_slip_main_refuses_rehearsal_pin_day_mismatch(tree, capsys):
    tree.monkeypatch.setattr(vr_release, "DATE", "December 27, 2026")
    before = _snapshot(tree.data)
    assert tree.run(["--rehearsal", "--pin", SLIP_PIN]) == 1
    assert tree.calls == []
    assert _snapshot(tree.data) == before
    assert "DATE" in capsys.readouterr().err


def test_slip_main_refuses_recover_after_stamp_day_mismatch(tree, capsys):
    tree.monkeypatch.setattr(vr_release, "DATE", "December 27, 2026")
    _write_state(tree.data, A15_IDS, "2026-12-28")
    before = _snapshot(tree.data)
    assert tree.run(["--recover-after-stamp", SLIP_PIN]) == 1
    assert tree.calls == []
    assert _snapshot(tree.data) == before
    assert "DATE" in capsys.readouterr().err


@pytest.mark.parametrize("action", ["run", "recover-before-stamp", "rehearsal", "recover-after-stamp"])
def test_slip_main_admits_matching_date(tree, action):
    """A DATE equal to the build's UTC day passes the check and reaches the build in every mode."""
    from valuerank import clock as vr_clock
    if action in ("run", "recover-before-stamp"):
        tree.monkeypatch.setattr(vr_clock, "utcnow", lambda: datetime(2026, 12, 28, 9, 31, 4, tzinfo=timezone.utc))
    if action == "recover-after-stamp":
        _write_state(tree.data, A15_IDS, "2026-12-28")
    tree.monkeypatch.setattr(vr_release, "DATE", SLIP_DATE)
    argv = {"run": [], "recover-before-stamp": ["--recover-before-stamp"],
            "rehearsal": ["--rehearsal", "--pin", SLIP_PIN],
            "recover-after-stamp": ["--recover-after-stamp", SLIP_PIN]}[action]
    assert tree.run(argv) == 0
    assert len(tree.calls) == 1
