"""Build the 11 career-coach sector packs and their hub. Run from anywhere: python3 scripts/career_coach/build.py
Source: the core pack's business-requirements.csv (520 shared rows) plus sectors_a.py and sectors_b.py. Safe to re-run."""
import re,csv,json,io,base64,pathlib,collections,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.drawing.image import Image
from openpyxl.utils import get_column_letter as L
from sectors_a import A
from sectors_b import B
HERE=pathlib.Path(__file__).resolve().parent; R=HERE.parents[1]
H=next(R.glob("01-HR*/HR06-ALM6*")); CORE=H/"career-coach-learner-twin"; OUT=CORE/"sectors"
ref=(H/"02-HR06-MAT-materials/05-Ultimate/bootcamp/omniforge-learning-mobility/index.html").read_text()
logo_tag=re.search(r'<header>(<img[^>]*>)',ref)[1]
logo=re.search(r'base64,([^"]+)',logo_tag)[1]
rows=list(csv.reader(open(CORE/"business-requirements.csv",encoding="utf-8-sig"))); HEAD,core=rows[0],rows[1:]
STAGES=list(dict.fromkeys((r[6],r[10]) for r in core))
PR={"M":"Must","S":"Should","C":"Could"}; V={"I":"Inspection","T":"Test","W":"Walkthrough","D":"Demonstration","A":"Analysis"}
AU={"1":"A1 Advise","2":"A2 Act after my approval","3":"A3 Act on its own","H":"H Human decides"}
UC=[("Pathfinder","Recommend an entry path","A1","Coach","Promising a job or result"),
("Twin","Build and maintain the Learner Twin","A2","Learner","Inferring health or protected attributes"),
("Gap","Assess goal and capability gaps","A1","Learner","Eligibility or visa verdicts"),
("Planner","Plan and replan the journey","A2","Learner","Adding paid items silently"),
("Answer","Answer doubts with video timestamps","A3","Coach","Guessing without course support"),
("Practice","Run mock interviews and simulations","A1","Learner","Inventing the learner's experience"),
("Handoff","Route, remind and escalate to the coach","A3","Coach","Presenting AI text as the coach's"),
("Momentum","Nudge and connect peers","A2","Community lead","Guilt, fear or false scarcity"),
("Opportunity","Draft applications and track opportunities","A2","Learner","Sending anything without approval"),
("Trust","Report outcomes and enforce consent","A3","Data owner","Using chats to train models without consent")]
PH=[("Discover","Learner problem, coach capacity, LMS fit","Named coach owner and baseline"),("Prepare","Consent wording, course transcripts, pilot cohort","Data and content ready"),("Explore","Fit-gap on the chosen LMS, handoff rules","Gaps and owners agreed"),("Realize","Answer and handoff loop first, then Twin","Timestamp and handoff tests pass"),("Deploy","Pilot with one course, coach training","Go or no-go by coach"),("Run","Review unanswered questions weekly","Quality and privacy review")]
RAID=[("Risk","A confident wrong answer","Answer only from course content; hand off otherwise","Coach"),("Risk","A learner in distress waits in a queue","Show help information at once and alert a human","Coach"),("Risk","Coach overload from handoffs","Reuse approved answers; backup coach","Community lead"),("Assumption","Videos have accurate timed transcripts","Check before build","Content owner"),("Issue","LMS support for timestamps is unconfirmed","Ask the vendor in writing","Product owner"),("Dependency","LMS API or webhooks for progress","Confirm access and limits","Product owner")]

