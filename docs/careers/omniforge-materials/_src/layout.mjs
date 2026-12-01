// Shared layout + helpers for the static page generator. English text is the source of truth;
// every translatable string is registered with a key so the client can swap languages.
import { CONFIG, IMAGES, imgUrl } from '../assets/config.js';
import { esc } from '../assets/jobs-core.js';

export const DICT = {};                    // key -> English default (dumped to assets/i18n/en.json)
export const reg = (key, def) => { DICT[key] = def; return def; };
export const T = (key, def) => `<span data-i18n="${key}">${esc(reg(key, def))}</span>`;       // inline text node
export const E = (tag, key, def, attrs = '') => `<${tag}${attrs ? ' ' + attrs : ''} data-i18n="${key}">${esc(reg(key, def))}</${tag}>`; // element with text
export const A = (attr, key, def) => `${attr}="${esc(reg(key, def))}" data-i18n-attr="${attr}:${key}"`;   // translatable attribute
export const P = (key, def, attrs = '') => E('p', key, def, attrs);

const pre = (depth) => '../'.repeat(depth);

export function pic(key, { w = 1200, sizes = '(min-width:62rem) 33vw,100vw', cls = 'card__img', eager = false, ratio = '' } = {}) {
  const i = IMAGES[key];
  const set = [480, 800, 1200, 1800].map((x) => `${imgUrl(key, x)} ${x}w`).join(', ');
  return `<img class="${cls}" src="${imgUrl(key, w)}" srcset="${set}" sizes="${sizes}" alt="${esc(i.alt)}" width="1200" height="750" ${eager ? 'fetchpriority="high"' : 'loading="lazy" decoding="async"'} data-img-fallback>`;
}

const NAV = [
  ['jobs/', 'nav.jobs', 'Find Jobs'], ['teams/', 'nav.teams', 'Career Areas'], ['life/', 'nav.life', 'Life At OmniForge'], ['process/', 'nav.process', 'How We Hire'], ['trust/', 'nav.trust', 'Candidate Promise']
];

