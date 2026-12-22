# Figures

Everything in this folder and in `article/images/` is generated. Run the three commands from the repository root.

- Python packages: `matplotlib` (charts) and `Pillow` (cropping the table and diagram images). Nothing else.
- Google Chrome is needed for the tables and the two diagrams. The default path is the macOS one; set `CHROME` to use another.

```
python figures/make_figures.py    # charts fig-03 to fig-10 into figures/
python figures/make_tables.py     # one PNG per table in article/tables.md into article/images/
python figures/make_diagrams.py   # fig-01 and fig-02 from figures/diagrams/*.html into figures/
```

Edit the numbers at the top of `make_figures.py`, the text in `article/tables.md`, or the HTML in `figures/diagrams/`, then rerun. `render_util.py` is the shared Chrome helper.
