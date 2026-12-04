import json, re, sys, html
t = open('/home/user/hr-vault/research/notes/1422616json.md', encoding='utf-8').read()
i = t.index('{"post_stream"')
d = json.JSONDecoder().raw_decode(t[i:])[0]
out = []
for p in d['post_stream']['posts']:
    c = re.sub(r'<[^>]+>', '', p['cooked'])
    c = html.unescape(c)
    out.append("### #%s %s %s\nhttps://community.openai.com/t/1422616/%s\n%s\n" % (p['post_number'], p['username'], p['created_at'], p['post_number'], c))
open('/home/user/hr-vault/research/runs/plan-allowance-model-evidence-e73309/temp/thread1422616.md', 'w', encoding='utf-8').write("\n".join(out))
print(len(d['post_stream']['posts']), d.get('posts_count'))
