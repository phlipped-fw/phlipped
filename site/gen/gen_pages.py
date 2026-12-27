"""Build-time page generation for the PHLIPPED site.

Reads phlipped.json (plus the Wazuh rules and lab samples for the detection
pages) and writes per-object pages, the tactic matrix and the mappings page
into the docs tree, in English and Portuguese (`<page>.pt.md`). site/hooks.py
calls `generate()` before MkDocs collects files, so the i18n plugin sees the
pages as ordinary docs. The builders are pure functions returning markdown so
they can be tested without MkDocs.
"""
import json
import pathlib
import re

import yaml

FRAMEWORK_LABELS = {"attack": "ATT&CK", "d3fend": "D3FEND", "iso27001": "ISO/IEC 27001", "nis2": "NIS2", "nist-csf": "NIST CSF 2.0"}
COMPLIANCE = ("iso27001", "nis2", "nist-csf")
REPO_BLOB = "https://github.com/phlipped-fw/phlipped/blob/main/"
LANGS = {"en": "", "pt": ".pt"}

L = {
    "en": {
        "layer": {0: "0 (radio, physical credentials)", 1: "1 (physical link)"},
        "attacker": "Attacker side", "defender": "Defender side",
        "entry_layer": "Entry layer", "severity": "Severity", "access": "Physical access", "time": "Time on target",
        "skill": "Skill level", "hardware": "Hardware", "tools": "Known tools", "tactics": "Tactics",
        "detect": "Detect", "prevent": "Prevent", "respond": "Respond", "telemetry": "Telemetry",
        "none_yet": "none yet", "observables": "What it leaves behind", "notes": "Analyst notes",
        "skill_of": "of 5", "data_note": "",
        "cat_title": "Technique catalogue",
        "cat_intro": "Every physical proximity technique PHLIPPED covers, with where it enters, how severe it is and what the framework offers against it. Open a technique for the attacker and defender sides.",
        "id": "ID", "name": "Name", "layer_col": "Layer", "detection_col": "Detection", "mitigations_col": "Mitigations",
        "det_title": "Detections", "det_intro": "Detection rules over access control, network, endpoint and radio telemetry. Each one is validated on a real Wazuh manager in the lab.",
        "mit_title": "Mitigations", "mit_intro": "Prevention and response measures, each linked to the techniques it addresses and to the compliance controls it satisfies.",
        "techniques": "Techniques", "phase": "Phase",
        "validated": "Validated", "validated_body": "Replayed through a real Wazuh 4.9.0 manager by `lab/validate.py` on every push: {n} samples ({p} attack, {b} benign), and each must raise exactly the rule it expects. Samples: {links}.",
        "covers": "Covers", "wazuh": "Wazuh rules", "rule": "Rule", "level": "Level", "fires": "What it fires on",
        "logic": "Rule logic (portable YAML)", "fps": "Known false positives",
        "addresses": "Addresses", "indicative_cost": "Indicative cost", "effort": "Effort", "hours": "h",
        "controls": "Compliance controls", "framework": "Framework", "control": "Control", "why": "Why it holds",
        "matrix_title": "Tactic matrix",
        "matrix_intro": "Which tactic each technique serves. The tactics axis is still a draft.",
        "technique": "Technique", "tactic_defs": "The five tactics",
        "map_title": "Mappings",
        "map_intro": "How PHLIPPED lines up with the frameworks a defender already uses: techniques to MITRE ATT&CK and D3FEND, mitigations to ISO/IEC 27001:2022 Annex A, NIS2 Article 21(2) and NIST CSF 2.0. Four layer 0 techniques have no ATT&CK entry at all.",
        "map_t": "Techniques to ATT&CK and D3FEND", "map_m": "Mitigations to compliance controls",
        "mitigation": "Mitigation", "why_title": "Why each compliance mapping holds", "subject": "Subject",
        "overview": "Overview",
    },
    "pt": {
        "layer": {0: "0 (rádio, credenciais físicas)", 1: "1 (ligação física)"},
        "attacker": "Lado do atacante", "defender": "Lado do defensor",
        "entry_layer": "Camada de entrada", "severity": "Severidade", "access": "Acesso físico", "time": "Tempo no alvo",
        "skill": "Nível de competência", "hardware": "Hardware", "tools": "Ferramentas conhecidas", "tactics": "Táticas",
        "detect": "Detetar", "prevent": "Prevenir", "respond": "Responder", "telemetry": "Telemetria",
        "none_yet": "ainda nenhuma", "observables": "O que deixa para trás", "notes": "Notas do analista",
        "skill_of": "de 5",
        "data_note": "!!! note \"Texto do catálogo\"\n    As etiquetas desta página estão em português; as descrições dos objetos do catálogo vêm dos dados do framework, que estão em inglês.",
        "cat_title": "Catálogo de técnicas",
        "cat_intro": "Todas as técnicas de proximidade física que o PHLIPPED cobre, com a camada por onde entram, a severidade e o que o framework oferece contra elas. Abra uma técnica para ver o lado do atacante e o do defensor.",
        "id": "ID", "name": "Nome", "layer_col": "Camada", "detection_col": "Deteção", "mitigations_col": "Mitigações",
        "det_title": "Deteções", "det_intro": "Regras de deteção sobre telemetria de controlo de acessos, rede, postos e rádio. Cada uma é validada num gestor Wazuh real, em laboratório.",
        "mit_title": "Mitigações", "mit_intro": "Medidas de prevenção e de resposta, cada uma ligada às técnicas que trata e aos controlos de conformidade que cumpre.",
        "techniques": "Técnicas", "phase": "Fase",
        "validated": "Validada", "validated_body": "Reproduzida num gestor Wazuh 4.9.0 real pelo `lab/validate.py` em cada push: {n} amostras ({p} de ataque, {b} benignas), e cada uma tem de disparar exatamente a regra esperada. Amostras: {links}.",
        "covers": "Cobre", "wazuh": "Regras Wazuh", "rule": "Regra", "level": "Nível", "fires": "Quando dispara",
        "logic": "Lógica da regra (YAML portável)", "fps": "Falsos positivos conhecidos",
        "addresses": "Trata", "indicative_cost": "Custo indicativo", "effort": "Esforço", "hours": "h",
        "controls": "Controlos de conformidade", "framework": "Referencial", "control": "Controlo", "why": "Porque se aplica",
        "matrix_title": "Matriz de táticas",
        "matrix_intro": "A que tática serve cada técnica. O eixo das táticas ainda é um rascunho.",
        "technique": "Técnica", "tactic_defs": "As cinco táticas",
        "map_title": "Mapeamentos",
        "map_intro": "Como o PHLIPPED se alinha com os referenciais que o defensor já usa: técnicas para MITRE ATT&CK e D3FEND, mitigações para o Anexo A da ISO/IEC 27001:2022, o artigo 21.º, n.º 2, da NIS2 e o NIST CSF 2.0. Quatro técnicas da camada 0 não têm qualquer entrada no ATT&CK.",
        "map_t": "Técnicas para ATT&CK e D3FEND", "map_m": "Mitigações para controlos de conformidade",
        "mitigation": "Mitigação", "why_title": "Porque se aplica cada mapeamento de conformidade", "subject": "Objeto",
        "overview": "Visão geral",
    },
}
PHASE = {"en": {"prevent": "prevent", "respond": "respond"}, "pt": {"prevent": "prevenção", "respond": "resposta"}}
ACCESS = {"en": {}, "pt": {"touch": "toque", "proximity": "proximidade", "line-of-sight": "linha de vista",
                           "remote": "remoto", "none": "nenhum", "brief": "breve", "unattended": "sem vigilância"}}


