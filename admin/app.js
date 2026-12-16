/* app.js — لوحة تعديل الموقع.
   تقرأ ملفات الموقع عبر api.github.com، وتكتب تعديلاً على بايتات محددة فقط:
   مفيش DOM بيتفك ويتعاد بناؤه، ولا وسيط، ولا تعديل على أي بايت خارج النص المختار. */

import * as F from './lib/html-fields.js';
import * as GH from './lib/github.js';
import * as Store from './lib/store.js';
import * as Vault from './lib/vault.js';

// the dashboard always runs on the site's own origin, and that is what the
// preview rewrites asset paths to
/* GitHub Pages cannot send frame-ancestors as a header, and a meta-tag CSP
   ignores it, so refuse to render inside someone else's frame. */
if (window.top !== window.self) {
  document.documentElement.innerHTML = '';
  const msg = document.createElement('p');
  msg.textContent = 'الصفحة دي مش بتشتغل جوه إطار. افتحها على الرابط بتاعها.';
  document.body.append(msg);
  throw new Error('framed');
}

const ORIGIN = location.origin;
const ADMIN_PREFIX = 'admin/';
const REPO = { owner: 'ahmedelmawgod', repo: 'ahmedelmawgod.github.io', branch: 'main', origin: ORIGIN };

const state = {
  index: null,
  page: null,
  pageId: null,
  fileBytes: null,
  fileText: null,
  draft: null,
  pairBytes: null,
  search: '',
  fieldSearch: '',
  previewMode: 'page',
  view: 'list',
  advOpen: false,
  advTab: 'preview',
  busy: false,
  lastPublish: null,
};

const SHAPE = {
  title: { n: 'عنوان التبويب', long: true, ltr: false },
  'meta.description': { n: 'وصف الصفحة (ميتا)', long: true },
  'og.title': { n: 'عنوان المشاركة (OG)', long: true },
  'og.description': { n: 'وصف المشاركة (OG)', long: true },
  'twitter.title': { n: 'عنوان تويتر', long: true },
  'twitter.description': { n: 'وصف تويتر', long: true },
  'og.image.alt': { n: 'نص بديل لصورة المشاركة (OG)', long: true },
  'twitter.image.alt': { n: 'نص بديل لصورة المشاركة (تويتر)', long: true },
  'ld.name': { n: 'الاسم في البيانات المنظمة', long: true },
  'ld.description': { n: 'الوصف في البيانات المنظمة', long: true },
  h1: { n: 'العنوان الرئيسي', long: false },
  h2: { n: 'عنوان فرعي', long: false },
  h3: { n: 'عنوان صغير', long: false },
  h4: { n: 'عنوان صغير', long: false },
  p: { n: 'فقرة', long: true },
  lede: { n: 'الفقرة التعريفية', long: true },
  li: { n: 'نقطة في قائمة', long: true },
  'faq.q': { n: 'سؤال', long: true },
  'faq.a': { n: 'جواب', long: true },
  td: { n: 'خلية جدول', long: false },
  th: { n: 'عنوان عمود', long: false },
  dt: { n: 'بند (تعريف)', long: false },
  dd: { n: 'قيمة (تعريف)', long: false },
  quote: { n: 'اقتباس', long: true },
  caption: { n: 'تعليق', long: true },
  'cta.label': { n: 'نص الزر', long: false },
  'cta.href': { n: 'رابط الزر', long: false, ltr: true },
  'img.alt': { n: 'نص بديل للصورة', long: false },
  'price.amount': { n: 'السعر', long: false, ltr: true },
  'price.currency': { n: 'العملة', long: false },
  'price.row': { n: 'سطر سعر', long: false },
};
const shapeInfo = (sh) => SHAPE[sh] || { n: sh, long: false };

const TITLE_GROUP = ['title', 'og.title', 'twitter.title', 'ld.name'];
const DESC_GROUP = ['meta.description', 'og.description', 'twitter.description', 'ld.description'];
const IMGALT_GROUP = ['og.image.alt', 'twitter.image.alt'];
const HEAD_ORDER = [...TITLE_GROUP, ...DESC_GROUP, ...IMGALT_GROUP];

/* ---------- tiny DOM helpers ---------- */

const $ = (sel, root = document) => root.querySelector(sel);
const view = () => $('#view');

function el(tag, attrs, ...kids) {
  const node = document.createElement(tag);
  if (attrs) {
    for (const [k, v] of Object.entries(attrs)) {
      if (v === null || v === undefined || v === false) continue;
      if (k === 'class') node.className = v;
      else if (k === 'text') node.textContent = v;
      else if (k.startsWith('on') && typeof v === 'function') node.addEventListener(k.slice(2), v);
      else if (k === 'dataset') Object.assign(node.dataset, v);
      else node.setAttribute(k, v === true ? '' : String(v));
    }
  }
  for (const kid of kids.flat()) {
    if (kid === null || kid === undefined || kid === false) continue;
    node.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
  }
  return node;
}

let toastTimer = null;
function toast(msg, kind) {
  const t = $('#toast');
  t.textContent = msg;
  t.className = 'toast' + (kind === 'err' ? ' err' : '');
  t.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { t.hidden = true; }, kind === 'err' ? 9000 : 4000);
}

function banner(msg, kind = 'info') {
  const b = $('#banner');
  if (!msg) { b.hidden = true; return; }
  b.className = 'banner ' + kind;
  b.textContent = msg;
  b.hidden = false;
}

const fmtBytes = (n) => (n < 1024 ? n + ' بايت' : (n / 1024).toFixed(1) + ' كيلوبايت');
const arDate = (ts) => new Date(ts).toLocaleString('ar-EG', {
  day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit',
});
const trim = (s, n = 90) => (s.length > n ? s.slice(0, n - 1) + '…' : s);

/* ---------- data loading ---------- */

async function ghGet(path, ref) {
  return GH.getFile(REPO, path, ref || REPO.branch);
}

function cacheKey(k) { return 'v2:' + k; }

// A page's field map is only valid for the manifest generation that produced it,
// so the cache key carries the generator's commit: regenerating the manifest
// retires every cached page map at once.
function pageCacheKey(id) {
  return cacheKey('page:' + id + '@' + (state.index ? state.index.commit : ''));
}

async function loadIndex(force = false) {
  if (!force) {
    const c = Store.cache.get(cacheKey('index'));
    if (c && c.totals) { state.index = c; return c; }
  }
  const file = await ghGet(ADMIN_PREFIX + 'manifest/index.json');
  const index = JSON.parse(F.dec(file.bytes));
  Store.cache.set(cacheKey('index'), index);
  state.index = index;
  return index;
}

async function loadPageManifest(pageId, force = false) {
  if (!force) {
    const c = Store.cache.get(pageCacheKey(pageId));
    if (c && c.fields) return c;
  }
  const file = await ghGet(ADMIN_PREFIX + 'manifest/pages/' + pageId + '.json');
  const page = JSON.parse(F.dec(file.bytes));
  Store.cache.set(pageCacheKey(pageId), page);
  return page;
}

function cachePage(page) {
  Store.cache.set(pageCacheKey(page.id), page);
}

/** Re-read a page from the repo and rebuild its field map from the live bytes.
    This is how the dashboard recovers when a file moved under a loaded draft. */
async function relocate(pageId) {
  const page = await loadPageManifest(pageId, true);
  const file = await ghGet(page.path);
  const text = F.dec(file.bytes);
  const { fields, sections } = F.extractFields(text, { introName: 'أعلى الصفحة' });
  const bm = F.buildByteOffsets(text);
  const out = [];
  for (const f of fields) out.push(await F.serializeField(text, file.bytes, bm, f, F.sha256Hex));
  const fresh = { ...page, sha: file.sha, bytes: file.bytes.length, sections, fields: out };
  cachePage(fresh);
  return { page: fresh, bytes: file.bytes, text };
}

/* ---------- draft handling ---------- */

function emptyDraft(page) {
  return { baseSha: page ? page.sha : null, fields: {} };
}

function segText(page, field, i) {
  const d = state.draft && state.draft.fields[field.k];
  if (d && d.segs && d.segs[i] !== undefined) return d.segs[i];
  const span = field.segs[i];
  return F.dec(state.fileBytes.subarray(span.s, span.e));
}

function segOriginal(field, i) {
  const span = field.segs[i];
  return F.dec(state.fileBytes.subarray(span.s, span.e));
}

function setSeg(field, i, value) {
  const cur = state.draft.fields[field.k] || { segs: [] };
  const segs = field.segs.map((_, n) => (cur.segs[n] !== undefined ? cur.segs[n] : segOriginal(field, n)));
  segs[i] = value;
  const changed = segs.some((v, n) => writeText(field, v) !== segOriginal(field, n));
  if (changed) state.draft.fields[field.k] = { segs };
  else delete state.draft.fields[field.k];
  persistDraft();
}

