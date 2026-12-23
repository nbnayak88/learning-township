"""Build the SuperLabs lab explorers (one page per lab) and the hub page.

Reads lab-explorers/content/<slug>.json (one file per SuperLab: rules and Do's & Don'ts from the lab's
Notion page, plays, 18 sector and domain labs, activities, self-check, reference shelf checked in
December 2026) and writes for each lab:
  lab-explorers/<slug>/index.html, sheets.html, data/*.csv, data/<slug>.json, data/<slug>.xlsx
and the hub lab-explorers/index.html.

Run:  python3 lab-explorers/tools/build.py
Styles, logo, ColorsLab-108 gradients and the sheets template are reused from sap-explorer, the same way
the Industry Intelligence and Research & Innovation explorers do. Check overlap first with tools/overlap.py.
"""
import csv, json, re
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parent
PEN_DRAFT = True  # founder's-pen notes show a Draft tag until Niladri approves the wording
CHECKED = "December 2026"

REF = (REPO / "sap-explorer" / "index.html").read_text(encoding="utf-8")
CSS = re.search(r"<style>(.*?)</style>", REF, re.S).group(1)
LOGO = re.search(r'<img src="(data:image/png;base64,[^"]+)"', REF).group(1)
CLJS = re.search(r"(const CL=\[\[.*?\]\];)", REF, re.S).group(1)
PALJS = REF[REF.index("(function(){const B=document.body,btn=document.getElementById('pal')"):REF.index("</script><script src=\"https://nbnayak88")]
SAI = '<script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>'

LABS = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((HERE / "content").glob("*.json"))]
LABS.sort(key=lambda d: d["n"])
OTHERS = [  # Super20 labs 18 to 20, built earlier as their own explorers (kept at their live paths)
 {"n": "18", "intent": "Engage", "name": "Experts Connect", "acr": "ECL", "url": "../experts-connect/", "stage": "Beginner",
  "promise": "Ask. Listen. Apply.", "core": "Enable interaction with experts and real-world practitioners"},
 {"n": "19", "intent": "Scan", "name": "Industry Intelligence Lab", "acr": "GIL", "url": "../industry-intelligence/", "stage": "Advanced",
  "promise": "Scan. Sense. Connect. Lead.", "core": "Scan and Understand how industries influence processes, systems, and architecture decisions"},
 {"n": "20", "intent": "Innovate", "name": "Research & Innovation Lab", "acr": "RIL", "url": "../research-innovation/", "stage": "Advanced",
  "promise": "Research that reaches people.", "core": "Encourage critical thinking, exploration, and new solution development"},
]
LIME12 = {"title": "LIME12 lab dashboards", "url": "https://nbnayak88.github.io/learning-township/lime12/",
          "what": "Open this lab inside any of the 12 architecture streams and 7 enterprise domains, with its sprint tasks and status"}
EVID = {"verified": "Verified on source", "partly-verified": "Partly verified"}

EXTRA_CSS = """
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}.three{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}@media(max-width:900px){.two,.three{grid-template-columns:1fr}}
.path{grid-template-columns:repeat(5,1fr)}@media(max-width:900px){.path{grid-template-columns:1fr 1fr}}
.list{background:var(--panel);border-radius:var(--r);padding:14px 18px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);color:var(--text)}
.list h3{font-size:14px;margin-bottom:8px;color:var(--deep)}.list li{margin:6px 0 6px 18px;font-size:13.5px}.list p{font-size:13.5px;line-height:1.55}
.q32{font-size:17px;line-height:1.45;font-weight:700;color:var(--text);background:var(--panel);border-radius:var(--r);padding:16px 18px;border-left:8px solid var(--p1);box-shadow:0 10px 30px rgba(0,0,0,.25)}
.pen{position:relative;background:var(--panel);color:var(--text);border-radius:var(--r);padding:18px 20px 16px 56px;margin:14px 0;box-shadow:0 10px 30px rgba(0,0,0,.25);border-left:8px solid var(--deep);font-size:15px;line-height:1.6;font-style:italic}
.pen:before{content:"✒";position:absolute;left:18px;top:16px;font-size:24px;font-style:normal;color:var(--deep)}
.pen b{display:block;font-style:normal;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--deep);margin-bottom:6px}
.pen .tag{font-style:normal;margin-left:8px;vertical-align:middle}
.tag.ok{background:var(--deep);color:#fff;border-color:var(--deep)}.tag.pend{background:#FFF6D9;color:#6b4a00;border-color:#e3c15a}
.rules{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.rule{background:var(--panel);color:var(--text);border-radius:var(--r);padding:14px 16px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);font-size:13px;line-height:1.5}
.rule i{font-style:normal;font-weight:700;font-size:26px;color:var(--soft);float:right;line-height:1}.rule b{display:block;color:var(--deep);font-size:14px;margin-bottom:4px}
.dd td:first-child{border-left:5px solid var(--p1)}.dd td:last-child{border-left:5px solid #d98b8b}
.lens{background:var(--panel);color:var(--text);border-radius:var(--r);padding:14px 18px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);margin-bottom:12px}
.lens h3{font-size:15px;color:var(--deep)}.lens p{font-size:13px;color:var(--muted);margin:2px 0 8px}
.lvls{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;font-size:12.5px}@media(max-width:700px){.lvls{grid-template-columns:1fr}}
.lvls div{background:var(--tint);border-radius:10px;padding:8px 10px}.lvls b{display:block;color:var(--deep)}
.rate{display:flex;gap:6px;align-items:center;margin-top:10px;flex-wrap:wrap}.rate button{font:700 14px Comfortaa,sans-serif;width:40px;height:40px;border-radius:50%;border:2px solid var(--deep);background:transparent;color:var(--deep);cursor:pointer}
.rate button[aria-pressed=true]{background:var(--deep);color:#fff}.score{font:700 22px Comfortaa,sans-serif;color:var(--deep)}
.deck{background:var(--panel);border-radius:var(--r);padding:16px 20px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);color:var(--text);outline:none}
.deck:focus-visible{box-shadow:0 0 0 3px var(--deep)}
.dhd{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:700;color:var(--deep);font-size:13px;margin-bottom:10px;flex-wrap:wrap}
.dots{display:flex;gap:8px;flex-wrap:wrap}.dot{width:14px;height:14px;border-radius:50%;border:2px solid var(--deep);background:transparent;padding:0;cursor:pointer}.dot.on{background:var(--deep)}
.slide h3{font-size:22px;line-height:1.2;margin:10px 0 8px;color:var(--text)}.slide p{font-size:15px;line-height:1.55;margin:6px 0}.slide p b{color:var(--deep)}
.slide.big h3{font-size:clamp(26px,4vw,46px)}.slide.big p{font-size:clamp(16px,2vw,22px)}
.dctl{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px;align-items:center}
.dbtn{font:700 13px/1 Comfortaa,sans-serif;border:2px solid var(--deep);background:transparent;color:var(--deep);border-radius:999px;padding:10px 16px;cursor:pointer;min-height:42px}
.dbtn.pri{background:var(--deep);color:#fff}.dbtn:disabled{opacity:.35;cursor:default}.dbtn:focus-visible{outline:3px solid var(--p1);outline-offset:2px}
.dsel{font:700 13px Comfortaa,sans-serif;border:2px solid var(--deep);border-radius:999px;padding:8px 12px;color:var(--deep);background:transparent;min-height:42px}
.show{position:fixed;inset:0;z-index:1000;background:rgba(5,12,3,.86);display:flex;align-items:center;justify-content:center;padding:16px}
.shin{background:var(--panel);color:var(--text);border-radius:22px;width:min(1120px,100%);max-height:100%;overflow:auto;padding:22px 28px;border-top:10px solid var(--p1);box-shadow:0 30px 80px rgba(0,0,0,.5)}
.stop{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:700;color:var(--deep);font-size:14px}
.trow{display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin-top:18px;padding-top:16px;border-top:2px solid var(--tint)}
.ring{--p:100;width:124px;height:124px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(var(--deep) calc(var(--p)*1%),var(--tint) 0);flex:none}
.ring b{width:100px;height:100px;border-radius:50%;background:var(--panel);display:grid;place-items:center;font:700 28px Comfortaa,sans-serif;color:var(--deep)}
.tmsg{flex:1;min-width:220px;font-size:15px;line-height:1.5}.tmsg small{display:block;color:var(--muted);font-size:12.5px;margin-top:4px}
a.hbtn{display:inline-flex;align-items:center;gap:6px;font:700 12.5px/1 Comfortaa,sans-serif;text-decoration:none;color:var(--deep)}a.hbtn:hover{text-decoration:none;background:var(--tint)}@media(max-width:820px){a.hbtn b{display:none}}
.gl{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}.gl div{background:var(--panel);color:var(--text);border-radius:12px;padding:12px 14px;font-size:13px;box-shadow:0 6px 18px rgba(0,0,0,.2)}.gl b{display:block;color:var(--deep);margin-bottom:3px}
"""

