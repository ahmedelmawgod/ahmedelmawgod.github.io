/* app.js — لوحة تعديل الموقع.
   تقرأ ملفات الموقع عبر api.github.com، وتكتب تعديلاً على بايتات محددة فقط:
   مفيش DOM بيتفك ويتعاد بناؤه، ولا وسيط، ولا تعديل على أي بايت خارج النص المختار. */

import * as F from './lib/html-fields.js';
import * as GH from './lib/github.js';
import * as Store from './lib/store.js';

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

function cacheKey(k) { return 'v1:' + k; }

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

/* ---------- view: token setup ---------- */

function renderSetup() {
  const has = Store.token.has();
  const wrap = el('div', { class: 'wrap-narrow' });
  wrap.append(
    el('div', { class: 'card' },
      el('h2', { text: 'التوكن بتاع جيت هاب' }),
      el('p', {
        text: 'عشان اللوحة تكتب في الموقع، محتاجة توكن من حسابك في جيت هاب. بيتحفظ في المتصفح بتاعك بس، ومش بيتبعت لأي مكان غير api.github.com.',
      }),
      el('ol', { class: 'setup-list' },
        el('li', { text: 'افتح GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token.' }),
        el('li', {}, 'Repository access: اختار ', el('code', { text: 'ahmedelmawgod.github.io' }), ' بس.'),
        el('li', {}, 'Permissions → Repository permissions → ', el('code', { text: 'Contents' }), ': اختار ', el('b', { text: 'Read and write' }), '. لو عايز تشوف حالة النشر كمان: ', el('code', { text: 'Pages' }), ': Read.'),
        el('li', { text: 'Expiration: حدد 90 يوم، واكتب لنفسك معاد تجديده.' }),
        el('li', { text: 'انسخ التوكن والصقه هنا.' }),
      ),
      el('div', { class: 'field-row' },
        el('input', {
          type: 'password', id: 'token-input', dir: 'ltr', autocomplete: 'off',
          spellcheck: 'false', placeholder: 'github_pat_...', 'aria-label': 'التوكن',
        }),
        el('button', { class: 'btn primary', type: 'button', onclick: saveToken }, 'حفظ والتجربة'),
        has ? el('button', { class: 'btn danger', type: 'button', onclick: forgetToken }, 'امسح التوكن') : null,
      ),
      el('div', { id: 'token-status' }),
      el('p', { class: 'muted small', text: 'التوكن مش بيظهر في الصفحة ولا في الرابط ولا في أي سجل. الحقل مخفي، وبيتخزن في localStorage بس.' }),
      el('div', { class: 'note' },
        el('b', { text: 'من غير توكن: ' }),
        'اللوحة بتفتح للقراءة بس، وتقدر تتفرج على أي صفحة وتشوف النصوص. النشر محتاج توكن.',
      ),
      el('button', { class: 'btn wide', type: 'button', onclick: () => go('list') }, 'اتفرج من غير توكن'),
    ),
  );
  view().replaceChildren(wrap);
  const inp = $('#token-input');
  if (inp) setTimeout(() => inp.focus(), 50);
}

async function saveToken() {
  const inp = $('#token-input');
  const value = (inp.value || '').trim();
  if (!value) { setTokenStatus('اكتب التوكن الأول.', 'err'); return; }
  if (!/^[A-Za-z0-9_\-]{20,}$/.test(value)) { setTokenStatus('الشكل مش شكل توكن جيت هاب.', 'err'); return; }
  inp.value = '';
  setTokenStatus('بنختبر التوكن…', 'info');
  // A token is only stored once GitHub has accepted it: a bad paste must not
  // sit in localStorage pretending to be a working credential.
  const res = await checkToken(value);
  if (res.ok) {
    Store.token.set(value);
    GH.setToken(value);
    toast('التوكن شغال');
    go('list');
  } else {
    GH.setToken(Store.token.get() || null);
  }
}

function setTokenStatus(msg, kind) {
  const box = $('#token-status');
  if (!box) { toast(msg, kind === 'err' ? 'err' : undefined); return; }
  box.replaceChildren(el('div', { class: 'status ' + kind, text: msg }));
}

