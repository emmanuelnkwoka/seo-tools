#!/usr/bin/env python3
"""Build the XPATSOFT Global Research & Product Blueprint into one self-contained HTML file.

Usage:  python3 src/build.py            (run from the repository root)
        python3 src/build.py --check    (build, then validate anchors, ids and references)

The fragments in src/ are concatenated in filename order. The references list is
generated from src/references.py so that the numbering can never drift from the
citations in the text.
"""
import os
import re
import sys
import html
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "XPATSOFT_GLOBAL_RESEARCH_AND_PRODUCT_BLUEPRINT_2027.html")

sys.path.insert(0, HERE)
import references  # noqa: E402

FRAGMENTS = [
    "00-head.html",
    "10-nav.html",
    "20-front.html",
    "30-r1-exec.html",
    "31-r2-nigeria.html",
    "32-r3-onitsha.html",
    "33-r4-competitors.html",
    "34-r5-gap.html",
    "35-r6-web.html",
    "36-r7-android.html",
    "37-r8-pos.html",
    "38-r9-payments.html",
    "39-r10-marketplace.html",
    "40-r11-logistics.html",
    "41-r12-marketing.html",
    "42-r13-bi.html",
    "43-r14-revenue.html",
    "44-r15-security.html",
    "45-r16-validation.html",
    "46-r17-roadmap.html",
    "47-r18-decisions.html",
    "48-references.html",
    "49-limitations.html",
    "50-tail.html",
]

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


class Checker(HTMLParser):
    """Collect ids, internal links and a tag nesting log."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.stack = []
        self.errors = []
        self.imgs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag == "img":
            self.imgs.append(a.get("src", ""))
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag == "img":
            self.imgs.append(a.get("src", ""))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"stray </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.errors.append(f"unclosed <{self.stack.pop()}> before </{tag}>")
            if self.stack:
                self.stack.pop()
        else:
            self.errors.append(f"unexpected </{tag}>")


def build():
    parts = []
    for name in FRAGMENTS:
        path = os.path.join(HERE, name)
        if not os.path.exists(path):
            raise SystemExit(f"missing fragment: {name}")
        with open(path, encoding="utf-8") as fh:
            parts.append(fh.read().rstrip("\n") + "\n")
    doc = "\n".join(parts)
    if "<!--REFS-->" not in doc:
        raise SystemExit("reference placeholder not found")
    doc = doc.replace("<!--REFS-->", references.render_references())
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(doc)
    return doc


def check(doc):
    problems = []
    c = Checker()
    c.feed(doc)
    c.close()

    # tag balance
    for e in c.errors:
        problems.append("markup: " + e)
    if c.stack:
        problems.append("markup: unclosed tags at end of document: " + ", ".join(c.stack))

    # duplicate ids
    seen = {}
    for i in c.ids:
        seen[i] = seen.get(i, 0) + 1
    dups = sorted(k for k, v in seen.items() if v > 1)
    if dups:
        problems.append("duplicate ids: " + ", ".join(dups))

    # internal links
    internal = [h for h in c.links if h.startswith("#")]
    missing = sorted({h for h in internal if h[1:] not in seen})
    if missing:
        problems.append("broken internal links: " + ", ".join(missing))

    # external links must be absolute http(s); https is preferred
    external = [h for h in c.links if not h.startswith("#")]
    bad = [h for h in external if not h.startswith("https://") and not h.startswith("http://")]
    if bad:
        problems.append("relative or malformed external links: " + ", ".join(sorted(set(bad))[:10]))
    insecure = sorted({h for h in external if h.startswith("http://")})
    if insecure:
        print("  note: http-only sources (kept because the publisher serves no https): "
              + ", ".join(insecure))

    # no external resources (self-contained file)
    res = re.findall(r'<(?:script|link|img|iframe)[^>]+(?:src|href)="([^"]+)"', doc)
    ext_res = [r for r in res if not r.startswith("#") and not r.startswith("data:")]
    if ext_res:
        problems.append("external resources loaded: " + ", ".join(sorted(set(ext_res))[:10]))

    # references
    nums = sorted(int(x) for x in re.findall(r'<li id="r(\d+)" class="ref-item">', doc))
    expected = list(range(1, len(references.REFS) + 1))
    if nums != expected:
        problems.append(f"reference list is not contiguous: {len(nums)} items, expected {len(expected)}")
    cited = sorted({int(x) for x in re.findall(r'href="#r(\d+)"', doc)})
    uncited = sorted(set(expected) - set(cited))
    if uncited:
        problems.append("references never cited: " + ", ".join(map(str, uncited)))
    over = [n for n in cited if n not in expected]
    if over:
        problems.append("citations to unknown references: " + ", ".join(map(str, over)))

    # citation label must match the reference number
    for m in re.finditer(r'<a class="ref" href="#r(\d+)">(\d+)</a>', doc):
        if m.group(1) != m.group(2):
            problems.append(f"citation label mismatch: #{m.group(1)} shows {m.group(2)}")

    # required anchors from the navigation contract
    required = re.findall(r'<a[^>]+href="#([^"]+)"', open(os.path.join(HERE, "10-nav.html"), encoding="utf-8").read())
    miss_nav = [a for a in required if a not in seen]
    if miss_nav:
        problems.append("navigation targets missing: " + ", ".join(miss_nav))

    stats = {
        "bytes": len(doc.encode("utf-8")),
        "words": len(re.sub(r"<[^>]+>", " ", doc).split()),
        "sections": len(re.findall(r'<section class="report"', doc)),
        "details": len(re.findall(r"<details", doc)),
        "tables": len(re.findall(r"<table", doc)),
        "internal_links": len(internal),
        "external_links": len(external),
        "references": len(nums),
        "cited": len(cited),
        "ids": len(c.ids),
    }
    return problems, stats


def main():
    doc = build()
    problems, stats = check(doc)
    print(f"wrote {os.path.relpath(OUT, ROOT)}")
    for k, v in stats.items():
        print(f"  {k:15s} {v:,}")
    if problems:
        print("\nVALIDATION PROBLEMS")
        for p in problems:
            print("  - " + p)
        if "--check" in sys.argv:
            raise SystemExit(1)
    else:
        print("\nvalidation: all checks passed")


if __name__ == "__main__":
    main()
