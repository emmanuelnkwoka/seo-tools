#!/usr/bin/env python3
"""Assemble the single-file 360BOS clearance report.

Usage:  python3 360bos-report/build.py [--check]

Reads head.html, s01.html .. s17.html and tail.html from this directory and
writes 360BOS_INTERNATIONAL_TRADEMARK_AND_BRAND_CLEARANCE_REPORT.html to the
repository root (the parent directory when it contains .git).  --check runs the
validation only and does not write the file.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "360BOS_INTERNATIONAL_TRADEMARK_AND_BRAND_CLEARANCE_REPORT.html"
PARTS = ["head.html"] + [f"s{i:02d}.html" for i in range(1, 18)] + ["tail.html"]


def build() -> str:
    missing = [p for p in PARTS if not (HERE / p).is_file()]
    if missing:
        sys.exit(f"missing fragments: {', '.join(missing)}")
    return "\n".join((HERE / p).read_text(encoding="utf-8").rstrip() + "\n" for p in PARTS)


def check(html: str) -> None:
    errors = []

    ids = re.findall(r'\sid="([^"]+)"', html)
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        errors.append(f"duplicate ids: {dupes}")

    anchors = set(re.findall(r'href="#([^"]+)"', html))
    unresolved = sorted(a for a in anchors if a not in set(ids))
    if unresolved:
        errors.append(f"unresolved internal anchors: {unresolved}")

    if re.search(r"\{\{[A-Za-z_][A-Za-z0-9_]*\}\}", html):
        errors.append("unreplaced placeholder found")

    for m in re.finditer(r'href="(https?://[^"]+)"', html):
        url = m.group(1)
        if " " in url:
            errors.append(f"space in URL: {url}")
    if re.search(r'<a [^>]*href=""', html):
        errors.append("empty href")

    # every <section> must be linked from the table of contents
    sections = re.findall(r'<section id="([^"]+)"', html)
    for s in sections:
        if f'href="#{s}"' not in html:
            errors.append(f"section not in table of contents: {s}")

    # evidence labels must be from the defined set
    known = {"b-v", "b-p", "b-u", "b-n", "b-x", "b-l"}
    for cls in re.findall(r'<span class="b ([a-z-]+)">', html):
        if cls not in known:
            errors.append(f"unknown evidence class: {cls}")

    src_ids = sorted(set(re.findall(r'id="src-(S\d+)"', html)), key=lambda s: int(s[1:]))
    used = sorted(set(re.findall(r'href="#src-(S\d+)"', html)), key=lambda s: int(s[1:]))
    unused = [s for s in src_ids if s not in used]
    undef = [s for s in used if s not in src_ids]
    if undef:
        errors.append(f"citations without a source row: {undef}")

    text = re.sub(r"<script.*?</script>", " ", html, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", re.sub(r"<[^>]+>", " ", text)))

    print(f"bytes            {len(html.encode('utf-8')):,}")
    print(f"words (approx.)  {words:,}")
    print(f"sections         {len(sections)}")
    ft = len(re.findall(r'class="ft[ "]', html))
    ext = len(re.findall(r'href="https?://', html))
    print(f"tables           {html.count('<table'):,}  searchable {ft:,}")
    print(f"source rows      {len(src_ids)}  (cited {len(used)}, uncited {unused or 'none'})")
    print(f"internal anchors {len(anchors)}")
    print(f"external links   {ext:,}")

    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)
    print("validation       OK")


def main() -> None:
    html = build()
    check(html)
    if "--check" in sys.argv:
        return
    out_dir = HERE.parent if (HERE.parent / ".git").exists() else HERE
    out = out_dir / NAME
    out.write_text(html, encoding="utf-8")
    print(f"written          {out}")


if __name__ == "__main__":
    main()