function forgetToken() {
  Store.token.clear();
  GH.setToken(null);
  toast('اتمسح التوكن من المتصفح');
  renderSetup();
}

async function checkToken(value) {
  const t = value || Store.token.get();
  if (!t) return { ok: false, reason: 'none' };
  GH.setToken(t);
  try {
    const repo = await GH.getRepo(REPO);
    if (repo.permissions && repo.permissions.push === false) {
      setTokenStatus('التوكن بيقرأ بس ومش بيقدر يكتب. رجّع الصلاحية Contents: Read and write.', 'err');
      return { ok: false, reason: 'readonly' };
    }
    setTokenStatus('التوكن شغال وعنده صلاحية كتابة على المستودع.', 'ok');
    return { ok: true, repo };
  } catch (e) {
    const msg = tokenErrorText(e);
    setTokenStatus(msg, 'err');
    return { ok: false, reason: e.kind, error: e };
  }
}

function tokenErrorText(e) {
  if (!(e instanceof GH.GhError)) return 'حصلت مشكلة مش متوقعة: ' + (e && e.message);
  if (e.kind === 'network') return 'مش قادر أوصل لـ api.github.com. اتأكد من النت وجرب تاني.';
  if (e.kind === 'rate') return 'جيت هاب رافض الطلبات مؤقتًا (حد الطلبات للزوار خلص). حط توكن أو استنى ساعة.';
  if (e.kind === 'auth') return 'التوكن غلط أو منتهي. اعمل توكن جديد والصقه هنا.';
  if (e.kind === 'forbidden') return 'التوكن مش عنده صلاحية كفاية. محتاج Contents: Read and write على المستودع ده.';
  if (e.kind === 'missing') return 'التوكن مش شايف المستودع. اتأكد إن Repository access فيه ahmedelmawgod.github.io.';
  if (e.kind === 'conflict') return 'جيت هاب رفض العملية (تعارض). حدّلث الصفحة وجرب تاني.';
  return 'جيت هاب رجّع خطأ ' + e.status + ': ' + e.message;
}

/* ---------- view: page list ---------- */

function renderList() {
  const idx = state.index;
  const wrap = el('div');
  const drafts = Store.drafts.all();
  const draftCount = Object.keys(drafts).length;

  const search = el('input', {
    type: 'search', placeholder: 'دوّر على صفحة بالاسم أو بالرابط…', value: state.search,
    'aria-label': 'بحث في الصفحات',
    oninput: (e) => { state.search = e.target.value; paint(); },
  });

  const listBox = el('div', { id: 'page-list' });
  wrap.append(el('div', { class: 'searchbar' }, search));
  if (draftCount) {
    wrap.append(el('div', { class: 'note' }, 'عندك تعديلات محفوظة كمسودة في ' + draftCount + ' صفحة، لسه ما اتنشرتش.'));
  }
  wrap.append(listBox);

  function paint() {
    const q = state.search.trim().toLowerCase();
    const pages = idx.pages.filter((p) => !q || (p.n + ' ' + p.p + ' ' + p.u + ' ' + p.t).toLowerCase().includes(q));
    listBox.replaceChildren();
    if (!pages.length) {
      listBox.append(el('div', { class: 'card muted', text: 'مفيش صفحة بالاسم ده.' }));
      return;
    }
    for (const g of idx.groups) {
      const items = pages.filter((p) => p.g === g.id);
      if (!items.length) continue;
      const group = el('section', { class: 'group' },
        el('h3', {}, g.n, el('span', { class: 'count', text: String(items.length) })));
      const list = el('div', { class: 'pagelist' });
      for (const p of items) {
        const d = drafts[p.id];
        const nChanged = d && d.fields ? Object.keys(d.fields).length : 0;
        list.append(el('button', {
          class: 'page-item', type: 'button', onclick: () => openPage(p.id),
        },
        el('span', { class: 'pi-main' },
          el('span', { class: 'pi-name', dir: 'auto', text: p.n || p.p }),
          el('span', { class: 'pi-sub', dir: 'ltr', text: p.u })),
        nChanged ? el('span', { class: 'pi-badge draft', text: 'مسودة' }) : null,
        el('span', { class: 'pi-badge', text: p.f + ' حقل' })));
      }
      group.append(list);
      listBox.append(group);
    }
  }
  paint();
  view().replaceChildren(wrap);
}

