"""Builds the CRM root landing page (index.html) so the base Pages URL does not 404.
Run: python3 scripts/crm/build_crm_landing.py"""
import glob, html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from crm_content import STREAMS

ROOT = glob.glob("02-CRM-*")[0]
BASE = "https://nbnayak88.github.io/learning-township/" + ROOT + "/"
ref = glob.glob(ROOT + "/CRM04-*/sectoral-case-studies/index.html")[0]
LOGO = re.search(r'<img src="(data:[^"]+)"', open(ref).read()).group(1)

cards = []
for code, folder, pfx, title, product, _ in STREAMS:
    hub = os.path.join(ROOT, folder, "sectoral-case-studies", "index.html")
    ok = os.path.exists(hub)
    e = html.escape
    if ok:
        cards.append(f'<a class="card" href="{e(folder)}/sectoral-case-studies/"><span class="k">{code} · {pfx}</span><b>{e(title)}</b><small>{e(product)}. Eleven sector case studies with personas, requirements, tests and AI use cases.</small><span class="go">Open the 11 case studies →</span></a>')
    else:
        cards.append(f'<div class="card soon"><span class="k">{code} · {pfx}</span><b>{e(title)}</b><small>{e(product)}. Planned, not yet published.</small><span class="go">Coming soon</span></div>')
live = sum('class="card"' in c for c in cards)

page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Customer Experience Capability Academy | SuccessLabs Academy</title><meta name="description" content="CRM and Customer Experience capability streams CRM01 to CRM12, with eleven sector case studies each."><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&display=swap" rel="stylesheet"><style>
:root{{--blk:#0B0B0B;--grn:#78B62E;--lime:#92D337;--deep:#2E5A12}}
*{{box-sizing:border-box}}
html{{min-height:100%;background:#4c8f1e;scroll-behavior:smooth}}
body{{margin:0;font:16px/1.6 'Comfortaa',system-ui,Segoe UI,Arial,sans-serif;color:var(--blk);min-height:100vh;background:linear-gradient(160deg,#0B0B0B 0%,#17300a 22%,#3f7d1a 55%,#78B62E 80%,#C6EE74 100%);background-color:#7FBF2E}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 24px 56px}}
header{{display:flex;align-items:center;gap:16px;padding:22px 0}}
header img{{height:54px;width:54px;border-radius:12px;background:#000;object-fit:contain;flex:none;box-shadow:0 2px 8px rgba(0,0,0,.45)}}
header span{{color:#d9f5a8;font-size:14px;letter-spacing:.04em;text-transform:uppercase}}
header .ev{{display:inline-block;margin-top:6px;background:linear-gradient(135deg,#C6EE74,#92D337);color:#0B0B0B;font-weight:700;font-size:13.5px;border-radius:14px;padding:3px 12px;text-transform:none;letter-spacing:0}}
.hero{{padding:30px 0;color:#fff}}
.hero h1{{font-size:clamp(28px,5vw,46px);line-height:1.12;margin:0 0 14px;text-shadow:0 2px 12px rgba(0,0,0,.35)}}
.hero h1 em{{font-style:normal;color:var(--lime)}}
.hero p{{font-size:17px;max-width:760px;color:#f1fbdc;margin:0 0 6px}}
.tags{{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}}
.tags span{{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.35);color:#fff;border-radius:20px;padding:3px 12px;font-size:13px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px;margin-top:10px}}
.card{{display:block;background:rgba(255,255,255,.96);border-radius:16px;padding:20px 22px;text-decoration:none;color:var(--blk);box-shadow:0 10px 30px rgba(0,0,0,.28);border-top:6px solid var(--grn);transition:transform .15s,box-shadow .15s}}
a.card:hover{{transform:translateY(-4px);box-shadow:0 16px 38px rgba(0,0,0,.36)}}
.card .k{{display:inline-block;background:var(--blk);color:var(--lime);border-radius:12px;font-size:11.5px;padding:2px 10px;margin-bottom:8px;letter-spacing:.04em}}
.card b{{display:block;font-size:18px;margin-bottom:6px;line-height:1.3}}
.card small{{display:block;color:#4a5560;font-size:13.5px;line-height:1.55}}
.card .go{{display:inline-block;margin-top:12px;color:var(--deep);font-weight:700}}
.card.soon{{opacity:.78;border-top-color:#b9c4a6}}
footer{{margin-top:26px;color:#e3f6bf;font-size:13px}}
:focus-visible{{outline:3px solid #0B0B0B;outline-offset:2px}}
@media(max-width:640px){{.wrap{{padding:0 14px 40px}}}}
</style></head><body><div class="wrap"><header><img src="{LOGO}" alt="SuccessLabs Academy logo" width="54" height="54"><div><span>SuccessLabs Academy · Architecting Experiences for a Better World</span><div class="ev">Customer Experience Capability Academy · Revenue Tuesday</div></div></header><main><section class="hero"><h1>Customer Experience<br><em>Capability Streams CRM01 to CRM12</em></h1><p>Pick a stream to open its eleven sector case studies. Each case carries personas, 500 requirements, user stories, test scripts, AI use cases, prompts and a delivery workbook.</p><div class="tags"><span>{live} streams live</span><span>12 streams planned</span><span>11 sectors each</span><span>Illustrative, not tenant-tested</span></div></section><div class="grid">{"".join(cards)}</div></main><footer>All enterprises are fictional. Illustrative learning architecture, not a live SAP product. © SuccessLabs Academy.</footer></div></body></html>'''
out = os.path.join(ROOT, "index.html")
open(out, "w").write(page)
print(out, len(page), "live", live)
