"""9P4V flywheel game and card deck for the Pathshala Reborn case page.

Everything is built from edu_content (the thesis data) and the requirement
rows, so it stays in step with the catalog. No external scripts.
"""
import json
import math
from html import escape as E

COLS = ["#8BC34A", "#2E7D5B", "#F2A541", "#5C9DD5", "#C0504D", "#7E57C2", "#26A69A", "#D4A017", "#4E8A3E"]
VCOLS = ["#2E5A12", "#3F7D1E", "#5B9A2B", "#7FB43F"]


def _arc(cx, cy, r0, r1, a0, a1):
    def pt(r, a):
        t = math.radians(a - 90)
        return cx + r * math.cos(t), cy + r * math.sin(t)
    large = 1 if (a1 - a0) > 180 else 0
    x0, y0 = pt(r1, a0); x1, y1 = pt(r1, a1); x2, y2 = pt(r0, a1); x3, y3 = pt(r0, a0)
    return ("M%.1f %.1fA%d %d 0 %d 1 %.1f %.1fL%.1f %.1fA%d %d 0 %d 0 %.1f %.1fZ"
            % (x0, y0, r1, r1, large, x1, y1, x2, y2, r0, r0, large, x3, y3))


def _wheel(nine, four):
    out = ['<svg class="fw-svg" viewBox="0 0 400 400" role="img" aria-labelledby="fw-title"><title id="fw-title">9P4V flywheel: nine pillars around four value drivers</title>',
           '<defs><filter id="fw-glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
           '<circle cx="200" cy="200" r="192" fill="#F6FBEF" stroke="#C6EE74" stroke-width="3"/>',
           '<g id="fw-outer">']
    for i, p in enumerate(nine):
        a0, a1 = i * 40 - 20 + 1, i * 40 + 20 - 1
        out.append('<g class="fw-seg" data-i="%d"><path d="%s" fill="%s"/>'
                   '<text x="200" y="47" transform="rotate(%d 200 200)" text-anchor="middle">%s</text>'
                   '<text class="fw-n" x="200" y="64" transform="rotate(%d 200 200)" text-anchor="middle">P%d</text></g>'
                   % (i, _arc(200, 200, 122, 186, a0, a1), COLS[i], i * 40, E(p[0]), i * 40, i + 1))
    out.append('</g><g id="fw-inner">')
    for i, v in enumerate(four):
        a0, a1 = i * 90 + 2, i * 90 + 88
        out.append('<g class="fw-v" data-v="%d"><path d="%s" fill="%s"/><text x="200" y="104" transform="rotate(%d 200 200)" text-anchor="middle">%s</text></g>'
                   % (i, _arc(200, 200, 66, 116, a0, a1), VCOLS[i], i * 90 + 45, E(v[0])))
    out.append('</g><circle cx="200" cy="200" r="60" fill="#fff" stroke="#8BC34A" stroke-width="3"/>'
               '<text class="fw-hub1" x="200" y="190" text-anchor="middle">Your School</text>'
               '<text class="fw-hub2" id="fw-mom" x="200" y="216" text-anchor="middle">Momentum 0</text>'
               '<path d="M188 2 L212 2 L200 26 Z" fill="#2E5A12" stroke="#fff" stroke-width="2"/></svg>')
    return "".join(out)