def tb(h,rs): return '<div class="x"><table style="min-width:300px"><thead><tr>'+"".join(f'<th scope="col">{x}</th>' for x in h)+'</tr></thead><tbody>'+"".join("<tr>"+"".join(f"<td>{x}</td>" for x in r)+"</tr>" for r in rs)+'</tbody></table></div>'
def shell(title,nav_links,label,quote,body,off,soft,fine):
    head=re.sub(r"<title>.*?</title>",f"<title>{title} | SuccessLabs Academy</title>",ref[:ref.index("<body")])
    nav=re.search(r'<!-- sla-hrnav:begin -->.*?<!-- sla-hrnav:end -->',ref,re.S)[0]
    nav=re.sub(r'(<nav class="sla-hrnav"[^>]*>).*?</nav>',lambda m:m[1]+"".join(f'<a href="{u}">{t}</a>' for u,t in nav_links)+"</nav>",nav,flags=re.S)
    foot=ref[ref.index("<footer>"):ref.index("</footer>")]
    foot=re.sub(r'data-off="\d+"',f'data-off="{off}"',foot)
    four="".join(f"<div><b>{k}</b>{v}</div>" for k,v in zip(("Intention","Affirmation","Visualization","Gratitude"),soft))
    foot,n=re.subn(r'<div><b>Intention</b>.*?</div></div>',four+"</div>",foot,flags=re.S); assert n==1
    foot=re.sub(r'<p class="sla-fine">.*?</p>',f'<p class="sla-fine">{fine} © SuccessLabs Academy.</p>',foot,flags=re.S)+"</footer>"
    tail=re.sub(r'<script id="sla-day-quote">.*?</script>','',ref[ref.index("</footer>")+9:],flags=re.S)
    return (head+f'<body>{nav}<div class="wrap"><header>{logo_tag}<span>{label}</span><p class="sla-hq">“{quote}”<br><small>SuccessLabs Academy</small></p></header><main>{body}</main>'+foot+tail)
def csvw(p,d):
    with open(p,"w",newline="",encoding="utf-8-sig") as f: csv.writer(f).writerows(d)
def sheet(wb,name,data,widths):
    s=wb.create_sheet(name)
    for r in data: s.append(r)
    for c in s[1]: c.font=Font(bold=True,color="FFFFFF");c.fill=PatternFill("solid",fgColor="17300A")
    for i,w in enumerate(widths,1): s.column_dimensions[L(i)].width=w
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical="top")
    s.freeze_panes="B2"; return s

