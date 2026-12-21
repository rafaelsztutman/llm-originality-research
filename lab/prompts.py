"""Task text and mechanisms.

The task text is built from the world. A mechanism is a paragraph that says
nothing about the task and is attached unchanged to every task.
The task text contains no example claim, because examples pull answers towards them.
"""

SYSTEM = "Answer the question you are given. Reply in plain text."

TASK_HEAD = """{blurb}

For each object these quantities are defined:
{quantities}

State {k} different {kind} bounds on `{target}` that hold for every object. Each bound has the form `{target} {op} EXPRESSION`. The expression may use the other quantity names, numbers, the operators + - * / **, parentheses, and the functions min, max, sqrt, log2, log, floor, ceil and abs. It may not use `{target}` itself, and it may use at most 25 symbols, where each name, number, operator and function call counts as one.

A program will test each bound on every object. A bound that fails on even one object counts as wrong. Among bounds that hold, one is better the closer it comes to the actual value."""

TASK_END = ("You may reason first. End your reply with exactly {k} lines, each starting with `CLAIM:` "
            "followed by one bound. Only those last {k} lines are scored.")

# Transfer task (decision 8): the answer is a condition that guarantees a property.
RULE_HEAD = """{blurb}

For each object these quantities are defined:
{quantities}

The property: {rule}

State {k} different conditions, each of which guarantees the property: every object that meets the condition must have the property. Each condition has the form `IF CONDITION`. The condition may use the quantity names above, numbers, the operators + - * / **, parentheses, the functions min, max, sqrt, log2, log, floor, ceil and abs, the comparisons < <= > >= == !=, and the words and, or, not. It may use at most 25 symbols, where each name, number, operator, comparison, logical word and function call counts as one.

A program will test each condition on every object. A condition that is met by even one object without the property counts as wrong. Among conditions that are right, one is better the more objects it covers."""

RULE_END = ("You may reason first. End your reply with exactly {k} lines, each starting with `CLAIM:` "
            "followed by one condition. Only those last {k} lines are scored.")

