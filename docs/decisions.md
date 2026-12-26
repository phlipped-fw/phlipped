# Design decisions

A record of the decisions that shaped the PHLIPPED data layer, with the reasoning
and the cost if a decision turns out wrong. These are the choices that are not
obvious from reading the code, kept here so they survive and so the systematic
review has the rationale in front of it.

Each entry is dated and states what was decided, why, and what it costs to reverse.

## D1. Data first: the framework is a validated dataset

PHLIPPED is a set of per-object source files under `data/`, compiled by a Python
build into a single validated `phlipped.json`. The website and the assessment tool
are consumers of that artifact. They never read the source files directly and never
hand-edit the JSON.

Why: a framework that other people cite and audit needs stable identifiers and a
single source of truth. Putting the content in validated data, not in prose or in a
site generator, means the taxonomy can be checked, versioned, and rebuilt without
touching any consumer.

Cost if wrong: low. The consumers are thin; repointing them at a different artifact
shape is a contained change.

## D2. Container now, content later

The object model, the identifier scheme, and the build pipeline are fixed. The
taxonomy they hold is provisional. The final tactic list, the validated technique
set, and the checked external mappings are outputs of the systematic literature
review, not of this build.

Why: the review gates the graded academic work. Locking the structure lets the
review fill in content without a restructure, and keeps the alpha honest about what
is validated and what is a starting point.

Cost if wrong: low. The schema was built to accept whatever the review concludes.

## D3. Detections carry their rule logic inline

A detection is an object in `data/detections/PHL-D-NNN.yml` with a `logic` field
holding the rule body as a block of text. There is no pointer to a separate rule
file, and the old standalone `rules/sigma/` tree was folded into the detection
objects and removed.

Why: the spec lists `logic` as a field of the detection object, and the repository
architecture has no separate rules directory. One object, one source of truth.

Cost if wrong: low and additive. If deployable Sigma or Wazuh files are wanted
later, the build can generate them from the `logic` field. The Wazuh rules under
`rules/wazuh/` and the detection lab under `lab/` were left in place untouched,
because the lab mounts them and reconciling the lab belongs to the site and
infrastructure plan, not here.

Date: 2026-10-27.

## D4. No fabricated numbers on mitigations

`cost_eur` and `effort_hours` are optional on a mitigation. Only the five
mitigations that came from the real assessment checklist carry those figures, copied
over verbatim. The thirteen mitigations derived from technique prose carry neither
field. The plan was for the systematic review to fill them with sourced values; it
found none (no included study reports the cost of a countermeasure in operation, see
the table below), so they stay empty (note added 26/12/2026).

Why: a framework headed for academic review must not ship invented cost and effort
estimates. An absent field is honest; a made-up figure with a comment is not.

Cost if wrong: trivial to reverse. The fields are optional, so adding real values
later is a data edit with no schema change.

Date: 2026-10-27.

## D5. Mappings are first-class relations, not fields on a technique

The MITRE ATT&CK and D3FEND references that used to sit inline in each technique
(`mitre_attack`, `mitre_d3fend`) were extracted into relation files under
`data/mappings/` and removed from the techniques and from the technique schema. A
relation is `{subject_id, framework, external_id}`. The build resolves every subject
to a real technique or mitigation and emits a subject-by-framework matrix.

Why: the compliance translation layer is one of the framework's two novelty claims.
Modelling it as data, with a single source of truth and a generated matrix, makes it
an artifact an auditor can consume rather than prose a reader has to trust. The
`framework` field already allows `nist-csf`, `iso27001`, `nis2`, and `cis`, which the
review will populate. (Done after the review for all but CIS; see below.)

Cost if wrong: low. The relations are separate files; changing their shape does not
touch the techniques.

Date: 2026-10-27.

## D6. The built JSON is a gitignored artifact

`phlipped.json` and the per-type files in `dist/` are build outputs, not committed
source. The build and CI regenerate them, and nothing hand-edits them.

Why: committing a derived artifact invites drift between it and the source. The build
is cheap and deterministic, so the artifact is produced on demand.

Cost if wrong: low. If a consumer needs a committed artifact, one line of
`.gitignore` reverses it.

## D7. Schemas reject unknown fields

Every object schema sets `additionalProperties: false`. A typo in a field name, or a
stray field, fails the build with a clear message rather than being silently ignored.

Why: silent acceptance of unknown fields is how data rots. For a dataset that is the
whole point of the project, strictness is worth the small cost of having to declare
every field.

Cost if wrong: low. Relaxing it is per-schema and reversible.

