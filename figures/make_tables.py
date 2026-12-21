"""Turn each table in article/tables.md into article/images/<id>.png.

Run from the repo root:  python figures/make_tables.py
Needs Chrome (set CHROME to override the macOS default) and Pillow.
"""
import html
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_util import render  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "article" / "tables.md"
OUT = ROOT / "article" / "images"

CSS = """
body{margin:0;background:#fff;color:#1F2933;
 font-family:-apple-system,"Helvetica Neue",Helvetica,Arial,sans-serif;width:800px}
.wrap{padding:28px;box-sizing:border-box;width:800px}
h1{font-size:20px;font-weight:700;margin:0 0 16px;line-height:1.3}
table{border-collapse:collapse;width:100%;table-layout:fixed;font-size:15px}
th{background:#1F2933;color:#fff;text-align:left;font-weight:600;padding:10px 14px;
 vertical-align:bottom;line-height:1.3}
td{padding:10px 14px;text-align:left;vertical-align:top;border-bottom:1px solid #E5E7EB;
 line-height:1.35}
td:first-child{font-weight:600}
tr:nth-child(even) td{background:#F9FAFB}
tr.sum td{background:#E3F4F1}
.note{font-size:13px;color:#6B7280;margin-top:12px;line-height:1.4}
"""


def inline(s):
    s = html.escape(s.strip(), quote=False)
    s = re.sub(r"(\d) of (\d)", "\\1\u00a0of\u00a0\\2", s)  # keep counts on one line
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def parse(text):
    sections = []
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        lines = block.strip().splitlines()
        sec = {"id": lines[0].strip(), "title": "", "note": "", "rows": []}
        for ln in lines[1:]:
            if ln.startswith("title:"):
                sec["title"] = ln[6:].strip()
            elif ln.startswith("note:"):
                sec["note"] = ln[5:].strip()
            elif ln.startswith("|"):
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    continue
                sec["rows"].append(cells)
        sections.append(sec)
    return sections


def build(sec):
    head, body = sec["rows"][0], sec["rows"][1:]
    ncol = len(head)
    # column weights from the typical text length, clamped so no column is tiny or huge
    avail = 744.0  # table width in CSS px
    weights, mins = [], []
    for i in range(ncol):
        cells = [re.sub(r"\*\*", "", r[i]) for r in body + [head] if i < len(r)]
        avg = sum(len(c) for c in cells) / max(1, len(cells))
        longest = max(len(w) for c in cells for w in c.split())
        weights.append(min(max(avg, 8), 70) ** 0.9)
        mins.append(longest * 9.5 + 32)  # bold 15px words plus padding
    spare = max(0.0, avail - sum(mins))
    widths = [m + spare * w / sum(weights) for m, w in zip(mins, weights)]
    cols = "".join(f'<col style="width:{100*w/sum(widths):.2f}%">' for w in widths)
    th = "".join(f"<th>{inline(c)}</th>" for c in head)
    trs = []
    for r in body:
        cls = ' class="sum"' if r[0].startswith("**") else ""
        trs.append(f"<tr{cls}>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    note = f'<div class="note">{inline(sec["note"])}</div>' if sec["note"] else ""
    return (f"<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=wrap>"
            f"<h1>{inline(sec['title'])}</h1><table><colgroup>{cols}</colgroup>"
            f"<thead><tr>{th}</tr></thead><tbody>{''.join(trs)}</tbody></table>{note}</div>")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for sec in parse(SRC.read_text(encoding="utf-8")):
            f = Path(tmp) / f"{sec['id']}.html"
            f.write_text(build(sec), encoding="utf-8")
            size = render(f, OUT / f"{sec['id']}.png")
            print(sec["id"], size)


if __name__ == "__main__":
    main()
