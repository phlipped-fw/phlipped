# one round backward+forward snowballing over included studies via openalex (wohlin 2014)
import csv, json, time, re, urllib.request, urllib.parse, sys
BASE = 'https://api.openalex.org'
SEL = 'id,doi,title,publication_year,type,language,abstract_inverted_index,primary_location,authorships'
def get(path, **q):
    url = BASE + path + ('?' + urllib.parse.urlencode(q) if q else '')
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'slr-snowball/0.1'}), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 ** i)
        except Exception:
            time.sleep(2 ** i)
    raise SystemExit('failed ' + url)
inc = [r for r in csv.DictReader(open('../extracao.csv')) if r['decisao_c3'] == 'incluir']
doi = {r['id']: r['doi'] for r in csv.DictReader(open('../conducao/crivo3_candidatos.csv'))}
seeds, back, fwd = {}, {}, {}
for r in inc:
    d = doi[r['id']].lower()
    w = get(f'/works/doi:{d}', select='id,referenced_works,cited_by_count') if d else None
    if not w: print('no oa', r['id'], d, file=sys.stderr); continue
    wid = w['id'].rsplit('/', 1)[1]; seeds[r['id']] = wid
    for ref in w['referenced_works']: back.setdefault(ref.rsplit('/', 1)[1], set()).add(r['id'])
    page = 1
    while w['cited_by_count']:
        res = get('/works', filter=f'cites:{wid},publication_year:2021-2026', select=SEL, per_page=200, page=page)
        for x in res['results']: fwd.setdefault(x['id'].rsplit('/', 1)[1], [x, set()])[1].add(r['id'])
        if page * 200 >= res['meta']['count']: break
        page += 1
    time.sleep(0.15)
recs = {}
ids = list(back)
for i in range(0, len(ids), 50):
    res = get('/works', filter='openalex:' + '|'.join(ids[i:i+50]), select=SEL, per_page=50)
    for x in res['results']:
        k = x['id'].rsplit('/', 1)[1]; recs[k] = {'w': x, 'via': 'trás', 'from': sorted(back.get(k, ()))}
    time.sleep(0.15)
for k, (x, s) in fwd.items():
    if k in recs: recs[k]['via'] = 'trás+frente'; recs[k]['from'] = sorted(set(recs[k]['from']) | s)
    else: recs[k] = {'w': x, 'via': 'frente', 'from': sorted(s)}
json.dump({'date': '2026-11-30', 'seeds': seeds, 'records': {k: {**v} for k, v in recs.items()}},
          open('../exportacoes/snowball_openalex_2026-11-30.json', 'w'), default=list)
print('seeds', len(seeds), 'of', len(inc), 'backward', len(back), 'forward', len(fwd), 'records', len(recs))