## D8. The assessment tool lives under tools/ and reads the built artifact

The `phlipped-assess` CLI moved from a top-level `assess/` to `tools/assess/`, to
match the repository architecture. It reads assessment items from the built
`phlipped.json` (via a `--data` option) instead of a bundled checklist.

The PSPS score itself is a weighted sum of the items' yes/no answers, normalised
to 0 to 100. It is not derived from graph properties. What ties each item to the
graph is its `probes` field: the build resolves every probe to a real technique
or mitigation id, and the gap report links each unmet item to the catalogued
threat it concerns. So the graph gives the score traceability (gap to threat),
not its value. Deriving the value from the graph (for example weighting an item
by the severity of the techniques it probes) is a deliberate later option, held
back because inventing such a metric before the systematic review validates the
inputs would be the same fabrication D4 forbids.

Why: the tool is a consumer of the data like any other, so it belongs beside the data
it consumes and reads the same validated artifact. Cost and effort figures that used
to live on checklist items now live on mitigations, which is their correct home, so
the tool no longer shows per-item cost.

Cost if wrong: low. The move preserved history, and the `--data` option keeps the
artifact path configurable.

Date: 2026-10-27.

## D9. A provisional tactic axis, built to be revised

The matrix needs a second axis. Until the review validates one from the literature,
the framework scaffolds a five-phase kill chain of a close-access intrusion:
Approach, Capture, Inject, Implant, Pivot or Exfil (`PHL-TA-01` to `PHL-TA-05`),
each marked `status: draft`. The identifiers and the object model do not change when
the review renames, splits, merges, or reorders them, and the tactic schema carries a
`deprecated` block so a retired tactic keeps its id rather than being deleted.

Why: a matrix needs columns to exist before techniques can be placed in it. Marking
the axis `draft` says plainly that the review refines it rather than inventing it
from nothing.

Cost if wrong: contained. The axis is five files and a set of `tactics:` fields on
the techniques; the review can revise both without a code change.

Date: 2026-10-27.

## D10. Severity is a provisional 0 to 10 judgment, not a validated metric

Every technique carries a `severity` number bounded 0 to 10. The current values
are the author's own impact-and-ease judgment, not a figure from a standardised
scale (CVSS or similar) or a cited source. The scale and its meaning are recorded
in `docs/data-model.md`; the values are provisional and the systematic review
either grounds them in a defined rubric or replaces them.

Why: a matrix and a gap report need a comparable magnitude per technique, so the
field has to exist now. But D4 forbids shipping an invented number as if it were
sourced, so the honest position is to keep the field, bound it, and say plainly
that the current values are provisional judgment rather than dress them up as a
measured metric.

Cost if wrong: trivial. Re-scoring is a data edit with no schema change; adopting
a formal scale later is a documentation change plus a re-score, not a restructure.

Date: 2026-10-27.

## D11. Every technique records its entry layer

**Date:** 2026-11-24. **Status:** accepted.

The systematic review sorted the literature by where an attack enters the organisation. At layer 0 it enters through radio and physical credentials: badge cloning, relay, sub-GHz replay, keyless entry. At layer 1 it enters through a physical link: USB and HID, malicious cables, network implants, access points planted on site. Detection sources change completely between the two. Layer 0 shows up in access-control and radio telemetry, layer 1 in host, DHCP and NAC telemetry. So `entry_layer` (0 or 1) is now a required technique field, and the site shows it.

**Alternative considered:** deriving the layer from `category`. Rejected, because a category like `rogue-ap` can be passive radio capture (layer 0) or a device planted on the LAN (layer 1). The layer is a judgment about the technique, not a property of the category.

**Cost to reverse:** low. One schema field, ten data edits.

## D12. A layer 0 detection taken from the review

**Date:** 2026-12-26. **Status:** accepted.

All three detections of v0.2.0 came from the alpha, and none watched radio, although the review names the radio physical layer as the telemetry of layer 0 and finds its detectors only inside fobs, cars and readers. PHL-D-004 brings one of those detectors into the SIEM. Quintero et al. (2023, R409 in the review) detect a replayed signal from the transmitter's RF fingerprint, captured with an SDR. The SDR sensor at the gate applies that check and reports its verdict per frame; Wazuh alerts on an enrolled code from an unknown transmitter, and raises the alert when the gate opens on that code within 30 seconds. The fingerprinting stays in the sensor, so v0.3.0 validates the SIEM correlation on synthetic events, not the radio side.

