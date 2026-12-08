"""Builds the HR root landing page (index.html) as a single no-scroll screen.
Run from repo root: python3 scripts/build_hr_landing.py"""
import glob, html, json, os, re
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
# free Unsplash photos: id, alt text
PHOTOS = [
("photo-1577962917302-cd874c4e31d2","Women and men applauding a colleague in a meeting room"),
("photo-1758691736975-9f7f643d178e","Four professionals standing together in an office"),
("photo-1664575599730-0814817939de","Two women working together on a laptop"),
]
WEBINAR = "https://hub.successlabsacademy.com/web/checkout/694af8798dd872a219700dd3"
# Sanskrit line, source, English meaning; one per day (India time)
SHLOKAS = [
("विद्या ददाति विनयं विनयाद् याति पात्रताम्।","Hitopadesha","Knowledge gives humility, and humility makes one worthy."),
("योगः कर्मसु कौशलम्।","Bhagavad Gita 2.50","Yoga is skill in action."),
("न हि ज्ञानेन सदृशं पवित्रमिह विद्यते।","Bhagavad Gita 4.38","Nothing in this world purifies like knowledge."),
("आ नो भद्राः क्रतवो यन्तु विश्वतः।","Rig Veda 1.89.1","Let noble thoughts come to us from every side."),
("कर्मण्येवाधिकारस्ते मा फलेषु कदाचन।","Bhagavad Gita 2.47","Your right is to the work, never to its fruits."),
("वसुधैव कुटुम्बकम्।","Maha Upanishad 6.71","The world is one family."),
("सा विद्या या विमुक्तये।","Vishnu Purana 1.19.41","True knowledge is that which liberates."),
("सं गच्छध्वं सं वदध्वं सं वो मनांसि जानताम्।","Rig Veda 10.191.2","Walk together, speak together, understand one another."),
("उद्यमेन हि सिध्यन्ति कार्याणि न मनोरथैः।","Hitopadesha","Work succeeds through effort, not by wishing."),
("उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत।","Katha Upanishad 1.3.14","Arise, awake, and learn from the best."),
("सह नाववतु। सह नौ भुनक्तु। सह वीर्यं करवावहै।","Taittiriya Upanishad","May we be protected, nourished and work with vigour together."),
("उद्धरेदात्मनात्मानं नात्मानमवसादयेत्।","Bhagavad Gita 6.5","Lift yourself by your own self; do not let yourself sink."),
("श्रद्धावाँल्लभते ज्ञानम्।","Bhagavad Gita 4.39","One who has faith attains knowledge."),
("सत्यमेव जयते।","Mundaka Upanishad 3.1.6","Truth alone triumphs."),
]
e = html.escape
tiles = []
for code, hub, title, benefit, product in S:
    folder = [d for d in os.listdir(ROOT) if d.startswith(code + "-") and os.path.exists(f"{ROOT}/{d}/{hub}/index.html")][0]
    tiles.append(f'<a href="{e(folder)}/{hub}/"><b>{e(title)}</b><span>{e(benefit)}</span><small>{e(product)}</small></a>')
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html{background:#f6fceb}
body{font-family:'Comfortaa',system-ui,Segoe UI,Arial,sans-serif;color:#10240a}
.screen{height:calc(100vh - var(--sla-top,0px) - var(--sla-bottom,0px));height:calc(100dvh - var(--sla-top,0px) - var(--sla-bottom,0px));min-height:480px;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);grid-template-rows:minmax(0,1fr) auto}
.hero{display:flex;flex-direction:column;gap:clamp(6px,1.4vh,16px);min-height:0;padding:clamp(10px,2.2vh,26px) clamp(14px,2.4vw,34px);background:linear-gradient(160deg,#fff,#f1fadf)}
.brand{display:flex;align-items:center;gap:10px;font-size:12px;color:#2E5A12}.brand b{font-size:1.3em}
.brand img{width:38px;height:38px;border-radius:10px;background:#000;object-fit:contain;flex:none}
.motto{align-self:flex-start;background:#2E5A12;color:#fff;font-weight:700;border-radius:99px;padding:6px 16px;font-size:clamp(12px,min(1.4vw,2.2vh),19px)}
h1{font-size:clamp(24px,min(3.5vw,5.8vh),52px);line-height:1.14}
h1 em{font-style:normal;color:#3f7d1a}
.lead{font-size:clamp(12px,min(1.15vw,2vh),16px);line-height:1.5;color:#33452a}
.lead strong{color:#2E5A12}
.act{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px}
.cta{background:#92D337;color:#0B0B0B;font-weight:700;text-decoration:none;border-radius:12px;padding:10px 20px;font-size:clamp(13px,1.1vw,16px);box-shadow:0 6px 16px rgba(63,125,26,.28)}
.cta:hover{background:#a6e54d}
.proof{font-size:12px;color:#2E5A12}
.photos{flex:1;min-height:0;display:grid;grid-template-columns:3fr 2fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr);gap:6px}
.photos img{width:100%;height:100%;min-height:0;object-fit:cover;border-radius:12px;background:#dcefc0}
.photos img:first-child{grid-row:span 2}
main{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(4,minmax(0,1fr));gap:clamp(6px,.8vw,12px);padding:clamp(8px,1.2vw,18px);background:#e4f4c6;min-height:0}
main a{display:flex;flex-direction:column;justify-content:center;min-height:0;overflow:hidden;padding:3px clamp(8px,1vw,14px);border-radius:12px;background:#fff;color:#10240a;text-decoration:none;border-left:5px solid #78B62E;box-shadow:0 3px 10px rgba(46,90,18,.1);transition:transform .15s}
main a:hover{transform:translateY(-2px);background:#fbfff3}
main b{font-size:clamp(13px,1.25vw,18px);line-height:1.2}
main span{font-size:clamp(11px,.95vw,14px);line-height:1.35;color:#3d4a35}
main small{font-size:clamp(10px,.75vw,11px);line-height:1.4;color:#2E5A12}
footer{grid-column:1/-1;display:flex;align-items:center;justify-content:space-between;gap:4px 24px;padding:8px clamp(14px,2.4vw,34px);background:#2E5A12;color:#fff}
.shloka{font-size:13px;line-height:1.45}
.shloka b{font-family:'Noto Sans Devanagari',sans-serif;font-size:16px;color:#d9f5a8;margin-right:10px}
.credit{font-size:9.5px;line-height:1.5;color:#d3e8b8;text-align:right;max-width:30em}.credit a{color:inherit}
:focus-visible{outline:3px solid #2E5A12;outline-offset:2px}
@media(max-width:760px){
.screen{grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr) auto;min-height:520px}
.hero{padding:8px 12px;gap:5px}.brand img{width:28px;height:28px}.brand{font-size:10px}
.motto{padding:4px 10px;font-size:11.5px}h1{font-size:clamp(18px,5.6vw,30px)}h1 em{display:inline}.lead{font-size:11px}.lead span,.proof{display:none}
.cta{padding:7px 14px;font-size:12px}
.photos{flex:none;height:clamp(0px,calc(100dvh - 620px),150px);grid-template-columns:repeat(3,1fr);grid-template-rows:minmax(0,1fr)}.photos img:first-child{grid-row:auto}
main{grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(6,minmax(0,1fr));gap:5px;padding:6px}
main a{padding:1px 8px;border-radius:9px}main small{display:none}main b{font-size:clamp(12px,3.3vw,15px)}main span{font-size:clamp(10px,2.6vw,12px)}
footer{flex-direction:column;gap:2px;padding:5px 10px;text-align:center}.shloka{font-size:10.5px}.shloka b{display:block;margin:0;font-size:13px}.credit{text-align:center;font-size:8.5px;max-width:none}
}
@media(max-width:760px) and (max-height:700px){.photos{display:none}}
@media(max-height:620px) and (min-width:761px){main small,.proof{display:none}}
"""
img = "".join(f'<img src="https://images.unsplash.com/{i}?auto=format&amp;fit=crop&amp;crop=faces&amp;w=800&amp;q=75" alt="{e(alt)}">' for i, alt in PHOTOS)
JS = "(()=>{const s=" + json.dumps(SHLOKAS, ensure_ascii=False) + ";const x=s[Math.floor((Date.now()+19800000)/864e5)%s.length];document.getElementById('sk').textContent=x[0];document.getElementById('en').textContent=x[2]+' ('+x[1]+')'})();"
first = SHLOKAS[0]
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Skilled In India. Skilled For The World. | SuccessLabs Academy</title><meta name="description" content="Build a workplace people love: practise HR transformation on SAP SuccessFactors across 12 challenges and 11 industry sectors."><meta property="og:title" content="Skilled In India. Skilled For The World."><meta property="og:description" content="Bringing Nalanda To The Heart Of Your Enterprise."><meta property="og:image" content="https://images.unsplash.com/{PHOTOS[0][0]}?auto=format&amp;fit=crop&amp;w=1200&amp;h=630&amp;q=75"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://images.unsplash.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&family=Noto+Sans+Devanagari:wght@600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><div class="screen"><header class="hero"><div class="brand"><img src="{LOGO}" alt="SuccessLabs Academy logo"><span>SuccessLabs Academy<br><b>Human Capital Capability Academy</b></span></div><p class="motto">Skilled In India. Skilled For The World.</p><h1>Build A Workplace <em>People Love.</em></h1><p class="lead"><strong>Bringing Nalanda To The Heart Of Your Enterprise.</strong> <span>Pick a challenge and practise solving it on SAP SuccessFactors.</span></p><div class="act"><a class="cta" href="{e(WEBINAR)}" target="_blank" rel="noopener">Join the Global Talent Pool →</a><span class="proof">12 challenges · 11 industry sectors</span></div><div class="photos">{img}</div></header><main aria-label="Choose a challenge">{"".join(tiles)}</main><footer><p class="shloka" aria-label="Shloka of the day"><b id="sk" lang="sa">{first[0]}</b><span id="en">{first[2]} ({first[1]})</span></p><p class="credit">Photos: Smartworks Coworking, <a href="https://unsplash.com/@silverkblack" target="_blank" rel="noopener">Vitaly Gariev</a>, Microsoft 365 / <a href="https://unsplash.com/" target="_blank" rel="noopener">Unsplash</a><br>All enterprises are fictional. © SuccessLabs Academy</p></footer></div><script>{JS}</script></body></html>"""
open(f"{ROOT}/index.html","w").write(page); print(len(page))
