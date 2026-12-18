#!/usr/bin/env python3
"""Build an Audit BootCamp case pack (AI audit of one enterprise domain) for one or more sectors.

Usage: AUDIT_STREAM=HRAU01 python3 scripts/audit/build_audit_case.py [--only 01-ENE-energy]
Reads: the HR02 case page for the sector (company context, 16 case-study personas, page shell) and audit_content.py.
Writes per sector: index.html, business-requirements.csv, delivery workbook (.xlsx), AI prompt library (.md/.csv),
AI skill library (.zip), case.spec.json. Nothing is tenant-tested; everything beyond the owner's map is Illustrative.
"""
import argparse, csv, glob, html, json, os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from audit_content import *

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HR_ROOT = os.path.join(REPO, DOMAIN_TOPS["HR"], "HR02-ATA2-Architecting-Autonomous-Talent-Acquisition")
CODE = os.environ.get("AUDIT_STREAM", "HRAU01")
ST = next(x for x in STREAMS if x[0] == CODE)
DOM, FOLDER, ABBR, TITLE, PROD = ST[1], ST[2], ST[3], ST[4], ST[5]
DI = DOMAIN_INFO[DOM]
NOUN, LIMEDOM = DI["noun"], DI["lime"]
STREAM_ROOT = os.path.join(REPO, DOMAIN_TOPS[DOM], FOLDER)
CR, SLUG, RG = "AU01", "ai-audit", "Audit role"
PAGES = "https://nbnayak88.github.io/learning-township/"
LIME = PAGES + "lime12/"
e = html.escape
STREAM_ANCHOR = {"Enterprise Architect": "enterprise", "Business Architect": "business", "Data Architect": "data", "Application Architect": "application",
                 "Technology Architect": "technology", "AI Architect": "ai", "Security Architect": "security", "UI-UX Architect": "uiux",
                 "Infrastructure Architect": "infrastructure", "Integration Architect": "integration", "Domain Architect": "domain", "Industry Architect": "industry"}
BENEFIT = ["accountability for every AI use is clear", "no AI runs unseen", "the audit effort matches the risk", "harm is looked for before launch",
           "the audit is independent and has a clear mandate", "the audit tests what matters and nothing is missed", "evidence is ready when the auditors need it",
           "the AI is tested in practice and not only on paper", "findings are rated fairly and fixed at the root", "the board gets an opinion it can rely on"]