def _present(value):
    """True when an optional field carries something worth rendering."""
    return value not in (None, "", [], {})


def _cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def _bullets(items):
    return "\n".join(f"- {item}" for item in items)


def _tech_link(tid, prefix=""):
    return f"[{tid}]({prefix}techniques/{tid}.md)"


def _subject_link(sid, prefix=""):
    if sid.startswith("PHL-T-"):
        return f"[{sid}]({prefix}techniques/{sid}.md)"
    if sid.startswith("PHL-M-"):
        return f"[{sid}]({prefix}mitigations/{sid}.md)"
    return sid


def _named(sid, names):
    return f"{_subject_link(sid)} {_cell(names.get(sid, ''))}".strip()


def attack_link(ext_id):
    """MITRE ATT&CK URL for a technique (T1059.001) or mitigation (M1030) id; other ids stay text."""
    if re.fullmatch(r"T\d{4}(\.\d{3})?", ext_id):
        return f"[{ext_id}](https://attack.mitre.org/techniques/{ext_id.replace('.', '/')}/)"
    if re.fullmatch(r"M\d{4}", ext_id):
        return f"[{ext_id}](https://attack.mitre.org/mitigations/{ext_id}/)"
    return ext_id


def _strip_leading_h1(body):
    lines = body.strip("\n").splitlines()
    if lines and lines[0].startswith("# "):
        return "\n".join(lines[1:]).strip("\n")
    return "\n".join(lines)


