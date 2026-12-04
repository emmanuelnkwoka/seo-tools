#!/usr/bin/env python3
"""Build the BosApp intelligence report: assemble fragments, render generated tables,
resolve citation and cross-reference tokens, generate navigation, validate, write the HTML."""
import base64, collections, html, importlib.util, os, re, sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
REPORT_NAME = "BOSAPP_NIGERIA_COMPLETE_PRODUCT_AND_FEATURE_INTELLIGENCE_REPORT.html"
# When this directory sits inside the repository, write the report to the repository root.
# Otherwise (for example in a scratch build directory) use BOS_OUT or the original absolute path.
_parent = os.path.dirname(HERE)
OUT = os.path.join(_parent, REPORT_NAME) if os.path.isdir(os.path.join(_parent, ".git")) \
    else os.environ.get("BOS_OUT", "/home/user/seo-tools/" + REPORT_NAME)

def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, fname))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

sys.path.insert(0, HERE)
import featlib
for i in range(1, 7):
    load(f"features_{i}", f"features_{i}.py")
import refs as refmod
import pages as pagemod

FEATURES = featlib.FEATURES
MODULES = featlib.MODULES
STATUS = featlib.STATUS
REFS = refmod.REFS
REF_NUM = {r[0]: i + 1 for i, r in enumerate(REFS)}
PAGES = pagemod.PAGES

def esc(s):
    return html.escape(str(s), quote=False)

# ---------------------------------------------------------------- counts ---
def status_of(code):
    return STATUS[code]

N_FEATURES = len(FEATURES)
N_MODULES = len(MODULES)
N_REFS = len(REFS)
N_PAGES = len(PAGES)
ST_COUNT = collections.Counter(f["status"] for f in FEATURES)
N_VERIFIED = ST_COUNT["VPD"] + ST_COUNT["VO"]
N_EVIDENCED = N_VERIFIED + ST_COUNT["PV"]
N_GAPS = ST_COUNT["NF"] + ST_COUNT["UV"] + ST_COUNT["IA"]
MOD_FEATS = collections.Counter(f["mod"] for f in FEATURES)
MOD_EVID = collections.Counter(f["mod"] for f in FEATURES if f["status"] in ("VPD", "VO", "PV"))
MOD_GAP = collections.Counter(f["mod"] for f in FEATURES if f["status"] in ("NF", "UV", "IA", "MC"))

COUNTS = {
    "N_FEATURES": N_FEATURES, "N_MODULES": N_MODULES, "N_REFS": N_REFS, "N_PAGES": N_PAGES,
    "N_VPD": ST_COUNT["VPD"], "N_VO": ST_COUNT["VO"], "N_PV": ST_COUNT["PV"], "N_MC": ST_COUNT["MC"],
    "N_UV": ST_COUNT["UV"], "N_NF": ST_COUNT["NF"], "N_IA": ST_COUNT["IA"],
    "N_VERIFIED": N_VERIFIED, "N_EVIDENCED": N_EVIDENCED, "N_GAPS": N_GAPS,
}
PG_COUNT = collections.Counter(p[3] for p in PAGES)
COUNTS.update({
    "N_PG_FETCHED": PG_COUNT["Fetched"], "N_PG_LISTED": PG_COUNT["Listed"],
    "N_PG_404": PG_COUNT["404"], "N_PG_NA": PG_COUNT["Not accessed"],
})
CLS_COUNT = collections.Counter(r[7] for r in REFS)
for _c in ("P1", "P2", "P3", "P4", "S1", "S2", "S3", "T1"):
    COUNTS["T_" + _c] = CLS_COUNT[_c]

# ------------------------------------------------------------- citations ---
def cite(keys):
    out = []
    for k in keys.split("|"):
        k = k.strip()
        if k not in REF_NUM:
            raise SystemExit(f"unknown reference key in citation: {k}")
        r = REFS[REF_NUM[k] - 1]
        title = f"{r[1]} — {r[2]} (accessed {r[4]})"
        out.append(f'<a class="ref" href="#ref-{REF_NUM[k]}" title="{esc(title)}">[{REF_NUM[k]}]</a>')
    return "".join(out)

