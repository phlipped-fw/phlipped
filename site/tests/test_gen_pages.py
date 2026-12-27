import pathlib

import gen_pages as g

T = {"id": "PHL-T-003", "name": "MIFARE cloning", "category": "rfid-nfc", "severity": 8.0,
     "prerequisites": {"physical_access": "proximity", "time_seconds": 30,
                       "hardware": ["Flipper Zero"], "skill_level": 2},
     "tactics": ["PHL-TA-01", "PHL-TA-02"], "body": "## Attack chain\nbody text"}
MATRIX = {"PHL-T-003": {"attack": ["T1556"], "d3fend": ["D3-X"]}}
TACTICS = [{"id": "PHL-TA-01", "name": "Approach", "order": 1},
           {"id": "PHL-TA-02", "name": "Capture", "order": 2}]


def test_technique_page_uses_matrix_not_inline_refs():
    md = g.technique_page(T, MATRIX)
    assert "PHL-T-003" in md and "8.0 / 10" in md and "T1556" in md and "D3-X" in md
    assert "mitre_attack" not in md
    assert "### Attack chain" in md and "body text" in md


def test_technique_page_frontmatter_and_sides():
    md = g.technique_page(T, MATRIX)
    assert md.startswith("---\ntags:\n  - rfid-nfc\n---\n")
    assert "**Attacker side**" in md and "**Defender side**" in md
    assert "[T1556](https://attack.mitre.org/techniques/T1556/)" in md


def test_technique_page_links_detections_mitigations_and_names_sources():
    ctx = {"detections": [{"id": "PHL-D-003", "name": "UID anomaly", "techniques": ["PHL-T-003"]}],
           "mitigations": [{"id": "PHL-M-001", "name": "Smart cards", "phase": "prevent", "techniques": ["PHL-T-003"]},
                           {"id": "PHL-M-015", "name": "Revoke", "phase": "respond", "techniques": ["PHL-T-003"]}],
           "data_sources": [{"id": "PHL-DS-01", "name": "PACS logs"}], "tactics": TACTICS}
    md = g.technique_page({**T, "data_sources": ["PHL-DS-01"]}, MATRIX, ctx)
    assert "[PHL-D-003](../detections/PHL-D-003.md) UID anomaly" in md
    assert "**Prevent:** [PHL-M-001](../mitigations/PHL-M-001.md)" in md
    assert "**Respond:** [PHL-M-015](../mitigations/PHL-M-015.md)" in md
    assert "PHL-DS-01 PACS logs" in md and "Approach, Capture" in md


def test_technique_page_puts_summary_first_and_notes_after():
    md = g.technique_page({**T, "body": "# MIFARE\n\nSummary line.\n\n## Defensive layers\n- x"}, {})
    assert md.index("Summary line.") < md.index("Attacker side") < md.index("### Defensive layers")


def test_technique_page_portuguese_labels():
    md = g.technique_page(T, MATRIX, lang="pt")
    assert "Lado do atacante" in md and "Lado do defensor" in md and "Texto do catálogo" in md


def test_technique_page_omits_absent_optional_fields():
    md = g.technique_page({**T, "data_sources": [], "observables": [], "known_tools": []}, {})
    assert "None" not in md
    for heading in ("Observables", "What it leaves behind", "Known tools", "ATT&CK", "D3FEND"):
        assert heading not in md


def test_technique_page_renders_optional_fields_when_present():
    md = g.technique_page({**T, "data_sources": ["PHL-DS-01"], "observables": ["dup UID"],
                           "known_tools": ["Proxmark3"]}, MATRIX)
    assert "PHL-DS-01" in md and "dup UID" in md and "Proxmark3" in md


def test_technique_page_drops_duplicate_leading_h1():
    md = g.technique_page({**T, "body": "\n# MIFARE cloning\n\ntext"}, {})
    assert md.count("\n# ") == 1
    assert "text" in md


def test_matrix_is_one_row_per_technique_with_a_mark_per_tactic():
    md = g.matrix_table(TACTICS + [{"id": "PHL-TA-03", "name": "Inject", "order": 3}], [T])
    row = [x for x in md.splitlines() if "PHL-T-003" in x][0]
    assert md.count("(techniques/PHL-T-003.md)") == 1
    assert row.count("●") == 2 and row.endswith("| ● | ● |  |")


def test_matrix_orders_columns_by_order_field():
    md = g.matrix_table(list(reversed(TACTICS)), [T])
    assert md.index("Approach") < md.index("Capture")


def test_detection_page_renders_logic_in_yaml_fence():
    d = {"id": "PHL-D-002", "name": "x", "techniques": ["PHL-T-002"], "data_sources": ["PHL-DS-07"],
         "platform": "sigma", "logic": "level: high\n", "false_positives": ["admin bursts"]}
    md = g.detection_page(d)
    assert "```yaml\nlevel: high\n```" in md
    assert "PHL-T-002" in md and "PHL-DS-07" in md and "admin bursts" in md
    assert "sigma" not in md.lower()


def test_detection_page_shows_lab_validation_and_wazuh_rules():
    d = {"id": "PHL-D-004", "name": "x", "techniques": ["PHL-T-004"], "logic": "description: replay of a code\n"}
    lab = {"samples": {"PHL-D-004": (["phl-d-004.jsonl"], 2, 4)},
           "rules": {"PHL-D-004": [("100243", 12, "gate opened on a replayed code")]}}
    md = g.detection_page(d, lab=lab)
    assert "6 samples (2 attack, 4 benign)" in md and "| 100243 | 12 |" in md
    assert '<p class="phl-lede">replay of a code</p>' in md