HTML = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ Explorer · SuccessLabs Academy</title>
<meta name="claude:search" content="__SEARCH__">
<meta name="description" content="__DESC__">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;600;700&display=swap" rel="stylesheet">
<style>__CSS____EXTRA__</style></head><body data-dom="ALL"><a class="skip" href="#main">Skip to content</a>
<div class="bg"><div class="shard s1"></div><div class="shard s2"></div><div class="gridl"></div></div>
<header><button class="brand" id="home" aria-label="Home"><img src="__LOGO__" alt="SuccessLabs Academy" width="48" height="48"><div><b>__SHORT__</b><small>__TAG__</small></div></button>
<nav id="pills" aria-label="Lab kind"></nav><input class="hin" id="q" type="search" placeholder="Search plays, activities, labs, sources…" aria-label="Search"><a class="hbtn" href="../" title="All 20 Super20 lab explorers" aria-label="All Super20 lab explorers"><i aria-hidden="true">◎</i><b>Super20</b></a><a class="hbtn" href="../../lime12/" title="This lab in your LIME12 dashboards" aria-label="LIME12 dashboards"><i aria-hidden="true">▣</i><b>LIME12</b></a><a class="hbtn" href="sheets.html" title="View the workbook online" aria-label="View sheets online"><i aria-hidden="true">▦</i><b>Sheets</b></a><a class="hbtn" href="data/__SLUG__.xlsx" download="__SLUG__.xlsx" title="Download the whole explorer as one Excel workbook" aria-label="Download Excel"><i aria-hidden="true">⬇</i><b>Excel</b></a><button class="hbtn" id="pal" aria-label="Choose page colours" aria-expanded="false" aria-controls="palp"><i></i><b>Colours</b></button><button class="hbtn" id="theme" aria-label="Toggle light or dark">◐</button></header>
<div class="palp" id="palp" role="dialog" aria-label="Page colours" hidden></div>
<div class="shell"><aside id="left"></aside><main id="main"></main><aside id="right" class="fl"></aside></div>
<script id="d" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('d').textContent);
const LB=Object.fromEntries(D.focus.map(l=>[l.code,l]));
const mixK=n=>`color-mix(in srgb,var(--p1) ${n}%,#0B0B0B)`;
let st={kind:'ALL',lab:null,view:'home'};
const $=s=>document.querySelector(s);
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,y]of Object.entries(a))x==='class'?e.className=y:e.setAttribute(x,y);k.flat().forEach(n=>{if(n!=null&&n!==false)e.append(n)});return e};
const q=()=>$('#q').value.trim().toLowerCase();
const hit=o=>{const Q=q();return !Q||JSON.stringify(o).toLowerCase().includes(Q)};
const draft=()=>D.draft?el('span',{class:'tag pend'},'Draft for Niladri\\'s review'):null;
function pen(txt){return el('div',{class:'pen'},el('b',{},'From the founder\\'s pen',draft()),txt,el('div',{style:'font-style:normal;font-size:12.5px;margin-top:8px;color:var(--muted)'},'Dr. Niladri Bihari Nayak · Founder, SuccessLabs Academy'))}
function go(v,lab){st.view=v;if(lab!==undefined)st.lab=lab;try{history.replaceState(null,'','#'+(v==='lab'&&st.lab?st.lab:v).toLowerCase())}catch(e){}render();window.scrollTo(0,0)}
function hero(badge,title,lead,tiles){return [el('span',{class:'badge'},badge),el('h1',{},title),el('p',{class:'lead'},lead),el('div',{class:'tiles'},tiles.map(([n,l])=>el('div',{class:'tile'},el('b',{},String(n)),el('span',{},l))))]}
function labBtn(l,i){const b=el('button',{class:'sl'+(st.view==='lab'&&st.lab===l.code?' on':'')},el('span',{class:'orb',style:`background:linear-gradient(135deg,${mixK(i*7%60)},${mixK(30+i*5%50)})`}),el('span',{},l.n+' · '+l.name,el('em',{},l.kind==='Sector'?'GICS '+l.gics:l.day)));b.onclick=()=>go('lab',l.code);return b}
const VIEWS=[['home','Overview'],['plays','Signature plays'],['activities','Lab activities'],['check','Self-check'],['shelf','Reference shelf'],['assets','Already in this lab'],['glossary','Glossary'],['pen','Founder\\'s pen'],['method','How we built this']];
function chrome(){const p=$('#pills');p.replaceChildren();[['ALL','All'],['Sector','Sectors'],['Domain','Domains']].forEach(([k,l])=>{const b=el('button',{class:'pill'+(st.kind===k?' on':'')},l);b.onclick=()=>{st.kind=k;render()};p.append(b)});
 const L=$('#left');L.replaceChildren();
 if(st.kind!=='Domain'){L.append(el('h6',{},'11 sector labs'));D.focus.filter(l=>l.kind==='Sector').forEach((l,i)=>L.append(labBtn(l,i)))}
 if(st.kind!=='Sector'){L.append(el('h6',{},'7 domain labs'));D.focus.filter(l=>l.kind==='Domain').forEach((l,i)=>L.append(labBtn(l,i+11)))}
 const R=$('#right');R.replaceChildren(el('h6',{},'Explore'));VIEWS.forEach(([v,l])=>{const b=el('button',{class:'sl'+(st.view===v?' on':'')},el('span',{class:'orb'}),l);b.onclick=()=>go(v,null);R.append(b)});
 R.append(el('div',{class:'legend'},el('div',{},el('b',{},D.lab.acr+' · '+D.lab.stage)),el('div',{},D.lab.core)))}
function focusCards(){[['Sector','11 sector labs'],['Domain','7 domain labs']].filter(([k])=>st.kind==='ALL'||st.kind===k).forEach(([k,h],j)=>{const F=D.focus.filter(l=>l.kind===k&&hit(l));if(!F.length)return;$('#main').append(el('h2',{},h));const g=el('div',{class:'dgrid'});F.forEach((l,i)=>{const b=el('button',{class:'dcard',style:`--c1:${mixK((i+j*11)*6%40)};--c2:${mixK(40+(i+j*11)*4%40)}`},el('small',{},l.n+' · '+(k==='Sector'?'GICS '+l.gics:l.day)),el('h3',{},l.name),el('p',{},l.question),el('p',{style:'margin-top:8px;font-weight:700'},'You make: '+l.artifact));b.onclick=()=>go('lab',l.code);g.append(b)});$('#main').append(g)})}
function vHome(){const m=$('#main'),L=D.lab;
 m.append(...hero('SuperLabs '+L.n+' · '+L.intent+' · '+L.stage,L.promise,L.lead,[[18,'sector and domain labs'],[D.plays.length,'signature plays'],[D.acts.length,'lab activities'],[D.shelf.length,'sources checked'],[D.rules.length,'lab rules']]));
 m.append(el('div',{class:'two'},el('div',{class:'list'},el('h3',{},'Core intention'),el('p',{},L.core),el('h3',{style:'margin-top:10px'},'Your outcome'),el('p',{},L.outcome)),el('div',{class:'list'},el('h3',{},'Typical activities'),el('p',{},L.typical),el('h3',{style:'margin-top:10px'},'Maturity stage'),el('p',{},L.stage))));
 m.append(pen(D.pen.home));
 m.append(el('div',{class:'path'},...D.loop.map(([a,b,c],i)=>el('div',{class:'step'},el('i',{},(i+1)+' · '+a),el('b',{},b),el('span',{},c)))));
 m.append(el('h2',{},'Lab rule book'),el('div',{class:'rules'},D.rules.map(([t,d],i)=>el('div',{class:'rule'},el('i',{},String(i+1)),el('b',{},t),d))));
 m.append(el('h2',{},'Do\\'s and don\\'ts'),el('div',{class:'sc'},el('table',{class:'dd'},el('thead',{},el('tr',{},el('th',{},'✅ Do'),el('th',{},'❌ Don\\'t'))),el('tbody',{},D.dos.map(([a,b])=>el('tr',{},el('td',{},a),el('td',{},b)))))));
 focusCards()}
function vLab(){const l=LB[st.lab],m=$('#main');
 m.append(...hero(l.kind==='Sector'?l.n+' · GICS '+l.gics+' · '+l.code:'Domain lab · '+l.day,l.name+' · '+D.lab.name,l.question,[[3,'challenges'],[1,'artifact to make'],[D.acts.length,'activities to run']]));
 m.append(pen(l.kind==='Sector'?D.pen.sectors:D.pen.domains));
 m.append(el('div',{class:'list'},el('h3',{},'Challenges in this lab'),el('ul',{},l.challenges.map(t=>el('li',{},t)))));
 m.append(el('div',{class:'two',style:'margin-top:12px'},el('div',{class:'list'},el('h3',{},'SAP lens'),el('p',{},l.sap)),el('div',{class:'list'},el('h3',{},'Product-agnostic lens'),el('p',{},l.agnostic))));
 m.append(el('p',{class:'q32',style:'margin-top:12px'},'You make: '+l.artifact));
 m.append(el('h2',{},'Lab activities for '+l.name),deck(l))}
function pcard(p){return el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag P'},p.id),el('span',{class:'tag'},p.origin)),el('b',{},p.title),el('div',{class:'m'},el('b',{style:'display:inline;font-size:12px'},'When: '),p.when),el('div',{class:'m'},p.how),el('div',{class:'m'},el('b',{style:'display:inline;font-size:12px'},'You leave with: '),p.output))}
function vPlays(){const m=$('#main'),P=D.plays.filter(hit);m.append(...hero('Signature plays','Eight techniques that belong to this lab','The methods you practise here and in no other SuperLab. Each one names where it comes from.',[[D.plays.length,'plays']]));m.append(P.length?el('div',{class:'cols'},P.map(pcard)):el('div',{class:'empty'},'No plays match.'))}
const SH={l:null,i:0,len:60,left:60,run:false,iv:null,music:true,ac:null,mus:null,ov:null};
const NA=D.acts.length;
function dbtn(t,f,dis,cls,lab){const b=el('button',{class:'dbtn'+(cls?' '+cls:''),type:'button'},t);if(lab)b.setAttribute('aria-label',lab);if(dis)b.disabled=true;b.onclick=f;return b}
function slide(l,i,big){const a=D.acts[i];return el('div',{class:'slide'+(big?' big':'')},el('div',{class:'k'},el('span',{class:'tag P'},(l?l.code+'-':'')+a.id),el('span',{class:'tag'},a.step),el('span',{class:'tag'},a.format),el('span',{class:'tag'},a.time)),el('h3',{},a.title),el('p',{},a.what),l?el('p',{},el('b',{},'In '+l.name+': '),l.question):null,el('p',{},el('b',{},'Output: '),a.output),el('p',{},el('b',{},'Think: '),a.prompt))}
function deck(l){const box=el('div',{class:'deck',tabindex:'0','aria-label':'Lab activities, one at a time. Use the arrow keys to move.'});let i=0;
 const draw=()=>{box.replaceChildren(el('div',{class:'dhd'},el('span',{},'Activity '+(i+1)+' of '+NA),el('div',{class:'dots'},D.acts.map((a,j)=>{const b=el('button',{class:'dot'+(j===i?' on':''),type:'button','aria-label':'Activity '+(j+1)+': '+a.title});b.onclick=()=>{i=j;draw()};return b}))),slide(l,i,false),
  el('div',{class:'dctl'},dbtn('◀ Previous',()=>{i--;draw()},i===0),dbtn('Next ▶',()=>{i++;draw()},i===NA-1),dbtn('Showcase with timer',()=>openShow(l,i),false,'pri')))};
 box.addEventListener('keydown',e=>{if(e.target!==box)return;if(e.key==='ArrowRight'&&i<NA-1){i++;draw();e.preventDefault()}else if(e.key==='ArrowLeft'&&i>0){i--;draw();e.preventDefault()}});draw();return box}
function fmt(n){return Math.floor(n/60)+':'+String(n%60).padStart(2,'0')}
function musicStart(){try{const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;const ac=SH.ac||(SH.ac=new AC());if(ac.resume)ac.resume();musicStop(true);
 const out=ac.createGain();out.gain.setValueAtTime(0,ac.currentTime);out.gain.linearRampToValueAtTime(0.9,ac.currentTime+2);const lp=ac.createBiquadFilter();lp.type='lowpass';lp.frequency.value=1600;lp.connect(out);out.connect(ac.destination);
 const CH=[[130.81,196,246.94,329.63],[110,164.81,261.63,329.63],[87.31,174.61,220,329.63],[98,146.83,246.94,293.66]],PN=[523.25,587.33,659.25,783.99,880,1046.5];let k=0;
 const pad=()=>{const t=ac.currentTime;CH[k++%4].forEach(f=>{const o=ac.createOscillator(),g=ac.createGain();o.type='sine';o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(0.045,t+1.4);g.gain.linearRampToValueAtTime(0,t+4.8);o.connect(g);g.connect(lp);o.start(t);o.stop(t+4.9)})};
 const bell=()=>{if(Math.random()<0.5){const t=ac.currentTime,o=ac.createOscillator(),g=ac.createGain();o.type='triangle';o.frequency.value=PN[Math.floor(Math.random()*PN.length)];g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(0.03,t+0.03);g.gain.exponentialRampToValueAtTime(0.0001,t+2);o.connect(g);g.connect(lp);o.start(t);o.stop(t+2.1)}};
 pad();SH.mus={out,iv:[setInterval(pad,4000),setInterval(bell,1000)]}}catch(e){}}
function musicStop(now){const m=SH.mus;if(!m)return;m.iv.forEach(clearInterval);try{const t=SH.ac.currentTime;m.out.gain.cancelScheduledValues(t);m.out.gain.setValueAtTime(m.out.gain.value,t);m.out.gain.linearRampToValueAtTime(0,t+(now?0.2:1.5))}catch(e){}SH.mus=null}
function chime(){try{const ac=SH.ac;if(!ac)return;[880,1318.51].forEach((f,j)=>{const t=ac.currentTime+j*0.4,o=ac.createOscillator(),g=ac.createGain();o.type='sine';o.frequency.value=f;g.gain.setValueAtTime(0.12,t);g.gain.exponentialRampToValueAtTime(0.0001,t+2.2);o.connect(g);g.connect(ac.destination);o.start(t);o.stop(t+2.3)})}catch(e){}}
function tStop(){clearInterval(SH.iv);SH.iv=null;SH.run=false;musicStop()}
function tReset(){tStop();SH.left=SH.len}
function tToggle(){if(SH.run){tStop();drawShow();return}if(SH.left<=0)SH.left=SH.len;SH.run=true;if(SH.music)musicStart();SH.iv=setInterval(()=>{SH.left--;if(SH.left<=0){SH.left=0;tStop();chime()}drawShow()},1000);drawShow()}
function openShow(l,i){SH.l=l;SH.i=i;tReset();const ov=el('div',{class:'show',role:'dialog','aria-modal':'true','aria-label':'Activity showcase'});SH.ov=ov;document.body.append(ov);
 ov.addEventListener('keydown',showKeys);ov.tabIndex=-1;drawShow();ov.focus();try{if(ov.requestFullscreen)ov.requestFullscreen().catch(()=>{})}catch(e){}}
function closeShow(){tStop();if(SH.ov){SH.ov.remove();SH.ov=null}try{if(document.fullscreenElement&&document.exitFullscreen)document.exitFullscreen()}catch(e){}}
function moveShow(d){const n=SH.i+d;if(n<0||n>=NA)return;SH.i=n;tReset();drawShow()}
function showKeys(e){if(e.key==='Escape'){closeShow();e.preventDefault()}else if(e.key==='ArrowRight'){moveShow(1);e.preventDefault()}else if(e.key==='ArrowLeft'){moveShow(-1);e.preventDefault()}else if(e.key===' '&&!/BUTTON|SELECT/.test(e.target.tagName)){tToggle();e.preventDefault()}else if(e.key==='m'||e.key==='M'){SH.music=!SH.music;if(!SH.music)musicStop();else if(SH.run)musicStart();drawShow()}}
function drawShow(){const ov=SH.ov;if(!ov)return;const l=SH.l,done=SH.left<=0;
 const ring=el('div',{class:'ring',style:'--p:'+Math.round(SH.left/SH.len*100),role:'timer','aria-live':'off'},el('b',{},fmt(SH.left)));
 const sel=el('select',{class:'dsel','aria-label':'Thinking time'},...[[60,'1 min'],[120,'2 min'],[180,'3 min'],[300,'5 min']].map(([v,t])=>{const o=el('option',{value:String(v)},t+' thinking time');if(v===SH.len)o.selected=true;return o}));sel.onchange=e=>{SH.len=+e.target.value;tReset();drawShow()};if(SH.run)sel.disabled=true;
 const msg=done?'Time’s up. Finish your notes, then move to the next activity.':SH.run?'Think quietly and make notes. The music stops when time is up.':'Read the activity, then start the timer to think and make notes.';
 ov.replaceChildren(el('div',{class:'shin'},el('div',{class:'stop'},el('span',{},(l?l.name+' · ':'')+D.lab.name+' · Activity '+(SH.i+1)+' of '+NA),dbtn('✕ Close',closeShow,false,'','Close showcase')),slide(l,SH.i,true),
  el('div',{class:'trow'},ring,el('div',{class:'tmsg'},msg,el('small',{},'Keys: Space starts or pauses, M turns music on or off, arrows move, Esc closes.')),el('div',{class:'dctl',style:'margin-top:0'},dbtn(SH.run?'❚❚ Pause':(done?'↻ Start again':'▶ Start timer'),tToggle,false,'pri'),dbtn('Reset',()=>{tReset();drawShow()}),dbtn('Music: '+(SH.music?'on':'off'),()=>{SH.music=!SH.music;if(!SH.music)musicStop();else if(SH.run)musicStart();drawShow()}),sel)),
  el('div',{class:'dctl'},dbtn('◀ Previous',()=>moveShow(-1),SH.i===0),dbtn('Next ▶',()=>moveShow(1),SH.i===NA-1))));
 if(!ov.contains(document.activeElement))ov.focus()}
function vActs(){const m=$('#main');m.append(...hero('Lab activities','Ten activities, one at a time','Two activities for each step of the lab loop. Open Showcase for a full-screen slide with a 1 to 5 minute thinking timer and soft music for note-taking. Pick a sector or domain lab to see each activity in its setting.',[[D.acts.length,'activities'],[5,'loop steps'],[18,'labs to run them in']]));
 m.append(deck(null));const A=D.acts.filter(hit);m.append(el('h2',{},'All activities at a glance'),el('div',{class:'sc'},el('table',{},el('thead',{},el('tr',{},...['Step','Activity','Format','Time','Output'].map(h=>el('th',{},h)))),el('tbody',{},A.map(a=>el('tr',{},el('td',{},a.step),el('td',{},el('b',{},a.title),el('div',{style:'font-size:12px;color:var(--muted)'},a.what)),el('td',{},a.format),el('td',{style:'white-space:nowrap'},a.time),el('td',{},a.output)))))))}
const RK='sla-'+D.lab.slug+'-selfcheck';
function getR(){try{return JSON.parse(localStorage.getItem(RK)||'{}')}catch(e){return {}}}
function vCheck(){const m=$('#main'),R=getR();const tot=()=>D.rubric.reduce((s,r)=>s+(getR()[r.key]||0),0);
 m.append(...hero('Self-check','Rate your own artifact','Five lenses for the work you make in this lab. Pick 1 to 5 on each. Your scores stay in this browser only.',[[D.rubric.length,'lenses'],[D.rubric.length*5,'points']]));
 const sc=el('div',{class:'list',style:'margin-bottom:12px'},el('span',{},'Your total: '),el('span',{class:'score',id:'tot'},tot()+' / '+D.rubric.length*5));m.append(sc);
 D.rubric.forEach(r=>{const row=el('div',{class:'rate',role:'group','aria-label':'Score for '+r.name});const paint=()=>{row.replaceChildren(el('span',{style:'font-size:12.5px;color:var(--muted);margin-right:6px'},'Your score'),...[1,2,3,4,5].map(n=>{const b=el('button',{type:'button','aria-pressed':String((getR()[r.key]||0)===n)},String(n));b.onclick=()=>{const x=getR();x[r.key]=n;try{localStorage.setItem(RK,JSON.stringify(x))}catch(e){}paint();$('#tot').textContent=tot()+' / '+D.rubric.length*5};return b}))};paint();
  m.append(el('div',{class:'lens'},el('h3',{},r.name),el('p',{},r.what),el('div',{class:'lvls'},el('div',{},el('b',{},'1'),r.l1),el('div',{},el('b',{},'3'),r.l3),el('div',{},el('b',{},'5'),r.l5)),row))});
 m.append(el('div',{class:'dctl'},dbtn('Clear my scores',()=>{try{localStorage.removeItem(RK)}catch(e){}render()})))}
function vShelf(){const m=$('#main'),S=D.shelf.filter(hit);m.append(...hero('Reference shelf','Sources we opened and read','Standards, official product resources, frameworks and research for this lab only. Each one was read in '+D.checked+'; the card says what the page confirmed.',[[D.shelf.length,'sources'],[D.shelf.filter(s=>s.status==='verified').length,'verified on source']]));
 m.append(S.length?el('div',{class:'cols'},S.map(s=>el('a',{class:'card',href:s.url,target:'_blank',rel:'noopener'},el('div',{class:'k'},el('span',{class:'tag '+(s.status==='verified'?'ok':'pend')},D.evid[s.status]),el('span',{class:'tag'},s.kind)),el('b',{},s.title),el('div',{class:'m'},s.publisher),el('div',{class:'m'},s.why),el('div',{class:'m',style:'font-style:italic'},'Checked: '+s.checked)))):el('div',{class:'empty'},'No sources match.'))}
function vAssets(){const m=$('#main');m.append(...hero('Already in this lab','Built before, linked here','Work that already exists in the SuperLabs repository for this lab. This explorer links to it rather than repeating it.',[[D.assets.length,'assets'],[D.not_here.length,'topics kept in other labs']]));
 m.append(el('div',{class:'cols'},D.assets.map(a=>el('a',{class:'card',href:a.url,target:'_blank',rel:'noopener'},el('b',{},a.title),el('div',{class:'m'},a.what)))));
 m.append(el('h2',{},'Not in this explorer'),el('div',{class:'sc'},el('table',{},el('thead',{},el('tr',{},el('th',{},'Topic'),el('th',{},'Where it lives'))),el('tbody',{},D.not_here.map(([t,w])=>el('tr',{},el('td',{},t),el('td',{},w)))))))}
function vGloss(){const m=$('#main'),G=D.glossary.filter(hit);m.append(...hero('Glossary','The words of this lab','Plain definitions, in our own words.',[[D.glossary.length,'terms']]));m.append(el('div',{class:'gl'},G.map(([t,d])=>el('div',{},el('b',{},t),d))))}
function vPen(){const m=$('#main');m.append(...hero('From the founder\\'s pen','Why this lab matters','Three short notes from Dr. Niladri Bihari Nayak.',[[3,'notes']]));m.append(el('h2',{},'The lab'),pen(D.pen.home),el('h2',{},'Sector labs'),pen(D.pen.sectors),el('h2',{},'Domain labs'),pen(D.pen.domains))}
function vMethod(){const m=$('#main');m.append(...hero('How we built this','One lab, its own territory','Where the content comes from, and how we kept it from repeating any other SuperLab.',[[D.shelf.length,'sources read'],[19,'other labs checked']]));
 m.append(el('div',{class:'list'},el('ul',{},[
  'The rule book, do\\'s and don\\'ts, core intention, outcome, stage and typical activities come from this lab\\'s page in the Multi Intent Learning (MIL) Lab in Notion.',
  'Sector questions start from the industry lens of this lab\\'s book in the SuccessLabs 20-book plan, and go further in our own words.',
  'Every source on the shelf was found by search and then opened and read in '+D.checked+'. Verified means the page confirmed what the card says. Partly verified means one detail rests on something we could not read.',
  'No-overlap check: each lab owns a territory in the SuperLabs register. Plays, activities, artifacts, challenges, glossary terms, self-check lenses, founder\\'s-pen sentences and source links were compared across all 20 Super20 labs (including Experts Connect, Industry Intelligence and Research & Innovation) and the SAP Learn → Prove explorer. Exact repeats: none.',
  'SAP and other product names are lenses with examples, not endorsements or claims of partnership.',
  'Founder\\'s-pen notes are drafts until Dr. Niladri Bihari Nayak approves the wording.'].map(t=>el('li',{},t)))),
  el('p',{style:'margin-top:12px'},el('a',{class:'sl',href:D.lab.notion,target:'_blank',rel:'noopener'},'Lab page in Notion ↗'),' ',el('a',{class:'sl',href:'https://github.com/nbnayak88/SuperLabs/tree/main/'+D.lab.folder,target:'_blank',rel:'noopener'},'Lab folder on GitHub ↗')))}
function vSearch(){const m=$('#main'),Q=q();m.append(...hero('Search','Results for “'+$('#q').value.trim()+'”','Across sector and domain labs, plays, activities, sources and the glossary.',[]));
 focusCards();const P=D.plays.filter(hit),A=D.acts.filter(hit),S=D.shelf.filter(hit),G=D.glossary.filter(hit);
 if(P.length)m.append(el('h2',{},'Plays'),el('div',{class:'cols'},P.map(pcard)));
 if(A.length)m.append(el('h2',{},'Activities'),el('div',{class:'cols'},A.map(a=>el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag P'},a.id),el('span',{class:'tag'},a.step)),el('b',{},a.title),el('div',{class:'m'},a.what)))));
 if(S.length)m.append(el('h2',{},'Sources'),el('div',{class:'cols'},S.map(s=>el('a',{class:'card',href:s.url,target:'_blank',rel:'noopener'},el('b',{},s.title),el('div',{class:'m'},s.why)))));
 if(G.length)m.append(el('h2',{},'Glossary'),el('div',{class:'gl'},G.map(([t,d])=>el('div',{},el('b',{},t),d))));
 if(!P.length&&!A.length&&!S.length&&!G.length&&!D.focus.some(hit))m.append(el('div',{class:'empty'},'Nothing matches. Try another word.'))}
function render(){const m=$('#main');m.replaceChildren();m.style.animation='none';void m.offsetWidth;m.style.animation='';chrome();
 const v=st.view;if(q()&&v==='search')vSearch();else if(v==='lab'&&st.lab)vLab();else if(v==='plays')vPlays();else if(v==='activities')vActs();else if(v==='check')vCheck();else if(v==='shelf')vShelf();else if(v==='assets')vAssets();else if(v==='glossary')vGloss();else if(v==='pen')vPen();else if(v==='method')vMethod();else{st.view='home';vHome()}}
$('#home').onclick=()=>{st.kind='ALL';$('#q').value='';go('home',null)};
$('#q').addEventListener('input',()=>{st.view=q()?'search':'home';render()});
$('#theme').onclick=()=>{document.body.classList.toggle('light')};
function fromHash(first){const h=location.hash.slice(1).toLowerCase();const c=Object.keys(LB).find(k=>k.toLowerCase()===h);if(c){st.lab=c;st.view='lab'}else if(VIEWS.some(v=>v[0]===h))st.view=h;else if(!first)return;render();if(!first)window.scrollTo(0,0)}
fromHash(true);
window.addEventListener('hashchange',()=>fromHash(false));
/* Page colours: BootCamp lime green by default, or any ColorsLab-108 studio gradient (nbnayak88/ColorsLab-108, data/palettes.json). */
__CL__
__PAL__</script>__SAI__
</body></html>
"""

# ---------- sheets template (same as sap-explorer/sheets.html) ----------
SHEET_SRC = (REPO / "sap-explorer" / "tools" / "build-sheet-view.py").read_text(encoding="utf-8")
SHEET_TPL = re.search(r'HTML = r"""(.*?)"""', SHEET_SRC, re.S).group(1)
CLARR = re.search(r"const CL=(\[\[.*?\]\]);", REF, re.S).group(1)


def tables(d):
    J = lambda xs: "; ".join(xs)
    return {
     "Sector and domain labs": (["Code", "Kind", "No.", "Lab", "Question", "Challenges", "SAP lens", "Product-agnostic lens", "Artifact"],
        [[f["code"], f["kind"], f["n"], f["name"], f["question"], J(f["challenges"]), f["sap"], f["agnostic"], f["artifact"]] for f in d["focus"]]),
     "Signature plays": (["ID", "Play", "When", "How", "Output", "Origin"], [[p["id"], p["title"], p["when"], p["how"], p["output"], p["origin"]] for p in d["plays"]]),
     "Lab activities": (["ID", "Step", "Activity", "Format", "Time", "What you do", "Output", "Thinking prompt"],
        [[a["id"], a["step"], a["title"], a["format"], a["time"], a["what"], a["output"], a["prompt"]] for a in d["activities"]]),
     "Self-check": (["Lens", "What it checks", "Score 1", "Score 3", "Score 5"], [[r["name"], r["what"], r["l1"], r["l3"], r["l5"]] for r in d["rubric"]]),
     "Rule book": (["No.", "Rule", "What it means for you"], [[i + 1, a, b] for i, (a, b) in enumerate(d["rules"])]),
     "Do's and don'ts": (["Do", "Don't"], [list(x) for x in d["dos"]]),
     "Reference shelf": (["Source", "Publisher", "Kind", "Why open it", "What we checked", "Evidence status", "Source link"],
        [[s["title"], s["publisher"], s["kind"], s["why"], s["checked"], EVID[s["status"]], s["url"]] for s in d["shelf"]]),
     "Already in this lab": (["Asset", "What it is", "Asset link"], [[a["title"], a["what"], a["url"]] for a in [LIME12] + d["assets"]]),
     "Not in this explorer": (["Topic", "Where it lives"], [list(x) for x in d["not_here"]]),
     "Glossary": (["Term", "Definition"], [list(x) for x in d["glossary"]]),
     "Founder's pen": (["Where", "Note (draft for review)" if PEN_DRAFT else "Note"],
        [["Overview", d["pen"]["home"]], ["Sector labs", d["pen"]["sectors"]], ["Domain labs", d["pen"]["domains"]]]),
    }


def build(d):
    out = HERE / d["slug"]
    data = out / "data"
    data.mkdir(parents=True, exist_ok=True)
    T = tables(d)
    about = [
     ("Lab", f"{d['name']} ({d['acr']}) · SuperLabs {d['n']} · Intent: {d['intent']} · {d['stage']}"),
     ("Core intention", d["core"]), ("Outcome", d["outcome"]), ("Typical activities", d["typical"]),
     ("What this is", "The lab explorer: rule book, eight signature plays, ten activities, 11 sector and 7 domain labs, a self-check and a reference shelf."),
     ("Built", date.today().strftime("%d %b %Y")),
     ("Sources", f"{len(d['shelf'])} sources, each opened and read in {CHECKED}. {sum(s['status']=='verified' for s in d['shelf'])} verified on the source page."),
     ("No overlap", "Checked against the other 19 Super20 lab explorers and the SAP Learn → Prove explorer."),
     ("Platforms", "SAP and other product names are lenses with examples, not endorsements or claims of partnership."),
     ("SuccessLabs Academy", "Architecting Experiences for a Better World · Learn · Architect · Transform · Lead"),
    ]
    for name, (head, rows) in T.items():
        fn = data / (re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") + ".csv")
        with fn.open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(head); w.writerows(rows)
    payload = {"lab": {k: d[k] for k in ("n", "intent", "name", "acr", "slug", "folder", "notion", "stage", "core", "outcome", "typical", "promise", "lead")},
               "loop": d["loop"], "rules": d["rules"], "dos": d["dos"], "pen": d["pen"], "plays": d["plays"], "focus": d["focus"],
               "acts": d["activities"], "rubric": d["rubric"], "shelf": d["shelf"], "assets": [LIME12] + d["assets"], "not_here": d["not_here"],
               "glossary": d["glossary"], "draft": PEN_DRAFT, "evid": EVID, "checked": CHECKED}
    (data / f"{d['slug']}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")

    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
    wb = Workbook(); ws = wb.active; ws.title = "About"
    for k, v in about:
        ws.append([k, v])
    ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 110
    for c in ws["A"]:
        c.font = Font(bold=True, color="2E5A12")
    for name, (head, rows) in T.items():
        w = wb.create_sheet(name[:31]); w.append(head); [w.append(r) for r in rows]
        for c in w[1]:
            c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="2E5A12")
        w.freeze_panes = "A2"; w.auto_filter.ref = w.dimensions
        for i, h in enumerate(head, 1):
            width = max([len(str(h))] + [min(len(str(r[i - 1])), 70) for r in rows]) + 2
            w.column_dimensions[get_column_letter(i)].width = min(max(width, 10), 60)
        for row in w.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
    wb.save(data / f"{d['slug']}.xlsx")

    desc = f"{d['name']} explorer: {d['core']}. Rule book, signature plays, activities with a thinking timer, 11 sector and 7 domain labs, self-check and checked sources."
    short = re.sub(r"\s*Lab$", "", d["name"]) if len(d["name"]) < 30 else d["acr"]
    data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (HTML.replace("__CSS__", CSS).replace("__EXTRA__", EXTRA_CSS).replace("__LOGO__", LOGO)
            .replace("__TITLE__", d["name"].replace("&", "&amp;")).replace("__DESC__", desc.replace("&", "&amp;").replace('"', "&quot;"))
            .replace("__SEARCH__", f"A learning explorer for the {d['name']}: {d['core'].rstrip('.')}. Browse its rule book, eight signature techniques, ten activities shown one at a time with a thinking timer and music, 11 sector and 7 domain labs, a self-check rubric and checked reference sources. Laid out like a dashboard with side navigation, cards and slides.".replace("&", "&amp;").replace('"', "&quot;"))
            .replace("__SHORT__", short.replace("&", "&amp;")).replace("__SLUG__", d["slug"])
            .replace("__TAG__", f"SuperLabs {d['n']} · {d['intent']} · {d['acr']}").replace("__SAI__", SAI)
            .replace("__CL__", CLJS).replace("__PAL__", PALJS).replace("__DATA__", data_json))
    (out / "index.html").write_text(page, encoding="utf-8")

    tpl = SHEET_TPL
    nm = d["name"].replace("&", "&amp;")
    swaps = [
     ("<title>Learn → Prove Explorer · Online sheets · SuccessLabs Academy</title>", f"<title>{nm} Explorer · Online sheets · SuccessLabs Academy</title>"),
     ("Online view of the SAP Learn → Prove Explorer workbook: streams, SAP courses, learning journeys and certifications.", f"Online view of the {nm} Explorer workbook: labs, plays, activities, self-check, rule book and sources."),
     ("<b>Learn → Prove</b>", f"<b>{short.replace('&', '&amp;')}</b>"),
     ('href="data/sap-learn-prove-explorer.xlsx" download="sap-learn-prove-explorer.xlsx"', f'href="data/{d["slug"]}.xlsx" download="{d["slug"]}.xlsx"'),
     ("The same five sheets as the Excel file.", "The same sheets as the Excel file."),
     ("Data from the SAP Learning catalog. Confirm the current exam version with SAP before booking an exam.", f"Sources were read in {CHECKED}. Check the source before you rely on a detail."),
     ("'SAP Learn → Prove Explorer'", f"'{d['name']} Explorer'"),
     ("text:'Open on SAP Learning ↗'", "text:'Open ↗'"),
     ("if(h==='Review status'&&v)return $('td',{},$('span',{class:'tag '+(v==='Page checked'?'t-ok':'t-pend'),text:v}));",
      "if(h==='Evidence status'&&v)return $('td',{},$('span',{class:'tag '+(v==='Verified on source'?'t-ok':'t-pend'),text:v}));"),
     ("show(start?start.name:'Streams',false)", "show(start?start.name:'Sector and domain labs',false)"),
    ]
    for a, b in swaps:
        if a not in tpl:
            raise SystemExit("sheet template changed, missing: " + a[:60])
        tpl = tpl.replace(a, b)
    sheets = [{"name": "About", "about": [list(x) for x in about]}]
    for name, (head, rows) in T.items():
        sheets.append({"name": name, "head": head, "rows": [["" if v is None else str(v) for v in r] for r in rows],
                       "links": [i for i, h in enumerate(head) if "link" in h.lower()]})
    sp = json.dumps(sheets, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    sheet_html = tpl.replace("__LOGO__", LOGO).replace("__CL__", CLARR).replace("__DATA__", sp)
    if "success-ai.js" not in sheet_html:
        sheet_html = sheet_html.replace("</body>", SAI + "\n</body>")
    (out / "sheets.html").write_text(sheet_html, encoding="utf-8")
    return len(page)


HUB = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Super20 Lab Explorers · SuccessLabs Academy</title>
<meta name="claude:search" content="A hub of learning lab explorers, one per lab, each with its own rule book, techniques, activities, sector and domain labs and checked sources. Laid out as a grid of large gradient cards that open each lab's explorer.">
<meta name="description" content="Explorers for the SuccessLabs SuperLabs: each lab with its own rule book, signature plays, activities, 11 sector and 7 domain labs, self-check and checked sources, with no overlap between labs.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;600;700&display=swap" rel="stylesheet">
<style>__CSS____EXTRA__.shell{grid-template-columns:minmax(0,1fr)}#left,#right{display:none}main{max-width:1240px;margin:0 auto;width:100%}</style></head><body><a class="skip" href="#main">Skip to content</a>
<div class="bg"><div class="shard s1"></div><div class="shard s2"></div><div class="gridl"></div></div>
<header><a class="brand" href="./" aria-label="SuperLabs explorers home" style="text-decoration:none;color:inherit"><img src="__LOGO__" alt="SuccessLabs Academy" width="48" height="48"><div><b>Super20</b><small>SuperLabs · 20 lab explorers</small></div></a>
<nav id="pills" aria-label="Maturity stage"></nav><input class="hin" id="q" type="search" placeholder="Search labs…" aria-label="Search labs"><a class="hbtn" href="links.html" title="Every link for all 20 labs in one table" aria-label="All lab links"><i aria-hidden="true">⛓</i><b>All links</b></a><button class="hbtn" id="pal" aria-label="Choose page colours" aria-expanded="false" aria-controls="palp"><i></i><b>Colours</b></button><button class="hbtn" id="theme" aria-label="Toggle light or dark">◐</button></header>
<div class="palp" id="palp" role="dialog" aria-label="Page colours" hidden></div>
<div class="shell"><aside id="left"></aside><main id="main"></main><aside id="right"></aside></div>
<script id="d" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('d').textContent);
const $=s=>document.querySelector(s);
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,y]of Object.entries(a))x==='class'?e.className=y:e.setAttribute(x,y);k.flat().forEach(n=>{if(n!=null&&n!==false)e.append(n)});return e};
const mixK=n=>`color-mix(in srgb,var(--p1) ${n}%,#0B0B0B)`;
let stage='ALL';
function render(){const p=$('#pills');p.replaceChildren();['ALL','Beginner','Intermediate','Advanced'].forEach(s=>{const b=el('button',{class:'pill'+(stage===s?' on':'')},s==='ALL'?'All stages':s);b.onclick=()=>{stage=s;render()};p.append(b)});
 const m=$('#main'),Q=$('#q').value.trim().toLowerCase();m.replaceChildren();
 m.append(el('span',{class:'badge'},'SuccessLabs Academy · Super20'),el('h1',{},'Twenty labs. One territory each.'),el('p',{class:'lead'},'Every one of the 20 SuperLabs has its own explorer, built around the 11 GICS sectors, with activities to run and sources we opened and read. Labs 01 to 17 also carry their rule book, eight signature plays, ten activities with a thinking timer, 7 domain labs and a self-check. No activity, artifact or source repeats from one lab to another.'),
  el('div',{class:'tiles'},[[D.labs.length,'lab explorers'],[11,'GICS sectors'],[7,'enterprise domains'],[3,'maturity stages']].map(([n,l])=>el('div',{class:'tile'},el('b',{},String(n)),el('span',{},l)))));
 const L=D.labs.filter(l=>(stage==='ALL'||l.stage===stage)&&(!Q||JSON.stringify(l).toLowerCase().includes(Q)));
 m.append(el('h2',{},'Lab explorers'));const g=el('div',{class:'dgrid'});L.forEach((l,i)=>g.append(el('a',{class:'dcard',href:l.url,style:`text-decoration:none;--c1:${mixK(i*5%40)};--c2:${mixK(40+i*3%40)}`},el('small',{},'SuperLabs '+l.n+' · '+l.intent+' · '+l.stage),el('h3',{},l.name+' ('+l.acr+')'),el('p',{style:'font-weight:700'},l.promise),el('p',{},l.core))));m.append(L.length?g:el('div',{class:'empty'},'No labs match.'));
 m.append(el('h2',{},'Also in LIME12'),el('div',{class:'list'},el('p',{},'Every lab also lives inside your LIME12 dashboards, in each of the 12 architecture streams and 7 enterprise domains. ',el('a',{href:'../lime12/'},'Open LIME12 ↗')),el('p',{},'Every link for all 20 labs (lab site, explorer, LIME12 page and GitHub folder) is in one table. ',el('a',{href:'links.html'},'All lab links ↗'))));
 m.append(el('h2',{},'How we kept the labs apart'),el('div',{class:'list'},el('p',{},'Each lab owns a territory in the SuperLabs register. Before publishing, a check compared plays, activities, artifacts, challenges, glossary terms, self-check lenses, founder\\'s-pen sentences and source links across all 20 labs. Where two labs touch the same idea, one lab owns it and the other points to it under “Not in this explorer”.')))}
$('#q').addEventListener('input',render);$('#theme').onclick=()=>document.body.classList.toggle('light');render();
__CL__
__PAL__</script>__SAI__
</body></html>
"""


if __name__ == "__main__":
    sizes = {d["acr"]: build(d) for d in LABS}
    hub = {"labs": [{"n": d["n"], "intent": d["intent"], "name": d["name"], "acr": d["acr"], "slug": d["slug"], "stage": d["stage"],
                     "promise": d["promise"], "core": d["core"], "shelf": len(d["shelf"]), "url": d["slug"] + "/"} for d in LABS] + OTHERS}
    hub["labs"].sort(key=lambda l: l["n"])
    hj = json.dumps(hub, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    (HERE / "index.html").write_text(HUB.replace("__CSS__", CSS).replace("__EXTRA__", EXTRA_CSS).replace("__LOGO__", LOGO).replace("__SAI__", SAI)
                                     .replace("__CL__", CLJS).replace("__PAL__", PALJS).replace("__DATA__", hj), encoding="utf-8")
    for k, v in sizes.items():
        print(f"{k}: index {v // 1024} KB")
    print(f"{len(LABS)} lab explorers and the hub written to {HERE}")
