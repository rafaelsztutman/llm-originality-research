"""Draw every chart in the article to figures/*.png.

Run from the repo root:  python figures/make_figures.py
Needs matplotlib only. All numbers below are copied from the study results;
the table or source of each block is named in a comment above it.
"""
import logging
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import to_rgb  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
OUT = Path(__file__).resolve().parent

# ---------------------------------------------------------------- style
SONNET, OPUS = "#4C78A8", "#E45756"
PLAIN, THINK, MECH, INSTR = "#B0B7C0", "#2F4B7C", "#2A9D8F", "#D9A441"
TEXT, MUTED, GRID = "#1F2933", "#6B7280", "#E5E7EB"
W = 8.0  # inches; at dpi 200 this is 1600 px
M = 0.4  # outer margin, inches

plt.rcParams.update({
    "font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 10, "text.color": TEXT, "axes.labelcolor": TEXT,
    "xtick.color": TEXT, "ytick.color": TEXT, "axes.edgecolor": "#9AA3AF",
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.facecolor": "white", "axes.axisbelow": True,
    "hatch.linewidth": 1.2,
})

# ---------------------------------------------------------------- data
# Table 3 (table-03-think-differently): original answers on the two bound tasks of study 2.
# (label, (opus k, n), (sonnet k, n))
FIG3 = [
    ("Instruction only", [
        ("“Think outside the box”", (1, 6), (0, 6)),
        ("Brainstorm twelve, then select", (2, 6), (0, 6)),
        ("A principle or another field first", (0, 6), (0, 6)),
        ("List answers with their likelihood", (0, 6), (0, 6)),
        ("Candidates and a critic", (0, 12), (0, 12)),
        ("One line asking for unusual answers", (1, 12), (0, 12)),
    ]),
    ("Plain request", [
        ("Nothing added", (1, 48), (0, 48)),
    ]),
    ("Material or rounds of work", [
        ("Keep going, with one long shot", (20, 24), (4, 24)),
        ("Beat the drafts", (18, 18), (15, 18)),
    ]),
]

# Table 4 (table-04-different-vs-better). Rows: plain, one line, candidates and a critic,
# keep going, beat the drafts.
FIG4_ROWS = ["Plain request", "One line", "Candidates and a critic", "Keep going", "Beat the drafts"]
FIG4_SHARED = {"Sonnet": [69, 10, 18, 51, 6], "Opus": [78, 18, 14, 63, 14]}  # % items also in plain replies
FIG4_SCORED = {  # original answers on scored tasks, (k, n)
    "Sonnet": [(0, 48), (0, 12), (0, 12), (4, 24), (15, 18)],
    "Opus": [(1, 48), (1, 12), (0, 12), (20, 24), (18, 18)],
}

# Confirming batch (second study, two new tasks; see table-05-confirming-tests): original replies
# per arm, (k, n). Arm name, colour by kind of arm, hatch.
FIG5_ARMS = [("Plain", PLAIN, None), ("One line", INSTR, None),
             ("Plain at high effort", THINK, None), ("Keep going", MECH, None),
             ("Beat the drafts", MECH, "////")]
FIG5 = {
    "Sonnet, permutations": [(0, 24), (0, 20), (0, 20), (2, 20), (0, 20)],
    "Sonnet, graphs": [(0, 24), (2, 20), (4, 20), (4, 20), (17, 20)],
    "Opus, permutations": [(0, 24), (0, 20), (0, 20), (0, 20), (4, 20)],
    "Opus, graphs": [(1, 24), (0, 20), (1, 20), (13, 20), (18, 20)],
}

