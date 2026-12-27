# Framework in action: cloning a MIFARE badge in an industrial SME

This page walks one attack through the whole PHLIPPED loop, from the threat to
the fix, so you can see what the framework does without reading any of the
other pages first. The attack is badge cloning, because almost every office has
a badge and most of them are clonable in under a minute.

## 0. The setting

The case is the one the report uses as a realistic constructed scenario, since
the project has no authorisation from a real organisation. The target is an
industrial SME that falls within the scope of NIS2: a small production company
with 125 kHz and MIFARE Classic access badges, loading bay gates opened by
sub-GHz remotes, shared workstations on the factory floor, and little
separation between the office and production networks. The IT team is small
and there is no in-house security operations centre. The PHLIPPED user is the
security officer or an external provider hired to assess the company. The
walkthrough shows what one of those users sees for one technique end to end.

## 1. The threat

Many access badges in this company are MIFARE Classic cards. That chip uses a
cipher (Crypto1) that has been publicly broken since 2008. An attacker holding
a pocket radio tool near a legitimate reader during a normal badge tap can
capture one exchange, recover the card's sector key, and copy the badge onto a
blank. The copy opens the door exactly like the original. The "capture near
the reader" variant is the one described in Garcia et al. (2009), which needs
no active access to the victim's card.

Full detail, hardware, and the attack chain: [PHL-T-003](techniques/PHL-T-003.md).

## 2. What it leaves behind

A clone is not invisible. It produces signals an organisation can watch for:

- The same badge ID appearing at two readers that are too far apart to reach in
  the time between taps. A card cannot be in two places at once.
- A burst of failed reads of one badge ID, then moments later a successful entry
  with that same ID: key recovery, then the clone walking in.

These are the *observable indicators* in the catalogue entry. The framework's
job is to turn them into something that actually fires an alert.

## 3. The detection

PHLIPPED defines a detection rule for exactly this behaviour:
[`PHL-D-003`](https://github.com/phlipped-fw/phlipped/blob/main/data/detections/PHL-D-003.yml).
Run against the access-control system's event log, it raises a high-severity
alert when the same badge ID appears at incompatible readers, or on the
failed-reads-then-entry pattern above. Every detection rule carries the id of
the threat it defends against, so an analyst seeing the alert can read the
full context in one click. The rule is checked against synthetic access
control events in the project lab, where a real Wazuh manager confirms it
fires on both patterns and stays quiet on a normal badge tap. It has not yet
been tuned on a production access control system. The HID injection rule
`PHL-D-002` has additionally been exercised end to end on real hardware, on an
isolated workstation attacked by a pocket keystroke injector, with the
expected alerts firing within half a second of the process event; the real
production false-positive rate for all four rules is still future work.

## 4. The fix and the compliance thread

Detection buys time; it does not close the hole. The lasting fix is to migrate
off MIFARE Classic to a modern card (DESFire EV3 or Seos) that uses real
mutual authentication, so a captured exchange reveals nothing. Until then, the
response procedure is to revoke any badge ID the rule flags and physically
check who used it last.

In PHLIPPED, both the detection and the fix are mapped to the frameworks the
SME's auditor cares about. The mitigation PHL-M-001 (upgrade to mutual-
authentication cards) carries mappings to NIST CSF 2.0 PR.AA-06 and PR.AA-03,
ISO/IEC 27001:2022 A.7.2 and A.5.17, and NIS2 Article 21(2)(i) and (h). The monitoring
mitigation PHL-M-004 (wireless and rogue AP monitoring) maps to CSF DE.CM-01
and NIS2 Article 21(2)(e). The security officer can therefore hand the
compliance team a direct line from "here is the attack we can suffer today" to
"here is the clause in NIS2 that requires we fix it".

## Why this matters as a framework

On its own, "MIFARE is broken" is a trivia fact. The value PHLIPPED adds is
the loop: a catalogued threat, the signals it produces, a detection that
fires on those signals, a prioritised fix and the compliance clauses it
answers, all cross-referenced. The [assessment](assessment.md) runs this
logic across every threat in the catalogue and gives an organisation a single
posture score plus its worst gaps, ranked. This page is that loop shown for
one threat on one realistic SME; the framework is the same loop for all of
them.
