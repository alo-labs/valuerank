"""Write the stage-folder README.md: shipped report + stage-folder appendix (archive stats, queued escalations)."""
import csv
import os

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
REPORT = "/home/user/hr-vault/research/notes/final_report_plan-allowance-model-evidence-e73309.md"

rep = open(REPORT, encoding="utf-8").read().rstrip() + "\n"
rows = list(csv.reader(open(RUN + "archive/MANIFEST.tsv", encoding="utf-8"), delimiter="\t"))[1:]
arch = sum(1 for r in rows if len(r) > 7 and r[7].startswith("ARCHIVED"))
notarch = len(rows) - arch

esc = [
    ("19", "bot_block", "https://linux.do/t/topic/3204066"),
    ("9-13", "bot_block", "Reddit search endpoints (r/codex, r/ChatGPTPro, r/google_antigravity, r/MetaAI, site-wide Muse Ember)"),
    ("14-15", "bot_block", "Bluesky public searchPosts endpoints"),
    ("16", "bot_block", "LINUX DO search endpoint"),
    ("17", "login_wall", "Zhihu search"),
    ("3, 5, 8, 20, 23, 24", "bot_block", "ppc.land, pub.towardsai.net, fourweekmba.com, thenewstack.io, alternativeto.net, aicoder.com articles"),
]
app = [
    "",
    "---",
    "",
    "## Appendix: Stage Folder Contents",
    "",
    "This README is a copy of the shipped report (`research/notes/final_report_plan-allowance-model-evidence-e73309.md`, ship gate passed 2026-12-02) plus this appendix.",
    "",
    "- `archive/` holds raw bytes of every fetched page and `archive/MANIFEST.tsv` (columns: url, fetch_time_utc, sha256, bytes, http_status, file, note_id, status).",
    "- MANIFEST rows: %d in total (%d unique URLs); %d archived (raw bytes as received by a plain GET, no JavaScript, no cookies), %d not archived (status column states why: challenge page, login wall, HTTP error, or session proxy policy for github.com / api.github.com). Where a page could not be saved byte-exact, the report marks it NB." % (len(rows), len(set(r[0] for r in rows)), arch, notarch),
    "- Byte-exact means the exact bytes a plain GET received at the logged time; dynamic pages can differ between requests, and JavaScript-rendered pages (X, some docs) archive as shells whose text came from a headless render.",
    "- No cookies, tokens or credentials were sent, printed or stored. No login, CAPTCHA or Cloudflare challenge was attempted.",
    "",
    "Blocked sources queued for a human-operated browser and not reached in this run:",
    "",
    "| Queue id(s) | Reason | Target |",
    "|---|---|---|",
] + ["| %s | %s | %s |" % e for e in esc] + [
    "",
    "Run working files (search plan, batch extraction logs, critic findings, patch and cite-check logs) are under `temp/` and the run root of this folder.",
    "",
]
open(RUN + "README.md", "w", encoding="utf-8").write(rep + "\n".join(app))
print("README written", len(rep.split()), "+ appendix")
