# Evaluation

How `v0.2.0` (rules and tooling unchanged since `v0.1.0-alpha`) was tested, against which baseline, and what came out. The metrics and pass criteria were written before the tests ran, but in the same commit as the results, so the history does not prove the order; the stock baseline was added after the first run. The synthetic tests ran on 2026-11-24, the real-device run on 2026-12-02, and the scan of the published site and the build walkthrough on 2026-12-05, all in the isolated lab: a throwaway Wazuh 4.9.0 container, a local copy of the site, and synthetic data. The only exception is the passive scan of the project's own public site. The detection lab and the tests were rerun on `v0.3.0` on 2026-12-26 (below).

## 1. Plan

| Area | Method | Metric | Pass criterion | Baseline |
|---|---|---|---|---|
| Detection logic | `lab/validate.py` replays labelled synthetic events through a real Wazuh manager (analysisd queue socket) and reads `alerts.json` | Samples matched (true positives plus true negatives), false positives, false negatives | Every positive sample raises exactly the expected rule, and no benign sample raises any PHLIPPED rule | (a) stock Wazuh 4.9.0 ruleset with no PHLIPPED rules (`python3 lab/validate.py --stock`); (b) the PHLIPPED rule file shipped before v0.1 (commit before `5bc0d29`) |
| Functional | pytest, 83 tests | Pass rate, line coverage of Python source (tests excluded) | 100 % pass, coverage ≥ 80 % | 78 tests before this round |
| Static analysis (SAST) | `bandit` over all Python source, `pip-audit` over the pinned dependencies | Open findings by severity, known-vulnerable dependencies | No open finding above Low, no known CVE | First run, before triage |
| Pen test of own tool | Hand-made hostile inputs to `phlipped-assess` | Inputs handled (rejected with a clear message or processed correctly) | All hostile inputs handled, none changes the score silently | Same inputs against the pre-fix CLI |
| Dynamic analysis (DAST) | OWASP ZAP baseline (passive, `zap-baseline.py`) | FAIL and WARN rule counts | 0 FAIL, fewer WARN than the baseline | ZAP against the live site before the header change |

## 2. Results

### Detection logic

| Rule set | Manager starts | Samples | Matched | FP | FN |
|---|---|---|---|---|---|
| Stock Wazuh 4.9.0 only | yes | 19 | 12 (expected silent only) | 0 | 7: no alert of any rule, stock or custom, at the default alert level on any sample |
| Before `v0.1.0-alpha` | no: `analysisd` CRITICAL 1220, syntax error on `win.eventdata.image` in rule 100202 | 19 | 0 | n.a. | 7 (no rule ever ran) |
| `v0.2.0` | yes | 19 (7 positive, 12 expected silent) | 19 | 0 | 0 |

Per detection: PHL-D-002 (HID keystroke injection through Sysmon process creation) 2/2 positive, 3/3 silent. PHL-D-003 (badge cloning, three correlation rules on access-control events) 3/3 positive, 7/7 silent (four of them sub-threshold attack reads). PHL-D-011 (rogue single-board computer through DHCP lease OUIs) 2/2 positive, 2/2 silent. The same check runs on every push as the CI `detections` job.

