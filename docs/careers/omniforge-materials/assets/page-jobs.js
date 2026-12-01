import { ready, loadJobs, store, t, fmt, lang, ROOT, savedIds, updateSavedUI, announce, toast, mountWidget } from './app.js';
import { FAMILIES, SETTINGS, renderJobCard, filterJobs, facetCounts, sortJobs, emptyFilters, matchJobs, countryName, familyLabel, settingLabel } from './jobs-core.js';

await ready;
const $ = (s, r = document) => r.querySelector(s);
const PAGE = 20;
let all = [], source = 'loading', shown = PAGE, scores = null;
const f = emptyFilters();
const KEYS = ['q', 'family', 'setting', 'country', 'type', 'level', 'shift', 'posted', 'sort'];
const href = (j) => `${ROOT}job/?id=${encodeURIComponent(j.id)}`;

/* ---------- URL <-> state ---------- */
function readURL() {
  const u = new URLSearchParams(location.search);
  KEYS.forEach((k) => { f[k] = u.get(k) ?? (k === 'sort' ? 'match' : ''); });
  f.saved = u.get('saved') === '1';
}
function writeURL() {
  const u = new URLSearchParams();
  KEYS.forEach((k) => { if (f[k] && !(k === 'sort' && f[k] === 'match')) u.set(k, f[k]); });
  if (f.saved) u.set('saved', '1');
  const l = new URLSearchParams(location.search).get('lang'); if (l) u.set('lang', l);
  history.replaceState(null, '', u.toString() ? `?${u}` : location.pathname + location.hash);
}

/* ---------- Facets ---------- */
const FACETS = [
  ['family', 'f-family', 'f.family.any', 'All career areas', (v) => t('fam.' + v, familyLabel(v))],
  ['setting', 'f-setting', 'f.setting.any', 'All work settings', (v) => t('set.' + v, settingLabel(v))],
  ['country', 'f-country', 'f.country.any', 'All countries', (v) => countryName(v, lang())],
  ['type', 'f-type', 'f.type.any', 'All types', (v) => v],
  ['level', 'f-level', 'f.level.any', 'All levels', (v) => v],
  ['shift', 'f-shift', 'f.shift.any', 'Any pattern', (v) => (v === 'day' ? t('shift.day.opt', 'Standard days') : v === 'shift' ? t('shift.shift.opt', 'Shift work') : t('shift.rotation.opt', 'Rotation roster'))]
];
function fillSelect(sel, anyKey, anyDef, entries, current) {
  sel.innerHTML = `<option value="">${t(anyKey, anyDef)}</option>` + entries.map(([v, label, n]) => `<option value="${v}"${v === current ? ' selected' : ''}>${label}${n != null ? ` (${n})` : ''}</option>`).join('');
}
function buildFacets() {
  const ids = savedIds();
  FACETS.forEach(([key, id, anyKey, anyDef, lab]) => {
    const counts = facetCounts(all, f, key, ids);
    if (f[key] && !counts.has(f[key])) counts.set(f[key], 0);
    const order = key === 'family' ? FAMILIES.map((x) => x.id) : key === 'setting' ? SETTINGS.map((x) => x.id) : key === 'shift' ? ['day', 'shift', 'rotation'] : [...counts.keys()].sort((a, b) => lab(a).localeCompare(lab(b)));
    fillSelect($('#' + id), anyKey, anyDef, order.filter((v) => counts.has(v)).map((v) => [v, lab(v), counts.get(v)]), f[key]);
  });
  fillSelect($('#f-posted'), 'f.posted.any', 'Any time', [['7', t('f.posted.7', 'Last 7 days')], ['30', t('f.posted.30', 'Last 30 days')]].map(([v, l]) => [v, l]), f.posted);
  // matcher selects (no counts)
  const prof = store.get('profile', {});
  fillSelect($('#m-family'), 'f.family.any', 'All career areas', FAMILIES.map((x) => [x.id, t('fam.' + x.id, x.label)]), prof.family || '');
  fillSelect($('#m-setting'), 'f.setting.any', 'All work settings', SETTINGS.map((x) => [x.id, t('set.' + x.id, x.label)]), prof.setting || '');
  fillSelect($('#m-country'), 'f.country.any', 'All countries', [...new Set(all.map((j) => j.country).filter(Boolean))].sort().map((c) => [c, countryName(c, lang())]), prof.country || '');
}