/* ---------- open a page ---------- */

async function openPage(id) {
  state.pageId = id;
  view().replaceChildren(el('div', { class: 'card muted', text: 'بنفتح الصفحة…' }));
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
    // a draft whose field keys no longer exist is dropped, not guessed at
    let dropped = 0;
    for (const key of Object.keys(state.draft.fields)) {
      if (!page.fields.some((f) => f.k === key)) { delete state.draft.fields[key]; dropped += 1; }
    }
    state.fieldSearch = '';
    state.previewMode = 'page';
    state.pairBytes = null;
    persistDraft();
    renderEditor();
    if (moved) toast('الصفحة اتغيرت في المستودع، حدّثت بياناتها من الملف الحالي');
    if (dropped) toast(dropped + ' حقل مسودة مالوش مكان في الملف الحالي، اتشال من المسودة');
  } catch (e) {
    view().replaceChildren(el('div', { class: 'card' },
      el('div', { class: 'status err', text: 'مش قادر أفتح الصفحة: ' + (e instanceof GH.GhError ? tokenErrorText(e) : e.message) }),
      el('button', { class: 'btn', type: 'button', onclick: () => go('list') }, 'رجوع للقايمة')));
  }
}

/* ---------- view: editor ---------- */

function renderEditor() {
  const page = state.page;
  const wrap = el('div');

  const head = el('div', { class: 'ed-head' },
    el('button', { class: 'btn sm', type: 'button', onclick: () => go('list') }, '→ كل الصفحات'),
    el('div', { style: 'flex:1;min-width:200px' },
      el('h1', { dir: 'auto', text: page.h1 || page.title || page.path }),
      el('div', { class: 'path', text: page.url }),
      el('div', { class: 'muted small', text: page.fields.length + ' حقل قابل للتعديل · الملف: ' + page.path })),
    el('a', { class: 'btn sm', href: ORIGIN + page.url, target: '_blank', rel: 'noopener' }, 'افتح الصفحة'),
    el('button', { class: 'btn sm', type: 'button', onclick: refreshPage }, 'حدّث من المستودع'),
  );

  const fieldSearch = el('input', {
    type: 'search', placeholder: 'دوّر جوه الصفحة على نص…', value: state.fieldSearch,
    'aria-label': 'بحث جوه الصفحة',
    oninput: (e) => { state.fieldSearch = e.target.value; paintFields(); },
  });

  const main = el('div', { class: 'ed-main' },
    el('div', { class: 'searchbar' }, fieldSearch),
    el('div', { id: 'fields' }),
  );
  const side = el('div', { class: 'ed-side', id: 'side' });
  wrap.append(head, el('div', { class: 'ed-grid' }, main, side), publishBar());

  view().replaceChildren(wrap);
  paintFields();
  paintSide();
}

function refreshPage() {
  if (changedList().length && !confirm('عندك تعديلات لسه ما اتنشرتش. تحديث الصفحة من المستودع ممكن يغيّر الحقول. نكمل؟')) return;
  openPage(state.page.id);
}

function fieldMatches(field, q) {
  if (!q) return true;
  const hay = (field.x + ' ' + field.k + ' ' + shapeInfo(field.sh).n).toLowerCase();
  const sec = state.page.sections[field.sec];
  return hay.includes(q) || (sec && sec.n.toLowerCase().includes(q));
}