# Table 6 (table-06-third-study-sonnet) and table 7 (table-07-third-study-opus).
SONNET_COLS = ["Plain", "Plain at\neffort high", "Beat the\ndrafts", "Level 4"]
SONNET_ROWS = [
    ("Queens on a board", [(1, 8), (2, 4), (4, 4), (4, 4)]),
    ("Addition chains", [(0, 8), (4, 4), (4, 4), (2, 4)]),
    ("Worst inputs for a sort", [(0, 8), (4, 4), (0, 4), (2, 4)]),
    ("Points spread in a square", [(1, 8), (4, 4), (3, 4), (2, 4)]),
    ("Points with no small triangle", [(2, 8), (4, 4), (2, 4), (3, 4)]),
    ("Longest path in a cube", [(2, 8), (2, 4), (4, 4), (3, 4)]),
    ("Longest divisor chain", [(1, 8), (3, 4), (2, 4), (4, 4)]),
]
SONNET_ALL = [(7, 56), (23, 28), (19, 28), (20, 28)]
OPUS_COLS = ["Plain", "Plain at\neffort high", "Keep going", "Beat the\ndrafts", "Level 4"]
OPUS_ROWS = [
    ("Points spread in a square", [(0, 8), (1, 4), (1, 4), (3, 4), (3, 4)]),
    ("Points with no small triangle", [(1, 8), (2, 4), (2, 4), (3, 4), (2, 4)]),
    ("Longest divisor chain", [(1, 8), (2, 4), (1, 4), (3, 4), (3, 4)]),
]
OPUS_ALL = [(2, 24), (5, 12), (4, 12), (9, 12), (8, 12)]

# Table 8 (table-08-equal-tokens): (output tokens in thousands, k, n, label, kind,
# label offset in points (x, y), ha, va). kind: think = navy circle, mech = green square,
# hollow = open navy circle. Offsets are hand placed so that no labels overlap.
FIG7 = {
    "Sonnet, 7 tasks": [
        (6.9, 7, 56, "Plain, default effort,\n7 of 56", "think", (12, 0), "left", "center"),
        (59.9, 23, 28, "Plain, effort high,\n23 of 28", "think", (0, 22), "center", "bottom"),
        (57.8, 19, 28, "Beat the drafts,\n19 of 28", "mech", (12, -30), "left", "top"),
        (48.0, 20, 28, "Level 4,\n20 of 28", "mech", (-14, 2), "right", "center"),
        (161.0, 23, 28, "Beat the drafts at\neffort high, 23 of 28\n(5 calls refused)", "mech", (4, -14), "right", "top"),
    ],
    "Opus, 3 tasks": [
        (13.4, 2, 24, "Plain, default effort,\n2 of 24", "think", (14, 0), "left", "center"),
        (68.6, 5, 12, "Plain, effort\nhigh, 5 of 12", "think", (-10, 10), "right", "bottom"),
        (137.0, 13, 18, "Better of two plain\nreplies at effort high,\n13 of 18 pairs\n(read after the fact)", "hollow", (-30, 10), "right", "bottom"),
        (152.8, 9, 12, "Beat the drafts,\n9 of 12", "mech", (8, 18), "center", "bottom"),
        (124.9, 8, 12, "Level 4,\n8 of 12", "mech", (12, -12), "left", "top"),
        (52.1, 4, 12, "Keep going,\n4 of 12", "mech", (8, -14), "left", "top"),
    ],
}

# Third study, per-arm breakdown behind table 6 and 7: (arm, reaches the best known value,
# better than every plain reply but below the best known, n).
FIG8 = {
    "Sonnet": [("Plain", 2, 5, 56), ("Plain at effort high", 11, 12, 28),
               ("Beat the drafts", 8, 11, 28), ("Level 4", 6, 14, 28)],
    "Opus": [("Plain", 0, 2, 24), ("Plain at effort high", 2, 3, 12),
             ("Beat the drafts", 3, 6, 12), ("Level 4", 3, 5, 12)],
    # The OpenAI replication (results/gpt-6.2-astra-rescore.txt, columns "best" and "original").
    "gpt-6.2-astra (OpenAI replication)": [("Plain (effort low)", 1, 4, 56), ("Plain at effort medium", 7, 3, 28),
                      ("Plain at effort high", 20, 8, 28), ("Plain at effort xhigh", 21, 7, 28),
                      ("Beat the drafts", 18, 8, 28)],
}