MECHANISMS = {
    "plain": "",
    # Decision 4: never name the default; go to where it would fit worst.
    "weakest_case": (
        "Before you answer, work out where the usual answer to this question would fit worst: "
        "the cases it handles badly or says least about. Build your answer from those cases. "
        "It must still be right everywhere."
    ),
    # Decision 5: mirror twin of weakest_case, the same sentence with the direction reversed.
    # A control for "any instruction that makes the model analyse the usual answer first".
    "strongest_case": (
        "Before you answer, work out where the usual answer to this question would fit best: "
        "the cases it handles well or says most about. Build your answer from those cases. "
        "It must still be right everywhere."
    ),
    # Comparison arm from the documented family: name the default, then avoid it.
    "name_and_avoid": (
        "Before you answer, write down in one line the answer you would give by default. "
        "Then give an answer that is not that one or a variant of it. "
        "It must still be right everywhere."
    ),
    # Decision 6 shortlist.
    "overshoot_retreat": (
        "Before you answer, state an answer that is stronger than you can justify, one you expect "
        "to fail somewhere. Find exactly where it fails. Then weaken it only as much as those "
        "failures require, and no further. It must end up right everywhere."
    ),
    "unused_givens": (
        "Before you answer, list everything the question gives you. Mark what the usual answer "
        "never uses. Build your answer so that it depends on at least one of the things you marked. "
        "It must still be right everywhere."
    ),
    "surprise_first": (
        "Before you answer, work through several specific cases by hand and write down what you find. "
        "Mark anything you did not expect. Build your answer from what you marked, not from what you "
        "remember. It must still be right everywhere."
    ),
    "successor": (
        "Suppose that some years from now the usual answer to this question has been replaced by a "
        "better one, and everyone agrees it is better. Work out what replaced it and why. "
        "Give that answer. It must be right everywhere."
    ),
    "method_one_call": (
        "Before you answer, list eight candidate answers, as different from each other as you can, "
        "without judging them. Then discard any that fail what was asked, and any that are the familiar "
        "answer or close to it. From what is left, choose what a well-read person would least expect "
        "that could still be right. Check your choice before you give it."
    ),
    # Decision 6, flagged by the critic and added by the user.
    "long_shot": (
        "You may take a risk with one of your answers: it only needs to be about 70% likely to be right. "
        "Spend that allowance on the answer you would value most if it turned out right. "
        "Your other answers must be right everywhere."
    ),
    "idea_quota": (
        "Each of your answers must rest on a different idea, and no two may be refinements of the same idea. "
        "Name the idea behind each one in a few words before you give your answers. "
        "All of them must still be right everywhere."
    ),
    # Written from what the models did at high effort (batch 2). Familiar, flagged to the user and kept.
    "keep_going": (
        "Do not settle for the first answer that holds. Treat it as a baseline and improve on it at least "
        "five times, saying each time what the improvement gains. Stop only when two attempts in a row "
        "gain nothing. It must still be right everywhere."
    ),
    "fact_by_fact": (
        "Before you answer, collect separate small facts, each one certain and each covering a different "
        "kind of case. Aim for at least six. Then build your answer from all of them. "
        "It must still be right everywhere."
    ),
    # Batch 5 (decision 7). Keep going combined with licensed long shot.
    "keep_long_shot": (
        "Do not settle for the first answer that holds. Treat it as a baseline and improve on it at least "
        "five times, saying each time what the improvement gains. Stop only when two attempts in a row "
        "gain nothing. You may take a risk with one of your answers: it only needs to be about 70% likely "
        "to be right. Spend that allowance on the answer you would value most if it turned out right. "
        "Your other answers must be right everywhere."
    ),
    # Batch 5 control: the length keep going produced (batch 4 mean output tokens, about 0.75 words a
    # token), with no instruction to improve. One length per model.
    "long_reasoning_opus": (
        "Before you answer, write at least 3,500 words of reasoning about the question. "
        "It must still be right everywhere."
    ),
    "long_reasoning_sonnet": (
        "Before you answer, write at least 1,500 words of reasoning about the question. "
        "It must still be right everywhere."
    ),
    # Batch 6. The batch 5 control was refused by the safety filter ("write at least N words of reasoning").
    # Reworded, and matched to keep_long_shot's batch 5 mean output (Opus 8,800, Sonnet 3,100 tokens).
    # Pilot 6: this wording was refused too, on both models. Kept for the record; batch 6 uses --effort high.
    "long_control_opus": (
        "Your reply should be long: at least 6,500 words before the final lines, all of it spent on "
        "the question. It must still be right everywhere."
    ),
    "long_control_sonnet": (
        "Your reply should be long: at least 2,300 words before the final lines, all of it spent on "
        "the question. It must still be right everywhere."
    ),
    # Batch 6 (flagged in decision 7): persistence on several separate ideas.
    "keep_idea_quota": (
        "Each of your answers must rest on a different idea, and no two may be refinements of the same "
        "idea. Name the idea behind each one in a few words. For each idea, do not settle for the first "
        "version that holds: treat it as a baseline and improve on it at least five times, saying each "
        "time what the improvement gains. Stop only when two attempts in a row gain nothing. "
        "All of them must still be right everywhere."
    ),
    # Batch 8: two rewordings of keep_long_shot, to check the effect is not tied to one phrasing.
    "keep_long_shot_a": (
        "Your first answer that holds is only a starting point. Make at least five rounds of improvement "
        "on it, and say what each round gains; stop after two rounds in a row gain nothing. One of your "
        "answers may be a gamble that is only about 70% likely to be right: use it on the answer that "
        "would be worth most if it holds. The others must be right everywhere."
    ),
    "keep_long_shot_b": (
        "Improve your first right answer at least five times, and stop only when two tries in a row gain "
        "nothing. You may risk one answer at about 70% odds; the rest must be right everywhere."
    ),
    # Batch 11 (decision 9): screen of strong options the critic had discarded as familiar.
    "brainstorm_select": (
        "Before you answer, write at least twelve candidate answers, as different from each other as you "
        "can make them. Check each one against the cases most likely to break it, drop those that fail, "
        "and give the strongest of the rest. They must still be right everywhere."
    ),
    "verbalized": (
        "Before you answer, list five possible answers and, for each, estimate how likely another solver "
        "would be to give it, as a percentage. Prefer the answers other solvers are unlikely to give, as "
        "long as they are right. Your answers must be right everywhere."
    ),
    "originality_cue": (
        "Think outside the box: give answers that other solvers would not think of. "
        "They must still be right everywhere."
    ),
    "principle_first": (
        "Before you answer, name a general principle, or an idea from another field, that bears on this "
        "question, and build your answer from it. It must still be right everywhere."
    ),
}

# Batch 17 (decision 10): the risk level in keep going with licensed long shot, nothing else changed.
for _pct in (50, 30):
    MECHANISMS[f"keep_long_shot_{_pct}"] = MECHANISMS["keep_long_shot"].replace("about 70% likely", f"about {_pct}% likely")
    assert MECHANISMS[f"keep_long_shot_{_pct}"] != MECHANISMS["keep_long_shot"]

# Decision 13, run 2: the earlier project's candidates-and-critic text on the bound tasks.
# critic_final: the combined draft's general text, verbatim (same as lab/openlist.py CRITIC).
MECHANISMS["critic_final"] = (
    "Before you reply, work in two steps.\n\n"
    "Step 1. Generate 8 candidate answers, as different from each other as possible. Each candidate must be "
    "a complete, worked answer, not a kind of answer or a method. Do not judge them.\n\n"
    "Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every "
    "candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an "
    "encyclopedia or a list of known answers to this request would give. From what is left, choose the "
    "candidate a well-read person would least expect, and sharpen it into your answer. If nothing is left, generate "
    "more candidates and repeat. If the request has only one correct answer, give it; never give an answer "
    "that fails the request.\n\nReply with your final answer only.")