function paintFields() {
  const box = $('#fields');
  if (!box) return;
  const q = state.fieldSearch.trim().toLowerCase();
  const page = state.page;
  box.replaceChildren();

  const headFields = page.fields.filter((f) => f.sec === -1 && fieldMatches(f, q));
  const bySec = new Map();
  for (const f of page.fields) {
    if (f.sec < 0 || !fieldMatches(f, q)) continue;
    if (!bySec.has(f.sec)) bySec.set(f.sec, []);
    bySec.get(f.sec).push(f);
  }

  if (headFields.length) box.append(headCard(headFields));

  for (const [secIdx, fields] of [...bySec.entries()].sort((a, b) => a[0] - b[0])) {
    const sec = page.sections[secIdx] || { n: 'قسم' };
    const details = el('details', { class: 'sec-block', open: !!q || secIdx <= 1 },
      el('summary', {}, el('span', { text: sec.n }), el('span', { class: 'count muted small', text: fields.length + ' حقل' })));
    const body = el('div', { class: 'sec-body' });
    for (const f of fields) body.append(fieldNode(f));
    details.append(body);
    box.append(details);
  }

  if (!box.childNodes.length) box.append(el('div', { class: 'card muted', text: 'مفيش حقل بالكلمة دي.' }));
  updateCounts();
}

/* the head values: title copies, description copies, share image alt */
function headCard(fields) {
  const card = el('div', { class: 'sec-block', open: true });
  card.append(el('summary', {}, el('span', { text: 'العنوان والوصف' }),
    el('span', { class: 'count muted small', text: fields.length + ' حقل' })));
  const body = el('div', { class: 'sec-body' });
  const groups = [
    ['مجموعة العنوان', TITLE_GROUP, 'كل نسخ العنوان بتتحفظ في كوميت واحد. لو النسخ متطابقة، التعديل بيتزامن معاها.'],
    ['مجموعة الوصف', DESC_GROUP, 'وصف الصفحة ونسخه في الميتا والمشاركة.'],
    ['نص بديل لصورة المشاركة', IMGALT_GROUP, 'النص اللي بيظهر لو صورة المشاركة مش ظاهرة.'],
  ];
  for (const [title, shapes, hint] of groups) {
    const inGroup = fields.filter((f) => shapes.includes(f.sh));
    if (!inGroup.length) continue;
    const box = el('div', { style: 'margin-bottom:12px' },
      el('div', { class: 'field-h' }, el('b', { text: title })),
      el('div', { class: 'hint muted small', text: hint }));
    const sync = el('input', { type: 'checkbox', checked: true, id: 'sync-' + shapes[0] });
    box.append(el('label', { class: 'field-foot small', for: 'sync-' + shapes[0] },
      sync, 'زامن التعديل على النسخ المتطابقة'));
    for (const f of inGroup) {
      const node = fieldNode(f);
      node.dataset.group = shapes[0];
      node.dataset.sync = '1';
      box.append(node);
    }
    box.addEventListener('change', (ev) => {
      if (!ev.target.matches('input,textarea')) return;
      if (!sync.checked) return;
      const src = ev.target.closest('.field');
      if (!src) return;
      const idx = Number(ev.target.dataset.seg || 0);
      const srcField = state.page.fields.find((x) => x.k === src.dataset.key);
      const newVal = ev.target.value;
      const origVal = segOriginal(srcField, idx);
      for (const other of inGroup) {
        if (other.k === srcField.k || other.segs.length !== srcField.segs.length) continue;
        if (segOriginal(other, idx) !== origVal) continue;
        setSeg(other, idx, newVal);
        const input = card.querySelector('[data-key="' + CSS.escape(other.k) + '"] [data-seg="' + idx + '"]');
        if (input) { input.value = newVal; markField(other.k); }
      }
      scheduleSide();
    });
    body.append(box);
  }
  card.append(body);
  return card;
}

function fieldNode(field) {
  const info = shapeInfo(field.sh);
  const node = el('div', { class: 'field', dataset: { key: field.k } });
  const st = el('span', { class: 'st', text: '' });
  node.append(el('div', { class: 'field-h' },
    el('span', { class: 'badge', text: info.n }),
    st));
  node.append(editorNode(field, info));

  if (field.sh === 'img.alt' && field.src) {
    const asset = (state.page.assets || {})[assetPath(field.src)];
    if (asset) {
      const box = el('div', { class: 'imgbox' },
        el('img', { src: ORIGIN + '/' + assetPath(field.src), alt: '', loading: 'lazy' }),
        el('div', {},
          el('div', { class: 'small muted', text: 'الصورة: ' + assetPath(field.src) }),
          el('label', { class: 'btn sm', for: 'img-' + field.k }, 'استبدل الصورة'),
          el('input', {
            type: 'file', accept: 'image/*', id: 'img-' + field.k, hidden: true,
            onchange: (e) => pickImage(field, e),
          })),
      );
      node.append(box);
    }
  }
  return node;
}