export function layout({ page, depth = 0, title, desc, body, ld = [], image = 'hero', canonicalPath = '', extraHead = '', module = '' }) {
  const p = pre(depth);
  const canonical = CONFIG.site.baseUrl + canonicalPath;
  const full = `${title} | ${CONFIG.brand.name} Careers`;
  const lds = [
    { '@context': 'https://schema.org', '@type': 'Organization', name: CONFIG.brand.name, url: CONFIG.site.baseUrl, description: 'Fictional cement, aggregates and mining company used for SuccessLabs Academy case work.' },
    ...ld
  ];
  return `<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(full)}</title>
<meta name="description" content="${esc(desc)}">
<meta name="sla-cta" content="off">
<meta name="theme-color" content="#14181b">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%23e8590c%27/%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2718%27 font-weight=%27900%27 text-anchor=%27middle%27 fill=%27%2314181b%27 font-family=%27Arial%27%3EO%3C/text%3E%3C/svg%3E">
<link rel="canonical" href="${esc(canonical)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="${esc(CONFIG.brand.name)} Careers"><meta property="og:title" content="${esc(full)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:url" content="${esc(canonical)}"><meta property="og:image" content="${imgUrl(image, 1200)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://images.unsplash.com" crossorigin>
<link rel="preconnect" href="https://api.smartrecruiters.com" crossorigin>
<link rel="stylesheet" href="${p}assets/site.css">
<script>try{var s=JSON.parse(localStorage.getItem('ofm.v1')||'{}'),u=s.ui||{},d=document.documentElement;if(u.fs)d.dataset.fs=u.fs;if(u.hc)d.dataset.contrast='high';if(u.rm)d.dataset.motion='reduce';var q=new URLSearchParams(location.search).get('lang')||s.lang;if(q==='ar'){d.dir='rtl'}if(q&&q!=='en')d.lang=q}catch(e){}</script>
${extraHead}
<script type="application/ld+json">${JSON.stringify(lds.length === 1 ? lds[0] : lds)}</script>
</head>
<body data-page="${page}" data-root="${p || './'}">
<a class="skip" href="#main" data-i18n="skip">${esc(reg('skip', 'Skip to main content'))}</a>
<header class="site-header" role="banner">
  <div class="wrap">
    <a class="brand" href="${p || './'}"><span class="brand__mark" aria-hidden="true">O</span><span>${esc(CONFIG.brand.name)}</span></a>
    <button type="button" class="menu-btn btn btn--sm btn--ghost" aria-expanded="false" aria-controls="nav" data-menu><span data-i18n="menu">${esc(reg('menu', 'Menu'))}</span></button>
    <nav aria-label="${esc(reg('nav.main', 'Main'))}" data-i18n-attr="aria-label:nav.main"><ul class="nav" id="nav">${NAV.map(([h, k, d]) => `<li><a href="${p}${h}" data-i18n="${k}"${page === h.replace('/', '') ? ' aria-current="page"' : ''}>${esc(reg(k, d))}</a></li>`).join('')}</ul></nav>
    <div class="tools">
      <a class="saved-link" href="${p}jobs/?saved=1"><span aria-hidden="true">★</span> <span data-i18n="nav.saved">${esc(reg('nav.saved', 'Saved'))}</span> <span data-saved-count>0</span></a>
      <label class="sr-only" for="lang" data-i18n="lang.label">${esc(reg('lang.label', 'Language'))}</label>
      <select id="lang" data-lang>${CONFIG.languages.map((l) => `<option value="${l.code}">${esc(l.label)}</option>`).join('')}</select>
      <button type="button" data-a11y-open aria-expanded="false" aria-controls="a11y-panel" ${A('aria-label', 'a11y.open', 'Accessibility options')}><span aria-hidden="true">Aa</span></button>
      <div class="a11y-panel" id="a11y-panel" role="dialog" hidden ${A('aria-label', 'a11y.open', 'Accessibility options')}>
        ${E('h2', 'a11y.h', 'Accessibility Options')}
        <div class="row" role="group" ${A('aria-label', 'a11y.size', 'Text size')}><button type="button" class="btn btn--sm" data-fs="-1" ${A('aria-label', 'a11y.smaller', 'Smaller text')}>A−</button><button type="button" class="btn btn--sm" data-fs="0" ${A('aria-label', 'a11y.reset', 'Reset text size')}>A</button><button type="button" class="btn btn--sm" data-fs="1" ${A('aria-label', 'a11y.larger', 'Larger text')}>A+</button></div>
        <label><input type="checkbox" data-hc> ${T('a11y.contrast', 'High contrast')}</label>
        <label><input type="checkbox" data-rm> ${T('a11y.motion', 'Reduce motion')}</label>
        <p class="small muted"><a href="${p}accessibility/" data-i18n="a11y.stmt">${esc(reg('a11y.stmt', 'Accessibility statement'))}</a></p>
      </div>
    </div>
  </div>
</header>
<main id="main" tabindex="-1">
${body}
</main>
<footer class="site-footer" role="contentinfo">
  <div class="wrap">
    <div class="grid g4">
      <div>${E('h2', 'f.explore', 'Explore')}<ul>${NAV.map(([h, k, d]) => `<li><a href="${p}${h}" data-i18n="${k}">${esc(reg(k, d))}</a></li>`).join('')}</ul></div>
      <div>${E('h2', 'f.apply', 'Apply')}<ul><li><a href="${p}jobs/" data-i18n="f.allroles">${esc(reg('f.allroles', 'All open roles'))}</a></li><li><a href="${p}jobs/?saved=1" data-i18n="f.savedroles">${esc(reg('f.savedroles', 'Saved roles'))}</a></li><li><a href="${CONFIG.sr.jobsHost}/${CONFIG.sr.company}" target="_blank" rel="noopener noreferrer" data-i18n="f.community">${esc(reg('f.community', 'Join our talent community'))}</a> <span class="sr-only" data-i18n="a11y.newtab">${esc(reg('a11y.newtab', '(opens in a new tab)'))}</span></li></ul></div>
      <div>${E('h2', 'f.trust', 'Trust And Access')}<ul><li><a href="${p}trust/" data-i18n="nav.trust">${esc(reg('nav.trust', 'Candidate Promise'))}</a></li><li><a href="${p}trust/#fraud" data-i18n="f.fraud">${esc(reg('f.fraud', 'Recruitment fraud warning'))}</a></li><li><a href="${p}accessibility/" data-i18n="a11y.stmt">${esc(reg('a11y.stmt', 'Accessibility statement'))}</a></li><li><a href="${p}accessibility/#credits" data-i18n="f.credits">${esc(reg('f.credits', 'Image credits'))}</a></li></ul></div>
      <div>${E('h2', 'f.contact', 'Contact')}<ul><li><a href="mailto:${CONFIG.brand.contactCareers}">${CONFIG.brand.contactCareers}</a></li><li><a href="mailto:${CONFIG.brand.contactAccommodations}">${CONFIG.brand.contactAccommodations}</a></li></ul></div>
    </div>
    <p class="fine" data-i18n="f.fine">${esc(reg('f.fine', 'OmniForge Materials is a fictional company created for SuccessLabs Academy case studies. All people, statistics and sample roles are synthetic or illustrative. Photography is from Unsplash.'))}</p>
  </div>
</footer>
<div class="live" id="live" role="status" aria-live="polite" aria-atomic="true"></div>
<script type="module" src="${p}assets/${module || 'app'}.js"></script>
</body>
</html>`;
}