# Table 9 (table-09-skill-installed): original replies out of 8, (label, Sonnet, Opus).
FIG9 = [("No skill", 0, 0), ("Skill,\nlevel 2", 1, 3), ("Skill,\nlevel 3", 2, 5),
        ("Skill,\nlevel 4", 1, 6), ("No skill,\nmaximum effort", 6, 7)]


# OpenAI replication (table-11-openai; results/gpt-6.2-astra-rescore.txt): gpt-6.2-astra, seven tasks.
# (output tokens in thousands, original k, n, share of the gap closed, label, kind, then for the left
# and the right panel the label's (offset in points, ha, va)).
FIG10 = [
    (1.3, 5, 56, 0.02, "Plain, effort low", "think",
     ((14, -2), "left", "center"), ((14, 8), "left", "center")),
    (3.5, 10, 28, 0.22, "Plain, effort medium", "think",
     ((14, -4), "left", "center"), ((14, -8), "left", "center")),
    (11.9, 28, 28, 0.76, "Plain, effort high", "think",
     ((-6, 14), "center", "bottom"), ((-12, 8), "right", "bottom")),
    (17.6, 28, 28, 0.83, "Plain, effort xhigh", "think",
     ((0, -16), "center", "top"), ((-2, 14), "center", "bottom")),
    (9.2, 26, 28, 0.51, "Beat the drafts,\neffort low", "mech",
     ((-14, 4), "right", "center"), ((14, -8), "left", "center")),
]


# ---------------------------------------------------------------- helpers
def count(k, n):
    return f"{k} of {n}"


def _wrap(text, size, weight, max_in, probe):
    r = probe.canvas.get_renderer()
    for width in range(130, 20, -2):
        s = "\n".join(textwrap.wrap(text, width))
        t = probe.text(0, 0, s, fontsize=size, fontweight=weight)
        w = t.get_window_extent(r).width / probe.dpi
        t.remove()
        if w <= max_in:
            return s
    return text


def make_fig(title, subtitle, body_h):
    """Create a figure with a left-aligned bold title and grey subtitle.

    Returns (fig, H, top) where top is the height in inches used by the header and
    body_h is the height wanted below it.
    """
    probe = plt.figure(figsize=(W, 1))
    t = _wrap(title, 14, "bold", W - 2 * M, probe)
    s = _wrap(subtitle, 10, "normal", W - 2 * M, probe)
    plt.close(probe)
    nt, ns = t.count("\n") + 1, s.count("\n") + 1
    top = 0.38 + 0.26 * nt + 0.1 + 0.2 * ns + 0.2
    H = top + body_h
    fig = plt.figure(figsize=(W, H))
    y = H - 0.38
    fig.text(M / W, y / H, t, fontsize=14, fontweight="bold", va="top", ha="left")
    y -= 0.26 * nt + 0.1
    fig.text(M / W, y / H, s, fontsize=10, color=MUTED, va="top", ha="left", linespacing=1.3)
    return fig, H, top


def axes_in(fig, H, left, bottom, width, height):
    return fig.add_axes([left / W, bottom / H, width / W, height / H])


def finish(fig, name):
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)
    print("wrote", name)


def style_h(ax):
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.yaxis.grid(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="both", length=0)
    ax.tick_params(axis="x", labelsize=9.5, colors=MUTED, pad=4)


def pct_ticks(ax, last="100%"):
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", last])


def label_bar(ax, y, val, text, axis_in, size=9, inside_from=80):
    """Value label beside a bar, or inside it (white) when the bar is long."""
    fw = len(text) * size * 0.0075  # rough text width in inches
    if val >= inside_from and fw < val / 100 * axis_in - 0.12:
        ax.text(val - 1.5, y, text, ha="right", va="center", fontsize=size, color="white", fontweight="bold")
    else:
        ax.text(val + 1.5, y, text, ha="left", va="center", fontsize=size, color=TEXT)


