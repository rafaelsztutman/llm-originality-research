# Study 3 on one OpenAI model

21 December 2026, before the throwaway question and all study calls. The starting tree is
`6cc136a`. Keep this plan fixed. Append any departure below with its date, reason and what
was known at the decision.

## Calls and isolation

Use Codex CLI 0.171.0-alpha.13.2 on the ChatGPT subscription. The first visible model in
the login's catalogue and the configured model are both `gpt-6.3-astra`. Set its catalogue
default `medium` explicitly, and `high` for raised effort. Use the same Codex instructions
throughout. Claude used a minimal replacement system prompt. Model defaults, hidden reasoning,
tokenization and tasks selected separately can all affect comparisons between studies.

Each call starts a fresh ephemeral exec in a new empty temporary directory outside the checkout.
Ignore user config, disable search, apps, plugins, memory, hooks, agents and built-in tools.
Use a temporary copy of this model's catalogue entry with tool support removed, retaining
its instructions. Verify the outgoing tool list locally against a mock before live use.
Require a clean throwaway call and user approval before the pilot. Check every JSON event.
Any tool or command voids the call. Stop and report it. Stop also on unverifiable events.
Keep only safe event types, numeric usage and sanitized records. Never retain raw logs,
credentials, personal paths, email addresses or conversation identifiers.

## Pilot and batch

Run three new medium plain calls on each of all 12 tasks, 36 in total. Score only after
all 36 slots finish. Apply the original pilot rule on this model alone. All three must
reply and each must use at most 50,000 output tokens including reasoning. This is a
selection limit, not a generation cutoff. At least one reply must be valid on two or
more cases. At least two cases must have a valid pilot best strictly short of the
reference, using the existing tolerance. Missing usage on a success stops the run.

Report kept tasks and wait for approval. Stop if fewer than six survive. With six,
even the minimum raw two-sided p of 0.03125 cannot pass the first Holm threshold of
0.025. Estimate actual batch generation from each retained task's mean pilot output,
assuming eight plain calls at that mean, four high at eight times it and four beat at
five times it, roughly the Sonnet ratios. This is a planning estimate only. Drafts are
reused within the batch and incur no extra calls.

For each kept task in registry order, finish eight fresh medium plain slots, then
four high plain and four medium beat slots. No other arms. Use study3.prompt_for,
including its unchanged BEAT and drafts_for rotation over the eight new plain replies.
Only mechanical CLAIM extraction is allowed before completion. If fewer than three
drafts qualify, stop and report the obstruction before proceeding. Never inspect or rate
reply text. During collection report only calls, failures, refusals, output tokens and
elapsed time, plus any mandatory stop. Score the complete batch once and stop for review.

## Failures and records

Run serially. Allow 1,800 seconds per pilot attempt and 3,600 per batch attempt.
A subscription limit pauses collection without consuming an attempt. Retry a missing
non-refused reply once only. A CLI refusal is final. Use explicit refusal or safety
signals, with no interpretation of prose. A returned answer without claims goes through
the usual checker. Three consecutive failed attempts including refusals stop the runner
pending review. Keep one record per attempt, using the successful reply or the last
attempt per slot. Refusals and exhausted slots stay in denominators as wrong on all cases.
Report missing token counts separately. Never infer zero spend from missing usage.

## Analysis

Use families.judge_reply through the existing scoring routines. Use study3.original
unchanged, comparing plain with its other seven and each other arm with all eight.
Give every task equal weight. G1 and G2 subtract the original share for plain and
high plain respectively from that for beat. Use study3.signflip on each vector of
paired differences, two-sided, and study3.holm jointly. Report means, raw and adjusted
p and individual 95% intervals by test inversion on the study3follow grid (0.001).
G1 is confirmed only for a positive mean and adjusted p below 0.05. For G2 report
direction if significant and otherwise say “not shown to differ”.

Descriptive, uncorrected results include original counts by task and arm, gap closed
as in study3report.task_figures (omit undefined gaps), originals reaching the reference
on an improving case by study3extra.kind, refusals, and mean output tokens per slot.
Use the CLI output total including reasoning once, with all three selected draft
totals added to each beat reply as in study3report.costs. Report extra failed attempts
separately. Compare observed means directly and give their ratio. Unequal spending
limits any claim about matching tokens. Do not tune efforts or select replies afterwards.

## 21 December 2026 — starting revision correction

The initial revision check returned `6cc136a`. The plan commit's actual parent is
`07c461d`, also the local main tip. The intervening commit changed the README summary
and article only. The study materials and analysis are unchanged. This was discovered
during the checkpoint A diff check, after one clean throwaway call and before any
pilot or batch call. No design decision changed.

## 21 December 2026 — checkpoint A amendments

The user approved the pilot after the clean throwaway call. No study call had run
and no study outcome was known. Two changes apply before the first pilot call.

