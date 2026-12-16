#!/usr/bin/env node
/* generate-manifest.mjs — regenerate the dashboard's field manifest.

   Committed on purpose: run it after any change to the site so the dashboard's
   field list, byte spans and content hashes match the pages again.

     node admin/tools/generate-manifest.mjs            # write admin/manifest/
     node admin/tools/generate-manifest.mjs --check    # verify, write nothing
     node admin/tools/generate-manifest.mjs --only index.html,ar/index.html

   It reads the raw bytes of each page and calls the same locator the browser
   uses (admin/lib/html-fields.js), so the manifest is a byte map of the files,
   not a parsed copy of them. */

import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import { execSync } from 'node:child_process';

const HERE = path.dirname(new URL(import.meta.url).pathname);
const ADMIN = path.resolve(HERE, '..');
const ROOT = path.resolve(ADMIN, '..');

// The browser module is plain ESM; load it through a data: URL so Node treats
// it as ESM regardless of the extension.
const libSrc = await fs.readFile(path.join(ADMIN, 'lib/html-fields.js'), 'utf8');
const lib = await import('data:text/javascript;base64,' + Buffer.from(libSrc).toString('base64'));

const sha256 = async (bytes) => crypto.createHash('sha256').update(bytes).digest('hex').slice(0, 16);
const blobSha = (bytes) => crypto.createHash('sha1')
  .update(Buffer.concat([Buffer.from('blob ' + bytes.length + '\0'), bytes])).digest('hex');

const args = process.argv.slice(2);
const check = args.includes('--check');
const ifChanged = args.includes('--if-changed');
const onlyArg = args.find((a) => a.startsWith('--only=')) || (args.includes('--only') ? args[args.indexOf('--only') + 1] : null);
const only = onlyArg ? onlyArg.split(',').map((s) => s.trim()).filter(Boolean) : null;

const ORIGIN = 'https://ahmedelmawgod.github.io';
const OWNER = 'ahmedelmawgod';
const REPO = 'ahmedelmawgod.github.io';
const BRANCH = 'main';

/* ---------- page discovery ---------- */

async function walk(dir, acc) {
  const entries = await fs.readdir(dir, { withFileTypes: true });
  for (const e of entries) {
    if (e.name === '.git' || e.name === 'admin' || e.name === 'node_modules') continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) await walk(full, acc);
    else if (e.name === 'index.html' || e.name === '404.html') {
      acc.push(path.relative(ROOT, full).split(path.sep).join('/'));
    }
  }
  return acc;
}

const allPages = (await walk(ROOT, []))
  .filter((p) => p !== 'sitemap.html') // the HTML sitemap is a URL list, not content
  .sort();

/* ---------- classification ---------- */

const GROUPS = [
  { id: 'home', n: 'الرئيسية' },
  { id: 'case', n: 'دراسات الحالة' },
  { id: 'article', n: 'المقالات' },
  { id: 'service', n: 'الخدمات' },
  { id: 'landing', n: 'صفحات الهبوط' },
  { id: 'aronly', n: 'صفحات عربية فقط' },
  { id: 'other', n: 'صفحات أخرى' },
];

function urlOf(p) {
  if (p === '404.html') return '/404.html';
  return '/' + p.replace(/index\.html$/, '');
}

function twinOf(p) {
  if (!p.startsWith('ar/')) return null;
  return p.slice(3);
}

