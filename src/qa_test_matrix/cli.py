"""CLI for qa-test-matrix."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import generate_pairwise, verify_coverage


def build_parser():
    p = argparse.ArgumentParser(
        prog="qa-test-matrix", description="Generate pairwise test matrices."
    )
    p.add_argument(
        "--params",
        type=Path,
        default=None,
        help="JSON {param: [values]} (demo parameters if omitted)",
    )
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


DEMO_PARAMS = {
    "browser": ["chrome", "firefox", "safari"],
    "os": ["linux", "windows", "macos"],
    "network": ["fast", "slow"],
    "theme": ["light", "dark"],
}


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        params = json.loads(args.params.read_text(encoding="utf-8")) if args.params else DEMO_PARAMS
        rows = generate_pairwise(params, seed=args.seed)
        coverage = verify_coverage(params, rows)
        result = {"rows": rows, "count": len(rows), "coverage": coverage}
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"rows={len(rows)} covered={coverage['covered_pairs']}/"
            f"{coverage['required_pairs']}"
        )
        return 0 if coverage["ok"] else 1
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