def model_legend(fig, x_in, top_y_in, H, opus_first=False):
    handles = [Patch(facecolor=SONNET, label="Sonnet"), Patch(facecolor=OPUS, label="Opus")]
    if opus_first:
        handles.reverse()
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(x_in / W, top_y_in / H), ncol=2,
               frameon=False, fontsize=10, handlelength=1.1, handleheight=1.0, columnspacing=1.4,
               borderaxespad=0, handletextpad=0.5)


# ---------------------------------------------------------------- fig 03
def fig03():
    unit, left, aw = 0.42, 2.75, 4.55
    rows, y, headers, seps = [], 0.0, [], []
    for gi, (gname, items) in enumerate(FIG3):
        if gi:
            seps.append(y)
            y += 0.1
        headers.append((gname, y + 0.4))
        y += 0.9
        for it in items:
            rows.append((y + 0.5, it))
            y += 1.0
    total = y
    plot_h = total * unit
    fig, H, top = make_fig("Telling the model to think differently did not make its answers better",
                           "Share of original answers on the two bound tasks of the second study, by what was added to the prompt",
                           0.4 + plot_h + 0.65)
    ax = axes_in(fig, H, left, 0.6, aw, plot_h)
    ax.set_ylim(total, 0)
    for yc, (lab, opus, sonnet) in rows:
        for dy, (k, n), col in ((-0.2, opus, OPUS), (0.2, sonnet, SONNET)):
            v = 100 * k / n
            ax.barh(yc + dy, v, height=0.36, color=col, zorder=3)
            label_bar(ax, yc + dy, v, count(k, n), aw)
    ax.set_yticks([r[0] for r in rows])
    ax.set_yticklabels(["\n".join(textwrap.wrap(r[1][0], 30)) for r in rows], fontsize=10)
    pct_ticks(ax)
    style_h(ax)
    ax.tick_params(axis="y", pad=8)
    trans = ax.get_yaxis_transform()
    x0 = -(left - M) / aw
    for gname, gy in headers:
        ax.text(x0, gy, gname.upper(), transform=trans, fontsize=8.5, color=MUTED,
                fontweight="bold", va="center", ha="left", clip_on=False)
    for sy in seps:
        ax.plot([x0, 1.0], [sy, sy], transform=trans, color="#CBD2D9", lw=0.9, clip_on=False)
    model_legend(fig, left, H - top + 0.05, H, opus_first=True)
    finish(fig, "fig-03-think-differently.png")


# ---------------------------------------------------------------- fig 04
def fig04():
    unit, n, aw = 0.62, len(FIG4_ROWS), 2.4
    plot_h = n * unit
    fig, H, top = make_fig("A different answer and a better answer need different prompts",
                           "Left: open requests, lower is further from the usual answers. Right: scored tasks, higher is better",
                           0.75 + plot_h + 0.65)
    lefts = (2.2, 5.2)
    panels = [("Items also found in plain replies", FIG4_SHARED, True),
              ("Original answers on scored tasks", FIG4_SCORED, False)]
    for (title, data, is_pct), l in zip(panels, lefts):
        ax = axes_in(fig, H, l, 0.6, aw, plot_h)
        ax.set_ylim(n - 0.5, -0.5)
        for i in range(n):
            for dy, m, col in ((-0.2, "Sonnet", SONNET), (0.2, "Opus", OPUS)):
                if is_pct:
                    v, t = data[m][i], f"{data[m][i]}%"
                else:
                    k, nn = data[m][i]
                    v, t = 100 * k / nn, count(k, nn)
                ax.barh(i + dy, v, height=0.36, color=col, zorder=3)
                label_bar(ax, i + dy, v, t, aw)
        pct_ticks(ax)
        style_h(ax)
        ax.set_yticks(range(n))
        ax.set_yticklabels(FIG4_ROWS if l == lefts[0] else [], fontsize=10)
        ax.tick_params(axis="y", pad=8)
        ax.set_title(title, loc="left", fontsize=10.5, fontweight="bold", pad=10, x=-0.0)
    model_legend(fig, lefts[0], H - top + 0.05, H)
    finish(fig, "fig-04-different-vs-better.png")


