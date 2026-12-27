# About PHLIPPED

PHLIPPED is a defensive framework for physical electronic attacks: the class of
intrusions that use cheap, pocket-sized radios and implants, such as a Flipper
Zero cloning a badge, a malicious USB cable typing commands into an unlocked, unattended
workstation, or a dropped Raspberry Pi phoning home from inside the network.
Most security tooling assumes the attacker is remote; PHLIPPED assumes they
walked in.

## Parts and status

The framework is made of five parts: a threat catalogue, an assessment method, a
detection layer, a hardening guide and a reference implementation. The
[architecture](start/architecture.md) page describes each one and how they
connect.

This is version 0.3.12. In place: ten techniques under five provisional tactics,
eight data sources, four detections, eighteen mitigations, ten assessment items
and 97 mappings (ATT&CK and D3FEND per technique; NIST CSF 2.0, ISO/IEC 27001 and
NIS2 per mitigation), a worked thread on badge cloning, and a lab in which all
four rules fire on their attack samples and stay quiet on the events that must not alert. The
HID injection rule was also tested on real hardware.

## Future work

- Detections for the other six techniques.
- RF fingerprinting for PHL-D-004 on a real SDR sensor.
- Field validation of each rule on a week of consented real traffic.
- Independent review of the mappings.
- PSPS weights derived from technique severity and mapped controls instead of set by hand.
- Sigma ports generated from each detection's logic.

## How the pieces fit

```
threats  ->  phlipped.json  ->  this site (what the attacks are)
                            ->  assessment score (how exposed you are)
indicators  ->  detection rules (how you catch it)
            ->  remediation (how you close it)
```

Start with the [worked thread](worked-thread.md) to see the whole loop on one
attack, then browse the [catalogue](techniques/index.md).

## Source

[github.com/phlipped-fw/phlipped](https://github.com/phlipped-fw/phlipped)

## Licence

MIT.
