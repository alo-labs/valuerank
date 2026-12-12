import sys,re,html
t=sys.stdin.read()
if re.search(r"captcha|unusual traffic|cf-chl|challenge", t, re.I) and len(t)<20000: print("  (challenge page: NOT REACHED)"); sys.exit(0)
n=0
for m in re.finditer(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>', t, re.S):
    title=html.unescape(re.sub(r"<[^>]+>","",m.group(2))).strip()
    if re.search(r"muse", title+" "+m.group(1), re.I):
        print("  ", m.group(1)[:170], "|", title[:120]); n+=1
print("  muse-matching links:", n, "| anchors:", len(re.findall(r'<a[^>]+href=', t)), "| bytes:", len(t))