function assetPath(src) {
  return (src || '').split('?')[0].split('#')[0].replace(/^\//, '');
}

async function pickImage(field, ev) {
  const file = ev.target.files && ev.target.files[0];
  if (!file) return;
  if (file.size > 8 * 1024 * 1024) { toast('الصورة كبيرة. خليها أقل من 8 ميجا.', 'err'); return; }
  const bytes = new Uint8Array(await file.arrayBuffer());
  const path = assetPath(field.src);
  state.imageUploads = state.imageUploads || {};
  state.imageUploads[path] = { bytes, name: file.name, type: file.type };
  toast('الصورة اتحددت: ' + file.name + '. هتترفع مع النشر.');
  updateCounts();
}

function editorNode(field, info) {
  const box = el('div', { class: 'editor' });
  field.parts.forEach((p) => {
    if (p.t != null) {
      const i = p.t;
      const common = {
        dataset: { seg: String(i) },
        'aria-label': info.n,
        dir: info.ltr ? 'ltr' : null,
        oninput: (e) => { setSeg(field, i, e.target.value); markField(field.k); scheduleSide(); },
      };
      let input;
      if (info.long) {
        input = el('textarea', { rows: textRows(field), ...common });
      } else {
        input = el('input', { type: 'text', ...common });
      }
      input.value = segText(state.page, field, i);
      box.append(input);
    } else if (p.c) {
      box.append(el('span', { class: 'chip', title: 'جزء من التنسيق، مش بيتعدل' },
        el('b', { text: p.c }), p.x || ''));
    } else if (p.w != null) {
      box.append(el('span', { class: 'wsp' }));
    }
  });
  return box;
}

function textRows(field) {
  const len = field.x.length;
  return len > 320 ? 5 : len > 140 ? 4 : 2;
}

function markField(key) {
  const node = document.querySelector('.field[data-key="' + CSS.escape(key) + '"]');
  if (!node) return;
  const changed = !!state.draft.fields[key];
  node.classList.toggle('changed', changed);
  const st = node.querySelector('.st');
  if (st) st.textContent = changed ? 'معدّل — لسه ما اتنشرش' : '';
}

function updateCounts() {
  const n = changedList().length;
  const imgs = Object.keys(state.imageUploads || {}).length;
  const bar = $('#pub-count');
  if (bar) {
    bar.textContent = (n ? n + ' حقل معدّل' : '') + (n && imgs ? ' · ' : '') + (imgs ? imgs + ' صورة' : '')
      || 'مفيش تعديلات';
  }
  const btn = $('#pub-btn');
  if (btn) btn.disabled = (!n && !imgs) || !Store.token.has() || state.busy;
  const note = $('#pub-note');
  if (note) {
    note.textContent = Store.token.has()
      ? (n ? 'التعديلات محفوظة كمسودة في المتصفح لحد ما تنشر.' : 'عدّل أي نص، والنشر بيتم مرة واحدة.')
      : 'النشر محتاج توكن. تقدر تتفرج وتقرأ من غير توكن.';
  }
}

/* ---------- side panel: preview + diff ---------- */

let sideTimer = null;

function paintSide() {
  const side = $('#side');
  if (!side) return;
  side.replaceChildren(previewPanel(), el('div', { id: 'diff-box' }, diffPanel()));
  renderPreview();
  updateCounts();
}

/** Re-render the preview and the byte diff after a pause in typing. */
function scheduleSide() {
  clearTimeout(sideTimer);
  sideTimer = setTimeout(() => {
    renderPreview();
    refreshDiff();
    updateCounts();
  }, 350);
}

function refreshDiff() {
  const box = $('#diff-box');
  if (!box) return;
  box.replaceChildren(diffPanel());
}

function previewPanel() {
  const page = state.page;
  const tabs = el('div', { class: 'preview-tabs' });
  tabs.append(el('button', {
    class: 'btn sm' + (state.previewMode === 'page' ? ' primary' : ''), type: 'button',
    onclick: () => { state.previewMode = 'page'; paintSide(); },
  }, page.lang === 'ar' ? 'العربية' : 'English'));
  if (page.pair) {
    const pairAr = page.pair.startsWith('ar/');
    tabs.append(el('button', {
      class: 'btn sm' + (state.previewMode === 'pair' ? ' primary' : ''), type: 'button',
      onclick: async () => { state.previewMode = 'pair'; await loadPair(); paintSide(); },
    }, pairAr ? 'النسخة العربية (قراءة)' : 'النسخة الإنجليزية (قراءة)'));
  }
  return el('div', { class: 'panel', style: 'margin-bottom:12px' },
    el('h3', {}, 'معاينة', el('span', { class: 'muted small', text: state.previewMode === 'pair' ? 'نسخة تانية، للقراءة بس' : 'بالـ CSS الحقيقي' })),
    tabs,
    el('iframe', {
      class: 'preview-frame', id: 'preview', title: 'معاينة الصفحة',
      sandbox: 'allow-same-origin', referrerpolicy: 'no-referrer',
    }),
    el('div', { class: 'muted small', style: 'margin-top:6px', text: 'المعاينة بدون جافاسكريبت، ومسارات الصور والستايل بتتحول لأصل الموقع.' }),
  );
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

/** Apply the draft to the raw bytes, then adapt the result for display only. */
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
  let s = html
    .replace(/<script\b[^>]*>[\s\S]*?<\/script\s*>/gi, '')
    .replace(/<script\b[^>]*\/?>/gi, '')
    .replace(/\s(href|src|content)=(["'])\/(?!\/)/gi, (m, a, q) => ' ' + a + '=' + q + ORIGIN + '/');
  return s;
}

function renderPreview() {
  const frame = $('#preview');
  if (!frame) return;
  if (state.previewMode === 'pair' && state.pairBytes) {
    frame.srcdoc = previewDoc(F.dec(state.pairBytes));
    return;
  }
  frame.srcdoc = previewDoc(editedText());
}

function diffPanel() {
  const changes = changedList();
  const uploads = Object.entries(state.imageUploads || {});
  const box = el('div', { class: 'panel', id: 'diff-box-inner' },
    el('h3', {}, 'اللي هيتكتب بالظبط',
      el('span', { class: 'muted small', text: changes.length + ' حقل · ' + (changes.length ? 'بايت ببايت' : 'مفيش') })));
  if (!changes.length && !uploads.length) {
    box.append(el('div', { class: 'muted small', text: 'لسه ما عدلتش حاجة. أي تعديل هيظهر هنا بالبايتات اللي هتتغير.' }));
    return box;
  }
  const list = el('ul', { class: 'diff-list' });
  for (const c of changes) {
    const li = el('li');
    li.append(el('div', { class: 'dl-h', text: shapeInfo(c.field.sh).n + ' — ' + trim(c.field.x, 50) }));
    for (const s of c.segs) {
      const span = c.field.segs[s.i];
      li.append(el('div', { class: 'dl-b', text: 'بايت ' + span.s + '–' + span.e + ' · ' + F.enc(s.orig).length + ' → ' + F.enc(s.text).length + ' بايت' }));
      li.append(el('span', { class: 'txt' },
        el('span', { class: 'old', text: s.orig }),
        ' ← ',
        el('span', { class: 'new', text: s.text })));
    }
    list.append(li);
  }
  for (const [path, up] of uploads) {
    list.append(el('li', {},
      el('div', { class: 'dl-h', text: 'استبدال صورة' }),
      el('div', { class: 'dl-b', text: path + ' · ' + fmtBytes(up.bytes.length) })));
  }
  box.append(list);
  return box;
}

function publishBar() {
  return el('div', { class: 'publish-bar' },
    el('div', { class: 'pb-info' },
      el('b', { id: 'pub-count', text: 'مفيش تعديلات' }),
      el('div', { class: 'muted small', id: 'pub-note', text: '' })),
    el('button', { class: 'btn', type: 'button', onclick: () => { Store.drafts.clear(state.page.id); state.draft = emptyDraft(state.page); state.imageUploads = {}; paintFields(); paintSide(); toast('اتشالت المسودة'); } }, 'امسح المسودة'),
    el('button', { class: 'btn primary', type: 'button', id: 'pub-btn', onclick: doPublish }, 'انشر التعديلات'),
  );
}

function setPubStatus(msg, kind, extra) {
  const bar = $('.publish-bar');
  if (!bar) return;
  let box = $('#pub-status');
  if (!box) {
    box = el('div', { id: 'pub-status', style: 'flex:1 1 100%' });
    bar.prepend(box);
  }
  box.replaceChildren(el('div', { class: 'status ' + kind }, msg, extra || ''));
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
  if (!Store.token.has()) { toast('النشر محتاج توكن', 'err'); return; }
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
    if (res.refused.length) {
      setPubStatus('اتنشر ' + writtenChanges.length + ' حقل، و' + res.refused.length + ' حقل محتاج مراجعة (فضل في المسودة):', 'warn', refusedBox(res.refused));
      toast('اتنشر جزء، وحقل محتاج مراجعة', 'err');
    } else {
      setPubStatus('اتنشر. الكوميت: ' + res.commit.slice(0, 7), 'ok', liveLinks(res));
      toast('اتنشر بنجاح');
    }
    await reloadAfterPublish(pageId, keep);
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
    paintFields();
    paintSide();
  }
}

/* ---------- view: undo ---------- */

function renderHistory() {
  const entries = Store.history.all();
  const wrap = el('div', { class: 'wrap-narrow' });
  wrap.append(el('div', { class: 'card' },
    el('h2', { text: 'آخر النشرات' }),
    el('p', { text: 'كل نشرة بتتحفظ هنا مع النص قبل وبعد لكل حقل، لآخر ٥٠ نشرة. الرجوع بيتعمل كوميت جديد، ومش بيلمس أي كوميت تاني.' }),
    entries.length ? null : el('div', { class: 'muted', text: 'لسه ما نشرتش حاجة من اللوحة دي.' }),
    el('div', { id: 'hist-status' })));

  const list = el('ul', { class: 'hist' });
  for (const entry of entries) {
    const li = el('li');
    li.append(el('div', { class: 'h-top' },
      el('b', { text: entry.pageUrl }),
      el('span', { class: 'h-time', text: arDate(entry.ts) }),
      el('a', { class: 'small', href: 'https://github.com/' + REPO.owner + '/' + REPO.repo + '/commit/' + entry.commit, target: '_blank', rel: 'noopener', text: entry.commit.slice(0, 7) }),
      el('button', { class: 'btn sm', type: 'button', onclick: () => revertEntry(entry) }, 'رجوع عن النشرة كلها')));
    li.append(el('div', { class: 'h-fields', text: entry.edits.map((e) => shapeInfo(e.sh).n).join('، ') + ' — ' + entry.edits.length + ' حقل' }));
    const det = el('details');
    det.append(el('summary', { text: 'التفاصيل والرجوع لحقل واحد' }));
    for (const e of entry.edits) {
      const row = el('div', { style: 'padding:6px 0;border-top:1px solid var(--line-2)' },
        el('div', { class: 'dl-b', text: e.key }),
        el('span', { class: 'old', text: trim(e.after.join(' / '), 90) }),
        ' ← ',
        el('span', { class: 'new', text: trim(e.before.join(' / '), 90) }),
        el('button', { class: 'btn sm', type: 'button', style: 'margin-inline-start:8px', onclick: () => revertEntry(entry, e.key) }, 'رجوع للحقل ده'));
      det.append(row);
    }
    li.append(det);
    list.append(li);
  }
  wrap.append(el('div', { class: 'card' }, list));
  view().replaceChildren(wrap);
}

async function revertEntry(entry, onlyKey) {
  if (!Store.token.has()) { toast('الرجوع محتاج توكن', 'err'); return; }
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

/* ---------- view: what v1 leaves out ---------- */

function renderHelp() {
  const wrap = el('div', { class: 'wrap-narrow' });
  wrap.append(
    el('div', { class: 'card' },
      el('h2', { text: 'اللي تقدر تعدله' }),
      el('ul', { class: 'setup-list' },
        el('li', { text: 'عنوان الصفحة في التبويب، ونسخه في المشاركة والبيانات المنظمة، في حفظة واحدة.' }),
        el('li', { text: 'وصف الصفحة ونسخه في الميتا والمشاركة.' }),
        el('li', { text: 'العنوان الرئيسي، العناوين الفرعية، الفقرات، النقاط.' }),
        el('li', { text: 'أسئلة وأجوبة الأسئلة الشائعة.' }),
        el('li', { text: 'خلايا جداول دراسات الحالة.' }),
        el('li', { text: 'نص أزرار الدعوة للتواصل ورابط كل زرار.' }),
        el('li', { text: 'النص البديل للصور، واستبدال ملف صورة في assets/img بنفس الاسم.' }),
        el('li', { text: 'أسعار صفحة المراجعة المدفوعة (المبلغ والعملة).' })),
      el('h2', { text: 'اللي مش موجود في النسخة دي' }),
      el('ul', { class: 'setup-list' },
        el('li', { text: 'الهيدر والفوتر والقوائم الجانبية: ثابتة، مش بتتعدل من هنا.' }),
        el('li', { text: 'CSS والتصميم.' }),
        el('li', { text: 'إضافة أو حذف صفحات أو عناوين أو أقسام.' }),
        el('li', { text: 'عرض النتائج في الصفحة الرئيسية (الجدول التفاعلي).' }),
        el('li', { text: 'البيانات المنظمة (JSON-LD) غير نسخة العنوان والوصف.' }),
        el('li', { text: 'بطاقات الهب المتكررة اللي بتتبني من نص الصفحات التانية — لو غيّرت عنوان مقال، عدّل بطاقته في صفحة الهب كمان.' })),
      el('div', { class: 'note' },
        'النصوص اللي جواها وسوم زي strong أو bdi أو b تظهر كأجزاء رمادية ثابتة، والكتابة بتبقى حوالينها. كده أي بايت في التنسيق بيفضل زي ما هو.',
      ),
      el('div', { class: 'note warn' },
        'لو شفت كود زي &middot; جوه نص، سيبه زي ما هو. ده كود HTML وبيتعرض كعلامة.',
      )),
    el('div', { class: 'card' },
      el('h2', { text: 'التوكن والأمان' }),
      el('p', { text: 'التوكن بيتحفظ في localStorage بتاع المتصفح ده بس. أي حد يقدر يفتح اللوحة، لكن من غير توكن مش بيقدر يكتب حاجة. التفاصيل والمخاطر المتبقية في ملف README جوه مجلد admin.' }),
      el('button', { class: 'btn', type: 'button', onclick: () => go('token') }, 'إدارة التوكن')),
  );
  view().replaceChildren(wrap);
}

/* ---------- routing ---------- */

function go(name) {
  banner('');
  if (name === 'list') renderList();
  else if (name === 'history') renderHistory();
  else if (name === 'help') renderHelp();
  else if (name === 'token') renderSetup();
}

/* ---------- boot ---------- */

async function init() {
  GH.setToken(Store.token.get() || null);
  state.imageUploads = {};
  $('#nav-list').addEventListener('click', () => go('list'));
  $('#nav-history').addEventListener('click', () => go('history'));
  $('#nav-help').addEventListener('click', () => go('help'));
  $('#nav-token').addEventListener('click', () => go('token'));
  window.addEventListener('unhandledrejection', (e) => {
    toast('خطأ غير متوقع: ' + ((e.reason && e.reason.message) || e.reason), 'err');
  });
  view().replaceChildren(el('div', { class: 'card muted', text: 'بنجهز اللوحة…' }));
  try {
    await loadIndex();
  } catch (e) {
    view().replaceChildren(el('div', { class: 'card' },
      el('h2', { text: 'مش قادر أحمّل قايمة الصفحات' }),
      el('div', { class: 'status err', text: e instanceof GH.GhError ? tokenErrorText(e) : String(e && e.message) }),
      el('button', { class: 'btn', type: 'button', onclick: () => init() }, 'جرب تاني')));
    return;
  }
  if (!Store.token.has()) renderSetup();
  else renderList();
}

init();
