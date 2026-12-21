"""Round 2 candidates: four distilled from the engine's own proposals, one from
the round 1 analysis. See framework.md for where each came from.

Three of them start from a plain answer. They reuse the baseline's plain answer
for the same task and sample number, and constraint_repair reuses
distant_transfer's answer the same way, so each result can be compared with the
exact answer it started from.
"""
from __future__ import annotations

from ..models import Ctx, stable_seed
from ..tasks import Task
from . import seed


def _reuse(name: str, fn, task: Task, ctx: Ctx) -> str:
    """Run an earlier mechanism with the seed it had in its own arm (a cache hit
    when that arm has been run), counting its calls against this one."""
    # the sample number is passed down so that a reused arm which itself reuses
    # another (flaw_inversion -> baseline) picks the same answers it did in its own run
    inner = Ctx(ctx.client, stable_seed(task.id, name, ctx.sample), ctx.temperature, ctx.sample)
    out = fn(task, inner)
    ctx.calls += inner.calls
    ctx.trace += inner.trace
    return out


def stress_rewrite(task: Task, ctx: Ctx) -> str:
    """Plain answer, where it would fail, then a new answer built around that (3 calls)."""
    plain = _reuse("baseline", seed.baseline, task, ctx)
    fails = ctx.ask(
        f"{task.prompt}\n\nProposed answer: {plain}\n\nName the three points where this "
        "would most likely fail in practice. One line each, numbered."
    )
    return ctx.ask(
        f"{task.prompt}\n\nA first answer:\n{plain}\n\nWhere it would fail:\n{fails}\n\n"
        "Give a different answer that is built from the start so these failures cannot "
        f"happen. Do not patch the first answer.\n\n{task.answer_format}"
    )


def flaw_inversion(task: Task, ctx: Ctx) -> str:
    """Plain answer, its worst flaw, then a redesign with the flaw as the feature (3 calls)."""
    plain = _reuse("baseline", seed.baseline, task, ctx)
    flaw = ctx.ask(
        f"{task.prompt}\n\nProposed answer: {plain}\n\nName its single most serious flaw "
        "in one sentence.",
        max_tokens=80,
    )
    return ctx.ask(
        f"{task.prompt}\n\nA first answer:\n{plain}\n\nIts most serious flaw: {flaw}\n\n"
        "Redesign the answer so that this flaw becomes the central feature that makes it "
        f"work.\n\n{task.answer_format}"
    )


def remove_keystone(task: Task, ctx: Ctx) -> str:
    """Plain answer, the element it leans on most, then an answer without it (3 calls)."""
    plain = _reuse("baseline", seed.baseline, task, ctx)
    key = ctx.ask(
        f"{task.prompt}\n\nProposed answer: {plain}\n\nName the one element this answer "
        "depends on most. A few words only.",
        max_tokens=30,
    )
    return ctx.ask(
        f"{task.prompt}\n\nThe usual answer depends on: {key}\n\nThat is unavailable. Give "
        f"an answer that uses neither it nor a substitute for it.\n\n{task.answer_format}"
    )


def need_first_transfer(task: Task, ctx: Ctx) -> str:
    """The underlying need, how three unrelated settings met it, the shared principle,
    then an answer built on that principle (3 calls)."""
    sources = ctx.ask(
        f"{task.prompt}\n\nFirst state, in one sentence, the underlying need behind this. "
        "Then name three settings that met that same need in very different ways, each "
        "from a different century, culture or trade, and say in one line how each did it. "
        "Do not answer the request yet."
    )
    principle = ctx.ask(
        f"{sources}\n\nState in one sentence the principle these three share that a "
        "modern answer would normally overlook.",
        max_tokens=80,
    )
    return ctx.ask(
        f"{task.prompt}\n\nBuild your answer on this principle: {principle}\n\nThe answer "
        "must meet every constraint in the request. Do not mention the settings the "
        f"principle came from.\n\n{task.answer_format}"
    )


def repair(task: Task, ctx: Ctx, draft: str) -> str:
    """The add-on step: check a draft against the brief's constraints, then rewrite (2 calls)."""
    check = ctx.ask(
        f"Request: {task.prompt}\n\nAnswer: {draft}\n\nList every constraint the request "
        "imposes, stated or implied. For each, say in one line whether the answer meets it."
    )
    return ctx.ask(
        f"{task.prompt}\n\nA draft answer:\n{draft}\n\nCheck against the request:\n{check}\n\n"
        "Rewrite the draft so that every constraint is met. Keep what is unusual about "
        f"it; change only what breaks the request.\n\n{task.answer_format}"
    )


def constraint_repair(task: Task, ctx: Ctx) -> str:
    """distant_transfer, then the repair step (4 calls)."""
    return repair(task, ctx, _reuse("distant_transfer", seed.distant_transfer, task, ctx))
