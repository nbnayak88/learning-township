"""Build the Experts Connect explorer (SuperLabs 18 · Engage · ECL).

Reads tools/labs.py and data/research/*.jsonl (expert communities, expert voices and 2027 events,
each read on the organisation's own page in December 2026) and writes:
  index.html, sheets.html, data/*.csv, data/experts-connect.json,
  data/experts-connect-2027.xlsx, data/events-2027.ics

Run:  python3 experts-connect/tools/build.py
Styles, logo and ColorsLab-108 gradients are reused from sap-explorer/index.html, as the
Industry Intelligence and Research and Innovation explorers do.
"""
import csv, json, re, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]  # learning-township (this explorer sits in lab-explorers/ with the other Super20 labs)
sys.path.insert(0, str(Path(__file__).resolve().parent))
from labs import LAB, PEN_HOME, RULES, PROOF_BAR, SCORES, ACTIVITIES, PLAYBOOKS, SECTORS, DOMAINS  # noqa: E402

PEN_DRAFT = True  # founder's-pen notes show a Draft tag until Niladri approves the wording
DEFAULT_GRADIENT = "41"  # ColorsLab-108 Rose & Magenta 1, close to the pink of engage.successlabsacademy.com

DATA = ROOT / "data"
REF = (REPO / "sap-explorer" / "index.html").read_text(encoding="utf-8")
CSS = re.search(r"<style>(.*?)</style>", REF, re.S).group(1)
LOGO = re.search(r'<img src="(data:image/png;base64,[^"]+)"', REF).group(1)
CLJS = re.search(r"(const CL=\[\[.*?\]\];)", REF, re.S).group(1)
PALJS = REF[REF.index("(function(){const B=document.body,btn=document.getElementById('pal')"):REF.index("</script><script src=\"https://nbnayak88")]
# Pink by default; its own storage key so a colour picked in another explorer does not carry over.
PALJS = (PALJS.replace("KEY='sla-explorer-gradient'", "KEY='sla-ecl-gradient'")
         .replace("apply(saved||'lime',false)", f"apply(saved||'{DEFAULT_GRADIENT}',false)")
         .replace("id==='lime'?localStorage.removeItem(KEY):localStorage.setItem(KEY,String(id))", "localStorage.setItem(KEY,String(id))")
         .replace("'BootCamp lime green (default)'", "'BootCamp lime green'")
         .replace("'Now: BootCamp lime green (default)'", "'Now: BootCamp lime green'"))

LABS = [dict(kind="Sector", **s) for s in SECTORS] + [dict(kind="Domain", **d) for d in DOMAINS]
BYCODE = {l["code"]: l for l in LABS}
STATUS = {"confirmed": "Dates confirmed", "announced-no-dates": "Announced, dates pending", "expected": "Expected, not yet dated"}
EVID = {"verified": "Verified on source", "partly-verified": "Partly verified"}

def jl(name):
    return [json.loads(l) for l in (DATA / "research" / name).read_text(encoding="utf-8").splitlines() if l.strip()]