function classify(p, twinExists) {
  const ar = p.startsWith('ar/');
  const rel = ar ? p.slice(3) : p;
  let group = 'landing';
  let type = 'landing';
  if (rel === 'index.html') { group = 'home'; type = 'home'; }
  else if (rel.startsWith('case-studies/')) { group = 'case'; type = 'case'; }
  else if (rel.startsWith('articles/')) { group = 'article'; type = 'article'; }
  else if (rel.startsWith('services/')) { group = 'service'; type = 'service'; }
  else if (ar && !twinExists) { group = 'aronly'; type = 'landing'; }
  else if (rel === '404.html') { group = 'other'; type = 'utility'; }
  else if (/^(audit|cv|about|contact|seo-[a-z]+)\//.test(rel)) { group = 'landing'; type = 'landing'; }
  return { group, type, lang: ar ? 'ar' : 'en' };
}

/* ---------- build ---------- */

const pages = [];
const manifestPages = [];
const problems = [];
let totalFields = 0;

const target = only ? allPages.filter((p) => only.includes(p)) : allPages;

for (const p of target) {
  const abs = path.join(ROOT, p);
  const buf = await fs.readFile(abs);
  const str = buf.toString('utf8');
  if (!Buffer.from(str, 'utf8').equals(buf)) {
    problems.push(`${p}: not valid UTF-8, skipped`);
    continue;
  }
  const { fields, sections } = lib.extractFields(str, { introName: 'أعلى الصفحة' });
  const byteMap = lib.buildByteOffsets(str);
  const out = [];
  for (const f of fields) out.push(await lib.serializeField(str, buf, byteMap, f, sha256));

  // image assets referenced from this page
  const assets = {};
  for (const f of out) {
    if (!f.src) continue;
    const src = f.src.split('?')[0].split('#')[0];
    if (!src.startsWith('/assets/') && !src.startsWith('assets/')) continue;
    const rel = src.replace(/^\//, '');
    if (assets[rel]) continue;
    try {
      const b = await fs.readFile(path.join(ROOT, rel));
      assets[rel] = { sha: blobSha(b), size: b.length };
    } catch {
      /* referenced file missing: leave it out rather than guess */
    }
  }

  const twin = twinOf(p);
  const twinExists = twin ? allPages.includes(twin) : false;
  const cls = classify(p, twinExists);
  const h1 = out.find((f) => f.sh === 'h1');
  const title = out.find((f) => f.sh === 'title');
  const id = p.replace(/\/index\.html$/, '').replace(/\.html$/, '').replace(/\//g, '-') || 'root';

  const page = {
    id,
    path: p,
    url: urlOf(p),
    lang: cls.lang,
    type: cls.type,
    group: cls.group,
    title: title ? title.x : '',
    h1: h1 ? h1.x : '',
    sha: blobSha(buf),
    bytes: buf.length,
    pair: twinExists ? twin : (p.startsWith('ar/') ? null : (allPages.includes('ar/' + p) ? 'ar/' + p : null)),
    sections,
    assets,
    fields: out,
  };
  manifestPages.push(page);
  pages.push({
    id, p, u: urlOf(p), lang: cls.lang, t: cls.type, g: cls.group,
    n: page.h1 || page.title, sha: page.sha, f: out.length,
    pair: twinExists ? twin : (p.startsWith('ar/') ? null : (allPages.includes('ar/' + p) ? 'ar/' + p : null)),
  });
  totalFields += out.length;
  if (!out.length) problems.push(`${p}: 0 fields`);
}

const commit = execSync('git rev-parse HEAD', { cwd: ROOT }).toString().trim();

// A digest of everything that is not a timestamp: the workflow uses it to tell
// a real change from a re-run, so regenerating never loops.
const digest = crypto.createHash('sha256')
  .update(JSON.stringify(manifestPages.map((p) => [p.id, p.path, p.sha, p.sections, p.fields])))
  .digest('hex').slice(0, 16);

const index = {
  digest,
  generatedAt: new Date().toISOString(),
  commit,
  repo: { owner: OWNER, repo: REPO, branch: BRANCH, origin: ORIGIN },
  generator: 'admin/tools/generate-manifest.mjs',
  groups: GROUPS.map((g) => ({ id: g.id, n: g.n, pages: pages.filter((p) => p.g === g.id).map((p) => p.id) }))
    .filter((g) => g.pages.length),
  pages,
  totals: { pages: pages.length, fields: totalFields },
};

const outDir = path.join(ADMIN, 'manifest');
const pagesDir = path.join(outDir, 'pages');

let unchanged = false;
if (ifChanged) {
  try {
    const prev = JSON.parse(await fs.readFile(path.join(outDir, 'index.json'), 'utf8'));
    unchanged = prev.digest === digest;
  } catch { unchanged = false; }
  if (unchanged) {
    console.log(`manifest unchanged (digest ${digest}), nothing written`);
    process.exit(0);
  }
}

if (!check) {
  await fs.mkdir(pagesDir, { recursive: true });
  await fs.writeFile(path.join(outDir, 'index.json'), JSON.stringify(index, null, 0) + '\n');
  for (const page of manifestPages) {
    await fs.writeFile(path.join(pagesDir, page.id + '.json'), JSON.stringify(page, null, 0) + '\n');
  }
  // drop manifests for pages that no longer exist
  const keep = new Set(manifestPages.map((p) => p.id + '.json'));
  for (const name of await fs.readdir(pagesDir)) {
    if (name.endsWith('.json') && !keep.has(name)) await fs.unlink(path.join(pagesDir, name));
  }
}

const perPage = manifestPages.map((p) => [p.path, p.fields.length]);
console.log(`pages: ${pages.length}  fields: ${totalFields}  commit: ${commit}`);
for (const [p, n] of perPage.sort((a, b) => b[1] - a[1]).slice(0, 6)) console.log(`  ${n.toString().padStart(5)}  ${p}`);
if (problems.length) {
  console.log('notes:');
  for (const p of problems) console.log('  ' + p);
}
if (check) console.log('--check: nothing written');
