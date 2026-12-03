#!/usr/bin/env python3
"""Static checks for a plan walkthrough page.

Usage: python3 check_page.py <page.html>
Exits 1 when it finds an error. Warnings and notes need a human look.
"""
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
FONT_HOSTS = ("https://fonts.googleapis.com", "https://fonts.gstatic.com")
EXTERNAL_MEDIA = {"img", "iframe", "video", "audio", "source", "object", "embed", "image"}
# Approximate advance width per character, in px, for the skeleton's SVG text classes.
CHAR_W = {"t": 7.5, "s": 6.0, "l": 5.6}
LITERAL_COLOR = re.compile(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(")


def num(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.warns, self.notes = [], [], [], []
        self.ids, self.refs, self.figures, self.svgs = {}, [], [], []
        self.svg = self.text = None
        self.title, self.style, self.footer, self.prose = "", "", "", ""
        self.has_ask = False

    def inside(self, tag=None, cls=None):
        for t, a, _ in self.stack:
            if (tag is None or t == tag) and (cls is None or cls in a.get("class", "").split()):
                return True
        return False

    def handle_starttag(self, tag, attrs):
        self.open(tag, dict(attrs))
        if tag not in VOID:
            self.stack.append((tag, dict(attrs), self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        self.open(tag, dict(attrs))

    def open(self, tag, a):
        line = self.getpos()[0]
        if "id" in a:
            if a["id"] in self.ids:
                self.errors.append(f"line {line}: duplicate id '{a['id']}' (first on line {self.ids[a['id']]})")
            self.ids.setdefault(a["id"], line)
            if a["id"] == "ask":
                self.has_ask = True
        for key, value in a.items():
            for ref in re.findall(r"url\(#([^)]+)\)", value or ""):
                self.refs.append((line, ref))
        if tag == "link" and not (a.get("href") or "").startswith(FONT_HOSTS):
            self.errors.append(f"line {line}: <link> to {a.get('href')!r}; only Google Fonts may load")
        if tag == "script":
            self.warns.append(f"line {line}: <script> found; the walkthrough should not need one")
            if a.get("src"):
                self.errors.append(f"line {line}: external script {a['src']!r}")
        if tag in EXTERNAL_MEDIA:
            src = a.get("src") or a.get("href") or ""
            if src and not src.startswith(("data:", "#")):
                self.errors.append(f"line {line}: <{tag}> loads {src!r}; inline it instead")
        if tag == "table" and not self.inside(cls="tablewrap"):
            self.warns.append(f"line {line}: table outside .tablewrap will not scroll on a phone")
        if tag == "figure":
            self.figures.append({"line": line, "caption": False, "svg": False})
        if tag == "figcaption" and self.figures:
            self.figures[-1]["caption"] = True
        if tag == "svg" and self.svg is None:
            self.svg = {"line": line, "label": a.get("aria-label", ""), "rects": [], "texts": [], "arrows": 0, "arrow_labels": 0}
            if not a.get("viewbox"):
                self.errors.append(f"line {line}: <svg> without viewBox")
            if a.get("role") != "img" or not a.get("aria-label"):
                self.warns.append(f"line {line}: <svg> needs role=\"img\" and an aria-label stating its claim")
            if not self.inside(cls="scroll"):
                self.warns.append(f"line {line}: <svg> outside a .scroll container shrinks on a phone")
            if self.figures and self.inside(tag="figure"):
                self.figures[-1]["svg"] = True
            else:
                self.warns.append(f"line {line}: <svg> not inside a <figure>")
        if self.svg is not None:
            classes = a.get("class", "").split()
            if a.get("marker-end") or a.get("marker-start"):
                self.svg["arrows"] += 1
            for attr in ("fill", "stroke", "style"):
                if LITERAL_COLOR.search(a.get(attr) or ""):
                    self.warns.append(f"line {line}: literal colour in {attr}=; use the CSS tokens so both themes work")
            if tag == "rect" and None not in (num(a.get("x")), num(a.get("y")), num(a.get("width")), num(a.get("height"))):
                self.svg["rects"].append((num(a["x"]), num(a["y"]), num(a["width"]), num(a["height"])))
            if tag == "text":
                kind = next((c for c in classes if c in CHAR_W), None)
                self.text = {"line": line, "x": num(a.get("x")), "y": num(a.get("y")), "kind": kind,
                             "middle": a.get("text-anchor") == "middle", "content": ""}
                if "l" in classes or "warnt" in classes:
                    self.svg["arrow_labels"] += 1

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"line {self.getpos()[0]}: stray </{tag}>")
            return
        open_tag, _, open_line = self.stack.pop()
        if open_tag != tag:
            self.errors.append(f"line {self.getpos()[0]}: </{tag}> closes <{open_tag}> opened on line {open_line}")
        if tag == "text" and self.text is not None:
            self.svg["texts"].append(self.text)
            self.text = None
        if tag == "svg" and self.svg is not None and not self.inside(tag="svg"):
            self.svgs.append(self.svg)
            self.svg = None
        if tag == "figure" and self.figures:
            fig = self.figures.pop()
            if fig["svg"] and not fig["caption"]:
                self.warns.append(f"line {fig['line']}: figure without a figcaption")

    def handle_data(self, data):
        if self.text is not None:
            self.text["content"] += data
        if self.inside(tag="title"):
            self.title += data
        elif self.inside(tag="style"):
            self.style += data
        elif not self.inside(tag="script"):
            self.prose += data
        if self.inside(tag="footer"):
            self.footer += data


def check(path):
    with open(path, encoding="utf-8") as handle:
        page = Page()
        page.feed(handle.read())
        page.close()
    for tag, _, line in page.stack:
        page.errors.append(f"line {line}: <{tag}> never closed")
    for line, ref in page.refs:
        if ref not in page.ids:
            page.errors.append(f"line {line}: url(#{ref}) points at a missing id")

    words = page.title.split()
    if not 2 <= len(words) <= 4 or re.search(r"[:—]", page.title):
        page.warns.append(f"title {page.title.strip()!r}: use a 2 to 4 word name, no colon or dash")
    for needle in ("prefers-color-scheme: dark", ':root:not([data-theme="light"])', ':root[data-theme="dark"]'):
        if needle not in page.style:
            page.warns.append(f"style is missing {needle!r}; the page must follow both themes")
    for n, line in enumerate(page.style.splitlines(), 1):
        if LITERAL_COLOR.search(line) and "--" not in line:
            page.warns.append(f"style line {n}: literal colour outside a token definition: {line.strip()[:70]}")
    if "—" in page.prose:
        page.warns.append(f"{page.prose.count(chr(0x2014))} em dash(es) in the text; rewrite as plain sentences")
    if not re.search(r"[\w-]+/[\w./-]+|\w+\.md\b", page.footer):
        page.warns.append("footer does not cite the plan's path")
    if not page.has_ask:
        page.warns.append("no section with id=\"ask\" (What I need from you)")

    for i, svg in enumerate(page.svgs, 1):
        name = f"svg {i} (line {svg['line']})"
        if svg["arrow_labels"] < svg["arrows"]:
            page.notes.append(f"{name}: {svg['arrows']} arrows, {svg['arrow_labels']} arrow labels; unlabelled arrows are fine only when the caption says what they mean")
        for text in svg["texts"]:
            if not (text["middle"] and text["kind"] in ("t", "s") and text["x"] is not None and text["y"] is not None):
                continue
            boxes = [r for r in svg["rects"] if r[0] <= text["x"] <= r[0] + r[2] and r[1] <= text["y"] - 4 <= r[1] + r[3]]
            if not boxes:
                continue
            width = min(boxes, key=lambda r: r[2] * r[3])[2]
            estimate = len(text["content"].strip()) * CHAR_W[text["kind"]]
            if estimate > width - 8:
                page.warns.append(f"line {text['line']}: '{text['content'].strip()}' is about {estimate:.0f}px wide in a {width:.0f}px box")

    for label, items in (("ERROR", page.errors), ("WARN", page.warns), ("NOTE", page.notes)):
        for item in items:
            print(f"{label}: {item}")
    print(f"{len(page.svgs)} diagrams, {len(page.errors)} errors, {len(page.warns)} warnings, {len(page.notes)} notes")
    return 1 if page.errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(check(sys.argv[1]))
