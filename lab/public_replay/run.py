"""Replay the converted public events through a throwaway Wazuh manager with the PHLIPPED rules.

    python lab/public_replay/run.py apt29_eid1.jsonl > result.json

Reuses lab/validate.py (same container, same queue client). Prints which events raised a
PHLIPPED rule (1002xx) and how often every rule fired.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import validate as v  # noqa: E402

v.NAME = "phlipped-replay-public"
rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
v.start()
try:
    res = []
    for i in range(0, len(rows), 200):  # chunks keep each docker exec short
        res += v.alerted([json.dumps(r["event"]) for r in rows[i:i + 200]], wait=0.25)
    hits = [(r["src"], r["rec"], ids) for r, ids in zip(rows, res) if any(x.startswith("1002") for x in ids)]
    counts = {}
    for ids in res:
        for x in ids:
            counts[x] = counts.get(x, 0) + 1
    print(json.dumps({"events": len(rows), "phlipped_alerts": hits, "any_rule_counts": counts}, indent=1))
finally:
    v.sh("docker", "rm", "-f", v.NAME)