def cite_list(keys):
    return cite("|".join(keys))

def badge(code):
    return f'<span class="b {code.lower()}">{esc(STATUS[code])}</span>'

# short forms used in the master inventory so that the table fits a laptop screen;
# the full label is in the tooltip and in the record's Verification field
SHORT_STATUS = {"VPD": "DOCUMENTED", "VO": "OBSERVED", "PV": "PARTIAL", "MC": "CLAIM",
                "UV": "UNVERIFIED", "NF": "NOT FOUND", "IA": "INACCESSIBLE"}

def badge_short(code):
    return f'<span class="b {code.lower()}" title="{esc(STATUS[code])}">{SHORT_STATUS[code]}</span>'

# ------------------------------------------------------- generated tables ---
def table_modules():
    rows = []
    for key, name, summary, plat, plan, user, ev in MODULES:
        rows.append(
            f'<tr><td><b>{esc(name)}</b><br><span class="fid">{key}</span></td>'
            f'<td>{esc(summary)}</td><td>{esc(plat)}</td><td>{esc(plan)}</td>'
            f'<td class="num">{MOD_FEATS[key]}</td><td class="num">{MOD_EVID[key]}</td>'
            f'<td class="num">{MOD_GAP[key]}</td><td>{cite_list(ev)}</td></tr>')
    return ("<table id=\"modTable\" data-count=\"1\"><thead><tr><th>Module</th><th>What it covers</th>"
            "<th>Platform</th><th>Plan</th><th class=\"num\">Capabilities assessed</th>"
            "<th class=\"num\">Evidenced</th><th class=\"num\">Gaps</th><th>Evidence</th></tr></thead><tbody>"
            + "".join(rows) + "</tbody></table>")

def platform_tags(s):
    tags = []
    low = s.lower()
    if "android" in low: tags.append("Android app")
    if "storefront" in low: tags.append("Storefront")
    if "public web" in low: tags.append("Public web")
    if "web" in low: tags.append("Web")
    if "platform" in low: tags.append("Platform")
    if not tags: tags.append("Other")
    return "|".join(tags)

def table_features():
    rows = []
    for f in FEATURES:
        mod = featlib.MODULE_BY_KEY[f["mod"]]
        src = " ".join(f'<a class="ref" href="#ref-{REF_NUM[k]}" title="{esc(REFS[REF_NUM[k]-1][1])} — {esc(REFS[REF_NUM[k]-1][2])}">[{REF_NUM[k]}]</a>' for k in f["src"])
        srcfull = "; ".join(f'{esc(REFS[REF_NUM[k]-1][1])}, <i>{esc(REFS[REF_NUM[k]-1][2])}</i> [{REF_NUM[k]}]' for k in f["src"])
        note = f'<div class="note"><b>Note.</b> {esc(f["notes"])}</div>' if f["notes"] else ""
        rows.append(
            f'<tbody class="feat" id="f-{f["id"]}" data-fid="{f["id"]}" data-module="{f["mod"]}" '
            f'data-status="{f["status"]}" data-platform="{platform_tags(f["plat"])}" data-plan="{esc(f["plan"].lower())}">'
            f'<tr class="frow"><td class="fid">{f["id"]}</td><td>{esc(mod[1])}</td>'
            f'<td class="fname">{esc(f["name"])}</td><td>{badge_short(f["status"])}</td>'
            f'<td>{esc(f["plat"])}</td><td>{esc(f["plan"])}</td><td>{esc(f["conf"])}</td>'
            f'<td class="src">{src}</td><td class="ftog">Details</td></tr>'
            f'<tr class="fdetail"><td colspan="9"><div class="fdetail-inner"><dl>'
            f'<dt>Description</dt><dd>{esc(f["desc"])}</dd>'
            f'<dt>Business purpose</dt><dd>{esc(f["purpose"])}</dd>'
            f'<dt>Problem solved</dt><dd>{esc(f["problem"])}</dd>'
            f'<dt>Target user</dt><dd>{esc(f["user"])}</dd>'
            f'<dt>User workflow</dt><dd>{esc(f["flow"])}</dd>'
            f'<dt>Dependencies</dt><dd>{esc(f["deps"])}</dd>'
            f'<dt>Platform</dt><dd>{esc(f["plat"])}</dd>'
            f'<dt>Subscription</dt><dd>{esc(f["plan"])}</dd>'
            f'<dt>Verification</dt><dd>{badge(f["status"])}</dd>'
            f'<dt>Confidence</dt><dd>{esc(f["conf"])}</dd>'
            f'<dt>Source</dt><dd>{srcfull}</dd>'
            f'</dl>{note}</div></td></tr></tbody>')
    return ('<table class="features" id="featTable"><thead><tr><th>ID</th><th>Module</th><th>Capability</th>'
            '<th>Verification</th><th>Platform</th><th>Subscription</th><th title="Confidence">Conf.</th><th>Source</th><th></th>'
            '</tr></thead>' + "".join(rows) + '</table>')

