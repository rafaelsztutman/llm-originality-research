# The article

The findings written as an article, for publishing on a platform that does not render tables.

| File | What it is |
|---|---|
| `substack.md` | The article text, with each image at the place it goes |
| `substack.html` | The same text rendered, for copying into a rich-text editor. Made by `python3 article/make_html.py` |
| `tables.md` | The source of every table, one section per table |
| `images/` | One PNG per table, made from `tables.md` by `figures/make_tables.py` |

The charts and diagrams the article uses are in [`../figures/`](../figures/).

## Publishing it

1. Open `substack.html` in a browser, select all, copy, and paste into the editor.
2. Images do not travel with the paste. Upload each one where its placeholder is, in this order:

| Order | File |
|---|---|
| 1 | `figures/fig-07-tokens-vs-original.png` (also the cover image) |
| 2 | `figures/fig-02-how-original-is-scored.png` |
| 3 | `figures/fig-03-think-differently.png` |
| 4 | `figures/fig-04-different-vs-better.png` |
| 5 | `article/images/table-05-confirming-tests.png` |
| 6 | `figures/fig-06-third-study.png` |
| 7 | `article/images/table-08-equal-tokens.png` |
| 8 | `figures/fig-08-what-original-means.png` |
| 9 | `figures/fig-09-skill-installed.png` |
| 10 | `article/images/table-11-openai.png` |
| 11 | `figures/fig-10-openai-replication.png` |
| 12 | `article/images/table-10-what-to-do.png` |

The other table images (`table-01` to `table-04`, `table-06`, `table-07`, `table-09`) are there in case a longer version of the article wants them.
