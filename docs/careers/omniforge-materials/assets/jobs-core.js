// Pure job logic and renderers. No DOM access, so the same code runs in the browser and in Node
// (the Node build uses it to pre-render static job pages for search engines).
import { CONFIG } from './config.js';

export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

/* ---------- Sector taxonomy (materials: cement, aggregates, mining) ---------- */
export const FAMILIES = [
  { id: 'ops', label: 'Plant Operations & Production', kw: ['operator', 'kiln', 'clinker', 'cement', 'plant', 'production', 'control room', 'grinding', 'crusher', 'process', 'shift', 'packing', 'quality'] },
  { id: 'mining', label: 'Mining & Quarrying', kw: ['mine', 'mining', 'quarry', 'blast', 'drill', 'haul', 'excavator', 'geolog', 'survey', 'mineral', 'ore', 'pit', 'aggregate', 'limestone'] },
  { id: 'maint', label: 'Maintenance & Reliability', kw: ['maintenance', 'reliab', 'mechanic', 'electrician', 'millwright', 'technician', 'instrument', 'planner', 'welder', 'fitter'] },
  { id: 'eng', label: 'Engineering & Projects', kw: ['engineer', 'project', 'civil', 'capex', 'design', 'construction', 'geotechnical', 'structural'] },
  { id: 'hse', label: 'Health, Safety & Environment', kw: ['safety', 'hse', 'ehs', 'environment', 'health', 'emergency', 'permit', 'occupational'] },
  { id: 'scm', label: 'Supply Chain & Logistics', kw: ['logistics', 'supply', 'procure', 'dispatch', 'fleet', 'rail', 'port', 'terminal', 'warehouse', 'driver', 'transport', 'sourcing', 'buyer'] },
  { id: 'sust', label: 'Sustainability & Decarbonisation', kw: ['sustainab', 'carbon', 'decarbon', 'alternative fuel', 'circular', 'ccus', 'esg', 'emission', 'energy transition', 'climate'] },
  { id: 'digital', label: 'Digital, Data & Automation', kw: ['software', 'data', 'digital', 'scada', 'automation', 'analyst', 'cyber', 'sap', 'developer', 'cloud', 'machine learning', 'ai '] },
  { id: 'commercial', label: 'Commercial & Customer', kw: ['sales', 'marketing', 'customer', 'technical service', 'commercial', 'pricing', 'key account', 'business development'] },
  { id: 'corp', label: 'Corporate Functions', kw: ['finance', 'human resources', 'hr ', 'legal', 'talent', 'payroll', 'accounting', 'communications', 'recruiter', 'controller', 'audit', 'tax', 'treasury'] },
  { id: 'early', label: 'Early Careers', kw: ['graduate', 'intern', 'apprentice', 'trainee', 'early career', 'cadet', 'placement'] }
];
export const SETTINGS = [
  { id: 'plant', label: 'Cement & Materials Plant', kw: ['plant', 'kiln', 'cement', 'clinker', 'mill', 'grinding', 'concrete', 'factory'] },
  { id: 'mine', label: 'Quarry & Mine Site', kw: ['mine', 'mining', 'quarry', 'pit', 'blast', 'drill', 'haul', 'aggregate', 'underground'] },
  { id: 'port', label: 'Port, Rail & Terminal', kw: ['port', 'terminal', 'rail', 'dispatch', 'logistics', 'fleet', 'depot', 'harbour', 'harbor'] },
  { id: 'office', label: 'Office & Hybrid', kw: ['office', 'hybrid', 'remote', 'headquarters', 'analyst', 'finance', 'hr ', 'legal', 'sales', 'marketing'] }
];
const SYN = [
  ['kiln', 'pyroprocess', 'clinker', 'burner', 'preheater'],
  ['crusher', 'crushing', 'comminution', 'milling', 'grinding'],
  ['haul', 'dump', 'hauler', 'truck', 'fleet', 'dumper'],
  ['blast', 'blasting', 'drill', 'drilling', 'explosive'],
  ['scada', 'dcs', 'plc', 'automation', 'instrumentation', 'control'],
  ['maintenance', 'mechanic', 'millwright', 'reliability', 'technician', 'fitter'],
  ['safety', 'hse', 'ehs', 'health', 'environment', 'incident'],
  ['carbon', 'decarbonisation', 'decarbonization', 'co2', 'emissions', 'sustainability', 'climate', 'ccus'],
  ['logistics', 'dispatch', 'transport', 'distribution', 'supply', 'shipping'],
  ['geology', 'geologist', 'geotechnical', 'survey', 'surveyor', 'mineral', 'ore', 'resource'],
  ['sap', 'erp', 'hana', 'successfactors'],
  ['data', 'analytics', 'analyst', 'bi', 'dashboard', 'python', 'sql'],
  ['electrical', 'electrician', 'electric', 'power', 'substation'],
  ['graduate', 'intern', 'trainee', 'apprentice', 'cadet', 'early'],
  ['sales', 'commercial', 'customer', 'account', 'marketing']
];
const STOP = new Set('a an and are as at be by for from has have i in is it of on or that the to was we with you your my our this these those will can able also not but if into over than then them they their who what when where which while about across more most such very per etc year years work working role roles job jobs experience experienced skills skill'.split(' '));
const SYN_MAP = new Map();
SYN.forEach((g, i) => g.forEach((w) => SYN_MAP.set(stem(w), 'g' + i)));

