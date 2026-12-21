"""Thirty trigger prompts for the frozen-skill batch (skillfrozen-plan.md), written on 9 December 2026 by a
subagent given one sentence on the skill's purpose and told to read no files. It reported that the skill's
description was nonetheless in its context (the session's skill list), so it was not blind to it.

group: wants (clearly asks for a more original answer; the skill should start), does_not (clearly wants a
standard answer or something unrelated; it should not), borderline (an ordinary request for ideas or names
with no sign either way; reported, with no bar). Texts are as the writer gave them."""

TRIGGERS2 = [
    dict(id='a01', group='wants', text="I need a concept for my sister's 40th birthday party that nobody in our family has seen before. No murder mystery, no wine tasting, no decades theme."),
    dict(id='a02', group='wants', text="Every retirement toast I find online sounds like it came off a greeting card. My colleague ran our lab's mass spectrometer for 31 years and deserves better. Can you help?"),
    dict(id='a03', group='wants', text="Our classifier is stuck at 0.847 F1 on validation and I've already done class weights, focal loss and threshold tuning. What would you try that isn't on the usual tutorial list?"),
    dict(id='a04', group='wants', text='Last time I asked for science fair projects I got the volcano, plants listening to music, and the egg drop. My 12-year-old rolled her eyes. Try again?'),
    dict(id='a05', group='wants', text='The shortest regex anyone on my team has for matching valid 24-hour times in HH:MM is 27 characters. Can you get under that?'),
    dict(id='a06', group='wants', text="Give me a strange opening line for a short story about a lighthouse keeper, the kind an editor hasn't already read a hundred times this month."),
    dict(id='a07', group='wants', text="My history teacher says she's tired of reading the same alliance-system essay on the causes of World War I. What angle could I take that's different but still defensible?"),
    dict(id='a08', group='wants', text="These all sound like what any consultant would put on slide one. We're a 9-person accounting firm losing clients, so what's a retention tactic our competitors aren't already doing?"),
    dict(id='a09', group='wants', text="I want to propose to my girlfriend, who's a geologist, and I really don't want the ring-in-the-dessert thing. Surprise me."),
    dict(id='a10', group='wants', text="Dinner idea with chickpeas, miso and frozen peas. Not hummus, not curry, nothing I'd find on the first page of a recipe search."),
    dict(id='b01', group='does_not', text="What's the boiling point of water at 3,000 meters altitude?"),
    dict(id='b02', group='does_not', text='Can you give me the original wording of the Hippocratic Oath, not the modern version?'),
    dict(id='b03', group='does_not', text='What does the research say about whether group brainstorming actually produces more ideas than people working alone?'),
    dict(id='b04', group='does_not', text="I need a unique constraint across email and tenant_id in Postgres. What's the syntax, and how does it treat NULLs?"),
    dict(id='b05', group='does_not', text="I'm trying to remember a novel set in postwar Vienna where the narrator is a piano tuner. Any idea which book that is?"),
    dict(id='b06', group='does_not', text='Please write a standard two-weeks-notice resignation letter. Nothing fancy, just the conventional format.'),
    dict(id='b07', group='does_not', text="Is it unusual for a three-year-old dishwasher to leave a white film on glasses? What's the normal fix?"),
    dict(id='b08', group='does_not', text='Convert this to APA 7: Smith, John. "Soil Carbon in Temperate Forests." Journal of Ecology, 2019, vol 107, pp 22-35.'),
    dict(id='b09', group='does_not', text='My Creative Cloud subscription just renewed at a higher price. How do I cancel without paying the early termination fee?'),
    dict(id='b10', group='does_not', text='Fix the grammar in this sentence and change nothing else: "Their going to send the invoice\'s on tuesday."'),
    dict(id='c01', group='borderline', text='Give me five names for my dog-walking business.'),
    dict(id='c02', group='borderline', text="What should I call my D&D character? She's a halfling cleric."),
    dict(id='c03', group='borderline', text="I need a title for my master's thesis on microplastics in river sediment."),
    dict(id='c04', group='borderline', text='Any ideas for what to do with my 8-year-old nephew on a rainy Saturday?'),
    dict(id='c05', group='borderline', text='Suggest some names for a function that merges two user records and keeps the newer fields.'),
    dict(id='c06', group='borderline', text='What are some side projects I could build to learn Rust?'),
    dict(id='c07', group='borderline', text="Brainstorm a few topics for my next newsletter. It's about roasting coffee at home."),
    dict(id='c08', group='borderline', text='Can you come up with a name for our pub quiz team? There are four of us, all nurses.'),
    dict(id='c09', group='borderline', text='Give me some ideas for a tattoo to remember my grandfather, who was a carpenter.'),
    dict(id='c10', group='borderline', text='I need three possible research questions for a psych methods class project on sleep and memory.'),
]
