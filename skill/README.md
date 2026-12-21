# The skill, kept for the record

This folder holds the Claude skill that the studies' prompts were packaged into, as it was last tested.
**It is not a release.** The tests did not support publishing it as a tested tool, and the reasons are in section 3.8 of the report and in "The skill, tested" in [`docs/research.md`](../docs/research.md).

In short:

- **No level beat a plain request with the thinking effort raised,** on either model.
- **Claude Sonnet 5.5 skipped the draft step** unless the level was named in the request.
- **A call costs many times a plain one.** On Claude Opus 5.5 a level 3 call on a scored task cost a median $1.12, against $0.06 without the skill.
- **For a different answer to an open request, one line does most of what the skill does.**

## What is here

| Path | What it is |
|---|---|
| `creativity-booster/` | The skill as last tested (the fourth frozen text): `SKILL.md`, `references/texts.md` with the prompt texts, and `evals/` |
| `creativity-booster-workspace/` | The three earlier frozen texts, so each test run can be matched to the text it ran on |
| `sources.md` | Each claim the skill's text makes, and the result it rests on |
| `test-results/` | Three worked runs and their benchmark |

The scripts in `lab/` read `creativity-booster/references/texts.md`, so the folder has to stay where it is for them to run.

If you want to use what the studies support, you do not need the skill. The table in section 4 of the report gives the three prompts.
