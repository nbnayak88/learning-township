#!/usr/bin/env python3
"""Add the six-level table (hub) and the level-by-section map (case pages). Safe to re-run.
Usage: python3 levels.py <repo> <stream-folder> [--config levels.json] [--only GICS-folder-prefix]
"""
import argparse, glob, html, json, os, re

ap = argparse.ArgumentParser()
ap.add_argument("repo"); ap.add_argument("stream")
ap.add_argument("--config", default=os.path.join(os.path.dirname(__file__), "..", "references", "levels.json"))
ap.add_argument("--only")
a = ap.parse_args()
C = json.load(open(a.config))
H = os.path.join(a.repo, a.stream)
CODE = C["stream"]
PAGES = "https://nbnayak88.github.io/learning-township/"
BC = [s for s in C["stages"] if s["bootcamp"]]
e = html.escape

CSS = """<style id="sla-levels-css">
.sla-lv{width:100%;border-collapse:collapse;font-size:13.5px;line-height:1.35;background:#fff;color:#0B0B0B}
.sla-lv th,.sla-lv td{border:1px solid #D5E3C4;padding:6px 8px;vertical-align:top;text-align:left}
.sla-lv thead th{background:#2E5A12;color:#fff}.sla-lv thead small{display:block;color:#D9F2B8;font-weight:600}
.sla-lv tbody th{background:#F3F8EC;color:#0B0B0B;position:sticky;left:0}
.sla-lv .na{background:#F4F4F2;color:#5b5b55}
.sla-lv .m{text-align:center;white-space:nowrap}.sla-lv .m3{background:#CDEB9F;font-weight:700}.sla-lv .m2{background:#E9F6D6}
.sla-lv a{color:#2E5A12;font-weight:600}
.sla-lvwrap{overflow-x:auto;margin:8px 0}.sla-lvnote{font-size:13px;margin:6px 0}
.sla-hublv{margin:10px 0}.sla-hublv[open]{background:#fff;color:#0B0B0B;border-radius:12px;padding:0 12px 6px}.sla-hublv[open]>summary{margin:0 -12px}.sla-hublv h3,.sla-hublv p{color:#0B0B0B}.sla-hublv>summary{cursor:pointer;font-weight:700;padding:10px 12px;border:2px solid #78B62E;border-radius:10px;background:#F9FCF2;color:#0B0B0B}
.sla-hublv h3{margin:12px 0 4px;font-size:16px}
@media(max-width:600px){.sla-lv{font-size:12.5px}.sla-lv th,.sla-lv td{padding:5px}}
</style>"""

def wrap(t): return '<div class="sla-lvwrap">' + t + '</div>'
def bars(n): return "Not rated" if not n else "■" * n + "□" * (4 - n) + f" {n} of 4"

def stage_table():
    S = C["stages"]
    head = "".join(f'<th scope="col">{e(s["name"])}<small>Level {s["n"]} · {e(s["alias"])}</small></th>' for s in S)
    def row(label, f):
        cells = "".join(f'<td class="{"" if s["bootcamp"] else "na"}">{f(s)}</td>' for s in S)
        return f'<tr><th scope="row">{label}</th>{cells}</tr>'
    body = (row("Who it is for", lambda s: e(s["who"])) + row("Focus", lambda s: e(s["focus"]))
            + row("What you can prepare", lambda s: e(s["prepare"])) + row("What you finish with", lambda s: e(s["output"]))
            + row("Complexity", lambda s: bars(s["complexity"]))
            + row("BootCamp", lambda s: "<b>Available</b>" if s["bootcamp"] else "Not available at this stage"))
    return wrap(f'<table class="sla-lv" style="min-width:900px"><thead><tr><th scope="col">Level</th>{head}</tr></thead><tbody>{body}</tbody></table>')

def matrix(ids=None):
    head = "".join(f'<th scope="col">{e(s["name"])}<small>{e(s["alias"])}</small></th>' for s in BC)
    rows = ""
    for sid, label, *m in C["sections"]:
        if ids is None:
            if sid == "scope": continue
            name = e(label)
        else:
            if sid not in ids: continue
            name = f'<a href="#{sid}">{e(label)}</a>'
        rows += f'<tr><th scope="row">{name}</th>' + "".join(
            f'<td class="m m{v}">{C["marks"][str(v)].split(":")[0]}</td>' for v in m) + "</tr>"
    key = " · ".join(C["marks"][k] for k in "321")
    return (wrap(f'<table class="sla-lv" style="min-width:520px"><thead><tr><th scope="col">BootCamp section</th>{head}</tr></thead><tbody>{rows}</tbody></table>')
            + f'<p class="sla-lvnote">{e(key)}. A suggested study guide; every section stays open to every level.</p>')