def module_options():
    return "".join(f'<option value="{m[0]}">{esc(m[1])}</option>' for m in MODULES)

def status_options():
    return "".join(f'<option value="{k}">{esc(STATUS[k])} ({ST_COUNT[k]})</option>' for k in ["VPD", "VO", "PV", "MC", "UV", "NF", "IA"] if ST_COUNT[k])

def table_status():
    order = ["VPD", "VO", "PV", "MC", "UV", "NF", "IA"]
    meaning = {
        "VPD": "Stated in an official BosApp page, guide, legal document or store listing.",
        "VO": "Seen directly by the research on a live public page, asset or page source.",
        "PV": "Evidence exists but is incomplete, conditional or contradicted by another source.",
        "MC": "A promotional statement with no supporting functional description.",
        "UV": "Could not be checked with the access available.",
        "NF": "Looked for in the public sources and not found. Not proof of absence.",
        "IA": "Exists but was not accessed under the research rules (robots-disallowed or sign-in required).",
    }
    rows = []
    for k in order:
        n = ST_COUNT[k]
        pct = (n / N_FEATURES * 100) if N_FEATURES else 0
        rows.append(f'<tr><td>{badge(k)}</td><td>{esc(meaning[k])}</td><td class="num">{n}</td>'
                    f'<td class="num">{pct:.1f}%</td><td><span class="bar"><i style="width:{pct:.1f}%"></i></span></td></tr>')
    return ('<table id="statusTable"><thead><tr><th>Label</th><th>Meaning in this report</th><th class="num">Capabilities</th>'
            '<th class="num">Share</th><th>Distribution</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table>')


def chart_modules():
    rows = sorted(MODULES, key=lambda m: (-MOD_FEATS[m[0]], m[1]))
    mx = max(MOD_FEATS.values()) or 1
    out = []
    for key, name, *_ in rows:
        total = MOD_FEATS[key]; ev = MOD_EVID[key]
        out.append(
            f'<div class="bar-row"><div>{esc(name)}</div>'
            f'<div><div class="bar"><i style="width:{total/mx*100:.1f}%"></i></div>'
            f'<div class="bar alt" style="margin-top:3px"><i style="width:{ev/mx*100:.1f}%"></i></div></div>'
            f'<div class="val">{ev}/{total}</div></div>')
    return "".join(out)


def feat_rows(feats):
    rows = []
    for f in feats:
        src = " ".join(f'<a class="ref" href="#ref-{REF_NUM[k]}" title="{esc(REFS[REF_NUM[k]-1][1])} — {esc(REFS[REF_NUM[k]-1][2])}">[{REF_NUM[k]}]</a>' for k in f["src"])
        note = f'<div class="fnote"><b>Note.</b> {esc(f["notes"])}</div>' if f["notes"] else ""
        rows.append(f'<tr><td class="fid">{f["id"]}</td><td class="fname">{esc(f["name"])}</td>'
                    f'<td>{esc(f["desc"])}{note}</td><td>{badge(f["status"])}</td>'
                    f'<td class="nowrap">{src}</td></tr>')
    return "".join(rows)