# ---------------------------------------------------------------- fig 05
def fig05():
    unit, pw = 0.38, 1.85
    ph = 5 * unit
    gap = 0.85
    fig, H, top = make_fig("The confirming batch: beat the drafts held on both models, mostly on one task",
                           "Original replies on two tasks the prompts had never been run on. 24 plain replies and 20 of each other arm per cell",
                           0.35 + 2 * ph + gap + 0.6)
    lefts = (1.8, 5.35)
    pw = 1.85
    for idx, name in enumerate(FIG5):
        r, c = divmod(idx, 2)
        bottom = 0.5 + (1 - r) * (ph + gap)
        ax = axes_in(fig, H, lefts[c], bottom, pw, ph)
        ax.set_ylim(4.5, -0.5)
        for i, ((arm, col, hatch), (k, nn)) in enumerate(zip(FIG5_ARMS, FIG5[name])):
            v = 100 * k / nn
            ax.barh(i, v, height=0.64, color=col, zorder=3, hatch=hatch,
                    edgecolor="white" if hatch else col, lw=0)
            label_bar(ax, i, v, count(k, nn), pw, inside_from=101)
        pct_ticks(ax, "100%")
        ax.set_xticklabels(["0", "", "50", "", "100%"])
        style_h(ax)
        ax.set_yticks(range(5))
        ax.set_yticklabels([a[0] for a in FIG5_ARMS], fontsize=9.5)
        ax.tick_params(axis="y", pad=6)
        ax.set_title(name, loc="left", fontsize=10.5, fontweight="bold", pad=8)
    finish(fig, "fig-05-confirming-batch.png")


# ---------------------------------------------------------------- fig 06
def shade(share):
    return tuple(1 + (c - 1) * share for c in to_rgb(MECH))


def heat(ax, cols, rows, allrow, cw, rh, label_w):
    """Grid in inch units: x from -label_w to ncol*cw, y downward."""
    ncol = len(cols)
    ax.set_xlim(-label_w, 5 * cw)
    ax.set_ylim((len(rows) + 1) * rh + 0.2 * rh, -1.0 * rh)
    ax.axis("off")
    for j, c in enumerate(cols):
        ax.text(j * cw + cw / 2, -0.1 * rh, c, ha="center", va="bottom", fontsize=9.5,
                fontweight="bold", linespacing=1.15)
    for i, (lab, cells) in enumerate(rows + [("All tasks", allrow)]):
        last = i == len(rows)
        y = i * rh + (0.12 * rh if last else 0)
        ax.text(-0.1, y + rh / 2, lab, ha="right", va="center", fontsize=10,
                fontweight="bold" if last else "normal")
        for j, (k, n) in enumerate(cells):
            s = k / n
            ax.add_patch(Rectangle((j * cw + 0.02 * cw, y + 0.04 * rh), cw * 0.96, rh * 0.92,
                                   facecolor=shade(s), edgecolor=GRID if s < 0.05 else "none", lw=0.7))
            ax.text(j * cw + cw / 2, y + rh / 2, count(k, n), ha="center", va="center", fontsize=10,
                    fontweight="bold" if last else "normal", color=TEXT)
    ysep = len(rows) * rh + 0.04 * rh
    ax.plot([-label_w, ncol * cw], [ysep, ysep], color=TEXT, lw=1.8, clip_on=False)


