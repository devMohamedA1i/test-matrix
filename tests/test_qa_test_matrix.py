import json

from qa_test_matrix import all_pairs, generate_pairwise, verify_coverage
from qa_test_matrix.cli import main

PARAMS = {"os": ["linux", "win"], "browser": ["chrome", "ff"], "net": ["fast", "slow"]}


def test_pairwise_coverage():
    rows = generate_pairwise(PARAMS, seed=1)
    report = verify_coverage(PARAMS, rows)
    assert report["ok"] is True
    # full grid is 8; pairwise must be strictly smaller
    assert len(rows) < 8
    for row in rows:
        assert set(row) == set(PARAMS)


def test_single_param_edge():
    assert generate_pairwise({"only": [1, 2]}) == []
    assert all_pairs({"a": [1], "b": [2, 3]}) == {("a", 1, "b", 2), ("a", 1, "b", 3)}


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["coverage"]["ok"] is True