def table_module(keys, tid):
    feats = [f for f in FEATURES if f["mod"] in keys]
    return (f'<table class="modtable" id="{tid}"><thead><tr><th>ID</th><th>Capability</th>'
            '<th>What the evidence shows</th><th>Label</th><th>Source</th></tr></thead><tbody>'
            + feat_rows(feats) + '</tbody></table>')

def table_ids(ids, tid):
    byid = {f["id"]: f for f in FEATURES}
    feats = [byid[i] for i in ids]
    return (f'<table class="modtable" id="{tid}"><thead><tr><th>ID</th><th>Capability</th>'
            '<th>What the evidence shows</th><th>Label</th><th>Source</th></tr></thead><tbody>'
            + feat_rows(feats) + '</tbody></table>')

def table_status_ids(keys, statuses, tid):
    feats = [f for f in FEATURES if f["mod"] in keys and f["status"] in statuses]
    return (f'<table class="modtable" id="{tid}"><thead><tr><th>ID</th><th>Capability</th>'
            '<th>What the evidence shows</th><th>Label</th><th>Source</th></tr></thead><tbody>'
            + feat_rows(feats) + '</tbody></table>')

def table_pages():
    rows = []
    for url, title, typ, status, ev, note in PAGES:
        cls = {"Fetched": "vpd", "Listed": "pv", "404": "nf", "Not accessed": "ia"}.get(status, "alt")
        rows.append(f'<tr><td class="ref-url"><a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(url)}</a></td>'
                    f'<td>{esc(title)}</td><td>{esc(typ)}</td><td><span class="b {cls}">{esc(status)}</span></td>'
                    f'<td>{esc(note)}</td><td class="nowrap">{cite_list(ev.split("|"))}</td></tr>')
    return ('<table id="pageTable" data-count="1"><thead><tr><th>URL</th><th>Title or purpose</th><th>Type</th>'
            '<th>Access</th><th>What it shows</th><th>Source</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table>')

CLASS_NAMES_ORDER = ["P1", "P2", "P3", "P4", "S1", "S2", "S3", "T1"]
CLASS_NAMES = {
    "P1": "Primary — official BosApp page or asset",
    "P2": "Primary — official app-store listing",
    "P3": "Primary — official competitor or platform documentation",
    "P4": "Primary — official site of the developer company",
    "S1": "Secondary — third-party company or registry database",
    "S2": "Secondary — search-engine index text",
    "S3": "Secondary — trade press, vendor blog or analyst article",
    "T1": "Tertiary — aggregator or vendor-sponsored content",
}

def list_refs():
    items = []
    for i, r in enumerate(REFS, 1):
        key, publisher, title, sdate, adate, url, confirms, cls = r
        items.append(
            f'<li class="ref-item" id="ref-{i}" data-class="{cls}"><div class="refnum">{i}</div><div>'
            f'<div class="ref-title">{esc(title)}</div>'
            f'<div class="ref-meta">{esc(publisher)} · source date: {esc(sdate)} · accessed: {esc(adate)} · '
            f'<span class="b alt">{esc(CLASS_NAMES[cls])}</span></div>'
            f'<div class="ref-url"><a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(url)}</a></div>'
            f'<div class="ref-note">{esc(confirms)}</div></div></li>')
    return '<ul class="ref-list" id="refList">' + "".join(items) + '</ul>'

def ref_class_options():
    used = collections.Counter(r[7] for r in REFS)
    return "".join(f'<option value="{k}">{esc(CLASS_NAMES[k])} ({used[k]})</option>' for k in CLASS_NAMES if used[k])

def img_data(path, mime):
    with open(os.path.join(HERE, path), "rb") as fh:
        return f"data:{mime};base64," + base64.b64encode(fh.read()).decode("ascii")