def _split_lede(body):
    """First paragraph of a body (the summary) and whatever follows it."""
    body = _strip_leading_h1(body or "").strip()
    if not body or body.startswith("#"):
        return "", body
    lede, _, rest = body.partition("\n\n")
    return lede.strip(), rest.strip()


def _first_sentences(text, limit=260):
    """Opening sentences of a long description, for the summary line; the full text stays in the rule logic."""
    text = " ".join(text.split())
    out = ""
    for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text):
        if out and len(out) + len(s) > limit:
            break
        out = f"{out} {s}".strip()
    return out


def _ctx(ctx):
    ctx = ctx or {}
    return {k: ctx.get(k, []) for k in ("detections", "mitigations", "data_sources", "tactics")}


def _card(title, rows):
    lines = [f"-   **{title}**", "", "    ---", ""]
    lines += [f"    - **{k}:** {v}" for k, v in rows if _present(v)]
    return lines


def technique_page(t, matrix, ctx=None, lang="en"):
    l, c = L[lang], _ctx(ctx)
    prereq = t.get("prerequisites", {})
    ds = {d["id"]: d["name"] for d in c["data_sources"]}
    tac = {x["id"]: x["name"] for x in c["tactics"]}
    up = "../"
    lede, rest = _split_lede(t.get("body"))
    out = []
    if _present(t.get("category")):
        out += ["---", "tags:", f"  - {t['category']}", "---", ""]
    out += [f"# {t['id']}: {t['name']}", ""]
    if lang != "en" and l["data_note"]:
        out += [l["data_note"], ""]
    if lede:
        out += [f'<p class="phl-lede">{lede}</p>', ""]
    sev = f"{t['severity']:.1f} / 10" if t.get("severity") is not None else None
    skill = f"{prereq['skill_level']} {l['skill_of']}" if prereq.get("skill_level") is not None else None
    access = prereq.get("physical_access")
    attacker = [
        (l["entry_layer"], l["layer"].get(t.get("entry_layer"))),
        (l["severity"], sev),
        (l["tactics"], ", ".join(tac.get(x, x) for x in t.get("tactics", []))),
        (l["access"], ACCESS[lang].get(access, access) if access else None),
        (l["time"], f"{prereq['time_seconds']} s" if prereq.get("time_seconds") is not None else None),
        (l["skill"], skill),
        (l["hardware"], ", ".join(prereq["hardware"]) if _present(prereq.get("hardware")) else None),
        (l["tools"], ", ".join(t["known_tools"]) if _present(t.get("known_tools")) else None),
    ]
    dets = [d for d in c["detections"] if t["id"] in d.get("techniques", [])]
    mits = [m for m in c["mitigations"] if t["id"] in m.get("techniques", [])]
    refs = matrix.get(t["id"], {})

    def mit_list(phase):
        found = [m for m in mits if m.get("phase") == phase]
        return "; ".join(f"[{m['id']}]({up}mitigations/{m['id']}.md) {m['name']}" for m in found) or None
    defender = [
        (l["detect"], "; ".join(f"[{d['id']}]({up}detections/{d['id']}.md) {d['name']}" for d in dets) or l["none_yet"]),
        (l["prevent"], mit_list("prevent")),
        (l["respond"], mit_list("respond")),
        (l["telemetry"], ", ".join(f"{x} {ds.get(x, '')}".strip() for x in t.get("data_sources", []))),
        ("ATT&CK", ", ".join(attack_link(x) for x in refs.get("attack", []))),
        ("D3FEND", ", ".join(refs.get("d3fend", []))),
    ]
    out += ['<div class="grid cards phl-sides" markdown>', ""]
    out += _card(l["attacker"], attacker) + [""] + _card(l["defender"], defender)
    out += ["", "</div>"]
    if _present(t.get("observables")):
        out += ["", f"## {l['observables']}", "", _bullets(t["observables"])]
    if rest:
        out += ["", f"## {l['notes']}", "", re.sub(r"^## ", "### ", rest, flags=re.M)]
    return "\n".join(out) + "\n"


