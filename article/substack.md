# What I learned researching originality in LLMs

*About 4,000 model calls, sixty prompts and two model families. A different answer is easy to get. A better one mostly comes down to how long the model thinks.*

Ask a strong model for a cafe name, a strategy or a proof idea, and you get the answer everybody else gets. It is a good answer. It is also the same one.

I wanted to know if a prompt can change that. Can you make Claude more original without making it wrong?

I started with a practical goal: a skill anyone could install. Testing it properly turned into about a month of research. Three studies, about sixty prompts, about 4,000 model calls, and every answer checked by a program. At the end I repeated the last study on an OpenAI model.

Here is what I learned. **The prompts that work are real. As far as I could measure, they are also another way to buy more thinking.**

![Share of original replies against output tokens](../figures/fig-07-tokens-vs-original.png)

*The chart that changed how I read everything before it. Dark blue is a plain request given more room to think. Green is my prompts.*

## "More creative" is a vibe until a program can check it

My first attempts used a model as the judge of creativity. It rated clichés above unusual answers. A novelty score rewarded word salad.

So I set one rule for everything that followed: **every answer is checked by a program.** No human ratings, no model judges.

That meant picking tasks with a score. Bounds that a program can test on every case. Small constructions with a best known value, like placing queens on a board or finding a short addition chain. Short-answer puzzles with a list of known answers.

"Original" got a strict meaning too. Ask the plain question 24 times and keep the answers. A new answer is original only if it is right on every case and beats every one of those plain answers on at least one case.

![How an answer is scored as original](../figures/fig-02-how-original-is-scored.png)

Open requests like "name my cafe" stayed in, with a humbler measure: how many of the items also show up in plain replies. That tells you if an answer is different. It does not tell you if it is good, and I stopped pretending anything could.

## Telling the model to think differently did nothing

This was the first surprise. "Think outside the box." Brainstorm twelve ideas and pick the best. Start from an idea in another field. List answers with how likely other people are to give them.

On scored tasks, these gave 0 to 2 original answers in 6 to 12 tries each. A plain request gave 1 in 96. Same thing.

![Instructions against mechanisms](../figures/fig-03-think-differently.png)

What moved the number was not an instruction. It was **material**: answers to beat, or a checker's report on where the last answer was weak.

## Different and better are two separate jobs

For a while my first two studies disagreed with each other. The best method from the first one failed on the second one's tasks, and the other way round. The reason turned out to be the most useful thing I learned.

**"More original" hides two aims.** A different answer is one a plain request would not give. A better answer is one that beats the plain answer on a score. They need different prompts.

![Different against better](../figures/fig-04-different-vs-better.png)

For a different answer to an open request, one line was enough:

> Give unusual answers that most people would not think of.

Items shared with plain replies fell from 69% to 10% on Sonnet and from 78% to 18% on Opus. A long prompt that makes the model list eight candidates and reject the familiar ones did about the same.

For a better answer, that same line did nothing at all.

One warning from this part. Asking the model to *differ* from a list of answers is dangerous where one answer is right. On puzzles with a single correct answer it produced 18 wrong answers out of 40. Ask it to *beat* the list instead.

## One prompt survived every test

The prompt that held up is almost embarrassingly simple. Ask the plain question three times. Then ask again, and show those three answers:

> Other attempts at this question found these answers, and a program confirmed that each one holds: [three answers]. Give answers that beat all of them on at least some objects, not only by small adjustments. They must still be right everywhere.

I call it "beat the drafts". Since I had tried about sixty prompts by then, a win could easily be luck. So I wrote down four tests before running a single call, on two tasks the prompt had never touched.

![The confirming batch](images/table-05-confirming-tests.png)

All four passed. Then I changed the kind of task entirely, seven small constructions this time, and wrote one more test in advance. It passed too: 19 of 28 original replies against 7 of 56 for a plain request.

![Third study, per task](../figures/fig-06-third-study.png)

At this point I thought I had the answer.

## Then the control caught up

A prompt like this makes the model write far more. Three drafts plus a long final answer came to about 58,000 output tokens a reply on Sonnet, against 7,000 for a plain request.

So the fair comparison is not a plain request. It is a plain request that is allowed to think just as long. Claude has a setting for that, the thinking effort.

**With the effort set to high and nothing else added, Sonnet gave 23 of 28 original replies. For the same tokens. My prompt gave 19.**

![Equal tokens](images/table-08-equal-tokens.png)

Seven tasks cannot tell 23 from 19, so the honest reading is "no better than thinking longer", not "worse". I then ran both together, my prompt at high effort. It gave 23 of 28 again, at 2.7 times the tokens.