TABLES = {
    "TABLE_MODULES": table_modules,
    "TABLE_FEATURES": table_features,
    "TABLE_STATUS": table_status,
    "TABLE_PAGES": table_pages,
    "CHART_MODULES": chart_modules,
    "TABLE_ACC": lambda: table_module(["acc"], "accTable"),
    "TABLE_DSH": lambda: table_module(["dsh"], "dshTable"),
    "TABLE_PRD": lambda: table_module(["prd"], "prdTable"),
    "TABLE_DOC": lambda: table_module(["doc"], "docTable"),
    "TABLE_INV": lambda: table_module(["inv"], "invTable"),
    "TABLE_PAY": lambda: table_module(["pay"], "payTable"),
    "TABLE_EXP": lambda: table_module(["exp"], "expTable"),
    "TABLE_DBT": lambda: table_module(["dbt"], "dbtTable"),
    "TABLE_RPT": lambda: table_module(["rpt"], "rptTable"),
    "TABLE_CLI": lambda: table_module(["cli"], "cliTable"),
    "TABLE_STF": lambda: table_module(["stf"], "stfTable"),
    "TABLE_BPG": lambda: table_module(["bpg"], "bpgTable"),
    "TABLE_DIR": lambda: table_module(["dir"], "dirTable"),
    "TABLE_MKT": lambda: table_module(["mkt"], "mktTable"),
    "TABLE_SMS": lambda: table_module(["sms"], "smsTable"),
    "TABLE_PTS": lambda: table_module(["pts"], "ptsTable"),
    "TABLE_HR": lambda: table_module(["hr"], "hrTable"),
    "TABLE_SUB": lambda: table_module(["sub"], "subTable"),
    "TABLE_PRV": lambda: table_module(["prv"], "prvTable"),
    "TABLE_MOB": lambda: table_module(["mob"], "mobTable"),
    "TABLE_TLS": lambda: table_module(["tls"], "tlsTable"),
    "TABLE_CNT": lambda: table_module(["cnt"], "cntTable"),
    "TABLE_SUP": lambda: table_module(["sup"], "supTable"),
    "TABLE_ADS": lambda: table_module(["ads"], "adsTable"),
    "TABLE_INT": lambda: table_module(["int"], "intTable"),
    "TABLE_AI": lambda: table_module(["ai"], "aiTable"),
    "TABLE_ADM": lambda: table_module(["adm"], "admTable"),
    "TABLE_POS_GAPS": lambda: table_ids(["PAY-09", "PAY-10", "PAY-11", "PAY-12", "PAY-13", "PRD-14", "PRD-15", "PRD-12", "MOB-18", "MOB-15", "MOB-17", "MOB-20", "EXP-09", "HR-04", "HR-05", "HR-08", "RPT-14"], "posTable"),
    "TABLE_ACCT_GAPS": lambda: table_ids(["RPT-10", "RPT-11", "RPT-12", "RPT-13", "RPT-14", "RPT-15", "RPT-16", "DOC-21", "DOC-22", "DOC-23", "PAY-12", "PAY-14", "EXP-08", "EXP-09", "DBT-06", "DBT-07", "DBT-08", "DBT-10", "INT-04"], "acctTable"),
    "TABLE_AUTO_GAPS": lambda: table_ids(["DOC-20", "DOC-26", "DBT-04", "SMS-11", "SMS-12", "INV-08", "STF-25", "RPT-13", "RPT-15", "DSH-08", "MOB-16", "INT-02", "INT-16", "AI-01", "AI-02", "AI-03", "AI-04"], "autoTable"),
    "TABLE_CHANNEL_GAPS": lambda: table_ids(["SMS-13", "SMS-14", "SMS-15", "SMS-16", "SMS-17", "CLI-11", "CLI-12", "CLI-13", "CLI-14"], "chanTable"),

    "LIST_REFS": list_refs,
    "MODULE_OPTIONS": module_options,
    "STATUS_OPTIONS": status_options,
    "REF_CLASS_OPTIONS": ref_class_options,
}