export function stem(w) {
  w = String(w).toLowerCase();
  if (w.length > 5) for (const s of ['ing', 'ers', 'ions', 'ion', 'ed', 'es', 'er', 'al', 'ly', 's']) if (w.endsWith(s) && w.length - s.length >= 4) return w.slice(0, -s.length);
  if (w.length > 4 && w.endsWith('s')) return w.slice(0, -1);
  return w;
}
export function tokenize(text) {
  const out = [];
  for (const m of String(text || '').toLowerCase().matchAll(/[\p{L}\p{N}+#/]+/gu)) {
    const raw = m[0];
    if (raw.length < 2 || STOP.has(raw) || /^\d+$/.test(raw)) continue;
    const s = stem(raw);
    out.push({ raw, key: SYN_MAP.get(s) || s });
  }
  return out;
}

/* ---------- Sanitiser (allow-list; used for ATS-provided HTML) ---------- */
const OK_TAGS = new Set(['p', 'ul', 'ol', 'li', 'b', 'strong', 'i', 'em', 'u', 'br', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'a', 'span', 'div', 'table', 'thead', 'tbody', 'tr', 'td', 'th', 'blockquote']);
export function sanitizeHtml(html) {
  let s = String(html ?? '');
  s = s.replace(/<!--[\s\S]*?-->/g, '').replace(/<(script|style|iframe|object|embed|svg|math|form|noscript)[\s\S]*?<\/\1\s*>/gi, '');
  s = s.replace(/<\/?([a-zA-Z][a-zA-Z0-9]*)\b([^>]*)>/g, (m, tag, attrs) => {
    tag = tag.toLowerCase();
    if (!OK_TAGS.has(tag)) return '';
    if (m.startsWith('</')) return `</${tag}>`;
    if (tag === 'a') {
      const h = /href\s*=\s*("([^"]*)"|'([^']*)')/i.exec(attrs);
      const url = h ? (h[2] ?? h[3]).trim() : '';
      return /^(https?:|mailto:)/i.test(url) ? `<a href="${esc(url)}" target="_blank" rel="noopener noreferrer">` : '<a>';
    }
    return `<${tag}>`;
  });
  return s.replace(/<[^>]*$/, '');
}
export function stripHtml(html) {
  return String(html ?? '').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
}

/* ---------- Normalise a SmartRecruiters posting ---------- */
const hit = (text, kws) => kws.filter((k) => text.includes(k)).length;
export function classify(job) {
  const head = `${job.title} ${job.department} ${job.function}`.toLowerCase() + ' ';
  const body = (job.bodyText || '').toLowerCase().slice(0, 1500);
  const score = (kws, bias = 0) => hit(head, kws) * 3 + Math.min(hit(body, kws), 3) * 0.5 + bias;
  const best = (list, biasFor) => { let b = null, bs = 0; for (const x of list) { const sc = score(x.kw, biasFor ? biasFor(x) : 0); if (sc > bs) { b = x; bs = sc; } } return b; };
  const fam = FAMILIES.find((f) => f.id === 'early' && hit(head, f.kw) > 0) || best(FAMILIES);
  const set = best(SETTINGS, (x) => (['corp', 'commercial'].includes(fam?.id) && x.id === 'office' ? 4 : 0));
  const t = head + body;
  return {
    family: fam ? fam.id : 'corp',
    setting: job.remote ? 'office' : set ? set.id : 'office',
    shift: /\b(fifo|fly[- ]in|fly[- ]out|(\d+|two|three|four) weeks? on)\b/.test(t) ? 'rotation' : /(rotating|night|swing|12[- ]hour|8[- ]hour) shifts?|shift[- ](work|roster|pattern|crew|based|operator)|shift basis/.test(t) ? 'shift' : 'day'
  };
}
export function normalizeJob(raw, detail) {
  const loc = raw.location || {};
  const secs = detail?.jobAd?.sections || raw.sections || null;
  const sections = secs ? Object.fromEntries(Object.entries(secs).filter(([, v]) => v && v.text).map(([k, v]) => [k, { title: v.title || '', text: sanitizeHtml(v.text) }])) : null;
  const bodyText = sections ? stripHtml(Object.entries(sections).filter(([k]) => k !== 'companyDescription').map(([, s]) => s.text).join(' ')) : (raw.bodyText || '');
  const job = {
    id: String(raw.id),
    title: raw.name || raw.title || 'Untitled Role',
    ref: raw.refNumber || raw.ref || '',
    releasedDate: raw.releasedDate || '',
    city: loc.city || '', region: loc.region || '', country: (loc.country || '').toLowerCase(),
    remote: !!loc.remote || /remote/i.test(loc.fullLocation || ''),
    department: raw.department?.label || raw.department || '',
    function: raw.function?.label || raw.function || '',
    type: raw.typeOfEmployment?.label || raw.type || '',
    typeId: raw.typeOfEmployment?.id || raw.typeId || '',
    level: raw.experienceLevel?.label || raw.level || '',
    applyUrl: detail?.applyUrl || raw.applyUrl || '',
    postingUrl: detail?.postingUrl || raw.postingUrl || '',
    sections, bodyText, illustrative: !!raw.illustrative
  };
  Object.assign(job, raw.family ? { family: raw.family, setting: raw.setting, shift: raw.shift } : classify(job));
  return job;
}
export const countryName = (cc, locale = 'en') => { try { return new Intl.DisplayNames([locale], { type: 'region' }).of(cc.toUpperCase()) || cc.toUpperCase(); } catch { return cc.toUpperCase(); } };
export const locationText = (j, locale = 'en') => [j.city, j.region && j.region !== j.city ? j.region : '', j.country ? countryName(j.country, locale) : ''].filter(Boolean).join(', ') || (j.remote ? 'Remote' : '');
export const familyLabel = (id) => FAMILIES.find((f) => f.id === id)?.label || '';
export const settingLabel = (id) => SETTINGS.find((s) => s.id === id)?.label || '';
export const slug = (s) => String(s).toLowerCase().normalize('NFKD').replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-+|-+$/g, '').slice(0, 60) || 'role';
export function applyHref(job, source = 'job-page') {
  const base = job.applyUrl || job.postingUrl || `${CONFIG.sr.jobsHost}/${CONFIG.sr.company}/${encodeURIComponent(job.id)}`;
  try { const u = new URL(base); Object.entries({ ...CONFIG.utm, utm_content: source }).forEach(([k, v]) => u.searchParams.set(k, v)); return u.href; } catch { return base; }
}

