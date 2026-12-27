"""Capture the cohort's AA model pages (O132, O145) with valuerank.capture_aa's page reader, into this folder.
    python3 research/2026-12-17-ember-1-1-admission/aa/capture_pages.py research/2026-12-17-ember-1-1-admission/aa/aa-pages.json
"""
import concurrent.futures, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from valuerank.capture_aa import capture
from valuerank.clock import iso_z
HERE = Path(__file__).parent
COHORT = json.loads((HERE / "cohort.json").read_text())
def safe(e):
    try:
        return capture(e, {})
    except Exception as exc:  # recorded, not dropped: retained rows AA no longer publishes (O145)
        return {"id": e["id"], "url": e["url"], "error": f"{type(exc).__name__}: {exc}"}
pages = list(concurrent.futures.ThreadPoolExecutor(max_workers=4).map(safe, COHORT["configurations"]))
doc = {"schemaVersion": "valuerank-aa-page-snapshot/v2", "benchmarkVersion": "Artificial Analysis Intelligence Index v5.1.1",
       "capturedAt": iso_z(), "source": "https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index",
       "concurrency": 4, "pages": pages}
Path(sys.argv[1]).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"pages": len(pages), "capturedAt": doc["capturedAt"]}))
