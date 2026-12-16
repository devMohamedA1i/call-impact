import json

from graph_call_impact import impact_ranking, impact_report, shortest_impact_path
from graph_call_impact.cli import main

EDGES = [["api", "svc"], ["svc", "db"], ["worker", "svc"], ["ui", "api"]]


def test_transitive_impact_levels():
    report = impact_report(EDGES, ["db"])
    assert report["affected"] == {"db": 0, "svc": 1, "api": 2, "worker": 2, "ui": 3}
    assert report["affected_count"] == 4
    assert report["levels"]["1"] == ["svc"]


def test_ranking_and_depth_cap():
    ranking = impact_ranking(EDGES)
    assert ranking[0]["node"] == "db"
    capped = impact_report(EDGES, ["db"], max_depth=1)
    assert set(capped["affected"]) == {"db", "svc"}
    assert shortest_impact_path(EDGES, "db", "ui")["path_length"] == 3


def test_cli(capsys):
    assert main(["--changed", "db", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["affected_count"] == 4