/* ---------- Filtering, sorting, facet counts ---------- */
export const emptyFilters = () => ({ q: '', family: '', setting: '', country: '', type: '', level: '', posted: '', shift: '', sort: 'match', saved: false });
export function filterJobs(jobs, f, savedIds = [], skip = '') {
  const q = tokenize(f.q).map((t) => t.key);
  const days = f.posted ? Number(f.posted) : 0;
  const now = Date.now();
  return jobs.filter((j) => {
    if (f.saved && !savedIds.includes(j.id)) return false;
    if (skip !== 'family' && f.family && j.family !== f.family) return false;
    if (skip !== 'setting' && f.setting && j.setting !== f.setting) return false;
    if (skip !== 'country' && f.country && j.country !== f.country) return false;
    if (skip !== 'type' && f.type && j.type !== f.type) return false;
    if (skip !== 'level' && f.level && j.level !== f.level) return false;
    if (skip !== 'shift' && f.shift && j.shift !== f.shift) return false;
    if (days && j.releasedDate && now - Date.parse(j.releasedDate) > days * 864e5) return false;
    if (q.length) {
      const have = new Set(tokenize(`${j.title} ${j.department} ${j.function} ${j.city} ${j.region} ${j.country} ${j.type} ${j.level} ${familyLabel(j.family)} ${settingLabel(j.setting)} ${j.bodyText}`).map((t) => t.key));
      if (!q.every((k) => have.has(k))) return false;
    }
    return true;
  });
}
export function facetCounts(jobs, f, key, savedIds) {
  const counts = new Map();
  filterJobs(jobs, f, savedIds, key).forEach((j) => { const v = j[key]; if (v) counts.set(v, (counts.get(v) || 0) + 1); });
  return counts;
}
export function sortJobs(jobs, sort, scores) {
  const arr = [...jobs];
  if (sort === 'newest') arr.sort((a, b) => Date.parse(b.releasedDate || 0) - Date.parse(a.releasedDate || 0));
  else if (sort === 'title') arr.sort((a, b) => a.title.localeCompare(b.title));
  else if (scores) arr.sort((a, b) => (scores.get(b.id)?.score || 0) - (scores.get(a.id)?.score || 0));
  return arr;
}

