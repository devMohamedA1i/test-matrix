# qa-test-matrix

Pairwise (all-pairs) combinatorial test-case generator shrinking huge parameter grids with verified coverage. A Python package for property testing, fuzzing, and load simulation that runs locally, with a test suite designed to pass completely offline.

## Problem

Exhaustive grids explode combinatorially, yet most faults involve pairs. This generator builds a covering array greedily and proves every pair appears.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Generate the demo matrix:

```bash
qa-test-matrix --json
```

3. Custom parameters:

```bash
qa-test-matrix --params params.json --seed 7
```

## Architecture

Generation seeds each row from the first uncovered pair, completes remaining parameters greedily by uncovered-pair gain, and repeats until coverage is complete or the row cap hits. Single-parameter spaces yield no pairs by definition.

## Usage

```python
from qa_test_matrix import generate_pairwise, verify_coverage

rows = generate_pairwise(params)
print(verify_coverage(params, rows)["ok"])
```

CLI flags: `--params PATH`, `--seed`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