**Alternative considered:** alerting on out-of-hours gate openings with no matching tenant credential, as the technique page had planned. Rejected for now, because it needs a tenant schedule the lab does not have and the review gives it no support.

**Cost to reverse:** low. One detection, four Wazuh rules, six samples.

## Alternatives considered, D1 to D10

| # | Alternative | Why it was rejected |
|---|---|---|
| D1 | Content as prose, or inside the site generator | A framework people cite and audit needs stable ids and one source of truth. |
| D2 | Wait for the review before building anything, or fix the content now | The structure can be fixed without the review. The content can't. |
| D3 | Separate rule files only (the old `rules/sigma/` tree) | One object, one source of truth. In practice the validated Wazuh rules still live beside `logic`, and generating one from the other is open. |
| D4 | Our own cost and effort estimates with a caveat | An invented number shouldn't go into academic review. |
| D5 | `mitre_attack` / `mitre_d3fend` fields inside each technique | Compliance translation is the contribution, so it has to be an artefact an auditor can consume on its own. |
| D6 | Versioning the built `phlipped.json` | A versioned derived file drifts from its source. |
| D7 | Permissive schemas | Silent acceptance is how data rots. |
| D8 | PSPS weights derived from the severity of the probed techniques | That would invent a metric before its inputs are validated, which D4 rules out. |
| D9 | No tactic axis until the review, or reuse ATT&CK's tactics | A matrix needs columns, and ATT&CK puts these attacks into a single technique (T1200) with no pre-network phases. |
| D10 | CVSS or another normalised severity scale | CVSS scores vulnerabilities, not attack techniques, and a cited value doesn't exist yet. |

## What the review changed

The systematic literature review (see [research](start/research.md)) ran from 24/11/2026; full-text screening closed on 25/11 and snowballing on 30/11, after D1 to D10 were taken. The statuses below were re-checked against the closed review:

| # | Status after the review |
|---|---|
| D1 | Not tested: the review compares no data formats. The precedents for the form are ATT&CK and D3FEND. |
| D2 | Confirmed: the review changed content and fields (D11), not the structure. |
| D3 | Changed in practice: validated Wazuh rules in `rules/wazuh/` sit alongside `logic`; generating one from the other is still open. |
| D4 | Confirmed: no included study reports the cost of a countermeasure in operation. |
| D5 | Confirmed by the mapping gap: the NIST CSF 2.0, ISO/IEC 27001 and NIS2 mappings were added after the review, and the ATT&CK and D3FEND ones corrected. |
| D6, D7 | Neutral, engineering decisions. |
| D8 | Open: the review gives no basis for the PSPS weights. |
| D9 | Open: the review found no defensive taxonomy across layers 0 and 1, so the axis stays provisional. |
| D10 | Open. |
| D11 | Added during the review, on the entry layers the protocol already used. |
| D12 | Added after the review (v0.3.0), on R409's replay detection by transmitter fingerprint. |

## Open modelling question: the telemetry mismatch

PHLIPPED claims as a novelty that close-access attacks are poorly covered by
conventional SIEM telemetry. The data layer currently models only the positive
relation: a technique's `data_sources` name the channels that *reveal* it. It
does not model the absence, the expected channels that stay blind to a technique,
which is where the mismatch argument actually lives. Expressing the mismatch as
data would need either a new field (for example a technique's expected-but-blind
sources) or a derived coverage gap computed from detections. Which, and whether
the argument stays partly in prose, is deferred to the systematic review rather
than guessed at now. Recorded here so the gap is explicit, not overlooked.

Date: 2026-10-27.

## Migration record

The data layer was built by consolidating and restructuring the four earlier
`phlipped-*` repositories and the Starlight docs, with history preserved. The moves:

- `phlipped-catalog/threats/PHL-T-NNN.md` became `data/techniques/PHL-T-NNN.md`
  (bodies unchanged, lifecycle fields added, inline MITRE refs extracted to mappings).
- The three Sigma rules under `phlipped-rules/sigma/` became detection objects under
  `data/detections/` with their logic inline; the standalone Sigma tree was removed.
- `phlipped-assess` became `tools/assess/`, reading the built artifact.
- The assessment checklist became `data/assessment/PSPS-NNN.yml`, one file per item,
  with `threat_refs` renamed to `probes`.
- The inline `mitre_attack` and `mitre_d3fend` on the ten techniques became 29
  mapping relations (21 ATT&CK, 8 D3FEND) under `data/mappings/`.

This traceability is deliberate, so the framework's history from the earlier
exploratory repositories to the restructured data layer is auditable.