/* ---------- Smart matching (runs entirely in the visitor's browser) ---------- */
export function matchJobs(jobs, profile) {
  const ptoks = tokenize(profile.text);
  const N = jobs.length || 1;
  const docs = jobs.map((j) => {
    const w = new Map();
    const add = (text, wt) => tokenize(text).forEach(({ key }) => w.set(key, Math.max(w.get(key) || 0, wt)));
    add(j.bodyText, 1); add(`${j.department} ${j.function} ${familyLabel(j.family)} ${settingLabel(j.setting)}`, 2); add(j.title, 3);
    return w;
  });
  const df = new Map();
  docs.forEach((w) => w.forEach((_, k) => df.set(k, (df.get(k) || 0) + 1)));
  const idf = (k) => Math.log((N + 1) / ((df.get(k) || 0) + 1)) + 1;
  const freq = new Map(), orig = new Map();
  ptoks.forEach(({ raw, key }) => { freq.set(key, (freq.get(key) || 0) + 1); if (!orig.has(key)) orig.set(key, raw); });
  const keys = [...freq.entries()].map(([k, n]) => ({ k, pw: (1 + 0.25 * Math.min(n - 1, 3)) * idf(k) })).sort((a, b) => b.pw - a.pw).slice(0, 25);
  const maxRaw = keys.reduce((s, x) => s + x.pw * 3, 0);
  const out = new Map();
  jobs.forEach((j, i) => {
    let raw = 0; const why = [];
    keys.forEach(({ k, pw }) => { const jw = docs[i].get(k); if (jw) { raw += pw * jw; why.push({ word: orig.get(k), w: pw * jw }); } });
    let score = maxRaw ? Math.sqrt(raw / maxRaw) * 100 : 0;
    const facets = [];
    if (profile.family && j.family === profile.family) { score += 12; facets.push('family'); }
    if (profile.setting && j.setting === profile.setting) { score += 8; facets.push('setting'); }
    if (profile.country && j.country === profile.country) { score += 8; facets.push('country'); }
    if (profile.level && j.level === profile.level) { score += 6; facets.push('level'); }
    score = Math.min(100, Math.round(score));
    if (score >= 12) out.set(j.id, { score, words: why.sort((a, b) => b.w - a.w).slice(0, 4).map((x) => x.word), facets });
  });
  return out;
}
export function similarJobs(job, jobs, n = 3) {
  const base = tokenize(`${job.title} ${job.department} ${job.function}`).map((t) => t.key);
  return jobs.filter((j) => j.id !== job.id).map((j) => {
    const keys = new Set(tokenize(`${j.title} ${j.department} ${j.function}`).map((t) => t.key));
    return { j, s: base.filter((k) => keys.has(k)).length + (j.family === job.family ? 2 : 0) + (j.country === job.country ? 1 : 0) };
  }).filter((x) => x.s > 0).sort((a, b) => b.s - a.s).slice(0, n).map((x) => x.j);
}

