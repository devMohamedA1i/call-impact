"""Blast-radius impact analysis."""

from .core import build_reverse_index, impact_ranking, impact_report, shortest_impact_path

__version__ = "0.1.0"
__all__ = [
    "build_reverse_index",
    "impact_ranking",
    "impact_report",
    "shortest_impact_path",
]
