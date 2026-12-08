"""Builds the HR root landing page (index.html) with a table of HR01-HR12.
Run from repo root: python3 scripts/build_hr_landing.py"""
import glob, html, os, re
ROOT = glob.glob("01-HR-*")[0]
LOGO = re.search(r'<img src="(data:[^"]+)"', open(glob.glob("02-CRM-*/CRM04-*/sectoral-case-studies/index.html")[0]).read()).group(1)
# code, hub folder, stream name, SAP SuccessFactors focused name
S = [
("HR01","employee-central-sectors","Architecting Autonomous Workforce Foundations","SAP SuccessFactors Employee Central: Core HR Foundations"),
("HR02","sectoral-case-studies","Architecting Autonomous Talent Acquisition","SAP SuccessFactors Recruiting with SmartRecruiters: Talent Acquisition"),
("HR03","performance-goals-sectors","Architecting High-Performance Organizations","SAP SuccessFactors Performance and Goals: High Performance"),
("HR04","succession-development-sectors","Architecting Growth Leadership","SAP SuccessFactors Succession and Development: Growth Leadership"),
("HR05","compensation-rewards-sectors","Architecting Rewards and Performance Excellence","SAP SuccessFactors Compensation and Variable Pay: Rewards"),
("HR06","learning-mobility-sectors","Architecting Continuous Learning and Mobility","SAP SuccessFactors Learning and Opportunity Marketplace: Mobility"),
("HR07","payroll-sectors","Architecting Autonomous Payroll Enterprises","SAP SuccessFactors Employee Central Payroll: Autonomous Payroll"),
("HR08","time-sectors","Architecting Workforce Time Operations","SAP SuccessFactors Time Management: Workforce Time Operations"),
("HR09","intelligence-sectors","Architecting Workforce Intelligence","SAP SuccessFactors People Analytics: Workforce Intelligence"),
("HR10","experience-sectors","Architecting Digital Employee Experience","SAP SuccessFactors with Qualtrics EX: Digital Employee Experience"),
("HR11","ai-sectors","Architecting AI-Powered HR Enterprises","SAP SuccessFactors Business AI and Joule: AI-Powered HR"),
("HR12","integration-suite-sectors","Architecting Connected HR Enterprises","SAP Integration Suite for SuccessFactors: Connected HR"),
]
e = html.escape
rows, cards = [], []
for code, hub, name, custom in S:
    folder = [d for d in os.listdir(ROOT) if d.startswith(code + "-") and os.path.exists(f"{ROOT}/{d}/{hub}/index.html")][0]
    assert os.path.exists(f"{ROOT}/{folder}/{hub}/index.html"), code
    href = f"{folder}/{hub}/"
    rows.append(f'<tr><th scope="row">{code}</th><td>{e(name)}</td><td><b>{e(custom)}</b></td><td><a href="{e(href)}">Open</a></td></tr>')
    cards.append(f'<a class="card" href="{e(href)}"><span class="k">{code}</span><b>{e(custom)}</b><small>{e(name)}</small><span class="go">Open sector case packs →</span></a>')
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Human Capital Capability Academy | SuccessLabs Academy</title><meta name="description" content="HR streams HR01 to HR12 on SAP SuccessFactors, with sector case packs."><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&display=swap" rel="stylesheet"><style>
:root{{--blk:#0B0B0B;--grn:#78B62E;--lime:#92D337;--deep:#2E5A12}}
*{{box-sizing:border-box}}html{{min-height:100%;background:#4c8f1e;scroll-behavior:smooth}}
body{{margin:0;font:16px/1.6 'Comfortaa',system-ui,Segoe UI,Arial,sans-serif;color:var(--blk);min-height:100vh;background:linear-gradient(160deg,#0B0B0B 0%,#17300a 22%,#3f7d1a 55%,#78B62E 80%,#C6EE74 100%);background-color:#7FBF2E}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 24px 56px}}
header{{display:flex;align-items:center;gap:16px;padding:22px 0}}
header img{{height:54px;width:54px;border-radius:12px;background:#000;object-fit:contain;flex:none}}
header span{{color:#d9f5a8;font-size:14px;letter-spacing:.04em;text-transform:uppercase}}
header .ev{{display:inline-block;margin-top:6px;background:linear-gradient(135deg,#C6EE74,#92D337);color:#0B0B0B;font-weight:700;font-size:13.5px;border-radius:14px;padding:3px 12px;text-transform:none;letter-spacing:0}}
.hero{{padding:30px 0;color:#fff}}.hero h1{{font-size:clamp(28px,5vw,46px);line-height:1.12;margin:0 0 14px;text-shadow:0 2px 12px rgba(0,0,0,.35)}}.hero h1 em{{font-style:normal;color:var(--lime)}}
.hero p{{font-size:17px;max-width:760px;color:#f1fbdc;margin:0}}
.article{{background:#fff;border-radius:16px;padding:22px;margin:20px 0;box-shadow:0 10px 30px rgba(0,0,0,.2)}}
.article h2{{margin:0 0 10px;color:var(--deep);font-size:22px}}
.scroll{{overflow-x:auto}}table{{width:100%;border-collapse:collapse;font-size:14.5px}}
td,th{{padding:10px;text-align:left;border-bottom:1px solid #ddd;vertical-align:top}}thead th{{background:#2E5A12;color:#fff;white-space:nowrap}}tbody th{{color:var(--deep)}}
a{{color:var(--deep);font-weight:700}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:18px}}
.card{{display:block;background:rgba(255,255,255,.96);border-radius:16px;padding:20px 22px;text-decoration:none;color:var(--blk);box-shadow:0 10px 30px rgba(0,0,0,.28);border-top:6px solid var(--grn);transition:transform .15s}}
.card:hover{{transform:translateY(-4px)}}
.card .k{{display:inline-block;background:var(--blk);color:var(--lime);border-radius:12px;font-size:11.5px;padding:2px 10px;margin-bottom:8px}}
.card b{{display:block;font-size:17px;margin-bottom:6px;line-height:1.3}}.card small{{display:block;color:#4a5560;font-size:13.5px}}.card .go{{display:inline-block;margin-top:12px;color:var(--deep);font-weight:700}}
footer{{margin-top:26px;color:#e3f6bf;font-size:13px}}:focus-visible{{outline:3px solid #0B0B0B;outline-offset:2px}}
@media(max-width:640px){{.wrap{{padding:0 14px 40px}}}}
</style></head><body><div class="wrap"><header><img src="{LOGO}" alt="SuccessLabs Academy logo" width="54" height="54"><div><span>SuccessLabs Academy · Architecting Experiences for a Better World</span><div class="ev">Human Capital Capability Academy · Workforce Monday</div></div></header><main><section class="hero"><h1>Human Capital<br><em>Streams HR01 to HR12 on SAP SuccessFactors</em></h1><p>Open a stream to reach its sector case packs. Stream names follow the academy catalogue; the SuccessFactors names show the module each stream centres on.</p></section><section class="article"><h2>All 12 Streams</h2><div class="scroll"><table><thead><tr><th>Code</th><th>Stream Name</th><th>SAP SuccessFactors Focus</th><th>Link</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></section><div class="grid">{"".join(cards)}</div></main><footer>All enterprises are fictional. Illustrative learning architecture. © SuccessLabs Academy.</footer></div></body></html>'''
open(f"{ROOT}/index.html","w").write(page); print(len(page))