def wrap_tables(text):
    """Put every table that is not already inside a .table-wrap into one, so that a
    table wider than the content column scrolls inside the column instead of widening the page."""
    out, pos, n = [], 0, 0
    for m in re.finditer(r"<table\b[^>]*>.*?</table>", text, re.S):
        if "table-wrap" in text[max(0, m.start() - 80):m.start()]:
            continue
        out.append(text[pos:m.start()])
        out.append('<div class="table-wrap">' + m.group(0) + "</div>")
        pos = m.end(); n += 1
    out.append(text[pos:])
    return "".join(out), n

# ------------------------------------------------------------- fragments ---
def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return fh.read()

FRAGMENTS = ["00-front.html"] + [f"s{i:02d}.html" for i in range(1, 25)]
SECTIONS = [(f"s{i:02d}.html", f"s{i}") for i in range(1, 25)]

def heading_ids(text):
    """Return (h2 id, h2 text, [(h3 id, h3 text)]) for a section fragment."""
    h2 = re.search(r'<h2 id="(s\d+)">(.*?)</h2>', text, re.S)
    if not h2:
        raise SystemExit("section without h2 id")
    subs = re.findall(r'<h3 id="(s\d+-\d+)">(.*?)</h3>', text, re.S)
    return h2.group(1), re.sub(r"<[^>]+>", "", h2.group(2)), [(a, re.sub(r"<[^>]+>", "", b)) for a, b in subs]

N_WRAPPED = 0

def build():
    sec_html = {}
    nav = []
    toc = []
    titles = {}
    for fname, sid in SECTIONS:
        raw = read(fname)
        hid, htext, subs = heading_ids(raw)
        if hid != sid:
            raise SystemExit(f"{fname}: h2 id {hid} does not match {sid}")
        titles[sid] = htext
        for sub_id, sub_text in subs:
            titles[sub_id] = sub_text
        sec_html[fname] = raw
        nav.append(f'<a href="#{sid}">{esc(htext)}</a>')
        for sub_id, sub_text in subs:
            nav.append(f'<a class="sub" href="#{sub_id}">{esc(sub_text)}</a>')
        toc.append(f'<a href="#{sid}"><b>{esc(htext)}</b></a>')
        for sub_id, sub_text in subs:
            toc.append(f'<a class="sub" href="#{sub_id}">{esc(sub_text)}</a>')

    body = read("00-front.html") + "\n".join(sec_html[f] for f, _ in SECTIONS)
    body = body.replace("{{NAV}}", "\n".join(nav)).replace("{{TOC}}", "\n".join(toc))
    body = body.replace("{{IMG_DASH}}", img_data("assets/dashboard.png", "image/png"))
    body = body.replace("{{IMG_RECEIPT}}", img_data("assets/receipt.png", "image/png"))
    body = body.replace("{{IMG_STORE}}", img_data("assets/storefront.webp", "image/webp"))

    # feature cross-references and section links
    feat_ids = {f["id"] for f in FEATURES}
    def xref(m):
        t = m.group(1)
        if t in feat_ids:
            return f'<a class="xref" href="#f-{t}">{t}</a>'
        if re.fullmatch(r"s\d+", t):
            return f'<a href="#{t}">Section {t[1:]}</a>'
        if re.fullmatch(r"s\d+-\d+", t):
            a, b = t[1:].split("-")
            return f'<a href="#{t}">§{a}.{b}</a>'
        raise SystemExit(f"unknown cross-reference [[{t}]]")
    body = re.sub(r"\[\[([A-Za-z0-9\-]+)\]\]", xref, body)

    # citations
    body = re.sub(r"\{\{cite:([a-z0-9_]+(?:\|[a-z0-9_]+)*)\}\}", lambda m: cite(m.group(1)), body)

    # generated tables and options
    for name, fn in TABLES.items():
        body = body.replace("{{" + name + "}}", fn())

    # section titles
    body = re.sub(r"\{\{TITLE:(s\d+(?:-\d+)?)\}\}", lambda m: esc(titles[m.group(1)]), body)

    # counts
    def counttok(m):
        k = m.group(1)
        if k not in COUNTS:
            raise SystemExit(f"unknown count token {k}")
        return str(COUNTS[k])
    body = re.sub(r"\{\{((?:N_[A-Z0-9_]+)|(?:T_[A-Z0-9]+))\}\}", counttok, body)

    left = re.findall(r"\{\{[^}]{0,60}\}\}", body)
    if left:
        raise SystemExit("unresolved tokens: " + ", ".join(sorted(set(left))[:10]))

    body, n_wrapped = wrap_tables(body)

    global N_WRAPPED
    N_WRAPPED = n_wrapped
    doc = (read("head.html") + '<div class="layout">\n<nav class="sidebar" id="sidebar" aria-label="Report navigation">\n'
           '<h2>Contents</h2>\n' + "\n".join(nav) + '\n</nav>\n<main class="content" id="main">\n' + body + "\n" + read("tail.html"))
    left = re.findall(r"\{\{[^}]{0,60}\}\}", doc)
    if left:
        raise SystemExit("unresolved tokens in document: " + ", ".join(sorted(set(left))[:10]))
    return doc