/* ---------- Render ---------- */
function activeChips() {
  const chips = [];
  const add = (k, label) => chips.push(`<button type="button" data-remove="${k}">${label} <span aria-hidden="true">×</span><span class="sr-only"> ${t('f.remove', 'Remove filter')}</span></button>`);
  FACETS.forEach(([k, , , , lab]) => { if (f[k]) add(k, lab(f[k])); });
  if (f.q) add('q', `“${f.q}”`);
  if (f.posted) add('posted', t('f.posted.' + f.posted, `Last ${f.posted} days`));
  if (f.saved) add('saved', t('f.savedonly', 'Saved roles only'));
  return chips.join('');
}
function noteHtml() {
  if (source === 'sample') return `<p class="notice notice--amber" role="note"><strong>${t('note.sample.h', 'Illustrative sample roles.')}</strong> ${t('note.sample.p', 'Live postings could not be loaded right now, or none are published yet. These samples show how the board works; applying opens the real SmartRecruiters page.')}</p>`;
  if (source === 'snapshot') return `<p class="notice" role="note">${t('note.snap', 'Showing the latest saved list of roles while we refresh live postings.')}</p>`;
  return '';
}
function render() {
  const ids = savedIds();
  const prof = store.get('profile', null);
  const hasProf = !!(prof && (prof.text?.trim() || prof.family || prof.setting || prof.country));
  scores = hasProf ? matchJobs(all, prof) : null;
  let list = filterJobs(all, f, ids);
  const sort = f.sort === 'match' && !scores ? 'newest' : f.sort;
  list = sortJobs(list, sort, scores);
  const countEl = $('#count');
  countEl.textContent = !all.length ? '' : list.length === 1 ? t('count.one', '1 role found') : fmt(t('count.many', '{n} roles found'), { n: list.length });
  $('#active').innerHTML = activeChips();
  $('#data-note').innerHTML = noteHtml();
  const box = $('#results'); box.removeAttribute('aria-busy');
  if (!all.length && source === 'loading') return;
  if (!list.length) {
    box.innerHTML = `<div class="empty"><h2 class="h4">${t('s.none.h', 'No roles match these filters')}</h2><p>${t('s.none.p', 'Try removing a filter, searching a broader word, or join our talent community.')}</p><button type="button" class="btn btn--ghost btn--sm" data-clear>${t('f.clear', 'Clear All Filters')}</button></div>`;
    $('#more').hidden = true;
  } else {
    box.innerHTML = list.slice(0, shown).map((j) => renderJobCard(j, t, { href, saved: ids.includes(j.id), match: scores?.get(j.id) && (sort === 'match' || f.sort !== 'match') ? scores.get(j.id) : null, locale: lang() })).join('');
    $('#more').hidden = list.length <= shown;
  }
  buildFacets(); updateSavedUI();
}
function changed(msg) { shown = PAGE; writeURL(); render(); if (msg) announce($('#count').textContent); }

/* ---------- Events ---------- */
document.querySelectorAll('[data-filter]').forEach((s) => s.addEventListener('change', () => { f[s.dataset.filter] = s.value; changed(true); }));
$('#sort').addEventListener('change', (e) => { f.sort = e.target.value; changed(true); });
$('[data-search-form]').addEventListener('submit', (e) => { e.preventDefault(); f.q = $('#q').value.trim(); changed(true); });
$('#more').addEventListener('click', () => { shown += PAGE; render(); });
$('[data-filter-toggle]').addEventListener('click', (e) => { const o = $('#filters').classList.toggle('open'); e.currentTarget.setAttribute('aria-expanded', o); });
document.addEventListener('click', (e) => {
  const rm = e.target.closest('[data-remove]'); if (rm) { const k = rm.dataset.remove; if (k === 'saved') f.saved = false; else f[k] = ''; if (k === 'q') $('#q').value = ''; changed(true); return; }
  if (e.target.closest('[data-clear]')) { Object.assign(f, emptyFilters()); $('#q').value = ''; changed(true); return; }
  if (e.target.closest('[data-copy-search]')) navigator.clipboard?.writeText(location.href).then(() => toast(t('toast.copied', 'Link copied')), () => toast(location.href));
});
document.addEventListener('ofm:saved', () => { if (f.saved) render(); });
document.addEventListener('ofm:lang', () => { render(); });

/* Smart matching: all processing happens locally; nothing is uploaded */
const mform = $('[data-match-form]');
mform.addEventListener('submit', (e) => {
  e.preventDefault();
  const d = new FormData(mform);
  const prof = { text: String(d.get('text') || ''), family: d.get('family') || '', setting: d.get('setting') || '', country: d.get('country') || '' };
  store.set('profile', prof); f.sort = 'match'; $('#sort').value = 'match';
  changed(false); const n = scores ? [...scores.keys()].length : 0;
  announce(fmt(t('match.done', '{n} roles matched your profile'), { n })); $('#results').scrollIntoView({ behavior: 'smooth', block: 'start' });
});
$('[data-match-clear]').addEventListener('click', () => { store.set('profile', null); mform.reset(); changed(false); toast(t('match.cleared', 'Matching cleared')); });
const savedProf = store.get('profile', null);
if (savedProf?.text) $('#m-text').value = savedProf.text;
if (location.hash === '#match') $('#match').open = true;

/* ---------- Boot ---------- */
readURL(); $('#q').value = f.q; $('#sort').value = f.sort;
loadJobs((s) => { all = s.jobs; source = s.source; render(); }).then((s) => {
  all = s.jobs; source = s.source; render();
  if (s.reason === 'error' || s.reason === 'offline') { $('#widget-fallback').hidden = false; mountWidget($('#widget-mount')); }
});