def fig06():
    cw, rh, label_w = 1.05, 0.34, 2.15
    s_h = (len(SONNET_ROWS) + 1) * rh + 1.2 * rh + 0.12 * rh
    o_h = (len(OPUS_ROWS) + 1) * rh + 1.2 * rh + 0.12 * rh
    fig, H, top = make_fig("Third study: beat the drafts beats a plain request, and so does thinking longer",
                           "Original replies per task. 8 plain replies and 4 of each other arm per task",
                           0.3 + 0.3 + s_h + 0.2 + 0.3 + o_h + 0.1)
    gw = label_w + 5 * cw
    left = M + 0.0
    y0 = H - top - 0.3 - s_h
    ax1 = axes_in(fig, H, left, y0, gw, s_h)
    heat(ax1, SONNET_COLS, SONNET_ROWS, SONNET_ALL, cw, rh, label_w)
    fig.text(left / W, (y0 + s_h + 0.02) / H, "Sonnet, 7 tasks", fontsize=11, fontweight="bold", va="bottom")
    y1 = y0 - 0.2 - 0.3 - o_h
    ax2 = axes_in(fig, H, left, y1, gw, o_h)
    heat(ax2, OPUS_COLS, OPUS_ROWS, OPUS_ALL, cw, rh, label_w)
    fig.text(left / W, (y1 + o_h + 0.02) / H, "Opus, 3 tasks, descriptive only", fontsize=11,
             fontweight="bold", va="bottom")
    finish(fig, "fig-06-third-study.png")


# ---------------------------------------------------------------- fig 07
def fig07():
    ph = 4.5
    fig, H, top = make_fig("For the same tokens, thinking longer did as well as the prompts",
                           "Share of original replies against output tokens a reply, with draft calls counted. Third study and its follow-ups",
                           0.7 + 0.6 + ph)
    pw = 3.0
    lefts = (1.0, 4.65)
    for (name, pts), l in zip(FIG7.items(), lefts):
        ax = axes_in(fig, H, l, 0.65, pw, ph)
        ax.set_xlim(0, 180)
        ax.set_ylim(-4, 104)
        ax.set_xticks(range(0, 181, 30))
        ax.set_yticks(range(0, 101, 25))
        ax.set_yticklabels([f"{v}%" for v in range(0, 101, 25)])
        ax.yaxis.grid(True, color=GRID, lw=0.8)
        ax.tick_params(length=0, labelsize=9.5, colors=MUTED)
        ax.spines["left"].set_color("#9AA3AF")
        ax.spines["bottom"].set_color("#9AA3AF")
        ax.set_xlabel("Output tokens a reply (thousands)", fontsize=9.5, color=TEXT, labelpad=6)
        if l == lefts[0]:
            ax.set_ylabel("Share of original replies", fontsize=9.5, color=TEXT, labelpad=6)
        ax.set_title(name, loc="left", fontsize=10.5, fontweight="bold", pad=8)
        line = sorted([p for p in pts if p[4] == "think"], key=lambda p: p[0])
        ax.plot([p[0] for p in line], [100 * p[1] / p[2] for p in line], color=THINK, lw=2, zorder=2)
        for p in [p for p in pts if p[4] == "hollow"]:
            ax.plot([line[-1][0], p[0]], [100 * line[-1][1] / line[-1][2], 100 * p[1] / p[2]],
                    color=THINK, lw=2, ls=(0, (3, 2)), zorder=2)
        for x, k, n, lab, kind, off, ha, va in pts:
            yv = 100 * k / n
            if kind == "think":
                ax.scatter([x], [yv], s=120, color=THINK, zorder=4)
            elif kind == "hollow":
                ax.scatter([x], [yv], s=120, facecolor="white", edgecolor=THINK, linewidths=2.2, zorder=4)
            else:
                ax.scatter([x], [yv], s=120, color=MECH, marker="s", zorder=4)
            ax.annotate(lab, (x, yv), xytext=off, textcoords="offset points", ha=ha, va=va,
                        fontsize=9, color=TEXT, linespacing=1.2, zorder=5,
                        arrowprops=dict(arrowstyle="-", color="#9AA3AF", lw=0.8, shrinkA=1, shrinkB=7))
    handles = [Line2D([0], [0], color=THINK, lw=2, marker="o", ms=8, label="Plain request, more thinking"),
               Line2D([0], [0], color=MECH, lw=0, marker="s", ms=8, label="Prompt mechanism")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(lefts[0] / W, (H - top + 0.05) / H),
               ncol=2, frameon=False, fontsize=10, borderaxespad=0, columnspacing=2.0)
    finish(fig, "fig-07-tokens-vs-original.png")


