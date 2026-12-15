"""16:9 slide player for BootCamp deck viewer pages.

deck_view(slides, label, pptx) -> HTML fragment for the page body.
slides: [(title, [lines])]; a first line starting "PRE:" is preformatted text.
The first slide is treated as the title slide. label: small line on every slide.
pptx: relative href of the download. Needs .btn and section styles from the page.
"""
import html
e = html.escape

DECKCSS="""<style>.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.bar #cnt{font-size:13px;font-weight:700;min-width:90px;text-align:center}
.stage{position:relative;width:100%;aspect-ratio:16/9;overflow:hidden;border-radius:14px;background:#0B0B0B;box-shadow:0 14px 36px rgba(0,0,0,.35);margin:10px auto;max-width:max(640px,calc((100vh - 390px) * 16 / 9));touch-action:pan-y}
.canvas{position:absolute;left:0;top:0;width:960px;height:540px;transform-origin:0 0}
.canvas .sl{display:none;position:absolute;inset:0;margin:0;border-radius:0;padding:30px 44px;color:#fff;background:linear-gradient(160deg,#0B0B0B 0%,#17300a 60%,#2b5714 100%);flex-direction:column}
.canvas .sl.on{display:flex}.sl .k{color:#C6EE74;font-size:13px;letter-spacing:.08em;text-transform:uppercase}.sl h2{color:#92D337;font-size:32px;margin:6px 0 14px;line-height:1.15}
.sl .bd{flex:1;min-height:0;overflow:auto;font-size:21px;line-height:1.4}.sl .bd p{margin:0 0 10px}.sl .bd ul{margin:0;padding-left:22px}.sl .bd li{margin-bottom:6px}
.sl .bd pre{background:rgba(255,255,255,.08);color:#fff;font-size:.65em;line-height:1.3;margin:0;white-space:pre;overflow:visible}.sl .no{align-self:flex-end;font-size:12px;color:#C6EE74}
.sl.title{justify-content:center}.sl.title .bd{flex:none}.sl.title h2{font-size:44px}
.stage:fullscreen{aspect-ratio:auto;border-radius:0;max-width:none}
@media print{@page{size:landscape;margin:8mm}.deckbar{display:none}.stage{max-width:none;aspect-ratio:auto;overflow:visible;box-shadow:none;background:none}.canvas{position:static;transform:none!important;height:auto}.canvas .sl{display:flex!important;position:relative;height:540px;break-inside:avoid;break-after:page;-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style>"""
DECKJS="""<script>(function(){var st=document.getElementById("stage"),cv=document.getElementById("canvas"),s=[].slice.call(cv.children),i=0,c=document.getElementById("cnt"),x0=null;
function fit(){var k=Math.min(st.clientWidth/960,st.clientHeight/540),l=(st.clientWidth-960*k)/2,t=(st.clientHeight-540*k)/2;cv.style.transform="translate("+l+"px,"+t+"px) scale("+k+")"}
function shrink(el){var b=el.querySelector(".bd"),f=21;b.style.fontSize="";while(f>11&&(b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1)){f-=1;b.style.fontSize=f+"px"}}
function show(n){i=Math.max(0,Math.min(s.length-1,n));s.forEach(function(x,j){x.classList.toggle("on",j===i)});if(i)shrink(s[i]);c.textContent="Slide "+(i+1)+" of "+s.length;try{history.replaceState(null,"","#"+(i+1))}catch(e){}}
document.getElementById("pv").onclick=function(){show(i-1)};document.getElementById("nx").onclick=function(){show(i+1)};
document.getElementById("fs").onclick=function(){if(st.requestFullscreen)st.requestFullscreen()};
document.addEventListener("keydown",function(ev){if(ev.target&&/INPUT|SELECT|TEXTAREA|BUTTON|^A$/.test(ev.target.tagName)&&ev.key===" ")return;if(ev.key==="ArrowRight"||ev.key===" "||ev.key==="PageDown"){ev.preventDefault();show(i+1)}else if(ev.key==="ArrowLeft"||ev.key==="PageUp"){ev.preventDefault();show(i-1)}else if(ev.key==="Home"){show(0)}else if(ev.key==="End"){show(s.length-1)}});
st.addEventListener("touchstart",function(ev){x0=ev.touches[0].clientX},{passive:true});st.addEventListener("touchend",function(ev){if(x0===null)return;var d=ev.changedTouches[0].clientX-x0;if(Math.abs(d)>40)show(i+(d<0?1:-1));x0=null},{passive:true});
addEventListener("resize",fit);document.addEventListener("fullscreenchange",fit);fit();var h=parseInt(location.hash.slice(1),10);show(isNaN(h)?0:h-1)})();</script>"""

def deck_view(slides, label, pptx):
    out = []; n = len(slides)
    for k, (title, items) in enumerate(slides):
        if items and items[0].startswith("PRE:"): body = f"<pre>{e(items[0][4:])}</pre>"
        elif len(items) == 1: body = f"<p>{e(items[0])}</p>"
        elif k == 0: body = "".join(f"<p>{e(x)}</p>" for x in items)
        else: body = "<ul>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"
        out.append(f'<section class="sl{" title" if k == 0 else ""}" aria-label="Slide {k+1} of {n}"><div class="k">{e(label)}</div><h2>{e(title)}</h2><div class="bd">{body}</div><div class="no">{k+1} / {n}</div></section>')
    return (DECKCSS + '<div class="stage" id="stage"><div class="canvas" id="canvas">' + "".join(out) + '</div></div>'
        '<section class="deckbar"><div class="bar"><button class="btn" type="button" id="pv">← Previous</button><span id="cnt" aria-live="polite"></span><button class="btn" type="button" id="nx">Next →</button><button class="btn" type="button" id="fs">Full screen</button><button class="btn" type="button" onclick="print()">Print to PDF</button>'
        f'<a class="btn" href="{e(pptx)}" download>Download .pptx</a></div><p class="note">Use the buttons, the arrow keys or swipe. On a phone, turn it sideways for larger slides.</p></section>' + DECKJS)
