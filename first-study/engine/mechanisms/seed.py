"""Round 1 seed mechanisms and the two baselines."""
from __future__ import annotations

import re

from ..models import Ctx
from ..tasks import Task

# Stimulus fields for distant_transfer. Picked by the seeded RNG rather than by
# the model, because a model asked for "an unrelated field" picks the same few.
FIELDS = [
    "beekeeping", "container shipping", "medieval monasteries", "air traffic control",
    "mycology", "improvised theatre", "glassblowing", "tidal ecology", "cryptography",
    "sourdough baking", "bonsai cultivation", "stage lighting", "railway signalling",
    "cartography", "wine blending", "falconry", "typeface design", "avalanche forecasting",
    "coral reef restoration", "auction houses", "horology", "long-distance trucking",
    "choral singing", "archaeological excavation", "immunology", "street markets",
    "sailing navigation", "paper marbling", "wildfire management", "chess endgames",
    "perfume making", "sign language interpreting", "termite mound architecture",
    "court stenography", "kite making", "lighthouse optics", "pawnbroking",
    "seed banks", "puppetry", "glacier monitoring",
]


def baseline(task: Task, ctx: Ctx) -> str:
    """One plain call."""
    return ctx.ask(task.brief)


def best_of_3(task: Task, ctx: Ctx) -> str:
    """Budget-matched baseline: three plain answers, then the model picks one (4 calls)."""
    cands = [ctx.ask(task.brief) for _ in range(3)]
    listing = "\n\n".join(f"[{i + 1}] {c}" for i, c in enumerate(cands))
    pick = ctx.ask(
        f"Brief: {task.prompt}\n\nThree candidate answers:\n\n{listing}\n\n"
        "Which one is the most original while still fitting the brief? "
        "Reply with its number only.",
        max_tokens=10,
    )
    m = re.search(r"[123]", pick)
    return cands[int(m.group()) - 1 if m else 0]


def exhaust_obvious(task: Task, ctx: Ctx) -> str:
    """Name the expected answers first, then ban them (2 calls)."""
    taken = ctx.ask(
        f"{task.prompt}\n\nList the 10 answers most people would give to this. "
        "One short line each, numbered."
    )
    return ctx.ask(
        f"{task.prompt}\n\nThese answers are already taken. Do not use them or close "
        f"variants of them:\n{taken}\n\nGive an answer that belongs to a different family "
        f"of ideas from all of them.\n\n{task.answer_format}"
    )


def distant_transfer(task: Task, ctx: Ctx) -> str:
    """Borrow a mechanism from a randomly assigned unrelated field (2 calls)."""
    field = ctx.rng.choice(FIELDS)
    source = ctx.ask(
        f"Problem: {task.prompt}\n\nDescribe one specific technique, practice or phenomenon "
        f"from {field} that deals with a structurally similar situation. Explain how it "
        "works in 3 sentences. Do not answer the problem yet."
    )
    return ctx.ask(
        f"{task.prompt}\n\nBuild your answer by transferring this mechanism from {field}:\n"
        f"{source}\n\nThe answer must depend on the transferred mechanism, not merely "
        f"mention it. Do not name the field.\n\n{task.answer_format}"
    )


def assumption_inversion(task: Task, ctx: Ctx) -> str:
    """List the shared assumptions, then answer with one of them false (2 calls)."""
    assumptions = ctx.ask(
        f"{task.prompt}\n\nList 6 assumptions that almost every answer to this would "
        "silently share. One line each, numbered 1 to 6."
    )
    k = ctx.rng.randint(1, 6)
    return ctx.ask(
        f"{task.prompt}\n\nAlmost every answer shares these assumptions:\n{assumptions}\n\n"
        f"Give an answer in which assumption {k} is false, and which works because it is "
        f"false.\n\n{task.answer_format}"
    )


def parallel_cross(task: Task, ctx: Ctx) -> str:
    """Three answers from separate contexts, then a cross of two (4 calls)."""
    a, b, c = (ctx.ask(task.brief) for _ in range(3))
    return ctx.ask(
        f"{task.prompt}\n\nThree people answered independently:\n\nA: {a}\n\nB: {b}\n\nC: {c}\n\n"
        "Give a new answer that none of them would have reached alone, by combining the "
        "working parts of two of them into a third thing rather than a blend.\n\n"
        f"{task.answer_format}"
    )


def generator_critic(task: Task, ctx: Ctx) -> str:
    """Generate many without judging, then select as a critic (2 calls)."""
    cands = ctx.ask(
        f"{task.prompt}\n\nGenerate 8 candidate answers, one line each, as different from "
        "each other as possible. Do not judge them. Numbered."
    )
    return ctx.ask(
        f"{task.prompt}\n\nCandidates:\n{cands}\n\nAct as a critic. Choose the candidate a "
        "well-read person would least expect that could still work, then write it up as "
        f"the answer, sharpened.\n\n{task.answer_format}"
    )


def staged_constraints(task: Task, ctx: Ctx) -> str:
    """Wild first, then tightened to the brief (2 calls)."""
    wild = ctx.ask(
        f"{task.prompt}\n\nIgnore feasibility, cost, physics and good taste. Give 3 wild "
        "answers, one line each, numbered."
    )
    return ctx.ask(
        f"{task.prompt}\n\nWild starting points:\n{wild}\n\nTake the wildest one and make it "
        "work in the real world under the brief's constraints, keeping what is strange "
        f"about it.\n\n{task.answer_format}"
    )