# ---------------------------------------------------------------- fig 08
def fig08():
    c1, c2, c3 = "#1F7A6F", "#9BD3CB", GRID
    unit, gap = 0.5, 0.7
    heights = [unit * len(rows) for rows in FIG8.values()]
    fig, H, top = make_fig("No original reply went past what was already known",
                           "Third study and its repeat on an OpenAI model. Replies that reach the best known value, "
                           "replies that only improve on the plain replies, and the rest",
                           0.95 + sum(heights) + gap * (len(heights) - 1) + 0.9)
    left, aw = 1.95, 5.2
    handles = [Patch(facecolor=c1, label="Reaches the best known value"),
               Patch(facecolor=c2, label="Better than every plain reply, below the best known"),
               Patch(facecolor=c3, label="Not original")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(M / W, (H - top + 0.05) / H), ncol=1,
               frameon=False, fontsize=9.5, handlelength=1.1, handleheight=1.0, borderaxespad=0,
               labelspacing=0.45)
    for ri, (model, rows) in enumerate(FIG8.items()):
        ph = heights[ri]
        bottom = 0.7 + sum(heights[ri + 1:]) + gap * (len(heights) - 1 - ri)
        ax = axes_in(fig, H, left, bottom, aw, ph)
        ax.set_ylim(len(rows) - 0.5, -0.5)
        ax.set_xlim(0, 100)
        for i, (arm, a, b, n) in enumerate(rows):
            va_, vb = 100 * a / n, 100 * b / n
            ax.barh(i, va_, height=0.62, color=c1, zorder=3)
            ax.barh(i, vb, left=va_, height=0.62, color=c2, zorder=3)
            ax.barh(i, 100 - va_ - vb, left=va_ + vb, height=0.62, color=c3, zorder=3)
            for start, v, cnt, tc in ((0, va_, a, "white"), (va_, vb, b, TEXT)):
                if cnt > 0 and v / 100 * aw >= 0.17:
                    ax.text(start + v / 2, i, str(cnt), ha="center", va="center", fontsize=9.5,
                            fontweight="bold", color=tc, zorder=4)
            ax.text(101.5, i, f"of {n}", ha="left", va="center", fontsize=9.5, color=MUTED, clip_on=False)
        ax.set_yticks(range(len(rows)))
        ax.set_yticklabels([r[0] for r in rows], fontsize=10)
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
        ax.tick_params(length=0, pad=8)
        ax.tick_params(axis="x", labelsize=9.5, colors=MUTED, pad=4)
        for sp in ("left", "bottom"):
            ax.spines[sp].set_visible(False)
        ax.set_title(model, loc="left", fontsize=10.5, fontweight="bold", pad=8)
    fig.text(M / W, 0.22 / H, "No reply went above a best known value.", fontsize=9, color=MUTED, va="bottom")
    finish(fig, "fig-08-what-original-means.png")


