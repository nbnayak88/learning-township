#!/usr/bin/env python3
"""Build the stream hub (sectoral-case-studies/index.html) for an Audit stream from the HR02 hub shell.
Usage: AUDIT_STREAM=HRAU01 python3 scripts/audit/build_audit_hub.py"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from audit_content import *
e = html.escape
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CODE = os.environ.get("AUDIT_STREAM", "HRAU01")
ST = next(x for x in STREAMS if x[0] == CODE)
DOM, FOLDER, TITLE, PROD = ST[1], ST[2], ST[4], ST[5]
DI = DOMAIN_INFO[DOM]
ROOT = os.path.join(REPO, DOMAIN_TOPS[DOM], FOLDER)
HR02 = os.path.join(REPO, DOMAIN_TOPS["HR"], "HR02-ATA2-Architecting-Autonomous-Talent-Acquisition", "sectoral-case-studies", "index.html")
h = open(HR02, encoding="utf-8").read()
pre = h[: h.index('<main id="main">')]
post = h[h.index("</main>"):]
cards = re.findall(r'<div class="card"><span class="k">(\d\d) · (GICS\d\d)</span><b>(.*?)</b><small>(.*?)</small>', h)
assert len(cards) == 11, len(cards)
title = f"All sectoral case studies | {CODE} | {TITLE}"
pre = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", pre, count=1, flags=re.S)
pre = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="Eleven fictional enterprise cases that apply a one-page AI audit process to {DI['noun']}: {e(TITLE)}.">', pre, count=1)
pre = re.sub(r'<div class="ev">[^<]*</div>', f'<div class="ev">{CODE} · {e(TITLE)} · Ultimate Bootcamp</div>', pre, count=1)
pre = re.sub(r'<p class="sla-hq">.*?</p>', '<p class="sla-hq">“Count every AI, test it, and tell the board the truth.”</p>', pre, count=1, flags=re.S)
if DOM == "HR":
    pre = re.sub(r'<a href="\.\./HR02b[^"]*">[^<]*</a>', '<a href="../../HR02-ATA2-Architecting-Autonomous-Talent-Acquisition/sectoral-case-studies/index.html">HR02 · Talent Acquisition</a>', pre)
else:
    pre = re.sub(r'<a href="[^"]*HR02b[^"]*">[^<]*</a>', '', pre)
    pre = pre.replace('aria-label="HR navigation"', 'aria-label="' + DI["nav"] + '"').replace("← HR Hub", "← " + DI["hub"])
    if not DI["has_hub"]:  # no domain hub page exists yet: send the back link to the domain in LIME 12 instead
        pre = re.sub(r'<a href="[^"]*index\.html">← [^<]*Hub</a>', '<a href="https://nbnayak88.github.io/learning-township/lime12/#' + DI["lime"] + '">← ' + DI["noun"].title() + ' in LIME 12</a>', pre, 1)
a = h.index('<section class="hero">'); b = h.index('<div class="grid">')
mid = h[a:b]
mid = re.sub(r"<h1>.*?</h1>", f"<h1>All sectoral case studies<br><em>{CODE} · {e(TITLE)}</em></h1>", mid, count=1, flags=re.S)
back = f'<a class="btn b1" href="../../index.html">← {DI["hub"].replace("Hub", "hub")}</a>' if DI["has_hub"] else ""
ctas = (f'<div class="ctas">{back}<a class="btn b2" href="https://nbnayak88.github.io/learning-township/lime12/" rel="noopener" target="_blank">Open the LIME 12 dashboard</a>'
        f'<a class="btn b1" href="https://nbnayak88.github.io/learning-township/lime12/#{DI['lime']}" rel="noopener" target="_blank">{DI['noun']} domain</a><a class="btn b1" href="https://nbnayak88.github.io/learning-township/lime12/#ai" rel="noopener" target="_blank">AI Architecture stream</a></div>')
mid = re.sub(r'<div class="ctas">.*?</div>(?=<details class="fold about">)', lambda m: ctas, mid, count=1, flags=re.S)
about = (f'<details class="fold about"><summary>About this case pack</summary><p>Eleven World of Work sectors, one fictional enterprise case each. The audit process comes from a one-page map: pre-audit inputs, a six-step core audit and outcomes (assurance opinion, rated findings and a five-level maturity model). Every built case carries the same standard pack: 34 personas (including audit and AI-driven roles), 500 business requirements, 500 user stories, 506 test scripts, 12 AI agentic use cases, 60 prompts, 16 skills and a SAP Activate delivery workbook. System under audit: {e(PROD)}. Everything beyond the map is Illustrative and nothing is tenant-tested.</p>'
         '<div class="tags"><span>11 sectors</span><span>AI audit</span><span>34 personas</span><span>500 requirements per case</span></div></details>')
mid = re.sub(r'<details class="fold about">.*?</details>', lambda m: about, mid, count=1, flags=re.S)
lv_rows = [("Foundation", "Developer level · ■□□□ 1 of 4", "Learn the audit process and the words: policy, inventory, tier, impact assessment, evidence, finding, opinion.", "Read the map; build an inventory entry; score one system"),
           ("Essentials", "Consulting level · ■■□□ 2 of 4", "Plan and run a small AI audit: scope, sampling, evidence requests, interviews, draft findings.", "Workshops, evidence request list, test plan, draft findings"),
           ("Advanced", "Architect level · ■■■□ 3 of 4", "Design audit and control architecture: tiering, nine core domains, agent controls, logging, testing, contestability.", "Control architecture, test design, severity and CAP rules"),
           ("Ultimate", "CXO level · ■■■■ 4 of 4", "Decide on assurance: read an opinion, set risk appetite, fund remediation and ask for a re-audit.", "Opinion review, maturity roadmap, go or no-go decisions")]
lv = "".join(f'<tr><th scope="row">{n}<br><small>{sm}</small></th><td>{e(o)}</td><td>{e(p)}</td></tr>' for n, sm, o, p in lv_rows)
newtab = '<table class="sla-lv" style="min-width:560px"><thead><tr><th scope="col">Level</th><th scope="col">Learning objective</th><th scope="col">What you can prepare</th></tr></thead><tbody>' + lv + '</tbody></table>'
mid = re.sub(r'<table class="sla-lv" style="min-width:640px">.*?</table>', lambda m: newtab, mid, count=1, flags=re.S)
mid = mid.replace("integration started", "audit started")
mid = mid.replace("learn the basic words of hiring and integration", "learn the basic words of AI audit")
built = {"01-ENE-energy": ("OmniVerse", "omniverse-ai-audit")}
grid = ""
for nn, g, comp, sector in cards:
    key = next((k for k in SECTORS if k.startswith(nn + "-")), None)
    if key:
        S = SECTORS[key]
        sec, sname = key.split("-")[1], key.split("-", 2)[2]
        base = f"../{nn}-{CODE}-{sec}-{sname}/05-Ultimate/bootcamp/{S['prefix']}-{SLUG if False else 'ai-audit'}/"
        grid += (f'<div class="card"><span class="k">{nn} · {g}</span><b>{comp}</b><small>{sector}</small><div class="cardacts"><div class="acts"><a class="btn b2" href="{base}">Open case →</a> <a class="btn b1" href="{base}{S["prefix"]}-delivery-workbook.xlsx" download>Workbook</a></div>'
                 f'<details class="res"><summary>More resources</summary><div class="rl"><a class="lime" href="https://nbnayak88.github.io/learning-township/lime12/#{S["lime"]}" rel="noopener" target="_blank">LIME 12 sector</a><a href="{base}ai-codex/{S["prefix"]}-ai-prompt-library.md">AI prompts</a><a href="{base}ai-skills/{S["prefix"]}-ai-skill-library.zip">AI skills</a><a href="{base}business-requirements.csv">Requirements CSV</a></div></details></div></div>')
    else:
        grid += f'<div class="card"><span class="k">{nn} · {g}</span><b>{comp}</b><small>{sector}</small><div class="cardacts"><p class="note">Not built yet. Planned after the Energy pilot is approved.</p></div></div>'
s = h[h.index("<footer>"):]
s = s.replace('<p class="sla-verse"', '<p class="sla-verse"', 1)
foot_post = post
foot_post = re.sub(r'<div class="sla-soft4">.*?</div></div><p class="sla-fine">.*?</p>', '<div class="sla-soft4"><div><b>Intention</b>Today I will make one AI decision easier to explain.</div><div><b>Affirmation</b>I protect people with clear, honest checks.</div><div><b>Visualization</b>I see every AI decision explained and open to challenge.</div><div><b>Gratitude</b>I am grateful for those who ask hard questions of the machines we trust.</div></div><p class="sla-fine">All enterprises are fictional. Illustrative learning architecture, not a live SAP product. © SuccessLabs Academy.</p>', foot_post, count=1, flags=re.S)
D = json.dumps({"l": "AI audit · Case studies", "s": ["Count every AI first.", "Audit the design and the daily practice.", "A human who can say no is a control.", "Evidence before opinion.", "Fix the root cause.", "Weakest link sets the level.", "Tell the board the truth."], "t": ["Count every AI first.", "Audit design and practice.", "Keep a human override.", "Evidence before opinion.", "Fix the root cause."]}, ensure_ascii=False)
foot_post = re.sub(r"var D=\{.*?\},el=document", lambda m: "var D=" + D + ",el=document", foot_post, count=1, flags=re.S)
out = pre + '<main id="main">' + mid + '<div class="grid">' + grid + '</div>' + foot_post
out = out.replace("learn the basic words of hiring and integration", "learn the basic words of AI audit")
for bad in ("smartrecruiters", "hr02a", "github.com") + (() if DOM == "HR" else ("hr02",)):
    assert bad not in out.lower(), bad
os.makedirs(os.path.join(ROOT, "sectoral-case-studies"), exist_ok=True)
open(os.path.join(ROOT, "sectoral-case-studies", "index.html"), "w", encoding="utf-8").write(out)
print("hub written", os.path.relpath(ROOT, REPO))
