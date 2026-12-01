// Shared runtime: storage, translations, accessibility options, header behaviour and job loading.
import { CONFIG } from './config.js';
import { normalizeJob } from './jobs-core.js';

export const ROOT = new URL('../', import.meta.url).href;
const KEY = 'ofm.v1';

/* ---------- Safe storage (works when storage is blocked) ---------- */
let mem = {};
export const store = {
  all() { try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch { return mem; } },
  save(o) { mem = o; try { localStorage.setItem(KEY, JSON.stringify(o)); } catch { /* ignore */ } },
  get(k, d) { const v = this.all()[k]; return v === undefined ? d : v; },
  set(k, v) { const o = this.all(); o[k] = v; this.save(o); },
  clear() { mem = {}; try { localStorage.removeItem(KEY); } catch { /* ignore */ } }
};

/* ---------- Translations ---------- */
let dict = {};
export const lang = () => document.documentElement.lang || 'en';
export const t = (key, def) => dict[key] ?? def;
export const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k] ?? '');
export function applyI18n(scope = document) {
  scope.querySelectorAll('[data-i18n]').forEach((el) => { if (el.dataset.en === undefined) el.dataset.en = el.textContent; const v = dict[el.dataset.i18n]; el.textContent = v ?? el.dataset.en; });
  scope.querySelectorAll('[data-i18n-attr]').forEach((el) => el.dataset.i18nAttr.split(';').forEach((p) => { const [a, k] = p.split(':'); const key = 'data-en-' + a; if (!el.hasAttribute(key)) el.setAttribute(key, el.getAttribute(a) || ''); const v = dict[k]; el.setAttribute(a, v ?? el.getAttribute(key)); }));
}
export async function setLang(code, persist = true) {
  const cfg = CONFIG.languages.find((l) => l.code === code) || CONFIG.languages[0];
  dict = {};
  if (cfg.code !== 'en') { try { const r = await fetch(`${ROOT}assets/i18n/${cfg.code}.json`); if (r.ok) dict = await r.json(); } catch { /* English fallback */ } }
  const d = document.documentElement; d.lang = cfg.code; d.dir = cfg.dir || 'ltr';
  if (persist) store.set('lang', cfg.code);
  applyI18n();
  document.querySelectorAll('[data-lang]').forEach((s) => { s.value = cfg.code; });
  document.dispatchEvent(new CustomEvent('ofm:lang', { detail: cfg.code }));
}

/* ---------- Announcements ---------- */
export function announce(msg) { const el = document.getElementById('live'); if (el) { el.textContent = ''; setTimeout(() => { el.textContent = msg; }, 30); } }
export function toast(msg) {
  const el = document.createElement('div'); el.className = 'toast'; el.textContent = msg; document.body.appendChild(el); announce(msg); setTimeout(() => el.remove(), 2600);
}

/* ---------- Saved roles ---------- */
export const savedIds = () => store.get('saved', []);
export function updateSavedUI() {
  const ids = savedIds();
  document.querySelectorAll('[data-saved-count]').forEach((e) => { e.textContent = ids.length; });
  document.querySelectorAll('[data-save]').forEach((b) => {
    const on = ids.includes(b.dataset.save); b.setAttribute('aria-pressed', on);
    const ic = b.querySelector('[aria-hidden]'); if (ic) ic.textContent = on ? '★' : '☆';
    const lb = b.querySelector('[data-save-label]'); if (lb) lb.textContent = on ? t('job.saved', 'Saved') : t('job.save', 'Save');
  });
}
export function toggleSave(id) {
  let ids = savedIds(); const on = ids.includes(id);
  ids = on ? ids.filter((x) => x !== id) : [...ids, id]; store.set('saved', ids); updateSavedUI();
  toast(on ? t('toast.removed', 'Removed from saved roles') : t('toast.saved', 'Saved. Find it under Saved in the header.'));
  document.dispatchEvent(new CustomEvent('ofm:saved'));
}
export function trackView(id) { const v = [id, ...store.get('viewed', []).filter((x) => x !== id)].slice(0, 12); store.set('viewed', v); }

