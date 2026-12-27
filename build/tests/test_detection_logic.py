# each detection's logic field and its wazuh rules are kept by hand (decision D3); fail if they drift
import re
import xml.etree.ElementTree as ET

import yaml

from build.build import ROOT

RULES = {r.get("id"): r for r in ET.fromstring(
    "<root>" + (ROOT / "rules/wazuh/phlipped_rules.xml").read_text() + "</root>").iter("rule")}


def _logic(det_id):
    det = yaml.safe_load((ROOT / f"data/detections/{det_id}.yml").read_text())
    return yaml.safe_load(det["logic"])["detection"]


def _field(rid, name):
    return next(f.text for f in RULES[rid].findall("field") if f.get("name") == name)


def _secs(t):
    return int(t[:-1]) * {"s": 1, "m": 60}[t[-1]]


def test_phl_d_002_logic_matches_rule_100202():
    lg = _logic("PHL-D-002")
    assert lg["proc"]["Image|re"] == _field("100202", "win.eventdata.image")
    assert lg["payload"]["CommandLine|re"] == _field("100202", "win.eventdata.commandLine")
    assert "explorer" in _field("100202", "win.eventdata.parentImage")


def test_phl_d_003_logic_matches_rules_100231_to_100235():
    lg = _logic("PHL-D-003")
    assert _field("100230", "pacs_event") == "^card_read$"
    assert _field("100231", "result") == f"^{lg['failed_burst']['result']}$"
    assert _field("100232", "result") == f"^{lg['granted_after_burst']['result']}$" == f"^{lg['granted_at_two_sites']['result']}$"
    for sel, rid in (("failed_burst", "100233"), ("granted_after_burst", "100234"), ("granted_at_two_sites", "100235")):
        r, s = RULES[rid], lg[sel]
        assert int(r.get("timeframe")) == _secs(s["timeframe"]), sel
        assert r.get("frequency") == (str(s["count"]) if "count" in s else None), sel
        assert r.findtext("same_field") == s["same_field"], sel
        assert r.findtext("different_field") == s.get("different_field"), sel
    assert RULES["100234"].findtext("if_matched_sid") == "100233"


def test_phl_d_004_logic_matches_rules_100240_to_100243():
    lg = _logic("PHL-D-004")
    assert _field("100240", "rf_event") == f"^{lg['replayed_frame']['rf_event']}$"
    for k in ("enrolled", "fp_match"):
        assert _field("100241", k) == f"^{lg['replayed_frame'][k]}$"
    for k in ("gate_event", "trigger"):
        assert _field("100242", k) == f"^{lg['gate_opened_on_it'][k]}$"
    r = RULES["100243"]
    assert int(r.get("timeframe")) == _secs(lg["gate_opened_on_it"]["timeframe"])
    assert r.findtext("same_field") == lg["gate_opened_on_it"]["same_field"]
    assert r.findtext("if_matched_sid") == "100241"


def test_phl_d_011_logic_matches_rules_100211_100212():
    lg = _logic("PHL-D-011")
    assert _field("100211", "dhcp_event") == f"^{lg['lease']['dhcp_event']}$"
    ouis = re.search(r"\^\((.*)\)", _field("100211", "src_mac")).group(1).split("|")
    assert ouis == lg["oui"]["src_mac|startswith"]
    assert _field("100212", "vlan_id") == "|".join(f"^{v}$" for v in lg["it_vlan"]["vlan_id"])


def test_rule_attack_ids_are_mapped():
    # a rule may only tag an ATT&CK technique that some technique it detects is mapped to
    mapped = {m["external_id"] for m in yaml.safe_load((ROOT / "data/mappings/attack.yml").read_text())}
    tagged = {i.text for r in RULES.values() for i in r.iter("id")}
    assert tagged <= mapped, tagged - mapped


def test_identifiers_in_object_text_resolve():
    # the build checks frontmatter refs only; prose bodies once named detections that were never built
    known = {p.stem for p in (ROOT / "data").rglob("*") if p.suffix in (".md", ".yml")}
    found = {(p.name, i) for p in (ROOT / "data").rglob("*") if p.suffix in (".md", ".yml")
             for i in re.findall(r"PHL-[A-Z]+-\d+", p.read_text())}
    assert {f for f in found if f[1] not in known} == set()
