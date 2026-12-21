"""Turns article/substack.md into article/substack.html, a page to copy and paste into an editor.

Handles only what the article uses: headings, paragraphs, bold, italics, links, images,
block quotes and bullet lists. No packages needed.

  python3 article/make_html.py
"""
import html
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

CSS = """
body { font: 18px/1.6 Georgia, serif; color: #1F2933; max-width: 720px; margin: 40px auto; padding: 0 20px; }
h1 { font: 700 34px/1.2 -apple-system, "Helvetica Neue", Arial, sans-serif; }
h2 { font: 700 24px/1.3 -apple-system, "Helvetica Neue", Arial, sans-serif; margin-top: 44px; }
img { max-width: 100%; display: block; margin: 28px auto 6px; }
blockquote { border-left: 4px solid #2A9D8F; margin: 20px 0; padding: 2px 18px; color: #374151; }
.caption { font: 14px/1.4 -apple-system, "Helvetica Neue", Arial, sans-serif; color: #6B7280; text-align: center; }
"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"(?<![\w/])(https?://[^\s<]+)", r'<a href="\1">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text


def convert(md):
    out, para, items, quote = [], [], [], []

    def flush():
        if para:
            body = inline(" ".join(para))
            if body.startswith("<img"):
                out.append(body)
            elif body.startswith("<em>") and body.endswith("</em>") and out and out[-1].startswith("<img"):
                out.append(f'<p class="caption">{body}</p>')
            else:
                out.append(f"<p>{body}</p>")
            para.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
            items.clear()
        if quote:
            out.append(f"<blockquote><p>{inline(' '.join(quote))}</p></blockquote>")
            quote.clear()

    for line in md.splitlines():
        if not line.strip():
            flush()
        elif line.startswith("#"):
            flush()
            level = len(line) - len(line.lstrip("#"))
            out.append(f"<h{level}>{inline(line[level:].strip())}</h{level}>")
        elif line.startswith("- "):
            if para or quote:
                flush()
            items.append(line[2:])
        elif line.startswith(">"):
            if para or items:
                flush()
            quote.append(line[1:].strip())
        else:
            if items or quote:
                flush()
            para.append(line.strip())
    flush()
    return "\n".join(out)


def main():
    md = (HERE / "substack.md").read_text(encoding="utf-8")
    title = md.splitlines()[0].lstrip("# ").strip()
    page = (
        f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{html.escape(title)}</title>\n'
        f"<style>{CSS}</style>\n</head>\n<body>\n{convert(md)}\n</body>\n</html>\n"
    )
    (HERE / "substack.html").write_text(page, encoding="utf-8")
    print("wrote", HERE / "substack.html")


if __name__ == "__main__":
    main()
