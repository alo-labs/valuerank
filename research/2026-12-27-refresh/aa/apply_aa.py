"""Apply the 2026-12-17 AA research files to data/ (E4 runs this; brief step 5).

    python3 research/2026-12-17-ember-1-1-admission/aa/apply_aa.py [--root DIR] [--dry-run]

Root defaults to the repo root (3 levels up from this file). Writes, from the research folder:
  data/aa_frontier_capture.json            <- aa_frontier_capture.json
  data/aa_reconciliation_inventory.json    <- aa_reconciliation_inventory.json
  data/aa_mapping.json                     <- aa_mapping.json
  data/aa/aa_extract.json                  <- aa_extract.json
  data/aa/aa_v432_snapshot.json            <- aa-pages.json
  data/aa/coding_agents_capture.json       <- coding_agents_capture.json
  data/aa/coding_agents_manifest.json      <- coding_agents_manifest.json
  data/aa/cost_charts_capture.json         <- cost_charts_capture.json
  data/aa/aa_footnote_register.json        <- footnote_register.json
  data/v3_configuration_map.json           <- configuration-map-proposal.json
Does NOT run build_aa_metrics/scoring (E4's regen). Prints files written + counts; --dry-run writes nothing.
"""
from __future__ import annotations
import argparse, json, shutil, sys
from pathlib import Path

HERE = Path(__file__).parent
PAIRS = [
    ("aa_frontier_capture.json", "data/aa_frontier_capture.json"),
    ("aa_reconciliation_inventory.json", "data/aa_reconciliation_inventory.json"),
    ("aa_mapping.json", "data/aa_mapping.json"),
    ("aa_extract.json", "data/aa/aa_extract.json"),
    ("aa-pages.json", "data/aa/aa_v432_snapshot.json"),
    ("coding_agents_capture.json", "data/aa/coding_agents_capture.json"),
    ("coding_agents_manifest.json", "data/aa/coding_agents_manifest.json"),
    ("cost_charts_capture.json", "data/aa/cost_charts_capture.json"),
    ("footnote_register.json", "data/aa/aa_footnote_register.json"),
    ("configuration-map-proposal.json", "data/v3_configuration_map.json"),
]

def main() -> int:
    ap = argparse.ArgumentParser(prog="apply_aa")
    ap.add_argument("--root", default=str(HERE.parent.parent.parent))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    root = Path(args.root)
    written = []
    for src_name, dst_rel in PAIRS:
        src = HERE / src_name
        if not src.exists():
            print(f"MISSING research source: {src}", file=sys.stderr); return 1
        # validate JSON parses before copying
        json.loads(src.read_text())
        dst = root / dst_rel
        if args.dry_run:
            written.append(f"{dst_rel} (dry-run)")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            written.append(dst_rel)
    cohort = json.loads((HERE / "cohort.json").read_text())["configurations"]
    print(json.dumps({"root": str(root), "dryRun": args.dry_run, "written": written,
                      "cohortRows": len(cohort),
                      "frontier": sum(1 for r in cohort if r["chartTier"] == "frontier"),
                      "near": sum(1 for r in cohort if r["chartTier"] == "near"),
                      "retained": sum(1 for r in cohort if r["chartTier"] == "retained")}, indent=1))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