# ---------- expert communities ----------
raw = []
for f in sorted((DATA / "research").glob("communities-*.jsonl")):
    raw += [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
# The same community found for two labs: keep one card, tag both labs.
MERGE = [  # (drop lab, title starts with) -> (keep lab, title starts with)
    (("IND", "ASCM membership"), ("SCM", "ASCM membership")),
    (("IND", "IIMM membership"), ("PRC", "IIMM")),
]
def find(lab, start):
    for r in raw:
        if r["lab"] == lab and r["title"].startswith(start):
            return r
    raise SystemExit(f"merge target missing: {lab} {start}")
for r in raw:
    r["labs"] = [r["lab"]]
drop = []
for (dl, ds), (kl, ks) in MERGE:
    d, k = find(dl, ds), find(kl, ks)
    k["labs"].append(dl)
    drop.append(id(d))
cases = [r for r in raw if id(r) not in drop]
order = {l["code"]: i for i, l in enumerate(LABS)}
cases.sort(key=lambda r: (order[r["lab"]], -sum(r["scores"].values())))
for i, c in enumerate(cases, 1):
    c["id"] = f"EC{i:03d}"
    c["total"] = sum(c["scores"][k] for k, _, _ in SCORES)
    c["sap"] = bool(re.search(r"\bSAP\b|ASUG|DSAG|UKISUG|INDUS", c["title"] + " " + c["host"]))

# ---------- expert voices ----------
voices = jl("voices.jsonl")

# ---------- events ----------
ev_raw = jl("events-community.jsonl")
# A few practitioner events already checked for the Research and Innovation explorer, added for sectors with
# few community events. Dates come from that explorer's research file; the experience line is new here.
RI_PICK = {
    "CES 2027": ("Expo", "Join a CTA member breakfast or an industry-track session and ask one engineer about a product decision."),
    "Gulfood 2027": ("Expo", "Visit the food-tech and start-up zones and ask a producer how they trace one ingredient."),
    "Anuga 2027": ("Expo", "Join a trend-zone talk and ask a food scientist which consumer shift surprised them."),
    "MIPIM 2027": ("Conference", "Join a city or proptech session and ask a planner what data they wish developers shared."),
    "Cityscape Global 2027": ("Expo", "Attend a real estate leadership talk and ask one facility manager what makes a building easy to run."),
    "SXSW 2027": ("Conference", "Join a meet-up session in your field and swap one question with a media practitioner."),
    "Web Summit 2027": ("Conference", "Book a mentor hour if offered, or join a roundtable and ask one founder about scaling a platform."),
    "HLTH USA 2027": ("Conference", "Join a community meet-up and ask a health informatics lead where data gets lost between care settings."),
}
have = {e["name"].lower() for e in ev_raw}
ri = [json.loads(l) for l in (ROOT.parent / "research-innovation" / "data" / "research" / "events-2027.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
for r in ri:
    if r["name"] in RI_PICK and r["name"].lower() not in have:
        t, x = RI_PICK[r["name"]]
        r = dict(r, experience=x, labs=[c for c in r["labs"] if c in BYCODE] or r["labs"])
        ev_raw.append(r)
events = []
for r in ev_raw:
    e = dict(name=r["name"], org=r["organizer"], city=r["city"], country=r["country"], region=r["region"],
             start=r.get("start") or "", end=r.get("end") or "", month=r["month"], fmt=r["format"], type=r["type"],
             url=r["url"], st=r["status"], checked=r["checked"], why=r["why"], exp=r["experience"], labs=r["labs"])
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

payload = dict(lab=LAB, pen=PEN_HOME, draft=PEN_DRAFT, rules=RULES, bar=PROOF_BAR, scores=SCORES, acts=ACTIVITIES, plays=PLAYBOOKS,
               labs=LABS, cases=cases, events=events, voices=voices, status=STATUS, evid=EVID, built=date.today().isoformat())

# ---------- flat tables ----------
def names(codes):
    return ", ".join(BYCODE[c]["name"] for c in codes if c in BYCODE)
SH = [s[1] for s in SCORES]
TABLES = {
 "Labs": (["Code", "Kind", "No.", "Lab", "Connection question or focus", "Who to meet", "Connection experiences", "Questions to ask"],
   [[l["code"], l["kind"], l["n"], l["name"], l.get("question") or l["desc"], "; ".join(l.get("frontiers") or l["signals"]),
     "; ".join(l.get("experiences", [])), "; ".join(l["moves"])] for l in LABS]),
 "Expert communities": (["ID", "Community", "Labs", "Run by", "Kind", "How to join", "How you reach experts", "What you get", "Reach",
                         "SAP lens", "Product-agnostic lens", "Evidence status", "What we checked", "Source", "Publisher", "Source link"],
   [[c["id"], c["title"], names(c["labs"]), c["host"], c["kind"], c["join"], c["expert_access"], c["what_you_get"], c["reach"],
     c["sap_lens"], c["agnostic_lens"], EVID[c["status"]], c["checked"], c["source_title"], c["source_publisher"], c["url"]] for c in cases]),
 "Scorecard": (["ID", "Community", "Labs"] + SH + ["Total (of 25)"],
   [[c["id"], c["title"], names(c["labs"])] + [c["scores"][k] for k, _, _ in SCORES] + [c["total"]] for c in sorted(cases, key=lambda c: -c["total"])]),
 "Events 2027": (["ID", "Event", "Labs", "Dates", "Start", "End", "City", "Country", "Region", "Type", "Format", "Organiser", "Date status", "What we checked", "Why go", "Connection to try", "Official site link"],
   [[e["id"], e["name"], names(e["labs"]), e["when"], e["start"], e["end"], e["city"], e["country"], e["region"], e["type"], e["fmt"], e["org"],
     STATUS[e["st"]], e["checked"], e["why"], e["exp"], e["url"]] for e in events]),
 "Session playbooks": (["Format", "Expert session", "Time", "Group size", "Roles", "Run sheet", "Output"],
   [[p["fmt"], p["session"], p["time"], p["size"], p["roles"], " → ".join(p["steps"]), p["output"]] for p in PLAYBOOKS]),
 "Lab activities": (["ID", "Lab", "Step", "Activity", "Format", "Time", "What you do", "Output"],
   [[f"{l['code']}-{a[0]}", l["name"], a[0].title(), a[1], a[2], a[3], a[4], a[5]] for l in LABS for a in ACTIVITIES]),
 "Expert voices": (["Type", "Source", "Organisation", "What it offers", "How to follow", "Labs", "What we checked", "Link"],
   [[v["type"], v["source"], v["org"], v["offers"], v["follow"], names(v["labs"]), v["checked"], v["url"]] for v in voices]),
 "Rule book": (["No.", "Rule", "In practice"], [[i, a, b] for i, (a, b) in enumerate(RULES, 1)]),
 "Founder's pen": (["Lab", "Note (draft for review)" if PEN_DRAFT else "Note"], [["Overview", PEN_HOME]] + [[l["name"], l["pen"]] for l in LABS]),
}
ABOUT = [
 ("Lab", f"{LAB['name']} ({LAB['acr']}) · SuperLabs {LAB['n']} · Intent: {LAB['intent']}"),
 ("What this is", "Learning through engagement: real expert communities, mentoring programmes and user groups across 11 GICS sector labs and 7 enterprise domain labs, with 2027 practitioner events, expert voices, session playbooks and lab activities."),
 ("Built", date.today().strftime("%d %b %Y")),
 ("Communities", f"{len(cases)} expert communities. {sum(c['status']=='verified' for c in cases)} verified on their own page; the rest partly verified and marked."),
 ("Events", f"{len(events)} events for 2027. {sum(e['st']=='confirmed' for e in events)} have dates confirmed on the organiser's own site."),
 ("How it was checked", "Each community, voice and event page was opened and read in December 2026. Prices appear only where the page states them. No private individuals are named."),
 ("Scores", "Openness, depth of expertise, activity, reach and learner value, 1 to 5 each: our judgement for learning, not a ranking of organisations."),
 ("Platforms", "SAP and other platform names are lenses with examples, not endorsements or claims of partnership."),
 ("SuccessLabs Academy", "Architecting Experiences for a Better World · Learn · Architect · Transform · Lead"),
]

DATA.mkdir(exist_ok=True)
for name, (head, rows) in TABLES.items():
    fn = DATA / (re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") + ".csv")
    with fn.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(head); w.writerows(rows)
(DATA / "experts-connect.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
wb = Workbook(); ws = wb.active; ws.title = "About"
for k, v in ABOUT:
    ws.append([k, v])
ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 110
for c in ws["A"]:
    c.font = Font(bold=True, color="9C2257")
for name, (head, rows) in TABLES.items():
    w = wb.create_sheet(name[:31]); w.append(head); [w.append(r) for r in rows]
    for c in w[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="9C2257")
    w.freeze_panes = "A2"; w.auto_filter.ref = w.dimensions
    for i, h in enumerate(head, 1):
        width = max([len(str(h))] + [min(len(str(r[i - 1])), 70) for r in rows]) + 2
        w.column_dimensions[get_column_letter(i)].width = min(max(width, 10), 60)
    for row in w.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(DATA / "experts-connect-2027.xlsx")

def esc(t):
    return t.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")
ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//SuccessLabs Academy//Experts Connect 2027//EN", "CALSCALE:GREGORIAN",
       "X-WR-CALNAME:Experts Connect · 2027 events"]
for e in events:
    if not e["start"]:
        continue
    end = date.fromisoformat(e["end"] or e["start"]) + timedelta(days=1)
    ics += ["BEGIN:VEVENT", f"UID:{e['id']}-2027@experts-connect.successlabsacademy", "DTSTAMP:20261223T000000Z",
            f"DTSTART;VALUE=DATE:{e['start'].replace('-', '')}", f"DTEND;VALUE=DATE:{end:%Y%m%d}",
            "SUMMARY:" + esc(e["name"]), "LOCATION:" + esc(f"{e['city']}, {e['country']}"),
            "DESCRIPTION:" + esc(f"{names(e['labs'])} · {e['why']} Connect: {e['exp']} Check dates on the official site before booking."),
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
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}.three{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}@media(max-width:900px){.two,.three{grid-template-columns:1fr}}
.list{background:var(--panel);border-radius:var(--r);padding:14px 18px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);color:var(--text)}
.list h3{font-size:14px;margin-bottom:8px;color:var(--deep)}.list li{margin:6px 0 6px 18px;font-size:13.5px}.list p{font-size:13px;color:var(--muted)}
.q32{font-size:17px;line-height:1.45;font-weight:700;color:var(--text);background:var(--panel);border-radius:var(--r);padding:16px 18px;border-left:8px solid var(--p1);box-shadow:0 10px 30px rgba(0,0,0,.25)}
.pen{position:relative;background:var(--panel);color:var(--text);border-radius:var(--r);padding:18px 20px 16px 56px;margin:14px 0;box-shadow:0 10px 30px rgba(0,0,0,.25);border-left:8px solid var(--deep);font-size:15px;line-height:1.6;font-style:italic}
.pen:before{content:"✒";position:absolute;left:18px;top:16px;font-size:24px;font-style:normal;color:var(--deep)}
.pen b{display:block;font-style:normal;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--deep);margin-bottom:6px}
.pen .tag{font-style:normal;margin-left:8px;vertical-align:middle}
.ic{display:flex;flex-direction:column;gap:6px}.ic .m b{color:var(--deep)}
.bars{display:grid;grid-template-columns:auto 1fr auto;gap:3px 8px;align-items:center;font-size:11.5px;color:var(--muted);margin-top:4px}
.bar{height:7px;border-radius:9px;background:var(--tint);overflow:hidden}.bar i{display:block;height:100%;background:var(--grad,var(--p1))}
.src{font-size:12px;font-weight:700}.tot{font-weight:700;color:var(--deep)}
.bar5{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}@media(max-width:900px){.bar5{grid-template-columns:1fr 1fr}}
.bar5 div{background:var(--panel);color:var(--text);border-radius:var(--r);padding:12px 14px;border-top:6px solid var(--p1);box-shadow:0 10px 30px rgba(0,0,0,.25);font-size:13px}.bar5 b{display:block;color:var(--deep);margin-bottom:4px}
.deck{background:var(--panel);border-radius:var(--r);padding:16px 20px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid var(--p1);color:var(--text);outline:none}
.deck:focus-visible{box-shadow:0 0 0 3px var(--deep)}
.dhd{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:700;color:var(--deep);font-size:13px;margin-bottom:10px;flex-wrap:wrap}
.dots{display:flex;gap:8px}.dot{width:14px;height:14px;border-radius:50%;border:2px solid var(--deep);background:transparent;padding:0;cursor:pointer}.dot.on{background:var(--deep)}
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
#xc,a.hbtn{display:inline-flex;align-items:center;gap:6px;font:700 12.5px/1 Comfortaa,sans-serif;text-decoration:none;color:var(--deep)}#xc:hover,a.hbtn:hover{text-decoration:none;background:var(--tint)}@media(max-width:820px){#xc b,a.hbtn b{display:none}}
"""

HTML = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Experts Connect Explorer · SuccessLabs Academy</title>
<meta name="claude:search" content="An explorer of expert communities, mentoring programmes and user groups across 11 industry sectors and 7 enterprise functions. Browse community cards with how to join, sources and scores, plus a 2027 practitioner events calendar, expert voices, session playbooks and lab activities. Laid out like a dashboard with side navigation, cards and filters.">
<meta name="description" content="Experts Connect: expert communities, mentors and user groups across 11 GICS sectors and 7 enterprise domains, with 2027 practitioner events, expert voices and session playbooks.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;600;700&display=swap" rel="stylesheet">
<style>__CSS____EXTRA__</style></head><body data-dom="ALL"><a class="skip" href="#main">Skip to content</a>
<div class="bg"><div class="shard s1"></div><div class="shard s2"></div><div class="gridl"></div></div>
<header><button class="brand" id="home" aria-label="Home"><img src="__LOGO__" alt="SuccessLabs Academy" width="48" height="48"><div><b>Experts Connect</b><small>__TAG__</small></div></button>
<nav id="pills" aria-label="Lab kind"></nav><input class="hin" id="q" type="search" placeholder="Search communities, labs, events…" aria-label="Search"><a class="hbtn" href="../" title="All 20 Super20 lab explorers" aria-label="All Super20 lab explorers"><i aria-hidden="true">◎</i><b>Super20</b></a><a class="hbtn" href="../../lime12/" title="This lab in your LIME12 dashboards" aria-label="LIME12 dashboards"><i aria-hidden="true">▣</i><b>LIME12</b></a><a class="hbtn" id="xc" href="data/events-2027.ics" download="experts-connect-2027.ics" title="Add every dated 2027 event to your calendar" aria-label="Download calendar"><i aria-hidden="true">📅</i><b>Calendar</b></a><a class="hbtn" id="xv" href="sheets.html" title="View the workbook online: labs, expert communities, scorecard, events, playbooks, activities, expert voices" aria-label="View sheets online"><i aria-hidden="true">▦</i><b>Sheets</b></a><a class="hbtn" id="xl" href="data/experts-connect-2027.xlsx" download="experts-connect-2027.xlsx" title="Download the whole explorer as one Excel workbook" aria-label="Download Excel"><i aria-hidden="true">⬇</i><b>Excel</b></a><button class="hbtn" id="pal" aria-label="Choose page colours" aria-expanded="false" aria-controls="palp"><i></i><b>Colours</b></button><button class="hbtn" id="theme" aria-label="Toggle light or dark">◐</button></header>
<div class="palp" id="palp" role="dialog" aria-label="Page colours" hidden></div>
<div class="shell"><aside id="left"></aside><main id="main"></main><aside id="right" class="fl"></aside></div>
<script id="d" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('d').textContent);
const LB=Object.fromEntries(D.labs.map(l=>[l.code,l]));
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const mixK=n=>`color-mix(in srgb,var(--p1) ${n}%,#0B0B0B)`;
let st={kind:'ALL',lab:null,view:'home',or:'',ev:'',st:'',qt:'',sap:''};
const $=s=>document.querySelector(s);
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,y]of Object.entries(a))x==='class'?e.className=y:e.setAttribute(x,y);k.flat().forEach(n=>{if(n!=null&&n!==false)e.append(n)});return e};
const q=()=>$('#q').value.trim().toLowerCase();
const qtr=e=>'Q'+Math.ceil((+e.month.slice(5,7))/3);
const kindOk=codes=>st.kind==='ALL'||codes.some(c=>LB[c].kind===st.kind);
function cs(lab){const Q=q();return D.cases.filter(c=>(!lab||c.labs.includes(lab))&&(lab||kindOk(c.labs))&&(!st.or||c.kind===st.or)&&(!st.ev||c.status===st.ev)&&(!st.sap||(st.sap==='sap'?c.sap:!c.sap))&&(!Q||JSON.stringify([c.title,c.host,c.kind,c.join,c.expert_access,c.what_you_get,c.reach,c.sap_lens,c.agnostic_lens,c.labs.map(x=>LB[x].name)]).toLowerCase().includes(Q)))}
function evs(lab){const Q=q();return D.events.filter(e=>(!lab||e.labs.includes(lab))&&(lab||kindOk(e.labs))&&(!st.st||(st.st==='ok'?e.st==='confirmed':e.st!=='confirmed'))&&(!st.qt||qtr(e)===st.qt)&&(!Q||[e.name,e.city,e.country,e.org,e.why,e.exp,e.labs.map(c=>LB[c].name).join(' ')].join(' ').toLowerCase().includes(Q)))}
const stag=e=>el('span',{class:'tag '+(e.st==='confirmed'?'ok':'pend')},e.st==='confirmed'?'Dates confirmed':(e.st==='expected'?'Not yet dated':'Dates pending'));
const etag=c=>el('span',{class:'tag '+(c.status==='verified'?'ok':'pend')},D.evid[c.status]);
const draft=()=>D.draft?el('span',{class:'tag pend'},'Draft for Niladri\\'s review'):null;
function pen(txt){return el('div',{class:'pen'},el('b',{},'From the founder\\'s pen',draft()),txt,el('div',{style:'font-style:normal;font-size:12.5px;margin-top:8px;color:var(--muted)'},'Dr. Niladri Bihari Nayak · Founder, SuccessLabs Academy'))}
function bars(c){return el('div',{class:'bars'},...D.scores.flatMap(([k,l])=>[el('span',{},l),el('div',{class:'bar'},el('i',{style:'width:'+(c.scores[k]*20)+'%'})),el('span',{},String(c.scores[k]))]))}
function ccard(c){return el('div',{class:'card ic'},el('div',{class:'k'},etag(c),el('span',{class:'tag'},c.kind),c.sap?el('span',{class:'tag'},'SAP side'):null,...c.labs.map(x=>el('span',{class:'tag'},LB[x].name)),el('span',{class:'tag tot'},c.total+'/25')),el('b',{},c.title),el('div',{class:'m'},el('b',{},'Run by: '),c.host),el('div',{class:'m'},el('b',{},'How to join: '),c.join),el('div',{class:'m'},el('b',{},'How you reach experts: '),c.expert_access),el('div',{class:'m'},el('b',{},'What you get: '),c.what_you_get),el('div',{class:'m'},el('b',{},'Reach: '),c.reach),el('div',{class:'m'},el('b',{},'SAP lens: '),c.sap_lens),el('div',{class:'m'},el('b',{},'Product-agnostic lens: '),c.agnostic_lens),bars(c),el('a',{class:'src',href:c.url,target:'_blank',rel:'noopener'},'Source: '+c.source_publisher+' ↗'),el('div',{class:'m',style:'font-style:italic'},'Checked: '+c.checked))}
function ecard(e){return el('a',{class:'card',href:e.url,target:'_blank',rel:'noopener'},el('div',{class:'k'},stag(e),el('span',{class:'tag'},e.type),...e.labs.map(c=>el('span',{class:'tag'},LB[c].name))),el('b',{},e.name),el('div',{class:'m'},e.when+' · '+e.city+', '+e.country),el('div',{class:'m'},e.why),el('div',{class:'m'},'Connect: '+e.exp),el('div',{class:'m',style:'font-style:italic'},'Checked: '+e.checked))}
function go(v,lab){st.view=v;if(lab!==undefined)st.lab=lab;try{history.replaceState(null,'','#'+(v==='lab'&&st.lab?st.lab:v).toLowerCase())}catch(e){}render();window.scrollTo(0,0)}
function hero(badge,title,lead,tiles){return [el('span',{class:'badge'},badge),el('h1',{},title),el('p',{class:'lead'},lead),el('div',{class:'tiles'},tiles.map(([n,l])=>el('div',{class:'tile'},el('b',{},String(n)),el('span',{},l))))]}
function labBtn(l,i){const n=cs(l.code).length;const b=el('button',{class:'sl'+(st.view==='lab'&&st.lab===l.code?' on':'')},el('span',{class:'orb',style:`background:linear-gradient(135deg,${mixK(i*7%60)},${mixK(30+i*5%50)})`}),el('span',{},l.n+' · '+l.name,el('em',{},l.kind==='Sector'?'GICS '+l.gics:l.day)),el('small',{},n+' communities'));b.onclick=()=>go('lab',l.code);return b}
function chrome(){const p=$('#pills');p.replaceChildren();[['ALL','All labs'],['Sector','11 sector labs'],['Domain','7 domain labs']].forEach(([k,l])=>{const b=el('button',{class:'pill'+(st.kind===k?' on':'')},l);b.onclick=()=>{st.kind=k;render()};p.append(b)});
 const L=$('#left');L.replaceChildren();
 if(st.kind!=='Domain'){L.append(el('h6',{},'11 sector labs'));D.labs.filter(l=>l.kind==='Sector').forEach((l,i)=>L.append(labBtn(l,i)))}
 if(st.kind!=='Sector'){L.append(el('h6',{},'7 domain labs'));D.labs.filter(l=>l.kind==='Domain').forEach((l,i)=>L.append(labBtn(l,i+11)))}
 const R=$('#right');R.replaceChildren(el('h6',{},'Explore'));[['home','Overview'],['rules','Rule book'],['cases','Expert communities'],['score','Scorecard'],['radar','Expert voices'],['plays','Session playbooks'],['calendar','2027 calendar'],['events','All events'],['activities','Lab activities'],['pen','Founder\\'s pen'],['method','How we check']].forEach(([v,l])=>{const b=el('button',{class:'sl'+(st.view===v?' on':'')},el('span',{class:'orb'}),l);b.onclick=()=>go(v,null);R.append(b)});
 const sel=(id,lab,opts)=>[el('label',{for:id},lab),el('select',{id},...opts.map(([v,t])=>el('option',{value:v},t)))];
 const ors=[...new Set(D.cases.map(c=>c.kind))].sort();
 R.append(...sel('for','Community kind',[['','All kinds'],...ors.map(o=>[o,o])]),...sel('fsap','SAP or neutral',[['','Both'],['sap','SAP side only'],['neu','Vendor-neutral only']]),...sel('fev','Evidence',[['','All evidence'],['verified','Verified on source'],['partly-verified','Partly verified']]),...sel('fst','Event dates',[['','All events'],['ok','Dates confirmed'],['pend','Not yet confirmed']]),...sel('fqt','Quarter',[['','All of 2027'],['Q1','Q1 · Jan to Mar'],['Q2','Q2 · Apr to Jun'],['Q3','Q3 · Jul to Sep'],['Q4','Q4 · Oct to Dec']]));
 R.append(el('div',{class:'legend'},el('div',{},el('span',{class:'tag ok'},'Verified on source'),' source page read'),el('div',{},el('span',{class:'tag pend'},'Partly verified'),' a detail was not on the page we read')));
 [['for','or'],['fsap','sap'],['fev','ev'],['fst','st'],['fqt','qt']].forEach(([id,k])=>{const s=$('#'+id);s.value=st[k];s.onchange=e=>{st[k]=e.target.value;render()}})}
function vHome(){const m=$('#main');const ok=D.cases.filter(c=>c.status==='verified').length;
 m.append(...hero('SuperLabs '+D.lab.n+' · '+D.lab.name+' ('+D.lab.acr+')','No one becomes great alone.','Ask. Listen. Apply. Find the communities, mentors and practitioners who have walked the path before you, in every sector and enterprise function. Each community here is open to learners today, checked on its own page, scored for how much a learner gains, and shown with an SAP and a product-agnostic lens.',[[18,'labs'],[D.cases.length,'expert communities'],[ok,'verified on their page'],[D.events.length,'2027 events'],[D.voices.length,'expert voices']]));
 m.append(pen(D.pen));
 m.append(el('div',{class:'path'},...[['1 · Frame','Build a question bank','What you need to know'],['2 · Explore','Map your network','Communities and practitioners'],['3 · Create','Run an expert session','AMA, fireside or circle'],['4 · Validate','Apply one insight','In real work, with feedback'],['5 · Reflect','Give back','Share and thank']].map(([a,b,c])=>el('div',{class:'step'},el('i',{},a),el('b',{},b),el('span',{},c)))));
 m.append(el('h2',{},'The connection bar'),el('div',{class:'bar5'},D.bar.map(([t,d])=>el('div',{},el('b',{},t),d))));
 [['Sector','11 sector labs'],['Domain','7 domain labs']].filter(([k])=>st.kind==='ALL'||st.kind===k).forEach(([k,h],j)=>{m.append(el('h2',{},h));const g=el('div',{class:'dgrid'});D.labs.filter(l=>l.kind===k).forEach((l,i)=>{const b=el('button',{class:'dcard',style:`--c1:${mixK((i+j*11)*6%40)};--c2:${mixK(40+(i+j*11)*4%40)}`},el('small',{},l.n+' · '+(k==='Sector'?'GICS '+l.gics:l.day)),el('h3',{},l.name),el('p',{},l.question||l.desc),el('p',{style:'margin-top:8px;font-weight:700'},cs(l.code).length+' communities · '+evs(l.code).length+' events'));b.onclick=()=>go('lab',l.code);g.append(b)});m.append(g)});
 const top=[...D.cases].sort((a,b)=>b.total-a.total).slice(0,6);m.append(el('h2',{},'Highest scoring communities'),el('div',{class:'cols'},top.map(ccard)))}
function vLab(){const l=LB[st.lab],m=$('#main'),C=cs(l.code),E=evs(l.code);
 m.append(...hero(l.kind==='Sector'?l.n+' · GICS '+l.gics+' · '+l.code:'Domain lab · '+l.day,l.name+' lab',l.question||l.desc,[[C.length,'expert communities'],[C.filter(c=>c.status==='verified').length,'verified'],[E.length,'2027 events'],[D.acts.length,'lab activities']]));
 if(l.question&&l.desc)m.append(el('p',{class:'q32'},l.question));
 m.append(pen(l.pen));
 if(l.kind==='Sector')m.append(el('div',{class:'two'},el('div',{class:'list'},el('h3',{},'Who to meet'),el('ul',{},l.frontiers.map(t=>el('li',{},t)))),el('div',{class:'list'},el('h3',{},'Questions to ask'),el('ul',{},l.moves.map(t=>el('li',{},t))))));
 else m.append(el('div',{class:'three'},el('div',{class:'list'},el('h3',{},'Who to meet'),el('ul',{},l.signals.map(t=>el('li',{},t)))),el('div',{class:'list'},el('h3',{},'Connection experiences'),el('ul',{},l.experiences.map(t=>el('li',{},t)))),el('div',{class:'list'},el('h3',{},'Questions to ask'),el('ul',{},l.moves.map(t=>el('li',{},t))))));
 m.append(el('h2',{},'Expert communities'),C.length?el('div',{class:'cols'},C.map(ccard)):el('div',{class:'empty'},'No communities match these filters.'));
 m.append(el('h2',{},'2027 events to meet experts'),E.length?el('div',{class:'cols'},E.map(ecard)):el('div',{class:'empty'},'No events match these filters.'));
 m.append(el('h2',{},'Lab activities'),deck(l))}
function acards(l){return el('div',{class:'cols'},D.acts.map(([c,t,f,d,w,o])=>el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag P'},(l?l.code+'-':'')+c),el('span',{class:'tag'},f),el('span',{class:'tag'},d)),el('b',{},t),el('div',{class:'m'},w),l?el('div',{class:'m'},'Focus: '+(l.question||l.desc)):null,el('div',{class:'m'},'Output: '+o))))}
const SH={l:null,i:0,len:60,left:60,run:false,iv:null,music:true,ac:null,mus:null,ov:null};
const NA=D.acts.length;
function dbtn(t,f,dis,cls,lab){const b=el('button',{class:'dbtn'+(cls?' '+cls:''),type:'button'},t);if(lab)b.setAttribute('aria-label',lab);if(dis)b.disabled=true;b.onclick=f;return b}
function slide(l,i,big){const [c,t,f,d,w,o]=D.acts[i];return el('div',{class:'slide'+(big?' big':'')},el('div',{class:'k'},el('span',{class:'tag P'},(l?l.code+'-':'')+c),el('span',{class:'tag'},f),el('span',{class:'tag'},d)),el('h3',{},t),el('p',{},w),l?el('p',{},el('b',{},'Focus: '),l.question||l.desc):null,el('p',{},el('b',{},'Output: '),o))}
function deck(l){const box=el('div',{class:'deck',tabindex:'0','aria-label':'Lab activities, one at a time. Use the arrow keys to move.'});let i=0;
 const draw=()=>{box.replaceChildren(el('div',{class:'dhd'},el('span',{},'Activity '+(i+1)+' of '+NA),el('div',{class:'dots'},D.acts.map((a,j)=>{const b=el('button',{class:'dot'+(j===i?' on':''),type:'button','aria-label':'Activity '+(j+1)+': '+a[1]});b.onclick=()=>{i=j;draw()};return b}))),slide(l,i,false),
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
 ov.replaceChildren(el('div',{class:'shin'},el('div',{class:'stop'},el('span',{},(l?l.name+' lab':'Experts Connect')+' · Activity '+(SH.i+1)+' of '+NA),dbtn('✕ Close',closeShow,false,'','Close showcase')),slide(l,SH.i,true),
  el('div',{class:'trow'},ring,el('div',{class:'tmsg'},msg,el('small',{},'Keys: Space starts or pauses, M turns music on or off, arrows move, Esc closes.')),el('div',{class:'dctl',style:'margin-top:0'},dbtn(SH.run?'❚❚ Pause':(done?'↻ Start again':'▶ Start timer'),tToggle,false,'pri'),dbtn('Reset',()=>{tReset();drawShow()}),dbtn('Music: '+(SH.music?'on':'off'),()=>{SH.music=!SH.music;if(!SH.music)musicStop();else if(SH.run)musicStart();drawShow()}),sel)),
  el('div',{class:'dctl'},dbtn('◀ Previous',()=>moveShow(-1),SH.i===0),dbtn('Next ▶',()=>moveShow(1),SH.i===NA-1))));
 if(!ov.contains(document.activeElement))ov.focus()}
function vCases(){const m=$('#main'),C=cs();m.append(...hero('Expert communities','Every community in the explorer','Filter by lab kind in the header, or by community kind, SAP or vendor-neutral, and evidence on the right. Each card links to the page we read.',[[C.length,'shown'],[C.filter(c=>c.status==='verified').length,'verified'],[C.filter(c=>c.sap).length,'SAP side']]));m.append(C.length?el('div',{class:'cols'},C.map(ccard)):el('div',{class:'empty'},'No communities match.'))}
function vScore(){const m=$('#main'),C=cs().sort((a,b)=>b.total-a.total);m.append(...hero('Scorecard','Five lenses, 25 points','Our judgement for learning, not a ranking of organisations. Communities open only to member companies score lower on openness.',[[C.length,'communities']]));
 m.append(el('div',{class:'bar5'},D.scores.map(([k,l,d])=>el('div',{},el('b',{},l),d))));
 const t=el('table',{},el('thead',{},el('tr',{},...['Community','Labs',...D.scores.map(s=>s[1]),'Total','Evidence'].map(h=>el('th',{},h)))),el('tbody',{},C.map(c=>el('tr',{},el('td',{},el('a',{href:c.url,target:'_blank',rel:'noopener'},c.title),el('div',{style:'font-size:12px;color:var(--muted)'},c.host)),el('td',{},c.labs.map(x=>el('span',{class:'chip'},LB[x].name))),...D.scores.map(([k])=>el('td',{style:'text-align:center'},String(c.scores[k]))),el('td',{class:'tot',style:'text-align:center'},String(c.total)),el('td',{},etag(c))))));
 m.append(el('div',{class:'sc',style:'margin-top:12px'},t))}
function vRadar(){const m=$('#main'),Q=q();const V=D.voices.filter(v=>kindOk(v.labs.filter(c=>LB[c]))&&(!Q||JSON.stringify(v).toLowerCase().includes(Q)));m.append(...hero('Expert voices','Learn from experts before you meet them','Free insight from the Big 4, McKinsey, BCG and Bain, Gartner, IDC and Forrester, global forums, universities and SAP. Read one piece before an expert session and bring a question from it. Links go to the page we read; full research at some firms is for paying clients.',[[V.length,'sources'],[new Set(V.map(v=>v.type)).size,'kinds']]));
 [...new Set(V.map(v=>v.type))].forEach(k=>{const R=V.filter(v=>v.type===k);m.append(el('h2',{},k==='Strategy consultancy'?'McKinsey, BCG and Bain':k),el('div',{class:'cols'},R.map(v=>el('a',{class:'card',href:v.url,target:'_blank',rel:'noopener'},el('div',{class:'k'},el('span',{class:'tag'},v.type),...v.labs.filter(c=>LB[c]).slice(0,4).map(c=>el('span',{class:'tag'},LB[c].name))),el('b',{},v.source),el('div',{class:'m'},v.org),el('div',{class:'m'},v.offers),el('div',{class:'m'},'Follow: '+v.follow),el('div',{class:'m',style:'font-style:italic'},'Checked: '+v.checked)))))})}
function vPlays(){const m=$('#main');m.append(...hero('Session playbooks','Eight formats, eight expert sessions','The formats on the Experts Connect site, each run as a session that puts learners in front of practitioners. Every run sheet ends with something written down.',[[D.plays.length,'playbooks']]));
 m.append(el('div',{class:'cols'},D.plays.map(p=>el('div',{class:'card ic'},el('div',{class:'k'},el('span',{class:'tag P'},p.fmt),el('span',{class:'tag'},p.time),el('span',{class:'tag'},p.size)),el('b',{},p.session),el('div',{class:'m'},el('b',{},'Roles: '),p.roles),el('ol',{style:'margin:4px 0 4px 18px;font-size:13.5px'},p.steps.map(t=>el('li',{},t))),el('div',{class:'m'},el('b',{},'Output: '),p.output)))))}
function vRules(){const m=$('#main');m.append(...hero('Rule book','Eight rules for engaging with experts','The rules from the Experts Connect site, each with what it means in practice.',[[D.rules.length,'rules']]));
 m.append(el('div',{class:'cols'},D.rules.map(([t,d],i)=>el('div',{class:'card'},el('div',{class:'k'},el('span',{class:'tag P'},'Rule '+(i+1)+' of '+D.rules.length)),el('b',{},t),el('div',{class:'m'},d)))))}
function vCal(){const m=$('#main'),E=evs();m.append(...hero('2027 calendar','A year of rooms full of experts','Solid cards have dates confirmed on the organiser\\'s own site; dashed cards show the usual month only. Use Calendar in the header to add every dated event.',[[E.length,'events'],[E.filter(e=>e.st==='confirmed').length,'confirmed'],[new Set(E.map(e=>e.country)).size,'countries']]));
 const g=el('div',{class:'cal'});MON.forEach((mo,i)=>{const mm='2027-'+String(i+1).padStart(2,'0');const list=E.filter(e=>e.month===mm);g.append(el('div',{class:'mon'},el('h3',{},el('span',{},mo+' 2027'),el('span',{},String(list.length))),...list.map(e=>el('a',{class:'ev'+(e.st==='confirmed'?'':' pend'),href:e.url,target:'_blank',rel:'noopener',title:e.why},e.name,el('small',{},e.when.replace(' 2027','')+' · '+e.city+' · '+e.labs.map(c=>LB[c].name).join(', '))))))});m.append(g)}
function vEvents(){const m=$('#main'),E=evs();m.append(...hero('All events','Every 2027 event in the explorer','Search, filter by lab kind in the header, or by date status and quarter on the right.',[[E.length,'events shown']]));
 const t=el('table',{},el('thead',{},el('tr',{},...['Dates','Event','Labs','Where','Status'].map(h=>el('th',{},h)))),el('tbody',{},E.map(e=>el('tr',{},el('td',{style:'white-space:nowrap'},e.when),el('td',{},el('a',{href:e.url,target:'_blank',rel:'noopener'},e.name),el('div',{style:'font-size:12px;color:var(--muted)'},e.why),el('div',{style:'font-size:12px;color:var(--muted)'},'Connect: '+e.exp)),el('td',{},e.labs.map(c=>el('span',{class:'chip'},LB[c].name))),el('td',{},e.city+', '+e.country),el('td',{},stag(e))))));
 m.append(E.length?el('div',{class:'sc'},t):el('div',{class:'empty'},'No events match.'))}
function vActs(){const m=$('#main');m.append(...hero('Lab activities','Five steps, eighteen labs','The Experts Connect loop: frame your questions, map your network, run an expert session, apply one insight, and give back. Open any activity to show it one at a time, with a thinking timer and music for note-making.',[[D.acts.length,'activity types'],[D.acts.length*18,'lab activities']]));
 m.append(deck(null),el('h2',{},'Pick a lab'));const g=el('div',{class:'cols'});D.labs.filter(l=>kindOk([l.code])).forEach(l=>{const b=el('button',{class:'card',style:'text-align:left'},el('div',{class:'k'},el('span',{class:'tag P'},l.code),el('span',{class:'tag'},l.kind)),el('b',{},l.name),el('div',{class:'m'},l.question||l.desc));b.onclick=()=>go('lab',l.code);g.append(b)});m.append(g)}
function vPen(){const m=$('#main');m.append(...hero('From the founder\\'s pen','Why each lab matters to me','A short note from Dr. Niladri Bihari Nayak in every lab.',[[D.labs.length+1,'notes']]));m.append(pen(D.pen));D.labs.filter(l=>kindOk([l.code])).forEach(l=>{const h=el('button',{class:'sl',style:'margin-top:14px'},el('span',{class:'orb'}),l.name+' lab →');h.onclick=()=>go('lab',l.code);m.append(h,pen(l.pen))})}
function vMethod(){const m=$('#main');m.append(...hero('How we check','Evidence first','What makes a community count, and how we read the sources.',[[D.cases.length,'communities'],[D.events.length,'events']]));
 m.append(el('div',{class:'list'},el('ul',{},[
  'Every community must be open to learners today, run by a named organisation and active, with its own public page.',
  'For each community, voice and event we opened the organisation\\'s own page in December 2026 and kept only what that page states.',
  'Verified on source: the page confirms how to join and what members get. Partly verified: a detail such as price, size or activity was not on the page.',
  'Prices appear only where the page states them. Memberships open only to companies score lower on openness.',
  'We name organisations, never private individuals. An expert is named only where their own public page names them.',
  'Event dates were read on each organiser\\'s own site. Events change: check the official site before you book travel.',
  'SAP and other platform names are lenses with examples. They are not endorsements or claims of partnership.',
  'Scores and lab profiles are our judgement for learning and discussion.'].map(t=>el('li',{},t)))))}
function render(){const m=$('#main');m.replaceChildren();m.style.animation='none';void m.offsetWidth;m.style.animation='';chrome();
 const v=st.view;if(v==='lab'&&st.lab)vLab();else if(v==='cases')vCases();else if(v==='score')vScore();else if(v==='radar')vRadar();else if(v==='plays')vPlays();else if(v==='rules')vRules();else if(v==='calendar')vCal();else if(v==='events')vEvents();else if(v==='activities')vActs();else if(v==='pen')vPen();else if(v==='method')vMethod();else{st.view='home';vHome()}}
$('#home').onclick=()=>{st.kind='ALL';go('home',null)};
$('#q').addEventListener('input',()=>{if(q()&&!['cases','events','calendar','lab','radar','score'].includes(st.view))st.view='cases';render()});
$('#theme').onclick=()=>{document.body.classList.toggle('light')};
const VIEWS=['home','rules','cases','score','radar','plays','calendar','events','activities','pen','method'];
function fromHash(first){const h=location.hash.slice(1).toLowerCase();const c=Object.keys(LB).find(k=>k.toLowerCase()===h);if(c){st.lab=c;st.view='lab'}else if(VIEWS.includes(h))st.view=h;else if(!first)return;render();if(!first)window.scrollTo(0,0)}
fromHash(true);
window.addEventListener('hashchange',()=>fromHash(false));
/* Page colours: Rose & Magenta by default (close to the Experts Connect site), or any ColorsLab-108 studio gradient (nbnayak88/ColorsLab-108, data/palettes.json). */
__CL__
__PAL__</script><script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>
</body></html>
"""
data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = (HTML.replace("__CSS__", CSS).replace("__EXTRA__", EXTRA_CSS).replace("__LOGO__", LOGO).replace("__TAG__", LAB["tagline"])
        .replace("__CL__", CLJS).replace("__PAL__", PALJS).replace("__DATA__", data_json))
(ROOT / "index.html").write_text(page, encoding="utf-8")

# ---------- sheets.html (same template as sap-explorer/sheets.html) ----------
src = (REPO / "sap-explorer" / "tools" / "build-sheet-view.py").read_text(encoding="utf-8")
tpl = re.search(r'HTML = r"""(.*?)"""', src, re.S).group(1)
swaps = [
 ("<title>Learn → Prove Explorer · Online sheets · SuccessLabs Academy</title>", "<title>Experts Connect Explorer · Online sheets · SuccessLabs Academy</title>"),
 ("Online view of the SAP Learn → Prove Explorer workbook: streams, SAP courses, learning journeys and certifications.", "Online view of the Experts Connect Explorer workbook: labs, expert communities, scorecard, 2027 events, session playbooks, activities and expert voices."),
 ("<b>Learn → Prove</b>", "<b>Experts Connect</b>"),
 ('href="data/sap-learn-prove-explorer.xlsx" download="sap-learn-prove-explorer.xlsx"', 'href="data/experts-connect-2027.xlsx" download="experts-connect-2027.xlsx"'),
 ("The same five sheets as the Excel file.", "The same sheets as the Excel file."),
 ("Data from the SAP Learning catalog. Confirm the current exam version with SAP before booking an exam.", "Sources and event dates were read in December 2026. Check the source or the official site before you rely on a figure or book travel."),
 ("'SAP Learn → Prove Explorer'", "'Experts Connect Explorer'"),
 ("text:'Open on SAP Learning ↗'", "text:'Open ↗'"),
 ("if(h==='Review status'&&v)return $('td',{},$('span',{class:'tag '+(v==='Page checked'?'t-ok':'t-pend'),text:v}));",
  "if((h==='Date status'||h==='Evidence status')&&v)return $('td',{},$('span',{class:'tag '+(v==='Dates confirmed'||v==='Verified on source'?'t-ok':'t-pend'),text:v}));"),
 ("show(start?start.name:'Streams',false)", "show(start?start.name:'Expert communities',false)"),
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

print(f"{len(cases)} communities ({sum(c['status']=='verified' for c in cases)} verified), {len(events)} events "
      f"({sum(e['st']=='confirmed' for e in events)} confirmed), {len(LABS)} labs, index {len(page)//1024} KB")
