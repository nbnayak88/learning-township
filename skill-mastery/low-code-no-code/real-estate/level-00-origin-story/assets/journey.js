(() => {
 const bar = document.querySelector('.reading span');
 const navEl=document.querySelector('.nav');
 if(bar && navEl && bar.parentElement.parentElement!==navEl) navEl.appendChild(bar.parentElement);
 let pending = false;
 const draw = () => {
   pending=false;
   const root=document.scrollingElement||document.documentElement;
   const max=root.scrollHeight-root.clientHeight;
   if(bar)bar.style.width=(max>0?Math.min(1,Math.max(0,root.scrollTop/max))*100:0)+'%';
   const nav=document.querySelector('.nav');
   if(nav){
     const fixed=[...document.body.children].filter(x=>x!==nav&&x.tagName!=='SCRIPT'&&x.tagName!=='STYLE'&&getComputedStyle(x).position==='fixed'&&Math.abs(x.getBoundingClientRect().top)<3);
     const membership=document.querySelector('.sla-cta-top');
     const membershipHeight=membership&&getComputedStyle(membership).position==='fixed'?membership.getBoundingClientRect().height:0;
     const offset=fixed.reduce((v,x)=>Math.max(v,x.getBoundingClientRect().bottom),membershipHeight);
     document.documentElement.style.setProperty('--township-header-offset',Math.max(0,offset)+'px');
   }
 };
 const schedule=()=>{if(!pending){pending=true;requestAnimationFrame(draw)}};
 addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule,{passive:true});addEventListener('pageshow',schedule);addEventListener('load',schedule);
 if('ResizeObserver' in window){const observer=new ResizeObserver(schedule);observer.observe(document.body);const membership=document.querySelector('.sla-cta-top');if(membership)observer.observe(membership);}
 document.querySelectorAll('details').forEach(d=>d.addEventListener('toggle',schedule));
 schedule();
 document.querySelectorAll('[data-print]').forEach(b=>b.addEventListener('click',()=>window.print()));
 const form=document.querySelector('#finance-model');
 if(form){
  const dollar=x=>(x<0?'−':'')+'$'+(Math.round((Math.abs(x)+1e-9)*100)/100).toFixed(2)+'M';
  const recalc=()=>{
   const val=name=>Math.max(0,Number(form.elements[name].value)||0);
   const I=val('investment'), m=Math.min(100,val('maint'))/100, d=Math.min(100,val('dev'))/100, c=Math.min(100,val('conversion'))/100, other=val('other'), run=val('run');
   const annual=4*m+6*d*c+other-run, total=annual*2.25, net=total-I;
   const set=(id,v)=>document.getElementById(id).textContent=v;
   set('mature',dollar(annual));set('net',dollar(net));set('roi',I>0?(net/I*100).toFixed(1)+'%':'N/A');
   let pay='Not reached';if(I===0)pay='0 years';else if(annual>0){let rest=I,elapsed=0;for(const ramp of [.5,.75,1]){const cash=annual*ramp;if(rest<=cash){pay=(elapsed+rest/cash).toFixed(2)+' years';break}rest-=cash;elapsed++}if(elapsed===3)pay=(3+rest/annual).toFixed(2)+' yrs*'}
   set('pay',pay);let balance=-I;
   document.querySelectorAll('#cashflows tr[data-ramp]').forEach(tr=>{const v=annual*Number(tr.dataset.ramp);balance+=v;tr.cells[1].textContent=dollar(v);tr.cells[2].textContent=dollar(balance)});
  };
  form.addEventListener('input',recalc);form.addEventListener('reset',()=>setTimeout(recalc,0));recalc();
 }
})();