function persistDraft() {
  if (!state.page) return;
  const count = Object.keys(state.draft.fields).length;
  Store.drafts.set(state.page.id, count ? { ...state.draft, fields: state.draft.fields } : null);
}

function changedList() {
  if (!state.draft) return [];
  const out = [];
  for (const [key, val] of Object.entries(state.draft.fields)) {
    const field = state.page.fields.find((f) => f.k === key);
    if (!field) continue;
    const segs = [];
    field.segs.forEach((_, i) => {
      const orig = segOriginal(field, i);
      const typed = val.segs[i] !== undefined ? val.segs[i] : orig;
      const now = writeText(field, typed);
      if (now !== orig) segs.push({ i, text: now, orig });
    });
    if (segs.length) out.push({ key, field, segs });
  }
  return out;
}

/** What actually gets written for a typed value: a quote inside a JSON-LD
    string or an HTML attribute must not be able to break the file. */
function writeText(field, text) {
  if (field.sh.startsWith('ld.')) return text.replace(/\\/g, '\\\\').replace(/"/g, '\\"');
  if (field.attr) return text.replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  return text.replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

function fieldLabel(field) {
  const sec = state.page && state.page.sections[field.sec];
  const sh = shapeInfo(field.sh).n;
  return sec ? sh + ' — ' + trim(sec.n, 40) : sh;
}

/* ---------- publish ---------- */

class PublishConflict extends Error {
  constructor(detail, fileMoved) {
    super('conflict');
    this.detail = detail;
    this.fileMoved = fileMoved;
  }
}

/** Re-locate one segment in the freshly read file by the exact text it had when
    the page was opened. A single occurrence is accepted as is; when the text
    appears more than once, only occurrences that sit under this field's own
    section heading are considered, and exactly one of those must match. */
function relocSegment(freshText, page, field, recorded) {
  if (!recorded) return { ok: false, why: 'missing' };
  const occ = [];
  let i = freshText.indexOf(recorded);
  while (i >= 0 && occ.length < 200) {
    occ.push(i);
    i = freshText.indexOf(recorded, i + 1);
  }
  if (!occ.length) return { ok: false, why: 'missing' };
  const bm = F.buildByteOffsets(freshText);
  const hit = (at) => ({ ok: true, s: bm[at], e: bm[at + recorded.length] });
  if (occ.length === 1) return hit(occ[0]);

  const sec = page.sections && field.sec > 0 ? page.sections[field.sec] : null;
  if (!sec || !sec.n) return { ok: false, why: 'ambiguous' };
  const keep = occ.filter((at) => {
    const h = freshText.lastIndexOf(sec.n, at);
    if (h < 0) return false;
    for (let k = field.sec + 1; k < page.sections.length; k += 1) {
      const nn = page.sections[k] && page.sections[k].n;
      if (!nn) continue;
      const j = freshText.indexOf(nn, h);
      if (j >= 0 && j < at) return false;
    }
    return true;
  });
  if (keep.length === 1) return hit(keep[0]);
  return { ok: false, why: keep.length ? 'ambiguous' : 'missing' };
}

/* ---------- publish ---------- */

async function doPublish() {
  const changes = changedList();
  const uploads = state.imageUploads || {};
  if (!changes.length && !Object.keys(uploads).length) return;
  if (!Vault.isUnlocked()) { toast('النشر محتاج توكن', 'err'); return; }
  if (state.busy) return;
  const ok = confirm('هنشر ' + changes.length + ' تعديل'
    + (Object.keys(uploads).length ? ' و' + Object.keys(uploads).length + ' صورة' : '')
    + ' في كوميت واحد على main.\n\n' + commitMessage(state.page, changes, uploads));
  if (!ok) return;

  state.busy = true;
  updateCounts();
  setPubStatus('بنراجع الملفات وبنجهز الكوميت…', 'info');
  try {
    const res = await publishChanges(state.page, changes, uploads);
    const writtenChanges = changes.filter((c) => res.written.has(c.key));
    Store.history.add({
      id: 'p' + Date.now(),
      ts: Date.now(),
      commit: res.commit,
      pageId: state.page.id,
      pagePath: state.page.path,
      pageUrl: state.page.url,
      message: res.message,
      edits: writtenChanges.map((c) => ({
        key: c.key, sh: c.field.sh, sec: c.field.sec,
        before: c.field.segs.map((_, i) => segOriginal(c.field, i)),
        after: c.field.segs.map((_, i) => (c.segs.find((s) => s.i === i) || { text: segOriginal(c.field, i) }).text),
      })),
    });
    const pageId = state.page.id;
    // a refused field keeps its draft; everything that was written is cleared
    const keep = {};
    for (const r of res.refused) {
      if (!r.key.startsWith('img:') && state.draft.fields[r.key]) keep[r.key] = state.draft.fields[r.key];
    }
    const refusedImages = new Set(res.refused.filter((r) => r.key.startsWith('img:')).map((r) => r.key.slice(4)));
    state.imageUploads = Object.fromEntries(Object.entries(state.imageUploads || {}).filter(([path]) => refusedImages.has(path)));
    state.draft = { baseSha: state.page.sha, fields: keep };
    persistDraft();
    state.lastPublish = res;
    // the page is re-rendered from the new file first, then the result is shown
    await reloadAfterPublish(pageId, keep);
    if (res.refused.length) {
      setPubStatus('اتنشر ' + writtenChanges.length + ' تعديل، و' + res.refused.length + ' حقل محتاج مراجعة (فضل في المسودة):', 'warn', refusedBox(res.refused));
      toast('اتنشر جزء، وحقل محتاج مراجعة', 'err');
    } else {
      setPubStatus('اتنشر. الكوميت: ' + res.commit.slice(0, 7), 'ok', liveLinks(res));
      toast('اتنشر بنجاح');
    }
  } catch (e) {
    if (e instanceof PublishConflict) {
      setPubStatus('مرفوض: مفيش أي حاجة اتكتبت.', 'err', conflictDetail(e));
      toast('النشر اترفض — مفيش أي حاجة اتكتبت', 'err');
    } else {
      const msg = e instanceof GH.GhError ? tokenErrorText(e) : (e && e.message) || 'خطأ';
      setPubStatus('النشر فشل: ' + msg, 'err');
      toast('النشر فشل', 'err');
    }
  } finally {
    state.busy = false;
    updateCounts();
  }
}

function liveLinks(res) {
  return el('div', { style: 'margin-top:6px' },
    el('a', { href: 'https://github.com/' + REPO.owner + '/' + REPO.repo + '/commit/' + res.commit, target: '_blank', rel: 'noopener' }, 'شوف الكوميت'),
    ' · ',
    el('a', { href: ORIGIN + state.page.url, target: '_blank', rel: 'noopener' }, 'افتح الصفحة الحية'),
    el('div', { class: 'small', style: 'margin-top:6px', text: 'جيت هاب بيبني الموقع في حدود ٣٠ ثانية. لو الصفحة لسه زي ما هي، استنى شوية واعمل تحديث.' }),
    el('button', { class: 'btn sm', type: 'button', style: 'margin-top:6px', onclick: (e) => checkBuild(res.commit, e.target) }, 'اتأكد إن النشر خلص'),
  );
}

async function checkBuild(commit, btn) {
  btn.disabled = true;
  btn.textContent = 'بنسأل جيت هاب…';
  try {
    const b = await GH.latestPagesBuild(REPO);
    if (b.commit === commit) btn.textContent = 'الموقع اتبنى على الكوميت ده ✓';
    else if (b.status === 'building') btn.textContent = 'لسه بيبني…';
    else btn.textContent = 'آخر بناء للكوميت ' + String(b.commit || '').slice(0, 7);
  } catch (e) {
    btn.textContent = 'مش قادر أسأل عن حالة البناء (التوكن مش عنده صلاحية Pages)';
  }
}

/** The refused fields, named, with the reason and the text they used to have. */
function refusedBox(refused) {
  const box = el('div', { style: 'margin-top:8px' });
  for (const r of refused) {
    const why = r.why === 'ambiguous'
      ? 'النص بقى متكرر في القسم، مش آمن أختار واحد'
      : r.why === 'image-moved' ? 'الصورة اتغيرت في المستودع' : 'النص مش موجود في الملف دلوقتي';
    box.append(el('div', { class: 'small', style: 'margin-top:4px' },
      el('b', { text: shapeInfo(r.field.sh).n + ' — ' + trim(r.field.x || '', 40) }),
      el('div', { class: 'dl-b', text: why + ' · ' + trim(r.recorded || '', 80) })));
  }
  box.append(el('div', { class: 'small', style: 'margin-top:6px', text: 'الحقول دي لسه في المسودة. اضغط «حدّث من المستودع» وعدّلها من جديد.' }));
  return box;
}

function conflictDetail(e) {
  const box = el('div', { style: 'margin-top:8px' });
  box.append(el('div', {
    class: 'small',
    text: e.fileMoved
      ? 'الملف اتغيّر في المستودع بعد ما فتحته، ومقدرتش ألاقي الحقول دي فيه بشكل مؤكد:'
      : 'الحقول دي اتغيّرت في المستودع بعد ما فتحتها:',
  }));
  for (const d of e.detail) {
    const why = d.why === 'ambiguous'
      ? 'النص ده بقى موجود في أكتر من مكان في القسم، فمش آمن أختار واحد.'
      : d.why === 'image-moved'
        ? 'الصورة اتغيرت في المستودع.'
        : 'النص ده مش موجود في الملف دلوقتي.';
    box.append(el('div', { class: 'small', style: 'margin-top:6px' },
      el('b', { text: d.label }),
      el('div', { class: 'dl-b', text: why }),
      el('div', { class: 'dl-b', text: 'النص القديم: ' + trim(d.current || '(فاضي)', 160) }),
      el('div', { class: 'dl-b', text: 'إنت كنت كاتب: ' + trim(d.wanted || '', 160) })));
  }
  box.append(el('button', {
    class: 'btn sm', type: 'button', style: 'margin-top:8px',
    onclick: () => openPage(state.page.id),
  }, 'حمّل الصفحة من المستودع تاني (المسودة هتفضل)'));
  return box;
}

/** One commit for every changed file, through the Git Data API.
    A field whose stored span no longer matches is re-located by its exact text
    in the freshly read file; if that text is not unique there, that field alone
    is refused and the rest of the page still publishes. */
async function publishChanges(page, changes, uploads) {
  const ref = await GH.getRef(REPO, REPO.branch);
  const head = await GH.getCommit(REPO, ref.sha);
  const entries = [];
  const refused = [];
  const written = new Set();
  let fileMoved = false;

  if (changes.length) {
    const file = await ghGet(page.path, ref.sha);
    fileMoved = file.sha !== page.sha;
    const freshText = F.dec(file.bytes);
    const edits = [];
    for (const c of changes) {
      for (const s of c.segs) {
        const span = c.field.segs[s.i];
        let target = null;
        const inRange = span.e <= file.bytes.length;
        if (inRange && (await F.sha256Hex(file.bytes.subarray(span.s, span.e))) === span.h) {
          target = { s: span.s, e: span.e };
        } else {
          const recorded = segOriginal(c.field, s.i);
          const r = relocSegment(freshText, page, c.field, recorded);
          if (r.ok) target = { s: r.s, e: r.e };
          else refused.push({ key: c.key, field: c.field, why: r.why, recorded, wanted: s.text });
        }
        if (target) {
          edits.push({ s: target.s, e: target.e, data: F.enc(s.text) });
          written.add(c.key);
        }
      }
    }
    if (edits.length) {
      const newBytes = F.spliceBytes(file.bytes, edits);
      const sha = await GH.createBlob(REPO, newBytes);
      entries.push({ path: page.path, mode: '100644', type: 'blob', sha });
    }
  }

  for (const [path, up] of Object.entries(uploads || {})) {
    const cur = await ghGet(path, ref.sha);
    const known = (page.assets || {})[path];
    if (!known || known.sha !== cur.sha) {
      refused.push({ key: 'img:' + path, field: { sh: 'img.file', x: path, sec: -1 }, why: 'image-moved', recorded: '', wanted: up.name });
      continue;
    }
    const sha = await GH.createBlob(REPO, up.bytes);
    entries.push({ path, mode: '100644', type: 'blob', sha });
    written.add('img:' + path);
  }

  if (!entries.length) {
    throw new PublishConflict(refused.map((r) => ({
      label: shapeInfo(r.field.sh).n + ' — ' + trim(r.field.x || '', 40),
      current: r.recorded || 'الحقل مش موجود في الملف الحالي',
      wanted: r.wanted,
      why: r.why,
    })), fileMoved);
  }

  const tree = await GH.createTree(REPO, head.tree, entries);
  const message = commitMessage(page, changes.filter((c) => written.has(c.key)), uploads);
  const commit = await GH.createCommit(REPO, message, tree, [head.sha]);
  await GH.updateRef(REPO, REPO.branch, commit);
  return { commit, message, entries, refused, written, fileMoved };
}

function commitMessage(page, changes, uploads) {
  const labels = [];
  for (const c of changes) {
    const n = shapeInfo(c.field.sh).n;
    if (!labels.includes(n)) labels.push(n);
  }
  if (Object.keys(uploads || {}).length) labels.push('صورة');
  const fields = labels.slice(0, 4).join('، ') + (labels.length > 4 ? ' وأكثر' : '');
  return 'Dashboard: ' + page.url + ' - ' + (fields || 'تحديث');
}

async function reloadAfterPublish(pageId, keep) {
  const r = await relocate(pageId);
  if (state.page && state.page.id === pageId) {
    state.page = r.page;
    state.fileBytes = r.bytes;
    state.fileText = r.text;
    state.draft = { baseSha: r.page.sha, fields: keep || {} };
    persistDraft();
    renderPageView();
    paintSidebar();
  }
}

async function revertEntry(entry, onlyKey) {
  if (!Vault.isUnlocked()) { toast('الرجوع محتاج توكن', 'err'); return; }
  const items = entry.edits.filter((e) => !onlyKey || e.key === onlyKey);
  const status = $('#hist-status');
  const say = (msg, kind) => { if (status) status.replaceChildren(el('div', { class: 'status ' + kind, text: msg })); else toast(msg, kind === 'err' ? 'err' : undefined); };
  say('بنراجع الملف قبل الرجوع…', 'info');
  try {
    const ref = await GH.getRef(REPO, REPO.branch);
    const head = await GH.getCommit(REPO, ref.sha);
    const file = await ghGet(entry.pagePath, ref.sha);
    const fields = await fieldsFromBytes(file.bytes);
    const edits = [];
    const blocked = [];
    for (const it of items) {
      const f = fields.find((x) => x.k === it.key);
      if (!f || f.segs.length !== it.after.length) { blocked.push(it.key + ': الحقل مش موجود في الملف الحالي'); continue; }
      for (let i = 0; i < f.segs.length; i += 1) {
        const cur = F.dec(file.bytes.subarray(f.segs[i].s, f.segs[i].e));
        if (cur !== it.after[i]) { blocked.push(it.key + ': النص الحالي اتغيّر — «' + trim(cur, 60) + '»'); continue; }
        if (it.before[i] !== it.after[i]) edits.push({ s: f.segs[i].s, e: f.segs[i].e, data: F.enc(it.before[i]) });
      }
    }
    if (blocked.length) {
      say('الرجوع اترفض، ومفيش أي حاجة اتكتبت. ' + blocked.join(' · '), 'err');
      return;
    }
    if (!edits.length) { say('مفيش حاجة ترجعها في الحقل ده.', 'warn'); return; }
    const newBytes = F.spliceBytes(file.bytes, edits);
    const blob = await GH.createBlob(REPO, newBytes);
    const tree = await GH.createTree(REPO, head.tree, [{ path: entry.pagePath, mode: '100644', type: 'blob', sha: blob }]);
    const msg = 'Dashboard: ' + entry.pageUrl + ' - رجوع عن ' + entry.commit.slice(0, 7);
    const commit = await GH.createCommit(REPO, msg, tree, [head.sha]);
    await GH.updateRef(REPO, REPO.branch, commit);
    say('اتعمل كوميت الرجوع: ' + commit.slice(0, 7) + ' — الصفحة هترجع زي ما كانت خلال ٣٠ ثانية.', 'ok');
    await relocate(entry.pageId);
  } catch (e) {
    const msg = e instanceof GH.GhError ? tokenErrorText(e) : (e && e.message) || 'خطأ';
    say('الرجوع فشل: ' + msg, 'err');
  }
}

async function fieldsFromBytes(bytes) {
  const text = F.dec(bytes);
  const { fields } = F.extractFields(text, { introName: 'أعلى الصفحة' });
  const bm = F.buildByteOffsets(text);
  const out = [];
  for (const f of fields) out.push(await F.serializeField(text, bytes, bm, f, F.sha256Hex));
  return out;
}


/* ---------- the plain labels a page owner sees ---------- */

const LABEL = {
  h1: 'العنوان الرئيسي',
  h2: 'عنوان فرعي',
  h3: 'عنوان صغير',
  p: 'النص',
  lede: 'المقدمة',
  li: 'نقط',
  'faq.q': 'سؤال',
  'faq.a': 'الجواب',
  td: 'خلية في الجدول',
  th: 'عنوان عمود',
  dt: 'بند',
  dd: 'التفاصيل',
  'cta.label': 'الزر',
  'cta.href': 'الرابط',
  'img.alt': 'وصف الصورة',
  'price.amount': 'السعر',
  'price.currency': 'العملة',
  quote: 'اقتباس',
  caption: 'تعليق',
};

const GROUPS_SIMPLE = [
  { n: 'الرئيسية', ids: ['home'] },
  { n: 'دراسات الحالة', ids: ['case'] },
  { n: 'المقالات', ids: ['article'] },
  { n: 'الخدمات', ids: ['service'] },
  { n: 'صفحات تانية', ids: ['landing', 'aronly', 'other'] },
];

/* ---------- open a page ---------- */

async function openPage(id) {
  state.pageId = id;
  state.view = 'page';
  document.body.classList.add('page-open');
  view().replaceChildren(el('div', { class: 'muted pad', text: 'بنفتح الصفحة…' }));
  paintBar();
  try {
    let page = await loadPageManifest(id);
    let file = await ghGet(page.path);
    let moved = false;
    if (file.sha !== page.sha) {
      const r = await relocate(id);
      page = r.page;
      file = { bytes: r.bytes, sha: r.page.sha };
      moved = true;
    }
    state.page = page;
    state.fileBytes = file.bytes;
    state.fileText = F.dec(file.bytes);
    const saved = Store.drafts.get(id);
    state.draft = saved ? { baseSha: saved.baseSha || page.sha, fields: saved.fields || {} } : emptyDraft(page);
    let dropped = 0;
    for (const key of Object.keys(state.draft.fields)) {
      if (!page.fields.some((f) => f.k === key)) { delete state.draft.fields[key]; dropped += 1; }
    }
    state.imageUploads = {};
    persistDraft();
    renderPageView();
    paintSidebar();
    if (moved) toast('الصفحة اتغيرت عندنا، حدّثت بياناتها');
    if (dropped) toast(dropped + ' تعديل قديم مالوش مكان في الصفحة، اتشال');
  } catch (e) {
    view().replaceChildren(el('div', { class: 'pad' },
      el('div', { class: 'note err', text: 'مش قادر أفتح الصفحة: ' + (e instanceof GH.GhError ? tokenErrorText(e) : e.message) }),
      el('button', { class: 'btn', type: 'button', onclick: () => showList() }, 'رجوع للصفحات')));
  }
}

function assetPath(src) {
  return (src || '').split('?')[0].split('#')[0].replace(/^\//, '');
}

async function pickImage(field, ev) {
  const file = ev.target.files && ev.target.files[0];
  if (!file) return;
  if (file.size > 8 * 1024 * 1024) { toast('الصورة كبيرة، خليها أقل من 8 ميجا', 'err'); return; }
  const bytes = new Uint8Array(await file.arrayBuffer());
  const path = assetPath(field.src);
  state.imageUploads = state.imageUploads || {};
  state.imageUploads[path] = { bytes, name: file.name, type: file.type };
  toast('الصورة اتحددت، هتترفع مع النشر');
  updateCounts();
}

/** The draft applied to the raw bytes, for the preview only. */
function editedText() {
  const changes = changedList();
  if (!changes.length) return state.fileText;
  const edits = [];
  for (const c of changes) {
    for (const s of c.segs) {
      const span = c.field.segs[s.i];
      edits.push({ s: span.s, e: span.e, data: F.enc(s.text) });
    }
  }
  return F.dec(F.spliceBytes(state.fileBytes, edits));
}

function previewDoc(html) {
  return html
    .replace(/<script\b[^>]*>[\s\S]*?<\/script\s*>/gi, '')
    .replace(/<script\b[^>]*\/?>/gi, '')
    .replace(/\s(href|src|content)=(["'])\/(?!\/)/gi, (m, a, q) => ' ' + a + '=' + q + ORIGIN + '/');
}

/* ---------- the page, as a document ---------- */

const nativeFieldSizing = CSS.supports('field-sizing', 'content');

function autoGrow(ta) {
  if (nativeFieldSizing) return;
  ta.style.height = 'auto';
  ta.style.height = Math.max(38, ta.scrollHeight + 2) + 'px';
}

function rowsFor(field) {
  const len = (field.x || '').length;
  return len > 400 ? 8 : len > 220 ? 5 : len > 90 ? 3 : 1;
}

/** One editable value. A value with inline markup keeps its read-only parts as
    dimmed text inside the same box, so it still reads like one sentence. */
function box(field, cls) {
  const wrap = el('div', { class: 'box' + (cls ? ' ' + cls : '') });
  const single = field.parts.length === 1 && field.parts[0].t != null;
  if (single) {
    const ta = el('textarea', { class: 't', rows: rowsFor(field), dataset: { key: field.k } });
    ta.value = segText(state.page, field, 0);
    ta.addEventListener('input', () => {
      setSeg(field, 0, ta.value);
      autoGrow(ta);
      markChanged(field.k);
      onEdit();
    });
    wrap.append(ta);
    requestAnimationFrame(() => autoGrow(ta));
    return wrap;
  }
  wrap.classList.add('multi');
  for (const p of field.parts) {
    if (p.t != null) {
      const ta = el('textarea', { class: 't inline', rows: 1, dataset: { key: field.k } });
      ta.value = segText(state.page, field, p.t);
      ta.addEventListener('input', () => {
        setSeg(field, p.t, ta.value);
        autoGrow(ta);
        markChanged(field.k);
        onEdit();
      });
      wrap.append(ta);
      requestAnimationFrame(() => autoGrow(ta));
    } else if (p.c) {
      wrap.append(el('span', { class: 'dim', text: p.x || '' }));
    } else if (p.w != null) {
      wrap.append(el('span', { class: 'dim', text: ' ' }));
    }
  }
  return wrap;
}

function markChanged(key) {
  document.querySelectorAll('[data-key="' + CSS.escape(key) + '"]').forEach((n) => {
    const holder = n.closest('.fld') || n.closest('.box');
    if (holder) holder.classList.toggle('changed', !!state.draft.fields[key]);
  });
}

function onEdit() {
  updateCounts();
  if (state.advOpen) scheduleSide();
}

function lab(text) {
  return el('div', { class: 'k', text });
}

function fld(field, label) {
  const node = el('div', { class: 'fld' });
  if (label) node.append(lab(label));
  node.append(box(field));
  if (field.sh === 'img.alt' && field.src) {
    const asset = (state.page.assets || {})[assetPath(field.src)];
    if (asset) {
      node.append(el('div', { class: 'imgrow' },
        el('img', { src: ORIGIN + '/' + assetPath(field.src), alt: '', loading: 'lazy' }),
        el('label', { class: 'btn sm', for: 'img-' + field.k }, 'استبدل الصورة'),
        el('input', { type: 'file', accept: 'image/*', id: 'img-' + field.k, hidden: true, onchange: (e) => pickImage(field, e) })));
    }
  }
  return node;
}

function ctaRow(labelField, hrefField) {
  const node = el('div', { class: 'fld' }, lab(LABEL['cta.label']));
  node.append(box(labelField, 'btnbox'));
  node.append(el('div', { class: 'k small-k', text: 'لينك الزر' }));
  node.append(box(hrefField, 'linkbox'));
  return node;
}

/** A group of copies of one value (title or description), written together. */
function groupBlock(shapes, label, note) {
  const fields = shapes.map((sh) => state.page.fields.find((f) => f.sh === sh)).filter(Boolean);
  if (!fields.length) return null;
  const primary = fields[0];
  const copies = fields.slice(1);
  const node = el('div', { class: 'fld' }, lab(label));
  const wrap = el('div', { class: 'box' });
  const ta = el('textarea', { class: 't', rows: rowsFor(primary), dataset: { key: primary.k } });
  ta.value = segText(state.page, primary, 0);
  ta.addEventListener('input', () => {
    const before = segOriginal(primary, 0);
    setSeg(primary, 0, ta.value);
    for (const f of copies) {
      if (segOriginal(f, 0) === before) setSeg(f, 0, ta.value);
    }
    autoGrow(ta);
    markChanged(primary.k);
    onEdit();
  });
  wrap.append(ta);
  node.append(wrap);
  const differing = copies.filter((f) => segOriginal(f, 0) !== segOriginal(primary, 0));
  if (differing.length) {
    node.append(el('div', { class: 'hint', text: note || 'فيه نسخة تانية من النص ده مختلفة شوية، مش هتتغير مع التعديل ده.' }));
  }
  requestAnimationFrame(() => autoGrow(ta));
  return node;
}

function headBlock() {
  const node = el('div', { class: 'head-block' });
  const t = groupBlock(TITLE_GROUP, 'عنوان الصفحة');
  if (t) node.append(t);
  const d = groupBlock(DESC_GROUP, 'الوصف في جوجل');
  if (d) node.append(d);
  const alt = groupBlock(IMGALT_GROUP, 'صورة المشاركة');
  if (alt) node.append(alt);
  return node;
}

function sectionBlock(secIdx, fields) {
  const block = el('div', { class: 'sec' });
  const list = fields.slice();
  const h2 = list.find((f) => f.sh === 'h2');
  if (h2) {
    list.splice(list.indexOf(h2), 1);
    block.append(el('div', { class: 'fld heading' }, box(h2, 'h2box')));
  }
  let lastLabel = null;
  for (let i = 0; i < list.length; i += 1) {
    const f = list[i];
    if (f.sh === 'cta.label' && list[i + 1] && list[i + 1].sh === 'cta.href') {
      block.append(ctaRow(f, list[i + 1]));
      i += 1;
      lastLabel = null;
      continue;
    }
    if (f.sh === 'h3') {
      block.append(el('div', { class: 'fld heading' }, box(f, 'h3box')));
      lastLabel = null;
      continue;
    }
    const label = LABEL[f.sh] || null;
    const show = label && label !== lastLabel ? label : null;
    lastLabel = label;
    block.append(fld(f, show));
  }
  return block;
}

function renderPageView() {
  const page = state.page;
  const doc = el('div', { class: 'doc' });
  doc.append(headBlock());
  const bySec = new Map();
  for (const f of page.fields) {
    if (f.sec < 0) continue;
    if (!bySec.has(f.sec)) bySec.set(f.sec, []);
    bySec.get(f.sec).push(f);
  }
  for (const [idx, fields] of [...bySec.entries()].sort((a, b) => a[0] - b[0])) {
    doc.append(sectionBlock(idx, fields));
  }
  doc.append(publishArea());
  view().replaceChildren(doc);
  paintBar();
  updateCounts();
}

function publishArea() {
  const node = el('div', { class: 'publish' });
  node.append(el('div', { id: 'pub-status' }));
  node.append(el('div', { class: 'pubrow' },
    el('div', { class: 'pubstate' },
      el('div', { id: 'pub-count', text: 'مفيش تعديلات' }),
      el('div', { class: 'muted small', id: 'pub-last', text: '' })),
    el('button', { class: 'btn primary big', type: 'button', id: 'pub-btn', onclick: doPublish }, 'انشر')));
  return node;
}

function setPubStatus(msg, kind, extra) {
  const box2 = $('#pub-status');
  if (!box2) return;
  box2.replaceChildren(el('div', { class: 'status ' + kind }, msg, extra || ''));
}

function updateCounts() {
  const n = changedList().length;
  const imgs = Object.keys(state.imageUploads || {}).length;
  const count = $('#pub-count');
  if (count) {
    count.textContent = (!n && !imgs) ? 'مفيش تعديلات لسه ما اتنشرتش'
      : (n ? n + ' تعديل' : '') + (n && imgs ? ' و' : '') + (imgs ? imgs + ' صورة' : '') + ' لسه ما اتنشرتش';
    count.classList.toggle('dirty', !!(n || imgs));
  }
  const btn = $('#pub-btn');
  if (btn) {
    btn.disabled = (!n && !imgs) || !Vault.isUnlocked() || state.busy;
    btn.textContent = state.busy ? 'بننشر…' : 'انشر';
  }
  const last = $('#pub-last');
  if (last) {
    const hist = Store.history.all().find((h) => h.pageId === (state.page && state.page.id));
    last.textContent = hist ? 'آخر نشر: ' + arDate(hist.ts) : 'الصفحة دي ما اتنشرتش من هنا لسه';
  }
  if (!Vault.isUnlocked()) {
    const note = $('#pub-count');
    if (note && !n) note.textContent = 'عشان تنشر محتاج تحط التوكن الأول من «متقدم»';
  }
}

/* ---------- the shell ---------- */

function pagesOf(group) {
  const idx = state.index;
  if (!idx) return [];
  const q = state.search.trim().toLowerCase();
  return idx.pages.filter((p) => group.ids.includes(p.g)
    && (!q || (p.n + ' ' + p.u + ' ' + p.p).toLowerCase().includes(q)));
}

function navItem(p, compact) {
  const drafts = Store.drafts.all();
  const dirty = drafts[p.id] && drafts[p.id].fields && Object.keys(drafts[p.id].fields).length;
  return el('button', {
    class: 'navitem' + (state.pageId === p.id ? ' on' : ''),
    type: 'button',
    title: p.u,
    onclick: () => openPage(p.id),
  },
  el('span', { class: 'navname', dir: 'auto', text: p.n || p.p }),
  dirty ? el('span', { class: 'dotdraft', title: 'فيه تعديل لسه ما اتنشرش' }) : null);
}

function paintSidebar() {
  const side = $('#side');
  if (!side || !state.index) return;
  const nav = $('#nav');
  nav.replaceChildren();
  let shown = 0;
  for (const g of GROUPS_SIMPLE) {
    const items = pagesOf(g);
    if (!items.length) continue;
    shown += items.length;
    nav.append(el('div', { class: 'navgroup' }, g.n));
    for (const p of items) nav.append(navItem(p));
  }
  if (!shown) nav.append(el('div', { class: 'muted small pad', text: 'مفيش صفحة بالاسم ده.' }));
  const foot = $('#side-foot');
  if (foot) {
    foot.replaceChildren(
      el('div', { class: 'small muted', text: Vault.isUnlocked() ? 'التوكن مفتوح في الجلسة دي بس' : 'اللوحة مقفولة' }),
      el('button', { class: 'btn sm wide', type: 'button', onclick: () => openAdvanced() }, 'متقدم'),
    );
  }
}

function paintBar() {
  const bar = $('#bar');
  if (!bar) return;
  const page = state.page;
  bar.replaceChildren();
  if (page) bar.append(el('button', { class: 'btn sm only-phone', type: 'button', id: 'back', onclick: showList }, '→ الصفحات'));
  bar.append(el('div', { class: 'bartitle', dir: 'auto', text: page ? (page.h1 || page.title || page.url) : 'موقعي' }));
  if (page) {
    bar.append(el('a', { class: 'btn sm only-wide', href: ORIGIN + page.url, target: '_blank', rel: 'noopener' }, 'افتح الصفحة'));
  }
  bar.append(el('button', { class: 'btn sm', type: 'button', onclick: () => (state.advOpen ? closeAdvanced() : openAdvanced()) }, state.advOpen ? 'اقفل متقدم' : 'متقدم'));
  bar.append(el('button', { class: 'btn sm', type: 'button', onclick: lockNow }, 'اقفل'));
}

function showList() {
  state.view = 'list';
  state.pageId = null;
  document.body.classList.remove('page-open');
  renderList();
  paintSidebar();
  paintBar();
  closeAdvanced();
}

function renderList() {
  const wrap = el('div', {});
  const listBox = el('div', { class: 'list-main' });
  const nav = el('nav', { class: 'navlist' });
  let shown = 0;
  for (const g of GROUPS_SIMPLE) {
    const items = pagesOf(g);
    if (!items.length) continue;
    shown += items.length;
    nav.append(el('div', { class: 'navgroup', text: g.n }));
    for (const p of items) nav.append(navItem(p));
  }
  listBox.append(nav);
  if (!shown) listBox.append(el('div', { class: 'muted pad', text: 'مفيش صفحة بالاسم ده.' }));
  wrap.append(el('div', { class: 'welcome' },
    el('h1', { text: 'أهلاً' }),
    el('p', { text: 'اختار صفحة من القايمة على الشمال، أو دوّر عليها. تعديلاتك بتتحفظ هنا في المتصفح لحد ما تنشر.' })));
  listBox.append(el('div', { class: 'pad muted small', text: 'اختار صفحة تبدأ تعدل فيها. تعديلاتك بتتحفظ هنا في المتصفح لحد ما تنشر.' }));
  wrap.append(listBox);
  if (state.view !== 'page') view().replaceChildren(wrap);
}

/* ---------- متقدم ---------- */

const ADV_TABS = [
  ['preview', 'المعاينة'],
  ['diff', 'الفرق بالبايت'],
  ['fields', 'كل الحقول'],
  ['history', 'آخر النشرات'],
  ['token', 'التوكن'],
  ['notes', 'ملاحظات'],
];

function openAdvanced(tab) {
  state.advOpen = true;
  state.advTab = tab || state.advTab || 'preview';
  const adv = $('#adv');
  adv.hidden = false;
  document.body.classList.add('adv-open');
  renderAdvanced();
  paintBar();
}

function closeAdvanced() {
  state.advOpen = false;
  const adv = $('#adv');
  if (adv) adv.hidden = true;
  document.body.classList.remove('adv-open');
  paintBar();
}

function renderAdvanced() {
  const adv = $('#adv');
  if (!adv || !state.advOpen) return;
  const tabs = el('div', { class: 'advtabs' });
  for (const [id, n] of ADV_TABS) {
    tabs.append(el('button', {
      class: 'btn sm' + (state.advTab === id ? ' primary' : ''), type: 'button',
      onclick: () => { state.advTab = id; renderAdvanced(); },
    }, n));
  }
  const body = el('div', { class: 'advbody' });
  const tab = state.advTab;
  if (!state.page && tab !== 'token' && tab !== 'history' && tab !== 'notes') {
    body.append(el('div', { class: 'muted pad', text: 'افتح صفحة الأول.' }));
  } else if (tab === 'preview') {
    body.append(previewTab());
  } else if (tab === 'diff') {
    body.append(diffTab());
  } else if (tab === 'fields') {
    body.append(fieldsTab());
  } else if (tab === 'history') {
    body.append(historyTab());
  } else if (tab === 'token') {
    body.append(tokenTab());
  } else {
    body.append(notesTab());
  }
  adv.replaceChildren(el('div', { class: 'advpanel' },
    el('div', { class: 'advhead' },
      el('b', { text: 'متقدم' }),
      el('span', { class: 'muted small', text: 'كل الأدوات التقنية هنا، مش في الشاشة الأساسية' }),
      el('button', { class: 'btn sm', type: 'button', style: 'margin-inline-start:auto', onclick: closeAdvanced }, 'اقفل')),
    tabs,
    body));
  if (tab === 'preview') renderPreview();
}

function previewTab() {
  const page = state.page;
  const tabs = el('div', { class: 'preview-tabs' },
    el('button', {
      class: 'btn sm' + (state.previewMode === 'page' ? ' primary' : ''), type: 'button',
      onclick: () => { state.previewMode = 'page'; renderAdvanced(); },
    }, page.lang === 'ar' ? 'العربية' : 'English'));
  if (page.pair) {
    tabs.append(el('button', {
      class: 'btn sm' + (state.previewMode === 'pair' ? ' primary' : ''), type: 'button',
      onclick: async () => { state.previewMode = 'pair'; await loadPair(); renderAdvanced(); },
    }, page.pair.startsWith('ar/') ? 'النسخة العربية' : 'النسخة الإنجليزية'));
  }
  return el('div', {},
    tabs,
    el('iframe', { class: 'preview-frame', id: 'preview', title: 'معاينة', sandbox: 'allow-same-origin', referrerpolicy: 'no-referrer' }),
    el('div', { class: 'muted small', style: 'margin-top:6px', text: 'المعاينة بالـ CSS الحقيقي وبدون جافاسكريبت، ومسارات الصور بتتحول لأصل الموقع.' }));
}

async function loadPair() {
  if (state.pairBytes || !state.page.pair) return;
  try {
    const f = await ghGet(state.page.pair);
    state.pairBytes = f.bytes;
  } catch (e) {
    toast('مش قادر أحمّل النسخة التانية', 'err');
  }
}

function renderPreview() {
  const frame = $('#preview');
  if (!frame || !state.page) return;
  if (state.previewMode === 'pair' && state.pairBytes) {
    frame.srcdoc = previewDoc(F.dec(state.pairBytes));
    return;
  }
  frame.srcdoc = previewDoc(editedText());
}

let sideTimer = null;
function scheduleSide() {
  clearTimeout(sideTimer);
  sideTimer = setTimeout(() => {
    if (!state.advOpen) return;
    if (state.advTab === 'preview') renderPreview();
    if (state.advTab === 'diff') renderAdvanced();
  }, 400);
}

function diffTab() {
  const changes = changedList();
  const uploads = Object.entries(state.imageUploads || {});
  const wrap = el('div', {});
  if (!changes.length && !uploads.length) {
    wrap.append(el('div', { class: 'muted', text: 'لسه ما عدلتش حاجة. أي تعديل هيظهر هنا بالبايتات اللي هتتغير.' }));
    return wrap;
  }
  const list = el('ul', { class: 'diff-list' });
  for (const c of changes) {
    const li = el('li', {}, el('div', { class: 'dl-h', text: (LABEL[c.field.sh] || c.field.sh) + ' — ' + trim(c.field.x, 50) }));
    for (const s of c.segs) {
      const span = c.field.segs[s.i];
      li.append(el('div', { class: 'dl-b', text: 'بايت ' + span.s + '–' + span.e + ' · ' + F.enc(s.orig).length + ' → ' + F.enc(s.text).length + ' بايت' }));
      li.append(el('span', { class: 'txt' },
        el('span', { class: 'old', text: s.orig }), ' ← ', el('span', { class: 'new', text: s.text })));
    }
    list.append(li);
  }
  for (const [path, up] of uploads) {
    list.append(el('li', {}, el('div', { class: 'dl-h', text: 'صورة: ' + path }), el('div', { class: 'dl-b', text: fmtBytes(up.bytes.length) })));
  }
  wrap.append(list);
  return wrap;
}

function fieldsTab() {
  const wrap = el('div', {});
  const tbl = el('table', { class: 'tbl' },
    el('thead', {}, el('tr', {},
      el('th', { text: 'النوع' }), el('th', { text: 'القسم' }), el('th', { text: 'النص' }), el('th', { text: 'الموضع' }))));
  const tb = el('tbody');
  for (const f of state.page.fields) {
    const sec = state.page.sections[f.sec];
    const span = f.segs[0] || { s: 0, e: 0 };
    tb.append(el('tr', {},
      el('td', { text: LABEL[f.sh] || shapeInfo(f.sh).n }),
      el('td', { class: 'small muted', text: sec ? sec.n : 'أعلى الصفحة' }),
      el('td', { class: 'small', dir: 'auto', text: trim(f.x, 70) }),
      el('td', { class: 'small muted', text: f.k + ' · ' + span.s + '–' + span.e })));
  }
  tbl.append(tb);
  wrap.append(tbl);
  wrap.append(el('div', { class: 'muted small', style: 'margin-top:8px', text: 'الحقول بتيجي من admin/manifest، اللي بيتولّد من admin/tools/generate-manifest.mjs وبيتحدّث لوحده على كل push.' }));
  return wrap;
}

function historyTab() {
  const wrap = el('div', {});
  wrap.append(el('div', { id: 'hist-status' }));
  const entries = Store.history.all();
  if (!entries.length) {
    wrap.append(el('div', { class: 'muted', text: 'لسه ما نشرتش حاجة من هنا.' }));
    return wrap;
  }
  const list = el('ul', { class: 'hist' });
  for (const entry of entries) {
    const li = el('li', {});
    li.append(el('div', { class: 'h-top' },
      el('b', { text: entry.pageUrl }),
      el('span', { class: 'h-time', text: arDate(entry.ts) }),
      el('a', { class: 'small', href: 'https://github.com/' + REPO.owner + '/' + REPO.repo + '/commit/' + entry.commit, target: '_blank', rel: 'noopener', text: entry.commit.slice(0, 7) }),
      el('button', { class: 'btn sm', type: 'button', onclick: () => revertEntry(entry) }, 'رجوع عن النشرة دي')));
    li.append(el('div', { class: 'h-fields', text: entry.edits.length + ' تعديل: ' + entry.edits.map((e) => LABEL[e.sh] || e.sh).join('، ') }));
    const det = el('details');
    det.append(el('summary', { text: 'تفاصيل والرجوع لحقل واحد' }));
    for (const e of entry.edits) {
      det.append(el('div', { style: 'padding:6px 0;border-top:1px solid var(--line-2)' },
        el('span', { class: 'old', text: trim(e.after.join(' / '), 80) }), ' ← ',
        el('span', { class: 'new', text: trim(e.before.join(' / '), 80) }),
        el('button', { class: 'btn sm', type: 'button', style: 'margin-inline-start:8px', onclick: () => revertEntry(entry, e.key) }, 'رجوع')));
    }
    li.append(det);
    list.append(li);
  }
  wrap.append(list);
  return wrap;
}

function tokenTab() {
  const m = Vault.meta();
  const wrap = el('div', {});
  wrap.append(
    el('div', { class: 'status ok', text: 'التوكن مشفّر على الجهاز ده، ومفتوح في الجلسة الحالية بس. أي إعادة تحميل بتقفل اللوحة وتطلب اليوزر وكلمة السر تاني.' }),
    el('p', { class: 'small muted', text: 'اليوزر المحفوظ: ' + (m ? m.user : '—') + ' · المفتاح متولّد بـ PBKDF2-SHA256 (' + (m ? Number(m.iters).toLocaleString('en-US') : '—') + ' دورة) والتوكن متشفّر بـ AES-GCM. مش موجود في الصفحة ولا في الرابط ولا في أي سجل.' }),
    el('div', { class: 'field-row' },
      el('button', { class: 'btn', type: 'button', onclick: lockNow }, 'اقفل اللوحة دلوقتي'),
      el('button', { class: 'btn danger', type: 'button', onclick: () => wipeVault() }, 'امسح التوكن من الجهاز')),
    el('div', { id: 'token-status' }),
    el('h3', { text: 'تغيير اليوزر أو كلمة السر' }),
    el('p', { class: 'small muted', text: 'من غير ما تلزق التوكن تاني: التوكن المفتوح في الجلسة بيتشفّر من جديد باليوزر وكلمة السر الجداد.' }),
    changeForm(),
    el('h3', { text: 'لو احتجت توكن جديد' }),
    el('ol', { class: 'setup-list' },
      el('li', { text: 'GitHub ← Settings ← Developer settings ← Personal access tokens ← Fine-grained tokens ← Generate new token.' }),
      el('li', {}, 'Repository access: ', el('code', { text: 'ahmedelmawgod.github.io' }), ' بس.'),
      el('li', {}, 'Permissions ← Contents: ', el('b', { text: 'Read and write' }), '. ولو عايز تشوف حالة النشر: Pages: Read.'),
      el('li', { text: 'Expiration: 90 يوم، وسجّل معاد تجديده.' }),
      el('li', { text: 'بعدها «امسح التوكن من الجهاز» وابدأ من الأول بالتوكن الجديد.' })),
    el('div', { class: 'note', text: 'كلمة السر بتحمي التوكن المحفوظ على الجهاز ده — مش تسجيل دخول لسيرفر. تفاصيل الأمان في admin/README.md.' }),
  );
  return wrap;
}

function changeForm() {
  const user = el('input', { id: 'rk-user', type: 'text', dir: 'ltr', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false', 'aria-label': 'اليوزر الجديد' });
  const pass = el('input', { id: 'rk-pass', type: 'password', dir: 'ltr', autocomplete: 'new-password', 'aria-label': 'كلمة السر الجديدة' });
  const pass2 = el('input', { id: 'rk-pass2', type: 'password', dir: 'ltr', autocomplete: 'new-password', 'aria-label': 'تأكيد كلمة السر الجديدة' });
  const msg = el('div', { class: 'status info', id: 'rk-msg', text: 'اليوزر الحالي بيتكتب من جديد لأن المفتاح متولّد منه هو ومن كلمة السر.' });
  const go = el('button', { class: 'btn primary', type: 'button', onclick: submit }, 'احفظ اليوزر وكلمة السر');
  const setMsg = (text, kind) => { msg.className = 'status ' + kind; msg.textContent = text; };

  async function submit() {
    const u = user.value.trim();
    const p = pass.value;
    if (u.length < 3) return setMsg('اليوزر لازم ٣ حروف على الأقل.', 'warn');
    if (p.length < 8) return setMsg('كلمة السر لازم ٨ حروف على الأقل.', 'warn');
    if (p !== pass2.value) return setMsg('كلمة السر والتأكيد مش زي بعض.', 'warn');
    go.disabled = true;
    go.textContent = 'بنشفّر…';
    try {
      await Vault.rekey(u, p);
      pass.value = '';
      pass2.value = '';
      setMsg('اتغيّر. من المرة الجاية افتح اللوحة باليوزر وكلمة السر الجداد.', 'ok');
      paintSidebar();
    } catch (e) {
      setMsg((e && e.message) || 'مش قادر أحفظ.', 'err');
    } finally {
      go.disabled = false;
      go.textContent = 'احفظ اليوزر وكلمة السر';
    }
  }

  return el('div', {},
    el('div', { class: 'setup-grid' },
      el('label', { class: 'lock-field' }, el('span', { class: 'k', text: 'اليوزر' }), user),
      el('label', { class: 'lock-field' }, el('span', { class: 'k', text: 'كلمة السر الجديدة' }), pass),
      el('label', { class: 'lock-field' }, el('span', { class: 'k', text: 'تأكيدها' }), pass2)),
    el('div', { class: 'field-row' }, go),
    msg);
}

function notesTab() {
  return el('div', {},
    el('h3', { text: 'اللي تقدر تعدله' }),
    el('ul', { class: 'setup-list' },
      el('li', { text: 'عنوان الصفحة في التبويب ونسخه في المشاركة والبيانات المنظمة، في حفظة واحدة.' }),
      el('li', { text: 'الوصف في جوجل ونسخه.' }),
      el('li', { text: 'العنوان الرئيسي، العناوين الفرعية، الفقرات، النقط.' }),
      el('li', { text: 'الأسئلة والأجوبة.' }),
      el('li', { text: 'خلايا جداول دراسات الحالة.' }),
      el('li', { text: 'نص الأزرار ولينك كل زرار.' }),
      el('li', { text: 'وصف الصور، واستبدال ملف صورة في assets/img.' }),
      el('li', { text: 'أسعار صفحة المراجعة المدفوعة.' })),
    el('h3', { text: 'اللي مش موجود' }),
    el('ul', { class: 'setup-list' },
      el('li', { text: 'الهيدر والفوتر والقوايم الجانبية.' }),
      el('li', { text: 'التصميم و CSS.' }),
      el('li', { text: 'إضافة أو حذف صفحات أو عناوين.' }),
      el('li', { text: 'جدول النتائج في الصفحة الرئيسية.' }),
      el('li', { text: 'البيانات المنظمة غير نسخة العنوان والوصف.' }),
      el('li', { text: 'بطاقات الهب اللي بتعيد نص صفحة تانية.' })),
    el('h3', { text: 'إزاي الحفظ شغال' }),
    el('p', { class: 'small muted', text: 'كل تعديل بيستبدل النص المحدد بس في الملف، من غير ما يلمس أي وسم أو مسافة أو علامة تانية. النشر بيبقى كوميت واحد على main، ولو حد عدّل نفس النص قبلك بيترفض التعديل وبيقولك النص الحالي بدل ما يكتب فوقه.' }),
    el('p', { class: 'small muted', text: 'النص الرمادي الفاتح اللي جوه بعض الصناديق هو جزء متنسّق من الصفحة (زي كلمة عريضة أو لينك جوه جملة) وبيتحفظ زي ما هو.' }));
}

/* ---------- القفل: أول حاجة على الصفحة ---------- */

function lockCard(...kids) {
  return el('div', { class: 'lock' },
    el('div', { class: 'lock-card' },
      el('div', { class: 'lock-head' },
        el('span', { class: 'dot', 'aria-hidden': 'true' }),
        el('b', { text: 'لوحة تعديل الموقع' })),
      kids));
}

function lockField(label, input) {
  return el('label', { class: 'lock-field' }, el('span', { class: 'k', text: label }), input);
}

function pwInput(id, autocomplete, label, placeholder) {
  return el('input', {
    id, type: 'password', dir: 'ltr', autocomplete, 'aria-label': label,
    spellcheck: 'false', placeholder: placeholder || null,
  });
}

function tokenSteps() {
  return el('details', { class: 'lock-help' },
    el('summary', { text: 'إزاي تجيب التوكن من جيت هاب' }),
    el('ol', { class: 'setup-list' },
      el('li', { text: 'GitHub ← Settings ← Developer settings ← Personal access tokens ← Fine-grained tokens ← Generate new token.' }),
      el('li', {}, 'Repository access: ', el('code', { text: 'ahmedelmawgod.github.io' }), ' بس.'),
      el('li', {}, 'Permissions ← Contents: ', el('b', { text: 'Read and write' }), '. ولو عايز تشوف حالة النشر: Pages: Read.'),
      el('li', { text: 'Expiration: 90 يوم.' }),
      el('li', { text: 'انسخ التوكن والصقه فوق مرة واحدة.' })));
}

/* شاشة القفل: بتظهر أول حاجة لما يكون فيه توكن مشفّر محفوظ على الجهاز */
function renderLock() {
  document.body.classList.add('locked');
  document.body.classList.remove('page-open');
  const t = $('#toast');
  if (t) t.hidden = true;
  closeAdvanced();

  const user = el('input', { id: 'lk-user', type: 'text', dir: 'ltr', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false', 'aria-label': 'اليوزر' });
  const pass = pwInput('lk-pass', 'current-password', 'كلمة السر');
  const msg = el('div', { class: 'status info', id: 'lk-msg', text: 'اكتب اليوزر وكلمة السر اللي اخترتهم.' });
  const count = el('div', { class: 'lock-count small muted', id: 'lk-count' });
  const go = el('button', { class: 'btn primary wide', type: 'button', onclick: submit }, 'افتح اللوحة');
  let busy = false;
  let timer = null;

  const setMsg = (text, kind) => { msg.className = 'status ' + kind; msg.textContent = text; };

  function paintCount() {
    clearTimeout(timer);
    const a = Vault.attempts();
    const left = Math.ceil((a.until - Date.now()) / 1000);
    count.textContent = 'المحاولات الفاشلة: ' + a.n + ' من ' + Vault.MAX_ATTEMPTS
      + (left > 0 ? ' · استنى ' + left + ' ثانية' : '');
    if (left > 0) {
      go.disabled = true;
      go.textContent = 'استنى ' + left + ' ثانية';
      timer = setTimeout(paintCount, 1000);
    } else {
      go.disabled = busy;
      go.textContent = busy ? 'بنفك القفل…' : 'افتح اللوحة';
    }
  }

  async function submit() {
    if (busy) return;
    if (Vault.attempts().until > Date.now()) return;
    const u = user.value.trim();
    const p = pass.value;
    if (!u || !p) { setMsg('اكتب اليوزر وكلمة السر الاتنين.', 'warn'); return; }
    busy = true;
    setMsg('بنفك القفل…', 'info');
    paintCount();
    try {
      await Vault.unlock(u, p);
      pass.value = '';
      busy = false;
      await startDashboard();
    } catch (e) {
      busy = false;
      pass.value = '';
      if (e && e.code === 'bad') {
        Vault.noteFailure();
        // one message for both fields on purpose: never say which one was wrong
        setMsg('اليوزر أو كلمة السر غلط.', 'err');
      } else {
        setMsg((e && e.message) || 'حصلت مشكلة وأنا بفتح اللوحة.', 'err');
      }
      paintCount();
      pass.focus();
    }
  }

  for (const inp of [user, pass]) {
    inp.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); submit(); } });
  }

  view().replaceChildren(lockCard(
    el('p', { class: 'lock-lead', text: 'الصفحة دي مقفولة. كلمة السر هنا بتحمي التوكن بتاع جيت هاب المحفوظ على الجهاز ده — مش تسجيل دخول لسيرفر، ومفيش أي حاجة بتتبعت منه.' }),
    lockField('اليوزر', user),
    lockField('كلمة السر', pass),
    go,
    msg,
    count,
    el('div', { class: 'lock-foot' },
      el('button', { class: 'btn sm', type: 'button', onclick: () => wipeVault() }, 'نسيت كلمة السر'),
      el('span', { class: 'small muted', text: 'المسح معناه إنك هتلزق التوكن من جديد.' }))));
  paintCount();
  paintBar();
  setTimeout(() => user.focus(), 30);
}

/* شاشة أول مرة: مفيش أي توكن محفوظ على الجهاز */
function renderSetup(note) {
  document.body.classList.add('locked');
  document.body.classList.remove('page-open');
  const t = $('#toast');
  if (t) t.hidden = true;
  closeAdvanced();

  const user = el('input', { id: 'su-user', type: 'text', dir: 'ltr', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false', 'aria-label': 'اليوزر' });
  const pass = pwInput('su-pass', 'new-password', 'كلمة السر');
  const pass2 = pwInput('su-pass2', 'new-password', 'تأكيد كلمة السر');
  const tok = pwInput('su-token', 'off', 'التوكن', 'github_pat_...');
  const msg = el('div', { class: 'status info', id: 'su-msg', text: note || 'اختار يوزر وكلمة سر، والصق التوكن مرة واحدة.' });
  const go = el('button', { class: 'btn primary wide', type: 'button', onclick: submit }, 'احفظ وافتح اللوحة');
  let busy = false;

  const setMsg = (text, kind) => { msg.className = 'status ' + kind; msg.textContent = text; };

  async function submit() {
    if (busy) return;
    const u = user.value.trim();
    const p = pass.value;
    const t = tok.value.trim();
    if (u.length < 3) { setMsg('اليوزر لازم ٣ حروف على الأقل.', 'warn'); return; }
    if (p.length < 8) { setMsg('كلمة السر لازم ٨ حروف على الأقل.', 'warn'); return; }
    if (p !== pass2.value) { setMsg('كلمة السر والتأكيد مش زي بعض.', 'warn'); return; }
    if (t.length < 20) { setMsg('التوكن شكله ناقص. الصقه كامل من جيت هاب.', 'warn'); return; }
    busy = true;
    go.disabled = true;
    go.textContent = 'بنشفّر التوكن…';
    try {
      await Vault.create(u, p, t);
      tok.value = '';
      pass.value = '';
      pass2.value = '';
      busy = false;
      await startDashboard();
    } catch (e) {
      busy = false;
      go.disabled = false;
      go.textContent = 'احفظ وافتح اللوحة';
      setMsg((e && e.message) || 'مش قادر أحفظ التوكن.', 'err');
    }
  }

  for (const inp of [user, pass, pass2, tok]) {
    inp.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); submit(); } });
  }

  view().replaceChildren(lockCard(
    el('p', { class: 'lock-lead', text: 'أول مرة على الجهاز ده: اختار يوزر وكلمة سر، والصق التوكن بتاع جيت هاب مرة واحدة. بعد كده كل مرة تفتح اللوحة هتكتب اليوزر وكلمة السر.' }),
    el('div', { class: 'note', text: 'اللي بيتحفظ على الجهاز: اليوزر، وملح عشوائي، والتوكن مشفّر. كلمة السر نفسها مش بتتحفظ في أي مكان، ومفيش أي حاجة بتتبعت لأي جهة غير api.github.com.' }),
    lockField('اليوزر (هتحتاجه كل مرة)', user),
    lockField('كلمة السر (٨ حروف على الأقل)', pass),
    lockField('تأكيد كلمة السر', pass2),
    lockField('التوكن', tok),
    go,
    msg,
    tokenSteps()));
  paintBar();
  setTimeout(() => user.focus(), 30);
}

/* ---------- قفل / مسح ---------- */

function clearDashboardState() {
  state.index = null;
  state.page = null;
  state.pageId = null;
  state.fileBytes = null;
  state.fileText = null;
  state.draft = null;
  state.imageUploads = {};
  state.lastPublish = null;
  const nav = $('#nav');
  if (nav) nav.replaceChildren();
  const foot = $('#side-foot');
  if (foot) foot.replaceChildren();
}

function lockNow() {
  Vault.lock();
  GH.setToken(null);
  clearDashboardState();
  renderLock();
  toast('اللوحة اتقفلت، والتوكن ممسوح من الذاكرة.');
}

function wipeVault() {
  const ok = confirm('هنمسح التوكن المشفّر من الجهاز ده.\n\nبعد كده هتحتاج تلزق التوكن بتاع جيت هاب من جديد عشان تنشر من اللوحة. أي تعديل لسه ما اتنشرش هيفضل محفوظ هنا.\n\nنكمل؟');
  if (!ok) return;
  Vault.wipe();
  GH.setToken(null);
  clearDashboardState();
  renderSetup('مسحنا التوكن المشفّر من الجهاز. عشان تنشر من هنا تاني، الصق التوكن مرة واحدة تحت.');
}

/* ---------- errors the GitHub client can hand back ---------- */

function tokenErrorText(e) {
  const kind = e && e.kind;
  if (kind === 'auth') return 'جيت هاب رفض التوكن (401). غالباً انتهت صلاحيته أو اتلغى — امسحه وحط واحد جديد من «متقدم» ← «التوكن».';
  if (kind === 'rate') return 'وصلنا لحد الطلبات المسموح بها من جيت هاب في الساعة. استنى شوية وجرب تاني.';
  if (kind === 'forbidden') return 'التوكن مش عنده صلاحية كفاية على المستودع (403). محتاج Contents: Read and write.';
  if (kind === 'missing') return 'جيت هاب مش لاقي الملف أو المستودع (404).';
  if (kind === 'conflict') return 'فيه تعارض في الملف على جيت هاب (409). حدّث الصفحة وجرب تاني.';
  return 'جيت هاب رجّع خطأ: ' + ((e && e.body && e.body.message) || (e && e.message) || 'مش معروف');
}

/* ---------- boot ---------- */

async function init() {
  // the old build kept the token in plain text; drop that key on every load
  Vault.clearLegacyToken();
  state.imageUploads = {};
  const q = $('#q');
  if (q) q.addEventListener('input', () => { state.search = q.value; paintSidebar(); renderList(); });
  window.addEventListener('unhandledrejection', (e) => {
    toast('خطأ غير متوقع: ' + ((e.reason && e.reason.message) || e.reason), 'err');
  });
  // nothing is loaded and nothing is requested until the lock is open
  if (!Vault.has()) { renderSetup(); return; }
  renderLock();
}

async function startDashboard() {
  GH.setToken(Vault.token() || null);
  document.body.classList.remove('locked');
  state.imageUploads = {};
  view().replaceChildren(el('div', { class: 'pad muted', text: 'بنجهز اللوحة…' }));
  try {
    await loadIndex();
  } catch (e) {
    view().replaceChildren(el('div', { class: 'pad' },
      el('h2', { text: 'مش قادر أحمّل قايمة الصفحات' }),
      el('div', { class: 'note err', text: e instanceof GH.GhError ? tokenErrorText(e) : String(e && e.message) }),
      el('button', { class: 'btn', type: 'button', onclick: () => startDashboard() }, 'جرب تاني')));
    return;
  }
  paintSidebar();
  paintBar();
  showList();
}

if (!nativeFieldSizing) {
  window.addEventListener('resize', () => {
    view().querySelectorAll('.box textarea').forEach(autoGrow);
  });
}

init();
