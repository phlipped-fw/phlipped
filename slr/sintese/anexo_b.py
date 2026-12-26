# builds annex B.2 (english, compact) from ../extracao.csv; free-text fields stay in the full sheet
import csv, json
from norm import fam, tel
from tabelas import TEL, envk
c = json.load(open('cites.json'))
inc = sorted((r for r in csv.DictReader(open('../extracao.csv')) if r['decisao_c3'] == 'incluir'), key=lambda r: r['id'])
TYPE = {'proposta': 'Proposal', 'avaliacao': 'Evaluation', 'survey': 'Secondary', 'estudo de caso': 'Case study'}
PH = {'prevenir': 'P', 'detetar': 'D', 'responder': 'R'}
FAMS = {'A': 'USB/HID', 'B': 'Rogue AP/radio', 'C': 'Sub-GHz/RKE', 'D': 'RFID/PACS'}
rows = ['| Id | Study | Layer | Family | Type | Setting | Phase | Telemetry | RQ | Q |', '|---|---|---|---|---|---|---|---|---|---|']
for r in inc:
    ph = '+'.join(PH[p] for p in ('prevenir', 'detetar', 'responder') if p in r['fase']) or 'n.a.'
    t = TEL.get(tel(r), tel(r)) if 'detetar' in r['fase'] else 'n.a.'
    rows.append(f"| {r['id']} | {c[r['id']]} | {r['camada'].replace('0+1','0, 1')} | {FAMS[fam(r)]} | {TYPE[r['tipo_estudo']]} | {envk(r['ambiente_avaliacao'])} | {ph} | {t} | {r['qi'].replace('QI','RQ')} | {r['qualidade_total']} |")
txt = ("Table B.1: Data extraction summary of the 91 included studies. Phase: P prevent, D detect, R respond. Q: quality score (0 to 5). "
       "The full extraction form with all eight fields per study (objective, method, contribution, results and metrics, limitations, among others) is in the supplementary file `slr/extracao.csv`.\n\n" + '\n'.join(rows) + '\n')
open('anexo_b2.md', 'w').write(txt); print(len(inc), 'rows')
