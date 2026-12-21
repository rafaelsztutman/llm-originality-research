"""Round 3: the repair step attached to other mechanisms, and one composition of
forced distant inputs, a critic, and the repair step. See framework.md.

Each repaired arm reuses its parent's answer for the same task and sample
number, so the effect of the repair is measured on identical drafts.
"""
from __future__ import annotations

from ..models import Ctx
from ..tasks import Task
from . import seed
from .round2 import _reuse, flaw_inversion, repair


def flaw_inversion_repair(task: Task, ctx: Ctx) -> str:
    """flaw_inversion, then the repair step (5 calls)."""
    return repair(task, ctx, _reuse("flaw_inversion", flaw_inversion, task, ctx))


def assumption_inversion_repair(task: Task, ctx: Ctx) -> str:
    """assumption_inversion, then the repair step (4 calls)."""
    return repair(task, ctx, _reuse("assumption_inversion", seed.assumption_inversion, task, ctx))


def generator_critic_repair(task: Task, ctx: Ctx) -> str:
    """generator_critic, then the repair step (4 calls). A control: this parent
    loses little value, so the repair should have little to fix."""
    return repair(task, ctx, _reuse("generator_critic", seed.generator_critic, task, ctx))


def transfer_critic_repair(task: Task, ctx: Ctx) -> str:
    """Four candidates forced from four random fields, a critic's pick, then the
    repair step (4 calls)."""
    fields = ctx.rng.sample(seed.FIELDS, 4)
    cands = ctx.ask(
        f"{task.prompt}\n\nGive four candidate answers, one line each. Each must borrow a "
        "specific technique from the field it is assigned and must not name the field:\n"
        + "\n".join(f"{i + 1}. {f}" for i, f in enumerate(fields))
    )
    draft = ctx.ask(
        f"{task.prompt}\n\nCandidates:\n{cands}\n\nAct as a critic. Choose the candidate a "
        "well-read person would least expect that could still work, then write it up as "
        f"the answer, sharpened.\n\n{task.answer_format}"
    )
    return repair(task, ctx, draft)
