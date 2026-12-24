(function(){
'use strict';
var all=function(s,r){return [].slice.call((r||document).querySelectorAll(s))},$=function(i){return document.getElementById(i)},group='all';
function draw(){var w=$('q').value.toLowerCase().trim().split(/\s+/).filter(Boolean),n=0;
  all('.grp').forEach(function(g){var c=0,on=group==='all'||g.dataset.group===group;
    all('li',g).forEach(function(l){var ok=on&&w.every(function(x){return l.dataset.k.indexOf(x)>-1});l.hidden=!ok;if(ok)c++});g.hidden=!c;n+=c});
  $('none').hidden=n>0;$('count').textContent=n+(n===1?' opportunity':' opportunities');
  if($('results'))$('results').hidden=!w.length}
$('q').addEventListener('input',draw);
all('[data-g]').forEach(function(b){if(b.tagName!=='BUTTON')return;b.addEventListener('click',function(){group=b.dataset.g;all('button[data-g]').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});draw()})});
$('reset').addEventListener('click',function(){$('q').value='';var a=document.querySelector('button[data-g=all]');if(a)a.click();else draw();$('q').focus()});
draw();
})();
