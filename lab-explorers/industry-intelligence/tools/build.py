"""Build the Industry Intelligence Lab explorer (SuperLabs 19 · Scan · GIL).

Reads tools/sectors.py and data/research/*.jsonl (2027 events, checked on each
organiser's own site) and writes:
  index.html, sheets.html, data/*.csv, data/industry-intelligence.json,
  data/industry-intelligence-2027.xlsx, data/events-2027.ics, data/README.md

Run:  python3 industry-intelligence/tools/build.py
Styles, logo and ColorsLab-108 gradients are reused from sap-explorer/index.html.
"""
import csv, json, re, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]  # learning-township (this explorer sits in lab-explorers/ with the other Super20 labs)
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sectors import SECTORS, CROSS, CROSS_THEMES, ACTIVITY_TYPES  # noqa: E402

DATA = ROOT / "data"
REF = (REPO / "sap-explorer" / "index.html").read_text(encoding="utf-8")
CSS = re.search(r"<style>(.*?)</style>", REF, re.S).group(1)
LOGO = re.search(r'<img src="(data:image/png;base64,[^"]+)"', REF).group(1)
CLJS = re.search(r"(const CL=\[\[.*?\]\];)", REF, re.S).group(1)
PALJS = REF[REF.index("(function(){const B=document.body,btn=document.getElementById('pal')"):REF.index("</script><script src=\"https://nbnayak88")]

REGION = {"United States": "Americas", "USA": "Americas", "Canada": "Americas",
          "Germany": "Europe", "France": "Europe", "Netherlands": "Europe", "Spain": "Europe", "Portugal": "Europe", "Switzerland": "Europe",
          "UAE": "Middle East & Africa", "United Arab Emirates": "Middle East & Africa", "Saudi Arabia": "Middle East & Africa", "South Africa": "Middle East & Africa",
          "India": "India", "Singapore": "Asia-Pacific", "Taiwan": "Asia-Pacific", "China": "Asia-Pacific"}
COUNTRY = {"USA": "United States", "UAE": "United Arab Emirates"}
STATUS = {"confirmed": "Dates confirmed", "announced-no-dates": "Announced, dates pending", "expected": "Expected, not yet dated"}
BYNAME = {s["name"]: s for s in SECTORS}

