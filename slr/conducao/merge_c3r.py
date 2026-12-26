# merges round-2 full-text crivo 3 into ../extracao.csv, marks I5 not-retrieved, prints counts
import csv, shutil, datetime, collections
I5 = {'R348', 'R350', 'R365', 'R380'}
path = '../extracao.csv'
rows = list(csv.DictReader(open(path)))
fields = list(rows[0].keys())
new = {}
for n in range(1, 5):
    for r in csv.DictReader(open(f'c3r_extracao_{n}.csv')):
        r['lote'] = f'R{n}'
        new[r['id']] = r
assert len(new) == 104, len(new)
assert all(r['decisao_c3'] in ('incluir', 'excluir') for r in new.values())
shutil.copy(path, f'_bak_2026-11-25/extracao__{datetime.date.today()}_pre-c3r.csv')
out = []
for r in rows:
    if r['id'] in new:
        out.append({k: new[r['id']].get(k, '') for k in fields})
    elif r['id'] in I5:
        r.update(decisao_c3='excluir', motivo_exclusao='I5: texto integral não obtido (desvio D5)')
        out.append(r)
    else:
        out.append(r)
out += [{k: new[i].get(k, '') for k in fields} for i in new if i not in {r['id'] for r in rows}]
out.sort(key=lambda r: r['id'])
w = csv.DictWriter(open(path, 'w', newline=''), fieldnames=fields); w.writeheader(); w.writerows(out)
print(len(out), collections.Counter(r['decisao_c3'] for r in out))
print(collections.Counter(r['motivo_exclusao'].split(':')[0].split(' ')[0] for r in out if r['decisao_c3'] == 'excluir'))
