"""Compile ranked rows kept per ranking for every screened board, Rigorous pass.

Grades: rigorous (finalists, from resolved cells in results/latest/cells.json),
standard-verified (analysis/coverage_by_ranking.json), coverage-verified (screening B cells
with verify/coverage verdicts applied), screening (assess/screening-rigorous or the
screening archive), triage (discovery triage cohort_exact only).
Run from the run folder: python3 -I analysis/compile_coverage.py
"""
import glob, json, os, re

RUN = os.getcwd()
std = json.load(open('analysis/coverage_by_ranking.json'))
RANKED = std['rankedIds']
BMAP = json.load(open('analysis/b_item_config_ids.json'))
FINALISTS = json.load(open('run-config.json'))['run'].get('finalists', [])
ledger = json.load(open('ledger.json'))['rows']
screened = sorted(r['slug'] for r in ledger if r.get('disposition') == 'screened')
names = {r['slug']: r.get('name') for r in ledger}


def files(folder, slug):
    return sorted(f for f in glob.glob(f'{folder}/*.json') if re.fullmatch(re.escape(slug) + r'-[A-Z][A-Z0-9]*\.json', os.path.basename(f)))


def kept(exact):
    out = {}
    for rk, ids in RANKED.items():
        k = [i for i in ids if i in exact]
        out[rk] = {'kept': len(k), 'lost': len(ids) - len(k), 'lostRows': [i for i in ids if i not in exact]}
    return out


def exact_from_items(items):
    return sorted(BMAP[i['id']] for i in items if i['id'] in BMAP and i.get('level') == 'native')


cells = {}
if os.path.exists('results/latest/cells.json'):
    cells = json.load(open('results/latest/cells.json'))['cells']

triage = {}
for f in sorted(glob.glob('discovery/triage*.json')):
    d = json.load(open(f))
    rows = d if isinstance(d, list) else (d.get('rows') or d.get('items') or d.get('candidates') or [])
    for r in rows:
        if r.get('slug'):
            triage[r['slug']] = (f, r)   # later files (rig-*) override earlier

ALIAS = {'kernelbench-cuda': 'kernelbench-com-cuda'}
products = {}
for slug in screened:
    rec = {'name': names.get(slug)}
    if slug in FINALISTS and slug in cells:
        exact = sorted(BMAP[i] for i, c in cells[slug].items() if i in BMAP and c['level'] == 'native')
        rec.update(grade='rigorous', source='results/latest/cells.json')
    elif slug in std['products']:
        p = std['products'][slug]
        rec.update(grade='standard-verified', source='analysis/coverage_by_ranking.json',
                   byRanking=p['byRanking'], exactCohort=p['exactCohort'])
        products[slug] = rec
        continue
    else:
        f = files('assess/screening-rigorous', slug) + files('assess/screening-archive', slug)
        if f:
            items = {i['id']: dict(i) for i in json.load(open(f[0]))['items']}
            v = files('verify/coverage', slug)
            pi = f'verify/coverage-pi/{slug}-B.json'
            if os.path.exists(pi):
                # Amendment 8: a Pi agent on the owner's Mac checked the B cells blind; the lead
                # rules on every disagreement in analysis/scope-1-rulings.out.json (final_level wins).
                piv = {i['id']: i['level'] for i in json.load(open(pi))['items']}
                rulings = {}
                if os.path.exists('analysis/scope-1-rulings.out.json'):
                    rulings = {(i['slug'], i['id']): i['final_level'] for i in json.load(open('analysis/scope-1-rulings.out.json'))['items']}
                dis = sorted((k for k in items if k in piv and piv[k] != items[k]['level']), key=lambda k: int(k[1:]))
                for k in dis:
                    if (slug, k) in rulings:
                        items[k]['level'] = rulings[(slug, k)]
                rec.update(grade='coverage-verified', source=f'{f[0]} + {pi}',
                           piDisagreements=dis, unruled=[k for k in dis if (slug, k) not in rulings])
                exact = exact_from_items(items.values())
            elif v:
                for it in json.load(open(v[0]))['items']:
                    if it['id'] in items and it.get('verdict') == 'changed' and it.get('new_level'):
                        items[it['id']]['level'] = it['new_level']
                rec.update(grade='coverage-verified', source=f'{f[0]} + {v[0]}')
            else:
                rec.update(grade='screening', source=f[0])
            exact = exact_from_items(items.values())
        else:
            t = triage.get(slug) or triage.get(ALIAS.get(slug, ''))
            if not t:
                rec.update(grade='missing'); products[slug] = rec; continue
            exact = sorted(t[1].get('cohort_exact') or [])
            rec.update(grade='triage', source=t[0])
    rec['exactCohort'] = len(exact)
    rec['byRanking'] = kept(set(exact))
    products[slug] = rec

out = {'source': 'analysis/compile_coverage.py; ranked ids from analysis/coverage_by_ranking.json (v3.10.0)',
       'rankedToday': std['rankedToday'], 'products': products}
json.dump(out, open('analysis/coverage_rigorous_all.json', 'w'), indent=1)
rows = sorted(products.items(), key=lambda kv: -(kv[1].get('byRanking', {}).get('valuerank', {}).get('kept', -1)))
for s, r in rows:
    b = r.get('byRanking', {})
    print(f"{s:42s} {r['grade']:18s} VR {b.get('valuerank',{}).get('kept','-'):>2} FL {b.get('frontier-leaders',{}).get('kept','-'):>2} AICD {b.get('ai-coding-daily',{}).get('kept','-'):>2}")
