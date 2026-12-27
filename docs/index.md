---
title: PHLIPPED
hide:
  - navigation
  - toc
---

<div class="phl-hero" markdown>

# PHLIPPED

<p class="phl-expand">Physical Layered Intrusion Prevention, Protection and Evaluation Defense</p>

<p class="phl-tagline">An open, purple team framework against the physical electronic attacks that cheap pocket hardware like the Flipper Zero has made routine: badge cloning, keystroke injection, drop devices and rogue radios. For each attack it records how it works, how to detect it, how to stop it and which compliance control that satisfies.</p>

[See one attack end to end](worked-thread.md){ .md-button .md-button--primary }
[Browse the catalogue](techniques/index.md){ .md-button }
[Assess your premises](assessment.md){ .md-button }

</div>

<div class="phl-stats" markdown>
<div><strong>10</strong><span>techniques</span></div>
<div><strong>4</strong><span>lab-tested detections</span></div>
<div><strong>18</strong><span>mitigations</span></div>
<div><strong>97</strong><span>proposed mappings</span></div>
<div><strong>10</strong><span>assessment items</span></div>
</div>

## How it fits together

<div class="phl-flow" markdown>
<div><strong>Attack</strong><small>enters through layer 0 (radio, physical credentials) or layer 1 (the physical link)</small></div>
<span>→</span>
<div><strong>Detection</strong><small>Wazuh rules over access control, network, endpoint and radio telemetry</small></div>
<span>→</span>
<div><strong>Mitigation</strong><small>prevention and response measures</small></div>
<span>→</span>
<div><strong>Compliance</strong><small>ISO/IEC 27001 Annex A, NIS2 Art. 21(2), NIST CSF 2.0</small></div>
</div>

Each technique records the attacker's side and the defender's side across three phases: prevent, detect and respond. Techniques map to MITRE ATT&CK and MITRE D3FEND where an entry exists; four layer 0 techniques have none, which is part of the gap PHLIPPED addresses.

## Where to start

<div class="grid cards phl-audience" markdown>

-   **New here**

    ---

    Read the [introduction](start/introduction.md), then follow the [worked example](worked-thread.md): one badge-cloning attack from threat to fix. The [research](start/research.md) page shows the literature review behind it.

-   **Defender or SOC analyst**

    ---

    Browse the [techniques](techniques/index.md), take the [detections](detections/index.md) for your Wazuh manager and use the [tactic matrix](matrix.md) to see coverage.

-   **Auditor or compliance lead**

    ---

    The [mappings](mappings.md) tie each mitigation to ISO/IEC 27001, NIS2 and NIST CSF 2.0, with the clause it rests on. The [assessment](assessment.md) turns the catalogue into a posture score.

-   **Builder**

    ---

    Everything is one validated dataset in the [repository](https://github.com/phlipped-fw/phlipped). Start from the [data model](data-model.md) and the [build guide](building.md).

</div>

This is version 0.3.7, a first open version. The [about page](about.md) lists what is complete and what is future work.
