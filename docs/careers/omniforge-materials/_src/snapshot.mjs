// Snapshot the public SmartRecruiters postings into data/jobs.json, then rebuild the site.
//   node _src/snapshot.mjs                 live fetch (needs network access to api.smartrecruiters.com)
//   JOBS_FIXTURE=path.json node _src/snapshot.mjs   offline test: read {content:[...]} or an array of postings
// Uses only the public Postings API (no credentials). Writes {source, fetchedAt, jobs:[...]}.
import { writeFileSync, readFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { CONFIG } from '../assets/config.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const { company, api, pageSize = 100, maxPages = 5 } = CONFIG.sr;
const getJson = async (url) => {
  const r = await fetch(url, { headers: { accept: 'application/json' } });
  if (!r.ok) throw new Error(`${r.status} ${r.statusText} for ${url}`);
  return r.json();
};

let list = [];
let source = 'fixture';
if (process.env.JOBS_FIXTURE) {
  const f = JSON.parse(readFileSync(process.env.JOBS_FIXTURE, 'utf8'));
  list = Array.isArray(f) ? f : f.content || f.jobs || [];
} else {
  source = `${api}/companies/${company}/postings`;
  for (let p = 0; p < maxPages; p++) {
    const page = await getJson(`${source}?limit=${pageSize}&offset=${p * pageSize}`);
    list.push(...(page.content || []));
    if (list.length >= (page.totalFound ?? 0) || !(page.content || []).length) break;
  }
}

const jobs = [];
for (const item of list) {
  let detail = {};
  if (!process.env.JOBS_FIXTURE) {
    try { detail = await getJson(`${source}/${item.id}`); } catch (e) { console.warn('detail failed', item.id, e.message); }
  } else detail = item;
  jobs.push({ ...item, jobAd: detail.jobAd || item.jobAd, applyUrl: detail.applyUrl || item.applyUrl, postingUrl: detail.postingUrl || item.postingUrl });
}

if (!jobs.length && !process.env.JOBS_FIXTURE) {
  console.error('No postings returned; leaving data/jobs.json unchanged.');
  process.exit(0);
}
mkdirSync(join(root, 'data'), { recursive: true });
writeFileSync(join(root, 'data', 'jobs.json'), JSON.stringify({ source, fetchedAt: new Date().toISOString(), jobs }, null, 1));
console.log(`snapshot: ${jobs.length} postings`);
const r = spawnSync(process.execPath, [join(root, '_src', 'build.mjs')], { stdio: 'inherit' });
process.exit(r.status ?? 0);
