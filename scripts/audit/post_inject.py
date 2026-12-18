#!/usr/bin/env python3
"""Run the inspiration injector on the pages of an Audit stream.
HR and CX use their own sets from tools/inspire/domains.py. The other domains have no Sanskrit set of their own yet,
so they borrow the HR verse set (domain-neutral verses on knowledge and work; to be proofread with a scholar) and
use this series' own quotes and ritual lines, attributed to the series and marked Illustrative.
Usage: AUDIT_STREAM=FIAU01 python3 scripts/audit/post_inject.py page.html [page.html ...]"""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools", "inspire"))
sys.path.insert(0, HERE)
import domains, inject
from audit_content import STREAMS, ENERGY_BY_DOMAIN, SECTORS

code = os.environ.get("AUDIT_STREAM", "HRAU01")
dom = next(x for x in STREAMS if x[0] == code)[1]
if dom in ("HR", "CX"):
    D = getattr(domains, dom)
else:
    S = {**SECTORS["01-ENE-energy"], **ENERGY_BY_DOMAIN[dom]}
    D = copy.deepcopy(domains.HR)
    D["name"] = dom
    D["quotes"] = [(q, "SuccessLabs Academy, AI audit series (Illustrative)") for q in S["quotes"]]
    s = S["soft"]
    D["ritual"] = (s[3], s[0], s[1], s[2])
n = 0
for i, p in enumerate(sorted(sys.argv[1:])):
    t = open(p, encoding="utf-8").read()
    new = inject.do_page(t, D, 1 + i)
    if "assets/success-ai.js" not in new:  # standing rule: the shared Success AI assistant goes on every new or edited page
        new = new.replace("</body>", '<script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script></body>', 1)
    if new != t:
        open(p, "w", encoding="utf-8").write(new); n += 1
print(code, "pages changed", n)
