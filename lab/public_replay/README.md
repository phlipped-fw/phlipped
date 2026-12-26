# Replay on public data

PHL-D-002 replayed over events the author did not write: the Sysmon process creation events (event 1) of the OTRF APT29 evaluation dataset, day 1 and day 2 ([Security Datasets](https://github.com/OTRF/Security-Datasets), `datasets/compound/apt29/`). The data is not copied here; download it from the source.

```bash
mkdir -p /tmp/apt29 && cd /tmp/apt29
curl -LO https://raw.githubusercontent.com/OTRF/Security-Datasets/master/datasets/compound/apt29/day1/apt29_evals_day1_manual.zip
curl -LO https://raw.githubusercontent.com/OTRF/Security-Datasets/master/datasets/compound/apt29/day2/apt29_evals_day2_manual.zip
unzip -q apt29_evals_day1_manual.zip -d d1 && unzip -q apt29_evals_day2_manual.zip -d d2
cd - && python3 lab/public_replay/build.py /tmp/apt29 /tmp/apt29/apt29_eid1.jsonl
python3 lab/public_replay/run.py /tmp/apt29/apt29_eid1.jsonl
```

Run on 26/12/2026 with the `v0.2.0` rules on `wazuh/wazuh-manager:4.9.0` (`result_2026-12-26.json`):

| Events | PHLIPPED alerts | On what |
|---|---|---|
| 1,028 (4 hosts, 38 shells, 2 started from explorer) | 1 (rule 100202) | Day 2 record 772422, an emulated attack step: PowerShell started from explorer, running a payload read from an alternate data stream with `IEX` |

No alert on the other 1,027 events. The dataset has few cases the rule looks at, so this is outside data, not a false positive rate.
