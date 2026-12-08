"""Builds the HR root landing page (index.html) as a single no-scroll screen.
Run from repo root: python3 scripts/build_hr_landing.py"""
import glob, html, os, re
ROOT = glob.glob("01-HR-*")[0]
LOGO = re.search(r'<img src="(data:[^"]+)"', open(glob.glob("02-CRM-*/CRM04-*/sectoral-case-studies/index.html")[0]).read()).group(1)
# stream code (folder only, never shown), hub folder, plain-language title, what it means, SAP product
S = [
("HR01","employee-central-sectors","Employee Records","One trusted profile","Employee Central"),
("HR02","sectoral-case-studies","Hiring","Find and win talent","Recruiting"),
("HR03","performance-goals-sectors","Goals & Reviews","Help teams perform","Performance & Goals"),
("HR04","succession-development-sectors","Future Leaders","Know who is next","Succession"),
("HR05","compensation-rewards-sectors","Pay & Bonuses","Reward people fairly","Compensation"),
("HR06","learning-mobility-sectors","Learning & Careers","Grow and move up","Learning"),
("HR07","payroll-sectors","Payroll","Pay right, on time","EC Payroll"),
("HR08","time-sectors","Time & Leave","Shifts and holidays","Time Management"),
("HR09","intelligence-sectors","People Insights","Decide with data","People Analytics"),
("HR10","experience-sectors","Employee Experience","Make work feel better","Qualtrics EX"),
("HR11","ai-sectors","AI for HR","Put Joule to work","Business AI & Joule"),
("HR12","integration-suite-sectors","Connected Systems","Make HR data flow","Integration Suite"),
]
PHOTO = "https://images.unsplash.com/photo-1758691737543-09a1b2b715fa?auto=format&fit=crop&w=1200&q=70"
e = html.escape
tiles = []
for code, hub, title, benefit, product in S:
    folder = [d for d in os.listdir(ROOT) if d.startswith(code + "-") and os.path.exists(f"{ROOT}/{d}/{hub}/index.html")][0]
    tiles.append(f'<a href="{e(folder)}/{hub}/"><b>{e(title)}</b><span>{e(benefit)}</span><small>{e(product)}</small></a>')
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html{background:#0B0B0B}
body{font-family:'Comfortaa',system-ui,Segoe UI,Arial,sans-serif;color:#fff}
.screen{height:calc(100vh - var(--sla-top,0px) - var(--sla-bottom,0px));height:calc(100dvh - var(--sla-top,0px) - var(--sla-bottom,0px));min-height:440px;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr)}
.hero{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:12px;padding:clamp(14px,3vw,36px);background:linear-gradient(180deg,rgba(11,11,11,.55),rgba(11,11,11,.35) 40%,rgba(18,38,8,.94)),url('PHOTO') center/cover,linear-gradient(160deg,#17300a,#3f7d1a)}
.brand{display:flex;align-items:center;gap:10px;font-size:12px;color:#d9f5a8}
.brand img{width:40px;height:40px;border-radius:10px;background:#000;object-fit:contain;flex:none}
h1{font-size:clamp(24px,min(4vw,7vh),54px);line-height:1.12;text-shadow:0 2px 14px rgba(0,0,0,.6)}
h1 em{font-style:normal;color:#C6EE74;display:block}
.hero p{margin-top:10px;font-size:clamp(12px,1.3vw,17px);line-height:1.5;color:#f1fbdc;max-width:34em}
.credit{font-size:10px;color:#cfe6ad}.credit a{color:inherit}
main{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(4,minmax(0,1fr));gap:clamp(6px,1vw,12px);padding:clamp(8px,1.5vw,20px);background:linear-gradient(150deg,#17300a,#3f7d1a 55%,#78B62E);min-height:0}
main a{display:flex;flex-direction:column;justify-content:center;min-height:0;overflow:hidden;padding:4px clamp(8px,1.2vw,16px);border-radius:12px;background:#fff;color:#0B0B0B;text-decoration:none;border-left:5px solid #92D337;transition:transform .15s}
main a:hover{transform:translateY(-2px);background:#f4ffe6}
main b{font-size:clamp(13px,1.35vw,19px);line-height:1.2}
main span{font-size:clamp(11px,1vw,14px);line-height:1.35;color:#3d4a35}
main small{font-size:clamp(10px,.8vw,11px);line-height:1.4;color:#2E5A12}
:focus-visible{outline:3px solid #C6EE74;outline-offset:2px}
@media(max-width:760px){
.screen{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,34fr) minmax(0,66fr);min-height:520px}
.hero{padding:10px 14px;gap:4px}.brand img{width:30px;height:30px}.brand{font-size:10px}
h1{font-size:clamp(19px,min(6.4vw,3.6vh),34px)}.hero p{display:none}
main{grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(6,minmax(0,1fr));gap:5px;padding:6px}
main a{padding:2px 8px;border-radius:9px}main small{display:none}main b{font-size:clamp(12px,3.4vw,16px)}main span{font-size:clamp(10px,2.7vw,13px)}
}
@media(max-height:520px) and (min-width:761px){main small,.hero p{display:none}}
""".replace("PHOTO", PHOTO)
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Build a workplace people love | SuccessLabs Academy</title><meta name="description" content="Learn HR transformation on SAP SuccessFactors: hiring, payroll, learning, AI and more, with real-world style sector cases."><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><div class="screen"><header class="hero"><div class="brand"><img src="{LOGO}" alt="SuccessLabs Academy logo"><span>SuccessLabs Academy<br>Human Capital · Workforce Monday</span></div><div><h1>Build a workplace<em>people love.</em></h1><p>From the first hire to the next leader: pick a challenge and practise solving it on SAP SuccessFactors.</p></div><div class="credit">Photo: <a href="https://unsplash.com/@silverkblack" target="_blank" rel="noopener">Vitaly Gariev</a> / <a href="https://unsplash.com/" target="_blank" rel="noopener">Unsplash</a> · All enterprises are fictional. © SuccessLabs Academy</div></header><main aria-label="Choose a challenge">{"".join(tiles)}</main></div></body></html>"""
open(f"{ROOT}/index.html","w").write(page); print(len(page))
