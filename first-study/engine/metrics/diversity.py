"""Diversity of a set of answers: are they varied, or one idea repeated?"""
from __future__ import annotations

import numpy as np


def mean_pairwise_distance(E: np.ndarray) -> float:
    n = len(E)
    if n < 2:
        return float("nan")
    d = 1.0 - E @ E.T
    return float(d[np.triu_indices(n, k=1)].mean())


def cluster_count(E: np.ndarray, threshold: float) -> int:
    """Greedy leader clustering: an answer joins the first cluster whose leader
    is within `threshold` cosine distance, otherwise it starts a new one."""
    leaders: list[np.ndarray] = []
    for v in E:
        if not any(1.0 - float(l @ v) < threshold for l in leaders):
            leaders.append(v)
    return len(leaders)