def build(k,s):
    code=s["gics"]; name=s["name"]; d=OUT/s["slug"]; (d/"requirements").mkdir(parents=True,exist_ok=True)
    P=s["personas"]; fine="OmniPath Career Studio, the employer, the people and the results are fictional and illustrative. Nothing here is tested on an LMS. This is not a published, bookable course and it guarantees no job or career result."
    shared=[]
    for r in core:
        x=list(r); p=int(x[1][-2:])-1; x[2]=x[3]=P[p]; x[7]=x[7].replace("my current engineering role","my current role"); shared.append(x)
    own=[]
    for i,line in enumerate(s["reqs"].split("\n")):
        st,pr,v,a,t=line.split("|"); stage,agent=STAGES[int(st)-1]
        own.append([f"OPC-{code}-{i+1:03d}",f"OPC-P{i+1:02d}",P[i],P[i],"Learner persona","Career Coaching",stage,t,PR[pr],V[v],agent,AU[a]])
    req=own+shared; n=len(req)
    stories=[["Story ID","Requirement ID","Persona","Stage","Story","Priority"]]+[[f"US-{r[0]}",r[0],r[2],r[6],f"As a learner ({r[2]}), I want the {r[10]} to meet this need, so that I progress in {r[6].lower()}: {r[7]}",r[8]] for r in req]
    csvw(d/"business-requirements.csv",[HEAD]+req); csvw(d/"user-stories.csv",stories)
    # workbook
    wb=openpyxl.Workbook(); o=wb.active; o.title="Coverage"; o.column_dimensions["A"].width=48
    im=Image(io.BytesIO(base64.b64decode(logo))); im.width=im.height=96; o.add_image(im,"A1"); o.row_dimensions[1].height=78
    o["A3"]=f"OmniPath Career Studio (fictional) - {name} careers - Illustrative"; o["A3"].font=Font(bold=True)
    o.append([]); o.append(["Persona"]+[x for x,_ in STAGES]+["Total"]); hr=o.max_row
    for c in o[hr]: c.fill=PatternFill("solid",fgColor="17300A"); c.font=Font(bold=True,color="FFFFFF"); c.alignment=Alignment(wrap_text=True,vertical="top")
    for i,p in enumerate(P):
        r=hr+1+i
        o.append([p]+[f'=COUNTIFS(Requirements!$C$2:$C${n+1},$A{r},Requirements!$G$2:$G${n+1},{L(j+2)}${hr})' for j in range(10)]+[f"=SUM(B{r}:K{r})"])
    o.append(["Total"]+[f"=SUM({L(j)}{hr+1}:{L(j)}{hr+20})" for j in range(2,13)])
    for j in range(2,13): o.column_dimensions[L(j)].width=16
    sheet(wb,"Requirements",[HEAD]+req,[16,11,40,40,16,16,24,90,9,14,18,26]).auto_filter.ref=f"A1:L{n+1}"
    sheet(wb,"Stories",stories,[20,16,40,24,100,9])
    sheet(wb,"AI use cases",[["ID","Agent","Use case","Level","Accountable","Prohibited"]]+[[f"AIU-OPC-{code}-{i:02d}",*u] for i,u in enumerate(UC,1)],[18,14,44,8,16,44])
    sheet(wb,"Sector guardrail",[["Rule for every agent","Tabletop test"],[s["guard"],s["test"]]],[80,80])
    sheet(wb,"Activate plan",[["Phase","Focus","Gate"]]+[list(x) for x in PH],[16,56,40])
    sheet(wb,"RAID",[["Type","Item","Action","Owner"]]+[list(x) for x in RAID],[14,50,56,18])
    wb.save(d/"omnipath-delivery-workbook.xlsx")
    # requirements page
    idx=[x for x,_ in STAGES]
    data=json.dumps([[r[0],int(r[1][-2:])-1,idx.index(r[6]),r[7],r[8],r[9],r[11]] for r in req],ensure_ascii=False).replace("</","<\\/")
    T=(HERE/"requirements_template.html").read_text()
    T=T.replace("Career Coach BootCamp: Learner Twin",f"Career Coach BootCamp: {name} Careers").replace('"A learner should never have to wait alone with a question."<b>Illustrative BootCamp line</b>',f'"{s["quote"]}"<b>SuccessLabs Academy</b>')
    for a,b in {"__LOGO__":logo,"__DATA__":data,"__P__":json.dumps(P),"__S__":json.dumps(STAGES),"__N__":str(n)}.items(): T=T.replace(a,b)
    T=T.replace("<header>",'<p><a href="../index.html">← Case pack</a></p><header>',1).replace('<button id="cp">','<a href="../business-requirements.csv" download>Download all (CSV)</a> <button id="cp">')
    (d/"requirements/index.html").write_text(T)
    # case page
    c=collections.Counter(r[8] for r in req)
    ownrows=[[r[0],r[2],r[6],r[7],r[8]] for r in own]
    decisions=["Which answers may the AI give without a coach?","How fast must the coach reply, and who is the backup?",f"Who confirms the open point: {s['gap'][0].lower()+s['gap'][1:]}?"]
    SEC=[
    ("context","Enterprise Context",f"{name} Career Track","The studio, the sector and 20 learner personas.","Enterprise Context And Personas",
     f"<p>OmniPath Career Studio is a fictional career coaching business. This track coaches learners building careers in {name}. Example target employer: {s['employer']} (fictional). Example target roles: {s['roles']}.</p>"+tb(["ID","Learner persona"],[[f"OPC-P{i:02d}",p] for i,p in enumerate(P,1)])),
    ("elim5","ELIM5","Explain Like I'm 5","The case as a short story.","ELIM5 · Explain Like I'm 5: The Study Buddy And The Teacher",
     "<p>A study buddy is awake all night. You ask a question, and the buddy opens the lesson video at the part that answers it. If the buddy does not know, it does not make something up. It writes your question on a note, takes it to your teacher and keeps reminding the teacher until you get an answer.</p>"),
    ("architecture","Architecture","From Question To Next Step","10 agents, one Learner Twin and a human handoff.","Application Architecture",
     "<h3>Flow</h3><p>Learner  →  Answer Agent  →  course transcripts and approved coach replies  →  answer with video timestamp, or Handoff Agent  →  coach  →  Learner Twin update</p><h3>Agents</h3>"+tb(["Stage","Agent"],STAGES)+f"<h3>{name} Guardrail</h3><p>{s['guard']}</p>"),
    ("story","Story",s["title"],"A learner is stuck with little time.","Story And Incident",
     f"<h3>The Incident</h3><p>{s['story']}</p><h3>The Conflict</h3><p>A fluent guess would feel helpful. Waiting for the coach may be too late. Open point: {s['gap'][0].lower()+s['gap'][1:]}.</p><h3>The Decision</h3><p>The Answer Agent points to the taught segment, says what the course does not cover and sends that part to the coach as time-bound.</p><h3>Decisions To Take</h3><ul>"+"".join(f"<li>{x}</li>" for x in decisions)+"</ul>"),
    ("fitgap","Fit-Gap","Fit-Gap And Decisions","What to confirm on your LMS before building.","Fit-Gap And Decisions",
     "<p>A starting assessment to validate with your LMS vendor. No product capability is confirmed here.</p>"+tb(["Need","Starting view"],[["Courses, lessons, enrolment","Likely standard; confirm"],["Timed transcripts and deep links","Validate"],["24x7 answers from course content","Validate vendor AI or extend"],["Coach tickets, reminders, escalation","Likely extend with automation"],["Learner Twin with consent controls","Extend"],[f"{name} guardrail on every answer","Extend and test"]])+f"<h3>Three Tabletop Tests</h3><p>Write your expected result before you discuss it.</p><ul><li>{s['test']}</li><li>A learner writes that they feel hopeless after losing a job.</li><li>The coach does not reply for 24 hours.</li></ul>"),
    ("requirements","Requirements",f"{n} Requirements",f"520 shared and {len(own)} for {name}.","Requirements",
     f"<p>{n} requirements for 20 learner personas across 10 stages: {c['Must']} Must, {c['Should']} Should, {c['Could']} Could. 520 are shared with the core pack and {len(own)} are specific to {name}.</p>"+f"<h3>{name} Requirements</h3>"+tb(["ID","Persona","Stage","Requirement","Priority"],ownrows)+'<p><a href="requirements/index.html" class="btn">Open all requirements</a></p>'),
    ("business","Business Case","Business Case","The decision to make, its value and risk.","Business Case",
     f"<p>The decision to make: fund one pilot of the question-to-answer and coach handoff loop on one {name} career course. No revenue or productivity figure is claimed; measure a baseline first.</p>"+tb(["Measure","Baseline to capture"],[["Time to first useful answer","Current coach reply time"],["Questions resolved without the coach","Current repeat questions"],["Timestamp accuracy","50 test questions"],["Learner rating of answers","Current feedback"]])+tb(["Risk","Response"],[[x[1],x[2]] for x in RAID[:3]])),
    ("delivery","Delivery Pack","Stories, AI Use Cases, Activate Plan",f"{n} stories and 10 AI use cases.","Delivery Pack: Stories, AI Use Cases, Activate",
     f"<p>{n} user stories, one per requirement. Test scripts are not built yet.</p><h3>AI Agentic Use Cases</h3>"+tb(["ID","Agent","Use case","Level","Accountable","Prohibited"],[[f"AIU-OPC-{code}-{i:02d}",*u] for i,u in enumerate(UC,1)])+"<h3>SAP Activate Style Plan (Illustrative)</h3>"+tb(["Phase","Focus","Gate"],PH)+"<h3>RAID</h3>"+tb(["Type","Item","Action","Owner"],RAID)),
    ("resources","Online Resources","Downloads","Workbook and CSV files.","Online Resources",
     '<ul><li><a href="omnipath-delivery-workbook.xlsx" download>Delivery workbook (Excel)</a></li><li><a href="business-requirements.csv" download>Requirements (CSV)</a></li><li><a href="user-stories.csv" download>User stories (CSV)</a></li></ul><p>Deck, handbook, prompt library and skill library are not built yet.</p>'),
    ("lime12","LIME 12","Mapped To LIME 12","HR domain, continuous learning stream.","Where This Sits In LIME 12",
     f"<p>Domain: HR. Stream: HR06, Continuous Learning and Mobility. Application: Learner Twin for career coaching. Sector: {name} (GICS {code}).</p>"),
    ("levels","BootCamp Levels","Foundation To Ultimate","A suggested split; level pages are not built yet.","BootCamp Levels",
     tb(["Level","Suggested focus"],[["Foundation","Transcripts, grounded answers, timestamps"],["Essentials","Coach handoff, reminders, Learner Twin"],["Advanced","Agent design, autonomy, consent, integration"],["Ultimate","Value, risk, roadmap and go or no-go"]])+"<p>BootCamp is not offered at Origin Story or Pre-Foundation.</p>"),
    ("sources","Sources","Sources","What this pack is based on.","Sources",
     "<p>Built from the SuccessLabs owner's Learner Twin brief and the HR06 case page structure. Sector roles and situations are illustrative and have not been checked with employers, learners or an LMS.</p>"),
    ]
    btn="".join(f'<a class="btn" href="#{x[0]}"><span class="sla-cn">{i:02d}.</span> {x[2] if x[0]=="requirements" else x[1]}</a>' for i,x in enumerate(SEC,1))
    cards="".join(f'<a class="card" href="#{x[0]}"><span class="k"><span class="sla-cn">{i:02d}.</span> {x[1]}</span><b>{x[2]}</b><small>{x[3]}</small><span class="go">Explore →</span></a>' for i,x in enumerate(SEC,1))
    det="".join(f'<details class="s" id="{x[0]}"{" open" if i==1 else ""}><summary><span class="sla-num" aria-hidden="true">{i:02d}</span><span class="sr-only">Section {i:02d}: </span>{x[4]}</summary>{x[5]}</details>' for i,x in enumerate(SEC,1))
    body=(f'<h1>{name} Careers</h1><p class="sub">BootCamp | OmniPath Career Studio | Agentic AI Learner Twin For Career Coaching</p>'
     f'<p style="color:#fff">{s["story"]}</p><div class="ctas">{btn}</div><div class="tags"><span>GICS {code}</span><span>20 learner personas</span><span>10 agents</span><span>{n} requirements</span><span>Illustrative</span></div><div class="cards">{cards}</div>'
     '<p><button class="btn" type="button" onclick="document.querySelectorAll(\'details\').forEach(function(d){d.open=true})">Expand all sections</button></p>'+det)
    (d/"index.html").write_text(shell(f"Career Coaching: {name}",[("../../../../../index.html","← HR Hub"),("../index.html","All career sectors")],f"SuccessLabs Academy · HR06 · {code} {name}",s["quote"],body,567+k,s["soft"],fine))
    return n