/* ---------- Structured data (Google for Jobs) ---------- */
const empType = (j) => { const t = `${j.typeId} ${j.type}`.toLowerCase(); return /intern/.test(t) ? 'INTERN' : /part/.test(t) ? 'PART_TIME' : /contract|temporary|temp|fixed/.test(t) ? 'CONTRACTOR' : 'FULL_TIME'; };
export function jobPostingLd(j) {
  const ld = {
    '@context': 'https://schema.org', '@type': 'JobPosting', title: j.title,
    description: Object.values(j.sections || {}).map((s) => (s.title ? `<h3>${esc(s.title)}</h3>` : '') + s.text).join('') || esc(j.title),
    datePosted: (j.releasedDate || '').slice(0, 10) || undefined, employmentType: empType(j), identifier: { '@type': 'PropertyValue', name: CONFIG.brand.name, value: j.ref || j.id },
    hiringOrganization: { '@type': 'Organization', name: CONFIG.brand.name, sameAs: CONFIG.site.baseUrl },
    directApply: false
  };
  if (j.remote) ld.jobLocationType = 'TELECOMMUTE';
  if (j.city || j.country) ld.jobLocation = { '@type': 'Place', address: { '@type': 'PostalAddress', addressLocality: j.city || undefined, addressRegion: j.region || undefined, addressCountry: j.country ? j.country.toUpperCase() : undefined } };
  return ld;
}

/* ---------- Renderers (return HTML strings; t(key, default) supplies translatable text) ---------- */
export const fmtDate = (iso, locale = 'en') => { try { return iso ? new Intl.DateTimeFormat(locale, { dateStyle: 'medium' }).format(new Date(iso)) : ''; } catch { return iso || ''; } };
const chip = (txt, cls = '') => txt ? `<li class="chip ${cls}">${esc(txt)}</li>` : '';

export function renderJobCard(j, t, o = {}) {
  const href = o.href(j);
  const m = o.match;
  const loc = locationText(j, o.locale);
  const saved = !!o.saved;
  return `<article class="job-card" data-id="${esc(j.id)}">
  <div class="job-card__main">
    <h3 class="job-card__title"><a href="${esc(href)}" data-job-link>${esc(j.title)}</a></h3>
    <ul class="chips" aria-label="${esc(t('job.details', 'Role details'))}">${chip(loc, 'chip--loc')}${chip(j.type)}${chip(familyLabel(j.family) && t('fam.' + j.family, familyLabel(j.family)), 'chip--fam')}${chip(t('set.' + j.setting, settingLabel(j.setting)), 'chip--set')}${j.shift !== 'day' ? chip(t('shift.' + j.shift, j.shift === 'rotation' ? 'Rotation roster' : 'Shift work')) : ''}</ul>
    ${m ? `<p class="match"><span class="match__score" aria-label="${esc(t('match.score', 'Match score'))}: ${m.score}%">${m.score}%</span> <span class="match__why">${m.words.length ? esc(t('match.because', 'Matches your')) + ' ' + m.words.map(esc).join(', ') : esc(t('match.prefs', 'Matches your preferences'))}</span></p>` : ''}
  </div>
  <div class="job-card__side">
    ${j.releasedDate ? `<time class="job-card__date" datetime="${esc(j.releasedDate)}">${esc(fmtDate(j.releasedDate, o.locale))}</time>` : ''}
    <button type="button" class="btn btn--ghost btn--sm" data-save="${esc(j.id)}" aria-pressed="${saved}"><span aria-hidden="true">${saved ? '★' : '☆'}</span> <span data-save-label>${esc(saved ? t('job.saved', 'Saved') : t('job.save', 'Save'))}</span><span class="sr-only"> ${esc(j.title)}</span></button>
  </div>
</article>`;
}

const SECTION_TITLES = { companyDescription: ['sec.company', 'About OmniForge Materials'], jobDescription: ['sec.role', 'The Role'], qualifications: ['sec.quals', 'What You Bring'], additionalInformation: ['sec.more', 'More Information'] };

