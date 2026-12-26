# Requirements

What PHLIPPED has to do and how each requirement is checked. Each acceptance criterion points to a test, a CI job or a manual check that anyone can rerun from a clone.

The requirements come from two places: the gaps found in the literature review (detection content that is validated, mappings to compliance frameworks, telemetry beyond the SIEM) and the way the framework gets used (a defender reading the site, an assessor running the CLI, a contributor adding a technique).

Note added 26/12/2026: FR1 to FR4 and FR7 already existed in the exploratory alpha (decisions D1, D5, D6, D7 and the rule rewrite of 17/11); the review confirmed them and supplied the compliance content of FR3.

## Functional

| ID | Requirement | Acceptance criterion | Checked by |
|---|---|---|---|
| FR1 | The catalogue describes each attack as a technique with tactics, prerequisites, observables and data sources. | Every technique validates against `schema/technique.schema.json`, and every referenced tactic and data source exists. | `python -m build.build` (CI `test` job), `build/tests/test_resolve.py` |
| FR2 | Every cross-reference between objects resolves. | A detection or mitigation pointing at a missing technique fails the build with a message naming the file. | `build/tests/test_resolve.py` |
| FR3 | Techniques and mitigations map to external frameworks (ATT&CK, D3FEND, NIST CSF 2.0, ISO/IEC 27001, NIS2, CIS). | Mappings are separate relation objects with a framework and an external id, and an unknown framework is rejected. CIS is accepted but has no mappings yet. | `build/tests/test_mappings.py` |
| FR4 | Detections ship as working rules, not prose. | Each detection with a Wazuh rule fires on its positive samples and stays silent on its benign samples, in a real Wazuh manager. | `lab/validate.py` (CI `detections` job) |
| FR5 | An assessor can score an organisation's posture (PSPS) from yes/no answers. | The score is the weighted share of "yes" items, 0 to 100, and gaps come back ordered by weight. | `tools/assess/tests/test_scoring.py` |
| FR6 | The assessment produces a report a manager can read. | `phlipped-assess report` writes a one-page HTML report with the score, the gaps and links to the techniques. | `tools/assess/tests/test_report.py`, `test_cli.py` |
| FR7 | The website renders every object from the data, so the site never disagrees with the data. | The site builds with `--strict` and has one page per technique, detection and mitigation. | `site/tests/test_gen_pages.py`, CI `mkdocs build --strict` |

## Non-functional

| ID | Requirement | Acceptance criterion | Checked by |
|---|---|---|---|
| NFR1 | Reproducible: a stranger can build and run everything from the repo. | `docs/building.md` and `lab/README.md` are enough to build the data, the site and the lab on a clean machine with Python 3.12 and Docker. | Manual walkthrough, CI runs from a clean checkout |
| NFR2 | Tested. | Automated tests cover at least 80 % of the Python source lines (tests excluded). | `pytest --cov`, reported in `docs/evaluation.md` |
| NFR3 | Secure by default, in the sense of hostile input not breaking it. | YAML is only loaded with SafeLoader. Answers that are not true or false are refused. The HTML report escapes its input. No static-analysis findings above Low remain open. | `bandit`, `tools/assess/tests/test_cli.py` |
| NFR4 | Safe to publish. | The site sends a content security policy, refuses framing and turns off browser features it does not use, and a passive ZAP baseline scan reports no failures. | `docs/_headers`, ZAP baseline (see `docs/evaluation.md`) |
| NFR5 | No real data. | Lab samples and assessment examples are synthetic. No personal data, real card UIDs or real MAC addresses of people. | Review of `lab/samples/`, `data/` |
| NFR6 | Versioned and citable. | Stable `PHL-*` identifiers are never reused, releases are tagged, and changes are recorded in `CHANGELOG.md`. | `docs/data-model.md`, git tags |
| NFR7 | Openly licensed. | MIT for code and data, stated at the repo root and in each tool. | `LICENSE` files |

## Out of scope

The framework does not collect telemetry and does not send alerts. That is the SIEM's job. The Wazuh rules are reference content for one SIEM, not a product. Sigma ports are planned work. The framework also does not test real sites: anything outside the lab needs written authorisation from whoever owns the system.
