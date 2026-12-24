(function(){
'use strict';
var C=JSON.parse(document.getElementById('role-data').textContent),KEY='sla-eoi-'+C.kind+'-'+C.slug,ME='sla-eoi-me';
var $=function(id){return document.getElementById(id)},all=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var TEXT=['name','email','who','when','other','say'].filter($),MINE=['name','email','joined'];
var AREAS=all('[data-area]').map(function(a){return a.dataset.area}),s={areas:[],joined:false,start:''};
TEXT.forEach(function(k){s[k]=''});
try{var old=JSON.parse(localStorage.getItem(KEY)||'null')||{},me=JSON.parse(localStorage.getItem(ME)||'null')||{};
  TEXT.forEach(function(k){var v=(MINE.indexOf(k)>-1?me:old)[k];if(typeof v==='string')s[k]=v});s.joined=me.joined===true;
  if(typeof old.start==='string')s.start=old.start;
  if(Array.isArray(old.areas))s.areas=old.areas.filter(function(x){return AREAS.indexOf(x)>-1})}catch(e){}
function save(){try{var r={},m={};Object.keys(s).forEach(function(k){(MINE.indexOf(k)>-1?m:r)[k]=s[k]});localStorage.setItem(KEY,JSON.stringify(r));localStorage.setItem(ME,JSON.stringify(m))}catch(e){}}
function mailOk(v){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim())}
function bad(){return {name:s.name.trim()?'':'Enter your full name.',email:mailOk(s.email)?'':s.email.trim()?'Check this email address. It should look like name@example.com.':'Enter the email you used, or will use, for the pool.'}}
function ready(){var b=bad();return !b.name&&!b.email}

/* tool filter */
all('[data-pf]').forEach(function(b){b.addEventListener('click',function(){
  var k=b.dataset.pf,n=0;all('[data-pf]').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
  all('.pfg').forEach(function(g){g.hidden=k!=='all'&&g.dataset.g!==k;if(!g.hidden)n+=all('li',g).length});
  $('pfn').textContent=n+(n===1?' item':' items')+' shown'})});

/* interest pass */
var TICK='<svg viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 6.5 4.7 9 10 3.2"/></svg>',passes=all('[data-pass]');
passes.forEach(function(p){p.innerHTML='<div class="head"><img src="'+C.logo+'" width="64" height="64" alt="SuccessLabs Academy"><div><b>Interest pass</b><span></span></div></div><p class="who"></p><p class="as"></p><ul class="st">'+['Global Talent Pool joined',C.pick,'Message ready to send'].map(function(t){return '<li><span class="tick">'+TICK+'</span><span>'+t+'</span><span class="sr"></span></li>'}).join('')+'</ul>';p.querySelector('.head span').textContent=C.role});
function pass(){passes.forEach(function(p){p.querySelector('.who').textContent=s.name.trim()||'Your name here';
  p.querySelector('.as').textContent=[s.start,s.who].filter(Boolean).join(', ')||'Fills in as you answer';
  all('.st li',p).forEach(function(l,i){var d=[s.joined,s.areas.length>0,ready()][i];l.classList.toggle('on',d);l.lastChild.textContent=d?' done':' still to do'})})}

/* areas: tabs on role pages, cards on the volunteer page */
var heads=all('#areas h3 button'),wide=window.matchMedia?matchMedia('(min-width:821px)'):{matches:true};
function open(i,toggle){heads.forEach(function(b,j){var on=j===i&&!(toggle&&!wide.matches&&b.getAttribute('aria-expanded')==='true');b.setAttribute('aria-expanded',on);$(b.getAttribute('aria-controls')).hidden=!on})}
heads.forEach(function(b,i){b.addEventListener('click',function(){open(i,true)});var m=document.createElement('span');m.className='pick';b.appendChild(m)});
if(wide.addEventListener)wide.addEventListener('change',function(){if(heads.length&&wide.matches&&!all('#areas h3 button[aria-expanded=true]').length)open(0)});
var picks=all('[data-area]').map(function(el,i){var t=document.createElement('button');t.type='button';t.className='btn line sm';t.addEventListener('click',function(){pick(AREAS[i])});el.appendChild(t);return t});
AREAS.forEach(function(a){var l=document.createElement('label'),c=document.createElement('input'),t=document.createElement('span');c.type='checkbox';t.textContent=a;l.appendChild(c);l.appendChild(t);c.addEventListener('change',function(){pick(a)});$('chips').appendChild(l)});
function pick(a){var i=s.areas.indexOf(a);if(i>-1)s.areas.splice(i,1);else s.areas.push(a);s.areas.sort(function(x,y){return AREAS.indexOf(x)-AREAS.indexOf(y)});draw()}

/* starting point on fellowship pages */
var starts=all('[data-start]');
function start(){var k=s.start?(s.start==='Restarting after a break'?'restart':'switch'):'';starts.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.start===k))});all('[data-for]').forEach(function(d){d.hidden=!!k&&d.dataset.for!==k})}
starts.forEach(function(b){b.addEventListener('click',function(){s.start=b.dataset.start==='restart'?'Restarting after a break':'Changing career';start();draw()})});if(starts.length)start();

