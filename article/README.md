# The article

The findings written as an article, for publishing on a platform that does not render tables.

| File | What it is |
|---|---|
| `substack.md` | The article text, with each image at the place it goes |
| `substack.html` | The same text rendered, for copying into a rich-text editor. Made by `python3 article/make_html.py` |
| `tables.md` | The source of every table, one section per table |
| `images/` | One PNG per table, made from `tables.md` by `figures/make_tables.py` |
| `upload/` | Copies of the twelve images the article uses, numbered in article order. Made by `make_html.py` |

The charts and diagrams the article uses are in [`../figures/`](../figures/).

## Publishing it

1. Run `python3 article/make_html.py`. It writes `substack.html` and fills `upload/` with the article's images, numbered in the order the article uses them.
2. Open `substack.html` in a browser, select all, copy, and paste into the editor.
3. Images do not travel with the paste. Where each one goes, the pasted text has a line such as `[IMAGE 3 of 12: 03-fig-03-think-differently.png]`. Put the cursor on that line, upload the file of that name from `upload/`, and delete the line.

| Order | File in `upload/` | Where it goes |
|---|---|---|
| 1 | `01-fig-07-tokens-vs-original.png` (also the cover image) | Opening, after the sentence in bold "The prompts that work are real..." |
| 2 | `02-fig-02-how-original-is-scored.png` | "More creative" is a vibe..., after the paragraph that defines "original" |
| 3 | `03-fig-03-think-differently.png` | Telling the model to think differently did nothing, after "Same thing." |
| 4 | `04-fig-04-different-vs-better.png` | Different and better are two separate jobs, after "They need different prompts." |
| 5 | `05-table-05-confirming-tests.png` | One prompt survived every test, after "...on two tasks the prompt had never touched." |
| 6 | `06-fig-06-third-study.png` | Same section, after "...7 of 56 for a plain request." |
| 7 | `07-table-08-equal-tokens.png` | Then the control caught up, after the sentence in bold "...My prompt gave 19." |
| 8 | `08-fig-08-what-original-means.png` | Same section, at its end, after "They did not make it discover anything." |
| 9 | `09-fig-09-skill-installed.png` | The last test, after "...installed, inside Claude Code." |
| 10 | `10-table-11-openai.png` | Then I tried a different model family, after "There the pattern repeated." |
| 11 | `11-fig-10-openai-replication.png` | Same section, after the four bullets |
| 12 | `12-table-10-what-to-do.png` | What I would do now, straight after the heading |

The other table images (`table-01` to `table-04`, `table-06`, `table-07`, `table-09`) are there in case a longer version of the article wants them.