On Opus the picture is less clear, because the calls long enough to settle it were refused by Claude's safety check. The nearest comparison I could read from the records was level.

The second lesson was about the word "original" itself. I looked at what the original answers were. Fewer than half of them reach the best value already published. The rest improve on the plain replies without getting there. **No reply went above a best known value.** The prompts made the model do its homework. They did not make it discover anything.

![What the original replies are](../figures/fig-08-what-original-means.png)

*The bottom panel is the OpenAI model I come to below.*

## The last test: does it survive being packaged?

A prompt that works in a test harness may not work in real use. So I built the skill, with four levels, and tested it the way a person would use it: installed, inside Claude Code.

![The installed skill against raised effort](../figures/fig-09-skill-installed.png)

- **No level beat turning the effort up.** With no skill and maximum effort, Sonnet was original in 6 of 8 calls and Opus in 7 of 8. The best skill level gave 2 of 8 and 6 of 8.
- **The smaller model skipped the step that matters.** The skill needs three drafts from separate calls. Unless I named the level, Sonnet never fetched them.
- **It found ways to waste money.** In one run the draft writers picked up the skill themselves and started their own drafts: 21 subagent calls for five cafe names.
- **It cost a lot.** On Opus a call at level 3 cost about $1.12, against $0.06 without the skill.

The prompt text worked. The packaged skill worked partly, on the larger model, at many times the price. So I am not releasing it as a tested tool. The skill text and every test run are in the repository for anyone who wants to build on them.

## Then I tried a different model family

Everything so far was Claude. So had I learned something about originality, or something about one company's models?

I repeated the third study on OpenAI models. Same tasks, same checkers, same prompt, and one test written down in advance.

The first surprise came before any prompt. OpenAI's newest model, asked plainly, already reached the best known value on 9 of the 12 tasks. There was no room left to measure anything. I moved one model down, to gpt-6.2-astra, where seven tasks had room.

There the pattern repeated.

![The replication on an OpenAI model](images/table-11-openai.png)

- **The prompt worked.** Beat the drafts gave 26 of 28 original replies, against 5 of 56 for a plain request. The planned test passed.
- **Thinking longer caught up again.** A plain request at high effort gave 28 of 28, for about 1.3 times the prompt's tokens. Seven tasks cannot tell 28 from 26. Its answers also got closer to the best known values.
- **The prompt is a way to make the model think.** At the same effort setting, the model reasoned about five times longer when I showed it the drafts.
- **Still nothing new to the world.** 18 of the 26 original replies reach a best known value. None goes above one.

![Original replies and gap closed against output tokens on gpt-6.2-astra](../figures/fig-10-openai-replication.png)

One caveat. I added the two highest effort levels after I saw the first results, so that comparison was not planned in advance.

Two model families, the same shape.

## What I would do now

![What the results support](images/table-10-what-to-do.png)

The short version:

- **Want a different answer?** Add the one line. Skip the long prompts.
- **Want a better answer?** Turn the thinking effort up first.
- **Cannot turn it up, or it costs too much?** Show three plain answers and ask for one that beats them.
- **Never ask the model only to differ.** Ask it to beat.

## What I'd tell past me

- **Run the boring control on day one.** "The same request with more thinking" should have been my first arm, not my last. It would have saved most of the month.
- **Split the aim before you test.** "More creative" was two questions, and every result made sense only after I separated them.
- **Write the test down before the call.** With sixty prompts tried, something will always look good. The results I trust are the ones I committed to in advance.
- **Test the thing you ship, not the text inside it.** The skill behaved differently from the prompt it wrapped, and the smaller model behaved differently from the larger one.
- **Let the question change.** I started by asking how to build a tool. I ended by asking when prompts help at all. The second question had the more useful answer.

## What I still want to know

- **Does this hold on the newest models?** OpenAI's newest model left no room on 9 of my 12 tasks. I need harder tasks to say anything there.
- **Is there a prompt that beats thinking longer at equal tokens?** I did not find one. My samples are small, so the question is still open.
- **What about work no program can score?** Essays, designs and code are where people want originality most. I have no measure for them that I trust yet.
- **What does Opus do with more room?** The longest Opus calls were refused by Claude's safety check, so that comparison is unfinished.

The limits are real. Three models from two families, in one month, with only the last study repeated on the second family. Small samples. Only tasks a program can score. And "original" always means beating the model's own plain answers, not being new to the world.

Everything is public: every prompt, every plan, one record per model call, the scoring code and the full write-up.

**Repository:** https://github.com/rafaelsztutman/llm-originality-research

**What is the prompt trick you trust most, and have you tested it against just letting the model think longer?**