export function renderJobDetail(j, t, o = {}) {
  const loc = locationText(j, o.locale);
  const glance = [
    [t('gl.location', 'Location'), loc], [t('gl.type', 'Employment Type'), j.type], [t('gl.level', 'Experience Level'), j.level],
    [t('gl.team', 'Team'), j.department || j.function], [t('gl.family', 'Career Area'), t('fam.' + j.family, familyLabel(j.family))],
    [t('gl.setting', 'Work Setting'), t('set.' + j.setting, settingLabel(j.setting))],
    [t('gl.pattern', 'Work Pattern'), t('shift.' + j.shift + '.long', j.shift === 'rotation' ? 'Rotation roster (as described in the posting)' : j.shift === 'shift' ? 'Shift work (as described in the posting)' : 'Standard day pattern')],
    [t('gl.posted', 'Posted'), fmtDate(j.releasedDate, o.locale)], [t('gl.ref', 'Reference'), j.ref || j.id]
  ].filter(([, v]) => v);
  const secs = j.sections
    ? Object.entries(j.sections).map(([k, s]) => { const [key, def] = SECTION_TITLES[k] || ['', s.title]; return `<section class="prose" aria-labelledby="sec-${esc(k)}"><h2 id="sec-${esc(k)}">${esc(key ? t(key, def) : def)}</h2>${s.text}</section>`; }).join('')
    : `<p>${esc(t('job.nodetail', 'The full description opens on the application page.'))}</p>`;
  const apply = applyHref(j, o.source || 'job-page');
  return `<nav class="crumbs" aria-label="${esc(t('nav.crumbs', 'Breadcrumb'))}"><a href="${esc(o.jobsHref)}">${esc(t('nav.jobs', 'Find Jobs'))}</a><span aria-hidden="true"> / </span><span aria-current="page">${esc(j.title)}</span></nav>
${j.illustrative ? `<p class="notice notice--amber" role="note">${esc(t('job.illus', 'Illustrative sample role: shown only until live postings load. Applying opens the real SmartRecruiters page for this company.'))}</p>` : ''}
<div class="detail">
  <div class="detail__main">
    <header class="detail__head"><p class="eyebrow">${esc(t('fam.' + j.family, familyLabel(j.family)))}</p><h1>${esc(j.title)}</h1><p class="detail__loc">${esc(loc)}</p></header>
    ${secs}
    <section class="prose" aria-labelledby="sec-trust"><h2 id="sec-trust">${esc(t('job.trust.h', 'Hiring Fairly And Safely'))}</h2>
      <p>${esc(t('job.trust.p', 'We never ask candidates for money, bank details or identity numbers at the application stage. Interviews are arranged only from our verified careers channels. We support accommodations at every step.'))} <a href="${esc(o.trustHref)}">${esc(t('job.trust.link', 'Read our Candidate Promise'))}</a>.</p></section>
  </div>
  <aside class="detail__side" aria-label="${esc(t('job.apply.h', 'Apply and role summary'))}">
    <div class="card card--pad">
      <a class="btn btn--primary btn--block" id="apply-main" href="${esc(apply)}" target="_blank" rel="noopener noreferrer" data-apply>${esc(t('job.apply', 'Apply On SmartRecruiters'))} <span class="sr-only">${esc(t('a11y.newtab', '(opens in a new tab)'))}</span><span aria-hidden="true">↗</span></a>
      <p class="muted small">${esc(t('job.apply.note', 'About 10 minutes. You can apply with a CV and will get a confirmation email.'))}</p>
      <div class="btn-row"><button type="button" class="btn btn--ghost btn--sm" data-save="${esc(j.id)}" aria-pressed="false"><span aria-hidden="true">☆</span> <span data-save-label>${esc(t('job.save', 'Save'))}</span></button>
      <button type="button" class="btn btn--ghost btn--sm" data-share>${esc(t('job.share', 'Copy Link'))}</button></div>
      <h2 class="h4">${esc(t('job.glance', 'At A Glance'))}</h2>
      <dl class="glance">${glance.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl>
      <h2 class="h4">${esc(t('job.before', 'Before You Apply'))}</h2>
      <ul class="checks"><li>${esc(t('job.before.1', 'Update your CV with kit, systems and sites you have worked on'))}</li><li>${esc(t('job.before.2', 'Have your right-to-work and certification details ready'))}</li><li>${esc(t('job.before.3', 'Need an adjustment? Tell us and we will arrange it'))}</li></ul>
    </div>
    <div class="card card--pad" id="similar" hidden><h2 class="h4">${esc(t('job.similar', 'Similar Roles'))}</h2><ul class="plain" id="similar-list"></ul></div>
  </aside>
</div>
<div class="apply-bar" role="region" aria-label="${esc(t('job.apply', 'Apply On SmartRecruiters'))}"><a class="btn btn--primary btn--block" href="${esc(apply)}" target="_blank" rel="noopener noreferrer" data-apply>${esc(t('job.apply.short', 'Apply Now'))} <span class="sr-only">${esc(t('a11y.newtab', '(opens in a new tab)'))}</span></a></div>`;
}
