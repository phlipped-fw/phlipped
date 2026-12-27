# Research

PHLIPPED is backed by a systematic literature review, run with the Kitchenham and Charters (2007) method, that asked what the literature already offers a defender against physical electronic proximity attacks. An exploratory alpha came first and bounded the domain; the review then confirmed, changed or left open each of its decisions, as the [decisions](../decisions.md) page shows.

## The questions

**RQ1.** Which physical electronic proximity attacks against organisations are documented, and how are they classified?

**RQ2.** Which techniques and telemetry sources have been proposed to detect these attacks, and how was their effectiveness evaluated?

**RQ3.** Which prevention and response countermeasures are proposed, and to what extent are they mapped to security and compliance frameworks?

## The review in numbers

| Step | Result |
|---|---|
| Sources | IEEE Xplore, ACM Digital Library, SpringerLink, ScienceDirect; 2021 to 2026; journal and conference papers |
| Records identified | 444 (420 after removing duplicates) |
| Reports assessed from the search | 127 (9 on the abstract), of which 91 included |
| Snowballing (one backward and one forward round) | 2,039 records, 27 more studies included |
| Studies included | 118 (112 primary, 6 secondary) |
| Quality score | mean 4.01 out of 5; studies below 2.5 excluded |
| Agreement on a 10 % sample | 95.2 %, Cohen's kappa 0.90 |

The studies fall into four families: USB and HID devices, malicious cables and implants; rogue access points and hostile radio devices; sub-GHz, rolling codes and keyless entry; and RFID, NFC and physical access control. The protocol organised the search by where the attack enters the organisation, and PHLIPPED keeps the same two layers: layer 0 is radio and physical credentials, layer 1 is the physical link.

## What it found, and how PHLIPPED answers

| Gap in the literature | Evidence | PHLIPPED's answer |
|---|---|---|
| No defensive taxonomy across layers 0 and 1 | Attacks are demonstrated one class at a time. The only general taxonomy takes the attacker's side, and MITRE ATT&CK reaches this space through T1200 (Hardware Additions) for devices and T1557.004 (Evil Twin) and T1669 (Wi-Fi Networks) for rogue and joined Wi-Fi, with nothing for badge cloning, sub-GHz replay or key-fob relay. | A [technique catalogue](../techniques/index.md) with stable identifiers, entry layer, prerequisites, observables and data sources, under a provisional [tactic matrix](../matrix.md). |
| Detection is evaluated in the lab | Of 69 primary detection studies, 54 never leave the laboratory or simulation, and only 19 report any false positive measure. | [Detection rules](../detections/index.md) checked against positive and benign samples on a real Wazuh manager on every change, and one rule tested on real hardware (see the [evaluation](../evaluation.md)). |
| No mapping to frameworks | No included study maps these attacks to NIST CSF 2.0, ISO/IEC 27001, NIS2 or MITRE D3FEND, and only one maps to ATT&CK. A later IEEE Xplore search that names the three frameworks (273 records, DV11) found none either. | 97 [mappings](../mappings.md) modelled as data: ATT&CK and D3FEND per technique where an entry exists (four layer 0 techniques have no ATT&CK entry at all), NIST CSF 2.0, ISO/IEC 27001:2022 Annex A and NIS2 Article 21(2) per mitigation. |
| Useful telemetry stays out of the SIEM | Detection runs inside the device or the workstation agent. Access control logs appear in three studies, DHCP only as a forensic artefact, network access control not at all. | Data sources are objects of their own, and the rules run on telemetry an organisation already collects (process creation, access control events, DHCP leases), plus a sub-GHz sensor for gate replay. |

Prevention is far more common in the literature than response (57 of the 118 studies against 20), and the response measures found are local, two of them forensic only. So each technique here carries prevention and response as [mitigations](../mitigations/index.md), next to the detection rules.

## Limits of the review

One reviewer made the selection, supported by a generative AI tool that proposed decisions with a recorded reason, each reviewed by the reviewer, who corrected those found wrong and read every included study in full after the snowballing. The 10 % agreement sample was decided by a second, independent instance of the same tool, so the kappa measures the consistency of that assisted process, not agreement between two people. The search strings name ATT&CK and D3FEND but not NIST CSF, ISO/IEC 27001 or NIS2, so the mapping gap is checked in the included studies, not in the literature at large; a later IEEE Xplore search that names the three frameworks (DV11, 273 records) found none either, but the other three databases were not searched this way. Only IEEE Xplore was searched through its own interface; the other three databases were reached through open indexes. The snowballing closed with 104 of its full texts not screened, for lack of time after the 118 already included; the 42 assessed were the ones with an open copy at hand, so that part leans toward open access papers. The 27 snowballing studies included added no defensive taxonomy and no framework mapping, but they come mostly from open copies, so whether the 104 unread texts change the gaps stays open; a human second reviewer and the unread full texts are future work.

## Reference

Kitchenham, B., & Charters, S. (2007). *Guidelines for performing systematic literature reviews in software engineering* (EBSE Technical Report EBSE-2007-01). Keele University and University of Durham.
