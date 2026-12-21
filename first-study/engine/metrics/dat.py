"""Divergent Association Task score: mean pairwise distance between words, x100.

The published human norms use GloVe vectors, so scores here (computed with the
local embedding model) are only comparable with each other, not with the norms.
"""
from __future__ import annotations

from ..models import embed
from .diversity import mean_pairwise_distance


def dat_score(words: list[str]) -> float:
    return 100.0 * mean_pairwise_distance(embed([w.strip().lower() for w in words]))