# ---------- events ----------
raw = []
for f in sorted((DATA / "research").glob("*.jsonl")):
    raw += [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
events, seen = [], {}
for r in raw:
    sec = "XS" if r["sector"] == "Cross-sector" else BYNAME[r["sector"]]["code"]
    key = re.sub(r"[^a-z0-9]", "", r["name"].lower())
    if key in seen:
        seen[key]["sec"].append(sec)
        continue
    country = COUNTRY.get(r["country"], r["country"])
    e = dict(id="", name=r["name"], org=r["organizer"], city=r["city"], country=country, region=REGION[r["country"]],
             start=r.get("start") or "", end=r.get("end") or "", month=r["month"], fmt=r["format"], type=r["type"],
             url=r["url"], st=r["status"], checked=r["checked"], why=r["why"], ai=r["ai_erp"], sec=[sec])
    seen[key] = e
    events.append(e)
events.sort(key=lambda e: (e["start"] or e["month"] + "-99", e["name"]))
for i, e in enumerate(events, 1):
    e["id"] = f"EV{i:03d}"

def when(e):
    if e["start"]:
        s, t = date.fromisoformat(e["start"]), date.fromisoformat(e["end"] or e["start"])
        if s.month == t.month:
            return f"{s.day}–{t.day} {s:%b} 2027" if s != t else f"{s.day} {s:%b} 2027"
        return f"{s.day} {s:%b} – {t.day} {t:%b} 2027"
    return date.fromisoformat(e["month"] + "-01").strftime("%B 2027") + " (not yet dated)"
for e in events:
    e["when"] = when(e)

# ---------- sectors ----------
sectors = []
for s in SECTORS:
    sectors.append(dict(n=s["n"], gics=s["gics"], code=s["code"], name=s["name"], groups=s["groups"], desc=s["desc"],
                        chain=s["chain"], trends=s["trends"], kpis=s["kpis"], constraints=s["constraints"], fitgap=s["fitgap"],
                        q2032=s["q2032"], ai=[list(a) for a in s["ai"]], sap=s["sap"], erp=[list(x) for x in s["erp"]],
                        src=[list(x) for x in s["sources"]]))
acts = [list(a) for a in ACTIVITY_TYPES]
payload = dict(sectors=sectors, events=events, acts=acts, themes=[list(t) for t in CROSS_THEMES],
               cross=CROSS, status=STATUS, built=date.today().isoformat())

# ---------- flat tables (CSV, Excel, sheets) ----------
def act_rows():
    out = []
    for s in SECTORS:
        focus = {"SCAN": "Value chain: " + " → ".join(s["chain"]),
                 "CARD": s["fitgap"],
                 "AIUC": "; ".join(a[0] for a in s["ai"]),
                 "FITG": s["fitgap"],
                 "EVNT": "; ".join(e["name"] for e in events if s["code"] in e["sec"])[:300],
                 "SIGL": "; ".join(s["trends"]),
                 "POV": s["q2032"]}
        for code, title, fmt, dur, what, output in ACTIVITY_TYPES:
            out.append([f"{s['code']}-{code}", s["name"], title, fmt, dur, what, focus[code], output])
    return out

def secnames(e):
    return ", ".join(CROSS["name"] if c == "XS" else next(s["name"] for s in SECTORS if s["code"] == c) for c in e["sec"])

TABLES = {
 "Sectors": (["SL #", "GICS code", "Sector", "Industry groups", "What it covers", "Value chain", "Trends to watch 2027", "KPIs", "Constraints", "Fit-gap hot spot", "Futures 2032 question"],
   [[s["n"], s["gics"], s["name"], "; ".join(s["groups"]), s["desc"], " → ".join(s["chain"]), "; ".join(s["trends"]),
     "; ".join(s["kpis"]), "; ".join(s["constraints"]), s["fitgap"], s["q2032"]] for s in SECTORS]),
 "Events 2027": (["ID", "Event", "Sectors", "Dates", "Start", "End", "City", "Country", "Region", "Type", "Format", "Organiser", "Date status", "What we checked", "Why it matters", "AI and ERP angle", "Official site link"],
   [[e["id"], e["name"], secnames(e), e["when"], e["start"], e["end"], e["city"], e["country"], e["region"], e["type"], e["fmt"], e["org"],
     STATUS[e["st"]], e["checked"], e["why"], e["ai"], e["url"]] for e in events]),
 "Lab activities": (["ID", "Sector", "Activity", "Lab format", "Time", "What you do", "Sector focus", "Output"], act_rows()),
 "AI alignment": (["Sector", "AI use case", "Value area", "Maturity"],
   [[s["name"], a, b, c] for s in SECTORS for a, b, c in s["ai"]]),
 "ERP alignment": (["Sector", "Lens", "Platform family or capability", "Examples"],
   [[s["name"], "SAP lens", x, ""] for s in SECTORS for x in s["sap"]] +
   [[s["name"], "Other platforms", a, b] for s in SECTORS for a, b in s["erp"]]),
 "Thought leadership": (["Sector", "Source", "Publisher", "Cadence", "Futures 2032 question", "Publisher link"],
   [[s["name"], a, b, d, s["q2032"], c] for s in SECTORS for a, b, c, d in s["sources"]]),
 "Cross-sector themes": (["Theme", "What to watch", "Area"], [list(t) for t in CROSS_THEMES]),
}
ABOUT = [
 ("Lab", "Industry Intelligence Lab (GIL) · SuperLabs 19 · Intent: Scan"),
 ("What this is", "An explorer of the 11 GICS sectors: lab activities, 2027 events, thought leadership, and alignment with AI, SAP and other ERP platforms."),
 ("Built", date.today().strftime("%d %b %Y")),
 ("Events", f"{len(events)} events for 2027. {sum(e['st']=='confirmed' for e in events)} have dates confirmed on the organiser's own site; the rest are marked."),
 ("How dates were checked", "Each event's own website or organiser release was read in December 2026. Events change: check the official site before you book travel."),
 ("Sector profiles", "Starting hypotheses for learning and discussion, written in our own words. They are not facts about any company."),
 ("Platforms", "Platform names are families with examples, not endorsements. SAP is shown as one lens beside other ERP families."),
 ("Sources", "Thought leadership links go to the publisher's home page. Check the latest edition there."),
 ("SuccessLabs Academy", "Architecting Experiences for a Better World · Learn · Architect · Transform · Lead"),
]

DATA.mkdir(exist_ok=True)
for name, (head, rows) in TABLES.items():
    fn = DATA / (re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") + ".csv")
    with fn.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(head); w.writerows(rows)
(DATA / "industry-intelligence.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")

# Excel
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
wb = Workbook(); ws = wb.active; ws.title = "About"
for k, v in ABOUT:
    ws.append([k, v])
ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 110
for c in ws["A"]:
    c.font = Font(bold=True, color="2E5A12")
for name, (head, rows) in TABLES.items():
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
XLSX = DATA / "industry-intelligence-2027.xlsx"
wb.save(XLSX)

# ICS calendar (dated events only)
def esc(t):
    return t.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")
ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//SuccessLabs Academy//Industry Intelligence Lab 2027//EN", "CALSCALE:GREGORIAN",
       "X-WR-CALNAME:Industry Intelligence Lab · 2027 events"]
for e in events:
    if not e["start"]:
        continue
    end = date.fromisoformat(e["end"] or e["start"]) + timedelta(days=1)
    ics += ["BEGIN:VEVENT", f"UID:{e['id']}-2027@industry-intelligence.successlabsacademy", "DTSTAMP:20261223T000000Z",
            f"DTSTART;VALUE=DATE:{e['start'].replace('-', '')}", f"DTEND;VALUE=DATE:{end:%Y%m%d}",
            "SUMMARY:" + esc(e["name"]), "LOCATION:" + esc(f"{e['city']}, {e['country']}"),
            "DESCRIPTION:" + esc(f"{secnames(e)} · {e['why']} Check dates on the official site before booking."),
            "URL:" + e["url"], "END:VEVENT"]
ics.append("END:VCALENDAR")
(DATA / "events-2027.ics").write_text("\r\n".join(ics) + "\r\n", encoding="utf-8")

# ---------- index.html ----------
EXTRA_CSS = """
.cal{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.mon{background:var(--panel);border-radius:var(--r);padding:12px 14px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);color:var(--text)}
.mon h3{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--deep);margin-bottom:8px;display:flex;justify-content:space-between}
.ev{display:block;width:100%;text-align:left;border:0;background:var(--tint);border-left:4px solid var(--p1);border-radius:8px;padding:6px 8px;margin:5px 0;font-size:12.5px;color:var(--text);line-height:1.3}
.ev:hover{background:var(--tintb);text-decoration:none}.ev small{display:block;color:var(--muted);font-size:11px;margin-top:2px}
.ev.pend{border-left-style:dashed;background:#fff}
.tag.ok{background:var(--deep);color:#fff;border-color:var(--deep)}.tag.pend{background:#FFF6D9;color:#6b4a00;border-color:#e3c15a}
.tag.now{color:#1d5e20;border-color:#7cc27f;background:#E8F6E9}.tag.scaling{color:#6b4a00;border-color:#e3c15a;background:#FFF6D9}.tag.emerging{color:#8a1c14;border-color:#e89b93;background:#FDECEA}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:900px){.two{grid-template-columns:1fr}}
.list{background:var(--panel);border-radius:var(--r);padding:14px 18px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);color:var(--text)}
.list h3{font-size:14px;margin-bottom:8px;color:var(--deep)}.list li{margin:6px 0 6px 18px;font-size:13.5px}.list p{font-size:13px;color:var(--muted)}
.chain{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 4px}.chain span{background:var(--grad);color:#0B0B0B;font-weight:700;font-size:12px;padding:7px 12px;border-radius:999px;position:relative}
.chain span+span::before{content:"→";position:absolute;left:-9px;color:var(--ink)}
.q32{font-size:17px;line-height:1.45;font-weight:700;color:var(--text);background:var(--panel);border-radius:var(--r);padding:16px 18px;border-left:8px solid var(--p1);box-shadow:0 10px 30px rgba(0,0,0,.25)}
.mxa{display:grid;gap:4px;min-width:640px;grid-template-columns:210px repeat(3,1fr)}
.mxa .c{background:var(--tint);border-radius:8px;padding:6px 8px;font-size:12px;color:var(--text);min-height:34px}
#xc,a.hbtn{display:inline-flex;align-items:center;gap:6px;font:700 12.5px/1 Comfortaa,sans-serif;text-decoration:none;color:var(--deep)}#xc:hover,a.hbtn:hover{text-decoration:none;background:var(--tint)}@media(max-width:820px){#xc b,a.hbtn b{display:none}}
"""

HTML = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Industry Intelligence Explorer · SuccessLabs Academy</title>
<meta name="description" content="Industry Intelligence Lab: the 11 GICS sectors with lab activities, 2027 events, thought leadership and AI, SAP and ERP alignment.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;600;700&display=swap" rel="stylesheet">
<style>__CSS____EXTRA__</style></head><body data-dom="ALL"><a class="skip" href="#main">Skip to content</a>
<div class="bg"><div class="shard s1"></div><div class="shard s2"></div><div class="gridl"></div></div>
<header><button class="brand" id="home" aria-label="Home"><img src="__LOGO__" alt="SuccessLabs Academy" width="48" height="48"><div><b>Industry Intelligence</b><small>SuperLabs 19 · Scan · Sense · Connect · Lead</small></div></button>
<nav id="pills" aria-label="Regions"></nav><input class="hin" id="q" type="search" placeholder="Search sectors, events, AI…" aria-label="Search"><a class="hbtn" href="../" title="All 20 Super20 lab explorers" aria-label="All Super20 lab explorers"><i aria-hidden="true">◎</i><b>Super20</b></a><a class="hbtn" href="../../lime12/" title="This lab in your LIME12 dashboards" aria-label="LIME12 dashboards"><i aria-hidden="true">▣</i><b>LIME12</b></a><a class="hbtn" id="xc" href="data/events-2027.ics" download="industry-intelligence-2027.ics" title="Add every dated 2027 event to your calendar" aria-label="Download calendar"><i aria-hidden="true">📅</i><b>Calendar</b></a><a class="hbtn" id="xv" href="sheets.html" title="View the workbook online: sectors, events, activities, AI and ERP alignment, thought leadership" aria-label="View sheets online"><i aria-hidden="true">▦</i><b>Sheets</b></a><a class="hbtn" id="xl" href="data/industry-intelligence-2027.xlsx" download="industry-intelligence-2027.xlsx" title="Download the whole explorer as one Excel workbook" aria-label="Download Excel"><i aria-hidden="true">⬇</i><b>Excel</b></a><button class="hbtn" id="pal" aria-label="Choose page colours" aria-expanded="false" aria-controls="palp"><i></i><b>Colours</b></button><button class="hbtn" id="theme" aria-label="Toggle light or dark">◐</button></header>
<div class="palp" id="palp" role="dialog" aria-label="Page colours" hidden></div>
<div class="shell"><aside id="left"></aside><main id="main"></main><aside id="right" class="fl"></aside></div>
<script id="d" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('d').textContent);
const SC=Object.fromEntries(D.sectors.map(s=>[s.code,s]));SC.XS={code:'XS',name:D.cross.name,desc:D.cross.desc,n:'XS'};
const REG=['Americas','Europe','Middle East & Africa','India','Asia-Pacific'];
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const mixK=n=>`color-mix(in srgb,var(--p1) ${n}%,#0B0B0B)`;
let st={reg:'ALL',sec:null,view:'home',st:'',qt:'',mat:''};
const $=s=>document.querySelector(s);
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,y]of Object.entries(a))x==='class'?e.className=y:e.setAttribute(x,y);k.flat().forEach(n=>{if(n!=null&&n!==false)e.append(n)});return e};
const q=()=>$('#q').value.trim().toLowerCase();
const qtr=e=>'Q'+Math.ceil((+e.month.slice(5,7))/3);
function evs(sec){const Q=q();return D.events.filter(e=>(!sec||e.sec.includes(sec))&&(st.reg==='ALL'||e.region===st.reg)&&(!st.st||(st.st==='ok'?e.st==='confirmed':e.st!=='confirmed'))&&(!st.qt||qtr(e)===st.qt)&&(!Q||[e.name,e.city,e.country,e.org,e.why,e.ai,e.sec.map(c=>SC[c].name).join(' ')].join(' ').toLowerCase().includes(Q)))}
const stag=e=>el('span',{class:'tag '+(e.st==='confirmed'?'ok':'pend')},e.st==='confirmed'?'Dates confirmed':(e.st==='expected'?'Not yet dated':'Dates pending'));
function ecard(e){return el('a',{class:'card',href:e.url,target:'_blank',rel:'noopener'},el('div',{class:'k'},stag(e),el('span',{class:'tag'},e.type),...e.sec.map(c=>el('span',{class:'tag'},SC[c].name))),el('b',{},e.name),el('div',{class:'m'},e.when+' · '+e.city+', '+e.country),el('div',{class:'m'},e.why),el('div',{class:'m'},'AI and ERP angle: '+e.ai),el('div',{class:'m',style:'font-style:italic'},'Checked: '+e.checked))}
function go(v,sec){st.view=v;if(sec!==undefined)st.sec=sec;try{history.replaceState(null,'','#'+(v==='sector'&&st.sec?st.sec:v).toLowerCase())}catch(e){}render();window.scrollTo(0,0)}
function hero(badge,title,lead,tiles){return [el('span',{class:'badge'},badge),el('h1',{},title),el('p',{class:'lead'},lead),el('div',{class:'tiles'},tiles.map(([n,l])=>el('div',{class:'tile'},el('b',{},String(n)),el('span',{},l))))]}
function chrome(){const p=$('#pills');p.replaceChildren();[['ALL','All regions'],...REG.map(r=>[r,r])].forEach(([k,l])=>{const b=el('button',{class:'pill'+(st.reg===k?' on':''),title:'Show events in '+l},l);b.onclick=()=>{st.reg=k;render()};p.append(b)});
 const L=$('#left');L.replaceChildren(el('h6',{},'11 GICS sectors'));
 [...D.sectors,SC.XS].forEach((s,i)=>{const n=evs(s.code).length;const b=el('button',{class:'sl'+(st.view==='sector'&&st.sec===s.code?' on':'')},el('span',{class:'orb',style:`background:linear-gradient(135deg,${mixK(i*7%60)},${mixK(30+i*5%50)})`}),el('span',{},(s.n==='XS'?'':s.n+' · ')+s.name,el('em',{},s.code==='XS'?'ERP, AI and enterprise events':'GICS '+s.gics+' · '+s.groups.length+' industry groups')),el('small',{},n+' ev'));b.onclick=()=>go('sector',s.code);L.append(b)});
 const R=$('#right');R.replaceChildren(el('h6',{},'Explore'));[['home','Overview'],['calendar','2027 calendar'],['events','All events'],['activities','Lab activities'],['thought','Thought leadership'],['ai','AI alignment'],['erp','SAP & ERP alignment'],['themes','Cross-sector themes']].forEach(([v,l])=>{const b=el('button',{class:'sl'+(st.view===v?' on':'')},el('span',{class:'orb'}),l);b.onclick=()=>go(v,null);R.append(b)});
 const sel=(id,lab,opts)=>[el('label',{for:id},lab),el('select',{id},...opts.map(([v,t])=>el('option',{value:v},t)))];
 R.append(...sel('fst','Event dates',[['','All events'],['ok','Dates confirmed'],['pend','Not yet confirmed']]),...sel('fqt','Quarter',[['','All of 2027'],['Q1','Q1 · Jan to Mar'],['Q2','Q2 · Apr to Jun'],['Q3','Q3 · Jul to Sep'],['Q4','Q4 · Oct to Dec']]),...sel('fmat','AI maturity',[['','All'],['Now','Now'],['Scaling','Scaling'],['Emerging','Emerging']]));
 R.append(el('div',{class:'legend'},el('div',{},el('span',{class:'tag ok'},'Dates confirmed'),' on the organiser\\'s own site'),el('div',{},el('span',{class:'tag pend'},'Not yet dated'),' usual month shown'),el('div',{},el('span',{class:'tag now'},'Now'),el('span',{class:'tag scaling'},'Scaling'),el('span',{class:'tag emerging'},'Emerging'))));
 $('#fst').value=st.st;$('#fqt').value=st.qt;$('#fmat').value=st.mat;$('#fst').onchange=e=>{st.st=e.target.value;render()};$('#fqt').onchange=e=>{st.qt=e.target.value;render()};$('#fmat').onchange=e=>{st.mat=e.target.value;render()}}
function vHome(){const m=$('#main');const cal=el('button',{class:'sl'},'Open the 2027 calendar →');cal.onclick=()=>go('calendar',null);m.append(cal);
 const ok=D.events.filter(e=>e.st==='confirmed').length;
 m.append(...hero('SuperLabs 19 · Industry Intelligence Lab','Scan the sectors. Connect the year.','The 11 GICS sectors in one place: what to practise, where the industry meets in 2027, who to read, and how AI, SAP and other ERP platforms line up.',[[11,'GICS sectors'],[D.events.length,'events in 2027'],[ok,'with dates confirmed'],[D.acts.length*11,'lab activities'],[D.sectors.reduce((a,s)=>a+s.ai.length,0),'AI use cases']]));
 m.append(el('div',{class:'path'},...[['1 · Scan','Sector scan','Value chain, signals and risks'],['2 · Sense','AI and ERP alignment','Use cases and platform fit'],['3 · Connect','2027 events','Meet the industry in person'],['4 · Lead','Futures 2032 POV','Publish a point of view']].map(([a,b,c])=>el('div',{class:'step'},el('i',{},a),el('b',{},b),el('span',{},c)))));
 m.append(el('h2',{},'Sectors'));const g=el('div',{class:'dgrid'});D.sectors.forEach((s,i)=>{const b=el('button',{class:'dcard',style:`--c1:${mixK(i*6%40)};--c2:${mixK(40+i*4%40)}`},el('small',{},s.n+' · GICS '+s.gics),el('h3',{},s.name),el('p',{},s.desc),el('p',{style:'margin-top:8px;font-weight:700'},evs(s.code).length+' events · '+s.ai.length+' AI use cases'));b.onclick=()=>go('sector',s.code);g.append(b)});m.append(g);
 const up=evs().filter(e=>e.start).slice(0,6);m.append(el('h2',{},'First up in 2027'),el('div',{class:'cols'},up.map(ecard)))}
function vSector(){const s=SC[st.sec],m=$('#main'),E=evs(s.code);
 if(s.code==='XS'){m.append(...hero('Cross-sector','ERP, AI and enterprise events',s.desc,[[E.length,'events'],[D.themes.length,'themes']]));m.append(el('h2',{},'Events'),E.length?el('div',{class:'cols'},E.map(ecard)):el('div',{class:'empty'},'No events match these filters.'));themes(m);return}
 m.append(...hero(s.n+' · GICS '+s.gics+' · '+s.code,s.name,s.desc,[[s.groups.length,'industry groups'],[E.length,'2027 events'],[s.ai.length,'AI use cases'],[D.acts.length,'lab activities']]));
 m.append(el('h2',{},'Value chain'),el('div',{class:'chain'},s.chain.map(c=>el('span',{},c))),el('p',{class:'note'},'Industry groups: '+s.groups.join(' · ')));
 m.append(el('div',{class:'two'},el('div',{class:'list'},el('h3',{},'Trends to watch in 2027'),el('ul',{},s.trends.map(t=>el('li',{},t)))),el('div',{class:'list'},el('h3',{},'KPIs that matter'),el('ul',{},s.kpis.map(t=>el('li',{},t))),el('h3',{style:'margin-top:10px'},'Constraints'),el('ul',{},s.constraints.map(t=>el('li',{},t))))));
 m.append(el('h2',{},'2027 events'),E.length?el('div',{class:'cols'},E.map(ecard)):el('div',{class:'empty'},'No events match these filters. Try All regions.'));
 m.append(el('h2',{},'Lab activities'),acards(s));
 m.append(el('h2',{},'Thought leadership'),el('p',{class:'q32'},'Futures 2032: '+s.q2032),el('div',{class:'cols',style:'margin-top:12px'},s.src.map(([t,p,u,c])=>el('a',{class:'card',href:u,target:'_blank',rel:'noopener'},el('div',{class:'k'},el('span',{class:'tag'},c)),el('b',{},t),el('div',{class:'m'},p+' · check the latest edition')))));
 m.append(el('h2',{},'AI alignment'),el('div',{class:'cols'},s.ai.filter(a=>!st.mat||a[2]===st.mat).map(([u,a,mt])=>el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag '+mt.toLowerCase()},mt),el('span',{class:'tag'},a)),el('b',{},u)))));
 m.append(el('h2',{},'SAP & ERP alignment'),el('div',{class:'two'},el('div',{class:'list'},el('h3',{},'SAP lens'),el('ul',{},s.sap.map(t=>el('li',{},t)))),el('div',{class:'list'},el('h3',{},'Other platform families'),el('ul',{},s.erp.map(([a,b])=>el('li',{},el('b',{},a+': '),b))),el('p',{},'Examples, not endorsements.'))),el('p',{class:'note'},'Fit-gap hot spot: '+s.fitgap))}
function acards(s){return el('div',{class:'cols'},D.acts.map(([c,t,f,d,w,o])=>el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag P'},s.code+'-'+c),el('span',{class:'tag'},f),el('span',{class:'tag'},d)),el('b',{},t),el('div',{class:'m'},w),el('div',{class:'m'},'Focus: '+(c==='AIUC'?s.ai.map(a=>a[0]).slice(0,3).join('; '):c==='FITG'||c==='CARD'?s.fitgap:c==='POV'?s.q2032:c==='SIGL'?s.trends.join('; '):c==='SCAN'?s.chain.join(' → '):evs(s.code).slice(0,2).map(e=>e.name).join(' and ')||'Pick from Cross-sector')),el('div',{class:'m'},'Output: '+o))))}
function vCal(){const m=$('#main'),E=evs(st.sec&&st.view==='sector'?st.sec:null);m.append(...hero('2027 calendar','A year of industry moments',(st.reg==='ALL'?'All regions':st.reg)+'. Solid cards have dates confirmed on the organiser\\'s own site; dashed cards show the usual month only. Use Calendar in the header to add every dated event.',[[E.length,'events'],[E.filter(e=>e.st==='confirmed').length,'confirmed'],[new Set(E.map(e=>e.country)).size,'countries']]));
 const g=el('div',{class:'cal'});MON.forEach((mo,i)=>{const mm='2027-'+String(i+1).padStart(2,'0');const list=E.filter(e=>e.month===mm);g.append(el('div',{class:'mon'},el('h3',{},el('span',{},mo+' 2027'),el('span',{},String(list.length))),...list.map(e=>el('a',{class:'ev'+(e.st==='confirmed'?'':' pend'),href:e.url,target:'_blank',rel:'noopener',title:e.why},e.name,el('small',{},e.when.replace(' 2027','')+' · '+e.city+' · '+e.sec.map(c=>SC[c].name).join(', '))))))});m.append(g)}
function vEvents(){const m=$('#main'),E=evs();m.append(...hero('All events','Every 2027 event in the explorer','Search, filter by region in the header, or by date status and quarter on the right.',[[E.length,'events shown']]));
 const t=el('table',{},el('thead',{},el('tr',{},...['Dates','Event','Sectors','Where','Status'].map(h=>el('th',{},h)))),el('tbody',{},E.map(e=>el('tr',{},el('td',{style:'white-space:nowrap'},e.when),el('td',{},el('a',{href:e.url,target:'_blank',rel:'noopener'},e.name),el('div',{style:'font-size:12px;color:var(--muted)'},e.why)),el('td',{},e.sec.map(c=>el('span',{class:'chip'},SC[c].name))),el('td',{},e.city+', '+e.country),el('td',{},stag(e))))));
 m.append(E.length?el('div',{class:'sc'},t):el('div',{class:'empty'},'No events match.'))}
function vActs(){const m=$('#main');m.append(...hero('Lab activities','Seven activities, eleven sectors','Every activity follows the SuperLabs activity contract: challenge, format, time, output and reflection. Formats come from the Scan Warbook: Radar Day, Insight Week and Industry Tour.',[[D.acts.length,'activity types'],[D.acts.length*11,'sector activities']]));
 m.append(el('div',{class:'cols'},D.acts.map(([c,t,f,d,w,o])=>el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag P'},c),el('span',{class:'tag'},f),el('span',{class:'tag'},d)),el('b',{},t),el('div',{class:'m'},w),el('div',{class:'m'},'Output: '+o)))));
 m.append(el('h2',{},'Pick a sector'));const g=el('div',{class:'cols'});D.sectors.forEach(s=>{const b=el('button',{class:'card',style:'text-align:left'},el('div',{class:'k'},el('span',{class:'tag P'},s.code)),el('b',{},s.name),el('div',{class:'m'},'Fit-gap hot spot: '+s.fitgap));b.onclick=()=>go('sector',s.code);g.append(b)});m.append(g)}
function vThought(){const m=$('#main'),Q=q();m.append(...hero('Thought leadership','Who to read, what to ask','Recurring sources for each sector and one Futures 2032 question to write about. Links go to the publisher; check the latest edition there.',[[D.sectors.reduce((a,s)=>a+s.src.length,0),'sources'],[11,'2032 questions']]));
 D.sectors.filter(s=>!Q||JSON.stringify([s.name,s.src,s.q2032]).toLowerCase().includes(Q)).forEach(s=>{m.append(el('h2',{},s.name),el('p',{class:'q32'},s.q2032),el('div',{class:'cols',style:'margin-top:10px'},s.src.map(([t,p,u,c])=>el('a',{class:'card',href:u,target:'_blank',rel:'noopener'},el('div',{class:'k'},el('span',{class:'tag'},c)),el('b',{},t),el('div',{class:'m'},p)))))})}
function vAI(){const m=$('#main');m.append(...hero('AI alignment','Where AI is landing, sector by sector','Now: in wide use. Scaling: proven, spreading. Emerging: early pilots. Our own judgement for learning, not a market survey.',[[D.sectors.reduce((a,s)=>a+s.ai.length,0),'use cases']]));
 const w=el('div',{class:'sc mxwrap'}),g=el('div',{class:'mxa'});g.append(el('div',{class:'mxh'},'Sector'),...['Now','Scaling','Emerging'].map(x=>el('div',{class:'mxh'},x)));
 D.sectors.forEach(s=>{const b=el('div',{class:'mxl'},s.n+' · '+s.name);b.onclick=()=>go('sector',s.code);g.append(b);['Now','Scaling','Emerging'].forEach(x=>g.append(el('div',{class:'c',style:st.mat&&st.mat!==x?'opacity:.25':''},s.ai.filter(a=>a[2]===x).map(a=>el('div',{},'• '+a[0])))))});w.append(g);m.append(w)}
function vERP(){const m=$('#main');m.append(...hero('SAP & ERP alignment','One lens on SAP, one on the wider market','For each sector: SAP industry capabilities, other platform families with examples, and the fit-gap hot spot to practise. Examples, not endorsements.',[[11,'sectors'],[D.sectors.reduce((a,s)=>a+s.sap.length+s.erp.length,0),'alignment lines']]));
 const t=el('table',{},el('thead',{},el('tr',{},...['Sector','SAP lens','Other platform families','Fit-gap hot spot'].map(h=>el('th',{},h)))),el('tbody',{},D.sectors.map(s=>el('tr',{},el('td',{},el('b',{},s.name)),el('td',{},el('ul',{},s.sap.map(x=>el('li',{style:'margin-left:14px'},x)))),el('td',{},el('ul',{},s.erp.map(([a,b])=>el('li',{style:'margin-left:14px'},el('b',{},a+': '),b)))),el('td',{},s.fitgap)))));
 m.append(el('div',{class:'sc'},t));themes(m)}
function themes(m){m.append(el('h2',{},'Cross-sector themes for 2027'),el('div',{class:'cols'},D.themes.map(([t,w,a])=>el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag P'},a)),el('b',{},t),el('div',{class:'m'},w)))))}
function vThemes(){const m=$('#main');m.append(...hero('Cross-sector themes','What every sector shares in 2027','Watch items for the whole lab. Confirm dates and rules with the official source before advising.',[[D.themes.length,'themes']]));themes(m);const E=evs('XS');m.append(el('h2',{},'Cross-sector events'),el('div',{class:'cols'},E.map(ecard)))}
function render(){const m=$('#main');m.replaceChildren();m.style.animation='none';void m.offsetWidth;m.style.animation='';chrome();
 const v=st.view;if(v==='sector'&&st.sec)vSector();else if(v==='calendar')vCal();else if(v==='events')vEvents();else if(v==='activities')vActs();else if(v==='thought')vThought();else if(v==='ai')vAI();else if(v==='erp')vERP();else if(v==='themes')vThemes();else{st.view='home';vHome()}}
$('#home').onclick=()=>{st.reg='ALL';go('home',null)};
$('#q').addEventListener('input',()=>{if(q()&&!['events','thought','calendar','sector'].includes(st.view))st.view='events';render()});
$('#theme').onclick=()=>{document.body.classList.toggle('light')};
try{const h=location.hash.slice(1).toLowerCase();const c=Object.keys(SC).find(k=>k.toLowerCase()===h);if(c){st.sec=c;st.view='sector'}else if(['calendar','events','activities','thought','ai','erp','themes'].includes(h))st.view=h}catch(e){}
render();
function fromHash(){const h=location.hash.slice(1).toLowerCase();const c=Object.keys(SC).find(k=>k.toLowerCase()===h);if(c){st.sec=c;st.view='sector'}else if(['home','calendar','events','activities','thought','ai','erp','themes'].includes(h))st.view=h;else return;render();window.scrollTo(0,0)}
window.addEventListener('hashchange',fromHash);
/* Page colours: BootCamp lime green by default, or any ColorsLab-108 studio gradient (nbnayak88/ColorsLab-108, data/palettes.json). */
__CL__
__PAL__</script><script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>
</body></html>
"""
data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = (HTML.replace("__CSS__", CSS).replace("__EXTRA__", EXTRA_CSS).replace("__LOGO__", LOGO)
        .replace("__CL__", CLJS).replace("__PAL__", PALJS).replace("__DATA__", data_json))
(ROOT / "index.html").write_text(page, encoding="utf-8")

# ---------- sheets.html (same template as sap-explorer/sheets.html) ----------
src = (REPO / "sap-explorer" / "tools" / "build-sheet-view.py").read_text(encoding="utf-8")
tpl = re.search(r'HTML = r"""(.*?)"""', src, re.S).group(1)
swaps = [
 ("<title>Learn → Prove Explorer · Online sheets · SuccessLabs Academy</title>", "<title>Industry Intelligence Explorer · Online sheets · SuccessLabs Academy</title>"),
 ("Online view of the SAP Learn → Prove Explorer workbook: streams, SAP courses, learning journeys and certifications.", "Online view of the Industry Intelligence Explorer workbook: sectors, 2027 events, activities, AI and ERP alignment."),
 ("<b>Learn → Prove</b>", "<b>Industry Intelligence</b>"),
 ('href="data/sap-learn-prove-explorer.xlsx" download="sap-learn-prove-explorer.xlsx"', 'href="data/industry-intelligence-2027.xlsx" download="industry-intelligence-2027.xlsx"'),
 ("The same five sheets as the Excel file.", "The same sheets as the Excel file."),
 ("Data from the SAP Learning catalog. Confirm the current exam version with SAP before booking an exam.", "Event dates were checked on each organiser's own site in December 2026. Check the official site before you book travel."),
 ("'SAP Learn → Prove Explorer'", "'Industry Intelligence Explorer'"),
 ("text:'Open on SAP Learning ↗'", "text:'Open ↗'"),
 ("if(h==='Review status'&&v)return $('td',{},$('span',{class:'tag '+(v==='Page checked'?'t-ok':'t-pend'),text:v}));",
  "if(h==='Date status'&&v)return $('td',{},$('span',{class:'tag '+(v==='Dates confirmed'?'t-ok':'t-pend'),text:v}));"),
 ("show(start?start.name:'Streams',false)", "show(start?start.name:'Events 2027',false)"),
]
for a, b in swaps:
    if a not in tpl:
        raise SystemExit("sheet template changed, missing: " + a[:60])
    tpl = tpl.replace(a, b)
sheets = [{"name": "About", "about": [list(x) for x in ABOUT]}]
for name, (head, rows) in TABLES.items():
    sheets.append({"name": name, "head": head, "rows": [["" if v is None else str(v) for v in r] for r in rows],
                   "links": [i for i, h in enumerate(head) if "link" in h.lower()]})
sp = json.dumps(sheets, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
cl = re.search(r"const CL=(\[\[.*?\]\]);", REF, re.S).group(1)
(ROOT / "sheets.html").write_text(tpl.replace("__LOGO__", LOGO).replace("__CL__", cl).replace("__DATA__", sp), encoding="utf-8")

ok = sum(e["st"] == "confirmed" for e in events)
print(f"{len(events)} events ({ok} confirmed), {len(SECTORS)} sectors, index {len(page)//1024} KB")
