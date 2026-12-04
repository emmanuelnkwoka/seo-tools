# BosApp Nigeria — report build sources

These files build `../BOSAPP_NIGERIA_COMPLETE_PRODUCT_AND_FEATURE_INTELLIGENCE_REPORT.html`,
a single-file, offline HTML report on the public product, website, mobile presence,
commercial model, documentation and reputation of BosApp (bosapp.ng).

## Rebuild

```
python3 build.py            # build, validate and write the report to the repository root
python3 build.py --check    # validate only (still writes the file when validation passes)
```

The script needs only the Python standard library. It writes the report to the
repository root when this directory is inside the repository; otherwise it writes to
`$BOS_OUT` or to the original absolute path.

## What the build does

1. Loads the capability data (`featlib.py`, `features_1.py` … `features_6.py`), the
   source register (`refs.py`) and the page inventory (`pages.py`).
2. Assembles the shell (`head.html`, `tail.html`) and the 25 section fragments
   (`00-front.html`, `s01.html` … `s24.html`).
3. Resolves tokens: `{{cite:key|key}}` → reference links, `[[ID]]` → capability links,
   `[[sN-M]]` → section links, `{{TITLE:sN}}`, count tokens such as `{{N_FEATURES}}`,
   and generated tables such as `{{TABLE_DOC}}`.
4. Embeds the three vendor-published images in `assets/` as data URIs.
5. Wraps every table in a horizontally scrollable container.
6. Validates: balanced tags, no duplicate ids, no broken internal links, no external
   resources, no unresolved tokens, every reference cited, no stray `</strong>>`.

## Files

| File | Contents |
|---|---|
| `featlib.py` | The seven verification labels, the 27 modules and the record constructor |
| `features_1.py` … `features_6.py` | 376 capability records, each with description, purpose, problem, user, workflow, dependencies, platform, plan, label, confidence, sources and notes |
| `refs.py` | 94 sources: publisher, title, source date, access date, URL, what it confirms, evidence class |
| `pages.py` | 80 pages, assets and routes examined, with access status |
| `head.html`, `tail.html` | Stylesheet, page chrome and the interactive script |
| `00-front.html`, `s01.html` … `s24.html` | Cover and front matter, then Sections 1–24 |
| `assets/` | The dashboard, receipt and storefront images published by the vendor |

## Evidence

The research log is `../research/notes/02-bosapp-intelligence.md`. The research used
public sources only: no sign-in, no account, no application install, no payment and no
request to paths disallowed by robots.txt.