def test_wazuh_rules_and_samples_are_read_from_the_repo():
    root = pathlib.Path(__file__).resolve().parents[2]
    rules = g.wazuh_rules_by_detection((root / "rules/wazuh/phlipped_rules.xml").read_text())
    assert [r[0] for r in rules["PHL-D-004"]] == ["100240", "100241", "100242", "100243"]
    counts = g.sample_counts(root / "lab/samples")
    assert sum(p + b for _, p, b in counts.values()) == 25 and counts["PHL-D-004"][1:] == (2, 4)


def test_detection_page_without_false_positives():
    d = {"id": "PHL-D-002", "name": "x", "techniques": ["PHL-T-002"], "data_sources": [],
         "platform": "sigma", "logic": "level: high"}
    md = g.detection_page(d)
    assert "None" not in md and "False positives" not in md


def test_mitigation_page_without_cost_renders_clean():
    m = {"id": "PHL-M-006", "name": "x", "phase": "prevent", "techniques": ["PHL-T-003"],
         "description": "d"}
    md = g.mitigation_page(m)
    assert "None" not in md and "cost" not in md.lower() and "effort" not in md.lower()


def test_mitigation_page_with_cost_and_effort():
    m = {"id": "PHL-M-001", "name": "x", "phase": "prevent", "techniques": ["PHL-T-003"],
         "description": "d", "cost_eur": 5000, "effort_hours": 80}
    md = g.mitigation_page(m)
    assert "5000" in md and "80" in md


def test_mappings_table_rows_and_frameworks():
    md = g.mappings_table({"PHL-T-003": {"attack": ["T1556", "T1078"], "d3fend": ["D3-X"]},
                           "PHL-T-001": {"attack": ["T1200"]}}, {"PHL-T-001": "HID Prox"})
    assert "| Technique | ATT&CK | D3FEND |" in md
    assert md.index("PHL-T-001") < md.index("PHL-T-003")
    assert "T1556](https://attack.mitre.org/techniques/T1556/), [T1078]" in md and "None" not in md
    assert "[PHL-T-001](techniques/PHL-T-001.md) HID Prox" in md


def test_mappings_table_splits_techniques_from_mitigations():
    md = g.mappings_table({"PHL-T-001": {"attack": ["T1200"]},
                           "PHL-M-001": {"iso27001": ["A.7.2"], "nis2": ["Art.21(2)(i)"]}})
    t, m = md.split("## Mitigations to compliance controls")
    assert "PHL-M-001" not in t and "PHL-T-001" not in m
    assert "| Mitigation | ISO/IEC 27001 | NIS2 |" in m and "ATT&CK" not in m


def test_mappings_table_links_by_subject_kind():
    md = g.mappings_table({"PHL-T-001": {"attack": ["T1200"]},
                           "PHL-M-002": {"attack": ["M1030"]},
                           "OTHER-9": {"attack": ["T1"]}})
    assert "[PHL-T-001](techniques/PHL-T-001.md)" in md
    assert "[PHL-M-002](mitigations/PHL-M-002.md)" in md
    assert "techniques/PHL-M-002" not in md
    assert "[OTHER-9]" not in md and "| OTHER-9 |" in md


def test_catalog_index_lists_every_technique():
    md = g.catalog_index([T, {**T, "id": "PHL-T-001", "name": "HID"}])
    assert "PHL-T-001" in md and "PHL-T-003" in md and "PHL-T-003.md" in md


def test_catalog_index_shows_coverage_columns():
    ctx = {"detections": [{"id": "PHL-D-003", "techniques": ["PHL-T-003"]}],
           "mitigations": [{"id": "PHL-M-001", "techniques": ["PHL-T-003"]}]}
    md = g.catalog_index([{**T, "entry_layer": 0}], ctx)
    assert "| [PHL-T-003](PHL-T-003.md) | MIFARE cloning | 0 | 8.0 | [PHL-D-003](../detections/PHL-D-003.md) | 1 |" in md


def test_mitigation_page_lists_its_compliance_controls():
    m = {"id": "PHL-M-001", "name": "x", "phase": "prevent", "techniques": ["PHL-T-003"], "description": "d"}
    rows = [{"subject_id": "PHL-M-001", "framework": "nis2", "external_id": "Art.21(2)(i)", "rationale": "why"},
            {"subject_id": "PHL-M-002", "framework": "nis2", "external_id": "Art.21(2)(g)", "rationale": "no"}]
    md = g.mitigation_page(m, mappings=rows)
    assert "| NIS2 | Art.21(2)(i) | why |" in md and "Art.21(2)(g)" not in md


def test_detection_index_links_covered_techniques():
    md = g.detection_index([{"id": "PHL-D-002", "name": "X", "techniques": ["PHL-T-002"]}])
    assert "| Techniques |" in md and "[PHL-T-002](../techniques/PHL-T-002.md)" in md


def test_rationale_table_lists_only_rows_with_a_rationale():
    md = g.rationale_table([
        {"subject_id": "PHL-M-001", "framework": "nis2", "external_id": "Art.21(2)(i)", "rationale": "Art.21(2)(i) access | control"},
        {"subject_id": "PHL-T-001", "framework": "attack", "external_id": "T1200"},
    ])
    assert md.count("\n") == 3 and "Art.21(2)(i)" in md and "T1200" not in md
    assert "access \\| control" in md
