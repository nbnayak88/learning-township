"""Build sap-explorer/sheets.html, the online view of the Excel workbook.

It reads sap-explorer/data/sap-learn-prove-explorer.xlsx, so the page always shows
exactly what the workbook holds. Run it after build-excel.py:
    python3 sap-explorer/tools/build-excel.py
    python3 sap-explorer/tools/build-sheet-view.py
"""
import json, re
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "data" / "sap-learn-prove-explorer.xlsx"
PAGE = ROOT / "index.html"
OUT = ROOT / "sheets.html"

page = PAGE.read_text(encoding="utf-8")
logo = re.search(r'<img src="(data:image/png;base64,[^"]+)"', page).group(1)
cl = re.search(r"const CL=(\[\[.*?\]\]);", page, re.S).group(1)

wb = load_workbook(XLSX)
sheets = []
for ws in wb:
    if ws.title == "About":
        rows = [[str(a), str(b)] for a, b in ws.iter_rows(min_row=1, values_only=True) if a and b]
        sheets.append({"name": "About", "about": rows})
        continue
    data = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
    head, body = data[0], data[1:]
    links = [i for i, h in enumerate(head) if "link" in h.lower()]
    sheets.append({"name": ws.title, "head": head, "rows": body, "links": links})

payload = json.dumps(sheets, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Learn → Prove Explorer · Online sheets · SuccessLabs Academy</title>
<meta name="description" content="Online view of the SAP Learn → Prove Explorer workbook: streams, SAP courses, learning journeys and certifications.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{--p1:#78B62E;--p2:#C6EE74;--hl:#C6EE74;--deep:#2E5A12;--tint:#F3F9E6;--line:#D5E3C4;--soft:#9cc47a;
--bgd:linear-gradient(160deg,#0B0B0B 0%,#17300a 22%,#3f7d1a 55%,#78B62E 80%,#C6EE74 100%);--grad:linear-gradient(135deg,#C6EE74,#92D337);
--sla-ai-c1:#78B62E;--sla-ai-c2:#2E5A12;--sla-ai-ink:#ffffff}
body.cl{--hl:var(--p2);--deep:color-mix(in srgb,var(--p1) 36%,#0B0B0B);--tint:color-mix(in srgb,var(--p1) 10%,#fff);--line:color-mix(in srgb,var(--p1) 22%,#fff);--soft:color-mix(in srgb,var(--p1) 55%,#fff);
--grad:linear-gradient(135deg,var(--p2),var(--p1));
--bgd:linear-gradient(160deg,#0B0B0B 0%,color-mix(in srgb,var(--p1) 22%,#0B0B0B) 22%,color-mix(in srgb,var(--p1) 50%,#0B0B0B) 55%,var(--p1) 80%,var(--p2) 100%);
--sla-ai-c1:var(--p1);--sla-ai-c2:color-mix(in srgb,var(--p1) 40%,#0B0B0B)}
*{box-sizing:border-box;margin:0;padding:0}
html{background:#4c8f1e}
body{min-height:100vh;background:var(--bgd) fixed;color:#f1fbdc;font-family:Comfortaa,"Segoe UI",system-ui,sans-serif;font-size:14px;line-height:1.5;
padding-top:var(--sla-top,0px);padding-bottom:calc(var(--sla-bottom,0px) + 24px)}
button,input,select{font-family:inherit;font-size:inherit}a{color:var(--deep)}
header{position:sticky;top:var(--sla-top,0px);z-index:20;display:flex;align-items:center;gap:14px;flex-wrap:wrap;padding:12px 20px;background:rgba(11,11,11,.8);backdrop-filter:blur(12px);border-bottom:2px solid var(--hl)}
.brand{display:flex;gap:12px;align-items:center;color:inherit;text-decoration:none;min-width:0}.brand img{width:46px;height:46px;border-radius:50%;flex:none}
.brand b{display:block;font-size:14px;letter-spacing:.14em;text-transform:uppercase}.brand small{display:block;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--hl)}
.sp{flex:1}
.btn{display:inline-flex;align-items:center;gap:7px;height:38px;padding:0 15px;border-radius:999px;border:0;background:#fff;color:var(--deep);font-weight:700;text-decoration:none;cursor:pointer;white-space:nowrap}
.btn.pri{background:var(--grad);color:#0B0B0B}.btn:hover{filter:brightness(1.05)}
.btn:focus-visible,.tab:focus-visible,input:focus-visible,select:focus-visible,th button:focus-visible{outline:3px solid var(--hl);outline-offset:2px}
main{max-width:1500px;margin:0 auto;padding:22px 20px}
h1{font-size:30px;line-height:1.2;margin:4px 0 6px;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35)}
.lead{max-width:780px;color:#e6f7c6;margin-bottom:16px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.tab{padding:10px 16px;border-radius:999px;border:1px solid color-mix(in srgb,var(--hl) 50%,transparent);background:rgba(11,11,11,.55);color:#f1fbdc;font-weight:700;cursor:pointer;letter-spacing:.04em}
.tab[aria-selected=true]{background:var(--grad);color:#0B0B0B;border-color:transparent}
.tab span{opacity:.75;font-weight:600;margin-left:6px}
.card{background:#fff;color:#0B0B0B;border-radius:16px;border-top:6px solid var(--p1);box-shadow:0 14px 40px rgba(0,0,0,.28);overflow:hidden}
.tools{display:flex;gap:10px;flex-wrap:wrap;align-items:center;padding:14px 16px;border-bottom:1px solid var(--line);background:var(--tint)}
.tools input,.tools select{height:38px;border-radius:999px;border:1px solid var(--soft);background:#fff;color:#0B0B0B;padding:0 14px}
.tools input[type=search]{width:260px;max-width:100%}
.count{margin-left:auto;color:#3b4a33;font-weight:700}
.wrap{overflow:auto;max-height:calc(100vh - var(--sla-top,0px) - var(--sla-bottom,0px) - 250px);min-height:320px}
table{border-collapse:separate;border-spacing:0;width:100%;font-size:13px}
th{position:sticky;top:0;z-index:2;background:var(--deep);color:#fff;text-align:left;font-weight:700;white-space:nowrap;padding:0}
th button{all:unset;display:block;padding:11px 12px;cursor:pointer;width:100%;box-sizing:border-box}
th button::after{content:" ⇅";opacity:.45}th[aria-sort=ascending] button::after{content:" ↑";opacity:1}th[aria-sort=descending] button::after{content:" ↓";opacity:1}
td{padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top;max-width:420px}
tbody tr:nth-child(even) td{background:var(--tint)}tbody tr:hover td{background:color-mix(in srgb,var(--p1) 18%,#fff)}
td.n{white-space:nowrap;font-variant-numeric:tabular-nums}
.tag{display:inline-block;padding:2px 9px;border-radius:999px;font-size:11.5px;font-weight:700;white-space:nowrap}
.t-free{background:#e4f6cf;color:#24480d}.t-gated{background:#0B0B0B;color:#C6EE74}.t-ok{background:var(--deep);color:#fff}.t-pend{background:#fff4d6;color:#6b4c00;border:1px solid #f0d27a}
.pager{display:flex;gap:8px;align-items:center;justify-content:flex-end;padding:12px 16px;border-top:1px solid var(--line)}
.pager button{height:34px;padding:0 13px;border-radius:999px;border:1px solid var(--soft);background:#fff;color:var(--deep);font-weight:700;cursor:pointer}.pager button:disabled{opacity:.4;cursor:default}
.empty{padding:30px;text-align:center;color:#4a5560}
.about{padding:20px 22px;display:grid;grid-template-columns:200px 1fr;gap:10px 20px}
.about dt{font-weight:700;color:var(--deep)}.about dd{color:#1d2a16}
.about h2{grid-column:1/-1;font-size:20px;display:flex;align-items:center;gap:12px;margin-bottom:6px}.about h2 img{width:64px;height:64px;border-radius:50%}
.note{margin-top:14px;font-size:12.5px;color:#e6f7c6}
@media(max-width:720px){.brand small{display:none}h1{font-size:24px}.about{grid-template-columns:1fr}.count{margin-left:0;width:100%}.tools input[type=search]{width:100%}.btn b{display:none}}
</style></head><body>
<header>
 <a class="brand" href="./" title="Back to the explorer"><img src="__LOGO__" alt="SuccessLabs Academy"><span><b>Learn → Prove</b><small>SuccessLabs Academy · Online sheets</small></span></a>
 <span class="sp"></span>
 <a class="btn" href="./" aria-label="Back to the explorer">← <b>Explorer</b></a>
 <a class="btn pri" href="data/sap-learn-prove-explorer.xlsx" download="sap-learn-prove-explorer.xlsx" aria-label="Download Excel">⬇ <b>Download Excel</b></a>
</header>
<main id="main">
 <h1>The explorer workbook, online</h1>
 <p class="lead">The same five sheets as the Excel file. Search, filter and sort right here; click a column name to sort it.</p>
 <div class="tabs" role="tablist" id="tabs"></div>
 <div class="card" id="panel" role="tabpanel"></div>
 <p class="note">Data from the SAP Learning catalog. Confirm the current exam version with SAP before booking an exam.</p>
</main>
<script id="d" type="application/json">__DATA__</script>
<script>
const S=JSON.parse(document.getElementById('d').textContent),CL=__CL__,PAGE=100;
(function(){try{const id=localStorage.getItem('sla-explorer-gradient');const c=CL.find(x=>String(x[0])===id);if(c){document.body.classList.add('cl');document.body.style.setProperty('--p1',c[3]);document.body.style.setProperty('--p2',c[4])}}catch(e){}})();
const $=(t,a={},...k)=>{const e=document.createElement(t);for(const[n,v]of Object.entries(a))n==='text'?e.textContent=v:e.setAttribute(n,v);e.append(...k);return e};
const tabs=document.getElementById('tabs'),panel=document.getElementById('panel');
const st={};S.forEach(s=>st[s.name]={q:'',f:{},sort:-1,dir:1,page:0});
const num=v=>v!==''&&!isNaN(+v);
function slug(n){return n.toLowerCase().replace(/[^a-z]+/g,'-')}
function show(name,push){
 tabs.querySelectorAll('.tab').forEach(b=>b.setAttribute('aria-selected',String(b.dataset.s===name)));
 const s=S.find(x=>x.name===name);panel.innerHTML='';panel.setAttribute('aria-label',name);
 if(push)history.replaceState(null,'','#'+slug(name));
 if(s.about){const dl=$('dl',{class:'about'});dl.append($('h2',{},$('img',{src:document.querySelector('.brand img').src,alt:'SuccessLabs Academy'}),'SAP Learn → Prove Explorer'));
  s.about.forEach(([k,v])=>dl.append($('dt',{text:k}),$('dd',{text:v})));panel.append(dl);return}
 const o=st[name],tools=$('div',{class:'tools'});
 const q=$('input',{type:'search',placeholder:'Search this sheet…','aria-label':'Search '+name});q.value=o.q;
 q.addEventListener('input',()=>{o.q=q.value;o.page=0;draw()});tools.append(q);
 s.head.forEach((h,i)=>{if(s.links.includes(i))return;const vals=[...new Set(s.rows.map(r=>r[i]).filter(Boolean))];
  if(vals.length<2||vals.length>16||vals.some(v=>v.length>40||num(v)||v.includes(', '))||/name/i.test(h))return;
  const sel=$('select',{'aria-label':'Filter by '+h});sel.append($('option',{value:'',text:h+': all'}));vals.sort().forEach(v=>sel.append($('option',{value:v,text:v})));
  sel.value=o.f[i]||'';sel.addEventListener('change',()=>{sel.value?o.f[i]=sel.value:delete o.f[i];o.page=0;draw()});tools.append(sel)});
 const cnt=$('span',{class:'count','aria-live':'polite'});tools.append(cnt);
 const wrap=$('div',{class:'wrap',tabindex:'0','aria-label':name+' table'}),tb=$('table'),th=$('thead'),tr=$('tr'),body=$('tbody');
 s.head.forEach((h,i)=>{const c=$('th',{scope:'col'}),b=$('button',{type:'button',text:h});b.addEventListener('click',()=>{o.dir=o.sort===i?-o.dir:1;o.sort=i;o.page=0;draw()});c.append(b);tr.append(c)});
 th.append(tr);tb.append(th,body);wrap.append(tb);
 const pager=$('div',{class:'pager'}),prev=$('button',{type:'button',text:'← Previous'}),info=$('span'),next=$('button',{type:'button',text:'Next →'});
 prev.onclick=()=>{o.page--;draw();wrap.scrollTop=0};next.onclick=()=>{o.page++;draw();wrap.scrollTop=0};pager.append(prev,info,next);
 panel.append(tools,wrap,pager);
 function cell(v,i){const h=s.head[i];if(s.links.includes(i)&&v)return $('td',{},$('a',{href:v,target:'_blank',rel:'noopener',text:'Open on SAP Learning ↗'}));
  if(h==='Access'&&v)return $('td',{},$('span',{class:'tag '+(v==='Gated'?'t-gated':'t-free'),text:v}));
  if(h==='Review status'&&v)return $('td',{},$('span',{class:'tag '+(v==='Page checked'?'t-ok':'t-pend'),text:v}));
  return $('td',num(v)?{class:'n',text:v}:{text:v})}
 function draw(){const ql=o.q.trim().toLowerCase();
  let rows=s.rows.filter(r=>Object.entries(o.f).every(([i,v])=>r[i]===v)&&(!ql||r.some(c=>c.toLowerCase().includes(ql))));
  if(o.sort>=0){const i=o.sort;rows=rows.slice().sort((a,b)=>{const x=a[i],y=b[i];if(x===''&&y!=='')return 1;if(y===''&&x!=='')return -1;return (num(x)&&num(y)?(+x-+y):x.localeCompare(y,undefined,{numeric:true}))*o.dir})}
  tr.querySelectorAll('th').forEach((c,i)=>i===o.sort?c.setAttribute('aria-sort',o.dir>0?'ascending':'descending'):c.removeAttribute('aria-sort'));
  const pages=Math.max(1,Math.ceil(rows.length/PAGE));o.page=Math.min(o.page,pages-1);
  body.innerHTML='';const part=rows.slice(o.page*PAGE,o.page*PAGE+PAGE);
  if(!part.length){const t=$('tr');t.append($('td',{colspan:String(s.head.length),class:'empty',text:'No rows match. Clear the search or a filter.'}));body.append(t)}
  part.forEach(r=>{const t=$('tr');r.forEach((v,i)=>t.append(cell(v,i)));body.append(t)});
  cnt.textContent=rows.length===s.rows.length?s.rows.length.toLocaleString()+' rows':rows.length.toLocaleString()+' of '+s.rows.length.toLocaleString()+' rows';
  info.textContent='Page '+(o.page+1)+' of '+pages;prev.disabled=o.page===0;next.disabled=o.page>=pages-1;pager.hidden=pages<2}
 draw()}
S.forEach(s=>{const b=$('button',{class:'tab',type:'button',role:'tab','data-s':s.name},s.name);if(s.rows)b.append($('span',{text:s.rows.length.toLocaleString()}));b.onclick=()=>show(s.name,true);tabs.append(b)});
const h=location.hash.slice(1),start=S.find(s=>slug(s.name)===h);show(start?start.name:'Streams',false);
</script>
<script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>
</body></html>
"""

out = HTML.replace("__LOGO__", logo).replace("__CL__", cl).replace("__DATA__", payload)
OUT.write_text(out, encoding="utf-8")
print(OUT, len(out) // 1024, "KB", [(x["name"], len(x.get("rows", x.get("about", [])))) for x in sheets])
