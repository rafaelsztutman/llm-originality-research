"""Surprisal: how unexpected a text is to an open-weight model.

Mean negative log-probability per token (in nats) of the text, given the task
as context. The scorer is from a different model family than the generators,
so it measures surprise to an independent reader rather than self-surprise.

Two limits, both measured on the known-answer set (see framework.md):
- Word salad scores highest of all, so read it only together with the value gate.
- It is sensitive to wording: rewording one idea can move the score as much as
  the gap between cliches and unusual ideas. Use it to compare groups of
  answers, not to rank single answers.

Do not run this while a large Ollama model is loaded: on a 32 GB machine the
two together push the system into swap.
"""
from __future__ import annotations

import functools

SCORER = "mlx-community/Llama-3.2-3B-Instruct-4bit"


@functools.lru_cache(maxsize=1)
def _scorer():
    from mlx_lm import load

    return load(SCORER)


def surprisal(context: str, text: str) -> float:
    """Mean nats per token of `text` when it follows `context`."""
    import mlx.core as mx

    model, tok = _scorer()
    ctx_ids = tok.encode(context)
    txt_ids = tok.encode(text, add_special_tokens=False)
    ids = mx.array([ctx_ids + txt_ids])
    logits = model(ids)[0]
    logp = logits - mx.logsumexp(logits, axis=-1, keepdims=True)
    # the token at position i is predicted by the output at position i - 1
    n = len(ctx_ids)
    targets = ids[0, n:]
    picked = mx.take_along_axis(logp[n - 1 : -1], targets[:, None], axis=-1)
    return float(-picked.mean())


def task_context(brief: str) -> str:
    return f"Task: {brief}\nAnswer:"


def answer_surprisal(brief: str, answer: str) -> float:
    return surprisal(task_context(brief), " " + answer.strip())
