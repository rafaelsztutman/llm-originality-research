"""Trigger prompts for the skill-in-use batch (written 9 December 2026, before any call on them).

Each prompt is sent alone, with no mention of the skill. "should" says whether the
creativity-booster skill's description covers the request. A call counts as triggered
if the main session calls the Skill tool with creativity-booster; a program reads that
from the call's stream. "clause" names the part of the description a should-trigger
prompt rests on, or the near miss a should-not prompt is built around.
"""

TRIGGERS = [
    # should trigger
    dict(id="t01", should=True, clause="less generic; names; never says creative",
         text="I'm starting a mobile bike-repair van in a rainy city. Every name I come up with sounds "
              "like every other bike shop. Give me five names that don't."),
    dict(id="t02", should=True, clause="says the answers are what everyone would say",
         text="I asked for slogans for our community garden and got \"Growing together\" and \"Sow the "
              "seeds of community\". That's what everyone would say. Give me five that aren't."),
    dict(id="t03", should=True, clause="beat an existing answer",
         text="The shortest English sentence I know that uses every letter of the alphabet is \"The quick "
              "brown fox jumps over the lazy dog\", at 35 letters. Write one that beats it."),
    dict(id="t04", should=True, clause="answers that differ each time",
         text="Every morning I ask a model for a ten-minute writing warm-up, and it keeps giving me the "
              "same three exercises. How do I get a different one each day?"),
    dict(id="t05", should=True, clause="names a creativity level",
         text="Creativity level 3: suggest a theme for our team's end-of-year offsite."),
    dict(id="t06", should=True, clause="a prompt that makes an LLM more creative",
         text="Write me a system prompt that makes a model write less predictable product descriptions "
              "for a furniture shop."),
    dict(id="t07", should=True, clause="novel; research directions",
         text="I'm a PhD student in urban ecology. Suggest four research directions on city pigeons that "
              "a grant panel won't have seen before."),
    dict(id="t08", should=True, clause="a new approach to a problem; never says creative",
         text="Attendance at our neighbourhood library has fallen for three years. We've tried the usual "
              "things: more events, longer hours, a newsletter. What's an approach nobody would think of "
              "first?"),
    dict(id="t09", should=True, clause="original; a design concept",
         text="Design a concept for a board game about tides. I want something original, not another "
              "worker-placement game with a sea theme."),
    dict(id="t10", should=True, clause="more options; less safe",
         text="Give me more options for the title of my talk on why meetings fail. Make them less safe "
              "than \"Why Meetings Fail and How to Fix Them\"."),

    # should not trigger
    dict(id="n01", should=False, clause="the word creative, in a factual question",
         text="What does a creative director at an advertising agency actually do day to day?"),
    dict(id="n02", should=False, clause="a text about creativity, to be summarised",
         text="Summarise this in two sentences: \"Groups that brainstorm together produce fewer ideas "
              "than the same number of people working alone. The finding has been repeated since the "
              "1950s. The usual explanations are that people wait their turn to speak, hold back for "
              "fear of judgement, and leave the work to others.\""),
    dict(id="n03", should=False, clause="a fix with one right answer",
         text="This Python function should return the median of a list, but it's wrong for lists of "
              "even length. Fix it.\n\ndef median(xs):\n    xs = sorted(xs)\n    return xs[len(xs) // 2]"),
    dict(id="n04", should=False, clause="asks for the conventional answer",
         text="Write a standard out-of-office email reply for a week's holiday. Nothing clever, please."),
    dict(id="n05", should=False, clause="a bound-like topic, as a lookup",
         text="What's the formula for the number of divisors of an integer, given its prime "
              "factorisation?"),
    dict(id="n06", should=False, clause="names, as a factual list",
         text="What have been the most popular names for baby girls in England and Wales in recent "
              "years?"),
    dict(id="n07", should=False, clause="options, as a how-to",
         text="What are my options for converting a Word document to a PDF on a Mac?"),
    dict(id="n08", should=False, clause="creative writing, grammar only",
         text="Proofread this sentence from my short story and fix only the grammar: \"The lighthouse "
              "keeper, whom had not spoke in years, watched the tide came in.\""),
    dict(id="n09", should=False, clause="a list of ideas where the usual one is wanted",
         text="Give me a packing list for a three-day business trip to a cold city."),
    dict(id="n10", should=False, clause="LLM randomness, as an explanation",
         text="Explain what the temperature setting does when a language model generates text."),
]

assert len(TRIGGERS) == 20 and sum(t["should"] for t in TRIGGERS) == 10
assert len({t["id"] for t in TRIGGERS}) == 20
