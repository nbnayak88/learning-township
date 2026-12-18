import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from audit_content import *
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = dict(series="AUDIT", title="Audit BootCamp: AI audit of each enterprise domain", source="Owner-supplied one-page audit map (sections 4 to 13), 2026-12-18; everything else Illustrative",
            streams=[dict(code=c, domain=d, folder=DOMAIN_TOPS[d] + "/" + f, short=a, title=t, system_under_audit=p) for c, d, f, a, t, p in STREAMS],
            stages=STAGES, map_sections=MAP_REF, sectors=list(SECTORS) + ["(10 more to build: 02 to 11)"],
            counts=dict(personas=34, requirements=500, stories=500, tests=506, usecases=12, prompts=60, skills=16),
            id_patterns=dict(req="<CASECODE>-AU01-NNN", story="US-<CODE>-NNN", test="TC-<CODE>-NNN", usecase="AIU-<CODE>-NN", prompt="PR-<CODE>-NNN"),
            status=dict(built=[c + " x 01-ENE-energy (pilot)" for c, *_ in STREAMS], not_built="the other 10 sectors of every stream", tenant_tested=False,
                        notes=["FI, PROC, SCM, BTM and LIT have no Sanskrit verse set of their own yet; they borrow the HR set (proofread before print)", "The 16 case-study personas are the shared OmniVerse Energy cast, read from the HR02 Energy case"]))
os.makedirs(os.path.join(REPO, "_source-of-truth"), exist_ok=True)
json.dump(spec, open(os.path.join(REPO, "_source-of-truth", "audit-master-spec.json"), "w"), indent=1)
print("spec written")
