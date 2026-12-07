#!/usr/bin/env python3
"""Build the CRM02 sectoral-case-studies hub from the HR02 hub shell."""
import glob, html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from crm_content import *
import build_crm_case as B
e = html.escape
t = open(glob.glob(os.path.join(B.HR_ROOT, "sectoral-case-studies", "index.html"))[0], encoding="utf-8").read()
pre = t[: t.index('<main id="main">')]
post = t[t.index("<footer>"):]
prod = STREAMS[1][4]
pre = re.sub(r"<title>.*?</title>", f"<title>All sectoral case studies | {e(prod)} | SuccessLabs Academy</title>", pre, 1, flags=re.S)
pre = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="Hub of 11 World of Work sector case studies for CRM02, {e(STREAMS[1][3])}, on {e(prod)}.">', pre, 1)
pre = re.sub(r'<div class="ev">HR02 · [^<]*</div>', '<div class="ev">CRM02 · Architecting Autonomous Customer Engagement · Ultimate Bootcamp</div>', pre, 1)
cards = ""
for key, S in SECTORS.items():
    d = glob.glob(os.path.join(B.CRM_ROOT, key, "05-Ultimate", "bootcamp", "*", "index.html"))[0]
    rel = os.path.relpath(os.path.dirname(d), os.path.join(B.CRM_ROOT, "sectoral-case-studies")).replace(os.sep, "/") + "/"
    cards += (f'<a class="card" href="{rel}"><span class="k">{e(S["sector"].upper())}</span><b>{e(S["short"])}</b><small>{e(S["tension"])}</small><span class="go">Open the case →</span></a>')
hero = (f'<main id="main"><section class="hero"><h1>All sectoral case studies<br><em>CRM02 | {e(STREAMS[1][3])} | {e(prod)}</em></h1>'
        '<div class="ctas"><a class="btn b2" href="https://nbnayak88.github.io/learning-township/lime12/" rel="noopener">Open the LIME 12 dashboard</a><a class="btn b1" href="https://nbnayak88.github.io/learning-township/lime12/#cx" rel="noopener">Agentic CX domain</a><a class="btn b1" href="https://nbnayak88.github.io/learning-township/lime12/#application" rel="noopener">Application Architecture stream</a></div>'
        '<details class="fold about" open><summary>About this case pack</summary><p>Eleven World of Work sectors and eleven fictional enterprise cases, the same enterprises as the HR series. Every case carries the same standard pack: 34 personas (including engagement and AI-driven roles), 500 business requirements, 500 user stories, 506 test scripts, 12 AI agentic use cases, 60 AI prompts, an AI skill library and a delivery workbook with an SAP Activate plan. The deck, solution document and talent architecture are planned and not yet published. Requirements are generated from SAP standard behaviour and sector equivalents and are Illustrative.</p>'
        '<div class="tags"><span>11 sectors</span><span>11 cases</span><span>Engagement and AI-driven personas</span><span>Mapped to LIME 12</span><span>Proposed, not tenant-tested</span></div></details></section>'
        f'<section class="article" id="cases"><h2>Eleven Sector Cases</h2><div class="grid">{cards}</div></section>')
lv = ('<section class="article" id="levels"><h2>BootCamp Levels</h2><p class="sla-lvnote"><b>BootCamp is not available for the Origin Story or Pre-Foundation (BaseCamp).</b> This pack is the Ultimate level (CXO level, 4 of 4); Foundation, Essentials and Advanced follow in later tranches.</p></section></main>')
foot = re.sub(r"<footer>.*?</div></footer>", '<footer>All enterprises are fictional. Illustrative learning architecture, not a live SAP product. © SuccessLabs Academy.<div class="sla-soft"><div><b>Affirmation</b>I earn attention by respecting choice.</div><div><b>Visualization</b>I see every customer informed and in control.</div><div><b>Gratitude</b>I am grateful for those who trust us with their time.</div><div><b>Intention</b>Today I will make one message kinder and clearer.</div></div></footer>', post, 1, flags=re.S)
foot = re.sub(r'"l": "[^"]*"', '"l": "Customer engagement · Case studies"', foot, 1)
out = os.path.join(B.CRM_ROOT, "sectoral-case-studies")
os.makedirs(out, exist_ok=True)
page = pre + hero + lv + foot
low = page.lower()
for bad in ["smartrecruiters", "hiring", "candidate", "hr02", "talent acquisition"]:
    assert bad not in low, bad
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
print("hub built", len(page))
