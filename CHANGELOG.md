# Changelog

Versions follow the framework version in `build/build.py`. Breaking schema changes bump
major, new content bumps minor, corrections bump patch.

## 0.3.12 (2026-12-27)

About page: future work is its own section, as a list, instead of a paragraph inside "Parts and status".

## 0.3.11 (2026-12-27)

`lab/validate.py` counts only alerts raised by the replayed events. The manager's own startup scans (SCA rules 19003 to 19009, monitord 502) could land mid-replay, which made `--stock` vary between runs: a silent sample could fail and a missed positive could pass. The PHLIPPED run was unaffected (it already kept only 1002xx rules). Rerun on Docker and on rootless Podman with SELinux enforcing: 25/25, and stock 16/25 with 0 of 9 positives on every run, as published; stock on the `v0.2.0` samples 12/19 with 0 of 7, as published.

## 0.3.10 (2026-12-27)

Home page: "Where to start" becomes "Are you…", and the audience headings read as questions ("A defender or SOC analyst?", "A developer or contributor?" instead of "Builder").

## 0.3.9 (2026-12-27)

`lab/validate.py` runs on Podman and on SELinux hosts such as Fedora: it falls back to `podman` when there is no `docker`, names the image in full and labels the rules mount. Samples and results unchanged. Home page: the audience headings end in a question mark.

## 0.3.8 (2026-12-27)

Site style only: square corners everywhere, one flat purple accent instead of the violet and the diagonal gradient, and a home page separated by rules and spacing instead of bordered boxes (counts in one line, no uppercase labels).

## 0.3.7 (2026-12-27)

Home page: the assessment button says "Assess your premises" instead of "Score your site", which read as the website.

## 0.3.6 (2026-12-27)