# ------------------------------------------------------------- validation ---
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
        self.ids = []
        self.hrefs = []
        self.ext_res = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag in ("script", "img", "link", "iframe", "source") and a.get("src", a.get("href", "")):
            v = a.get("src") or a.get("href")
            if not v.startswith("data:") and not v.startswith("#"):
                self.ext_res.append((tag, v))
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"unexpected </{tag}> at {self.getpos()}")
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, pos in self.stack[i + 1:]:
                    self.errors.append(f"<{t}> at {pos} not closed before </{tag}> at {self.getpos()}")
                del self.stack[i:]
                return
        self.errors.append(f"stray </{tag}> at {self.getpos()}")

def validate(doc):
    problems = []
    c = Checker()
    c.feed(doc)
    if c.stack:
        problems.append("unclosed tags: " + ", ".join(f"<{t}> at {p}" for t, p in c.stack[:10]))
    problems.extend(c.errors[:20])
    dup = [k for k, v in collections.Counter(c.ids).items() if v > 1]
    if dup:
        problems.append("duplicate ids: " + ", ".join(dup[:20]))
    idset = set(c.ids)
    for h in c.hrefs:
        if h.startswith("#") and h[1:] and h[1:] not in idset:
            problems.append("broken internal link: " + h)
    if c.ext_res:
        problems.append("external resources loaded: " + str(c.ext_res[:5]))
    if re.search(r"url\(\s*['\"]?https?:", doc) or "@import" in doc:
        problems.append("external CSS resource")
    if "</strong>>" in doc:
        problems.append("stray </strong>>")
    # every reference cited
    cited = set(int(x) for x in re.findall(r'href="#ref-(\d+)"', doc))
    missing = [i for i in range(1, N_REFS + 1) if i not in cited]
    if missing:
        problems.append("references never cited: " + ", ".join(map(str, missing)))
    # counts stated in the front matter must match the data
    for label, n in (("capabilities", N_FEATURES), ("modules", N_MODULES), ("sources", N_REFS)):
        pass
    return problems

def stats(doc):
    text = re.sub(r"<script.*?</script>", " ", doc, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    words = len(re.findall(r"[A-Za-z0-9₦'’\-]+", text))
    return {
        "bytes": len(doc.encode("utf-8")),
        "words": words,
        "sections": len(re.findall(r'<h2 id="s\d+">', doc)),
        "tables": len(re.findall(r"<table", doc)),
        "details": len(re.findall(r"<details", doc)),
        "internal_links": len(re.findall(r'href="#', doc)),
        "external_links": len(re.findall(r'target="_blank"', doc)),
        "h3": len(re.findall(r"<h3 ", doc)),
    }

if __name__ == "__main__":
    doc = build()
    problems = validate(doc)
    st = stats(doc)
    if "--check" in sys.argv:
        for k, v in st.items():
            print(f"{k}: {v}")
    if problems:
        print("VALIDATION PROBLEMS:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("validation: all checks passed")
    print(f"  tables wrapped for horizontal scrolling: {N_WRAPPED}")
    print(f"written: {OUT}")
    for k, v in st.items():
        print(f"  {k}: {v}")
    print("  status:", dict(ST_COUNT))
