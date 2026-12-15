# -*- coding: utf-8 -*-
"""Builds the Pathshala Reborn (CAP-EDU01) BootCamp: data, spec, workbooks and Coach and Student page sets.
Run: python3 build_edu.py   (re-runnable; writes ../site and ../data/out)"""
import csv, glob, html, io, json, os, re, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(__file__))
import edu_content as C
import flywheel as FW

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.environ.get("EDU_SITE") or os.path.join(os.path.dirname(os.path.dirname(ROOT)), "citizen-architecture-program", "cap-edu01-pathshala-reborn")
E = lambda s: html.escape(str(s), quote=True)
M = C.META
CODE = M["case_code"]

# ---------------------------------------------------------------- data
ORDER = [("Students", ["students-A", "students-B", "students-C", "students-D", "students-E"], "ST"),
         ("Parents", ["parents"], "PA"), ("Teachers", ["teachers"], "TE"), ("Academic Admin", ["admin"], "AD"),
         ("Education Officers", ["officers"], "OF"), ("Ecosystem", ["ecosystem"], "EC")]
PERS = {p[0]: dict(id=p[0], name=p[1], role=p[2], group=p[3]) for p in C.PERSONAS}
REQS = []
for g, files, gc in ORDER:
    n = 0
    for f in files:
        for line in open(os.path.join(ROOT, "data", "req-parts", f + ".jsonl"), encoding="utf-8"):
            r = json.loads(line)
            assert r["group"] == g, (f, r["group"])
            assert r["persona_id"] in PERS, r["persona_id"]
            n += 1
            r["draft_id"] = r.pop("id")
            r["id"] = "%s-%s-%03d" % (CODE, gc, n)
            REQS.append(r)
assert len(REQS) == len({r["requirement"] for r in REQS})
PILLAR = {t: p for p, ts in C.PILLAR_OF_THEME.items() for t in ts}
for r in REQS: r["pillar"] = PILLAR[r["theme"]]
PCOUNT = {p[0]: sum(1 for r in REQS if r["pillar"] == p[0]) for p in C.NINE_P}

# AI use-case links (priority order, specific first)
UCKEY = [("11", ["merger", "merge", "consolidat", "rationalis", "school mapping"]),
         ("04", ["odia-english", "odia and english", "spoken english", "bilingual", "bridge period", "word wall", "english day"]),
         ("03", ["fln", "foundational", "reading", "read aloud", "literacy", "numeracy", "nipun"]),
         ("08", ["meal", "poshan", "nutrition", "rbsk", "health screening", "anaemia", "hygiene"]),
         ("01", ["early warning", "early-warning", "dropout", "drop out", "absent", "absence", "attendance", "migrat"]),
         ("12", ["grievance", "complaint", "social audit", "feedback", "survey"]),
         ("10", ["career", "stream", "iti", "vocational", "scholarship", "future of work", "internship", "employer", "employab", "job"]),
         ("05", ["ai tutor", "chatbot", "generative ai", "artificial intelligence", "ai tool", "ai literacy", "homework"]),
         ("02", ["voice", "whatsapp", "sms", "phone call", "ivr"]),
         ("09", ["enrol", "admission", "open day", "reputation", "campaign", "private school"]),
         ("07", ["udise", "apaar", "data entry", "paperwork", "register", "non-teaching", "returns", "data return"]),
         ("06", ["lesson plan", "worksheet", "pedagog", "remedial", "teaching-learning material", "tlm", "lesson"])]
UC = {u[0]: dict(id="AIU-%s-%s" % (CODE, u[0]), n=u[0], name=u[1], personas=u[2], problem=u[3], role=u[4], autonomy=u[5], human=u[6], kpi=u[8], reqs=[]) for u in C.USECASES}
for r in REQS:
    txt = (r["requirement"] + " " + r["theme"]).lower()
    r["uc"] = ""
    for n, keys in UCKEY:
        if any(re.search(r"\b" + re.escape(k) + (r"\b" if len(k) <= 4 else ""), txt) for k in keys):
            r["uc"] = UC[n]["id"]; UC[n]["reqs"].append(r["id"]); break

# stories and tests
def lc(s):
    return s[:1].lower() + s[1:] if s and not s[:2].isupper() else s
STORIES, TESTS = [], []
VERIFY_STEPS = {
    "Inspection": ["Visit the school or office named in the requirement with the SMC member or CRCC.", "Inspect the record, notice, register or artefact the requirement names.", "Compare what you see with each element of the requirement and note gaps."],
    "Test": ["Prepare a realistic case (a child, a parent message or a record) for the requirement.", "Run the process end to end with the named owner.", "Record the timing and result against the requirement."],
    "Walkthrough": ["Ask the owner to walk through the process step by step, using a real recent example.", "Ask the persona who benefits to describe the same example.", "Note where the two accounts differ."],
    "Demonstration": ["Ask the owner to show the process or tool working with sample data.", "Check that the persona can complete the step without help.", "Record any step that needed a workaround."],
    "Analysis": ["Collect the data the requirement relies on for the last term.", "Compute the measure the outcome names.", "Compare the result with the baseline and the target."],
}
for i, r in enumerate(REQS, 1):
    p = PERS[r["persona_id"]]
    sid, tid = "US-%s-%04d" % (CODE, i), "TC-%s-%04d" % (CODE, i)
    r["story"], r["test"] = sid, tid
    STORIES.append(dict(id=sid, req=r["id"], persona=p["id"], title=r["theme"] + ": " + r["stage"].split(" ", 1)[1],
        story="As %s (%s), I need this to be true: %s So that: %s" % (p["name"], p["role"], r["requirement"], r["outcome"]),
        given="Given %s at the %s stage" % (M["company"], r["stage"].split(" ", 1)[1]),
        when="When the %s check is run with the named owner" % r["verify"].lower(),
        then="Then " + lc(r["outcome"]), priority=r["priority"]))
    TESTS.append(dict(id=tid, story=sid, req=r["id"], method=r["verify"], scenario=r["scenario"],
        objective="Confirm %s is met for %s." % (r["id"], p["name"]), steps=VERIFY_STEPS[r["verify"]],
        expected="The requirement holds as written, and evidence shows: " + lc(r["outcome"])))
CROSS = [("Child data privacy", "Collect, store and share children's data only with recorded parental consent, in line with the Digital Personal Data Protection Act 2023 and its rules.", "Every app, form and partner that touches child data has a consent record; no partner holds child data without a signed agreement."),
         ("Odia and English availability", "Every notice, form and AI tool used with families works in Odia, with an English copy where it helps.", "A sample of 10 notices and 3 tools is available in Odia, with English copies where needed."),
         ("Accessibility", "Every learning and communication channel is usable by children and parents with disabilities, including low vision and low literacy.", "A child with low vision and a parent with low literacy complete three key tasks without help."),
         ("Crisis continuity", "Learning, meals and contact with families continue during cyclones, floods, heat waves and epidemics.", "In a tabletop exercise, every child gets a take-home pack and a voice contact within 3 days of closure."),
         ("AI safety", "Every AI use with children keeps a named human accountable, blocks harmful content and does not give graded answers.", "Usage logs are reviewed weekly; no unsafe or answer-only output is found in a sample of 50 sessions."),
         ("Grievance closure", "Every complaint from any stakeholder gets an owner, a reply and a closing date.", "All grievances in the last term were acknowledged within 7 days and 90% closed on time.")]
for j, (name, obj, exp) in enumerate(CROSS, 1):
    TESTS.append(dict(id="TC-%s-%04d" % (CODE, len(REQS) + j), story="Cross-cutting", req="All groups", method="Analysis", scenario="Cross-cutting",
                      objective="%s: %s" % (name, obj), steps=["Pick a sample across all six groups.", "Check the rule against records and with the people involved.", "Record every exception with an owner and a date."], expected=exp))

