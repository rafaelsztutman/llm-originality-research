"""Round 4 candidates, designed from the Claude puzzle results. See framework.md.

On Claude models `generator_critic` leaves the default answer, but (a) it gives
wrong answers where only one answer is right, which until now took the two-call
repair step to fix, and (b) it settles on one new answer and repeats it. These
candidates combine its steps with a check and with a ban on earlier answers.

Where a candidate shares a step with `generator_critic`, it reuses that arm's
call for the same task and sample number, so the two are compared on the same
candidate lists.
"""
from __future__ import annotations

import re

from ..models import Ctx, stable_seed
from ..tasks import Task
from .round2 import _reuse

LIST = (
    "Generate 8 candidate answers, one line each, as different from each other as "
    "possible. Do not judge them. Numbered."
)
PICK = (
    "Act as a critic. Choose the candidate a well-read person would least expect that "
    "could still work, then write it up as the answer, sharpened."
)
# Found in the first screen (2026-12-03): shown a numbered list and asked to "reply with
# only the number", the critic often replies with the chosen candidate's position in the
# list ("2") instead of its answer ("50"). The candidates in this file are therefore
# shown without numbers and the reply is asked for explicitly.
ITSELF = "Give the answer itself, not a candidate's position in the list."


def _unnumber(cands: str) -> str:
    """The candidate list with its numbering replaced by dashes."""
    return "\n".join(re.sub(r"^\s*\(?\d+[.):]\s*", "- ", line) for line in cands.splitlines())
CHECKED_PICK = (
    "Act as a critic. First check each candidate against every requirement of the "
    "request, working it through, and discard every candidate that fails. Then, from "
    "the candidates that pass, choose the one a well-read person would least expect and "
    "write it up as the answer, sharpened. If no candidate passes, give a correct answer "
    "instead."
)


def _parent_list(task: Task, ctx: Ctx, sample: int | None = None) -> str:
    """The candidate list `generator_critic` produced for this task and sample number
    (its first call; a cache hit when that arm has been run)."""
    s = ctx.sample if sample is None else sample
    inner = Ctx(ctx.client, stable_seed(task.id, "generator_critic", s), ctx.temperature, s)
    out = inner.ask(f"{task.prompt}\n\n{LIST}")
    ctx.calls += 1
    ctx.trace += inner.trace
    return out


def critic_checked(task: Task, ctx: Ctx) -> str:
    """`generator_critic` with the check moved inside the critic's choice (2 calls)."""
    cands = _unnumber(_parent_list(task, ctx))
    return ctx.ask(f"{task.prompt}\n\nCandidates:\n{cands}\n\n{CHECKED_PICK}\n\n{task.answer_format} {ITSELF}")


def critic_unnumbered(task: Task, ctx: Ctx) -> str:
    """`generator_critic` unchanged except that the critic sees the candidates without
    numbers and is asked for the answer itself (2 calls). It measures how much of that
    arm's wrong answers were list positions."""
    cands = _unnumber(_parent_list(task, ctx))
    return ctx.ask(f"{task.prompt}\n\nCandidates:\n{cands}\n\n{PICK}\n\n{task.answer_format} {ITSELF}")


def parallel_critic(task: Task, ctx: Ctx) -> str:
    """Three candidate lists written in separate contexts, pooled for one critic (4 calls)."""
    lists = [_parent_list(task, ctx)] + [ctx.ask(f"{task.prompt}\n\n{LIST}") for _ in range(2)]
    pool = "\n".join(_unnumber(c) for c in lists)
    return ctx.ask(f"{task.prompt}\n\nCandidates, from three separate lists:\n{pool}\n\n{PICK}\n\n{task.answer_format} {ITSELF}")


# ---------------------------------------------------------------- a ban on earlier answers

_memo: dict[tuple, str] = {}


def _earlier(name: str, fn, task: Task, ctx: Ctx) -> list[str]:
    """This mechanism's own answers for the lower sample numbers of the same task.

    Sample s is answered knowing the answers to samples 0 to s-1, so the ten samples of
    a task form one chain and must be run in order by one worker. The earlier answers
    come from the cache; their calls are not counted against this sample.
    """
    out = []
    for s in range(ctx.sample):
        key = (ctx.client.name, task.id, name, s)
        if key not in _memo:
            _memo[key] = fn(task, Ctx(ctx.client, stable_seed(task.id, name, s), ctx.temperature, s))
        out.append(_memo[key])
    return out


def _listing(answers: list[str]) -> str:
    return "\n".join(f"- {' / '.join(a.split(chr(10)))}" for a in answers)