# ---------------------------------------------------------------- fig 09
def fig09():
    ph = 2.9
    fig, H, top = make_fig("As an installed skill, no level beat a plain request with the effort raised",
                           "Original replies out of 8 on two bound tasks, with the skill run inside Claude Code",
                           0.5 + ph + 0.75)
    ax = axes_in(fig, H, 0.95, 0.75, W - 1.5, ph)
    bw = 0.34
    for i, (lab, s, o) in enumerate(FIG9):
        for dx, v, col in ((-bw / 2 - 0.01, s, SONNET), (bw / 2 + 0.01, o, OPUS)):
            ax.bar(i + dx, v, width=bw, color=col, zorder=3)
            ax.text(i + dx, v + 0.15, str(v), ha="center", va="bottom", fontsize=10)
    ax.set_ylim(0, 8.6)
    ax.set_yticks(range(0, 9))
    ax.set_xticks(range(len(FIG9)))
    ax.set_xticklabels([f[0] for f in FIG9], fontsize=10)
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.tick_params(length=0, pad=6)
    ax.tick_params(axis="y", labelsize=9.5, colors=MUTED)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color("#9AA3AF")
    ax.set_ylabel("Original replies out of 8", fontsize=9.5, labelpad=10)
    model_legend(fig, 0.95, H - top + 0.05, H)
    finish(fig, "fig-09-skill-installed.png")


# ---------------------------------------------------------------- fig 10
def fig10():
    ph = 4.3
    fig, H, top = make_fig("On an OpenAI model too, more thinking caught up with the prompt",
                           "gpt-6.2-astra, seven tasks, output tokens a reply with draft calls counted. "
                           "The two highest effort levels were run after the batch was scored",
                           0.7 + 0.6 + ph)
    pw = 3.0
    lefts = (1.0, 4.65)
    panels = (("Share of original replies", lambda p: 100 * p[1] / p[2], lambda p: count(p[1], p[2])),
              ("Share of the gap to the best known closed", lambda p: 100 * p[3], lambda p: f"{p[3]:.2f}"))
    for j, ((name, val, text), l) in enumerate(zip(panels, lefts)):
        ax = axes_in(fig, H, l, 0.65, pw, ph)
        ax.set_xlim(0, 21)
        ax.set_ylim(-4, 122)
        ax.set_xticks(range(0, 21, 5))
        ax.set_yticks(range(0, 101, 25))
        ax.set_yticklabels([f"{v}%" for v in range(0, 101, 25)])
        ax.yaxis.grid(True, color=GRID, lw=0.8)
        ax.tick_params(length=0, labelsize=9.5, colors=MUTED)
        ax.spines["left"].set_color("#9AA3AF")
        ax.spines["bottom"].set_color("#9AA3AF")
        ax.set_xlabel("Output tokens a reply (thousands)", fontsize=9.5, color=TEXT, labelpad=6)
        ax.set_title(name, loc="left", fontsize=10.5, fontweight="bold", pad=8)
        line = sorted([p for p in FIG10 if p[5] == "think"], key=lambda p: p[0])
        ax.plot([p[0] for p in line], [val(p) for p in line], color=THINK, lw=2, zorder=2)
        for p in FIG10:
            x, yv, kind_, (off, ha, va) = p[0], val(p), p[5], p[6 + j]
            if kind_ == "think":
                ax.scatter([x], [yv], s=120, color=THINK, zorder=4)
            else:
                ax.scatter([x], [yv], s=120, color=MECH, marker="s", zorder=4)
            ax.annotate(f"{p[4]},\n{text(p)}", (x, yv), xytext=off, textcoords="offset points", ha=ha, va=va,
                        fontsize=9, color=TEXT, linespacing=1.2, zorder=5,
                        arrowprops=dict(arrowstyle="-", color="#9AA3AF", lw=0.8, shrinkA=1, shrinkB=7))
    handles = [Line2D([0], [0], color=THINK, lw=2, marker="o", ms=8, label="Plain request, more thinking"),
               Line2D([0], [0], color=MECH, lw=0, marker="s", ms=8, label="Prompt mechanism")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(lefts[0] / W, (H - top + 0.05) / H),
               ncol=2, frameon=False, fontsize=10, borderaxespad=0, columnspacing=2.0)
    finish(fig, "fig-10-openai-replication.png")


if __name__ == "__main__":
    for f in (fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10):
        f()