/* ---------- Loading jobs: saved snapshot -> live SmartRecruiters API -> illustrative sample ---------- */
const getJSON = async (url, ms = 9000) => { const c = new AbortController(); const tm = setTimeout(() => c.abort(), ms); try { const r = await fetch(url, { signal: c.signal, headers: { Accept: 'application/json' } }); if (!r.ok) throw new Error(r.status); return await r.json(); } finally { clearTimeout(tm); } };
const apiBase = () => `${CONFIG.sr.api}/v1/companies/${encodeURIComponent(CONFIG.sr.company)}/postings`;
let snapshotCache = null;
export async function loadSnapshot() { if (!snapshotCache) { try { snapshotCache = await getJSON(`${ROOT}data/jobs.json`, 6000); } catch { snapshotCache = { jobs: [] }; } } return snapshotCache; }
export async function loadSample() { const d = await getJSON(`${ROOT}data/sample-jobs.json`, 6000); return d.jobs.map((r) => normalizeJob(r)); }

export async function loadJobs(onUpdate = () => {}) {
  const snap = await loadSnapshot();
  const snapJobs = (snap.jobs || []).map((r) => normalizeJob(r, r));
  const byId = new Map(snapJobs.map((j) => [j.id, j]));
  if (snapJobs.length) onUpdate({ jobs: snapJobs, source: 'snapshot' });
  const cached = sessionStorage.getItem('ofm.live'); // fresh live list, avoids refetching on every page
  if (cached) { try { const c = JSON.parse(cached); if (Date.now() - c.at < CONFIG.sr.cacheMinutes * 60000) { const jobs = c.jobs.map((r) => mergeSections(normalizeJob(r), byId)); const res = { jobs, source: 'live' }; onUpdate(res); return res; } } catch { /* refetch */ } }
  try {
    let offset = 0, total = Infinity; const raw = [];
    for (let p = 0; p < CONFIG.sr.maxPages && offset < total; p++) {
      const d = await getJSON(`${apiBase()}?limit=${CONFIG.sr.pageSize}&offset=${offset}`);
      total = d.totalFound ?? d.content.length; raw.push(...d.content); offset += CONFIG.sr.pageSize; if (!d.content.length) break;
    }
    if (raw.length) {
      try { sessionStorage.setItem('ofm.live', JSON.stringify({ at: Date.now(), jobs: raw })); } catch { /* quota */ }
      const res = { jobs: raw.map((r) => mergeSections(normalizeJob(r), byId)), source: 'live' }; onUpdate(res); return res;
    }
    if (snapJobs.length) return { jobs: snapJobs, source: 'snapshot' };
    const res = { jobs: await loadSample(), source: 'sample', reason: 'empty' }; onUpdate(res); return res;
  } catch {
    if (snapJobs.length) return { jobs: snapJobs, source: 'snapshot', reason: 'offline' };
    const res = { jobs: await loadSample(), source: 'sample', reason: 'error' }; onUpdate(res); return res;
  }
}
function mergeSections(j, byId) { const s = byId.get(j.id); if (s?.sections && !j.sections) { j.sections = s.sections; j.bodyText = s.bodyText; j.applyUrl = s.applyUrl; Object.assign(j, { family: s.family, setting: s.setting, shift: s.shift }); } return j; }

export async function loadJob(id) {
  const snap = await loadSnapshot();
  const raw = (snap.jobs || []).find((r) => String(r.id) === id);
  if (raw) return { job: normalizeJob(raw, raw), source: 'snapshot' };
  try { const d = await getJSON(`${apiBase()}/${encodeURIComponent(id)}`); return { job: normalizeJob(d, d), source: 'live' }; } catch { /* try sample */ }
  const s = (await loadSample()).find((j) => j.id === id);
  return s ? { job: s, source: 'sample' } : { job: null };
}

/* ---------- Original SmartRecruiters Job Widget as a last-resort fallback ---------- */
export function mountWidget(mount) {
  if (!mount || mount.dataset.ready) return; mount.dataset.ready = '1';
  const w = CONFIG.widget; const s = document.createElement('script'); s.src = w.script;
  s.onload = () => { const { script, ...opts } = w; const i = document.createElement('script'); i.type = 'text/javascript'; i.className = 'job_widget'; i.textContent = `widget(${JSON.stringify(opts)});`; mount.appendChild(i); };
  document.head.appendChild(s);
}

