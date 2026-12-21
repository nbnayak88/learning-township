# Quick check of a spec without rendering: python3 validate_spec.py <spec module>
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "specs")]
import ilh
S = importlib.import_module(sys.argv[1]).SPEC
need = ["code","domain","flavour","short","title","tagline","flavour_line","summary","audience","promise","promise_line","shock","credibility","story","model","hooks",
        "self_discovery","goal_sentence","visualise","honour_line","teasers","links","skills","lens_label","concepts","acceleration","stages","connect_close","waitlist",
        "bonuses","next_course","quiz","teaser","hashtags","trailer","accent","accent_soft","palette"]
miss = [k for k in need if k not in S]
units = ilh.compose(S); res = ilh.check(S, units)
probs = miss[:]
if len(S["self_discovery"]) != 5: probs.append("self_discovery needs 5")
for c in S["concepts"]:
    for k in ["title","hook","purpose","anchor","what","why","story","benefits","lens","artifact","notes_prompt","dot","quiz"]:
        if k not in c: probs.append(f"concept {c.get('title')} missing {k}")
    if len(c["quiz"]) != 2: probs.append(f"concept {c['title']} needs 2 quiz")
for b in S["bonuses"]:
    if len(b["quiz"]) != 5: probs.append(f"bonus {b['title']} needs 5 quiz")
if len(S["quiz"]["Day1"]) != 8: probs.append("Day1 quiz needs 8")
for k in ["Day1","Day2","Day3","Bonus1","Bonus2","Bonus3","Course"]:
    if k not in S["teaser"]: probs.append(f"teaser {k} missing")
txt = repr(S)
for bad in ["\u2014", "\u2013"]:
    if bad in txt: probs.append("contains an em/en dash")
print("checks:", sum(ok for _, ok in res), "/", len(res), [n for n, ok in res if not ok]); print("problems:", probs or "none")
print("words:", sum(len(" ".join(v["script"]).split()) for u in units for v in u["videos"]))
