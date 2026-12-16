"""Transitive blast-radius (impact) analysis over call/dependency graphs."""

from __future__ import annotations

from collections import deque


def build_reverse_index(edges):
    """edges: [[caller, callee]] -> {callee: [callers]}"""
    reverse = {}
    nodes = set()
    for edge in edges or []:
        src, dst = str(edge[0]), str(edge[1])
        nodes.update({src, dst})
        reverse.setdefault(dst, []).append(src)
    return reverse, nodes


def _reach(adjacency, start, max_depth=None):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if max_depth is not None and dist[node] >= max_depth:
            continue
        for nxt in adjacency.get(node, []):
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def impact_report(edges, changed, max_depth=None):
    reverse, nodes = build_reverse_index(edges)
    changed = [str(c) for c in changed or []]
    affected = {}
    for node in changed:
        dist = _reach(reverse, node, max_depth=max_depth)
        for hit, level in dist.items():
            affected[hit] = min(level, affected.get(hit, level))
    unknown = [c for c in changed if c not in nodes]
    by_depth = {}
    for node, level in affected.items():
        by_depth.setdefault(level, []).append(node)
    return {
        "changed": changed,
        "affected": dict(sorted(affected.items(), key=lambda kv: (kv[1], kv[0]))),
        "affected_count": len(affected) - len(set(changed)),
        "levels": {str(k): sorted(v) for k, v in sorted(by_depth.items())},
        "unknown": unknown,
        "critical": sorted(affected, key=lambda n: (-affected[n], n))[:5],
    }


def impact_ranking(edges):
    reverse, nodes = build_reverse_index(edges)
    ranking = []
    for node in sorted(nodes):
        dist = _reach(reverse, node)
        ranking.append({"node": node, "transitive_dependents": len(dist) - 1})
    ranking.sort(key=lambda r: (-r["transitive_dependents"], r["node"]))
    return ranking


def shortest_impact_path(edges, changed, target):
    reverse, _nodes = build_reverse_index(edges)
    dist = _reach(reverse, str(changed))
    if str(target) not in dist:
        return None
    return {"path_length": dist[str(target)], "depth": dist[str(target)]}
