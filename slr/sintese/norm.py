# normalises free-text extraction fields into the families used in chapter 2 tables
import csv, re
FAM_FIX = {'S080': 'B', 'R362': 'D', 'R375': 'B', 'R377': 'B', 'R023': 'B', 'R041': 'B'}
TEL_FIX = {'R408': 'Posto: artefactos forenses', 'R344': 'Dispositivo-isco (eventos do próprio dispositivo)', 'R086': 'Posto: USB (descritores, tráfego)',
           'R351': 'Posto: USB (descritores, tráfego)', 'R017': 'Rede sem fios (tramas, RSSI, tempos)', 'R004': 'Camada física rádio (SDR, IQ, CSI, UWB)'}
def fam(r):
    if r['id'] in FAM_FIX: return FAM_FIX[r['id']]
    c = (r['classe'] + ' ' + r['dispositivo'] + ' ' + r['titulo']).lower()
    rules = [('D', r'pacs|controlo de acesso|access control|rfid|nfc|badge|cart[ãa]o|credencial'),
             ('C', r'rke|pkes|pke|keyless|sub-ghz|rolling|rolljam|replay|relay|jamming|uwb|ranging|comando|key fob|fob'),
             ('A', r'hid|usb|teclad|keystroke|cabo|implante|barramento|rs485|plc|fieldbus|kvm|duck'),
             ('B', r'rogue|evil twin|ap |access point|deauth|desautentica|wi-fi|802\.11|r[áa]dio hostil|lora|pineapple')]
    for k, p in rules:
        if re.search(p, c): return k
    return '?'
def tel(r):
    if r['id'] in TEL_FIX: return TEL_FIX[r['id']]
    t = r['telemetria'].lower()
    if t.startswith('n.a') or not t.strip(): return 'nenhuma'
    rules = [('PACS e registos físicos', r'controlo de acesso|pacs|cctv|leitura rfid|registos de leitura'),
             ('Posto: teclado e processos', r'tecla|keydown|processo|input|hid report|relatórios hid|timestamps de relat'),
             ('Posto: USB (descritores, tráfego)', r'usb|descritor|urb|pnp|enumera'),
             ('Posto: artefactos forenses', r'forense|registo do sistema|artefacto|diagnóstico do windows|logs android'),
             ('Rede sem fios (tramas, RSSI, tempos)', r'802\.11|beacon|rssi|rss |rss$|arp|rtt|probe|trama|ping|wi-fi|csa|dfs'),
             ('Camada física rádio (SDR, IQ, CSI, UWB)', r'sdr|i/q|iq|csi|cir|uwb|rf|lf|ofdm|forma de onda|impressão rádio|ranging|sinal rádio|espetro|ble|nfc'),
             ('Sinais físicos (barramento, energia, sensores)', r'tensão|barramento|rs485|consumo elétrico|vibra|acelerómetro|sensores|em |emanações|movimento')]
    for k, p in rules:
        if re.search(p, t): return k
    return 'outra'
def env(r):
    e = r['ambiente_avaliacao']
    return 'real' if 'real' in e else e
if __name__ == '__main__':
    from collections import Counter
    inc = [r for r in csv.DictReader(open('../extracao.csv')) if r['decisao_c3'] == 'incluir']
    print(Counter(fam(r) for r in inc)); print(Counter(tel(r) for r in inc))
    for r in inc:
        print(r['id'], fam(r), '|', tel(r), '|', r['classe'][:30], '|', r['telemetria'][:60])