def wazuh_rules_by_detection(xml_text):
    """Map PHL-D-xxx to its Wazuh rules (id, level, description), from the comment that opens each block."""
    out, current = {}, None
    for m in re.finditer(r"<!--\s*(PHL-D-\d{3})|<rule id=\"(\d+)\" level=\"(\d+)\"[^>]*>(.*?)</rule>", xml_text, re.S):
        if m.group(1):
            current = m.group(1)
            continue
        if current:
            desc = re.search(r"<description>(.*?)</description>", m.group(4), re.S)
            out.setdefault(current, []).append((m.group(2), int(m.group(3)), desc.group(1).strip() if desc else ""))
    return out


def sample_counts(sample_dir):
    """PHL-D-xxx -> (files, attack samples, benign samples) from lab/samples/phl-d-xxx*.jsonl."""
    out = {}
    for f in sorted(pathlib.Path(sample_dir).glob("phl-d-*.jsonl")):
        did = "PHL-D-" + f.stem.split("-")[2]
        rows = [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]
        files, p, b = out.get(did, ([], 0, 0))
        pos = sum(1 for r in rows if r.get("expect"))
        out[did] = (files + [f.name], p + pos, b + len(rows) - pos)
    return out


def detection_page(d, ctx=None, lab=None, lang="en"):
    l, c = L[lang], _ctx(ctx)
    lab = lab or {}
    ds = {x["id"]: x["name"] for x in c["data_sources"]}
    out = [f"# {d['id']}: {d['name']}", ""]
    if lang != "en" and l["data_note"]:
        out += [l["data_note"], ""]
    try:
        desc = (yaml.safe_load(d.get("logic") or "") or {}).get("description")
    except yaml.YAMLError:
        desc = None
    if desc:
        out += [f'<p class="phl-lede">{_cell(_first_sentences(desc))}</p>', ""]
    counts = lab.get("samples", {}).get(d["id"])
    if counts:
        files, p, b = counts
        links = ", ".join(f"[`{f}`]({REPO_BLOB}lab/samples/{f})" for f in files)
        out += [f'!!! success "{l["validated"]}"', "    " + l["validated_body"].format(n=p + b, p=p, b=b, links=links), ""]
    if _present(d.get("techniques")):
        out.append(f"**{l['covers']}:** " + ", ".join(_tech_link(x, "../") for x in d["techniques"]) + "  ")
    if _present(d.get("data_sources")):
        out.append(f"**{l['telemetry']}:** " + ", ".join(f"{x} {ds.get(x, '')}".strip() for x in d["data_sources"]))
    rules = lab.get("rules", {}).get(d["id"])
    if rules:
        out += ["", f"## {l['wazuh']}", "", f"| {l['rule']} | {l['level']} | {l['fires']} |", "|---|---|---|"]
        out += [f"| {rid} | {lvl} | {_cell(desc_) or '-'} |" for rid, lvl, desc_ in rules]
        out += ["", f"[`rules/wazuh/phlipped_rules.xml`]({REPO_BLOB}rules/wazuh/phlipped_rules.xml)"]
    if _present(d.get("logic")):
        out += ["", f"## {l['logic']}", "", "```yaml", d["logic"].rstrip("\n"), "```"]
    if _present(d.get("false_positives")):
        out += ["", f"## {l['fps']}", "", _bullets(d["false_positives"])]
    return "\n".join(out) + "\n"