/* self check */
all('#fit input').forEach(function(c){c.addEventListener('change',function(){var n=all('#fit input:checked').length;$('fitOut').hidden=!n;$('fitOut').textContent=n?n+' of '+all('#fit input').length+' ticked.'+(n>2?' This could suit you.':' Have a look at the similar opportunities too.'):''})});

/* message */
function letter(){var l=['Expression of interest: '+C.role,'Portal: '+C.portal,'','Name: '+s.name.trim(),'Email used for the Global Talent Pool: '+s.email.trim(),'Joined the pool: '+(s.joined?'yes':'not yet')];
  if(s.start)l.push('Starting point: '+s.start);if(s.who)l.push('About me: '+s.who);if(s.when)l.push('I could start: '+s.when);
  if(s.areas.length)l.push(C.pickLabel+': '+s.areas.join(', '));if(s.other)l.push('I would also consider: '+s.other);
  if(s.say.trim())l.push('',C.q,s.say.trim());l.push('',C.note);return l.join('\n')}
function draw(){AREAS.forEach(function(a,i){var on=s.areas.indexOf(a)>-1;all('#chips input')[i].checked=on;picks[i].textContent=on?'Remove from my list':'This interests me';picks[i].setAttribute('aria-label',picks[i].textContent+': '+a);if(heads[i])heads[i].querySelector('.pick').textContent=on?'Added':''});
  var b=letter(),e=encodeURIComponent,x=b.replace(/\n/g,'\r\n'),t='Expression of interest: '+C.role+(s.name.trim()?' - '+s.name.trim().replace(/\s+/g,' '):'');
  $('preview').textContent=b;$('mailto').href='mailto:'+C.to+'?subject='+e(t)+'&body='+e(x);$('gmail').href='https://mail.google.com/mail/?view=cm&fs=1&to='+e(C.to)+'&su='+e(t)+'&body='+e(x);pass();save()}
function check(){var b=bad(),f=null;['name','email'].forEach(function(k){$(k+'-e').textContent=b[k];if(b[k]){$(k).setAttribute('aria-invalid','true');f=f||$(k)}else $(k).removeAttribute('aria-invalid')});if(f)f.focus();return !f}
function say(t){$('msg').hidden=!t;$('msg').textContent=t}
[$('mailto'),$('gmail')].forEach(function(a){a.addEventListener('click',function(ev){if(!check()){ev.preventDefault();return}say('Your email should have opened with the message filled in. It is only sent when you press Send there. If nothing opened, use “Copy the message”.')})});
function fallback(t){var a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';document.body.appendChild(a);a.select();var r=false;try{r=document.execCommand('copy')}catch(e){}a.remove();return r}
function clip(t,done){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){done(true)},function(){done(fallback(t))});else done(fallback(t))}
$('copy').addEventListener('click',function(){if(!check())return;clip(letter(),function(r){say(r?'Copied. Paste it into an email to '+C.to+' and press Send.':'Copying is blocked in this browser. Select the message above and copy it.')})});
TEXT.forEach(function(k){$(k).addEventListener($(k).tagName==='SELECT'?'change':'input',function(){s[k]=$(k).value;var m=$(k+'-e');if(m&&m.textContent&&!bad()[k]){m.textContent='';$(k).removeAttribute('aria-invalid')}$('clearMsg').textContent='';draw()})});
$('joined').addEventListener('change',function(){s.joined=$('joined').checked;draw()});
$('form').addEventListener('submit',function(e){e.preventDefault()});
function fill(){TEXT.forEach(function(k){$(k).value=s[k]});$('joined').checked=s.joined;draw()}
$('clear').addEventListener('click',function(){TEXT.forEach(function(k){s[k]=''});s.areas=[];s.joined=false;s.start='';if(starts.length)start();say('');['name','email'].forEach(function(k){$(k+'-e').textContent='';$(k).removeAttribute('aria-invalid')});fill();try{localStorage.removeItem(KEY);localStorage.removeItem(ME)}catch(e){}$('clearMsg').textContent='Cleared.'});
if($('share'))$('share').addEventListener('click',function(){var u=document.querySelector('link[rel=canonical]').href;if(navigator.share)navigator.share({title:C.role,text:C.role+' at SuccessLabs Academy',url:u}).catch(function(){});else clip(u,function(r){$('share').textContent=r?'Link copied':u;$('shareMsg').textContent=r?'Link copied':''})});
$('form').hidden=false;fill();
})();
