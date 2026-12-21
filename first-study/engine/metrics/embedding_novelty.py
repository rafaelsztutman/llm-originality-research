"""Novelty as distance in embedding space from a pool of default answers.

default distance:   pool = the same model's plain answers to the same task
consensus distance: pool = every tested model's plain answers to the same task
known distance:     pool = a wider list of known ideas for the task (engine/known.py)
"""
from __future__ import annotations

import numpy as np

# An idea counts as known if even one known idea is close to it, so known
# distance looks at the single nearest pool item.
KNOWN_K = 1


def knn_distance(x: np.ndarray, pool: np.ndarray, k: int = 3) -> float:
    """Mean cosine distance from x to its k nearest rows of pool (unit vectors)."""
    if len(pool) == 0:
        return float("nan")
    d = 1.0 - pool @ x
    return float(np.sort(d)[: min(k, len(d))].mean())