# prompts and skills
PROMPTS = []
for n in sorted(C.PROMPT_TASKS):
    for k, (pid, title, ask) in enumerate(C.PROMPT_TASKS[n], 1):
        pr = dict(id="PR-%s-%03d" % (CODE, len(PROMPTS) + 1), uc=UC[n]["id"], persona=pid, title=title,
                  prompt="You are helping %s (%s) at %s, a fictional government school cluster in Odisha. %s Write in simple words; use Odia if asked. Do not name or describe any real child. Mark anything you are unsure of." % (PERS[pid]["name"], PERS[pid]["role"], M["company"], ask),
                  guard="Human check: %s" % UC[n]["human"])
        PROMPTS.append(pr)
SKILLS = []
for n in sorted(UC):
    u = UC[n]
    SKILLS.append(dict(id="SK-%s-%s" % (CODE, n), uc=u["id"], name=u["name"], slug=re.sub(r"[^a-z0-9]+", "-", u["name"].lower()).strip("-"), desc=u["role"], human=u["human"], autonomy=u["autonomy"], kpi=u["kpi"]))
for n, name, desc in C.UTILITY_SKILLS:
    SKILLS.append(dict(id="SK-%s-%s" % (CODE, n), uc="Utility", name=name, slug=re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"), desc=desc, human="The citizen architect reviews every output before sharing it.", autonomy="L1 assist", kpi=""))
def skill_md(s):
    u = next((x for x in UC.values() if x["id"] == s["uc"]), None)
    reqs = ", ".join(u["reqs"][:12]) + (" and %d more" % (len(u["reqs"]) - 12) if u and len(u["reqs"]) > 12 else "") if u else "Any"
    return ("---\nname: %s\ndescription: %s Use for the Pathshala Reborn (CAP-EDU01) bootcamp, %s. Illustrative.\n---\n\n# %s (%s)\n\n"
            "## Purpose\n%s\n\n## Autonomy\n%s. %s\n\n## Inputs\n- School records or notes provided by the user (no real child names in training).\n- The relevant requirements: %s\n\n"
            "## Steps\n1. Restate the task and the persona it serves.\n2. Ask for any missing facts; never invent a child's data.\n3. Produce the output in simple English, and in Odia if asked.\n4. List what a human must check before use.\n\n"
            "## Guardrails\n- Child data only with parental consent (DPDP Act 2023).\n- No ranking or public labelling of children.\n- A named human decides; the skill only assists or recommends.\n\n"
            "## Measure\n%s\n" % (s["slug"], s["desc"], M["company"], s["name"], s["id"], s["desc"], s["autonomy"], s["human"], reqs, s["kpi"] or "Time saved and quality of output, as judged by the reviewer."))

# ---------------------------------------------------------------- spec + check
def spec(coach=True):
    d = dict(meta=dict(case_code=CODE, code=M["code"], name=M["name"], company=M["company"], sector=M["sector"], synthetic=True, label="Illustrative", set="coach" if coach else "student"),
             personas=list(PERS.values()), requirements=[{k: r[k] for k in ("id", "group", "persona_id", "lens", "stage", "theme", "pillar", "type", "requirement", "outcome", "priority", "verify", "scenario", "uc", "story", "test")} for r in REQS],
             stories=STORIES, tests=[{k: v for k, v in t.items() if coach or k != "expected"} for t in TESTS],
             usecases=list(UC.values()), prompts=PROMPTS, skills=[{k: v for k, v in s.items()} for s in SKILLS])
    return d
def spec_check(d):
    errs = []
    ids = [r["id"] for r in d["requirements"]] + [s["id"] for s in d["stories"]] + [t["id"] for t in d["tests"]] + [u["id"] for u in d["usecases"]] + [p["id"] for p in d["prompts"]] + [s["id"] for s in d["skills"]]
    if len(ids) != len(set(ids)): errs.append("duplicate ids")
    have = {r["persona_id"] for r in d["requirements"]}
    errs += ["persona without requirement: " + p["id"] for p in d["personas"] if p["id"] not in have]
    errs += ["use case without requirements: " + u["id"] for u in d["usecases"] if len(u["reqs"]) < 5]
    sids = {s["id"] for s in d["stories"]}; tids = {t["id"] for t in d["tests"]}
    errs += ["broken chain " + r["id"] for r in d["requirements"] if r["story"] not in sids or r["test"] not in tids]
    ucids = {u["id"] for u in d["usecases"]}
    errs += ["prompt to unknown use case " + p["id"] for p in d["prompts"] if p["uc"] not in ucids]
    return errs

# ---------------------------------------------------------------- page shell
HEAD = open(os.path.join(HERE, "ref-head.html"), encoding="utf-8").read()
HEAD = re.sub(r"<title>.*?</title>", "<title>%s</title>", HEAD, flags=re.S)
HEAD = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">', HEAD)
assert HEAD.count("%s") == 2
HEAD = HEAD.replace("%", "%%").replace("%%s", "%s")
EXTRA = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;600;700&family=Noto+Sans+Oriya:wght@400;600&display=swap">'
         '<style id="sla-comfortaa">body,button,input,select,textarea,table,h1,h2,h3,.btn,.card{font-family:Comfortaa,system-ui,sans-serif!important}'
         '.sla-coach{border-left:4px solid #C6EE74;background:#F9FCF2;padding:8px 12px;border-radius:8px}.sla-coach b{color:#2E5A12}'
         '.sla-set{display:inline-block;padding:2px 10px;border-radius:99px;background:#C6EE74;color:#0B0B0B;font-size:12px;margin-left:6px}'
         '.req-tools{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.req-tools select,.req-tools input{max-width:100%;padding:6px 8px;border-radius:8px;border:1px solid #9bb98a}'
         '.od,[lang=or]{font-family:"Noto Sans Oriya","Noto Sans Odia",sans-serif!important;line-height:1.6}.od{display:block;font-size:.95em;color:#2E5A12;margin-top:2px}.sla-soft4 .od{color:#fff;font-weight:600}@media print{.sla-soft4 .od{color:#000}}h1 .od{font-size:.55em;margin-top:6px}'
         'table td,table th{vertical-align:top}.mini{font-size:12px;color:#2E5A12}'
         '@media(max-width:600px){.req-tools select,.req-tools input{width:100%}}</style>')
def head(title, desc):
    srch = '<meta name="claude:search" content="A SuccessLabs Academy learning BootCamp page about turning around a fictional government school cluster in Odisha, India. Learners read the case, filter more than a thousand requirements by stakeholder group, and open workbooks, AI prompts and skills. Green and white course pages with numbered sections.">'
    return (HEAD % (E(title), E(desc))).replace("</title>", "</title>" + srch, 1).replace("</head>", EXTRA + "</head>")

D_EDU = C.EDU_DOMAIN
def verse_p(off):
    s = D_EDU["shlokas"][off % len(D_EDU["shlokas"])]
    return '<p class="sla-verse" data-off="%d" aria-label="Sanskrit verse of the day"><b lang="sa">%s</b><span>%s (%s)</span></p>' % (off, E(s[0]), E(s[2]), E(s[1]))
def soft4():
    i, a, v, g = D_EDU["ritual"]
    od = lambda t: '%s<span class="od" lang="or">%s</span>' % (E(t), E(C.ODIA[t]))
    return '<div class="sla-soft4"><div><b>Intention</b>%s</div><div><b>Affirmation</b>%s</div><div><b>Visualization</b>%s</div><div><b>Gratitude</b>%s</div></div>' % tuple(map(od, (i, a, v, g)))
DQ = dict(l="Education · Citizen architecture · ଶିକ୍ଷା", s=D_EDU["day_sector"], t=D_EDU["day_topic"], so=[C.ODIA[x] for x in D_EDU["day_sector"]], to=[C.ODIA[x] for x in D_EDU["day_topic"]])
SCRIPTS = ('<script id="sla-day-quote">(function(){var D=' + json.dumps(DQ, ensure_ascii=False) + ',el=document.querySelector(".sla-hq"),last;if(!el)return;function show(){var n=new Date(),d=Math.floor(Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())/864e5);if(d===last)return;last=d;var h=document.createElement("small"),q=document.createElement("span"),a=document.createElement("span");q.className="q";a.className="a";h.textContent=D.l+" · Quote for "+n.toLocaleDateString(undefined,{day:"numeric",month:"short"});var body="“"+D.s[d%D.s.length]+" "+D.t[d%D.t.length]+"” — Dr. Niladri Bihari Nayak, Founder and Enterprise Architect, SuccessLabs Academy";q.textContent=body;var o=document.createElement("span");o.className="od";o.lang="or";o.textContent=D.so[d%D.so.length]+" "+D.to[d%D.to.length];body+="\\n"+o.textContent;'
           'function btn(t,f){var b=document.createElement("button");b.type="button";b.textContent=t;b.onclick=function(){f(b,t)};a.appendChild(b)}function say(b,t,m){b.textContent=m;setTimeout(function(){b.textContent=t},1600)}'
           'function copy(b,t){function old(){var x=document.createElement("textarea");x.value=body;document.body.appendChild(x);x.select();var ok=false;try{ok=document.execCommand("copy")}catch(e){}x.remove();say(b,t,ok?"Copied":"Select and copy")}navigator.clipboard?navigator.clipboard.writeText(body).then(function(){say(b,t,"Copied")},old):old()}'
           'btn("Copy",copy);btn("Share",function(b,t){if(navigator.share)navigator.share({text:body,url:location.href}).catch(function(){});else window.open("https://wa.me/?text="+encodeURIComponent(body+" "+location.href),"_blank","noopener")});el.replaceChildren(h,q,o,a)}show();setInterval(show,60000);document.addEventListener("visibilitychange",show)})();</script>'
           '<style id="sla-secfold-css">.sla-sec{padding-top:12px!important;padding-bottom:12px!important;margin-top:10px!important;margin-bottom:0!important}.sla-sec>details>summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:10px}.sla-sec>details>summary::-webkit-details-marker{display:none}.sla-sec>details>summary::before{content:"\\25B6";font-size:12px;color:#2E5A12;transition:transform .15s}.sla-sec>details[open]>summary::before{transform:rotate(90deg)}.sla-sec>details>summary h2{margin:0!important;padding:0!important;font-size:19px!important;line-height:1.4}.sla-sec>details[open]>summary{margin-bottom:10px}.sla-all{display:block;margin:14px 0 0 auto;font:600 12.5px Comfortaa,system-ui,sans-serif;color:#0B0B0B;background:#C6EE74;border:0;border-radius:99px;padding:6px 14px;cursor:pointer}</style>'
           '<script id="sla-secfold">(function(){var list=[];document.querySelectorAll("section.article,section.lab").forEach(function(s){if(s.id==="resources")return;var h=s.querySelector(":scope>h2");if(!h)return;var d=document.createElement("details"),m=document.createElement("summary");while(s.firstChild)d.appendChild(s.firstChild);m.appendChild(h);d.insertBefore(m,d.firstChild);s.appendChild(d);s.classList.add("sla-sec");list.push(d)});'
           'if(!list.length)return;var b=document.createElement("button");b.type="button";b.className="sla-all";b.textContent="Expand all sections";b.onclick=function(){var o=list.some(function(d){return !d.open});list.forEach(function(d){d.open=o});b.textContent=o?"Collapse all sections":"Expand all sections"};var first=list[0].parentNode;first.parentNode.insertBefore(b,first);'
           'function reveal(hash){var t;try{t=document.getElementById(decodeURIComponent(hash.slice(1)))}catch(e){return}if(!t)return;list.forEach(function(d){if(d.parentNode===t||d.contains(t))d.open=true});t.scrollIntoView()}'
           'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(\'a[href^="#"]\');if(a&&a.hash)setTimeout(function(){reveal(a.hash)},0)});window.addEventListener("hashchange",function(){reveal(location.hash)});if(location.hash)reveal(location.hash);window.addEventListener("beforeprint",function(){list.forEach(function(d){d.open=true})})})();</script>'
           '<script id="sla-verse-js">(function(){var S=' + json.dumps([[a, c, b] for a, b, c in D_EDU["shlokas"]], ensure_ascii=False) + ';var d=Math.floor((Date.now()+19800000)/864e5);document.querySelectorAll(".sla-verse").forEach(function(p){var x=S[(d+(+p.dataset.off||0))%S.length];p.querySelector("b").textContent=x[0];p.querySelector("span").textContent=x[1]+" ("+x[2]+")"})})();</script>')
FOOTER_FINE = '<p class="sla-fine">%s</p>' % E(M["footer"])

def page(title, desc, ev, body, logo, off, extra_js=""):
    hdr = ('<a class="skip" href="#main">Skip to content</a><div class="wrap"><header><img src="%s" alt="SuccessLabs Academy logo" width="54" height="54" style="border-radius:50%%">'
           '<div><span>SuccessLabs Academy · Architecting Experiences for a Better World</span><div class="ev">%s</div></div><p class="sla-hq">“%s” — %s<span class="od" lang="or">%s</span></p></header>') % (logo, E(ev), E(D_EDU["day_sector"][0]), E(C.FN), E(C.ODIA[D_EDU["day_sector"][0]]))
    ftr = "<footer>" + verse_p(off) + soft4() + FOOTER_FINE + "</footer></div>"
    return head(title, desc) + "<body>" + hdr + '<main id="main">' + body + "</main>" + ftr + extra_js + SCRIPTS + "</body></html>"

def sec(n, sid, title, inner):
    return ('<section class="article" id="%s"><h2><span class="sla-num" aria-hidden="true">%02d</span><span class="sr-only">Section %02d: </span>%s</h2>%s</section>' % (sid, n, n, E(title), inner))
def table(cols, rows, raw=False, cls=""):
    th = "".join('<th scope="col">%s</th>' % E(c) for c in cols)
    tb = "".join("<tr>" + "".join("<td>%s</td>" % (c if raw else E(c)) for c in r) + "</tr>" for r in rows)
    return '<div class="scroll"><table%s><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (' class="%s"' % cls if cls else "", th, tb)
def ext(url, text):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (E(url), E(text))

# ---------------------------------------------------------------- case page
NAV = [("context", "Enterprise Context", "OmniVidya At A Glance", "The fictional school cluster, the real Odisha signals and the six stakeholder groups."),
       ("elim5", "ELIM5", "ELIM5 · Explain Like I'm 5: " + C.ELIM5["title"], "The whole case as a short neighbourhood story."),
       ("architecture", "Architecture", "Citizen Education Architecture", "Listen to measure: the flow, the capabilities and the enterprise lenses."),
       ("9p4v", "9P4V Framework", "From Vision To Venture", "Nine pillars and four value drivers from the founder's SSBM Geneva doctoral research."),
       ("story", "Story", C.STORY["title"], "A merger letter, an alumni offer and a chatbot on a father's phone."),
       ("fitgap", "Fit-Gap", "Decisions And Tabletop Tests", "Where existing schemes fit, the gaps, and T1 to T3."),
       ("requirements", "Requirements", "%d Business Requirements" % len(REQS), "By group, persona, journey stage, priority and scenario, with a CSV download."),
       ("business-case", "Business Case", "Why Turning One School Around Matters", "Fictional baselines and targets, with real-world benchmarks."),
       ("delivery-pack", "Delivery Pack", "Stories, Tests, AI Use Cases, Turnaround Plan", "%d stories, %d tests, 12 AI use cases, a 90-day plan and RAID." % (len(STORIES), len(TESTS))),
       ("resources", "Online Resources", "Workbook, AI Prompts, AI Skills", "Open the workbook, prompt codex and skill library online, or download them."),
       ("lime12", "LIME 12", "Where This Sits In LIME 12", "A special cross-domain sector mapped to the architecture streams."),
       ("levels", "BootCamp Levels", "Foundation To Ultimate", "From citizen builder to district decision maker."),
       ("next", "Where This Continues", "Next Steps By Level", "What to do after this case at each level."),
       ("sources", "Sources", "Sources And Currency", "Public sources for every real-world fact on this page.")]

def case_page(coach):
    S = "Coach set" if coach else "Student set"
    hero = ('<section class="hero"><h1>%s<br><em>BootCamp | %s | %s | Citizen Architecture Program</em></h1>'
            '<p>%s. Government schools in Odisha are losing children to low-fee private schools while AI changes how every child learns. Act as a citizen education architect: treat students and parents as customers (CX), teachers as employees (HCM), and design a turnaround that families choose with pride.</p><div class="ctas">' % (E(M["name"]), M["code"], E(M["tagline"]), E(M["full_title"])))
    cls = ["b1", "b1", "b1", "b2", "b1", "b2", "b4", "b3", "b4", "b4", "b4", "b1 sla-lvbtn", "b4", "b4"]
    hero += "".join('<a class="btn %s" href="#%s"><span class="sla-cn">%02d.</span> %s</a>' % (cls[i], n[0], i + 1, E(n[1] if n[0] not in ("requirements",) else "%d Requirements" % len(REQS))) for i, n in enumerate(NAV))
    hero += '</div><div class="tags">' + "".join("<span>%s</span>" % E(t) for t in [S, "Education: special cross-domain sector", "Odisha, India (fictional cluster)", "%d requirements" % len(REQS), "54 personas in 6 groups", "10 journey stages", "12 AI use cases", "3 tabletop tests", "Illustrative"]) + "</div></section>"
    grid = '<div class="grid">' + "".join('<a class="card" href="#%s"><span class="k"><span class="sla-cn">%02d.</span> %s</span><b>%s</b><small>%s</small><span class="go">Explore →</span></a>' % (n[0], i + 1, E(n[1]), E(n[2]), E(n[3])) for i, n in enumerate(NAV)) + "</div>"
    body = hero + grid
    # 01 context
    gc = {g: 0 for g in [x[1] for x in C.GROUPS]}
    for r in REQS: gc[r["group"]] += 1
    inner = ('<p class="lead">%s is a fictional cluster built to mirror what is happening in many Odisha towns and villages: falling enrolment, a new low-fee private school nearby, teacher vacancies and AI arriving on parents\' phones.</p>' % E(M["company"]))
    inner += table(["Attribute", "Baseline"], C.CONTEXT_ROWS)
    inner += '<h3>Six Stakeholder Groups, Read Through Enterprise Lenses</h3>' + table(["Group", "Enterprise lens", "Why this lens", "Personas", "Requirements"], [(g[1], g[2], g[3], g[4], gc[g[1]]) for g in C.GROUPS])
    inner += '<h3>Ten Journey Stages</h3>' + table(["Stage", "Students and parents (CX)", "Teachers (HCM)"], [(s,) + C.STAGE_LENS[s] for s in C.STAGES])
    inner += '<p class="note">The school, its people and its figures are fictional. Rows marked Real-world signal carry public sources, listed in Sources. Education is not one of the 11 GICS-based sectors in this program, so it is treated as a special cross-domain sector.</p>'
    body += sec(1, "context", "Enterprise Context", inner)
    # 02 elim5
    e5 = C.ELIM5
    inner = '<p class="lead">The whole case as a story you can read aloud to a School Management Committee.</p><div class="sla-story">' + "".join("<p>%s</p>" % E(p) for p in e5["story"]) + "</div>"
    inner += table(["In the story", "In the real case"], e5["rows"]) + '<p class="note"><b>Remember:</b> %s<span class="od" lang="or">%s</span></p>' % (E(e5["remember"]), E(C.ODIA[e5["remember"]]))
    body += sec(2, "elim5", "ELIM5 · Explain Like I'm 5: " + e5["title"], inner)
    # 03 architecture
    inner = '<p class="lead">A citizen education architect works in seven moves, from listening to measuring, and designs seven capabilities around the child.</p>'
    inner += table(["Move", "What happens"], C.ARCH_FLOW)
    inner += "<h3>Capability Map</h3>" + table(["Capability", "What it covers", "Main groups"], C.CAPABILITIES)
    inner += ('<h3>Guardrails</h3><ul><li>Children\'s data is used only with recorded parental consent (Digital Personal Data Protection Act 2023).</li>'
              '<li>AI assists or recommends; a named human decides anything that affects a child, a teacher or a school\'s status.</li>'
              '<li>Odia first, with English taught well from the early classes.</li><li>Every rupee raised from the community is published.</li></ul>')
    body += sec(3, "architecture", "Citizen Education Architecture", inner)
    # 04 9P4V
    t = C.THESIS
    inner = ('<p class="lead">This bootcamp runs on the 9P4V framework from %s\'s %s at %s (%s): <i>%s</i>. The nine pillars say what to architect; the four value drivers say how a school moves from vision to venture.</p>' % (E(t["author"]), E(t["degree"]), E(t["school"]), t["year"], E(t["title"])))
    inner += '<div class="sla-story"><p><b>Research question.</b> %s</p><p><b>Method.</b> %s</p><p><b>In the author\'s words.</b> &ldquo;%s&rdquo;</p></div>' % (E(t["rq"]), E(t["method"]), E(t["quote"]))
    top = lambda pl: ", ".join(sorted({r["theme"] for r in REQS if r["pillar"] == pl}, key=lambda th: (-sum(1 for r in REQS if r["theme"] == th), th))[:3])
    game, NCARDS = FW.build(C, REQS, PCOUNT, coach)
    inner += game
    inner += "<h3>What Twelve Odisha Case Studies Showed</h3><p>The research studied twelve school transformations across districts including Khurda, Baripada, Kalahandi, Cuttack, Nuapada, Dhenkanal, Bhadrak, Ganjam, Bargarh and Balasore. Five patterns repeated across them; they are the orange cards in the deck.</p>"
    tabs = "<h4>The 9 Ps: Pillars</h4>" + table(["Pillar", "What it means", "In this case", "Requirements", "Biggest themes"], [(p[0], p[1], p[2], PCOUNT[p[0]], top(p[0])) for p in C.NINE_P])
    tabs += '<p class="note">Every requirement carries one pillar. Filter the requirements table by pillar, or use the 9P pillar column in the CSV and workbook.</p>'
    tabs += "<h4>The 4 Vs: Value Drivers</h4>" + table(["Value driver", "What it means", "Moves in this bootcamp", "How you know"], C.FOUR_V)
    tabs += "<h4>Four Transformation Plays</h4>" + table(["Play", "Pillars combined", "What it does"], C.PLAYS) + '<p class="note">Performance and Principles sit alongside the nine pillars in the research; they are not slices of the flywheel.</p>'
    tabs += "<h4>Cross-Case Patterns</h4>" + table(["Pattern", "What it looked like"], C.CCA)
    tabs += "<h4>Challenges And How To Reduce Them</h4>" + table(["Challenge", "How to reduce it"], C.EA_CHALLENGES)
    tabs += "<h4>From Idea To Epic</h4><p>The research tracks initiatives in an Enterprise Architecture management tool (SAP LeanIX) at four levels.</p>" + table(["Level", "What it is", "Example from the research"], C.LEANIX)
    tabs += "<h4>Recommendations From The Research</h4><ul>" + "".join("<li>%s</li>" % E(x) for x in C.RECOMMENDATIONS) + "</ul>"
    inner += '<details class="fw-tables"><summary><b>See the whole framework as tables</b></summary>' + tabs + "</details>"
    inner += ('<div class="sla-story"><p><b>Team activity: 9P4V school scan.</b> Score your school from 1 to 5 on each of the nine pillars. Pick the weakest pillar, choose three requirements tagged to it, and name the first Victory you will publish to parents within 90 days.</p></div>')
    if coach:
        inner += '<div class="sla-coach"><p><b>Coach notes.</b></p><ul><li>Teams usually score Platform high and People or Portfolio low. Ask what a new smart board is worth if no teacher is trained to use it.</li><li>Push every team past a fix to a Venture: what will grow on its own once the project ends?</li><li>Ask which pillar the merger tabletop test (T1) belongs to. It is Portfolio, decided with People.</li></ul></div>'
    body += sec(4, "9p4v", "9P4V Framework: From Vision To Venture", inner)
    # 04 story
    st = C.STORY
    inner = '<p class="lead">Read the story, then choose before you read the analysis.</p><div class="sla-story">' + "".join("<p>%s</p>" % E(p) for p in st["paras"]) + '</div><p class="note"><b>Your choice.</b> %s</p>' % E(st["choose"])
    if coach:
        inner += '<div class="sla-coach"><p><b>Coach reveal.</b> %s</p><p><b>Counterexample.</b> %s</p><p><b>Coach notes.</b></p><ul>%s</ul></div>' % (E(st["reveal"]), E(st["counter"]), "".join("<li>%s</li>" % E(c) for c in st["coach"]))
    else:
        inner += '<p class="note">Discuss in your team, write your choice with three requirement ids from at least three groups, and bring it to the session. Your coach will lead the debrief.</p>'
    body += sec(5, "story", "The Story: " + st["title"], inner)
    # 05 fitgap
    inner = '<p class="lead">Before building anything new, check what existing schemes already offer. Labels: Documented by source, Conditional, Limit noted, Governance gate, Gap (Illustrative).</p>'
    inner += table(["Need", "Existing option", "Fit", "Label", "Decision"], C.FITGAP)
    inner += "<h3>Tabletop Tests</h3>" + table(["Test", "Decision", "Situation"] + (["Recommended direction", "Requirements"] if coach else ["Requirements"]),
                                               [(t[0], t[1], t[2]) + ((t[3], t[4]) if coach else (t[4],)) for t in C.TABLETOP])
    inner += '<p class="note">Scheme names, rules and coverage change. Check the current rules before relying on any of them.</p>'
    body += sec(6, "fitgap", "Fit-Gap And Decisions", inner)
    # 06 requirements
    opts = lambda vals: "".join('<option value="%s">%s</option>' % (E(v), E(l)) for v, l in vals)
    inner = ('<p class="lead">%d business requirements: %s. Students and parents are read as customers, teachers as employees.</p>'
             '<p class="note">Every one of the 54 personas owns at least 5 requirements. Each requirement has an outcome, a MoSCoW priority, a verification method and a scenario (Everyday, AI Disruption, Crisis &amp; Disaster, Equity &amp; Inclusion, Enrolment Turnaround, Policy &amp; Compliance). It is a starting baseline for listening workshops, not an approved scope.</p>'
             '<p><a class="btn b1" href="business-requirements.csv" download>Download all %d requirements (CSV)</a></p>') % (len(REQS), E(", ".join("%d %s" % (gc[g], g.lower()) for g in gc)), len(REQS))
    pc = {}
    for r in REQS: pc[r["persona_id"]] = pc.get(r["persona_id"], 0) + 1
    inner += '<details class="cov"><summary>Persona coverage (54 personas)</summary>' + table(["Persona ID", "Name", "Role", "Group", "LIME 12 stream", "Requirements"], [(p[0], p[1], p[2], p[3], C.STREAM_OF_GROUP[p[3]], pc[p[0]]) for p in C.PERSONAS]) + "</details>"
    inner += ('<div class="req-tools"><select id="f-group" aria-label="Group"><option value="">All groups</option>%s</select><select id="f-persona" aria-label="Persona"><option value="">All personas</option>%s</select>'
              '<select id="f-stage" aria-label="Stage"><option value="">All stages</option>%s</select><select id="f-prio" aria-label="Priority"><option value="">All priorities</option>%s</select>'
              '<select id="f-scen" aria-label="Scenario"><option value="">All scenarios</option>%s</select><select id="f-pill" aria-label="9P pillar"><option value="">All 9P pillars</option>%s</select><input id="f-q" type="search" placeholder="Search requirements" aria-label="Search requirements"></div><p id="req-count" class="mini"></p>') % (
        opts([(g, g) for g in gc]), opts([(p[0], "%s %s" % (p[0], p[1])) for p in C.PERSONAS]), opts([(s, s) for s in C.STAGES]), opts([(x, x) for x in ("Must", "Should", "Could")]),
        opts([(x, x) for x in sorted({r["scenario"] for r in REQS})]), opts([(p[0], p[0]) for p in C.NINE_P]))
    rows = "".join('<tr data-g="%s" data-p="%s" data-s="%s" data-r="%s" data-c="%s" data-l="%s"><td>%s</td><td>%s<br><span class="mini">%s</span></td><td>%s</td><td>%s<br><span class="mini">9P: %s</span></td><td>%s</td><td>%s</td><td>%s<br><span class="mini">%s</span></td></tr>' % (
        E(r["group"]), r["persona_id"], E(r["stage"]), r["priority"], E(r["scenario"]), r["pillar"], r["id"], r["persona_id"], E(PERS[r["persona_id"]]["name"]), E(r["stage"]), E(r["theme"]), r["pillar"],
        E(r["requirement"]), E(r["outcome"]), r["priority"], E(r["verify"])) for r in REQS)
    inner += '<div class="scroll"><table id="reqtable"><thead><tr><th scope="col">ID</th><th scope="col">Persona</th><th scope="col">Stage</th><th scope="col">Theme and 9P pillar</th><th scope="col">Requirement</th><th scope="col">Outcome</th><th scope="col">Priority and verify</th></tr></thead><tbody>' + rows + "</tbody></table></div>"
    body += sec(7, "requirements", "%d Business Requirements" % len(REQS), inner)
    # 07 business case
    b = C.BUSINESS
    inner = '<p class="lead">%s</p>' % E(b["why"]) + table(["Measure", "Baseline", "Target", "How"], b["rows"]) + '<p class="note">%s</p>' % E(b["note"])
    body += sec(8, "business-case", "Business Case", inner)
    # 08 delivery pack
    inner = ('<p class="lead">%d user stories, %d test scripts (%d linked to requirements plus 6 cross-cutting), 12 AI use cases, %d prompts, %d skills, a turnaround plan and RAID. Every item traces back to a requirement id.</p>' % (len(STORIES), len(TESTS), len(REQS), len(PROMPTS), len(SKILLS)))
    inner += '<p class="note">Trace chain: requirement → user story → test script → AI use case → prompt → skill. Example: %s → %s → %s → %s.</p>' % (REQS[0]["id"], REQS[0]["story"], REQS[0]["test"], REQS[0]["uc"] or "no AI link")
    inner += ("" if coach else '<p class="note">This Student set leaves out expected test results and coach notes. Write your own expected result for each test you run.</p>')
    inner += "<h3>12 AI Use Cases</h3>" + table(["ID", "Use case", "Personas", "Problem", "What AI does", "Autonomy", "Human check", "Linked requirements"], [(u["id"], u["name"], u["personas"], u["problem"], u["role"], u["autonomy"], u["human"], len(u["reqs"])) for u in UC.values()])
    inner += "<h3>Turnaround Plan (Wave 0: First 90 Days)</h3>" + table(["Phase", "When", "What happens", "Quality gate"], C.PLAN)
    inner += "<h3>RAID Log</h3>" + table(["Type", "Item", "Rating", "Response", "Owner"], C.RAID)
    inner += '<p><a class="btn b1" href="workbook/">Open the delivery workbook</a> <a class="btn b4" href="%s" download>Download the workbook (.xlsx)</a></p>' % ("pathshala-reborn-coach.xlsx" if coach else "pathshala-reborn-student.xlsx")
    body += sec(9, "delivery-pack", "Delivery Pack", inner)
    # 09 resources
    xl = "pathshala-reborn-coach.xlsx" if coach else "pathshala-reborn-student.xlsx"
    inner = ('<p class="lead">Open the resources in your browser or download them.</p><div class="grid">'
             '<a class="card" href="workbook/"><span class="k">Excel Online</span><b>Delivery Workbook</b><small>All sheets readable and searchable online, with .xlsx and CSV downloads.</small><span class="go">Open →</span></a>'
             '<a class="card" href="ai-codex/"><span class="k">AI Codex</span><b>AI Prompt Library (%d Prompts)</b><small>Copy-ready prompts by persona and AI use case, each with a human check. Download as .md or CSV.</small><span class="go">Open →</span></a>'
             '<a class="card" href="ai-skills/"><span class="k">AI Skills</span><b>AI Skill Library (%d SKILL.md Files)</b><small>One skill per AI use case plus 4 utility skills. Download one or all as a .zip.</small><span class="go">Open →</span></a>'
             '<a class="card" href="%s" download><span class="k">Download</span><b>Workbook (.xlsx)</b><small>Personas, requirements, stories, tests, use cases, prompts, fit-gap, plan, RAID, traceability.</small><span class="go">Download →</span></a>'
             '<a class="card" href="case.spec.json" download><span class="k">Case Spec</span><b>case.spec.json</b><small>The single source of truth for this case, with every id and link.</small><span class="go">Download →</span></a>'
             '</div><p class="note">Case deck (slides), solution document and talent architecture are not built yet. They will be built when asked.</p>') % (len(PROMPTS), len(SKILLS), xl)
    body += sec(10, "resources", "Online Resources And Libraries", inner)
    # 10 lime12
    inner = ('<p class="lead">LIME 12 maps cases to 11 GICS-based World of Work sectors and 7 enterprise domains. Education is in neither list, so this case is a special cross-domain sector that borrows from two domains: Customer Experience (students and parents) and HR Transformation (teachers).</p>'
             + table(["LIME 12 axis", "This case"], [("World of Work sector", "Special cross-domain sector: Education (outside the 11 sectors)"), ("Enterprise domains", "Customer Experience for students and parents; HR Transformation for teachers; Operations for school administration"), ("Primary architecture stream", "Enterprise Architect (portfolio decisions across a block)"), ("Program", M["program"])])
             + "<h3>Persona Groups To Architecture Streams</h3>" + table(["Group", "Architecture stream", "Also"], [("Students", "UI-UX Architect", "AI Architect for learning tools"), ("Parents", "Business Architect", "UI-UX Architect for voice and Odia channels"), ("Teachers", "Domain Architect", "Business Architect"), ("Academic Admin", "Data Architect", "Application Architect"), ("Education Officers", "Enterprise Architect", "Data Architect"), ("Ecosystem", "Integration Architect", "Business Architect")])
             + '<p class="note">Design Check: this mapping is proposed for this special sector and needs your confirmation before it is added to the LIME 12 dashboard.</p>')
    body += sec(11, "lime12", "Where This Sits In LIME 12", inner)
    # 11 levels
    rows = []
    for name, sub, who, obj, prep, cx in C.LEVELS:
        lvl = "%s<br><small>%s%s</small>" % (E(name), E(sub), (" · " + "■" * cx + "□" * (4 - cx) + " %d of 4" % cx) if cx else "")
        rows.append((lvl, E(who), E(obj), E(prep) if cx else "<b>BootCamp not available</b>"))
    inner = ('<p class="sla-lvnote"><b>BootCamp is not available for the Origin Story or Pre-Foundation (BaseCamp).</b> It starts at Foundation and gets harder through Essentials, Advanced and Ultimate. The Origin Story is published and linked later.</p>'
             '<div class="sla-lvwrap"><table class="sla-lv" style="min-width:640px"><thead><tr><th scope="col">Level</th><th scope="col">Who</th><th scope="col">Learning objective</th><th scope="col">What you can prepare</th></tr></thead><tbody>'
             + "".join("<tr><th scope=\"row\">%s</th><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in rows) + "</tbody></table></div>"
             + "<h3>Suggested Study Guide</h3>" + table(["Section", "Foundation", "Essentials", "Advanced", "Ultimate"], [(s,) + tuple({3: "Lead", 2: "Practise", 1: "Aware"}[x] for x in m) for s, *m in C.SECTION_MARKS])
             + '<p class="note">Lead = study deeply; Practise = work through the exercises; Aware = read once. You can change these marks.</p>')
    body += sec(12, "levels", "BootCamp Levels: Foundation To Ultimate", inner)
    # 12 next
    body += sec(13, "next", "Where This Continues", '<p class="lead">What to do after this case, by level.</p>' + table(["Level", "Next step"], C.NEXT))
    # 13 sources
    inner = '<p class="note">Sources were read on 2026-12-15. Figures differ between sources and years; the page names the year each figure belongs to. Unconfirmed: Odisha 2025-26 government and private split, the number of Godabarish Mishra model schools, and whether the national AI curriculum applies to BSE Odisha schools.</p><ul>' + "".join("<li>%s</li>" % ext(u, t) for t, u in C.SOURCES) + "</ul>" + '<p class="note">The 9P4V framework comes from %s, <i>%s</i>, %s, %s (%s). The thesis is not published online, so it has no link here.</p>' % (E(C.THESIS["author"]), E(C.THESIS["title"]), E(C.THESIS["degree"]), E(C.THESIS["school"]), C.THESIS["year"])
    body += sec(14, "sources", "Sources And Currency", inner)
    js = ('<script>(function(){var rows=[].slice.call(document.querySelectorAll("#reqtable tbody tr"));var g=document.getElementById("f-group"),p=document.getElementById("f-persona"),s=document.getElementById("f-stage"),r=document.getElementById("f-prio"),c=document.getElementById("f-scen"),l=document.getElementById("f-pill"),q=document.getElementById("f-q"),cnt=document.getElementById("req-count");if(!p)return;'
          'function run(){var t=q.value.toLowerCase(),n=0;rows.forEach(function(x){var ok=(!g.value||x.dataset.g===g.value)&&(!p.value||x.dataset.p===p.value)&&(!s.value||x.dataset.s===s.value)&&(!r.value||x.dataset.r===r.value)&&(!c.value||x.dataset.c===c.value)&&(!l.value||x.dataset.l===l.value)&&(!t||x.textContent.toLowerCase().indexOf(t)>-1);x.hidden=!ok;if(ok)n++});cnt.textContent="Showing "+n+" of "+rows.length+" requirements"}'
          '[g,p,s,r,c,l].forEach(function(x){x.addEventListener("change",run)});q.addEventListener("input",run);run()})();</script>')
    return page("BootCamp | %s | %s | %s | %s" % (M["code"], M["name"], M["tagline"], S), "%s: %d requirements for a citizen-led turnaround of a fictional Odisha government school cluster. %s." % (M["full_title"], len(REQS), S),
                "%s · Education · Citizen Architecture BootCamp · %s" % (M["code"], S), body, "assets/sla-logo-160.png", 3, js)

# ---------------------------------------------------------------- workbook (sheets)
def sheets(coach):
    sh = []
    sh.append(("Read Me", ["Item", "Value"], [("BootCamp", M["full_title"]), ("Code", M["code"]), ("Set", "Coach set" if coach else "Student set (no expected results or coach notes)"),
               ("Case enterprise", M["company"] + " (fictional)"), ("Requirements", len(REQS)), ("User stories", len(STORIES)), ("Test scripts", len(TESTS)), ("AI use cases", len(UC)), ("Prompts", len(PROMPTS)), ("Skills", len(SKILLS)),
               ("Label", "Illustrative. Real-world facts carry sources in the Sources sheet."), ("Built", "2026-12-15")]))
    sh.append(("Personas", ["Persona ID", "Name", "Role", "Group", "LIME 12 stream"], [(p[0], p[1], p[2], p[3], C.STREAM_OF_GROUP[p[3]]) for p in C.PERSONAS]))
    sh.append(("Requirements", ["ID", "Group", "Persona", "Lens", "Stage", "Theme", "9P pillar", "Type", "Requirement", "Outcome", "Priority", "Verify", "Scenario", "AI use case"],
               [(r["id"], r["group"], r["persona_id"], r["lens"], r["stage"], r["theme"], r["pillar"], r["type"], r["requirement"], r["outcome"], r["priority"], r["verify"], r["scenario"], r["uc"]) for r in REQS]))
    sh.append(("9P4V", ["Type", "Name", "What it means", "In this case", "Requirements"], [("Pillar",) + p + (PCOUNT[p[0]],) for p in C.NINE_P] + [("Value driver", v[0], v[1], v[2] + ": " + v[3], "") for v in C.FOUR_V]))
    sh.append(("User Stories", ["ID", "Requirement", "Persona", "Title", "Story", "Given", "When", "Then", "Priority"], [(s["id"], s["req"], s["persona"], s["title"], s["story"], s["given"], s["when"], s["then"], s["priority"]) for s in STORIES]))
    cols = ["ID", "Story", "Requirement", "Method", "Scenario", "Objective", "Steps"] + (["Expected result"] if coach else ["Your expected result"])
    sh.append(("Test Scripts", cols, [(t["id"], t["story"], t["req"], t["method"], t["scenario"], t["objective"], " ".join("%d. %s" % (i + 1, s) for i, s in enumerate(t["steps"])), t["expected"] if coach else "") for t in TESTS]))
    sh.append(("AI Use Cases", ["ID", "Name", "Personas", "Problem", "What AI does", "Autonomy", "Human check", "KPI", "Linked requirements"], [(u["id"], u["name"], u["personas"], u["problem"], u["role"], u["autonomy"], u["human"], u["kpi"], ", ".join(u["reqs"])) for u in UC.values()]))
    sh.append(("Prompts", ["ID", "Use case", "Persona", "Title", "Prompt", "Guardrail"], [(p["id"], p["uc"], p["persona"], p["title"], p["prompt"], p["guard"]) for p in PROMPTS]))
    sh.append(("Skills", ["ID", "Use case", "Name", "File", "Purpose", "Autonomy", "Human check"], [(s["id"], s["uc"], s["name"], s["slug"] + "/SKILL.md", s["desc"], s["autonomy"], s["human"]) for s in SKILLS]))
    sh.append(("Fit-Gap", ["Need", "Existing option", "Fit", "Label", "Decision"], C.FITGAP))
    sh.append(("Tabletop Tests", ["Test", "Decision", "Situation"] + (["Recommended direction"] if coach else []) + ["Requirements"], [(t[0], t[1], t[2]) + ((t[3],) if coach else ()) + (t[4],) for t in C.TABLETOP]))
    sh.append(("Turnaround Plan", ["Phase", "When", "What happens", "Quality gate"], C.PLAN))
    sh.append(("RAID", ["Type", "Item", "Rating", "Response", "Owner"], C.RAID))
    sh.append(("Traceability", ["Requirement", "User story", "Test", "AI use case", "Prompts", "Skill"],
               [(r["id"], r["story"], r["test"], r["uc"], ", ".join(p["id"] for p in PROMPTS if p["uc"] == r["uc"]) if r["uc"] else "", ("SK-%s-%s" % (CODE, r["uc"][-2:])) if r["uc"] else "") for r in REQS]))
    sh.append(("Business Case", ["Measure", "Baseline", "Target", "How"], C.BUSINESS["rows"]))
    sh.append(("Sources", ["Source", "Link"], C.SOURCES))
    return sh

def write_xlsx(path, sh):
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image as XImg
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook(); wb.remove(wb.active)
    hf, hfill = Font(name="Comfortaa", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="2E5A12")
    for name, cols, rows in sh:
        ws = wb.create_sheet(name[:31])
        top = 1
        if name == "Read Me":
            img = XImg(os.path.join(HERE, "sla-logo-160.png")); img.width = img.height = 96; ws.add_image(img, "A1")
            for rr in range(1, 6): ws.row_dimensions[rr].height = 20
            ws["C2"] = M["full_title"]; ws["C2"].font = Font(name="Comfortaa", bold=True, size=14, color="2E5A12")
            ws["C3"] = "SuccessLabs Academy · Citizen Architecture Program"; ws["C3"].font = Font(name="Comfortaa", size=11)
            top = 7
        for j, c in enumerate(cols, 1):
            x = ws.cell(row=top, column=j, value=c); x.font, x.fill = hf, hfill; x.alignment = Alignment(wrap_text=True, vertical="top")
        for i, r in enumerate(rows, top + 1):
            for j, v in enumerate(r, 1):
                x = ws.cell(row=i, column=j, value=v); x.font = Font(name="Comfortaa", size=10); x.alignment = Alignment(wrap_text=True, vertical="top")
        for j, c in enumerate(cols, 1):
            L = max([len(str(c))] + [len(str(r[j - 1])) for r in rows[:300]])
            ws.column_dimensions[ws.cell(row=top, column=j).column_letter].width = max(10, min(60, L + 2))
        ws.freeze_panes = ws.cell(row=top + 1, column=1)
        if rows: ws.auto_filter.ref = "A%d:%s%d" % (top, ws.cell(row=top, column=len(cols)).column_letter, top + len(rows))
    wb.save(path)

def workbook_page(coach, sh):
    data = [dict(n=n, c=c, r=[[str(v) for v in r] for r in rows]) for n, c, rows in sh]
    xl = "../pathshala-reborn-%s.xlsx" % ("coach" if coach else "student")
    body = ('<section class="hero"><h1>Delivery Workbook<br><em>%s · %s</em></h1><p>Every sheet of the workbook, readable and searchable online. Choose a sheet, then search.</p>'
            '<div class="ctas"><a class="btn b1" href="%s" download>Download .xlsx</a><a class="btn b4" href="../business-requirements.csv" download>Requirements CSV</a><a class="btn b4" href="../">Back to the case</a></div></section>'
            '<section class="article" id="sheet"><div class="req-tools"><select id="wb-s" aria-label="Sheet"></select><input id="wb-q" type="search" placeholder="Search this sheet" aria-label="Search this sheet"></div><p id="wb-n" class="mini"></p><div class="scroll"><table id="wb-t"><thead></thead><tbody></tbody></table></div><p><button type="button" class="btn b4" id="wb-more">Show more rows</button></p></section>') % (E(M["name"]), "Coach set" if coach else "Student set", xl)
    js = ('<script>(function(){var W=' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ';var s=document.getElementById("wb-s"),q=document.getElementById("wb-q"),t=document.getElementById("wb-t"),n=document.getElementById("wb-n"),m=document.getElementById("wb-more"),lim=100;'
          'W.forEach(function(x,i){var o=document.createElement("option");o.value=i;o.textContent=x.n+" ("+x.r.length+")";s.appendChild(o)});'
          'function draw(){var w=W[+s.value],k=q.value.toLowerCase(),rows=w.r.filter(function(r){return !k||r.join(" ").toLowerCase().indexOf(k)>-1});var h=t.tHead,b=t.tBodies[0];h.innerHTML="";b.innerHTML="";var tr=document.createElement("tr");w.c.forEach(function(c){var th=document.createElement("th");th.scope="col";th.textContent=c;tr.appendChild(th)});h.appendChild(tr);'
          'rows.slice(0,lim).forEach(function(r){var tr=document.createElement("tr");r.forEach(function(v){var td=document.createElement("td");if(/^https:\\/\\//.test(v)){var a=document.createElement("a");a.href=v;a.target="_blank";a.rel="noopener";a.textContent=v;td.appendChild(a)}else td.textContent=v;tr.appendChild(td)});b.appendChild(tr)});n.textContent="Showing "+Math.min(lim,rows.length)+" of "+rows.length+" rows";m.hidden=rows.length<=lim}'
          's.onchange=function(){lim=100;draw()};q.oninput=function(){lim=100;draw()};m.onclick=function(){lim+=200;draw()};var h=location.hash.slice(1);W.forEach(function(x,i){if(x.n.toLowerCase().replace(/ /g,"-")===h)s.value=i});draw()})();</script>')
    return page("Delivery Workbook | %s | %s" % (M["code"], M["name"]), "Delivery workbook for %s, readable online." % M["name"], "%s · Delivery Workbook · %s" % (M["code"], "Coach set" if coach else "Student set"), body, "../assets/sla-logo-160.png", 5, js)

def codex_page(coach):
    body = ('<section class="hero"><h1>AI Prompt Codex<br><em>%d prompts for %s</em></h1><p>Copy-ready prompts for the 12 AI use cases, five per use case, each written for a named persona and carrying a human check. Never paste a real child\'s name or data into a public AI tool.</p>'
            '<div class="ctas"><a class="btn b1" href="../ai-prompts.md" download>Download .md</a><a class="btn b4" href="../ai-prompts.csv" download>Download CSV</a><a class="btn b4" href="../">Back to the case</a></div></section>') % (len(PROMPTS), E(M["name"]))
    for u in UC.values():
        items = "".join('<div class="card" style="display:block"><span class="k">%s · %s</span><b>%s</b><p class="mini">%s</p><pre style="white-space:pre-wrap">%s</pre><button type="button" class="btn b4 cp">Copy</button></div>' % (p["id"], p["persona"], E(p["title"]), E(p["guard"]), E(p["prompt"])) for p in PROMPTS if p["uc"] == u["id"])
        body += '<section class="article" id="%s"><h2>%s · %s</h2><p class="lead">%s</p><div class="grid">%s</div></section>' % (u["id"].lower(), u["id"], E(u["name"]), E(u["problem"]), items)
    js = '<script>document.querySelectorAll(".cp").forEach(function(b){b.onclick=function(){var t=b.parentNode.querySelector("pre").textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="Copied";setTimeout(function(){b.textContent="Copy"},1500)},function(){b.textContent="Select and copy"})}})</script>'
    return page("AI Prompt Codex | %s | %s" % (M["code"], M["name"]), "AI prompts for %s." % M["name"], "%s · AI Prompt Codex · %s" % (M["code"], "Coach set" if coach else "Student set"), body, "../assets/sla-logo-160.png", 7, js)

def skills_page(coach):
    body = ('<section class="hero"><h1>AI Skill Library<br><em>%d SKILL.md files for %s</em></h1><p>One skill for each AI use case plus four utility skills for the citizen architect. Each keeps a named human accountable.</p>'
            '<div class="ctas"><a class="btn b1" href="../ai-skills.zip" download>Download all skills (.zip)</a><a class="btn b4" href="../">Back to the case</a></div></section><section class="article" id="skills"><h2>Skills</h2>') % (len(SKILLS), E(M["name"]))
    for s in SKILLS:
        body += '<details><summary><b>%s · %s</b> <span class="mini">%s · %s</span></summary><pre style="white-space:pre-wrap">%s</pre></details>' % (s["id"], E(s["name"]), E(s["uc"]), E(s["autonomy"]), E(skill_md(s)))
    body += "</section>"
    return page("AI Skill Library | %s | %s" % (M["code"], M["name"]), "AI skills for %s." % M["name"], "%s · AI Skill Library · %s" % (M["code"], "Coach set" if coach else "Student set"), body, "../assets/sla-logo-160.png", 9)

def cover_page():
    body = ('<section class="hero"><h1>%s<br><em>%s</em></h1><p>A Citizen Architecture Program BootCamp for anyone who wants to bring children back to a government school. Built around a fictional Odisha school cluster, %d requirements across six stakeholder groups, and AI used with care.</p>'
            '<div class="ctas"><a class="btn b1" href="coach/">Open the Coach set</a><a class="btn b2" href="student/">Open the Student set</a></div>'
            '<div class="tags"><span>CAP-EDU01</span><span>Education: special cross-domain sector</span><span>%d requirements</span><span>%d stories</span><span>%d tests</span><span>12 AI use cases</span><span>Illustrative</span></div></section>'
            '<div class="grid"><a class="card" href="coach/"><span class="k">For coaches</span><b>Coach Set</b><small>Everything, including story reveal, coach notes, recommended tabletop directions and expected test results.</small><span class="go">Open →</span></a>'
            '<a class="card" href="student/"><span class="k">For learners</span><b>Student Set</b><small>The same case without answer keys, expected results or coach notes.</small><span class="go">Open →</span></a>'
            '<a class="card" href="downloads/pathshala-reborn-coach.zip" download><span class="k">Download</span><b>Coach Set (.zip)</b><small>All coach pages and files, ready to host or share.</small><span class="go">Download →</span></a>'
            '<a class="card" href="downloads/pathshala-reborn-student.zip" download><span class="k">Download</span><b>Student Set (.zip)</b><small>All student pages and files.</small><span class="go">Download →</span></a></div>') % (E(M["name"]), E(M["tagline"]), len(REQS), len(REQS), len(STORIES), len(TESTS))
    return page("%s | %s | Citizen Architecture Program" % (M["name"], M["code"]), M["full_title"], "%s · Education · Citizen Architecture BootCamp" % M["code"], body, "assets/sla-logo-160.png", 1)

# ---------------------------------------------------------------- write
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

def build_set(coach):
    d = os.path.join(SITE, "coach" if coach else "student")
    if os.path.isdir(d): shutil.rmtree(d)
    os.makedirs(os.path.join(d, "assets"))
    for f in ("sla-logo-160.png", "sla-logo-512.png"): shutil.copy(os.path.join(HERE, f), os.path.join(d, "assets", f))
    sp = spec(coach); errs = spec_check(sp)
    if errs: raise SystemExit("SPEC CHECK FAILED: %s" % errs[:10])
    write(os.path.join(d, "case.spec.json"), json.dumps(sp, ensure_ascii=False, indent=1))
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["ID", "Group", "Persona ID", "Persona", "Lens", "Stage", "Theme", "9P pillar", "Type", "Requirement", "Outcome", "Priority", "Verify", "Scenario", "AI use case", "User story", "Test"])
    for r in REQS: w.writerow([r["id"], r["group"], r["persona_id"], PERS[r["persona_id"]]["name"], r["lens"], r["stage"], r["theme"], r["pillar"], r["type"], r["requirement"], r["outcome"], r["priority"], r["verify"], r["scenario"], r["uc"], r["story"], r["test"]])
    write(os.path.join(d, "business-requirements.csv"), "﻿" + buf.getvalue())
    sh = sheets(coach)
    write_xlsx(os.path.join(d, "pathshala-reborn-%s.xlsx" % ("coach" if coach else "student")), sh)
    write(os.path.join(d, "index.html"), case_page(coach))
    write(os.path.join(d, "workbook", "index.html"), workbook_page(coach, sh))
    write(os.path.join(d, "ai-codex", "index.html"), codex_page(coach))
    write(os.path.join(d, "ai-skills", "index.html"), skills_page(coach))
    md = "# AI Prompt Codex: %s\n\nIllustrative. Never paste a real child's name or data into a public AI tool.\n\n" % M["full_title"]
    for u in UC.values():
        md += "## %s %s\n\n" % (u["id"], u["name"]) + "".join("### %s %s (%s)\n\n%s\n\n_%s_\n\n" % (p["id"], p["title"], p["persona"], p["prompt"], p["guard"]) for p in PROMPTS if p["uc"] == u["id"])
    write(os.path.join(d, "ai-prompts.md"), md)
    buf = io.StringIO(); w = csv.writer(buf); w.writerow(["ID", "Use case", "Persona", "Title", "Prompt", "Guardrail"])
    for p in PROMPTS: w.writerow([p["id"], p["uc"], p["persona"], p["title"], p["prompt"], p["guard"]])
    write(os.path.join(d, "ai-prompts.csv"), "﻿" + buf.getvalue())
    with zipfile.ZipFile(os.path.join(d, "ai-skills.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for s in SKILLS: z.writestr("pathshala-reborn-skills/%s/SKILL.md" % s["slug"], skill_md(s))
    return d

if __name__ == "__main__":
    os.makedirs(SITE, exist_ok=True)
    dirs = [build_set(True), build_set(False)]
    os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
    for f in ("sla-logo-160.png", "sla-logo-512.png"): shutil.copy(os.path.join(HERE, f), os.path.join(SITE, "assets", f))
    write(os.path.join(SITE, "index.html"), cover_page())
    dl = os.path.join(SITE, "downloads"); os.makedirs(dl, exist_ok=True)
    for d in dirs:
        nm = os.path.basename(d)
        with zipfile.ZipFile(os.path.join(dl, "pathshala-reborn-%s.zip" % nm), "w", zipfile.ZIP_DEFLATED) as z:
            for base, _, files in os.walk(d):
                for f in files:
                    full = os.path.join(base, f); z.write(full, os.path.join("pathshala-reborn-" + nm, os.path.relpath(full, d)))
    print("requirements", len(REQS), "stories", len(STORIES), "tests", len(TESTS), "prompts", len(PROMPTS), "skills", len(SKILLS))
    print("uc links", {u["id"]: len(u["reqs"]) for u in UC.values()}, "unlinked", sum(1 for r in REQS if not r["uc"]))
