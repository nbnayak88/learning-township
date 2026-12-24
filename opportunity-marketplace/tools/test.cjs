// Checks every built page. The seven academy pages (hr, crm ...) live on the gh-pages branch, so they are not checked here. Run: NODE_PATH=<folder with jsdom> node test.cjs
const {JSDOM,VirtualConsole}=require('jsdom'),fs=require('fs'),path=require('path');
const ROOT=path.join(__dirname,'../..'),HOME=path.join(ROOT,'opportunity-marketplace');
let pages=[path.join(ROOT,'sales-internship')];(function walk(d){for(const f of fs.readdirSync(d,{withFileTypes:true}))if(f.isDirectory()&&f.name!=='tools'&&f.name!=='assets')walk(path.join(d,f.name));if(fs.existsSync(path.join(d,'index.html')))pages.push(d)})(HOME);
let bad=[],n=0;const titles=new Map(),seen=new Map();const ok=(c,m)=>{n++;if(!c)bad.push(m)};
const exists=u=>[ROOT,path.join(ROOT,'docs')].some(r=>fs.existsSync(path.join(r,u))&&(fs.statSync(path.join(r,u)).isFile()||fs.existsSync(path.join(r,u,'index.html'))));
for(const d of pages){const id=path.relative(ROOT,d),src=fs.readFileSync(path.join(d,'index.html'),'utf8'),errs=[],vc=new VirtualConsole();vc.on('jsdomError',e=>{if(!/navigation/i.test(e.message))errs.push(e.message)});
 const dom=new JSDOM(src,{runScripts:'dangerously',url:'https://nbnayak88.github.io/learning-township/'+id+'/',virtualConsole:vc,pretendToBeVisual:true,beforeParse(w){w.matchMedia=()=>({matches:true,addEventListener(){}});w.HTMLElement.prototype.scrollIntoView=()=>{}}}),w=dom.window,D=w.document,$=i=>D.getElementById(i),A=s=>[...D.querySelectorAll(s)];
 ok(!errs.length,id+' script error '+errs[0]);
 ok(D.querySelector('meta[name=sla-cta][content=off]'),id+' cta meta');ok(/assets\/success-ai\.js/.test(src),id+' success ai');ok(/family=Comfortaa/.test(src),id+' font');
 ok(!/Perplexity|Nas\.io|Headway|\bDiamond|\bGold\b|\bSilver\b|pages-index|undefined|None<|[—–]|@@/.test(src.replace(/<option value="">None/g,'')),id+' banned text '+(src.match(/Perplexity|Nas\.io|Headway|\bDiamond|\bGold\b|\bSilver\b|pages-index|undefined|[—–]|@@/)||''));
 ok(!/apply now|applicant|resume|vacanc/i.test(D.body.textContent),id+' old wording '+(D.body.textContent.match(/apply now|applicant|resume|vacanc/i)||''));
 ok(/potential/i.test(D.querySelector('.pay').textContent+D.querySelector('.status').textContent),id+' potential');ok(D.querySelector('.pay').textContent.length>60,id+' notice');
 const ids=A('[id]').map(x=>x.id);ok(new Set(ids).size===ids.length,id+' duplicate id');ok(A('h1').length===1,id+' h1');
 ok(!titles.has(D.title),id+' same title as '+titles.get(D.title));titles.set(D.title,id);
 for(const x of A('a[href],img[src],link[rel=icon]')){const h=x.getAttribute('href')||x.getAttribute('src');if(/^(https?:|mailto:|data:)/.test(h))continue;const u=new URL(h,w.location.href);if(u.pathname===w.location.pathname){ok(!u.hash||$(u.hash.slice(1)),id+' anchor '+h);continue}
  const p=u.pathname.replace('/learning-township/','');ok(exists(p)||/^(hr|crm|fi|proc|scm|btm|lit)\/$/.test(p),id+' dead link '+h);if(u.hash)ok(fs.readFileSync(path.join(ROOT,p,'index.html'),'utf8').includes('id="'+u.hash.slice(1)+'"'),id+' dead anchor '+h)}
 const og=D.querySelector('meta[property="og:image"]').content.replace('https://nbnayak88.github.io/learning-township/','');ok(fs.existsSync(path.join(ROOT,og)),id+' share picture');
 if($('form')){ // role, fellowship and volunteer pages
  const fire=(e,t)=>e.dispatchEvent(new w.Event(t,{bubbles:true,cancelable:true})),set=(i,v)=>{$(i).value=v;fire($(i),$(i).tagName==='SELECT'?'change':'input')};
  ok(!$('form').hidden,id+' form shown');
  let ev=new w.MouseEvent('click',{bubbles:true,cancelable:true});$('mailto').dispatchEvent(ev);ok(ev.defaultPrevented&&$('name-e').textContent&&$('email-e').textContent,id+' empty form stopped');
  set('name','Test <b>Person</b>');set('email','wrong');ev=new w.MouseEvent('click',{bubbles:true,cancelable:true});$('gmail').dispatchEvent(ev);ok(ev.defaultPrevented&&/Check/.test($('email-e').textContent),id+' bad email stopped');
  set('email','test@example.com');set('say','Line & more?');const c=A('#chips input');ok(c.length>=4,id+' chips');c[0].click();c[1].click();$('joined').click();
  if(A('[data-start]').length){const f=s=>D.querySelector('[data-for='+s+']').hidden;ok(!f('restart')&&!f('switch'),id+' both starts');D.querySelector('[data-start=restart]').click();ok(!f('restart')&&f('switch')&&/Restarting after a break/.test($('preview').textContent),id+' start')}
  const C=JSON.parse($('role-data').textContent),u=new URL($('mailto').href),q=new URLSearchParams(u.search);ok(u.pathname==='connect@successlabsacademy.com',id+' address');
  ok(q.get('subject')==='Expression of interest: '+C.role+' - Test <b>Person</b>',id+' subject '+q.get('subject'));ok(q.get('body').includes(C.role)&&q.get('body').includes('Line & more?')&&q.get('body').includes('pool: yes')&&q.get('body').includes(c[0].parentNode.textContent),id+' body');
  ok(!D.querySelector('#preview b')&&!D.querySelector('.pass .who b'),id+' text is escaped');ok(A('[data-pass] li.on').length===3*A('[data-pass]').length,id+' pass ticks');
  const g=new URL($('gmail').href);ok(g.searchParams.get('to')==='connect@successlabsacademy.com'&&g.searchParams.get('su')===q.get('subject'),id+' gmail');
  ok($('join').href==='https://hub.successlabsacademy.com/web/checkout/694af8798dd872a219700dd3',id+' join');
  if($('areas')){const h=A('#areas h3 button');h[2].click();ok($('a0').hidden&&!$('a2').hidden,id+' tabs')}
  if(A('[data-pf]').length){const b=A('[data-pf]')[1];b.click();ok(A('.pfg:not([hidden])').length===1,id+' filter')}
  ok(!D.querySelector('input[type=file]'),id+' no upload');$('clear').click();ok(!$('name').value&&!/Test/.test($('preview').textContent)&&!A('[data-pass] li.on').length,id+' clear');
  const own=(D.querySelector('.hero .say').textContent);ok(!seen.has(own),id+' repeats '+seen.get(own));seen.set(own,id)}
 if($('q')){const t=v=>{$('q').value=v;$('q').dispatchEvent(new w.Event('input'));return parseInt($('count').textContent)};const all=t('');ok(all===(id==='opportunity-marketplace'?92:32),id+' count '+all);ok(t('payroll')>0&&t('payroll')<all,id+' search');ok(t('zzzz')===0&&!$('none').hidden,id+' none');$('reset').click();ok($('none').hidden,id+' reset');
  const g=D.querySelector('button[data-g=stream]');if(g){g.click();ok(parseInt($('count').textContent)===12,id+' streams');D.querySelector('button[data-g=sector]').click();ok(parseInt($('count').textContent)===11,id+' sectors')}}
 w.close()}
console.log(pages.length+' pages, '+(n-bad.length)+' of '+n+' checks pass');bad.slice(0,30).forEach(x=>console.log('FAIL '+x));process.exit(bad.length?1:0);
