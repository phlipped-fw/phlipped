# PHLIPPED

![ci](https://github.com/phlipped-fw/phlipped/actions/workflows/ci.yml/badge.svg)

A defensive framework for physical electronic attacks: badge cloning, keystroke
injection, drop devices and rogue radios. PHLIPPED catalogues the threats, scores how
exposed an organisation is, and maps each threat to a detection, a mitigation, and
the compliance frameworks that require it.

The framework is one validated dataset. Per-object source files under `data/` are
compiled by a Python build into a single `phlipped.json`; the site and the
assessment tool are consumers of that artifact.

Live site: **https://phlipped.n0t.space**

## Layout

```
data/        source of truth, one file per object:
               techniques/ tactics/ data_sources/ detections/ mitigations/ mappings/ assessment/
schema/      a JSON Schema per object type
build/       the build: validate + resolve cross-references + emit phlipped.json
tools/assess/  phlipped-assess: CLI that scores posture (PSPS) off the built artifact
docs/        the data model, design decisions, build guide, and narrative pages
rules/       Wazuh rules for the detections
lab/         Wazuh lab + validate.py, which checks every rule against sample events
site/        MkDocs config, page generator and site tests (phlipped.n0t.space)
slr/         the systematic literature review: protocol, screening records, extraction
```

See [docs/data-model.md](docs/data-model.md) for the object graph and
[docs/building.md](docs/building.md) to get started.

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt

python -m build.build                 # validate the graph + build phlipped.json
pytest build/tests tools/assess site/tests -q    # build, tool and site tests
```

Run an assessment:

```bash
phlipped-assess run --data phlipped.json --out assessment.json
phlipped-assess report --in assessment.json --out report.html
```

## Status

Version 0.3.11. Ten techniques, a provisional tactic axis, eight data sources, four
detections, eighteen mitigations, ten assessment items and 97 mappings (ATT&CK and
D3FEND per technique; NIST CSF 2.0, ISO/IEC 27001 and NIS2 per mitigation), all
validated by the build and covered by tests. The tactic axis stays provisional: the
systematic literature review found no defensive taxonomy to replace it. The
documentation site is built with Material for MkDocs from `phlipped.json` and
deploys through Cloudflare Pages (see `DEPLOY.md`). The four detections have Wazuh
rules that `lab/validate.py` checks against synthetic attack and benign events in a
real Wazuh manager, in CI. Detection coverage for the other six techniques and
tuning on production telemetry are future work.

## License

MIT. See [LICENSE](LICENSE).
