import { ready, loadJob, loadJobs, store, t, lang, ROOT, trackView, updateSavedUI, applyI18n } from './app.js';
import { renderJobDetail, jobPostingLd, similarJobs, slug, locationText, normalizeJob } from './jobs-core.js';
import { CONFIG } from './config.js';

await ready;
const root = document.getElementById('job-root');
const pre = root.hasAttribute('data-prerendered');
const id = pre ? root.dataset.jobId : new URLSearchParams(location.search).get('id');
let job = null;

const opts = () => ({ jobsHref: `${ROOT}jobs/`, trustHref: `${ROOT}trust/`, locale: lang(), source: 'job-page' });

function setMeta(j, isStatic) {
  document.title = `${j.title}, ${locationText(j)} | ${CONFIG.brand.name} Careers`;
  const desc = `${j.title} at ${CONFIG.brand.name} in ${locationText(j)}. Apply on SmartRecruiters.`;
  document.querySelector('meta[name=description]')?.setAttribute('content', desc);
  if (!isStatic) {
    const c = document.querySelector('link[rel=canonical]'); if (c) c.href = `${CONFIG.site.baseUrl}job/?id=${encodeURIComponent(j.id)}`;
    const s = document.createElement('script'); s.type = 'application/ld+json'; s.textContent = JSON.stringify(jobPostingLd(j)); document.head.appendChild(s);
  }
}
function paint() {
  if (!job) return;
  if (!pre || document.documentElement.lang !== 'en') { root.innerHTML = renderJobDetail(job, t, opts()); applyI18n(root); }
  updateSavedUI(); fillSimilar();
}
let allJobs = null;
async function fillSimilar() {
  if (!allJobs) allJobs = (await loadJobs()).jobs;
  const list = similarJobs(job, allJobs, 3);
  const box = document.getElementById('similar'); if (!box) return;
  if (!list.length) { box.hidden = true; return; }
  box.hidden = false;
  document.getElementById('similar-list').innerHTML = list.map((j) => `<li><a href="${ROOT}job/?id=${encodeURIComponent(j.id)}">${j.title.replace(/</g, '&lt;')}</a><br><span class="small muted">${locationText(j, lang()).replace(/</g, '&lt;')}</span></li>`).join('');
}

if (!id) {
  root.innerHTML = `<div class="empty" style="margin-block:3rem"><h1 class="h4">${t('job.none.h', 'Role not found')}</h1><p>${t('job.none.p', 'Choose a role from the list of open jobs.')}</p><a class="btn btn--primary" href="${ROOT}jobs/">${t('nav.jobs', 'Find Jobs')}</a></div>`;
} else {
  const r = await loadJob(id);
  if (!r.job) {
    root.innerHTML = `<div class="empty" style="margin-block:3rem"><h1 class="h4">${t('job.closed.h', 'This role is no longer open')}</h1><p>${t('job.closed.p', 'It may have been filled. See the roles that are open now.')}</p><a class="btn btn--primary" href="${ROOT}jobs/">${t('nav.jobs', 'Find Jobs')}</a></div>`;
  } else {
    job = r.job; trackView(job.id); setMeta(job, pre); paint();
    document.addEventListener('ofm:lang', paint);
  }
}
