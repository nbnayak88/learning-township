/*! Success AI — one shared, page-aware assistant for every SuccessLabs Academy page.
 *  Single source of truth. Include on any page (any GitHub Pages site) with:
 *    <script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>
 *  Scripted replies only: no AI calls, no tracking, no cookies. Opt out per page with
 *    <meta name="sla-ai" content="off">
 *  Optional per-page hints:  <meta name="sla-ai-topic" content="Short topic name">
 *  Colours: set --sla-ai-c1 / --sla-ai-c2 / --sla-ai-ink on :root to re-theme.
 */
(function () {
  'use strict';
  if (window.__successAI || window.top !== window.self) return;
  var off = document.querySelector('meta[name="sla-ai" i]');
  if (off && /^(off|false|0)$/i.test(off.content)) return;
  window.__successAI = { version: '1.0.0' };

  var SCRIPT = document.currentScript && document.currentScript.src;
  var BASE = SCRIPT ? SCRIPT.replace(/[^\/]*$/, '') : 'https://nbnayak88.github.io/learning-township/assets/';
  var LOGO = BASE + 'success-ai-logo.png';
  var INDEX = 'https://nbnayak88.github.io/learning-township/pages-index/';
  var SITE = 'https://www.successlabsacademy.com/';
  var JOIN = {
    free: 'https://hub.successlabsacademy.com/web/checkout/694af8798dd872a219700dd3',
    tiers: [
      { id: 'silver', name: 'Silver', line: 'Design your career', url: 'https://hub.successlabsacademy.com/web/checkout/6acddceafab478f3ec7968de' },
      { id: 'gold', name: 'Gold', line: 'Advance your career', url: 'https://hub.successlabsacademy.com/web/checkout/6acdde57b1df6a998599d4c1' },
      { id: 'diamond', name: 'Diamond', line: 'Lead your career', url: 'https://hub.successlabsacademy.com/web/checkout/6acddf11e7fb7ec634b9b08a' }
    ],
    quantum: 'https://hub.successlabsacademy.com/web/checkout/6b1680be6a22caa2228641ac'
  };

  /* ---------- what the page is about ---------- */
  var STREAMS = [
    [/(^|\/)(0?1-hr|hr\d*|hr12)(-|\/|$)|human-capital|workforce/, 'Workforce Monday', 'the Human Capital (HR) Capability Academy'],
    [/(^|\/)(0?2-crm|crm\d*|cx\d*)(-|\/|$)|customer-experience|revenue/, 'Revenue Tuesday', 'the Customer Experience (CRM) Capability Academy'],
    [/(^|\/)(0?3-fi|fi\d*|fi12)(-|\/|$)|finance/, 'Finance Wednesday', 'the Finance Capability Academy'],
    [/(^|\/)(0?4-proc|proc\d*)(-|\/|$)|procurement/, 'Procurement Thursday', 'the Procurement Capability Academy'],
    [/(^|\/)(0?5-scm|scm\d*)(-|\/|$)|supply-chain/, 'Supply Chain Friday', 'the Supply Chain Capability Academy'],
    [/(^|\/)(0?6-btm|btm\d*|btm12)(-|\/|$)|business-transformation|transformation/, 'Transformation Saturday', 'the Business Transformation Capability Academy'],
    [/(^|\/)(0?7-lit|lit\d*)(-|\/|$)|leadership-and-identity/, 'Source Sunday', 'the Leadership and Identity Transformation Academy'],
    [/(^|\/)(0?8-aim|aim\d*|ai\d*)(-|\/|$)|enterprise-ai/, 'Enterprise AI', 'the Enterprise AI Capability Academy'],
    [/payroll/, 'Payroll', 'SAP payroll learning and workbooks'],
    [/coach|career/, 'Career', 'Career design, advancement and leadership']
  ];
  function stream() {
    var p = decodeURIComponent(location.pathname).toLowerCase();
    for (var i = 0; i < STREAMS.length; i++) if (STREAMS[i][0].test(p)) return { name: STREAMS[i][1], desc: STREAMS[i][2] };
    return null;
  }
  function clean(t) { return (t || '').replace(/\s+/g, ' ').trim(); }
  function meta(n) { var m = document.querySelector('meta[name="' + n + '" i],meta[property="' + n + '" i]'); return m ? clean(m.content) : ''; }
  function ctx() {
    var h1 = document.querySelector('h1'), topic = meta('sla-ai-topic');
    var title = topic || clean(h1 && h1.textContent) || clean(document.title).split(/\s[|–—-]\s/)[0] || 'this page';
    var desc = meta('description') || meta('og:description');
    if (!desc) {
      var ps = document.querySelectorAll('main p, article p, p');
      for (var i = 0; i < ps.length; i++) { var t = clean(ps[i].textContent); if (t.length > 60) { desc = t; break; } }
    }
    if (desc.length > 240) desc = desc.slice(0, 237).replace(/\s+\S*$/, '') + '…';
    return { title: title.slice(0, 120), desc: desc, stream: stream() };
  }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function a(u, t) { return '<a href="' + u + '" target="_blank" rel="noopener">' + t + '</a>'; }

  var TOPICS = [
    ['About this page', function (c) {
      return 'You are on <b>' + esc(c.title) + '</b>.' + (c.desc ? ' ' + esc(c.desc) : '') + (c.stream ? ' This page is part of <b>' + esc(c.stream.name) + '</b>.' : '');
    }],
    ['Where does this fit?', function (c) {
      return c.stream
        ? 'This page sits in <b>' + esc(c.stream.name) + '</b>: ' + esc(c.stream.desc) + '. Pages in a stream share the same case, so you can move between them in any order. ' + a(INDEX, 'Browse the full directory') + '.'
        : 'This page is part of the SuccessLabs Academy learning network. ' + a(INDEX, 'Browse the full directory') + ' to see every page, grouped by stream.';
    }],
    ['What next?', function () {
      return 'A good order: join the <b>free community</b> first, then pick the level that matches where you are. <b>Silver</b> is to design your career, <b>Gold</b> to advance it, <b>Diamond</b> to lead. The join buttons are at the top of this chat.';
    }],
    ['Find more pages', function (c) {
      return 'The ' + a(INDEX, 'master directory') + ' lists every published page by stream' + (c.stream ? ', including more from <b>' + esc(c.stream.name) + '</b>' : '') + '. Visit ' + a(SITE, 'successlabsacademy.com') + ' for programmes and events.';
    }]
  ];

  /* ---------- styles ---------- */
  var CSS = [
    '#sla-ai-root{--c1:var(--sla-ai-c1,#1f7a3a);--c2:var(--sla-ai-c2,#8fd16a);--ink:var(--sla-ai-ink,#14301d);--soft:#eef8e8;--line:#cfe5c4;font:500 14px/1.5 Comfortaa,system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);letter-spacing:0}',
    '#sla-ai-root *{box-sizing:border-box}',
    '#sla-ai-fab{position:fixed;right:max(14px,env(safe-area-inset-right));bottom:calc(var(--sla-bottom,0px) + max(14px,env(safe-area-inset-bottom)));z-index:2147482990;width:70px;height:70px;padding:0;border-radius:50%;border:3px solid #fff;background:#fff;box-shadow:0 8px 24px rgba(15,34,48,.3);cursor:pointer;display:flex;align-items:center;justify-content:center}',
    '#sla-ai-fab img{width:58px;height:58px;border-radius:50%;display:block}',
    '#sla-ai-fab .dot{position:absolute;right:2px;top:2px;width:13px;height:13px;border-radius:50%;background:#22b455;border:2px solid #fff}',
    '#sla-ai-fab:focus-visible,#sla-ai-root button:focus-visible,#sla-ai-root a:focus-visible{outline:3px solid var(--c1);outline-offset:3px}',
    '#sla-ai-root[data-side="left"] #sla-ai-fab{right:auto;left:max(14px,env(safe-area-inset-left))}',
    '#sla-ai-panel{position:fixed;right:max(14px,env(safe-area-inset-right));bottom:calc(var(--sla-bottom,0px) + 92px);z-index:2147482990;width:min(370px,calc(100vw - 24px));max-height:calc(100vh - var(--sla-top,0px) - var(--sla-bottom,0px) - 110px);display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 16px 48px rgba(15,34,48,.28);overflow:hidden}',
    '#sla-ai-root[data-side="left"] #sla-ai-panel{right:auto;left:max(14px,env(safe-area-inset-left))}',
    '#sla-ai-panel[hidden]{display:none}',
    '#sla-ai-panel header{display:flex;align-items:center;gap:10px;padding:12px 14px;background:linear-gradient(110deg,var(--c1),#2f9d4d);color:#fff}',
    '#sla-ai-panel header img{width:46px;height:46px;border-radius:50%;background:#fff;flex:none}',
    '#sla-ai-panel header b{display:block;font-size:15px;line-height:1.2}#sla-ai-panel header small{font-size:11px;opacity:.9;display:block;line-height:1.3}',
    '#sla-ai-panel header button{margin-left:auto;flex:none;border:0;background:rgba(255,255,255,.85);color:#14301d;border-radius:50%;width:30px;height:30px;cursor:pointer;font-size:18px;line-height:1}',
    '#sla-ai-body{padding:14px;overflow:auto;display:grid;gap:10px;background:#f6fbf2;align-content:start}',
    '#sla-ai-body .bub{background:#fff;border:1px solid var(--line);border-radius:14px 14px 14px 4px;padding:9px 12px;font-size:13px;max-width:94%;overflow-wrap:anywhere}',
    '#sla-ai-body .me{justify-self:end;background:var(--c1);color:#fff;border-radius:14px 14px 4px 14px;padding:8px 12px;font-size:13px;max-width:85%}',
    '#sla-ai-body .bub a{color:var(--c1);font-weight:700}',
    '#sla-ai-body .free{display:flex;align-items:center;justify-content:center;padding:11px 12px;border-radius:14px;background:linear-gradient(110deg,var(--c1),#2f9d4d);color:#fff!important;font-weight:700;font-size:13px;text-decoration:none;text-align:center}',
    '#sla-ai-body .tier{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1.5px solid var(--line);border-radius:14px;background:#fff;color:var(--ink)!important;text-decoration:none}',
    '#sla-ai-body .tier:hover{border-color:var(--c1);background:var(--soft)}',
    '#sla-ai-body .tier i{width:30px;height:30px;border-radius:50%;flex:none;box-shadow:inset 0 0 0 1px rgba(15,34,48,.15)}',
    '#sla-ai-body i.silver{background:linear-gradient(135deg,#f2f4f7,#9aa3ad)}#sla-ai-body i.gold{background:linear-gradient(135deg,#ffe9a0,#d19a00)}#sla-ai-body i.diamond{background:linear-gradient(135deg,#e6f7ff,#52b5e6)}',
    '#sla-ai-body .tier b{display:block;font-size:13.5px}#sla-ai-body .tier small{color:#4d6656;font-size:11.5px}#sla-ai-body .tier .go{margin-left:auto;font-weight:700;font-size:12px;color:var(--c1)}',
    '#sla-ai-body .q{font-size:11.5px;text-align:center;color:#4d6656}#sla-ai-body .q a{color:var(--c1);font-weight:700}',
    '#sla-ai-body .chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}',
    '#sla-ai-body .chips button{border:1.5px solid var(--c1);background:#fff;color:var(--c1);border-radius:999px;padding:5px 11px;font:700 12px/1.3 inherit;font-family:inherit;cursor:pointer}',
    '#sla-ai-body .chips button:hover{background:var(--soft)}',
    '@media print{#sla-ai-root{display:none!important}}'
  ].join('\n');

  function init() {
    if (document.getElementById('sla-ai-root') || !document.body) return;
    var st = document.createElement('style'); st.id = 'sla-ai-styles'; st.textContent = CSS; document.head.appendChild(st);
    var root = document.createElement('div'); root.id = 'sla-ai-root';
    root.innerHTML =
      '<button id="sla-ai-fab" type="button" aria-expanded="false" aria-controls="sla-ai-panel" aria-label="Success AI, your assistant for our Learning Program"><img src="' + LOGO + '" alt="SuccessLabs Academy" width="58" height="58"><span class="dot" aria-hidden="true"></span></button>' +
      '<aside id="sla-ai-panel" hidden aria-label="Success AI"><header><img src="' + LOGO + '" alt="SuccessLabs Academy" width="46" height="46"><div><b>Success AI</b><small>Your AI assistant for our Learning Program</small></div><button id="sla-ai-x" type="button" aria-label="Close">×</button></header><div id="sla-ai-body"></div></aside>';
    document.body.appendChild(root);
    var fab = root.querySelector('#sla-ai-fab'), box = root.querySelector('#sla-ai-panel'), body = root.querySelector('#sla-ai-body');
    function bot(h) { var d = document.createElement('div'); d.className = 'bub'; d.innerHTML = h; body.appendChild(d); return d; }
    function me(t) { var d = document.createElement('div'); d.className = 'me'; d.textContent = t; body.appendChild(d); }
    function menu() {
      var d = bot('<b>Need help with this page?</b><div class="chips"></div>');
      TOPICS.forEach(function (tp) {
        var b = document.createElement('button'); b.type = 'button'; b.textContent = tp[0];
        b.addEventListener('click', function () { me(tp[0]); bot(tp[1](ctx())); menu(); body.scrollTop = body.scrollHeight; });
        d.querySelector('.chips').appendChild(b);
      });
    }
    var built = false;
    function build() {
      if (built) return; built = true;
      bot('Hi, I’m <b>Success AI</b>, your AI assistant for our Learning Program. Join us and keep learning:');
      var j = document.createElement('div'); j.style.cssText = 'display:grid;gap:8px';
      j.innerHTML = '<a class="free" href="' + JOIN.free + '" target="_blank" rel="noopener">Join the free Global Talent Community</a>' +
        JOIN.tiers.map(function (t) { return '<a class="tier" href="' + t.url + '" target="_blank" rel="noopener"><i class="' + t.id + '"></i><div><b>' + t.name + '</b><small>' + t.line + '</small></div><span class="go">Join</span></a>'; }).join('') +
        '<div class="q">Want to go further? ' + a(JOIN.quantum, 'See Quantum membership') + '</div>';
      body.appendChild(j);
      menu();
    }
    function fonts() {
      if (document.querySelector('link[data-sla-ai-font]') || (document.fonts && document.fonts.check && document.fonts.check('12px Comfortaa'))) return;
      var l = document.createElement('link'); l.rel = 'stylesheet'; l.setAttribute('data-sla-ai-font', '1');
      l.href = 'https://fonts.googleapis.com/css2?family=Comfortaa:wght@500;700&display=swap'; document.head.appendChild(l);
    }
    function set(o) {
      if (o) { build(); fonts(); }
      box.hidden = !o; fab.setAttribute('aria-expanded', String(o)); if (o) body.scrollTop = 0;
    }
    fab.addEventListener('click', function () { set(box.hidden); });
    root.querySelector('#sla-ai-x').addEventListener('click', function () { set(false); fab.focus(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !box.hidden) { set(false); fab.focus(); } });
    /* keep clear of the Finance webinar card, which sits bottom-right */
    function side() { root.dataset.side = document.getElementById('sla-fi-webinar-invite') ? 'left' : 'right'; }
    side(); setTimeout(side, 3500);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