def load_hr(sector_key):
    hr_dir = SECTORS[sector_key]["hr_dir"]
    pages = [p for p in glob.glob(os.path.join(HR_ROOT, hr_dir, "05-Ultimate", "bootcamp", "*-smartrecruiters", "index.html")) if "esports" not in p]
    assert len(pages) == 1, (sector_key, pages)
    t = open(pages[0], encoding="utf-8").read()
    reqs = list(csv.DictReader(open(os.path.join(os.path.dirname(pages[0]), "business-requirements.csv"), encoding="utf-8-sig")))
    pers = {}
    for r in reqs:
        if r["Persona group"] == "Case-study persona":
            pers[r["Persona ID"]] = dict(id=r["Persona ID"], name=r["Persona name"], des=r["Designation"], lime=r["LIME 12 stream"], group="Case-study persona", origin="Persona card")
    ctx = re.search(r'<section class="article" id="context">(.*?)</section>', t, re.S).group(1)
    lead = re.search(r'<p class="lead">(.*?)</p>', ctx).group(1)
    rows = [(a, b) for a, b in re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td></tr>", ctx) if a in ("Scale", "Mix", "Assets", "Network", "Landscape", "Scope", "Founding")]
    h1 = re.search(r"<h1>(.*?)<br>", t).group(1)
    return dict(html=t, personas=list(pers.values()), lead=lead, rows=rows, company=h1)


def build_personas(S, hr):
    P = [dict(p) for p in hr["personas"]]
    assert len(P) == 16
    for i, (role, lime, _) in enumerate(ROLES, 1):
        P.append(dict(id=f"{S['code']}-R{i:02d}", name=role, des=f"{role}, {S['short']}", lime=lime, group=RG, origin="Synthetic role"))
    for i, (role, lime, _) in enumerate(AI_ROLES, 1):
        P.append(dict(id=f"{S['code']}-A{i:02d}", name=role, des=f"{role}, {S['short']}", lime=lime, group="AI-driven role", origin="Synthetic role"))
    return P


def ctxvars(S, pi, si):
    g = lambda lst, k: lst[k % len(lst)]
    return dict(ai=g(S["ai"], pi + si), ai2=g(S["ai"], pi + si + 1), pop=g(S["pops"], pi + si), event=g(S["events"], pi * 2 + si), rule=S["rule"], sys=S["sys"])


def gen_reqs(S, P):
    rows, n = [], 0
    focus = {r[0]: r[2] for r in ROLES + AI_ROLES}
    for pi, p in enumerate(P):
        for si, stage in enumerate(STAGES):
            v = ctxvars(S, pi, si)
            items = []
            if p["group"] == "Case-study persona":
                items.append((TEMPLATES[si][pi % 4].format(**v), VERIFY[si], "Must" if si in (1, 2, 7) else "Should"))
                items.append((f"Give the {p['des']} a clear, role-appropriate view of {VIEWS[si].format(**v)}.", "Inspection", "Should" if si != 9 or pi % 4 else "Could"))
            else:
                if si % 2 == 0:
                    txt = TEMPLATES[si][(pi + si) % 4].format(**v)
                else:
                    txt = f"Let the {p['name']} {STAGE_ACTION[si]} for {v['ai']}, {focus[p['name']][si % 3]}."
                pr = "Must" if si in (1, 2, 7) else ("Could" if (si == 9 and pi % 3 == 0) else "Should")
                items.append((txt, VERIFY[si], pr))
            for txt, ver, pr in items:
                n += 1
                rows.append(dict(id=f"{S['code']}-{CR}-{n:03d}", persona=p["id"], pname=p["name"], des=p["des"], group=p["group"], lime=p["lime"],
                                 stage=stage, text=txt, priority=pr, verify=ver, label="Illustrative"))
    return rows


def gen_stories(S, R):
    out = []
    for i, r in enumerate(R, 1):
        si = STAGES.index(r["stage"])
        body = r["text"].rstrip(".")
        out.append(dict(id=f"US-{S['code']}-{i:03d}", req=r["id"], persona=r["persona"], epic=r["stage"],
                        text=f"As the {r['des']}, I need the following in place: {body[0].lower() + body[1:]}, so that {BENEFIT[si]}.",
                        accept=f"{r['verify']} evidence is available to a named reviewer, and the result is recorded against {r['id']}."))
    return out


def gen_tests(S, R, US):
    T = []
    for i, (r, u) in enumerate(zip(R, US), 1):
        T.append(dict(id=f"TC-{S['code']}-{i:03d}", req=r["id"], story=u["id"], title=f"Verify {r['stage'].lower()}: {r['text'][:80].rstrip(' .,')}",
                      method=r["verify"], steps=f"1. Open the evidence for {r['id']}. 2. Check it against the requirement wording. 3. Record who checked and when.",
                      expected="Requirement is met in the proposed design, or the gap is logged as a finding.", status="Not run"))
    cross = [(f"Cross-cutting: {ev}", f"Walk through what the audit does about {S['ai'][i % 3]} when {ev}: inventory, tier, impact assessment, test, finding and report.") for i, ev in enumerate(S["events"])]
    cross += [("Cross-cutting: unregistered AI found during fieldwork", "Fieldwork finds an AI feature that is not in the inventory. Confirm it is registered, tiered and scoped before the opinion is given."),
              ("Cross-cutting: two Critical findings in one audit", "Two Critical findings are raised. Confirm immediate containment starts and a re-audit is triggered."),
              ("Cross-cutting: audit agent output contains an unsupported claim", "A drafting assistant states a conclusion with no evidence. Confirm the reviewer removes it and the incident is logged.")]
    for j, (title, steps) in enumerate(cross, 1):
        T.append(dict(id=f"TC-{S['code']}-X{j:02d}", req="Cross-cutting", story="", title=title, method="Walkthrough", steps=steps,
                      expected="The audit stops or escalates before an opinion is given on incomplete evidence.", status="Not run"))
    return T


def gen_usecases(S, P, R):
    U = []
    for i, (name, level, si, owner, does, never, guard) in enumerate(USECASES, 1):
        op = next(p for p in P if p["name"] == owner)
        reqs = [r["id"] for r in R if r["persona"] == op["id"] and r["stage"] == STAGES[si]][:2] or [r["id"] for r in R if r["persona"] == op["id"]][:2]
        U.append(dict(id=f"AIU-{S['code']}-{i:02d}", name=name, level=level, stage=STAGES[si], owner=op["id"], owner_name=op["name"], does=does, never=never, guard=guard, reqs=reqs))
    return U


def gen_prompts(S, U):
    out, n = [], 0
    for u in U:
        for kind, tpl in PROMPT_KINDS:
            n += 1
            body = (f"Role: you assist the {u['owner_name']} at {S['short']}. Use case: {u['name']} ({u['id']}). "
                    + tpl.format(pop=S["pops"][n % len(S["pops"])], ai=S["ai"][n % len(S["ai"])], rule=S["rule"]))
            out.append(dict(id=f"PR-{S['code']}-{n:03d}", usecase=u["id"], kind=kind, stage=u["stage"], persona=u["owner"], prompt=body,
                            guard=f"Never: {u['never'].lower()} {u['guard']}", human=f"{u['owner_name']} reviews the output before any use."))
    return out


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def gen_skills(S, U):
    files = {}
    for u in U:
        nm = f"{S['prefix']}-{slug(u['name'])}"
        files[f"{nm}/SKILL.md"] = (f"---\nname: {nm}\ndescription: {u['does']} For {S['short']} ({S['sector']}) AI audit; bounded assistant, human approval required. Use when the {u['owner_name']} asks for this task.\n---\n\n"
                                   f"# {u['name']} ({u['id']})\n\nAutonomy level: {u['level']}. Stage: {u['stage']}. Accountable human: {u['owner_name']}.\n\n"
                                   f"## What it does\n{u['does']}\n\n## What it must never do\n{u['never']}\n\n## Guardrails\n{u['guard']}\n\n"
                                   "## Steps\n1. Confirm the approved inputs are supplied; ask for any that are missing.\n2. Produce the output and label what is scenario, measured or unsure.\n"
                                   f"3. Hand over to the {u['owner_name']} for review. Do not act on the result.\n\n"
                                   f"## Limits\nWorks only on the evidence the user supplies. Follows {S['rule']}. Illustrative; not tenant-tested.\n")
    for nm, desc in UTILITY:
        files[f"{S['prefix']}-{nm}/SKILL.md"] = (f"---\nname: {S['prefix']}-{nm}\ndescription: {desc} Utility skill for {S['short']} AI audit.\n---\n\n# {nm.replace('-', ' ').title()}\n\n{desc}\n\n"
                                                  f"## Steps\n1. Ask for the inputs listed by the requester.\n2. Apply {S['rule']}.\n3. Return findings; never change a record or issue an opinion.\n")
    files["INDEX.md"] = "# AI skill library\n\n" + "\n".join(f"- {k.split('/')[0]}" for k in files if k.endswith("SKILL.md")) + "\n\nIllustrative baseline. Not tenant-tested.\n"
    return files


FIT = [
 ("AI inventory", "Which AI features are switched on in the tenant, plus in-house, API and SaaS models, must be listed in one inventory", "cond", "Conditional", "Pull the feature and configuration list from each system and compare it with the inventory; confirm what the tenant exposes.", "Every live AI feature has an inventory entry and an owner."),
 ("Roles and change history", f"Role-based permissions and change history are standard behaviour in {DI['suite']}", "doc", "Documented by SAP", "Use them as audit evidence; check that the exports cover the audit period.", "Evidence export covers the full period and every in-scope role."),
 ("Joule and agent logs", "Interaction and action logs for assistants and agents may need configuration and a retention period", "cond", "Conditional", "Confirm what is logged and for how long; the map asks for 180 days.", "Logs for 180 days can be produced for any sampled interaction."),
 ("Human override", "A person can review, change or reverse an AI result (human-in-the-loop, on-the-loop or over-the-loop)", "gate", "Governance gate", "Name the override level for each system and record each override.", "Every sampled AI decision shows who could override it and whether they did."),
 ("Fairness and robustness testing", "Testing for bias, accuracy drift and prompt injection sits outside the standard product", "cond", "Conditional", "Plan independent tests with test data the audit controls.", "Results are repeatable by a second tester."),
 ("Risk tiering and AIIA", "Eight-factor scoring and the pre-deployment impact assessment are governance processes, not product features", "gate", "Governance gate", "Run them in the governance tool or register of the enterprise's choice.", "No Tier 2 to 4 system goes live without a signed AIIA."),
 ("AI vulnerability and penetration testing", "Testing a vendor-hosted service needs the vendor's permission and process", "lim", "Limit noted", "Agree the vendor route and dates early; the map asks for a test within 12 months.", "A dated test report exists for each in-scope system."),
 ("Incident reporting within 6 hours", "The 6-hour CERT-In reporting window is an enterprise duty, not a product function", "gate", "Governance gate", "Test the alert-to-report path end to end where Indian operations apply.", "A rehearsal reaches the regulator contact within the window."),
 ("Third-party AI inside SaaS", "A vendor can add AI features to a service the enterprise already uses", "cond", "Conditional", "Add vendor release notes to the inventory review and ask each vendor for its AI controls.", "New vendor AI is registered before it is used."),
 ("Evidence register", "Audit evidence, findings and corrective actions need one traceable register", "cond", "Conditional", "Pick the register and keep it independent of the audited teams.", "Each finding links to evidence and a corrective action."),
 ("Contestability", "People affected by an AI result need a way to question it", "gate", "Governance gate", "Describe the route, the response time and who decides.", "A sampled challenge was answered within the stated time."),
 ("Product naming", "SAP product and feature names change between releases", "lim", "Limit noted", "Use the current name in new material and re-verify before each build.", "Names match the customer's contract and release."),
]


def th(cells):
    return "<tr>" + "".join(f'<th scope="col">{e(c)}</th>' for c in cells) + "</tr>"


def table(head, rows, raw=False):
    body = "".join("<tr>" + "".join(f"<td>{c if raw else e(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="scroll"><table><thead>{th(head)}</thead><tbody>{body}</tbody></table></div>'


def level_section():
    rows = [("Foundation", "Developer level · ■□□□ 1 of 4", "Learn the audit process and the words: policy, inventory, tier, impact assessment, evidence, finding, opinion.", "Read the map; build an AI inventory entry; score one system on the eight factors"),
            ("Essentials", "Consulting level · ■■□□ 2 of 4", "Plan and run a small AI audit: scope, sampling, evidence requests, interviews and a draft finding list.", "Workshops, requirements, evidence request list, test plan, draft findings"),
            ("Advanced", "Architect level · ■■■□ 3 of 4", "Design the audit and control architecture: tiering, the nine core domains, agent controls, logging, testing and contestability.", "Control architecture, test design, agent boundaries, severity and CAP rules"),
            ("Ultimate", "CXO level · ■■■■ 4 of 4", "Decide on assurance: read an opinion, set risk appetite, fund remediation and ask for a re-audit.", "Opinion review, maturity roadmap, risk appetite, go or no-go decisions")]
    lv = "".join(f'<tr><th scope="row">{n}<br><small>{sm}</small></th><td>{e(obj)}</td><td>{e(prep)}</td><td>{"This case study<br>" if n == "Ultimate" else ""}<a href="../../../../sectoral-case-studies/#levels">Level overview</a></td></tr>' for n, sm, obj, prep in rows)
    marks = [("context", "Enterprise context", "Aware Practise Practise Lead"), ("story", "Story", "Practise Practise Practise Lead"), ("architecture", "Architecture", "Practise Practise Lead Practise"),
             ("fitgap", "Fit-gap and decisions", "Aware Lead Lead Practise"), ("requirements", "Business requirements", "Practise Lead Practise Aware"), ("lime12", "LIME 12 mapping", "Aware Aware Lead Practise"),
             ("delivery-pack", "Delivery pack: stories, tests, AI use cases, Activate", "Lead Lead Practise Aware"), ("resources", "Online resources and libraries", "Lead Practise Practise Aware"),
             ("business-case", "Business case", "Aware Practise Practise Lead"), ("next", "Where this continues", "Aware Aware Practise Practise")]
    cls = {"Aware": "m1", "Practise": "m2", "Lead": "m3"}
    mk = "".join(f'<tr><th scope="row"><a href="#{a}">{e(t)}</a></th>' + "".join(f'<td class="m {cls[w]}">{w}</td>' for w in m.split()) + "</tr>" for a, t, m in marks)
    return ('<section class="article" id="levels"><h2>BootCamp levels: Foundation to Ultimate</h2><p class="sla-lvnote"><b>BootCamp is not available for the Origin Story or Pre-Foundation (BaseCamp).</b> It starts at Foundation and gets harder through Essentials, Advanced and Ultimate.</p>'
            '<div class="sla-lvwrap"><table class="sla-lv" style="min-width:640px"><thead><tr><th scope="col">Level</th><th scope="col">Learning objective</th><th scope="col">What you can prepare</th><th scope="col">Open</th></tr></thead><tbody>' + lv + '</tbody></table></div>'
            '<h3>Which sections matter at your level</h3><div class="sla-lvwrap"><table class="sla-lv" style="min-width:520px"><thead><tr><th scope="col">BootCamp section</th><th scope="col">Foundation<small>Developer level</small></th><th scope="col">Essentials<small>Consulting level</small></th><th scope="col">Advanced<small>Architect level</small></th><th scope="col">Ultimate<small>CXO level</small></th></tr></thead><tbody>' + mk + '</tbody></table></div>'
            '<p class="sla-lvnote">Lead: produce and defend it · Practise: apply it · Aware: read it. A suggested study guide; every section stays open to every level.</p>'
            '<p class="sla-lvnote"><a href="../../../../sectoral-case-studies/#levels">Compare all six levels</a></p></section><!--/sla-levels-->')


def build_page(S, key, hr, P, R, US, T, U, PR, skills):
    t = hr["html"]
    pre = t[: t.index('<main id="main">')]
    post = t[t.index("<footer>"):]
    title = f"BootCamp | {CODE} | {TITLE} | {PROD} | {S['short']} AI Audit Studio"
    pre = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", pre, 1, re.S)
    pre = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(re.sub("<[^>]+>", "", hr["company"]))} (fictional): an audit of AI in {NOUN} using a one-page audit map, and {len(R)} business requirements for the {CODE} {S["sector"]} Ultimate Bootcamp.">', pre, 1)
    pre = pre.replace("SuccessLabs HR02", "SuccessLabs " + CODE)
    pre = re.sub(r'<div class="ev">HR02[^<]*</div>', f'<div class="ev">{CODE} · {e(S["sector"])} · Ultimate Bootcamp</div>', pre, 1)
    pre = re.sub(r'<p class="sla-hq">.*?</p>', f'<p class="sla-hq">“{e(S["quotes"][0])}”</p>', pre, 1, re.S)
    # nav: HR keeps a link to the talent acquisition hub; other domains drop the HR-only link and relabel
    if DOM == "HR":
        pre = re.sub(r'<a href="[^"]*HR02b[^"]*">[^<]*</a>', '<a href="../../../../../HR02-ATA2-Architecting-Autonomous-Talent-Acquisition/sectoral-case-studies/index.html">HR02 · Talent Acquisition</a>', pre)
    else:
        pre = re.sub(r'<a href="[^"]*HR02b[^"]*">[^<]*</a>', '', pre)
        pre = pre.replace('aria-label="HR navigation"', f'aria-label="{DI["nav"]}"').replace("← HR Hub", "← " + DI["hub"])
        if not DI["has_hub"]:  # no domain hub page exists yet: send the back link to the domain in LIME 12 instead
            pre = re.sub(r'<a href="[^"]*index\.html">← [^<]*Hub</a>', f'<a href="{LIME}#{LIMEDOM}">← {DI["noun"].title()} in LIME 12</a>', pre, 1)
    co = hr["company"]
    n_r, n_p = len(R), len(P)
    grp = {g: sum(1 for p in P if p["group"] == g) for g in ("Case-study persona", RG, "AI-driven role")}
    hero = (f'<section class="hero"><h1>{co}<br><em>BootCamp | {CODE} | {TITLE} | {e(PROD)}</em></h1>'
            f'<p>From trusting an AI to proving it: a one-page audit process applied to {e(S["ai"][0])} and its neighbours, so the board gets an opinion backed by evidence, for the same fictional enterprise as {DI["same"]}.</p>'
            '<div class="ctas"><a class="btn b1 sla-lvbtn" href="#levels">BootCamp levels</a><a class="btn b1" href="#story">The story</a><a class="btn b1" href="#architecture">Audit architecture</a><a class="btn b2" href="#fitgap">Fit-gap and decisions</a>'
            f'<a class="btn b4" href="#requirements">{n_r} business requirements</a><a class="btn b4" href="#lime12">LIME 12 map</a><a class="btn b4" href="#delivery-pack">Delivery pack</a><a class="btn b4" href="#resources">Online resources</a><a class="btn b3" href="#business-case">Read the business case</a></div>'
            f'<div class="tags"><span>{e(S["sector"])} (fictional enterprise)</span><span>AI audit of {NOUN}</span><span>{n_r} business requirements</span><span>{n_p} personas incl. audit and AI-driven roles</span><span>{len(U)} AI agentic use cases</span></div></section>'
            '<div class="grid">'
            '<a class="card" href="#story"><span class="k">STORY</span><b>Speed or proof</b><small>' + e(S["tension"]) + '</small><span class="go">Explore →</span></a>'
            '<a class="card" href="#architecture"><span class="k">ARCHITECTURE</span><b>The whole audit on one page</b><small>Inputs, the six-step audit core and the outcomes, with tiers, time limits and maturity levels.</small><span class="go">Explore →</span></a>'
            f'<a class="card" href="#fitgap"><span class="k">FIT-GAP</span><b>Decisions and limits</b><small>Where the {NOUN} AI estate supports the audit and what must be confirmed in a tenant.</small><span class="go">Explore →</span></a>'
            f'<a class="card" href="#requirements"><span class="k">REQUIREMENTS</span><b>{n_r} business requirements</b><small>Sector-specific, covering all {n_p} personas across ten stages.</small><span class="go">Explore →</span></a>'
            f'<a class="card" href="#delivery-pack"><span class="k">DELIVERY PACK</span><b>Stories, tests, AI use cases, Activate plan</b><small>{len(US)} user stories, {len(T)} test scripts, {len(U)} AI agentic use cases and a workbook.</small><span class="go">Explore →</span></a>'
            '<a class="card" href="#resources"><span class="k">ONLINE RESOURCES</span><b>Workbook, prompts and skills</b><small>Downloads for the workbook, requirements, AI prompt library and AI skill library.</small><span class="go">Open →</span></a></div>')
    ctx_rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in hr["rows"])
    lead = re.sub(r"hiring architecture", "AI audit architecture", hr["lead"])
    ctx = (f'<section class="article" id="context"><h2>Enterprise context</h2><p class="lead">{lead}</p><div class="scroll"><table><thead><tr><th scope="col">Attribute</th><th scope="col">Source baseline</th></tr></thead><tbody>{ctx_rows}'
           f'<tr><td>AI audit scope</td><td>{e(S["scope"])}</td></tr>'
           f'<tr><td>AI systems in scope (illustrative)</td><td>{e("; ".join(S["ai"]))}</td></tr></tbody></table></div>'
           f'<p class="note">Fictional baselines or targets taken from {DI["same"]} of this case; no achieved outcome is asserted. The AI systems named here are teaching examples, not a record of what any real enterprise runs.</p></section>')
    ev0, ev1, ev2 = S["events"]
    story = (f'<section class="article" id="story"><h2>Speed Or Proof</h2><p class="lead">{e(S["tension"])}</p>'
             f'<p><b>Choose first:</b> Extend {e(S["ai"][0])} now to meet {DI["plan"]}, hold the extension until the inventory, tier and audit are complete, or extend it in steps with a human check on every {DI["unit"]}?</p>'
             f'<p><b>Evidence reveal:</b> After {e(ev0)}, the inventory shows five AI systems in {NOUN}, but the system configuration lists seven. Two were switched on inside {e(S["sys"].split(",")[0])} and were never registered. Until both have an owner, a tier and an impact assessment, no honest opinion can be given.</p>'
             f'<p><b>Counterexample:</b> Speed and {DI["units"]} improve while an unregistered feature {DI["quiet"]}, nobody can override it, and the logs are kept for only a few days.</p>'
             '<h3>Synthetic identifiers</h3>' + table(["Item", "Object", "Role in the story"], [
                 [f"SYS-{S['code']}-01", "AI system", S["ai"][0].capitalize()], [f"SYS-{S['code']}-02", "AI system", S["ai"][1].capitalize()],
                 [f"EVT-{S['code']}-01", "Trigger", ev0.capitalize()], [f"AUD-{S['code']}-01", "Audit", f"Independent audit of {NOUN} AI, reporting an assurance opinion"]])
             + '<p class="note">Identifiers are synthetic teaching records, illustrative to this page; none refers to a real person, system or tenant. The story is Illustrative and written for this pack.</p></section>')
    zones = [["1. Pre-audit inputs", "Section 4 to 6 and 8 to 11", "Governance and inventory; eight-factor risk tiering; the controls and security operations pack (nine core domains, GenAI, RAG and agent controls, AI vulnerability testing, logs, contestability)."],
             ["2. Core audit process", "Section 7", "Initiation, risk and scoping, planning, fieldwork, analysis, reporting. It tests design and operating effectiveness, and reporting loops back to initiation."],
             ["3. Audit outcomes", "Section 12 and 13", "An assurance opinion, rated findings with corrective action plans, and a five-level maturity model."]]
    tiers = [["Tier 1", "8 to 12", "Lowest inherent risk"], ["Tier 2", "13 to 19", "Pre-deployment impact assessment is mandatory from here"], ["Tier 3", "20 to 26", "Higher inherent risk"], ["Tier 4", "27 to 32", "Highest inherent risk"]]
    sev = [["Critical", "Immediate containment; 2 or more Critical findings means a re-audit"], ["High", "Escalated"], ["Moderate", "30-day plan and 60-day fix"], ["Low", "3-month fix"]]
    opin = [["Satisfactory", "Controls work as designed and in practice"], ["With Reservations", "Mostly sound, with named exceptions"], ["Requires Significant Improvement", "Material weaknesses to fix"], ["Unsatisfactory", "A mandatory re-audit within 3 months"]]
    mat = [["L1", "Ad hoc"], ["L2", "Repeatable"], ["L3", "Defined"], ["L4", "Managed"], ["L5", "Optimising"]]
    arch = ('<section class="article" id="architecture"><h2>Audit architecture</h2>'
            '<p class="lead">The audit process fits on one page: inputs the enterprise must have ready, a six-step core the auditors run, and outcomes the board can use. A fact answers one question only.</p>'
            '<ol class="flow"><li><b>7.1 Initiation</b>Mandate, independence, engagement letter</li><li><b>7.2 Risk and scoping</b>Validate tier, SoA, external obligations</li><li><b>7.3 Audit planning</b>Sampling, test plan, evidence request list</li><li><b>7.4 Fieldwork</b>Interviews, live demos, technical AI tests</li><li><b>7.5 Analysis</b>Root cause, severity rating, draft report</li><li><b>7.6 Reporting</b>Final opinion, CAP tracking and closure</li><li class=held><b>Back to 7.1</b>Reporting loops into the next initiation</li></ol>'
            '<h3>The map in three zones</h3>' + table(["Zone", "Map sections", "What it holds"], zones)
            + '<h3>Who owns each decision</h3>' + table(["Decision", "Accountable owner", "Boundary"], [
                ["AI policy and RACI", "Board with the accountable executive", "The policy is board-approved; exceptions are time-limited"],
                ["AI inventory and tier", "AI system owner and AI risk manager", "No Tier 2 to 4 system launches without an impact assessment"],
                ["Audit mandate and opinion", "Chief audit executive", "Independent of the teams audited"],
                ["Technical tests", "Lead AI auditor with the technical tester", "Safe environment; results kept unaltered"],
                ["Corrective actions", "System owner, verified by the remediation coordinator", "Closure needs verified root-cause evidence"],
                ["AI help inside the audit", "AI audit governance lead", "Assistants draft and check; a named human decides"]])
            + '<h3>Risk tiers (section 5)</h3><p>Score eight factors F1 to F8 from 1 to 4 to get an inherent-risk total of 8 to 32.</p>' + table(["Tier", "Total score", "Note"], tiers)
            + '<h3>Findings and corrective action limits (section 12)</h3>' + table(["Severity", "What must happen"], sev)
            + '<h3>Assurance opinion (section 12.4)</h3>' + table(["Opinion", "Plain meaning (illustrative)"], opin)
            + '<h3>Maturity (section 13)</h3>' + table(["Level", "Name"], mat) + '<p>The weakest-link rule applies: the overall maturity is the lowest level among the 9 core domains.</p>'
            '<p class="note">The tiers, time limits, opinion names and maturity levels come from the owner-supplied map. Plain meanings and the names of the nine core domains are Illustrative and must be matched to the full framework text before use.</p></section>')
    fit = ('<section class="article" id="fitgap"><h2>Fit-gap and decisions</h2><p class="lead">Fit labels describe the proposed design, not a tested tenant. Product statements were not re-verified against live SAP pages in this build.</p>'
           '<div class="scroll"><table><thead>' + th(["Area", "Position taken", "Fit", "Decision / action", "Acceptance signal"]) + '</thead><tbody>'
           + "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td><span class="fit f-{c}">{d}</span></td><td>{e(f)}</td><td>{e(g)}</td></tr>' for a, b, c, d, f, g in FIT)
           + '</tbody></table></div><p class="note">Sector rule applied in every row: ' + e(S["rule"]) + '.</p></section>')
    cov = "".join(f'<tr><td>{p["id"]}</td><td>{e(p["name"])}</td><td>{e(p["des"])}</td><td>{p["group"]}</td><td>{p["origin"]}</td><td>{p["lime"]}</td><td>{sum(1 for r in R if r["persona"] == p["id"])}</td></tr>' for p in P)
    opts = ""
    for g in ("Case-study persona", RG, "AI-driven role"):
        opts += f'<optgroup label="{g}">' + "".join(f'<option value="{p["id"]}">{p["id"]} · {e(p["name"])}</option>' for p in P if p["group"] == g) + "</optgroup>"
    rr = "".join(f'<tr data-p="{r["persona"]}" data-g="{r["group"]}" data-s="{e(r["stage"])}" data-r="{r["priority"]}"><td>{r["id"]}</td><td>{r["persona"]}<br><span class="note">{e(r["pname"])} · {r["lime"]}</span></td><td>{e(r["stage"])}</td><td>{e(r["text"])}</td><td><span class="prio p-{r["priority"].lower()}">{r["priority"]}</span></td><td>{r["verify"]}</td></tr>' for r in R)
    reqs = (f'<section class="article" id="requirements"><h2>Business requirements baseline</h2><p class="lead">{n_r} proposed business requirements for auditing AI in {NOUN} in {e(S["sector"].lower())}, covering all {n_p} personas ({grp["Case-study persona"]} case-study personas, {grp[RG]} audit roles, {grp["AI-driven role"]} AI-driven roles) across the ten stages from governance to reporting.</p>'
            f'<p class="note">How this baseline was built: the 16 case-study personas are the same as in {DI["same"]} of this case. The audit and AI-driven roles are synthetic roles added to this case; AI-driven roles always keep a named human accountable. Requirement wording is generated from the audit map and sector vocabulary, labelled Illustrative. It is a starting baseline for validation workshops, not an approved scope, and no requirement has been tested in a tenant. Priority is MoSCoW; the Verify column names the proposed acceptance method.</p>'
            f'<p><a class="btn b1" href="business-requirements.csv" download>Download all {n_r} requirements (CSV)</a></p>'
            f'<details class="cov"><summary>Persona coverage ({n_p} personas)</summary><div class="scroll"><table><thead>{th(["Persona ID", "Name", "Designation", "Group", "Origin", "LIME 12 stream", "Requirements"])}</thead><tbody>{cov}</tbody></table></div></details>'
            '<div class="req-tools"><div><label for="f-group">Persona group</label><select id="f-group"><option value="">All groups</option><option>Case-study persona</option><option>' + RG + '</option><option>AI-driven role</option></select></div>'
            f'<div><label for="f-persona">Persona</label><select id="f-persona"><option value="">All personas</option>{opts}</select></div>'
            '<div><label for="f-stage">Stage</label><select id="f-stage"><option value="">All stages</option>' + "".join(f"<option>{s}</option>" for s in STAGES) + '</select></div>'
            '<div><label for="f-prio">Priority</label><select id="f-prio"><option value="">All</option><option>Must</option><option>Should</option><option>Could</option></select></div>'
            '<div><label for="f-q">Search</label><input id="f-q" type="search" placeholder="e.g. inventory, tier, evidence, agent"></div></div>'
            '<div class="req-count" id="req-count" aria-live="polite"></div><div class="scroll reqbox" tabindex="0" aria-label="Business requirements table, scrollable"><table id="reqtable" class="reqtable"><thead><tr><th scope="col">ID</th><th scope="col">Persona</th><th scope="col">Stage</th><th scope="col">Requirement</th><th scope="col">Priority</th><th scope="col">Verify</th></tr></thead><tbody>'
            + rr + '</tbody></table></div></section>')
    by = {}
    for p in P:
        by.setdefault(p["lime"], []).append(p["id"])
    cnt = {k: sum(1 for r in R if r["lime"] == k) for k in by}
    lm = "".join(f'<tr><td><a href="{LIME}#{STREAM_ANCHOR[k]}" rel="noopener" target="_blank">{k}</a></td><td>{len(v)}</td><td>{cnt[k]}</td><td>{", ".join(v[:3])}{" and %d more" % (len(v) - 3) if len(v) > 3 else ""}</td></tr>' for k, v in sorted(by.items(), key=lambda x: -cnt[x[0]]))
    lime = (f'<section class="article" id="lime12"><h2>Where this sits in LIME 12</h2><p class="lead">This case is one cell of the LIME 12 dashboard: a World of Work sector, the {NOUN} enterprise domain and the AI Architecture stream, with every persona mapped to an architecture stream.</p>'
            '<div class="scroll"><table><thead><tr><th scope="col">LIME 12 axis</th><th scope="col">This case</th><th scope="col">Open in LIME 12</th></tr></thead><tbody>'
            f'<tr><td>World of Work sector</td><td>{e(S["sector"])}</td><td><a href="{LIME}#{S["lime"]}" rel="noopener" target="_blank">Open in LIME 12</a></td></tr>'
            f'<tr><td>Enterprise domain</td><td>{NOUN}: the audit looks at the AI used in this domain</td><td><a href="{LIME}#{LIMEDOM}" rel="noopener" target="_blank">Open the {NOUN} domain</a></td></tr>'
            f'<tr><td>Architecture stream (primary)</td><td>AI Architect: the AI estate, controls and evidence</td><td><a href="{LIME}#ai" rel="noopener" target="_blank">Open AI Architecture</a></td></tr>'
            f'<tr><td>Dashboard</td><td>LIME 12: 12 architecture streams, 7 enterprise domains, 20 SuperLabs, 11 sectors</td><td><a href="{LIME}" rel="noopener" target="_blank">Open the LIME 12 dashboard</a></td></tr>'
            '<tr><td>Sector case-study hub</td><td>All 11 sectors in this series</td><td><a href="../../../../sectoral-case-studies/">Open the hub</a></td></tr></tbody></table></div>'
            '<h3>Personas by architecture stream</h3><div class="scroll"><table><thead><tr><th scope="col">Stream</th><th scope="col">Personas</th><th scope="col">Requirements</th><th scope="col">Examples</th></tr></thead><tbody>' + lm + '</tbody></table></div>'
            '<p class="note">The stream mapping is a proposed teaching alignment, not an official role taxonomy.</p></section>')
    must = sum(1 for r in R if r["priority"] == "Must")
    counts = [["Personas", n_p], ["Business requirements", n_r], ["User stories", len(US)], ["Test scripts (incl. 6 cross-cutting)", len(T)], ["AI agentic use cases", len(U)], ["AI prompts", len(PR)], ["AI skills (use-case plus utility)", len(skills) - 1]]
    phases = PHASES
    uc = [[u["id"], u["name"], u["level"], u["owner"], u["does"], u["never"]] for u in U]
    delivery = (f'<section class="article" id="delivery-pack"><h2>Standard delivery pack</h2><p class="lead">The same pack is carried by every case in this series: {n_p} personas, {n_r} business requirements, {len(US)} user stories, {len(T)} test scripts, {len(U)} AI agentic use cases, a prompt library, a skill library and a delivery workbook.</p>'
                f'<p><a class="btn b1" href="{S["prefix"]}-delivery-workbook.xlsx" download>Download the delivery workbook (.xlsx)</a> <a class="btn b1" href="business-requirements.csv" download>Requirements (CSV)</a></p>'
                '<h3>What is in the pack</h3>' + table(["Item", "Count"], counts) + f'<p class="note">{must} of {n_r} requirements are Must.</p>'
                '<h3>SAP Activate phases and gates</h3>' + table(["Phase", "Example deliverables", "Gate"], phases)
                + '<h3>AI agentic use cases</h3>' + table(["ID", "Use case", "Autonomy level", "Owner", "Does", "Never does"], uc)
                + '<p class="note">Autonomy levels: Monitor and Draft assist; Recommend proposes; Act with approval needs a human sign-off. No agent rates a finding as final, closes a corrective action or gives an opinion; a named human stays accountable. The pack is a proposed baseline for validation workshops. Nothing is tenant-tested.</p></section>')
    res = ('<section class="article" id="resources"><h2>Online resources and libraries</h2><p class="lead">Downloads for this case. Each opens or downloads directly, so nothing needs to be installed to read the prompts.</p><div class="grid">'
           f'<a class="card" href="{S["prefix"]}-delivery-workbook.xlsx" download><span class="k">EXCEL</span><b>Delivery workbook</b><small>Personas, requirements, stories, tests, AI use cases, prompts, fit-gap, Activate plan, RAID and traceability.</small><span class="go">Download →</span></a>'
           f'<a class="card" href="business-requirements.csv" download><span class="k">CSV</span><b>Business requirements</b><small>All {n_r} requirements with persona, stage, priority and verification.</small><span class="go">Download →</span></a>'
           f'<a class="card" href="ai-codex/{S["prefix"]}-ai-prompt-library.md"><span class="k">AI CODEX</span><b>AI prompt library ({len(PR)} prompts)</b><small>Copy-ready prompts by use case, with guardrails and a human check. Also as CSV.</small><span class="go">Open →</span></a>'
           f'<a class="card" href="ai-skills/{S["prefix"]}-ai-skill-library.zip" download><span class="k">AI SKILLS</span><b>AI skill library ({len(skills) - 1} SKILL.md files)</b><small>Skill files per use case plus four utility skills, as one zip.</small><span class="go">Download →</span></a></div>'
           '<p class="note">Case deck, solution blueprint document and talent architecture for this case are planned and not yet published. AI prompts and skills never rate a finding as final, close an action or give an opinion, and every output is reviewed by a named human. Nothing here is tenant-tested.</p></section>')
    nxt = ('<section class="article" id="next"><h2>Where this continues</h2><p class="lead">The Origin Story is Level 0: a separate story of how AI audit started in this enterprise, to be published and linked later. This bootcamp page is the Ultimate level, where learners conclude at CXO level.</p>'
           + table(["Level", "Continuation"], [["Pre-Foundation", "Learn the words: policy, inventory, tier, impact assessment, evidence, finding, opinion."],
                                              ["Foundation", "Build one inventory entry and score one system on the eight factors."],
                                              ["Essentials", "Plan a small audit with sampling and an evidence request list."],
                                              ["Advanced", "Design the control architecture and the technical tests, including agents and contestability."],
                                              ["Ultimate (this page)", "Read the opinion, fund the fixes and decide on re-audit. No assurance is achieved merely by completing a lesson."]])
           + '<p class="note"><a href="../../../../sectoral-case-studies/#levels">Compare all six levels</a></p></section>')
    biz = (f'<section class="lab" id="business-case"><h2>Business case</h2><p>Why the fictional enterprise audits AI in {NOUN}: the same {DI["decisions"]} are being speeded up by AI, and the board needs proof that the AI is counted, tiered, tested and open to challenge. The figures below are scenario targets, planned and unmeasured.</p>'
           + table(["Measure (scenario target)", "Why it matters"], [[f"100% of {NOUN} AI systems in the inventory with a named owner", "You cannot audit what you cannot see"], ["Every Tier 2 to 4 system has a signed impact assessment before launch", "Harm is looked for before people are affected"],
                                                                 ["All Critical findings contained immediately; Moderate fixes within 60 days", "Findings turn into change"], ["Overall maturity at L3 Defined or better, then L4 Managed", "The weakest-link rule shows the real level"]])
           + '<p><a class="btn b3" href="../../../../sectoral-case-studies/" rel="noopener">All sectoral case studies →</a></p></section>'
           '<div class="strip"><b>Delivery status:</b> Audit architecture, business requirements and delivery pack published as a proposed baseline. Configuration is proposed, not tenant-tested, and no operational outcome is claimed.</div>')
    srcs = ('<section class="article" id="sources"><h2>Sources and currency</h2><p class="note">The audit process, tiers, time limits, opinion names and maturity levels come from the owner-supplied one-page map (sections 4 to 13), 2026-12-18. All other wording is Illustrative. Product statements were not re-verified against live SAP pages in this build; release behaviour and names change, so re-check before relying on any limit or capability.</p><ul>'
            + "".join(f'<li>{e(n)}</li>' if u == "#" else f'<li><a href="{u}" rel="noopener" target="_blank">{e(n)}</a></li>' for n, u in SOURCES) + '</ul></section></main>')
    s = S["soft"]
    footer = re.sub(r'<footer>.*?</footer>', lambda m: (f'<footer><p class="sla-verse" data-off="115"><b lang="sa"></b><span></span></p><div class="sla-soft4"><div><b>Intention</b>{e(s[3])}</div><div><b>Affirmation</b>{e(s[0])}</div><div><b>Visualization</b>{e(s[1])}</div><div><b>Gratitude</b>{e(s[2])}</div></div>'
                                                      f'<p class="sla-fine">{e(S["short"])} is fictional. Illustrative learning architecture, not a live SAP product. © SuccessLabs Academy.</p></footer>'), post, 1, re.S)
    D = json.dumps({"l": S["quote_l"], "s": S["quotes"], "t": ["Count every AI first.", "Audit design and daily practice.", "Keep a human who can say no.", "Evidence before opinion.", "Fix the root cause, not the symptom."]}, ensure_ascii=False)
    footer = re.sub(r"var D=\{.*?\},el=document", lambda m: "var D=" + D + ",el=document", footer, 1, re.S)
    page = pre + '<main id="main">' + hero + level_section() + ctx + story + arch + fit + reqs + lime + delivery + res + nxt + biz + srcs + footer
    low = page.lower()
    others = [x for x in ("OmniMaterials",)]
    for bad in ["smartrecruiters", "hr02a", "hire-to", "eliM5".lower(), "github.com"] + [o.lower() for o in others]:
        assert bad not in low, (key, "leak", bad, low[low.index(bad) - 80: low.index(bad) + 80])
    if DOM != "HR":
        for bad in ("hr02", "hiring", "recruit", "applicant", "candidate", "workforce"):
            assert bad not in low, (key, "HR wording left in a non-HR page", bad, low[low.index(bad) - 80: low.index(bad) + 80])
    return page


PHASES = [("1 Discover", "Audit scope statement, business case, assurance vision", "Discover gate"), ("2 Prepare", "Audit charter, plan, stakeholder map, AI inventory sweep", "Prepare gate"),
          ("3 Explore", "Fit-gap, tiering model, impact assessment template, test strategy", "Explore gate"), ("4 Realize", "Evidence register, test scripts run, draft findings", "Realize gate"),
          ("5 Deploy", "Final report, opinion, corrective action plans, training", "Opinion gate"), ("6 Run", "CAP tracking, reassessment cadence, maturity review, re-audit rules", "Run review")]
PLAN = [("1 Discover", "Audit scope statement and phasing roadmap", "Discover gate"), ("1 Discover", "Business case and benefit register v0", "Discover gate"), ("2 Prepare", "Audit charter and governance", "Prepare gate"),
        ("2 Prepare", "AI inventory sweep and owner list", "Prepare gate"), ("3 Explore", "Fit-gap and decisions log", "Explore gate"), ("3 Explore", "Eight-factor tiering model and AIIA template", "Explore gate"),
        ("3 Explore", "Sampling and test plan", "Explore gate"), ("4 Realize", "Evidence register and technical tests run", "Realize gate"), ("4 Realize", "Draft findings with severity and root cause", "Realize gate"),
        ("5 Deploy", "Final report and assurance opinion", "Opinion gate"), ("5 Deploy", "Corrective action plans agreed", "Opinion gate"), ("6 Run", "CAP tracking and reassessment cadence", "Run review")]
RAID = [("Risk", "An AI feature is live but not in the inventory", "High", "Compare system configuration with the inventory every quarter"),
        ("Risk", "Tier is scored low to avoid the impact assessment", "High", "Second-person review of every score and challenge of low tiers"),
        ("Risk", "Audit agents give an unsupported conclusion", "High", "Human review of every draft finding"),
        ("Assumption", "{sys} can export logs for the full audit period", "Medium", "Confirm in Prepare"),
        ("Assumption", "Vendors will allow vulnerability and penetration testing within 12 months", "Medium", "Agree the vendor route in Prepare"),
        ("Issue", "Logs may be kept for fewer than 180 days", "High", "Raise as a finding and extend retention"),
        ("Dependency", "Named owner for every AI system", "Medium", "Agree owners in Prepare"),
        ("Dependency", "Independent audit team with access to people, logs and models", "High", "Settle the engagement letter in Prepare"),
        ("Risk", "A trigger such as {event0} changes a model without a re-score", "High", "Material-change trigger in the change process"),
        ("Risk", "Corrective actions are closed without verified root-cause evidence", "Medium", "Closure by a second person"),
        ("Assumption", "Plain meanings of opinion levels match the full framework", "Low", "Check against the full text"),
        ("Dependency", "Legal review of obligations and reporting contacts", "Medium", "Schedule in Explore")]


def write_all(S, key, hr, P, R, US, T, U, PR, skills):
    nn, sec, sector = key.split("-", 2)
    d = os.path.join(STREAM_ROOT, f"{nn}-{CODE}-{sec}-{sector}", "05-Ultimate", "bootcamp", f"{S['prefix']}-{SLUG}")
    os.makedirs(os.path.join(d, "ai-codex"), exist_ok=True)
    os.makedirs(os.path.join(d, "ai-skills"), exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(build_page(S, key, hr, P, R, US, T, U, PR, skills))
    with open(os.path.join(d, "business-requirements.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Requirement ID", "Persona ID", "Persona name", "Designation", "Persona group", "LIME 12 stream", "Stage", "Requirement", "Priority", "Verification"])
        for r in R:
            w.writerow([r["id"], r["persona"], r["pname"], r["des"], r["group"], r["lime"], r["stage"], r["text"], r["priority"], r["verify"]])
    with open(os.path.join(d, "ai-codex", f"{S['prefix']}-ai-prompt-library.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Prompt ID", "Use case ID", "Kind", "Stage", "Owner persona", "Prompt", "Guardrail", "Human check"])
        for p in PR:
            w.writerow([p["id"], p["usecase"], p["kind"], p["stage"], p["persona"], p["prompt"], p["guard"], p["human"]])
    md = [f"# {S['short']} AI audit prompt library ({CODE})\n", "Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.\n"]
    for u in U:
        md.append(f"\n## {u['id']} {u['name']} ({u['level']})\n\nOwner: {u['owner_name']} ({u['owner']}). {u['does']}\n")
        for p in [x for x in PR if x["usecase"] == u["id"]]:
            md.append(f"\n### {p['id']} {p['kind']}\n\n```\n{p['prompt']}\n```\n\nGuardrail: {p['guard']}\n\nHuman check: {p['human']}\n")
    open(os.path.join(d, "ai-codex", f"{S['prefix']}-ai-prompt-library.md"), "w", encoding="utf-8").write("".join(md))
    with zipfile.ZipFile(os.path.join(d, "ai-skills", f"{S['prefix']}-ai-skill-library.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in sorted(skills.items()):
            z.writestr(k, v)
    spec = dict(meta=dict(slug=f"{S['prefix']}-{SLUG}", stream=CODE, domain=DOM, product=PROD, sector=S["sector"], company=re.sub("<[^>]+>", "", hr["company"]).replace("&amp;", "&"), case_code=S["code"], synthetic=True,
                          source="Owner-supplied one-page audit map (sections 4 to 13), 2026-12-18; all else Illustrative",
                          lime12=dict(sector=S["lime"], domain=LIMEDOM, stream="ai"),
                          id_patterns=dict(req=f"{S['code']}-{CR}-NNN", story=f"US-{S['code']}-NNN", test=f"TC-{S['code']}-NNN", usecase=f"AIU-{S['code']}-NN", prompt=f"PR-{S['code']}-NNN")),
                personas=P, requirements=R, usecases=U, prompts=PR, counts=dict(personas=len(P), requirements=len(R), stories=len(US), tests=len(T), usecases=len(U), prompts=len(PR), skills=len(skills) - 1))
    json.dump(spec, open(os.path.join(d, "case.spec.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    write_workbook(os.path.join(d, f"{S['prefix']}-delivery-workbook.xlsx"), S, P, R, US, T, U, PR)
    return d


def write_workbook(path, S, P, R, US, T, U, PR):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook()
    hdr = PatternFill("solid", fgColor="2E5A12")

    def sheet(name, head, rows, widths=None):
        ws = wb.create_sheet(name)
        ws.append(head)
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = hdr
            c.alignment = Alignment(wrap_text=True, vertical="top")
        for r in rows:
            ws.append(list(r))
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for i, w in enumerate(widths or [], 1):
            ws.column_dimensions[chr(64 + i)].width = w
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
    ws = wb.active
    ws.title = "Read Me"
    for line in [f"{S['short']} — {CODE} delivery workbook ({PROD})", "Fictional enterprise; synthetic data; Illustrative baseline for validation workshops.",
                 "Source: owner-supplied one-page audit map (sections 4 to 13). Everything else is Illustrative.",
                 "Nothing is tenant-tested. Test status is Not run; deliverables are Not started.", f"Counts: {len(P)} personas, {len(R)} requirements, {len(US)} stories, {len(T)} tests, {len(U)} AI use cases, {len(PR)} prompts."]:
        ws.append([line])
    ws.column_dimensions["A"].width = 110
    ws["A1"].font = Font(bold=True, size=14)
    sheet("Personas", ["ID", "Name", "Designation", "Group", "Origin", "LIME 12 stream"], [(p["id"], p["name"], p["des"], p["group"], p["origin"], p["lime"]) for p in P], [14, 34, 52, 20, 16, 22])
    sheet("Requirements", ["ID", "Persona", "Persona name", "Stage", "Requirement", "Priority", "Verify", "Label"], [(r["id"], r["persona"], r["pname"], r["stage"], r["text"], r["priority"], r["verify"], r["label"]) for r in R], [16, 12, 28, 30, 110, 10, 14, 12])
    sheet("User Stories", ["ID", "Requirement", "Persona", "Epic", "Story", "Acceptance"], [(u["id"], u["req"], u["persona"], u["epic"], u["text"], u["accept"]) for u in US], [16, 16, 12, 28, 110, 60])
    sheet("Test Scripts", ["ID", "Requirement", "Story", "Title", "Method", "Steps", "Expected", "Status"], [(t["id"], t["req"], t["story"], t["title"], t["method"], t["steps"], t["expected"], t["status"]) for t in T], [14, 16, 16, 70, 14, 70, 50, 10])
    sheet("AI Use Cases", ["ID", "Use case", "Autonomy", "Stage", "Owner", "Does", "Never does", "Guardrail", "Requirements"], [(u["id"], u["name"], u["level"], u["stage"], f"{u['owner']} {u['owner_name']}", u["does"], u["never"], u["guard"], ", ".join(u["reqs"])) for u in U], [14, 30, 16, 28, 34, 60, 50, 50, 30])
    sheet("AI Prompts", ["ID", "Use case", "Kind", "Stage", "Owner", "Prompt", "Guardrail", "Human check"], [(p["id"], p["usecase"], p["kind"], p["stage"], p["persona"], p["prompt"], p["guard"], p["human"]) for p in PR], [16, 14, 16, 28, 14, 90, 60, 50])
    sheet("Fit-Gap", ["Area", "Position taken", "Fit", "Decision / action", "Acceptance signal"], [(a, b, d, f, g) for a, b, c, d, f, g in FIT], [28, 70, 18, 70, 50])
    sheet("Activate Plan", ["Phase", "Deliverable", "Gate", "Status"], [(a, b, c, "Not started") for a, b, c in PLAN], [14, 60, 16, 14])
    sheet("RAID", ["Type", "Item", "Rating", "Response"], [(t, i.format(sys=S["sys"], event0=S["events"][0]), r, q) for t, i, r, q in RAID], [14, 90, 10, 50])
    sheet("Traceability", ["Requirement", "Story", "Test", "Persona", "Stage"], [(r["id"], u["id"], t["id"], r["persona"], r["stage"]) for r, u, t in zip(R, US, T)], [16, 16, 16, 12, 28])
    wb.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    a = ap.parse_args()
    for key in SECTORS:
        if a.only and key != a.only:
            continue
        S = sector_for(key, DOM)
        hr = load_hr(key)
        P = build_personas(S, hr)
        R = gen_reqs(S, P)
        assert len(R) == 500, len(R)
        US = gen_stories(S, R)
        T = gen_tests(S, R, US)
        U = gen_usecases(S, P, R)
        PR = gen_prompts(S, U)
        skills = gen_skills(S, U)
        ids = [r["id"] for r in R]
        assert len(ids) == len(set(ids)) and len(P) == 34 and len(T) == 506 and len(U) == 12 and len(PR) == 60 and len(skills) - 1 == 16
        assert all(p["id"] in {r["persona"] for r in R} for p in P), "persona without requirement"
        assert all(u["reqs"] for u in U), "orphan use case"
        d = write_all(S, key, hr, P, R, US, T, U, PR, skills)
        print("built", key, os.path.relpath(d, REPO), len(R), len(US), len(T), len(U), len(PR))


if __name__ == "__main__":
    main()