Evaluation page only: the results say "silent" or "must stay silent" instead of "benign" (four of PHL-D-003's silent events are sub-threshold attack reads), and the evaluated artefact is named `v0.2.0` as in the report.

## 0.3.5 (2026-12-27)

Text and site corrections; rules, lab samples and results are the same as 0.3.0.

- PHL-T-005 to PHL-T-009: the technique bodies named eight detections that were planned in the alpha and never built (PHL-D-005 to -010, -012, -013). They are now described as planned, without an identifier, and a new test fails if any `PHL-*` identifier in `data/` does not resolve.
- PHL-D-002 no longer lists PHL-DS-08 (USB and HID enumeration) as a data source, since no rule reads it; correlating with it stays future work.
- Detection pages say how many events must alert and how many must stay silent, instead of "attack" and "benign", with a note on PHL-D-003's sub-threshold reads.
- Evaluation page: the order of plan and results, the run dates, the real-device latency (0.7 s and 1.0 s) and the T1200 tag as an assumption, the published-site scan row, and the self-hosted fonts.
- Home, mappings, research and about pages: proposed mappings awaiting a second reviewer, the DV11 search in the review limits, an unlocked workstation for keystroke injection; the three debatable NIS2 rationales no longer point to a report section.

## 0.3.4 (2026-12-27)

Every detection's `logic` field now matches its Wazuh rules; what the rules match and the lab results are the same as 0.3.0.

- PHL-D-003, PHL-D-004 and PHL-D-011: the `logic` field restates the rules' fields, counts, time windows and correlation (PHL-D-003 had no burst alert, PHL-D-011 no lease condition or IT VLAN allow-list).
- PHL-D-003's rules (100233 to 100235) and its `logic` tags no longer carry T1556 and T1078, which were dropped from the mappings in 0.2.0 because no ATT&CK technique describes badge cloning.
- `build/tests/test_detection_logic.py` covers all four detections, and a test fails if a rule tags an ATT&CK technique that is not in `data/mappings/attack.yml`.

## 0.3.3 (2026-12-27)

PHL-D-002's `logic` field now carries the same patterns as Wazuh rule 100202; rules, lab samples and results are the same as 0.3.0.

- The logic field had drifted from the rule: it lacked `pwsh.exe`, `iwr`, `mshta` with a URL and the short `-w h` and `-e` flags. It now uses Sigma `|re` with the rule's own regular expressions.
- New test `build/tests/test_detection_logic.py` fails if the two drift again.

## 0.3.2 (2026-12-27)

One mapping correction; counts, rules, lab samples and results are the same as 0.3.0.

- PHL-T-007 (evil twin) maps to the ATT&CK sub-technique T1557.004 Evil Twin instead of its parent T1557.
- Research page and decision D9 no longer say ATT&CK covers this space only through T1200: T1557.004 and T1669 (Wi-Fi Networks) cover rogue and joined Wi-Fi.

## 0.3.1 (2026-12-27)

Presentation and documentation only; data, rules, lab samples and results are the same as 0.3.0.

- Site restructured: home page with the key numbers and where to start, grouped navigation, attacker and defender sides on each technique page, Wazuh rules and lab sample counts on each detection page, compliance controls with their rationale on each mitigation page, one row per technique in the tactic matrix, dark theme by default.
- Site serves its own fonts and no longer calls the GitHub API from the visitor's browser; the CSP drops Google Fonts and `api.github.com`.
- Assessment HTML reports link technique pages as `/techniques/PHL-T-NNN/` (the `.html` links returned 404); the worked SME reports were regenerated.
- Doc corrections: worked thread (PHL-M-001 maps to CSF PR.AA-06 and PR.AA-03, four rules), architecture (four detections), building guide and README (full test command, CI does not gate the Pages deploy), rules README (Sigma-style YAML, numeric Wazuh rule IDs).

## 0.3.0 (2026-12-26)

Changes made from the closed review. The report's evaluation ran on 0.2.0 and was rerun on this version; its results are those of 0.3.0.

- PHL-D-004, sub-GHz replay of an enrolled gate code: the SDR sensor's fingerprint verdict (after R409) plus the gate opening, as four Wazuh rules (100240 to 100243) and six lab samples. Decision D12.
- Four assessment items (PSPS-007 to PSPS-010) for the techniques no item probed: MIFARE Classic cloning, malicious cables, USB mass storage, WPA handshake capture. A test now fails if a technique has no item. Weights set by hand, like the first six (D8).
- Every NIST CSF 2.0, ISO/IEC 27001 and NIS2 mapping carries a `rationale` quoting the clause it rests on, in the schema, a test and the site (mappings page and each mitigation page). Three are marked debatable.
- Worked SME case rerun with the new items: 8.1 today, 44.6 after the first phase (was 13.6 and 59.1).

## 0.2.0 (2026-12-05)

Version on which the postgraduate project report's evaluation first ran (rerun on 0.3.0).

- Techniques carry a required `entry_layer` (0 radio or credentials, 1 physical link), in the schema, site and tests.
- Mappings with no support in the review dropped (card cloning to T1556 and D3-HBPI, T1200 on layer 0 and USB storage, D3-IO); T1110.002 added for handshake cracking and D3-IOPR for USB ports.
- PHL-M-004 moved from respond to prevent, its NIS2 mapping from Art.21(2)(b) to Art.21(2)(e).
- `lab/validate.py --stock` runs the samples against the stock Wazuh ruleset as the baseline.
- `lab/badusb/`: the five keystroke injection scripts used for the real-device run of PHL-D-002 (harmless payloads).
- `docs/worked-thread.md` rewritten for an industrial SME.
- Assessment CLI refuses answers that are not true or false, refuses non-mapping answer files, recomputes the score in `report` instead of trusting the stored value, and autoescapes the HTML report (found by a pen test of the tool, see `docs/evaluation.md`).
- Site sends security headers through `docs/_headers` (CSP, frame denial, permissions policy, COOP/CORP).
- CI token is read-only.
- New docs: `docs/requirements.md`, `docs/threat-model.md`, `docs/evaluation.md`.

## 0.1.0-alpha (2026-11-17)

First tagged alpha.

- Data layer: 10 techniques, 5 provisional tactics, 8 data sources, 3 detections,
  18 mitigations, 6 assessment items and 29 MITRE mappings, compiled by `build/` into a
  validated `phlipped.json`.
- `phlipped-assess`: PSPS posture score and HTML gap report off the built artifact.
- Site: Material for MkDocs generated from `phlipped.json`, live at phlipped.n0t.space.
- Detections: Wazuh rules for PHL-D-002 (keystroke injection), PHL-D-003 (cloned MIFARE
  badge: failed-read burst then grant, and the same UID at two sites) and PHL-D-011
  (drop-device OUI on a non-IT VLAN).
- `lab/validate.py`: replays synthetic attack and benign events through a real Wazuh
  manager and checks every rule, gated in CI.

### Fixed

- The Wazuh rules never loaded in the lab: they were mounted into `local_rules.d`, which
  Wazuh does not read, and a mount under `/var/ossec/etc` stopped the image installing its
  config. Rules now go through `/wazuh-config-mount`.
- PHL-D-002 could never fire: its rule file sorted before the stock Sysmon rules, so its
  `if_sid` parent did not exist yet. Renamed to `phlipped_rules.xml`.
- PHL-D-002 alerted on any shell started from explorer and claimed a locked-session check
  it did not make. It now also requires a payload-style command line.
- PHL-D-003 had no Wazuh rule. Added correlation rules for both patterns.
- PHL-D-011 relied on a DHCP decoder that stock Wazuh does not ship. It now reads
  JSON-normalised DHCP/NAC events, with IT VLANs allow-listed.
