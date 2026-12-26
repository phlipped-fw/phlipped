# tries open-access copies for snowball passes: openalex oa locations, then ieee stamp for oa ieee docs
import csv, json, re, time, urllib.request, urllib.parse, http.cookiejar, os, subprocess
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) slr-fetch/0.1'}
cj = http.cookiejar.CookieJar(); op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
def fetch(url, ref=None):
    # curl with a hard deadline, urllib can hang on slow trickling servers
    cmd = ['curl', '-sL', '--max-time', '40', '-A', UA['User-Agent'], '-H', 'Accept: application/pdf,*/*', '-b', '/tmp/sbcj', '-c', '/tmp/sbcj']
    if ref: cmd += ['-e', ref]
    try: return subprocess.run(cmd + [url], capture_output=True, timeout=50).stdout
    except Exception: return b''
ids = {r['id']: r for r in csv.DictReader(open('snowball_identificados.csv'))}
dec = [x for n in (1, 2) for x in csv.DictReader(open(f'sb_decisoes_{n}.csv')) if x['decisao'].startswith('passa')]
log = []
for x in dec:
    sid = x['id']; out = f'textos_sb/{sid}.pdf'
    if os.path.exists(out): log.append((sid, 'ja')); continue
    w = json.load(op.open(urllib.request.Request(f"https://api.openalex.org/works/{ids[sid]['openalex']}?select=locations,doi", headers=UA), timeout=30))
    urls = [l.get('pdf_url') for l in w.get('locations', []) if l.get('pdf_url')]
    doi = (w.get('doi') or '').replace('https://doi.org/', '')
    m = re.match(r'10\.1109/.*', doi)
    got = ''
    for u in urls:
        b = fetch(u)
        if b[:4] == b'%PDF': open(out, 'wb').write(b); got = u; break
    if not got and m:
        # ieee: resolve arnumber, try oa stamp
        try:
            final = subprocess.run(['curl', '-sIL', '--max-time', '30', '-A', UA['User-Agent'], '-o', '/dev/null', '-w', '%{url_effective}', 'https://doi.org/' + doi], capture_output=True, text=True, timeout=40).stdout
            an = re.search(r'document/(\d+)', final).group(1)
            b = fetch(f'https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&arnumber={an}', ref=final)
            if b[:4] == b'%PDF': open(out, 'wb').write(b); got = 'ieee-oa'
        except Exception: pass
    log.append((sid, got or 'falta'))
    time.sleep(0.3)
with open('fetch_log.csv', 'w', newline='') as f: csv.writer(f).writerows([('id', 'fonte')] + log)
print(sum(1 for _, g in log if g != 'falta'), 'of', len(log))
