"""E4c (v3.13.0, anchors a14): re-freeze every ranking's anchors on the 38-row cohort inside the score build, then build.

    PYTHONPATH=. python3 research/2026-12-17-ember-1-1-admission/e4c/refreeze.py   (real clock: the release cutoff is the build instant, O65)

Modelled on research/2026-12-08-adopt-vulcan-argo/refreeze.py. The previous anchor objects (a13) are kept in
previous-anchors/ for the O12 dual run. Run exactly once on the real clock; later rebuilds pin VALUERANK_NOW.
"""
import json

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
