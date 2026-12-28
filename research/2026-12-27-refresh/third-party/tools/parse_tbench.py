"""Parse tbench.ai server-rendered flight payload into rows-v41.json (shape of the 2026-12-17 capture).
The /terminal-bench/4.0 URL serves the same 4.1 board, so only 4.1 is written.
Run: python3 -I research/2026-12-27-refresh/third-party/tools/parse_tbench.py <tbench-dir> <readAt>
"""
import json, re, sys
from pathlib import Path
tdir=Path(sys.argv[1]); readat=sys.argv[2]
def flight(path):
    html=Path(path).read_text(errors="replace")
    return "".join(json.loads(m.group(1)) for m in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html, re.S))
text=flight(tdir/"index-v41.html"); dec=json.JSONDecoder(); blocks=[]
for m in re.finditer(r'"rows":\[\{"id":"[0-9a-f-]+","leaderboard_id":"([0-9a-f-]+)"', text):
    rows,_=dec.raw_decode(text, m.start()+len('"rows":'))
    upd=re.findall(r'"updated_at":"([^"]+)"',text[max(0,m.start()-600):m.start()])
    blocks.append((rows, upd[-1] if upd else None, m.group(1)))
rows,upd,lid=max(blocks,key=lambda b:len(b[0]))
out=[{"rank":r.get("rank"),"model":r["metadata"]["model_display"]["label"],"effort":r["metadata"].get("reasoning_effort"),"agent":r["metadata"]["agent_display"]["label"],"accuracy":r["metrics"].get("accuracy"),"ci95":r["metrics"].get("accuracy_ci95_half_width"),"date":r["metadata"].get("date"),"status":r.get("status"),"rowUpdatedAt":r.get("updated_at")} for r in rows]
doc={"source":"https://www.tbench.ai/?version=4.1","scrapedAt":readat,"leaderboardUpdatedAt":upd,"leaderboardId":lid,"rowCount":len(out),"rows":out,
     "captureMethod":"plain-HTTPS HTML flight payload, cross-checked against the built-in-browser rendered table (see capture.json)"}
(tdir/"rows-v41.json").write_text(json.dumps(doc,indent=1)+"\n")
print("tbench v4.1 rows",len(out),"updated",upd)
