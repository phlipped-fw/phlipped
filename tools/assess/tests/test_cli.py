import json

from click.testing import CliRunner

from phlipped_assess.cli import cli, load_items


def test_load_items_reads_assessment_from_built_artifact(data_path):
    items = load_items(data_path)
    assert [i.id for i in items] == [f"PSPS-{n:03d}" for n in range(1, 11)]
    assert all(i.probes for i in items)
    assert items[0].probes == ["PHL-T-001"]


def test_list_items_uses_data_option(data_path):
    r = CliRunner().invoke(cli, ["list-items", "--data", str(data_path)])
    assert r.exit_code == 0, r.output
    assert "PSPS-001" in r.output and "PSPS-006" in r.output


def test_report_command_writes_html(tmp_path, data_path):
    answers = tmp_path / "a.yml"
    answers.write_text("PSPS-001: false\nPSPS-002: true\n")
    assessment = tmp_path / "assessment.json"

    runner = CliRunner()
    r = runner.invoke(cli, ["run", "--data", str(data_path), "--answers", str(answers), "--out", str(assessment)])
    assert r.exit_code == 0, r.output
    assert assessment.exists()

    out = tmp_path / "report.html"
    r2 = runner.invoke(cli, ["report", "--data", str(data_path), "--in", str(assessment), "--out", str(out)])
    assert r2.exit_code == 0, r2.output

    html = out.read_text()
    assert "/ 100" in html
    # PSPS-001 was answered 'no' so it is a gap and must appear, linked to its technique
    assert "PSPS-001" in html
    assert "/techniques/PHL-T-001.html" in html


def test_score_is_weighted_from_built_items(tmp_path, data_path):
    answers = tmp_path / "a.yml"
    answers.write_text("PSPS-001: true\n")
    out = tmp_path / "assessment.json"
    r = CliRunner().invoke(cli, ["run", "--data", str(data_path), "--answers", str(answers), "--out", str(out)])
    assert r.exit_code == 0, r.output
    items = load_items(data_path)
    expected = round(100 * 9 / sum(i.weight for i in items), 1)
    assert json.loads(out.read_text())["psps"] == expected


def test_missing_data_file_is_a_clear_error(tmp_path):
    r = CliRunner().invoke(cli, ["list-items", "--data", str(tmp_path / "nope.json")])
    assert r.exit_code != 0
    assert "build" in r.output


def _run(tmp_path, data_path, answers_text):
    a = tmp_path / "a.yml"
    a.write_text(answers_text)
    return CliRunner().invoke(cli, ["run", "--data", str(data_path), "--answers", str(a), "--out", str(tmp_path / "o.json")])


def test_quoted_no_is_rejected_not_scored_as_yes(tmp_path, data_path):
    r = _run(tmp_path, data_path, 'PSPS-001: "no"\n')
    assert r.exit_code != 0 and "true or false" in r.output


def test_non_mapping_answers_are_a_clear_error(tmp_path, data_path):
    r = _run(tmp_path, data_path, "- PSPS-001\n")
    assert r.exit_code != 0 and "mapping" in r.output


def test_python_yaml_tags_are_refused(tmp_path, data_path):
    r = _run(tmp_path, data_path, '!!python/object/apply:os.system ["echo pwned"]\n')
    assert r.exit_code != 0 and "not valid YAML" in r.output


def test_report_recomputes_score_instead_of_trusting_the_file(tmp_path, data_path):
    fake = tmp_path / "assessment.json"
    fake.write_text(json.dumps({"psps": 100, "answers": {}}))
    out = tmp_path / "r.html"
    r = CliRunner().invoke(cli, ["report", "--data", str(data_path), "--in", str(fake), "--out", str(out)])
    assert r.exit_code == 0, r.output
    assert "100 / 100" not in out.read_text()


def test_report_escapes_html_in_base_url(tmp_path, data_path):
    a = tmp_path / "assessment.json"
    a.write_text(json.dumps({"answers": {}}))
    out = tmp_path / "r.html"
    r = CliRunner().invoke(cli, ["report", "--data", str(data_path), "--in", str(a), "--out", str(out), "--base-url", '"><script>alert(1)</script>'])
    assert r.exit_code == 0, r.output
    assert "<script>alert(1)</script>" not in out.read_text()


def test_every_technique_is_probed(data_path):
    # each technique has at least one question, so no attack class is invisible to the score
    import json
    techs = {t["id"] for t in json.loads(data_path.read_text())["technique"]}
    probed = {p for i in load_items(data_path) for p in i.probes}
    assert techs <= probed, techs - probed