def readme(sector, s):
    p = os.path.join(H, sector, s["dir"], "bootcamp", "README.md")
    return open(p).read() if os.path.exists(p) else ""

def rel(p, target):
    """Own-site link relative to the case page (no absolute github.io, never github.com)."""
    return os.path.relpath(target, os.path.dirname(p)).replace(os.sep, "/") + "/"

def level_rows(sector, p):
    rows = ""
    for s in BC:
        t = readme(sector, s)
        obj = re.search(r"## Learning objective\s+(.+)", t)
        obj = re.sub(r"\s*Applied via .*$", "", obj[1]) if obj else "Objective not yet written"
        links = []
        if s["key"] == "foundation" and os.path.isdir(os.path.join(a.repo, "docs/hr12-bootcamps", CODE.lower())):
            links.append(f'<a href="{rel(p, os.path.join(a.repo, "hr12-bootcamps", CODE.lower()))}">Six Foundation programs</a>')
        if s["key"] == "ultimate": links.append("This case study")
        elif t: links.append(f'<a href="{rel(p, os.path.join(H, "sectoral-case-studies"))}#levels">Level overview</a>')
        rows += (f'<tr><th scope="row">{e(s["name"])}<br><small>{e(s["alias"])} · {bars(s["complexity"])}</small></th>'
                 f'<td>{e(obj)}</td><td>{e(s["prepare"])}</td><td>{"<br>".join(links)}</td></tr>')
    return wrap('<table class="sla-lv" style="min-width:640px"><thead><tr><th scope="col">Level</th><th scope="col">Learning objective</th>'
                f'<th scope="col">What you can prepare</th><th scope="col">Open</th></tr></thead><tbody>{rows}</tbody></table>')

NOTE = ('<p class="sla-lvnote"><b>BootCamp is not available for the Origin Story or Pre-Foundation (BaseCamp).</b> '
        'It starts at Foundation and gets harder through Essentials, Advanced and Ultimate.</p>')

def strip(t):
    t = re.sub(r"<!--sla-levels-->.*?<!--/sla-levels-->", "", t, flags=re.S)
    return re.sub(r'<style id="sla-levels-css">.*?</style>', "", t, flags=re.S)

def block(x): return "<!--sla-levels-->" + x + "<!--/sla-levels-->"

def save(p, t):
    open(p, "w").write(t.replace("</head>", CSS + "</head>", 1))

def hub():
    p = os.path.join(H, "sectoral-case-studies", "index.html")
    t = strip(open(p).read())
    sec = block('<details class="sla-hublv" id="levels"><summary>Six levels, and which BootCamp fits you: Origin Story to Ultimate</summary>'
                + stage_table() + NOTE
                + '<p class="sla-lvnote">The Origin Story, how the integration started, will be published separately and linked here later.</p>'
                + '<h3>Which BootCamp sections matter at each level</h3>' + matrix() + "</details>")
    assert '<div class="grid">' in t, "hub grid not found"
    t = t.replace('<div class="grid">', sec + '<div class="grid">', 1)
    t = re.sub(r"<script id=\"sla-levels-js\">.*?</script>", "", t, flags=re.S)
    t = t.replace("</body>", '<script id="sla-levels-js">(function(){function o(){if(location.hash==="#levels")document.getElementById("levels").open=true}addEventListener("hashchange",o);o();addEventListener("beforeprint",function(){document.getElementById("levels").open=true})})();</script></body>', 1)
    save(p, t); print("hub", p)

def case(p):
    sector = os.path.relpath(p, H).split(os.sep)[0]
    t = strip(open(p).read())
    t = re.sub(r'<a class="[^"]*sla-lvbtn[^"]*" href="#levels">.*?</a>', "", t)
    ids = re.findall(r'<section class="(?:article|lab)" id="([a-z0-9-]+)"', t)
    m = re.search(r'<section class="article" id="(context|story|scope)"', t)
    assert m, "no anchor section in " + p
    sec = block('<section class="article" id="levels"><h2>BootCamp levels: Foundation to Ultimate</h2>' + NOTE
                + level_rows(sector, p) + '<h3>Which sections matter at your level</h3>' + matrix(ids)
                + f'<p class="sla-lvnote"><a href="{rel(p, os.path.join(H, "sectoral-case-studies"))}#levels">Compare all six levels</a></p></section>')
    t = t[:m.start()] + sec + t[m.start():]
    t = re.sub(r'(<div class="ctas">)', r'\1<a class="btn b1 sla-lvbtn" href="#levels">BootCamp levels</a>', t, count=1)
    save(p, t); print("case", p, len(ids))

pages = sorted(glob.glob(os.path.join(H, "*", "05-Ultimate", "bootcamp", "*", "index.html")))
if a.only: pages = [p for p in pages if os.path.relpath(p, H).startswith(a.only)]
for p in pages: case(p)
hub()
