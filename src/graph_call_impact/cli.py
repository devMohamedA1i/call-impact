"""CLI for graph-call-impact."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import impact_ranking, impact_report


def build_parser():
    p = argparse.ArgumentParser(
        prog="graph-call-impact", description="Blast-radius analysis for changed nodes."
    )
    p.add_argument("graph", nargs="?", type=Path, default=None)
    p.add_argument("--changed", nargs="+", default=["db"])
    p.add_argument("--max-depth", type=int, default=None)
    p.add_argument("--ranking", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


DEMO_EDGES = [["api", "svc"], ["svc", "db"], ["worker", "svc"], ["ui", "api"]]


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.graph:
            data = json.loads(args.graph.read_text(encoding="utf-8"))
            edges = data.get("edges", [])
        else:
            edges = DEMO_EDGES
        if args.ranking:
            result = {"ranking": impact_ranking(edges)}
        else:
            result = impact_report(edges, args.changed, max_depth=args.max_depth)
        print(json.dumps(result, indent=2) if args.json else result)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