1. If exactly six tasks are kept, the smallest possible two-sided p is 0.03125,
   above Holm's first threshold of 0.025. G1 cannot be confirmed. At checkpoint B
   ask whether to run a descriptive batch only. Require explicit approval and
   omit confirming tests in that case. The stop below six remains unchanged.
2. Compare families.claims() before and after clean() for each reply and for the
   prompt to be recorded. Also check individual prompt lines to cover all drafts
   beyond the last three claims. On a difference, stop before writing the record
   and report the call ID without exposing any reply text.

## 21 December 2026 — second pilot, before any call on the next model

At checkpoint B only the first pilot's plain-reply scores were known. No mechanism
had been run on any OpenAI model. The reason for this change, as reported at the
decision, was that plain replies on `gpt-6.3-astra` reached the best known value on
9 of 12 tasks, leaving too little room for improvement. Only three tasks passed.
No batch runs on that model. Leave its pilot untouched and do not rescore it.

Use `gpt-6.2-astra`, the next visible entry by catalogue priority after
`gpt-6.3-astra`. This uses catalogue order as the tier indicator. Its default
effort is `low` and the next level is `medium`. Set both explicitly in their
respective arms. The runner's plain_high label denotes the raised arm, now medium.

The user approved this second pilot. Repeat the offline checks at both efforts
and a clean throwaway call before collecting 36 fresh plain replies at low effort,
three for every task. Use the same runner with `--model gpt-6.2-astra` and write
only to `results/gpt-6.2-astra-pilot.jsonl` for this pilot. All isolation, event,
privacy, claim preservation, failure and timing rules stand. Apply the same keep
rule and 50,000 output token limit to this model alone after all slots finish.

Stop at B2 in every case. Below six tasks, no batch. With six, ask whether to run
a descriptive batch only, without confirming tests. With seven or more, report
kept tasks and the batch estimate and await approval. The estimate, arms, counts,
scoring and planned tests remain unchanged apart from the effort levels above.

## 21 December 2026 — checkpoint B2, before the first batch call

The user approved 112 calls on the seven tasks kept for `gpt-6.2-astra`.
Only plain pilot results were known when this decision was made. No mechanism
had been run on any OpenAI model and no batch call had been made.

With seven tasks, passing Holm's first threshold of 0.025 requires all seven
differences to have the same sign and none to be zero. This left almost no way
to confirm a result. The following replaces the joint Holm correction for this
batch and follows the Claude study's T2 design.

- G1, beat the drafts minus plain at low effort, is the sole confirming test.
  It is uncorrected and confirmed only if the exact two-sided sign-flip p is
  below 0.05 and the mean task difference is positive.
- G2, beat the drafts minus plain at medium effort, is secondary and uncorrected.
  Report the mean task difference, exact two-sided sign-flip p and 95% interval.
  At p of 0.05 or more, say “not shown to differ”.

Everything else stands. Score once after all 112 slots finish, then stop at C.

## 21 December 2026 — checkpoint D follow-up, decided after scoring the batch

The user requested this follow-up after the results at C were known. Beat the drafts
gave 26 of 28 originals against 10 of 28 for medium plain, with mean output of
9,229.964 against 3,456.714 tokens including drafts. The question is whether the
difference persists when a plain request is allowed more reasoning. G3 is secondary,
uncorrected and selected after seeing those results.

Use `gpt-6.2-astra` and the identical plain prompt. In batch task order (queens,
no3line, addchain, spread, heilbronn, snake, divchain), run four high then four
xhigh replies per task, 56 slots. Keep the same isolation, log, privacy, claim,
failure and retry rules, including the 3,600-second batch timeout. Check both
efforts offline. Write `results/gpt-6.2-astra-follow.jsonl`. Stop and report as
soon as recorded output for all follow-up attempts exceeds 1,500,000 tokens.

After completion, match by mean recorded output per slot, reasoning included,
before judging any new reply. Choose high if its mean reaches 9,230, otherwise
choose xhigh. If neither reaches 9,230, explicitly report unequal tokens. Report
both means even if the chosen arm exceeds the target. As at C, count final slot
records in arm means and report missing usage and superseded attempts separately.

Use the existing checkers to recover only the comparison values of the eight
plain batch replies per task. Score originality only for new replies against
those values. Reuse C's beat counts in task order (4, 3, 4, 4, 4, 3, 4 out of
four each). Never rerun or rescore the batch or write to its score file.
For G3 subtract the matched arm's original share from beat's per task, then
report the mean, exact two-sided sign-flip p and individual 95% interval by
the same inversion as at C. At p of 0.05 or more say “not shown to differ”.
Describe the remaining arm without a test. Score once into
`results/gpt-6.2-astra-follow-score.txt`, commit locally and stop at D.
