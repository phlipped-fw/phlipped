# Introduction

PHLIPPED is a defensive framework for the physical electronic attacks that became cheap and easy to run once tools like the Flipper Zero were sold to the public from 2022: a pocket radio that clones a badge, a USB cable that types commands, a small computer left plugged into a wall port.

The frameworks most organisations already use (NIST CSF 2.0, ISO 27001, CIS Controls, MITRE ATT&CK) touch physical security only lightly. They tell you to control physical access, but not how a cloned badge shows up in a door log or which USB policy stops a keystroke injector. PHLIPPED fills that gap with concrete detections, an auditable assessment method and hardening guidance written for small and medium organisations that have no internal red team.

## What it produces

Five parts, all built from one validated dataset:

- A technique catalogue, with the entry layer, prerequisites, observables and data sources of each attack.
- A posture assessment that produces the Physical Security Posture Score (PSPS), from 0 to 100.
- Detection rules over the organisation's own telemetry, with the logic kept in each detection and Wazuh rules for a real manager.
- A hardening guide of prevention and response measures, with cost and effort where a sourced value exists.
- A reference implementation: the `phlipped-assess` command and a detection lab that checks every rule against a real Wazuh manager.

The [about page](../about.md) gives the exact state. For what the framework does and does not cover, read the [scope](scope.md); for how the pieces connect, the [architecture](architecture.md).
