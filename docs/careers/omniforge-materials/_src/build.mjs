// Static page generator. Run from the site folder:  node _src/build.mjs
// Writes every HTML page, assets/i18n/en.json and sitemap.xml. No dependencies.
import { mkdirSync, writeFileSync, readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { CONFIG } from '../assets/config.js';
import * as P from './pages.mjs';
import { DICT } from './layout.mjs';
import { renderJobDetail } from '../assets/jobs-core.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const out = (rel, data) => { const f = join(root, rel); mkdirSync(dirname(f), { recursive: true }); writeFileSync(f, data); };

const pages = { 'index.html': P.home(), 'jobs/index.html': P.jobs(), 'job/index.html': P.jobShell(), 'teams/index.html': P.teams(), 'life/index.html': P.life(), 'process/index.html': P.process(), 'trust/index.html': P.trust(), 'accessibility/index.html': P.accessibility() };
Object.entries(pages).forEach(([k, v]) => out(k, v));

// Pre-render static pages for any jobs captured in data/jobs.json (written by the snapshot script).
const urls = ['', 'jobs/', 'teams/', 'life/', 'process/', 'trust/', 'accessibility/'];
const snap = join(root, 'data', 'jobs.json');
let staticCount = 0;
if (existsSync(snap)) {
  const { normalizeJob } = await import('../assets/jobs-core.js');
  const data = JSON.parse(readFileSync(snap, 'utf8'));
  for (const raw of data.jobs || []) { const j = normalizeJob(raw, raw); const { path, html } = P.jobStatic(j); out(path + 'index.html', html); urls.push(path); staticCount++; }
}
out('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map((u) => `  <url><loc>${CONFIG.site.baseUrl}${u}</loc></url>`).join('\n')}\n</urlset>\n`);
out('robots.txt', `User-agent: *\nAllow: /\nSitemap: ${CONFIG.site.baseUrl}sitemap.xml\n`);

// Keys built dynamically in the browser (labels for sector facets): register their English text too.
import { SETTINGS as _S, FAMILIES as _F } from '../assets/jobs-core.js';
import { reg } from './layout.mjs';
_S.forEach((x) => reg('set.' + x.id, x.label)); _F.forEach((x) => reg('fam.' + x.id, x.label));
[['f.family.any', 'All career areas'], ['f.setting.any', 'All work settings'], ['f.country.any', 'All countries'], ['f.type.any', 'All types'], ['f.level.any', 'All levels'], ['f.shift.any', 'Any pattern'], ['f.posted.any', 'Any time']].forEach(([k, v]) => reg(k, v));
[['sec.company','About OmniForge Materials'],['sec.role','The Role'],['sec.quals','What You Bring'],['sec.more','More Information']].forEach(([k, v]) => reg(k, v));
reg('shift.shift', 'Shift work'); reg('shift.rotation', 'Rotation roster');
reg('shift.day.long', 'Standard day pattern'); reg('shift.shift.long', 'Shift work (as described in the posting)'); reg('shift.rotation.long', 'Rotation roster (as described in the posting)');

// Client-side strings (t('key', 'default') calls in assets/*.js) also need translations: harvest them.
const jsDir = join(root, 'assets');
for (const f of readdirSync(jsDir).filter((x) => x.endsWith('.js'))) {
  const src = readFileSync(join(jsDir, f), 'utf8');
  for (const m of src.matchAll(/\bt\(\s*'([\w.]+)'\s*,\s*'((?:[^'\\]|\\.)*)'/g)) if (!DICT[m[1]]) DICT[m[1]] = m[2].replace(/\\'/g, "'");
}
out('assets/i18n/en.json', JSON.stringify(DICT, null, 1));

// Coverage report for translations
const report = [];
for (const l of CONFIG.languages.filter((x) => x.code !== 'en')) {
  const f = join(root, 'assets', 'i18n', `${l.code}.json`);
  const d = existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')) : {};
  const missing = Object.keys(DICT).filter((k) => !d[k]);
  report.push(`${l.code}: ${Object.keys(DICT).length - missing.length}/${Object.keys(DICT).length}${missing.length ? ' missing ' + missing.length : ''}`);
  if (process.argv.includes('--missing') && missing.length) writeFileSync(`/tmp/missing-${l.code}.json`, JSON.stringify(Object.fromEntries(missing.map((k) => [k, DICT[k]])), null, 1));
}
console.log(`pages: ${Object.keys(pages).length} + ${staticCount} static jobs; strings: ${Object.keys(DICT).length}\n${report.join('\n')}`);
