# Assessment

The assessment turns the catalogue into a number and a to-do list. It is an auditable checklist whose yes or no answers produce the Physical Security Posture Score (PSPS), from 0 to 100, plus the worst gaps ranked by weight.

## How the score works

Each checklist item is a posture question with a weight from 0 to 10, for example whether the badge system uses mutually authenticated cards or whether 802.1X is enforced on publicly reachable network ports. The score is the weighted sum of the answers, normalised to 0 to 100.

The weights are set by hand, and each item links to the techniques or mitigations it probes, so every unmet item in the gap report traces back to a catalogued threat. The weights are not validated. Deriving them from the severity of the probed techniques and the mapped controls is future work. See [decisions](decisions.md) D8 for the reasoning.

The checklist is short and grows with the catalogue. The [data model](data-model.md) describes the item fields.

## A worked example

The [worked thread](worked-thread.md) follows an industrial SME, a constructed case and not a real organisation: 125 kHz and MIFARE Classic badges, loading bay gates on sub-GHz remotes, shared factory-floor workstations and a flat network. Its answers, results and HTML reports are in [`lab/psps_sme/`](https://github.com/phlipped-fw/phlipped/tree/main/lab/psps_sme).

| Item | Weight | Today | After a first phase |
|---|---|---|---|
| PSPS-001 mutually authenticated badges | 9 | No | No |
| PSPS-002 USB HID blocked on locked sessions | 8 | No | Yes |
| PSPS-003 802.1X on reachable sockets | 9 | No | No |
| PSPS-004 rogue access point monitoring | 7 | No | Yes |
| PSPS-005 anti-passback (assumed on) | 6 | Yes | Yes |
| PSPS-006 CCTV checked against blind spots | 5 | No | Yes |
| PSPS-007 no MIFARE Classic accepted | 8 | No | No |
| PSPS-008 inventory-tracked cables, data blockers | 9 | No | No |
| PSPS-009 USB mass storage off on shared endpoints | 7 | No | Yes |
| PSPS-010 enterprise Wi-Fi, no shared key | 6 | No | No |
| **PSPS** | | **8.1** | **44.6** |

The first phase is policy and configuration only, and it moves the score by 36 points while a cloned badge still opens every door and a drop device on a floor socket still reaches the office. Until v0.3.0 the checklist had no item for MIFARE Classic cloning (PHL-T-003) and three other techniques, and the same phase lifted the score from 13.6 to 59.1; every technique now has at least one item, and both badge items stay open after the first phase. The gate remotes (PHL-T-004) are still reached only through CCTV, and yes or no cannot say "802.1X in the offices but not on the floor". Read the score as a coverage count, never as risk.

## Running it

The reference implementation is `phlipped-assess`, in `tools/assess` of the [repository](https://github.com/phlipped-fw/phlipped). It reads the items from the built `phlipped.json`.

```bash
python -m build.build
phlipped-assess run --data phlipped.json --out assessment.json
phlipped-assess report --in assessment.json --out report.html
```

The [building](building.md) guide covers setup, and the [hardening](hardening.md) guide says what to do about each gap.
