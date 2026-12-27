"""Replay lab/samples/*.jsonl through a real Wazuh manager and check each event raises the expected rule.

Each sample line is {"expect": "<rule id>" | null, "event": {...}}. null means no PHLIPPED rule
(id 1002xx) may alert. Events go into analysisd's own queue socket, the path agent events take,
then alerts.json is read back. Windows events use the agent wire format (event XML wrapped in
JSON) because wazuh-logtest cannot exercise the EventChannel decoder. Correlation state is
shared across all samples, so scenarios use distinct card UIDs. Needs Docker or Podman; starts and removes
a throwaway manager container.

    python lab/validate.py           # phlipped rules
    python lab/validate.py --stock   # baseline: stock wazuh ruleset only, reports any alert
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

IMAGE = "docker.io/wazuh/wazuh-manager:4.9.0"  # fully qualified, podman refuses short names without a tty
NAME = "phlipped-validate"
LAB = Path(__file__).resolve().parent
RULES = LAB.parent / "rules" / "wazuh"
PY = "/var/ossec/framework/python/bin/python3"
DOCKER = shutil.which("docker") or shutil.which("podman") or "docker"

# runs inside the container: one json event per stdin line, prints the rule ids that event raised
CLIENT = r"""
import json, socket, sys, time
ALERTS = "/var/ossec/logs/alerts/alerts.json"
s = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
s.connect("/var/ossec/queue/sockets/queue")
seen = sum(1 for _ in open(ALERTS))
for line in sys.stdin:
    ev = json.loads(line)
    # 'f' is the eventchannel queue, '1' the plain logfile queue
    head = "f:EventChannel:" if "Event" in ev else "1:phlipped-lab:"
    s.send((head + json.dumps(ev)).encode())
    time.sleep(float(sys.argv[1]))
    lines = [l for l in open(ALERTS).readlines() if l.endswith("\n")]  # skip a half-written line
    # keep alerts raised by our injected events only; the manager's own startup scans (sca, monitord) land mid-replay
    alerts = [json.loads(l) for l in lines[seen:]]
    print(json.dumps([a["rule"]["id"] for a in alerts if a.get("location") in ("EventChannel", "phlipped-lab")]), flush=True)
    seen = len(lines)
"""


def sh(*args, **kw):
    return subprocess.run(args, capture_output=True, text=True, **kw)


STOCK = "--stock" in sys.argv


def start():
    sh(DOCKER, "rm", "-f", NAME)
    mount = [] if STOCK else ["-v", f"{RULES}:/wazuh-config-mount/etc/rules:ro,z"]  # z: selinux hosts (fedora) block the mount otherwise, no-op elsewhere
    r = sh(DOCKER, "run", "-d", "--name", NAME, *mount, IMAGE)
    if r.returncode:
        sys.exit(f"docker run failed: {r.stderr.strip()}")
    for _ in range(90):
        if sh(DOCKER, "exec", NAME, "test", "-S", "/var/ossec/queue/sockets/queue").returncode == 0 \
                and sh(DOCKER, "exec", NAME, "test", "-f", "/var/ossec/logs/alerts/alerts.json").returncode == 0:
            break
        time.sleep(2)
    else:
        sys.exit("wazuh manager did not start")
    time.sleep(10)  # analysisd opens the queue before it has finished loading rules
    log = sh(DOCKER, "exec", NAME, "cat", "/var/ossec/logs/ossec.log").stdout
    # only rule problems count: CI runners also log a harmless fd-limit ERROR
    bad = [l for l in log.splitlines() if "analysisd" in l
           and ("CRITICAL" in l or (("ERROR" in l or "WARNING" in l) and "rule" in l.lower()))]
    if bad:
        sys.exit("rules did not load cleanly:\n" + "\n".join(bad))


def alerted(lines, wait=1.0):
    """Rule ids each input line alerted on, in order."""
    r = sh(DOCKER, "exec", "-i", NAME, PY, "-c", CLIENT, str(wait), input="\n".join(lines) + "\n")
    res = [json.loads(l) for l in r.stdout.splitlines() if l.strip()]
    if r.returncode or len(res) != len(lines):
        sys.exit(f"queue client failed:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    return res


def main():
    start()
    failed = 0
    try:
        for f in sorted((LAB / "samples").glob("*.jsonl")):
            rows = [json.loads(l) for l in f.read_text().splitlines() if l.strip()]
            for n, (row, ids) in enumerate(zip(rows, alerted([json.dumps(r["event"]) for r in rows])), 1):
                # stock baseline counts any alert as a detection, phlipped runs only count our 1002xx rules
                want, ours = row["expect"], (ids if STOCK else [i for i in ids if i.startswith("1002")])
                ok = (bool(ours) if STOCK else ours == [want]) if want else not ours
                failed += not ok
                print(f"{'ok  ' if ok else 'FAIL'} {f.name}:{n} expect {want or 'no phlipped alert'}, got {ours or None}")
    finally:
        sh(DOCKER, "rm", "-f", NAME)
    print(f"\n{failed} failed" if failed else "\nall samples matched")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
