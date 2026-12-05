# Threat model

A STRIDE model of PHLIPPED itself (Shostack, 2014), covering the repo, the build, the website, the assessment CLI and the detection rules. It doesn't model the attacks PHLIPPED catalogues; the catalogue covers those. The question here is how someone could misuse or damage the framework, and what stops them.

## What we're protecting

- **Integrity of the content.** The techniques, mappings and detections. Defenders act on them, so a quietly wrong rule is worse than none.
- **Integrity of an assessment.** The PSPS score and the gap list an organisation acts on.
- **Confidentiality of an assessment.** The answers describe exactly where an organisation is weak.
- **Availability of the SIEM** that loads the rules.
- **The site's reputation.** It's public and sits on its own domain.

## Data flow and trust boundaries

```
contributor --(PR)--> GitHub repo --(push)--> CI (GitHub Actions) ......... checks only
                         |
                         +--(push to main)--> Cloudflare Pages build --> phlipped.n0t.space --> visitor's browser
                         |
                         +--(clone)--> assessor's machine: phlipped.json + answers.yml --> phlipped-assess --> assessment.json, report.html
                         |
                         +--(copy rules)--> defender's Wazuh manager <-- events from the defender's estate
```

There are four trust boundaries:

- **TB1:** an outside contributor into the repo.
- **TB2:** the repo into the hosting pipeline.
- **TB3:** files on the assessor's machine into the CLI.
- **TB4:** PHLIPPED rules into somebody else's SIEM.

## STRIDE

| # | Category | Threat (abuse case) | Boundary | Mitigation | Status |
|---|---|---|---|---|---|
| T1 | Tampering | A malicious PR widens a detection's allow-list, for example by adding an attacker's OUI or VLAN to the PHL-D-011 exception, so the rule goes blind to them. | TB1 | All changes go through review. `lab/validate.py` fails when a positive sample stops alerting. Allow-lists live in separate level-0 rules that are easy to read in a diff. | in place |
| T2 | Tampering | Someone edits a mapping so a technique appears covered by a control that doesn't cover it, which gives false assurance. | TB1 | Mappings are separate relation files with a schema. Unknown frameworks and ids are rejected. Changes show up as one-line diffs. | partial: semantic correctness still needs a reviewer |
| T3 | Spoofing | A compromised hosting integration or DNS deploys look-alike content on the domain. | TB2 | Deploys come only from `main` through the Cloudflare integration, and the domain lives in the maintainer's Cloudflare account. Branch protection on `main` and two-factor login on both accounts are the controls to keep on. | partial: depends on account settings outside the repo |
| T4 | Elevation of privilege | A PR workflow gets a write token and changes the repo or releases. | TB1 | The CI workflow declares `permissions: contents: read`, and fork PRs run with read-only tokens. | in place (added in this change) |
| T5 | Tampering | A tampered `assessment.json` claims a score of 100 and the report repeats it. | TB3 | The report recomputes the score from the answers and never trusts the stored value. | fixed in this change |
| T6 | Tampering | `PSPS-001: "no"` (quoted text) is truthy, so it counts as a yes and inflates the score. | TB3 | Answers must be real booleans, and anything else is refused with a message. | fixed in this change |
| T7 | Elevation of privilege | A YAML answers file with `!!python/object` tags runs code. | TB3 | Only `yaml.safe_load` and SafeLoader subclasses are used, and a test feeds the CLI such a file. | in place, tested |
| T8 | Information disclosure | Script injection in the HTML report through `--base-url` or catalogue text. | TB3 | The Jinja environment autoescapes, and a test checks that `<script>` is escaped. | fixed in this change |
| T9 | Information disclosure | `assessment.json` and `report.html` list an organisation's weaknesses in plain files. | TB3 | The CLI is local-only, has no network calls and sends no telemetry. The docs say to treat outputs as confidential. | accepted, documented |
| T10 | Denial of service | A catastrophic-backtracking regex in a rule stalls the defender's analysisd. | TB4 | Rule patterns are anchored and use bounded alternations, and the validation run against a real manager would hang on a pathological pattern. | partial: no fuzzing of patterns yet |
| T11 | Denial of service | A detection fires constantly in production, and alert fatigue hides real alerts. | TB4 | Benign samples in `lab/samples/` must stay silent, and each detection lists known false positives. | partial: lab samples are synthetic, not production traffic |
| T12 | Repudiation | Nobody can tell who changed a rule or a mapping. | TB1 | Git history plus PR review, and tagged releases. | partial: commits and tags are not signed yet |
| T13 | Information disclosure | Clickjacking or third-party script injection on the public site. | TB2 | `_headers` sets CSP, `X-Frame-Options: DENY`, a permissions policy and COOP/CORP. | fixed in this change |

## Attack surface

The site is static. It has no server code, no forms and no accounts, so its surface is the response headers and the third-party font host. The CLI reads two local files and writes two. It opens no sockets. The build reads only files in the repo. The rules run inside someone else's SIEM, which is why T1, T10 and T11 matter most.

## Residual risk and next steps

- **Signing (T12):** sign release tags.
- **Action pinning:** pin GitHub Actions to commit SHAs instead of tags.
- **Regex review (T10):** add a pattern time budget to `validate.py`.
- **Field test (T11):** run each rule against a week of real, consented traffic before calling it production-ready.
