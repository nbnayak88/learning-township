"""Build the Super20 links page: every link for all 20 SuperLabs in one table.

Writes lab-explorers/links.html (styled page, same look as the hub) and lab-explorers/LINKS.md
(the same table as Markdown, so it also reads on GitHub).

Columns: lab site on successlabsacademy.com (the planned_subdomain in the SuperLabs registry,
github.com/nbnayak88/SuperLabs registry/labs.json), the lab explorer, the lab's page in LIME12,
and the lab's folder in the SuperLabs repo.

Run:  python3 lab-explorers/tools/build_links.py   (after build.py)
"""
import html, json
from build import HERE, CSS, EXTRA_CSS, LOGO, SAI, CLJS, PALJS, LABS, OTHERS

BASE = "https://nbnayak88.github.io/learning-township/"
GH = "https://github.com/nbnayak88/SuperLabs/tree/main/"
# n: (intent, SuperLabs folder, subdomain) from the SuperLabs registry (registry/labs.json)
REG = {
    "01": ("Discover", "01-Discover", "discover"), "02": ("Flow", "02-Flow", "flow"), "03": ("Design", "03-Design", "design"),
    "04": ("Run", "04-Run", "run"), "05": ("Build", "05-Build", "build"), "06": ("Move", "06-Move", "move"),
    "07": ("Connect", "07-Connect", "connect"), "08": ("Validate", "08-Validate", "validate"),
    "09": ("Support", "09-Support", "support"), "10": ("Prove", "10-Prove", "prove"), "11": ("Scale", "11-Scale", "scale"),
    "12": ("Influence", "12-Influence", "influence"), "13": ("Lead", "13-Lead", "lead"),
    "14": ("Prototype", "14-Prototype", "prototype"), "15": ("Evolve", "15-Evolve", "evolve"),
    "16": ("Share", "16-Share", "share"), "17": ("Document", "17-Document", "document"),
    "18": ("Engage", "18-Engage", "engage"), "19": ("Scan", "19-Scan", "scan"), "20": ("Innovate", "20-Innovate", "innovate"),
}

rows = []
for d in LABS:
    rows.append({"n": d["n"], "name": d["name"], "acr": d["acr"], "stage": d["stage"], "explorer": BASE + "lab-explorers/" + d["slug"] + "/"})
for o in OTHERS:
    rows.append({"n": o["n"], "name": o["name"], "acr": o["acr"], "stage": o["stage"], "explorer": BASE + o["url"].replace("../", "")})
rows.sort(key=lambda r: r["n"])
assert [r["n"] for r in rows] == [f"{i:02d}" for i in range(1, 21)], "expected labs 01 to 20"
for r in rows:
    intent, folder, sub = REG[r["n"]]
    r.update(intent=intent, site=f"https://{sub}.successlabsacademy.com", host=f"{sub}.successlabsacademy.com",
             lime=BASE + "lime12/#enterprise-" + sub, github=GH + folder, folder=folder)

# Markdown
md = ["# Super20 · all lab links", "",
      "Every link for the 20 SuperLabs of SuccessLabs Academy in one table: the lab's own site, its explorer,",
      "its page in the LIME12 dashboards and its folder in the SuperLabs repo.", "",
      "Online version: [Super20 links](" + BASE + "lab-explorers/links.html) · Hub: [Super20 lab explorers](" + BASE + "lab-explorers/)", "",
      "| # | Intent | Lab | Lab site | Explorer | LIME12 | GitHub |", "|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['n']} | {r['intent']} | {r['name']} ({r['acr']}) | [{r['host']}]({r['site']}) | [Explorer]({r['explorer']}) | "
              f"[LIME12]({r['lime']}) | [{r['folder']}]({r['github']}) |")
md += ["", "Lab site addresses come from the SuperLabs registry (`registry/labs.json`, `planned_subdomain`).",
       "LIME12 links open the lab in the Enterprise Architect stream; pick any other stream or domain inside LIME12.", ""]
(HERE / "LINKS.md").write_text("\n".join(md), encoding="utf-8")

PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Super20 · All lab links · SuccessLabs Academy</title>
<meta name="claude:search" content="One table with every link for the 20 SuperLabs: each lab's own site, its explorer, its page in the LIME12 dashboards and its folder on GitHub.">
<meta name="description" content="All links for the 20 SuccessLabs SuperLabs in one table: lab site, lab explorer, LIME12 dashboard page and GitHub folder.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;600;700&display=swap" rel="stylesheet">
<style>__CSS____EXTRA__.shell{grid-template-columns:minmax(0,1fr)}#left,#right{display:none}main{max-width:1240px;margin:0 auto;width:100%}
.lt-wrap{overflow-x:auto;border-radius:16px;border:1px solid var(--soft);background:rgba(11,11,11,.72);margin-top:14px}
table.lt{border-collapse:collapse;width:100%;min-width:900px;font-size:14px;color:#fff}
body.light .lt-wrap{background:#fff}body.light table.lt{color:#0B0B0B}
table.lt th{text-align:left;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;padding:12px;background:var(--grad);color:#0B0B0B;position:sticky;top:0}
table.lt td{padding:10px 12px;border-top:1px solid var(--soft);vertical-align:top}
table.lt tr:hover td{background:color-mix(in srgb,var(--p1) 10%,transparent)}
table.lt a{color:inherit;font-weight:700;text-decoration:underline;text-underline-offset:3px}
table.lt .n{font-weight:700;opacity:.8}table.lt small{display:block;opacity:.75;font-size:12px}
.lt-note{font-size:13px;opacity:.85;margin-top:12px}</style></head><body><a class="skip" href="#main">Skip to content</a>
<div class="bg"><div class="shard s1"></div><div class="shard s2"></div><div class="gridl"></div></div>
<header><a class="brand" href="./" aria-label="Super20 hub" style="text-decoration:none;color:inherit"><img src="__LOGO__" alt="SuccessLabs Academy" width="48" height="48"><div><b>Super20</b><small>All lab links</small></div></a>
<nav id="pills" aria-label="Lab kind"></nav><input class="hin" id="q" type="search" placeholder="Filter labs…" aria-label="Filter labs"><a class="hbtn" href="./" title="Super20 hub" aria-label="Super20 hub"><i aria-hidden="true">◎</i><b>Super20</b></a><a class="hbtn" href="../lime12/" title="LIME12 dashboards" aria-label="LIME12 dashboards"><i aria-hidden="true">▣</i><b>LIME12</b></a><button class="hbtn" id="pal" aria-label="Choose page colours" aria-expanded="false" aria-controls="palp"><i></i><b>Colours</b></button><button class="hbtn" id="theme" aria-label="Toggle light or dark">◐</button></header>
<div class="palp" id="palp" role="dialog" aria-label="Page colours" hidden></div>
<div class="shell"><aside id="left"></aside><main id="main">
<span class="badge">SuccessLabs Academy · Super20</span><h1>All 20 lab links</h1>
<p class="lead">Each SuperLab's own site, its explorer, its page in your LIME12 dashboards and its folder on GitHub, in one table.</p>
<div class="lt-wrap"><table class="lt"><thead><tr><th>#</th><th>Lab</th><th>Lab site</th><th>Explorer</th><th>LIME12</th><th>GitHub</th></tr></thead><tbody id="tb">
__ROWS__
</tbody></table></div>
<p class="lt-note">Lab site addresses come from the SuperLabs registry. LIME12 links open the lab in the Enterprise Architect stream; you can switch to any other stream or domain there. The same table is in <a href="https://github.com/nbnayak88/learning-township/blob/main/lab-explorers/LINKS.md">LINKS.md on GitHub</a>.</p>
</main><aside id="right"></aside></div>
<script>
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,y]of Object.entries(a))x==='class'?e.className=y:e.setAttribute(x,y);k.flat().forEach(n=>{if(n!=null&&n!==false)e.append(n)});return e};
const q=document.getElementById('q');q.addEventListener('input',()=>{const v=q.value.trim().toLowerCase();document.querySelectorAll('#tb tr').forEach(t=>{t.hidden=!!v&&!t.textContent.toLowerCase().includes(v)})});
document.getElementById('theme').onclick=()=>document.body.classList.toggle('light');
__CL__
__PAL__</script>__SAI__
</body></html>
"""
e = html.escape
trs = []
for r in rows:
    trs.append(f'<tr><td class="n">{r["n"]}</td><td><b>{e(r["name"])} ({e(r["acr"])})</b><small>{e(r["intent"])} · {e(r["stage"])}</small></td>'
               f'<td><a href="{r["site"]}" target="_blank" rel="noopener">{r["host"]}</a></td>'
               f'<td><a href="{r["explorer"]}">Open explorer</a></td>'
               f'<td><a href="{r["lime"]}">Open in LIME12</a></td>'
               f'<td><a href="{r["github"]}" target="_blank" rel="noopener">{r["folder"]}</a></td></tr>')
page = (PAGE.replace("__CSS__", CSS).replace("__EXTRA__", EXTRA_CSS).replace("__LOGO__", LOGO).replace("__SAI__", SAI)
        .replace("__CL__", CLJS).replace("__PAL__", PALJS).replace("__ROWS__", "\n".join(trs)))
(HERE / "links.html").write_text(page, encoding="utf-8")
print(f"links.html and LINKS.md written with {len(rows)} labs")
