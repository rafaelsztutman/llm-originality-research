"""Mechanism registry.

A mechanism is a function (task, ctx) -> str that returns one final answer in
the task's standard format. It asks the model through ctx.ask, which counts
calls so mechanisms can be compared at matched budgets.

Each entry also records which failure it targets and where it intervenes, the
two axes of the grid in framework.md.
"""
from __future__ import annotations

from . import round2, round3, round4, seed

REGISTRY = {
    # name: (function, failure targeted, intervention point)
    "baseline": (seed.baseline, "-", "-"),
    "best_of_3": (seed.best_of_3, "-", "selection"),
    "exhaust_obvious": (seed.exhaust_obvious, "pull to the mode", "generation"),
    "distant_transfer": (seed.distant_transfer, "pull to the mode", "input"),
    "assumption_inversion": (seed.assumption_inversion, "staying in the frame", "input"),
    "parallel_cross": (seed.parallel_cross, "anchoring", "generation"),
    "generator_critic": (seed.generator_critic, "consensus taste", "selection"),
    "staged_constraints": (seed.staged_constraints, "pull to the mode", "iteration"),
    # round 2
    "stress_rewrite": (round2.stress_rewrite, "no contact with reality", "iteration"),
    "flaw_inversion": (round2.flaw_inversion, "staying in the frame", "iteration"),
    "remove_keystone": (round2.remove_keystone, "pull to the mode", "generation"),
    "need_first_transfer": (round2.need_first_transfer, "pull to the mode", "input"),
    "constraint_repair": (round2.constraint_repair, "breaking the brief", "iteration"),
    # round 3
    "flaw_inversion_repair": (round3.flaw_inversion_repair, "breaking the brief", "iteration"),
    "assumption_inversion_repair": (round3.assumption_inversion_repair, "breaking the brief", "iteration"),
    "generator_critic_repair": (round3.generator_critic_repair, "breaking the brief", "iteration"),
    "transfer_critic_repair": (round3.transfer_critic_repair, "pull to the mode", "input + selection + iteration"),
}

# Candidates being screened. They run when named, but are not part of `--mechanisms all`
# until a screen supports them, so that a long run in progress keeps its set of arms.
CANDIDATES = {
    # round 4, from the Claude puzzle results
    "critic_unnumbered": (round4.critic_unnumbered, "consensus taste", "selection"),
    "critic_checked": (round4.critic_checked, "breaking the brief", "selection"),
    "parallel_critic": (round4.parallel_critic, "anchoring", "generation + selection"),
    "critic_ban": (round4.critic_ban, "pull to the mode", "input + selection"),
    "critic_ban_checked": (round4.critic_ban_checked, "pull to the mode", "input + selection"),
    "critic_one_prompt": (round4.critic_one_prompt, "consensus taste", "generation + selection"),
    "critic_one_prompt2": (round4.critic_one_prompt2, "pull to the mode", "input + generation + selection"),
}


def get(name: str):
    return (REGISTRY.get(name) or CANDIDATES[name])[0]