def mitigation_page(m, ctx=None, mappings=None, lang="en"):
    l, c = L[lang], _ctx(ctx)
    names = {t["id"]: t["name"] for t in ctx.get("techniques", [])} if ctx else {}
    out = [f"# {m['id']}: {m['name']}", ""]
    if lang != "en" and l["data_note"]:
        out += [l["data_note"], ""]
    if _present(m.get("description")):
        out += [f'<p class="phl-lede">{_cell(m["description"])}</p>', ""]
    facts = []
    if _present(m.get("phase")):
        facts.append(f"**{l['phase']}:** {PHASE[lang].get(m['phase'], m['phase'])}")
    if m.get("cost_eur") is not None:
        facts.append(f"**{l['indicative_cost']}:** {m['cost_eur']} EUR")
    if m.get("effort_hours") is not None:
        facts.append(f"**{l['effort']}:** {m['effort_hours']} {l['hours']}")
    if facts:
        out += [" · ".join(facts), ""]
    if _present(m.get("techniques")):
        out += [f"**{l['addresses']}:**", ""]
        out += [f"- {_tech_link(x, '../')} {names.get(x, '')}".rstrip() for x in m["techniques"]]
    rows = [r for r in (mappings or []) if r["subject_id"] == m["id"] and r["framework"] in COMPLIANCE]
    if rows:
        out += ["", f"## {l['controls']}", "", f"| {l['framework']} | {l['control']} | {l['why']} |", "|---|---|---|"]
        out += [f"| {FRAMEWORK_LABELS[r['framework']]} | {_cell(r['external_id'])} | {_cell(r.get('rationale', ''))} |"
                for r in sorted(rows, key=lambda r: (r["framework"], r["external_id"]))]
    return "\n".join(out) + "\n"


def matrix_table(tactics, techniques, lang="en"):
    l = L[lang]
    cols = sorted(tactics, key=lambda x: x["order"])
    out = [f"| {l['technique']} | " + " | ".join(_cell(c["name"]) for c in cols) + " |",
           "|---|" + ":---:|" * len(cols)]
    for t in sorted(techniques, key=lambda x: x["id"]):
        marks = ["●" if c["id"] in t.get("tactics", []) else "" for c in cols]
        out.append(f"| {_tech_link(t['id'])} {_cell(t['name'])} | " + " | ".join(marks) + " |")
    if any(c.get("short_description") for c in cols):
        out += ["", f"## {l['tactic_defs']}", ""]
        out += [f"- **{c['name']}:** {c['short_description']}" for c in cols if c.get("short_description")]
    return "\n".join(out) + "\n"


def mappings_table(matrix, names=None, lang="en"):
    l, names = L[lang], names or {}
    techs = sorted(s for s in matrix if s.startswith("PHL-T-"))
    others = sorted(s for s in matrix if not s.startswith("PHL-T-"))
    out = []
    if techs:
        out += [f"## {l['map_t']}", "", f"| {l['technique']} | ATT&CK | D3FEND |", "|---|---|---|"]
        for s in techs:
            out.append(f"| {_named(s, names)} | "
                       f"{', '.join(attack_link(x) for x in matrix[s].get('attack', []))} | {', '.join(matrix[s].get('d3fend', []))} |")
    if others:
        fws = [fw for fw in ("attack", "d3fend", *COMPLIANCE) if any(fw in matrix[s] for s in others)]
        out += ["", f"## {l['map_m']}", "", f"| {l['mitigation']} | " + " | ".join(FRAMEWORK_LABELS[f] for f in fws) + " |",
                "|---|" + "---|" * len(fws)]
        for s in others:
            out.append(f"| {_named(s, names)} | "
                       + " | ".join(", ".join(matrix[s].get(f, [])) for f in fws) + " |")
    return "\n".join(out).lstrip("\n") + "\n"


def rationale_table(rows, lang="en"):
    """One line per compliance relation with the clause it rests on."""
    l = L[lang]
    out = [f"| {l['subject']} | {l['framework']} | {l['control']} | {l['why']} |", "|---|---|---|---|"]
    for r in rows:
        if r.get("rationale"):
            out.append(f"| {_subject_link(r['subject_id'])} | {FRAMEWORK_LABELS.get(r['framework'], r['framework'])} "
                       f"| {_cell(r['external_id'])} | {_cell(r['rationale'])} |")
    return "\n".join(out) + "\n"


