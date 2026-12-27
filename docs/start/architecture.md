# Architecture

PHLIPPED has five parts that depend on each other: a technique catalogue, a posture assessment, detection rules, a hardening guide and a reference implementation.

The technique catalogue groups physical electronic attacks under a provisional axis of five tactics and records where each one enters the organisation: layer 0 (radio and physical credentials) or layer 1 (the physical link). Each entry has a unique identifier, prerequisites (physical access, time, hardware, skill level from 1 to 5), a MITRE ATT&CK mapping, observable indicators, known tools and a baseline severity. Browse it in the [catalogue](../techniques/index.md).

The posture assessment is an auditable checklist that produces the Physical Security Posture Score (PSPS), from 0 to 100. It is described on the [assessment](../assessment.md) page.

The detection rules run over the organisation's own telemetry. Each detection keeps its logic in the object, and the Wazuh rules in `rules/` let it fire on a real manager. There are four: a shell launched from the Run dialog with a payload command line for HID injection (PHL-D-002), access control correlation for cloned MIFARE badges (PHL-D-003), a sub-GHz gate code sent by an unknown transmitter for replay (PHL-D-004) and a drop-device MAC prefix on a non-IT VLAN (PHL-D-011). They are listed under [detections](../detections/index.md). PHL-D-004 takes the radio fingerprint verdict from a sensor; that sensor side has not been tested on a real radio yet.

The hardening guide gives prevention and response measures per threat as mitigations; detection is the job of the rules. Cost and effort are recorded only where a sourced value exists. See [hardening](../hardening.md).

The reference implementation is the `phlipped-assess` command and the detection lab: `lab/validate.py` replays positive and benign samples through a disposable Wazuh manager and fails if any rule misses an attack or fires on benign activity. The results are on the [evaluation](../evaluation.md) page.

All five read from the same source. Per-object files under `data/` are compiled by a build step into a single `phlipped.json`, and the site, the assessment command and the tests consume that file. The [data model](../data-model.md) describes the objects and the [decisions](../decisions.md) record why they look the way they do.
