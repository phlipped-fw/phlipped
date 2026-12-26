# regenerates annex B.2 and F.2 to F.5 (english) from the extraction sheets and splices them into relatorio/en/anexos.md
import csv, json, statistics as st, re, io, contextlib
from collections import Counter, defaultdict
from norm import fam, tel
with contextlib.redirect_stdout(io.StringIO()):
    from tabelas import TEL, envk, inc, SB
c = json.load(open('cites.json')); c.update(json.load(open('../snowball/cites_sb.json')))
TYPE = {'proposta': 'Proposal', 'avaliacao': 'Evaluation', 'survey': 'Secondary', 'estudo de caso': 'Case study'}
PH = {'prevenir': 'P', 'detetar': 'D', 'responder': 'R'}
FAMS = {'A': 'USB/HID', 'B': 'Rogue AP/radio', 'C': 'Sub-GHz/RKE', 'D': 'RFID/PACS'}
FAMF = {'A': 'A. USB/HID, cables, implants', 'B': 'B. Rogue AP, hostile radio', 'C': 'C. Sub-GHz, RKE/PKES, ranging', 'D': 'D. RFID/NFC, PACS'}
rows = sorted(inc, key=lambda r: (r['id'][0] != 'R', r['id']))
n, ns = len(rows), len(SB)
b = [f"Table B.2: Data extraction summary of the {n} included studies ({n-ns} from the database search, R ids; {ns} from snowballing, S ids). Phase: P prevent, D detect, R respond. Q: quality score (0 to 5). "
     "The full extraction form for each study (objective, method, contribution, results and metrics, limitations, among other fields) is in the supplementary files `slr/extracao.csv` and `slr/snowball/sb3_extracao.csv`.\n",
     '| Id | Study | Layer | Family | Type | Setting | Phase | Telemetry | RQ | Q |', '|---|---|---|---|---|---|---|---|---|---|']
for r in rows:
    ph = '+'.join(PH[p] for p in ('prevenir', 'detetar', 'responder') if p in r['fase']) or 'n.a.'
    t = TEL.get(tel(r), tel(r)) if 'detetar' in r['fase'] else 'n.a.'
    b.append(f"| {r['id']} | {c[r['id']]} | {r['camada'].replace('0+1', '0, 1')} | {FAMS[fam(r)]} | {TYPE.get(r['tipo_estudo'], r['tipo_estudo'])} | {envk(r['ambiente_avaliacao'])} | {ph} | {t} | {r['qi'].replace('QI', 'RQ')} | {r['qualidade_total']} |")
B = '\n'.join(b) + '\n'
sec = [r for r in rows if r['tipo_estudo'] == 'survey']
q = [float(r['qualidade_total']) for r in rows]
f = [f"Table F.2: Secondary studies among the {n} included (final score)\n", '| Study | Family | Title | Q |', '|---|---|---|---|']
f += [f"| {c[r['id']]} [{r['id']}] | {fam(r)} | {r['titulo']} | {r['qualidade_total']} |" for r in sec]
f += ['', 'Note: three secondary studies assessed in the search were not included: R012 and R073 fell below the quality threshold, and R271 (an ATT&CK-style matrix for LoRaWAN) was excluded as out of scope (E4).', '']
band = lambda lo, hi: sum(lo <= x <= hi for x in q)
f += [f"Table F.3: Distribution of quality scores of the included studies (0 to 5, n = {n})\n", '| Band | Studies |', '|---|---|',
      f"| 4.5 to 5 | {band(4.5, 5)} ({sum(x == 5 for x in q)} at 5, {sum(x == 4.5 for x in q)} at 4.5) |", f"| 4 | {band(4, 4)} |", f"| 3 to 3.5 | {band(3, 3.5)} |",
      f"| 2.5 (threshold) | {band(2.5, 2.5)} |", f"| Mean / median | {st.mean(q):.2f} / {st.median(q):.1f} |", '']
det = [r for r in rows if 'detetar' in r['fase'] and r['tipo_estudo'] != 'survey']
f += [f"Table F.4: Primary detection studies by family and evaluation setting (n = {len(det)})\n", '| Family | Lab | Simulation | Real | Total |', '|---|---|---|---|---|']
tot = Counter()
for k in 'ABCD':
    cc = Counter(envk(r['ambiente_avaliacao']) for r in det if fam(r) == k); s = sum(cc.values()); tot.update(cc)
    f.append(f"| {FAMF[k]} | {cc['Laboratory']} | {cc['Simulation']} | {cc['Real']} | {s} |")
f += [f"| Total | {tot['Laboratory']} | {tot['Simulation']} | {tot['Real']} | {len(det)} |", '', 'Note: as in Table 2.3, "Real" includes studies with any component in a real environment, alone or combined with laboratory or simulation.', '']
g = defaultdict(list)
for r in det: g[tel(r)].append(r['id'])
f += ['Table F.5: Primary detection studies by telemetry (ids for Table 2.3)\n', '| Telemetry | Studies |', '|---|---|']
for k, ids in sorted(g.items(), key=lambda kv: -len(kv[1])):
    lab = TEL.get(k, k)
    if k in ('nenhuma', 'Dispositivo-isco (eventos do próprio dispositivo)'): continue
    f.append(f"| {lab} | {', '.join(sorted(ids))} |")
other = sorted(g.get('nenhuma', []) + g.get('Dispositivo-isco (eventos do próprio dispositivo)', []))
f.append(f"| Other (decoy device; none stated) | {', '.join(other)} |")
F = '\n'.join(f) + '\n\n'
p = '../../relatorio/en/anexos.md'; s = open(p).read()
i = s.index('Table B.2:'); j = s.index('\n## ', i); s = s[:i] + B + '\n' + s[j:]
i = s.index('Table F.2:'); j = s.index('Table F.6:'); s = s[:i] + F + s[j:]
open(p, 'w').write(s); print('annexes regenerated:', n, 'studies,', len(det), 'detection')