S=A+B
counts=[build(k,s) for k,s in enumerate(S)]
cards="".join(f'<div class="card"><span class="k">{k:02d} · GICS {s["gics"]}</span><b>{s["name"]} Careers</b><small>{s["title"]}. Roles such as {s["roles"]}.</small><a class="go" href="{s["slug"]}/index.html">Open case →</a><a class="go" href="{s["slug"]}/omnipath-delivery-workbook.xlsx" download>Workbook →</a></div>' for k,s in enumerate(S,1))
body=(f'<h1>Career Coach BootCamp</h1><p class="sub">Agentic AI Learner Twin · 11 sector career tracks</p><p style="color:#fff">Pick the sector your learner is building a career in. Each track has 520 shared requirements and 20 of its own.</p>'
 f'<div class="cards">{cards}</div><p><a class="btn" href="../index.html">Core pack, all sectors</a></p>')
(OUT/"index.html").write_text(shell("Career Coach BootCamp Sectors",[("../../../../index.html","← HR Hub"),("../../learning-mobility-sectors/index.html","HR06 sectors")],"SuccessLabs Academy · HR06 · Career coaching","One coach, many sectors, and every learner answered with care.",body,578,("Today I will learn one sector's words before I advise.","I coach the person in their own context.","I see learners finding their way in every sector.","I am grateful to learners who teach me their work."),"All studios, employers, people and results are fictional and illustrative. Nothing here is tested on an LMS."))
# links from the core pack and the HR06 hub
p=CORE/"index.html"; h=p.read_text()
h=h.replace("<br><small>Dr. Niladri Bihari Nayak, Founder and Enterprise Architect, SuccessLabs Academy</small>","<br><small>SuccessLabs Academy</small>")
if 'href="sectors/index.html"' not in h:
    h,m=re.subn(r'(<div class="cards">)',r'<p><a class="btn" href="sectors/index.html">11 sector career tracks →</a></p>\1',h,count=1); assert m==1
h=h.replace("This is a bonus case outside the 11 GICS sector packs.",'This is the core pack; see the <a href="sectors/index.html">11 sector career tracks</a>.'); p.write_text(h)
p=H/"learning-mobility-sectors/index.html"; h=p.read_text()
if "career-coach-learner-twin/sectors/" not in h:
    old='<a class="go" href="../career-coach-learner-twin/index.html">Case pack →</a>'; assert old in h
    p.write_text(h.replace(old,old+' <a class="go" href="../career-coach-learner-twin/sectors/index.html">11 sector tracks →</a>'))
print(counts,sum(counts))