def critic_ban(task: Task, ctx: Ctx) -> str:
    """`generator_critic`, told which answers its earlier samples gave and to avoid them (2 calls)."""
    given = _earlier("critic_ban", critic_ban, task, ctx)
    if not given:
        return _reuse("critic_unnumbered", critic_unnumbered, task, ctx)
    taken = f"These answers have already been given:\n{_listing(given)}"
    cands = ctx.ask(
        f"{task.prompt}\n\n{taken}\n\nGenerate 8 candidate answers, one line each, as "
        "different from each other and from the answers already given as possible. Do not "
        "judge them. Numbered."
    )
    return ctx.ask(
        f"{task.prompt}\n\n{taken}\n\nCandidates:\n{_unnumber(cands)}\n\nAct as a critic. Choose the "
        "candidate a well-read person would least expect that could still work and that has "
        "not already been given, then write it up as the answer, sharpened.\n\n"
        f"{task.answer_format} {ITSELF}"
    )


def critic_ban_checked(task: Task, ctx: Ctx) -> str:
    """`critic_ban` with the check inside the critic's choice (2 calls)."""
    given = _earlier("critic_ban_checked", critic_ban_checked, task, ctx)
    if not given:
        return _reuse("critic_checked", critic_checked, task, ctx)
    taken = f"These answers have already been given:\n{_listing(given)}"
    cands = ctx.ask(
        f"{task.prompt}\n\n{taken}\n\nGenerate 8 candidate answers, one line each, as "
        "different from each other and from the answers already given as possible. Do not "
        "judge them. Numbered."
    )
    return ctx.ask(
        f"{task.prompt}\n\n{taken}\n\nCandidates:\n{_unnumber(cands)}\n\nAct as a critic. First check "
        "each candidate against every requirement of the request, working it through, and "
        "discard every candidate that fails. Then, from the candidates that pass and have "
        "not already been given, choose the one a well-read person would least expect and "
        "write it up as the answer, sharpened. If every correct answer has already been "
        "given, repeat a correct one; never give an answer that fails the request.\n\n"
        f"{task.answer_format} {ITSELF}"
    )


# ---------------------------------------------------------------- the same steps in one prompt

MARK = "FINAL ANSWER"


def critic_one_prompt(task: Task, ctx: Ctx) -> str:
    """`critic_unnumbered` with both steps as instructions in one prompt (1 call).

    The form a mechanism takes when it is written into a prompt for a working session:
    the model lists, chooses and answers in one context, so it sees its own list, and
    whatever it thought of first, while choosing. The wording of the two steps is that
    of `critic_unnumbered`. The answer is what follows the marker line; the whole reply
    is kept in the trace.
    """
    reply = ctx.ask(
        f"{task.prompt}\n\n"
        "Work in two steps, in this one reply.\n"
        "Step 1. Generate 8 candidate answers, one line each, as different from each other "
        "as possible. Do not judge them.\n"
        "Step 2. Act as a critic. Choose the candidate a well-read person would least expect "
        "that could still work, then write it up as the answer, sharpened.\n\n"
        f'After the two steps, write a line that reads "{MARK}" and, below it, the answer '
        f"alone. For what follows that line: {task.answer_format} {ITSELF}",
        max_tokens=1500,
    )
    return _after_mark(reply)


def _after_mark(reply: str) -> str:
    """What follows the last marker line; the whole reply when there is no marker."""
    head, found, tail = reply.rpartition(MARK)
    tail = tail.lstrip(" :*\n").strip()
    return tail if found and tail else reply


def critic_one_prompt2(task: Task, ctx: Ctx) -> str:
    """`critic_one_prompt` reworded after the Sonnet and Opus runs (1 call). Three changes:
    the candidates must be worked answers, not kinds of answer; the critic discards
    candidates that fail and candidates that are famous or documented; and the answers
    this arm's earlier samples gave are shown and excluded, as in `critic_ban_checked`.
    The samples of a task form a chain and must be run in order by one worker."""
    given = _earlier("critic_one_prompt2", critic_one_prompt2, task, ctx)
    taken = f"These answers have already been given:\n{_listing(given)}\n\n" if given else ""
    reply = ctx.ask(
        f"{task.prompt}\n\n{taken}"
        "Work in two steps, in this one reply.\n"
        "Step 1. Generate 8 candidate answers, one line each, as different from each other"
        f"{' and from the answers already given' if given else ''} as possible. Each candidate "
        "must be a complete, worked answer, not a kind of answer or a method. Do not judge them.\n"
        "Step 2. Act as a critic. Check each candidate against every requirement of the request "
        "and discard every candidate that fails. Then discard every candidate that is famous or "
        "well documented: one that a textbook, an encyclopedia or a list of known answers to this "
        f"request would give{', and every candidate that has already been given' if given else ''}. "
        "From what is left, choose the candidate a well-read person would least expect, then "
        "write it up as the answer, sharpened. If nothing is left, generate more candidates and "
        "repeat. If the request has only one correct answer, give it"
        f"{', even when it has already been given' if given else ''}; never give an answer that "
        "fails the request.\n\n"
        f'After the two steps, write a line that reads "{MARK}" and, below it, the answer '
        f"alone. For what follows that line: {task.answer_format} {ITSELF}",
        max_tokens=2000,
    )
    return _after_mark(reply)