/* ---------- Header, accessibility panel, global handlers ---------- */
function initChrome() {
  const menu = document.querySelector('[data-menu]'), nav = document.getElementById('nav');
  menu?.addEventListener('click', () => { const o = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', o); });
  const btn = document.querySelector('[data-a11y-open]'), panel = document.getElementById('a11y-panel');
  const close = () => { panel.hidden = true; btn.setAttribute('aria-expanded', 'false'); };
  btn?.addEventListener('click', () => { panel.hidden = !panel.hidden; btn.setAttribute('aria-expanded', !panel.hidden); if (!panel.hidden) panel.querySelector('button,input')?.focus(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { if (panel && !panel.hidden) { close(); btn.focus(); } nav?.classList.remove('open'); } });
  document.addEventListener('click', (e) => { if (panel && !panel.hidden && !panel.contains(e.target) && !btn.contains(e.target)) close(); });
  const ui = () => store.get('ui', {});
  const d = document.documentElement;
  const hc = panel?.querySelector('[data-hc]'), rm = panel?.querySelector('[data-rm]');
  if (hc) { hc.checked = !!ui().hc; hc.addEventListener('change', () => { store.set('ui', { ...ui(), hc: hc.checked }); hc.checked ? d.dataset.contrast = 'high' : delete d.dataset.contrast; }); }
  if (rm) { rm.checked = !!ui().rm; rm.addEventListener('change', () => { store.set('ui', { ...ui(), rm: rm.checked }); rm.checked ? d.dataset.motion = 'reduce' : delete d.dataset.motion; }); }
  panel?.querySelectorAll('[data-fs]').forEach((b) => b.addEventListener('click', () => { const cur = Number(ui().fs || 0); const n = b.dataset.fs === '0' ? 0 : Math.max(0, Math.min(3, cur + Number(b.dataset.fs))); store.set('ui', { ...ui(), fs: n }); n ? d.dataset.fs = n : delete d.dataset.fs; announce(`${t('a11y.size', 'Text size')}: ${n + 1}/4`); }));
  document.querySelectorAll('[data-lang]').forEach((s) => s.addEventListener('change', () => { const u = new URL(location.href); u.searchParams.delete('lang'); history.replaceState(null, '', u); setLang(s.value); }));
  document.addEventListener('click', (e) => {
    const sv = e.target.closest('[data-save]'); if (sv) { toggleSave(sv.dataset.save); return; }
    const sh = e.target.closest('[data-share]'); if (sh) { navigator.clipboard?.writeText(location.href).then(() => toast(t('toast.copied', 'Link copied')), () => toast(location.href)); return; }
    const cd = e.target.closest('[data-clear-data]'); if (cd) { store.clear(); updateSavedUI(); toast(t('toast.cleared', 'Saved data cleared from this browser')); }
  });
  // Photo failed to load (offline, blocked network): show a brand gradient instead of a broken icon.
  document.addEventListener('error', (e) => { const i = e.target; if (i.tagName === 'IMG' && i.hasAttribute('data-img-fallback')) { i.removeAttribute('src'); i.removeAttribute('srcset'); i.setAttribute('alt', ''); i.classList.add('img-fallback'); i.setAttribute('role', 'presentation'); } }, true);
  document.querySelectorAll('img[data-img-fallback]').forEach((i) => { if (i.complete && i.naturalWidth === 0 && i.src) i.dispatchEvent(new Event('error')); });
  updateSavedUI();
}

export async function boot() {
  initChrome();
  const q = new URLSearchParams(location.search).get('lang');
  const code = q || store.get('lang', '') || 'en';
  if (CONFIG.languages.some((l) => l.code === code)) { if (q) store.set('lang', code); await setLang(code, false); }
  document.querySelectorAll('[data-lang]').forEach((s) => { s.value = document.documentElement.lang; });
}
export const ready = boot();
