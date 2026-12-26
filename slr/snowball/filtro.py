# identification filters for snowball records: window, type, dedupe, search-string blocks a+d
import json, csv, re, collections
D = json.load(open('../exportacoes/snowball_openalex_2026-11-30.json'))['records']
norm = lambda t: re.sub(r'[^a-z0-9]', '', (t or '').lower())
known = list(csv.DictReader(open('../conducao/registos_unicos.csv')))
kdoi = {r['doi'].lower() for r in known if r['doi']}; ktit = {norm(r['title']) for r in known}
A = re.compile(r'keystroke injection|badusb|hid attack|malicious usb|usb.based attack|rubber ducky|rfid cloning|nfc relay|card cloning|badge cloning|access card|flipper zero|sub.ghz|rolling code|keyless entry|rolljam|rogue device|drop device|hardware implant|rogue access point|hardware addition|network implant|malicious cable|physical access attack|close access|physical penetration test|physical security assessment|relay attack|physical access control', re.I)
Dd = re.compile(r'detect|defen[cs]e|mitigat|countermeasure|prevent|monitor', re.I)
def abstract(w):
    ii = w.get('abstract_inverted_index') or {}
    pos = sorted((p, t) for t, ps in ii.items() for p in ps); return ' '.join(t for _, t in pos)
c = collections.Counter(); out = []
for k, v in D.items():
    w = v['w']; y = w.get('publication_year') or 0
    if not 2021 <= y <= 2026: c['fora da janela (I2/E2)'] += 1; continue
    if w.get('type') not in ('article', 'review', 'conference-paper', 'book-chapter'): c[f"tipo {w.get('type')}"] += 1; continue
    doi = (w.get('doi') or '').replace('https://doi.org/', '').lower()
    if doi in kdoi or norm(w['title']) in ktit: c['já na pesquisa'] += 1; continue
    ab = abstract(w); txt = (w['title'] or '') + ' ' + ab
    oa = (w.get('primary_location') or {}).get('pdf_url') or ''
    src = (w.get('primary_location') or {}).get('source') or {}
    out.append({'id': f'S{len(out)+1:03d}', 'openalex': k, 'doi': doi, 'year': y, 'title': w['title'], 'venue': src.get('display_name', ''),
                'publisher': src.get('host_organization_name', ''), 'authors': '; '.join(a['author']['display_name'] for a in w.get('authorships', [])[:6]),
                'string_AD': 'sim' if (A.search(txt) and Dd.search(txt)) else 'nao', 'pdf_oa': oa, 'via': v['via'], 'from': ' '.join(v['from']), 'abstract': ab})
c['candidatos'] = len(out)
w = csv.DictWriter(open('snowball_identificados.csv', 'w', newline=''), fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for k, n in c.most_common(): print(n, k)
print(collections.Counter(r['via'] for r in out), collections.Counter(r['publisher'] for r in out).most_common(8))
