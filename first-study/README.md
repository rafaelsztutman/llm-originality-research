# The first study

This folder is a copy of part of the first study's project, kept so that its record can be read and its puzzle results re-scored. `../research.md` summarises it in one page.

| Path | What it is |
|---|---|
| `framework.md` | The study's own record: the grid of mechanisms, how originality was scored, and the findings round by round, with corrections. |
| `fresh_session_prompt.md` | The brief it wrote for the second study. |
| `puzzles.yaml`, `tasks.yaml` | The puzzles and the open tasks. |
| `engine/` | Its code. `engine/puzzles.py` holds the checkers; `engine/mechanisms/round4.py` holds the critic prompts. |
| `data/runs/` | Sonnet and Opus answers on the 11 puzzles used in the cross-tests (rounds 4 and the one-prompt runs), with their score reports, and the score reports of the first puzzle round. |

Left out, for size or because they are not used as evidence: the raw answers of the first puzzle round (about 17 MB), the Haiku runs, the runs on local open models, caches and the open-task scoring data. Links in `framework.md` to those files do not resolve here.

The early rounds in `framework.md` ran on local open models with a judge model that was never checked against human ratings. They are part of the record, and `../research.md` does not use them as evidence.