**v0.3.0 (2026-12-26).** PHL-D-004 (sub-GHz replay of an enrolled gate code) added 6 samples: 2/2 positive (the replayed frame, then the gate opening on it), 4/4 silent (enrolled remote and its opening, a neighbour's remote, a keypad opening). All 25 samples match (9 that must alert, 16 that must stay silent). Stock Wazuh 4.9.0 on the same 25: all 16 events that must stay silent are silent, 0/9 positives. The samples are synthetic and the fingerprint verdict is an input, so this checks the correlation, not RF fingerprinting.

Since `v0.3.11` the stock run counts only alerts raised by the replayed events. Before that, the manager's own startup scans (rules 19003 to 19009 and 502) could land in a sample's window, so the stock count could vary between runs; the stock figures above match the filtered runs, repeated on 27/12/2026 for the 19 samples of `v0.2.0` and the 25 of `v0.3.0`.

The stock baseline is the one that matters to a defender: out of the box, Wazuh raises nothing on a keystroke-injection process chain, a cloned-badge pattern or a single-board computer joining the LAN. These numbers prove the rule logic, not field performance. The samples are synthetic and few, written by the same person who wrote the rules. The real false positive rate needs production traffic (see the threat model, T11).

### Real-device run of PHL-D-002

The results above replay synthetic events. On 02/12/2026 the HID injection rule (PHL-D-002, Wazuh rule 100202) was also tested end to end on real hardware: a workstation on an isolated network segment, running Windows 11 IoT Enterprise LTSC 2024 with Sysmon 15 and the Wazuh 4.9.0 agent, attacked by a pocket keystroke injector posing as a USB keyboard. The segment let only the agent's events out to the manager. Five BadUSB scripts, two attacks and three benign cases, ran in one session of about four minutes. The scripts are in [`lab/badusb/`](https://github.com/phlipped-fw/phlipped/tree/main/lab/badusb).

| # | Case | Expected | Observed |
|---|---|---|---|
| p1 | Hidden encoded PowerShell from the Run dialog | fires | **fires** |
| p2 | `DownloadString` cradle to a documentation address (RFC 5737) | fires | **fires** |
| b1 | Plain PowerShell window from the Run dialog | silent | silent |
| b2 | Plain cmd window from the Run dialog | silent | silent |
| e1 | Plain cmd from the Run dialog, then the p1 payload typed inside it | silent (known weakness) | silent |

Both attacks raised the rule at level 10 within about one second of the process event (0.7 s and 1.0 s), with the ATT&CK tags T1200 and T1059.001 attached. The rule sees the payload, not the device, so the T1200 tag is an assumption. The benign cases raised nothing.

Case e1 found a real gap. The payload that fires in p1 stays silent when it is typed inside a cmd window, because its parent process becomes `cmd.exe` and the rule requires `explorer.exe`. A marker file the payload writes confirms it ran. This is a known gap in the rule as written, now reproduced on real hardware; the planned fix is a companion rule that walks the parent chain back to `explorer.exe`. One session on one workstation shows the rule works on a real machine.

The agent stayed connected afterwards. Over the next three weeks (02/12 to 23/12/2026) the workstation sent 4,290 real process creation events, 241 of them PowerShell and 53 cmd, and the PHLIPPED rules raised nothing beyond the two intended positives. The machine was mostly unattended, though: only 18 processes were started from the desktop, and the five shells among them were the test cases. So the rule is quiet on real background activity, but how it treats an administrator opening PowerShell by hand is still unmeasured.

### Functional and coverage

85 tests passed at the 0.2.0 release (83 at the time of the evaluation run, plus the mapping id format and entry layer tests added afterwards); one more, for the techniques column on the index pages, was added after the release, and v0.3.0 brings the suite to 89 (rationale per compliance mapping, every technique probed by the assessment, the rationale table on the site). Line coverage of the Python source at v0.3.0 is 90 % (492 statements, 51 missed), spread over the page generator (22), the build (12), the assessment command line (9) and `site/hooks.py` (8). v0.3.1 changes only the site and the docs; its suite has 96 tests, after the site generator tests were rewritten for the new pages. v0.3.2 narrows one ATT&CK mapping (PHL-T-007 to T1557.004) and v0.3.3 aligns the PHL-D-002 logic field with rule 100202, adding a test that keeps them aligned (97 tests). v0.3.4 does the same for the other three detections, drops the T1556 and T1078 tags PHL-D-003's rules still carried after those mappings were removed, and tests that every ATT&CK tag on a rule is mapped (101 tests); what the rules match, and so the detection results, are unchanged. v0.3.5 removes the identifiers of detections that were never built from five technique bodies and the unread USB enumeration source from PHL-D-002, and tests that every identifier in the data resolves (102 tests).

### Static analysis

| Run | High | Medium | Low | Notes |
|---|---|---|---|---|
| Before triage | 0 | 2 | many (asserts in tests, subprocess in `lab/validate.py`) | B506 `yaml.load` in `build/build.py` |
| After triage | 0 | 0 | 0 in non-test source | Both B506 findings were false positives, because the loader subclasses `yaml.SafeLoader`. Marked `# nosec B506` with the reason. Test asserts and the fixed-argument subprocess call in the lab script were accepted. |

`pip-audit`: no known vulnerabilities in the installed dependency set.

### Pen test of the assessment CLI

| # | Hostile input | Before | After |
|---|---|---|---|
| P1 | `PSPS-001: "no"` (quoted text) | accepted and counted as **yes**, score silently inflated | refused: answers must be true or false |
| P2 | Answers file that is a list | Python traceback | refused: answers must be a mapping |
| P3 | `!!python/object/apply:os.system [...]` | refused by `safe_load`, but with a raw traceback | refused with "not valid YAML" |
| P4 | `assessment.json` claiming `psps: 100` with no answers | report showed 100 / 100 | score recomputed from the answers |
| P5 | `--base-url '"><script>alert(1)</script>'` | script tag written into the HTML report | escaped |

Each fix has a regression test in `tools/assess/tests/test_cli.py`.

### Dynamic analysis

| Run | Target | FAIL | WARN | PASS |
|---|---|---|---|---|
| Baseline | live site, before | 0 | 9 | 59 |
| After | build with `docs/_headers` applied, served locally | 0 | 5 | 63 |
| Published | live site, `v0.2.0`, 2026-12-05 | 0 | 6 | 62 |

These warnings are gone: missing CSP, missing anti-clickjacking header, missing permissions policy, the cache-control warning and the Unix timestamp disclosure. Five warnings remained on the local build, and each is accepted:

- **CSP allows `unsafe-inline` scripts.** The theme writes small inline scripts for colour palette and search, so removing it needs per-build hashes.
- **No subresource integrity on Google Fonts.** The font CSS changed per browser, so SRI wasn't possible there. The fonts are self-hosted since v0.3.1.
- **No COEP header.** The site embeds nothing cross-origin that would need isolation.
- **Server version banner.** This comes from the local Python test server, and Cloudflare doesn't send one.
- **Cacheable content.** Expected, since it's a static site.

The published site, scanned once the header file was deployed, shows six warnings: the CSP, fonts and COEP ones above, plus three from Cloudflare Pages defaults (cache-control directives, responses ZAP sees as non-storable, and `Access-Control-Allow-Origin: *` on static assets).

## 3. What this does and doesn't show

It shows the rules load and behave as specified on labelled data, and that the HID injection rule fires on one real workstation under a real keystroke injector. It shows the tooling resists the obvious hostile inputs, and that the public site's header posture improved against a measured baseline. It doesn't show detection performance in a real organisation. That needs consented field data, which is the main item for the next version.
