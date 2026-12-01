import { ready, loadJobs, store, t, fmt, lang, ROOT, savedIds, updateSavedUI } from './app.js';
import { renderJobCard, filterJobs, emptyFilters, matchJobs, sortJobs } from './jobs-core.js';

await ready;
const href = (j) => `${ROOT}job/?id=${encodeURIComponent(j.id)}`;
let state = null;

function paint() {
  if (!state) return;
  const { jobs } = state;
  const saved = savedIds();
  const feat = sortJobs(jobs, 'newest').slice(0, 6);
  const box = document.getElementById('featured');
  box.removeAttribute('aria-busy');
  box.innerHTML = feat.length ? feat.map((j) => renderJobCard(j, t, { href, saved: saved.includes(j.id), locale: lang() })).join('') : `<p class="empty">${t('s.none', 'No roles match yet.')}</p>`;

  document.querySelectorAll('[data-chain-count]').forEach((a) => {
    const u = new URL(a.dataset.chainCount, ROOT); const f = emptyFilters();
    u.searchParams.forEach((v, k) => { if (k in f) f[k] = v; });
    const n = filterJobs(jobs, f).length;
    a.textContent = n ? fmt(n === 1 ? t('chain.one', '{n} open role') : t('chain.many', '{n} open roles'), { n }) : '';
  });

  // Recommendations from this device only: roles you viewed or saved, plus your matcher profile.
  const seen = [...new Set([...store.get('viewed', []), ...saved])];
  const prof = store.get('profile', null);
  const seedText = [prof?.text || '', ...seen.map((id) => jobs.find((j) => j.id === id)?.title || '')].join(' ').trim();
  const rec = document.getElementById('recommended');
  if (seedText) {
    const m = matchJobs(jobs, { ...(prof || {}), text: seedText });
    const list = jobs.filter((j) => m.has(j.id) && !seen.includes(j.id)).sort((a, b) => m.get(b.id).score - m.get(a.id).score).slice(0, 3);
    if (list.length) { rec.hidden = false; document.getElementById('recommended-list').innerHTML = list.map((j) => renderJobCard(j, t, { href, saved: saved.includes(j.id), match: m.get(j.id), locale: lang() })).join(''); updateSavedUI(); return; }
  }
  rec.hidden = true; updateSavedUI();
}

loadJobs((s) => { state = s; paint(); }).then((s) => { state = s; paint(); });
document.addEventListener('ofm:lang', paint);
document.addEventListener('ofm:saved', paint);
