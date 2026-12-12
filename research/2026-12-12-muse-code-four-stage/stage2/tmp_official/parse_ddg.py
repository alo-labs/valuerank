import sys,re,html,urllib.parse
t=sys.stdin.read()
if not t.strip(): print("  (empty response)"); sys.exit(0)
if re.search(r"anomaly|cf-chl|challenge-form|captcha|unusual traffic", t, re.I): print("  (bot challenge / anomaly page: NOT REACHED)"); sys.exit(0)
n=0
for m in re.finditer(r'<a[^>]*class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', t, re.S):
    href=html.unescape(m.group(1))
    if "uddg=" in href: href=urllib.parse.unquote(href.split("uddg=")[1].split("&")[0])
    title=html.unescape(re.sub(r"<[^>]+>","",m.group(2))).strip()
    print("  ", href[:170], "|", title[:120]); n+=1
print("  results:", n)
