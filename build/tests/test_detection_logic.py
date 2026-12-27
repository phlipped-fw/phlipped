# the logic field of PHL-D-002 and wazuh rule 100202 are kept by hand (decision D3); fail if they drift
import re

import yaml

from build.build import ROOT


def _rule(rid):
    xml = (ROOT / "rules/wazuh/phlipped_rules.xml").read_text()
    blk = xml[xml.index(f'<rule id="{rid}"'):]
    return blk[:blk.index("</rule>")]


def test_phl_d_002_logic_matches_rule_100202():
    det = yaml.safe_load((ROOT / "data/detections/PHL-D-002.yml").read_text())
    logic = yaml.safe_load(det["logic"])["detection"]
    blk = _rule("100202")
    field = lambda n: re.search(rf'name="win.eventdata.{n}" type="pcre2">(.*?)</field>', blk).group(1)
    assert logic["proc"]["Image|re"] == field("image")
    assert logic["payload"]["CommandLine|re"] == field("commandLine")
    assert logic["proc"]["ParentImage|endswith"].lower() == "\\explorer.exe"
    assert "explorer" in field("parentImage")
