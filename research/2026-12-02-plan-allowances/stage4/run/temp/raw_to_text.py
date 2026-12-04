"""Extract readable text from an ARCHIVED raw HTML file (stdlib only) into a body file for `note new`.

Usage: python3 -I raw_to_text.py <archive/raw-file> <out-body.md> <source-url> <fetch_time_utc> <sha256>

Use ONLY when the MANIFEST row for that file says ARCHIVED (a plain GET was served the real page).
Never use on a challenge / login page. The body opens with a provenance banner.
"""
import html.parser
import re
import sys

SKIP = {"script", "style", "noscript", "svg", "template", "head"}
BLOCK = {"p", "div", "li", "tr", "br", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article",
         "table", "ul", "ol", "pre", "blockquote", "td", "th", "time", "header", "footer"}


class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.out.append("\n")
        if tag in ("h1", "h2", "h3", "h4"):
            self.out.append("#" * int(tag[1]) + " ")
        if tag == "li":
            self.out.append("- ")
        if tag == "time":
            for k, v in attrs:
                if k == "datetime" and v:
                    self.out.append("[datetime=" + v + "] ")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)


def main():
    raw, out, url, ts, sha = sys.argv[1:6]
    data = open(raw, "rb").read()
    text = data.decode("utf-8", errors="replace")
    p = P()
    p.feed(text)
    body = "".join(p.out)
    body = re.sub(r"[ \t\r\f\v]+", " ", body)
    body = re.sub(r"\n\s*\n\s*\n+", "\n\n", body).strip()
    banner = (
        "> PROVENANCE: text extracted from raw bytes archived by a plain HTTP GET (no JS executed) at "
        + ts + " UTC; sha256 " + sha + "; source " + url
        + ". Headless crawl was blocked; no challenge was solved or bypassed.\n\n"
    )
    open(out, "w", encoding="utf-8").write(banner + body + "\n")
    print(len(body.split()), "words")


if __name__ == "__main__":
    main()