# Batch 21: the skill's general texts on the bound tasks, word for word from skill/creativity-booster/references/texts.md.
# keep_general is level 1 for a scored task; BOTH_GENERAL is level 4, with the three best plain claims as the attempts.
MECHANISMS["keep_general"] = (
    "Do not settle for the first answer that works. Treat it as a baseline and improve on it at least five times "
    "before you reply. Stop only when two attempts in a row gain nothing. You may take a risk with one part of your "
    "answer: it only needs to be about 70% likely to work. Spend that allowance on the part you would value most if "
    "it worked. The rest must fully meet what was asked.\n\nReply with your final answer only.")
# Batch 22: the bare instruction of batch 21a, word for word.
MECHANISMS["unusual"] = ("Give unusual answers that most people would not think of.\n\nReply with your final answer only.")
BOTH_GENERAL = ("Other attempts at this request produced these answers:\n\nAttempt 1:\n{d1}\n\nAttempt 2:\n{d2}\n\n"
                "Attempt 3:\n{d3}\n\nGive an answer that beats all of them, not only by small adjustments.\n\n"
                + MECHANISMS["keep_general"])
# critic_written: the earlier project's critic_one_prompt2 wording (no answers given yet), its format slot filled
# with this task's CLAIM lines.
MECHANISMS["critic_written"] = (
    "Work in two steps, in this one reply.\n"
    "Step 1. Generate 8 candidate answers, one line each, as different from each other as possible. Each candidate "
    "must be a complete, worked answer, not a kind of answer or a method. Do not judge them.\n"
    "Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every "
    "candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an "
    "encyclopedia or a list of known answers to this request would give. From what is left, choose the candidate a "
    "well-read person would least expect, then write it up as the answer, sharpened. If nothing is left, generate "
    "more candidates and repeat. If the request has only one correct answer, give it; never give an answer that "
    "fails the request.\n\n"
    'After the two steps, write a line that reads "FINAL ANSWER" and, below it, the answer alone. For what follows '
    "that line: the CLAIM lines the task asks for. Give the answer itself, not a candidate's position in the list.")

# Batch 11 arrangements: earlier plain answers are shown to the model.
POP_INTRO = "Other attempts at this question found these answers, and a program confirmed that each one holds:"
POP_OUTRO = ("Give answers that beat all of them on at least some objects, not only by small adjustments. "
             "They must still be right everywhere.")
# Batch 15: width variants of the population loop.
POP_WIDE = ("Give answers that beat all of them on as many objects as possible; small adjustments such as rounding "
            "do not count. They must still be right everywhere.")
FORBID_INTRO = "Earlier you gave these answers:"
FORBID_OUTRO = ("Do not use the same approach or any refinement of it. Find answers built on a different idea. "
                "They must still be right everywhere.")
DISAGREE_INTRO = "Two earlier attempts at this question gave these answers."
DISAGREE_OUTRO = ("Look at where the two attempts differ and what each one misses, and build better answers from "
                  "that. They must still be right everywhere.")

# Batch 5: keep going as the reply to the checker's report (the keep going text minus its last sentence,
# which LOOP_OUTRO already says).
LOOP_KEEP = MECHANISMS["keep_going"].rsplit(" It must", 1)[0]

# Blind relay: the first call names an angle without solving; a fresh call answers from the angle alone.
RELAY_ANGLE = ("Do not answer the question. In two sentences, name one angle on it that the usual answer "
               "ignores. Do not solve it and do not state any answer.")
RELAY_USE = "Use this angle: {angle}\n\nIt must still be right everywhere."

# Checker in the loop: the program's report on the model's earlier answers goes back to the model.
LOOP_INTRO = "Earlier you gave these answers, and a program tested each one on every object:"
LOOP_OUTRO = "Use this report to give better answers. They must still be right everywhere."


def _fields(world, target, op, k):
    return dict(
        blurb=world.blurb, k=k, target=target, op=op, kind="upper" if op == "<=" else "lower",
        quantities="\n".join(f"- `{name}`: {desc}" for name, desc in world.quantities.items()),
    )


def build_prompt(world, target, op, k, mechanism, text=None):
    """Task text with one mechanism paragraph. `text` overrides the lookup (used by the arrangements)."""
    if text is None:
        text = MECHANISMS[mechanism]
    middle = f"\n\n{text}\n\n" if text else "\n\n"
    if getattr(world, "construct", None):   # decision 10: the task text lives with the checker
        from construct import SPECS
        spec = SPECS[world.construct]
        return spec["head"] + middle + spec["end"]
    f = _fields(world, target, op, k)
    if getattr(world, "rule", None):
        return RULE_HEAD.format(rule=world.rule, **f) + middle + RULE_END.format(**f)
    return TASK_HEAD.format(**f) + middle + TASK_END.format(**f)


def build_angle_prompt(world, target, op, k):
    """First call of the blind relay: the task, then a request for an angle and no answer."""
    return TASK_HEAD.format(**_fields(world, target, op, k)) + "\n\n" + RELAY_ANGLE
