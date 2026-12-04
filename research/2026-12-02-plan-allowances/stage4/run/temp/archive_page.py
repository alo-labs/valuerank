"""Archive one URL's raw bytes into the stage folder's archive/ and append a MANIFEST.tsv row.

Usage: python3 -I archive_page.py <url> [note_id]

Evidence rules honoured:
- Saves the response body exactly as received (no decoding, no rewriting) => byte-exact for what THIS
  plain HTTP GET received. Note: JS-rendered content is not executed; the raw bytes are the server's
  HTML response, which may differ from what a browser renders. The status column says so.
- Sends NO cookies, NO auth headers, stores no credentials. Does not attempt to solve Cloudflare / captcha /
  login challenges: if one is detected the row is marked and the page is NOT counted as archived.
- Writes only inside the stage folder.
"""
import datetime
import hashlib
import os
import re
import sys
import urllib.request
import urllib.error

STAGE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVE = os.path.join(STAGE, "archive")
MANIFEST = os.path.join(ARCHIVE, "MANIFEST.tsv")
HEADER = "url\tfetch_time_utc\tsha256\tbytes\thttp_status\tfile\tnote_id\tstatus\n"

# Interstitial signals only. NOT matched: Cloudflare's passive "challenge-platform" beacon script, which
# appears on normal fully-served pages (verified on help.openai.com 2026-12-02: full article text present).
CHALLENGE_MARKERS = [
    b"<title>Just a moment...</title>", b"cf-chl-", b"cf_chl_opt", b"Attention Required! | Cloudflare",
    b"Verify you are human", b"Checking your browser before accessing",
]
LOGIN_MARKERS = [b"Log in to continue", b"Sign in to continue", b"login_required"]


def slug(url: str) -> str:
    s = re.sub(r"^https?://", "", url)
    s = re.sub(r"[^A-Za-z0-9._-]+", "_", s)[:120]
    return s


def main() -> int:
    url = sys.argv[1]
    note_id = sys.argv[2] if len(sys.argv) > 2 else ""
    os.makedirs(ARCHIVE, exist_ok=True)
    if not os.path.exists(MANIFEST):
        with open(MANIFEST, "w", encoding="utf-8") as f:
            f.write(HEADER)
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-archiver/1.0",
        "Accept": "text/html,application/xhtml+xml,application/json,application/pdf;q=0.9,*/*;q=0.8",
        "Accept-Encoding": "identity",
    })
    code = ""
    body = b""
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            code = str(r.status)
            body = r.read()
    except urllib.error.HTTPError as e:
        code = str(e.code)
        try:
            body = e.read()
        except Exception:
            body = b""
    except Exception as e:  # network / TLS / timeout
        code = "ERR:" + type(e).__name__
        body = b""

    sha = hashlib.sha256(body).hexdigest() if body else ""
    fname = ""
    head = body[:200000]
    if not body:
        status = "NOT_ARCHIVED: no body (" + code + ")"
    elif any(m in head for m in CHALLENGE_MARKERS):
        status = "NOT_ARCHIVED: bot/Cloudflare/captcha challenge page served; not bypassed (challenge bytes kept for audit)"
    elif any(m in head for m in LOGIN_MARKERS):
        status = "NOT_ARCHIVED: login wall served; not bypassed (bytes kept for audit)"
    elif not code.startswith("2"):
        status = "NOT_ARCHIVED: HTTP " + code + " (error body kept for audit)"
    else:
        status = "ARCHIVED: raw bytes as received by plain GET (no JS execution)"
    if body:
        fname = slug(url) + "__" + sha[:12] + ".raw"
        with open(os.path.join(ARCHIVE, fname), "wb") as f:
            f.write(body)
    with open(MANIFEST, "a", encoding="utf-8") as f:
        f.write("\t".join([url, ts, sha, str(len(body)), code, fname, note_id, status]) + "\n")
    print("\t".join([code, str(len(body)), status, fname]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
