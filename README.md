# graph-call-impact

Transitive blast-radius calculator estimating affected callers from any changed component, with depth levels and a risk ranking. Written in Python for graph algorithms, solvers, and knowledge graphs, it runs locally and its test suite is fully testable offline.

## Problem

Changing a leaf service can break everything above it. This analyzer inverts the call graph and reports who is affected, how deep, and who matters most.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Impact of changing db:

```bash
graph-call-impact --changed db --json
```

3. Full risk ranking:

```bash
graph-call-impact --ranking --json
```

## Architecture

Edges [caller, callee] invert to callee→callers; BFS from changed nodes yields minimum depth per affected node. The ranking scores every node by transitive dependent count.

## Usage

```python
from graph_call_impact import impact_report

print(impact_report(edges, ["db"])["affected_count"])
```

CLI flags: optional positional `graph`, `--changed NODES...`, `--max-depth`, `--ranking`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
