# apa 7 entries + in-text cites for snowball studies from openalex metadata
import csv, json, re
D = json.load(open('../exportacoes/snowball_openalex_2026-11-30.json'))['records']
sb = {r['id']: r for r in csv.DictReader(open('snowball_identificados.csv'))}
inc = [r['id'] for r in csv.DictReader(open('sb3_extracao.csv')) if r['decisao_c3'] == 'incluir']
def apa_name(full):
    parts = full.replace('.', '. ').split()
    sur = parts[-1]; ini = ' '.join(p[0] + '.' for p in parts[:-1] if p[0].isalpha())
    return sur, f'{sur}, {ini}'.strip().rstrip(',')
out, cites = [], {}
for i in inc:
    w = D[sb[i]['openalex']]['w']
    names = [apa_name(a['author']['display_name']) for a in w.get('authorships', [])]
    if not names: names = [('Anon.', 'Anon.')]
    au = names[0][1] if len(names) == 1 else (', '.join(n[1] for n in names[:19]) if len(names) <= 20 else ', '.join(n[1] for n in names[:19]) + ', ... ' + names[-1][1])
    if 1 < len(names) <= 20: au = ', '.join(n[1] for n in names[:-1]) + ', & ' + names[-1][1]
    src = ((w.get('primary_location') or {}).get('source') or {}).get('display_name') or sb[i]['venue'] or ''
    doi = (w.get('doi') or '')
    out.append((names[0][0].lower(), f"- [{i}] {au} ({w['publication_year']}). {w['title'].rstrip('.')}. *{src}*. {doi}".rstrip()))
    s = [n[0] for n in names]
    cites[i] = (s[0] if len(s) == 1 else f'{s[0]} and {s[1]}' if len(s) == 2 else f'{s[0]} et al.') + f" ({w['publication_year']})"
open('referencias_snowball.md', 'w').write('# Referências dos estudos do snowballing (APA 7, metadados OpenAlex; rever nomes compostos)\n\n' + '\n'.join(e for _, e in sorted(out)) + '\n')
json.dump(cites, open('cites_sb.json', 'w'), ensure_ascii=False, indent=0)
print(len(out)); [print(k, v) for k, v in list(cites.items())[:27]]