def catalog_index(techniques, ctx=None, lang="en"):
    l, c = L[lang], _ctx(ctx)
    out = [f"# {l['cat_title']}", "", l["cat_intro"], "",
           f"| {l['id']} | {l['name']} | {l['layer_col']} | {l['severity']} | {l['detection_col']} | {l['mitigations_col']} |",
           "|---|---|:---:|:---:|---|:---:|"]
    for t in sorted(techniques, key=lambda x: x["id"]):
        dets = [d["id"] for d in c["detections"] if t["id"] in d.get("techniques", [])]
        nmit = sum(1 for m in c["mitigations"] if t["id"] in m.get("techniques", []))
        sev = f"{t['severity']:.1f}" if t.get("severity") is not None else ""
        det = ", ".join(f"[{x}](../detections/{x}.md)" for x in dets) or "-"
        out.append(f"| [{t['id']}]({t['id']}.md) | {_cell(t['name'])} | {t.get('entry_layer', '')} | {sev} | {det} | {nmit} |")
    return "\n".join(out) + "\n"


def _index(title, intro, items, lang, extra=None):
    l = L[lang]
    head = f"| {l['id']} | {l['name']} | {l['techniques']} |" + (f" {extra[0]} |" if extra else "")
    out = [f"# {title}", "", intro, "", head, "|---|---|---|" + ("---|" if extra else "")]
    for i in items:
        row = (f"| [{i['id']}]({i['id']}.md) | {_cell(i['name'])} | "
               + ", ".join(_tech_link(t, "../") for t in i.get("techniques", [])) + " |")
        out.append(row + (f" {extra[1](i)} |" if extra else ""))
    return "\n".join(out) + "\n"


def detection_index(detections, lang="en"):
    l = L[lang]
    return _index(l["det_title"], l["det_intro"], sorted(detections, key=lambda x: x["id"]), lang)


def mitigation_index(mitigations, lang="en"):
    l = L[lang]
    return _index(l["mit_title"], l["mit_intro"], sorted(mitigations, key=lambda x: x["id"]), lang,
                  extra=(l["phase"], lambda m: PHASE[lang].get(m.get("phase"), m.get("phase", ""))))


def generate(root, docs_dir):
    """Write every generated page into docs_dir; files whose content is unchanged are left alone."""
    root, docs = pathlib.Path(root), pathlib.Path(docs_dir)
    data = json.loads((root / "phlipped.json").read_text(encoding="utf-8"))
    matrix = data["mappings_matrix"]
    ctx = {k: data[k] for k in ("detections", "mitigations", "data_sources", "tactics", "techniques")}
    lab = {"rules": wazuh_rules_by_detection((root / "rules/wazuh/phlipped_rules.xml").read_text(encoding="utf-8")),
           "samples": sample_counts(root / "lab/samples")}
    names = {x["id"]: x["name"] for x in data["techniques"] + data["mitigations"]}

    def write(rel, text):
        p = docs / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            p.write_text(text, encoding="utf-8")

    for lang, sfx in LANGS.items():
        l = L[lang]
        for t in data["techniques"]:
            write(f"techniques/{t['id']}{sfx}.md", technique_page(t, matrix, ctx, lang))
        for d in data["detections"]:
            write(f"detections/{d['id']}{sfx}.md", detection_page(d, ctx, lab, lang))
        for m in data["mitigations"]:
            write(f"mitigations/{m['id']}{sfx}.md", mitigation_page(m, ctx, data["mappings"], lang))
        write(f"techniques/index{sfx}.md", catalog_index(data["techniques"], ctx, lang))
        write(f"detections/index{sfx}.md", detection_index(data["detections"], lang))
        write(f"mitigations/index{sfx}.md", mitigation_index(data["mitigations"], lang))
        write(f"matrix{sfx}.md", f"# {l['matrix_title']}\n\n{l['matrix_intro']}\n\n"
              + matrix_table(data["tactics"], data["techniques"], lang))
        write(f"mappings{sfx}.md", f"# {l['map_title']}\n\n{l['map_intro']}\n\n" + mappings_table(matrix, names, lang)
              + f"\n## {l['why_title']}\n\n" + rationale_table(data["mappings"], lang))
    # literate-nav sources, one per section, titles in english (the i18n plugin translates "Overview")
    for section, items in (("techniques", data["techniques"]), ("detections", data["detections"]),
                           ("mitigations", data["mitigations"])):
        lines = ["* [Overview](index.md)\n"] + [f"* [{i['id']}: {i['name']}]({i['id']}.md)\n"
                                                for i in sorted(items, key=lambda x: x["id"])]
        write(f"{section}/SUMMARY.md", "".join(lines))