def _pick_samples(reqs, nine):
    """Up to 14 short requirements per pillar, spread across groups, in a stable order."""
    by = {p[0]: [] for p in nine}
    for r in reqs:
        if len(r["requirement"]) <= 170:
            by[r["pillar"]].append(r)
    out = {}
    for p, rs in by.items():
        rs.sort(key=lambda r: r["id"])
        step = max(1, len(rs) // 14)
        out[p] = [[r["id"], r["requirement"]] for r in rs[::step][:14]]
    return out


def _cards(C, reqs, pcount):
    cards = []
    top = {}
    for p in C.NINE_P:
        rs = [r for r in reqs if r["pillar"] == p[0] and r["priority"] == "Must"]
        rs.sort(key=lambda r: (len(r["requirement"]), r["id"]))
        top[p[0]] = rs[0] if rs else None
    for i, p in enumerate(C.NINE_P):
        cards.append(("pillar", "Pillar P%d" % (i + 1), p[0], "%d requirements" % pcount[p[0]], p[1], "In this case: " + p[2], COLS[i]))
    for i, v in enumerate(C.FOUR_V):
        cards.append(("value", "Value driver V%d" % (i + 1), v[0], "Moves: " + v[2], v[1], "How you know: " + v[3], VCOLS[i]))
    for pl in C.PLAYS:
        cards.append(("play", "Transformation play", pl[0], pl[1], pl[2], "", "#7E57C2"))
    for i, (ch, mi) in enumerate(C.EA_CHALLENGES):
        cards.append(("challenge", "Challenge %d" % (i + 1), ch, "Turn over for the fix", "How to reduce it: " + mi, "", "#C0504D"))
    for i, (pa, de) in enumerate(C.CCA):
        cards.append(("pattern", "Odisha pattern %d" % (i + 1), pa, "From twelve school case studies", de, "", "#F2A541"))
    for lv in C.LEANIX:
        cards.append(("epic", "Idea to Epic", lv[0], "Example: " + lv[2], lv[1], "", "#5C9DD5"))
    for i, rc in enumerate(C.RECOMMENDATIONS):
        cards.append(("rec", "Recommendation %d" % (i + 1), ["Adopt 9P4V", "Governance cell", "Lighthouse pilots", "Adapt IndEA"][i], "From the research", rc, "", "#26A69A"))
    for i, p in enumerate(C.NINE_P):
        r = top[p[0]]
        if r:
            cards.append(("action", "First move · %s" % p[0], "Start here: %s" % r["theme"], "%s · Must" % r["id"], r["requirement"], "Do it in Wave 0 and tell parents when it is done.", COLS[i]))
    return cards


TABS = [("all", "All"), ("pillar", "9 Pillars"), ("value", "4 Values"), ("play", "Plays"), ("challenge", "Challenges"), ("pattern", "Odisha Patterns"),
        ("epic", "Idea To Epic"), ("rec", "Recommendations"), ("action", "First Moves")]

CSS = """<style id="fw-css">
.fw{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;margin:12px 0}
@media(min-width:860px){.fw{grid-template-columns:minmax(0,420px) minmax(0,1fr)}}
.fw-stage{position:relative;max-width:420px;width:100%;margin:0 auto}
.fw-svg{width:100%;height:auto;display:block;font-family:Comfortaa,system-ui,sans-serif}
.fw-svg text{font-family:Comfortaa,system-ui,sans-serif;fill:#fff;font-weight:700;font-size:12px;pointer-events:none}
.fw-svg .fw-n{font-size:10px;opacity:.85}
.fw-svg .fw-v text{font-size:13px}
.fw-svg .fw-hub1{fill:#2E5A12;font-size:14px}.fw-svg .fw-hub2{fill:#2E5A12;font-size:12px;font-weight:600}
.fw-seg path,.fw-v path{opacity:.42;transition:opacity .4s,filter .4s}
.fw-seg.lit path{opacity:1;filter:url(#fw-glow)}.fw-seg.hit path{opacity:1;stroke:#fff;stroke-width:4}
.fw-v.on path{opacity:1}.fw-v.done path{opacity:.9}
.fw-panel{background:#fff;border:2px solid #C6EE74;border-radius:16px;padding:14px 16px;min-width:0}
.fw-hud{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}
.fw-hud span{background:#F6FBEF;border:1px solid #C6EE74;border-radius:999px;padding:4px 10px;font-size:.85em}
.fw-steps{display:flex;gap:6px;margin:6px 0 12px}.fw-steps i{flex:1;height:10px;border-radius:6px;background:#E5EFD8;font-style:normal}
.fw-steps i.on{background:#8BC34A}
.fw-panel button{font-family:Comfortaa,system-ui,sans-serif;cursor:pointer}
.fw-go{background:#2E5A12;color:#fff;border:0;border-radius:999px;padding:10px 22px;font-weight:700;font-size:1em}
.fw-go[disabled]{opacity:.5;cursor:default}
.fw-q{margin:10px 0 6px;font-weight:700}
.fw-opt{display:block;width:100%;text-align:left;background:#F9FCF2;border:2px solid #C6EE74;border-radius:12px;padding:10px 12px;margin:8px 0;font-size:.92em;line-height:1.45;color:#1d2b12}
.fw-opt:hover,.fw-opt:focus{border-color:#8BC34A;outline:none}
.fw-opt.ok{border-color:#2E7D5B;background:#E4F5EA}.fw-opt.no{border-color:#C0504D;background:#FBEAEA}
.fw-opt small{display:block;color:#555;margin-top:4px}
.fw-msg{min-height:1.5em;margin:8px 0;line-height:1.5}
.fw-unlock{background:linear-gradient(135deg,#7E57C2,#5C9DD5);color:#fff;border-radius:12px;padding:10px 12px;margin:8px 0;animation:fw-pop .5s}
.fw-level{background:linear-gradient(135deg,#2E5A12,#8BC34A);color:#fff;border-radius:12px;padding:12px;margin:8px 0;animation:fw-pop .5s}
@keyframes fw-pop{from{transform:scale(.9);opacity:0}to{transform:scale(1);opacity:1}}
.fw-tabs{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.fw-tabs button{font-family:Comfortaa,system-ui,sans-serif;border:2px solid #C6EE74;background:#fff;border-radius:999px;padding:6px 12px;cursor:pointer;font-size:.85em}
.fw-tabs button[aria-pressed=true]{background:#2E5A12;color:#fff;border-color:#2E5A12}
.fw-deck{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
@media(max-width:480px){.fw-deck{grid-template-columns:minmax(0,1fr)}}
.fw-card{perspective:900px;background:none;border:0;padding:0;text-align:left;min-height:220px;cursor:pointer;font-family:Comfortaa,system-ui,sans-serif;width:100%}
.fw-in{position:relative;display:block;width:100%;height:100%;min-height:220px;transition:transform .6s;transform-style:preserve-3d}
.fw-card[aria-pressed=true] .fw-in{transform:rotateY(180deg)}
.fw-f,.fw-b{position:absolute;inset:0;border-radius:16px;padding:14px;backface-visibility:hidden;-webkit-backface-visibility:hidden;display:flex;flex-direction:column;gap:6px;overflow:auto}
.fw-f{color:#fff;box-shadow:0 4px 14px rgba(0,0,0,.12)}
.fw-f .k{font-size:.72em;text-transform:uppercase;letter-spacing:.06em;opacity:.9}
.fw-f b{font-size:1.15em;line-height:1.3}.fw-f small{opacity:.95}
.fw-f .t{margin-top:auto;font-size:.75em;opacity:.85}
.fw-b{background:#fff;border:3px solid;transform:rotateY(180deg);color:#1d2b12;font-size:.88em;line-height:1.5}
.fw-b b{font-size:.95em}
@media(prefers-reduced-motion:reduce){.fw-in{transition:none}.fw-unlock,.fw-level{animation:none}}
@media print{.fw-card .fw-in{transform:none!important}.fw-f,.fw-b{position:static;transform:none}.fw-b{border-width:1px}.fw-panel,.fw-stage{display:none}}
</style>"""

JS = r"""<script id="fw-js">(function(){
var D=__DATA__;var P=D.p,V=D.v,S=D.s,PL=D.plays;
var root=document.getElementById("fw");if(!root)return;
var outer=document.getElementById("fw-outer"),inner=document.getElementById("fw-inner"),mom=document.getElementById("fw-mom");
var go=document.getElementById("fw-go"),box=document.getElementById("fw-box"),msg=document.getElementById("fw-msg"),hud=document.getElementById("fw-hud"),steps=document.getElementById("fw-steps");
var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
var st,rot=0,vrot=0,spinning=false,paused=false,last=0;
function reset(){st={m:0,score:0,streak:0,best:0,lit:{},stage:0,inStage:0,cards:0,right:0,plays:{},done:false};draw();box.innerHTML="";say("Press Spin to start at Vision. Answer three cards right to move to the next value driver.");go.disabled=false;go.textContent="Spin the flywheel"}
function say(t){msg.textContent=t}
function draw(){[].forEach.call(outer.querySelectorAll(".fw-seg"),function(g){g.classList.toggle("lit",!!st.lit[P[+g.dataset.i][0]])});
[].forEach.call(inner.querySelectorAll(".fw-v"),function(g){var i=+g.dataset.v;g.classList.toggle("on",i===st.stage&&!st.done);g.classList.toggle("done",i<st.stage||st.done)});
mom.textContent="Momentum "+st.m;var lit=Object.keys(st.lit).length;
hud.innerHTML="";[["Stage",st.done?"Venture reached":V[st.stage][0]],["Score",st.score],["Streak",st.streak],["Pillars lit",lit+" of 9"],["Plays",Object.keys(st.plays).length+" of 4"]].forEach(function(x){var s=document.createElement("span");s.textContent=x[0]+": "+x[1];hud.appendChild(s)});
steps.innerHTML="";for(var i=0;i<12;i++){var e=document.createElement("i");if(i<st.stage*3+st.inStage||st.done)e.className="on";steps.appendChild(e)}}
function speed(){return reduce?0:(6+st.m*9)}
function loop(t){var dt=last?(t-last)/1000:0;last=t;if(!spinning&&!paused){rot+=speed()*dt;vrot-=speed()*0.5*dt;outer.setAttribute("transform","rotate("+(rot%360)+" 200 200)");inner.setAttribute("transform","rotate("+(vrot%360)+" 200 200)")}requestAnimationFrame(loop)}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function pickReq(p,not){var l=S[p].filter(function(r){return not.indexOf(r[0])<0});return l[Math.floor(Math.random()*l.length)]}
function spin(){if(spinning||st.done)return;spinning=true;go.disabled=true;box.innerHTML="";say("The flywheel is turning...");
var i=Math.floor(Math.random()*9),cur=((rot%360)+360)%360,want=((-i*40)%360+360)%360,delta=(want-cur+360)%360+720+(reduce?0:360),start=rot,t0=null,dur=reduce?1:2600;
[].forEach.call(outer.querySelectorAll(".fw-seg"),function(g){g.classList.remove("hit")});
function step(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);rot=start+delta*e;outer.setAttribute("transform","rotate("+(rot%360)+" 200 200)");if(k<1)requestAnimationFrame(step);else{spinning=false;land(i)}}
requestAnimationFrame(step)}
function land(i){paused=true;var p=P[i][0];outer.querySelector('.fw-seg[data-i="'+i+'"]').classList.add("hit");
var good=pickReq(p,[]),others=shuffle(P.map(function(x){return x[0]}).filter(function(x){return x!==p})).slice(0,2);
var opts=shuffle([[good,p]].concat(others.map(function(o){return[pickReq(o,[]),o]})));
var q=document.createElement("p");q.className="fw-q";q.textContent="The flywheel stopped on "+p+" (P"+(i+1)+"). Which requirement belongs to the "+p+" pillar?";box.appendChild(q);
var hint=document.createElement("p");hint.className="mini";hint.textContent=p+": "+P[i][1];box.appendChild(hint);
opts.forEach(function(o){var b=document.createElement("button");b.type="button";b.className="fw-opt";b.textContent=o[0][1];b.onclick=function(){answer(b,o,p,i,opts)};box.appendChild(b)});
say("Read the three cards and pick one.");var f=box.querySelector(".fw-opt");if(f)f.focus()}
function answer(b,o,p,i,opts){paused=false;[].forEach.call(box.querySelectorAll(".fw-opt"),function(x,k){x.disabled=true;var s=document.createElement("small");s.textContent=opts[k][0][0]+" · "+opts[k][1];x.appendChild(s);if(opts[k][1]===p)x.classList.add("ok")});
st.cards++;if(o[1]===p){st.right++;st.streak++;st.best=Math.max(st.best,st.streak);st.m=Math.min(9,st.m+1);var pts=10+(st.streak>1?5*(st.streak-1):0);st.score+=pts;st.lit[p]=1;st.inStage++;
say("Right, +"+pts+" points. "+p+" is lit and the flywheel speeds up.");unlock();if(st.inStage>=3){st.inStage=0;level();}}
else{b.classList.add("no");st.streak=0;st.m=Math.max(0,st.m-1);say("Not this one. That card belongs to "+o[1]+". The flywheel slows a little. Spin again.")}
draw();if(!st.done){go.disabled=false;go.textContent="Spin again"}}
function unlock(){PL.forEach(function(pl){if(st.plays[pl[0]])return;if(pl[3].every(function(x){return st.lit[x]})){st.plays[pl[0]]=1;var d=document.createElement("div");d.className="fw-unlock";d.innerHTML="<b>Play unlocked: "+esc(pl[0])+"</b><br>"+esc(pl[1])+". "+esc(pl[2]);box.appendChild(d)}})}
function level(){var v=V[st.stage],d=document.createElement("div");d.className="fw-level";
if(st.stage<3){d.innerHTML="<b>"+esc(v[0])+" reached.</b> "+esc(v[3])+"<br>Next: "+esc(V[st.stage+1][0])+", "+esc(V[st.stage+1][1]);st.stage++}
else{st.done=true;d.innerHTML="<b>Venture reached. Your flywheel is turning on its own.</b><br>Score "+st.score+", "+st.right+" of "+st.cards+" cards right, best streak "+st.best+", "+Object.keys(st.lit).length+" of 9 pillars lit. Now pick your weakest pillar and plan its first Victory.";go.disabled=false;go.textContent="Play again";go.onclick=function(){go.onclick=spin;reset()}}
box.appendChild(d)}
function esc(t){var x=document.createElement("span");x.textContent=t;return x.innerHTML}
go.onclick=spin;reset();requestAnimationFrame(loop);
var tabs=document.querySelectorAll(".fw-tabs button"),cards=document.querySelectorAll(".fw-card");
[].forEach.call(tabs,function(t){t.onclick=function(){[].forEach.call(tabs,function(x){x.setAttribute("aria-pressed",x===t?"true":"false")});[].forEach.call(cards,function(c){c.hidden=!(t.dataset.t==="all"||c.dataset.t===t.dataset.t)})}});
[].forEach.call(cards,function(c){c.onclick=function(){c.setAttribute("aria-pressed",c.getAttribute("aria-pressed")==="true"?"false":"true")}});
})();</script>"""


def build(C, reqs, pcount, coach):
    nine, four = C.NINE_P, C.FOUR_V
    pillars = {p[0] for p in nine}
    plays = []
    for name, combo, does in C.PLAYS:
        need = [x.strip() for x in combo.split("+") if x.strip() in pillars]
        plays.append([name, combo, does, need])
    data = dict(p=[[p[0], p[1]] for p in nine], v=[list(v) for v in four], s=_pick_samples(reqs, nine), plays=plays)
    game = ('<h3>Play: Turn The Flywheel</h3>'
            '<p>Spin the flywheel. It stops on one of the nine pillars, and you pick which of three real requirements from this case belongs to that pillar. '
            'Each right answer lights the pillar and adds momentum, so the wheel turns faster, just as small wins build on each other. '
            'Three right answers move your school to the next value driver: Vision, Value, Victory, then Venture. Light the pillars of a play to unlock it.</p>'
            + ('<p class="sla-coach"><b>Coach notes.</b> Put the page on a projector and let teams take turns. Ask the team to say why a card belongs to its pillar before they press it; the reason matters more than the score.</p>' if coach else "")
            + '<div class="fw" id="fw"><div class="fw-stage">' + _wheel(nine, four) + '</div>'
            '<div class="fw-panel"><div class="fw-hud" id="fw-hud"></div><div class="fw-steps" id="fw-steps" aria-hidden="true"></div>'
            '<button type="button" class="fw-go" id="fw-go">Spin the flywheel</button>'
            '<p class="fw-msg" id="fw-msg" role="status" aria-live="polite"></p><div id="fw-box"></div></div></div>')
    cards = _cards(C, reqs, pcount)
    deck = ['<h3>The 9P4V Card Deck</h3><p>%d cards: the nine pillars, the four value drivers, the four plays, the seven challenges, the five Odisha patterns, the Idea to Epic levels, '
            'the research recommendations and a first move for each pillar. Tap a card to turn it over.</p><div class="fw-tabs" role="group" aria-label="Card type">' % len(cards)]
    deck += ['<button type="button" data-t="%s" aria-pressed="%s">%s</button>' % (t, "true" if t == "all" else "false", E(l)) for t, l in TABS]
    deck.append('</div><div class="fw-deck">')
    for t, kind, title, sub, back1, back2, col in cards:
        deck.append('<button type="button" class="fw-card" data-t="%s" aria-pressed="false"><span class="fw-in">'
                    '<span class="fw-f" style="background:%s"><span class="k">%s</span><b>%s</b><small>%s</small><span class="t">Tap to turn over</span></span>'
                    '<span class="fw-b" style="border-color:%s"><b>%s</b><span>%s</span>%s</span></span></button>'
                    % (t, col, E(kind), E(title), E(sub), col, E(title), E(back1), ("<span>%s</span>" % E(back2)) if back2 else ""))
    deck.append("</div>")
    js = JS.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    return CSS + game + "".join(deck) + js, len(cards)
