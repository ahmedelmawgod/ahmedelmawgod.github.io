/* html-fields.js — the byte-exact field locator shared by the dashboard and the
   manifest generator.

   Design rule: never build or re-serialize a DOM. This module only records where
   a text node or an attribute value starts and ends in the raw UTF-8 bytes of
   the file. Every edit is a splice of one exact byte span, so every bdi, dir,
   strong, span and word-joiner byte outside that span stays exactly as it was,
   and an unbalanced tag elsewhere in the file is never touched.

   Runs in the browser (ES module) and in Node (imported from a data: URL by
   admin/tools/generate-manifest.mjs). No DOM, no Node APIs. */

export const VOID = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
  'link', 'meta', 'param', 'source', 'track', 'wbr']);

export const RAWTEXT = new Set(['script', 'style', 'textarea', 'title']);

const BLOCK = new Set(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'li', 'td', 'th', 'summary',
  'dt', 'dd', 'blockquote', 'figcaption', 'caption', 'legend']);

const HEADING = new Set(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']);

/* Containers whose text is chrome, navigation or a repeated block that the
   dashboard does not edit (header, footer, side TOC, breadcrumbs, related
   blocks, the home results exhibit). */
const EXCLUDE_TAGS = new Set(['header', 'footer', 'nav', 'aside', 'script', 'style',
  'template', 'noscript', 'svg', 'select', 'option', 'form', 'button']);

const EXCLUDE_CLASSES = new Set(['side', 'crumbs', 'related', 'skip', 'nav-toggle', 'brand',
  'results', 'toc', 'site-head', 'wa-float']);

const EXCLUDE_IDS = new Set(['results', 'site-nav']);

/* Inline children of a block element are read-only chips: their bytes are part
   of the field but not editable, per the v1 rule. */
const CHIP_TAGS = new Set(['a', 'strong', 'b', 'em', 'i', 'span', 'bdi', 'small', 'code',
  'abbr', 'time', 'br', 'mark', 'sup', 'sub', 'img', 'wbr', 'u', 's', 'kbd', 'cite', 'q',
  'var', 'samp', 'del', 'ins', 'label', 'svg', 'picture', 'source', 'button']);

/* Elements that become their own editable field even though they sit inside a
   block: the audit price amount and its currency. */
const PRICE_INLINE = new Set(['bdi', 'small']);

/* ---------- byte offsets ---------- */

/** For a JS string decoded from UTF-8, byteStart[i] is the byte offset of the
    character at index i; the last entry is the total byte length. */
export function buildByteOffsets(str) {
  const n = str.length;
  const map = new Int32Array(n + 1);
  let b = 0;
  let i = 0;
  while (i < n) {
    map[i] = b;
    const c = str.charCodeAt(i);
    if (c < 0x80) {
      b += 1;
    } else if (c < 0x800) {
      b += 2;
    } else if (c >= 0xd800 && c <= 0xdbff && i + 1 < n
      && (str.charCodeAt(i + 1) & 0xfc00) === 0xdc00) {
      map[i + 1] = b;
      b += 4;
      i += 1;
    } else {
      b += 3;
    }
    i += 1;
    map[i] = b;
  }
  return map;
}

/* ---------- tokenizer ---------- */

const CLOSE_RE = (name) => new RegExp('</' + name + '\\s*>', 'i');

/** Tokenize the source. Every token carries char offsets [s, e).
    Tolerant by construction: a stray '<' is text, a close tag with no open is
    reported and later ignored, a missing close never throws. */
export function scan(str) {
  const toks = [];
  const n = str.length;
  let i = 0;
  let textStart = 0;
  const pushText = (end) => {
    if (end > textStart) toks.push({ type: 'text', s: textStart, e: end });
  };
  while (i < n) {
    const lt = str.indexOf('<', i);
    if (lt < 0) break;
    if (str.startsWith('<!--', lt)) {
      pushText(lt);
      const end = str.indexOf('-->', lt + 4);
      const e = end < 0 ? n : end + 3;
      toks.push({ type: 'comment', s: lt, e });
      i = e; textStart = i; continue;
    }
    if (str.startsWith('<![CDATA[', lt)) {
      pushText(lt);
      const end = str.indexOf(']]>', lt + 9);
      const e = end < 0 ? n : end + 3;
      toks.push({ type: 'decl', s: lt, e });
      i = e; textStart = i; continue;
    }
    if (str[lt + 1] === '!' || str[lt + 1] === '?') {
      pushText(lt);
      const gt = str.indexOf('>', lt);
      const e = gt < 0 ? n : gt + 1;
      toks.push({ type: 'decl', s: lt, e });
      i = e; textStart = i; continue;
    }
    if (str[lt + 1] === '/') {
      const m = /^<\/([a-zA-Z][^\s/>]*)\s*>/.exec(str.slice(lt, lt + 240));
      if (!m) { i = lt + 1; continue; }
      pushText(lt);
      toks.push({ type: 'close', name: m[1].toLowerCase(), s: lt, e: lt + m[0].length });
      i = lt + m[0].length; textStart = i; continue;
    }
    const m = /^<([a-zA-Z][^\s/>]*)/.exec(str.slice(lt, lt + 240));
    if (!m) { i = lt + 1; continue; }
    pushText(lt);
    const name = m[1].toLowerCase();
    let p = lt + m[0].length;
    const attrs = [];
    let selfClose = false;
    while (p < n) {
      while (p < n && /\s/.test(str[p])) p += 1;
      if (str[p] === '>') { p += 1; break; }
      if (str[p] === '/') {
        if (str[p + 1] === '>') { selfClose = true; p += 2; break; }
        p += 1; continue;
      }
      if (p >= n) break;
      const nm = /^[^\s=>/]+/.exec(str.slice(p, p + 240));
      if (!nm) { p += 1; continue; }
      const aname = nm[0].toLowerCase();
      p += nm[0].length;
      while (p < n && /\s/.test(str[p])) p += 1;
      if (str[p] === '=') {
        p += 1;
        while (p < n && /\s/.test(str[p])) p += 1;
        const q = str[p];
        if (q === '"' || q === "'") {
          const end = str.indexOf(q, p + 1);
          const ve = end < 0 ? n : end;
          attrs.push({ name: aname, vs: p + 1, ve, quote: q });
          p = end < 0 ? n : end + 1;
        } else {
          const vm = /^[^\s>]+/.exec(str.slice(p, p + 600));
          const val = vm ? vm[0] : '';
          attrs.push({ name: aname, vs: p, ve: p + val.length, quote: '' });
          p += val.length;
        }
      } else {
        attrs.push({ name: aname, vs: -1, ve: -1, quote: '' });
      }
    }
    toks.push({ type: 'open', name, attrs, selfClose, s: lt, e: p });
    i = p; textStart = i;
    if (!selfClose && RAWTEXT.has(name)) {
      const cm = CLOSE_RE(name).exec(str.slice(i));
      const rawEnd = cm ? i + cm.index : n;
      if (rawEnd > i) toks.push({ type: 'rawtext', parent: name, s: i, e: rawEnd });
      if (cm) {
        toks.push({ type: 'close', name, s: rawEnd, e: rawEnd + cm[0].length });
        i = rawEnd + cm[0].length;
      } else {
        i = rawEnd;
      }
      textStart = i;
    }
  }
  if (textStart < n) toks.push({ type: 'text', s: textStart, e: n });
  return toks;
}

export function attrValue(str, tok, name) {
  if (!tok || !tok.attrs) return null;
  for (const a of tok.attrs) {
    if (a.name === name && a.vs >= 0) return { value: str.slice(a.vs, a.ve), vs: a.vs, ve: a.ve };
  }
  return null;
}

const norm = (s) => s.replace(/\s+/g, ' ').trim();

/* ---------- field extraction ---------- */

const SHAPE_OF = { h1: 'h1', h2: 'h2', h3: 'h3', h4: 'h4', h5: 'h5', h6: 'h6', p: 'p',
  li: 'li', td: 'td', th: 'th', summary: 'faq.q', dt: 'dt', dd: 'dd',
  blockquote: 'quote', figcaption: 'caption' };

/**
 * Walk the source and collect every editable value.
 * Returns { fields, sections, stats } where each field is
 *   { sh, tag, sec, attr?, src?, segs: [{cs, ce}], parts: [...], text }
 * with char offsets (the caller converts to bytes and hashes).
 */
export function extractFields(str, opts = {}) {
  const toks = scan(str);
  const fields = [];
  const sections = [{ n: opts.introName || 'أعلى الصفحة', id: '' }];
  const stack = [];
  let inMain = false;
  let curSection = 0;
  let headTitle = null;
  let metaDesc = null;
  let ldJson = null;
  let scriptType = '';
  const counters = new Map();

  const nearestField = () => {
    for (let i = stack.length - 1; i >= 0; i -= 1) {
      if (stack[i].excluded) return null;
      if (stack[i].field) return stack[i].field;
      if (stack[i].chip) return null;
    }
    return null;
  };
  const nearestChip = () => {
    for (let i = stack.length - 1; i >= 0; i -= 1) {
      if (stack[i].field) return null;
      if (stack[i].chip) return stack[i].chip;
    }
    return null;
  };
  // Text belongs to the innermost open field; if there is none, to the
  // innermost open chip (a read-only inline part of an outer field).
  const routeText = () => {
    for (let i = stack.length - 1; i >= 0; i -= 1) {
      if (stack[i].excluded) return {};
      if (stack[i].field) return { f: stack[i].field };
      if (stack[i].chip) return { chip: stack[i].chip };
    }
    return {};
  };
  const isExcluded = (tok) => {
    if (EXCLUDE_TAGS.has(tok.name)) return true;
    const cls = attrValue(str, tok, 'class');
    if (cls) {
      const list = cls.value.split(/\s+/);
      for (const c of list) if (EXCLUDE_CLASSES.has(c)) return true;
    }
    const id = attrValue(str, tok, 'id');
    if (id && EXCLUDE_IDS.has(id.value)) return true;
    return false;
  };
  const mkField = (tok, sh, extra = {}) => {
    const sec = extra.head ? -1 : curSection;
    const key = sh + '@' + sec;
    const ord = counters.get(key) || 0;
    counters.set(key, ord + 1);
    const f = {
      sh, tag: tok.name, sec, ord,
      segs: [], parts: [], text: '', chips: [],
      ...extra,
    };
    fields.push(f);
    return f;
  };
  const popTo = (name) => {
    for (let i = stack.length - 1; i >= 0; i -= 1) {
      if (stack[i].name === name) {
        stack.length = i;
        return true;
      }
    }
    return false;
  };

  for (const tok of toks) {
    if (tok.type === 'text' || tok.type === 'rawtext') {
      const raw = str.slice(tok.s, tok.e);
      if (tok.type === 'rawtext') {
        if (tok.parent === 'title') headTitle = { s: tok.s, e: tok.e, text: raw };
        if (tok.parent === 'script' && scriptType === 'application/ld+json') {
          // JSON-LD handled after the walk; keep the last ld+json block in <head>
          if (!inMain) ldJson = { s: tok.s, e: tok.e, text: raw };
        }
        continue;
      }
      if (!inMain) continue;
      const route = routeText();
      if (route.chip) {
        route.chip.cs = route.chip.cs == null ? tok.s : route.chip.cs;
        route.chip.ce = tok.e;
        continue;
      }
      const f = route.f;
      if (!f) continue;
      if (!raw.trim()) {
        if (f.parts.length) f.parts.push({ w: raw });
        continue;
      }
      const idx = f.segs.length;
      f.segs.push({ cs: tok.s, ce: tok.e });
      f.parts.push({ t: idx });
      continue;
    }

    if (tok.type === 'open') {
      const parentExcluded = stack.length ? stack[stack.length - 1].excluded : false;
      const excluded = parentExcluded || isExcluded(tok);
      if (tok.name === 'main') inMain = true;
      const frame = { name: tok.name, excluded, field: null, chip: null, tok };
      if (tok.name === 'script') {
        const t = attrValue(str, tok, 'type');
        scriptType = t ? t.value.trim().toLowerCase() : '';
      }
      if (tok.name === 'meta' && !inMain) {
        const nm = (attrValue(str, tok, 'name') || { value: '' }).value.toLowerCase();
        const prop = (attrValue(str, tok, 'property') || { value: '' }).value.toLowerCase();
        const content = attrValue(str, tok, 'content');
        const key = prop || nm;
        const map = {
          description: 'meta.description',
          'og:title': 'og.title', 'og:description': 'og.description',
          'twitter:title': 'twitter.title', 'twitter:description': 'twitter.description',
          'og:image:alt': 'og.image.alt', 'twitter:image:alt': 'twitter.image.alt',
        };
        if (content && map[key]) {
          const f = mkField(tok, map[key], { attr: 'content', head: true });
          f.segs.push({ cs: content.vs, ce: content.ve });
          f.parts.push({ t: 0 });
          f.text = content.value;
          if (key === 'description') metaDesc = content.value;
        }
      }
      if (VOID.has(tok.name) || tok.selfClose) {
        if (inMain && !excluded && tok.name === 'img') {
          const alt = attrValue(str, tok, 'alt');
          const src = attrValue(str, tok, 'src');
          if (alt && alt.value.trim()) {
            const f = mkField(tok, 'img.alt', { attr: 'alt', src: src ? src.value : '' });
            f.segs.push({ cs: alt.vs, ce: alt.ve });
            f.parts.push({ t: 0 });
            f.text = alt.value;
          } else if (src && src.value) {
            const f = mkField(tok, 'img.file', { attr: 'src', src: src.value });
            f.fileOnly = true;
          }
        }
        continue;
      }

      if (inMain && !excluded) {
        const prev = stack[stack.length - 1];
        const priceParent = prev && prev.name === 'p'
          && (attrValue(str, prev.tok, 'class') || { value: '' }).value.split(/\s+/).includes('amount');
        const isPricePart = priceParent && PRICE_INLINE.has(tok.name);

        if (BLOCK.has(tok.name) || isPricePart) {
          // HTML implied end tags that a browser also applies.
          if (tok.name === 'p') popTo('p');
          if (tok.name === 'li') popTo('li');
          if (tok.name === 'td' || tok.name === 'th') { popTo('td'); popTo('th'); }
          let sh = SHAPE_OF[tok.name] || tok.name;
          if (isPricePart) sh = tok.name === 'bdi' ? 'price.amount' : 'price.currency';
          else if (tok.name === 'p') {
            const cls = (attrValue(str, tok, 'class') || { value: '' }).value;
            const inDetails = stack.some((fr) => fr.name === 'details');
            if (cls.split(/\s+/).includes('amount')) sh = 'price.row';
            else if (cls.split(/\s+/).includes('lede')) sh = 'lede';
            else if (inDetails) sh = 'faq.a';
          }
          const f = mkField(tok, sh);
          frame.field = f;
          const parentField = nearestField();
          if (parentField) {
            const chip = { c: tok.name, cs: null, ce: null };
            f.chips.push(chip);
            parentField.parts.push({ c: tok.name, _chip: chip });
          }
          if (tok.name === 'h2') frame.sectionName = true;
        } else if (CHIP_TAGS.has(tok.name)) {
          const parentField = nearestField();
          if (parentField && !nearestChip()) {
            const chip = { c: tok.name, cs: null, ce: null };
            parentField.parts.push({ c: tok.name, _chip: chip });
            parentField.chips.push(chip);
            frame.chip = chip;
          } else if (nearestChip()) {
            frame.chip = nearestChip();
          }
          if (tok.name === 'a') {
            const cls = (attrValue(str, tok, 'class') || { value: '' }).value.split(/\s+/);
            if (cls.includes('btn')) {
              const label = mkField(tok, 'cta.label');
              frame.field = label;
              const href = attrValue(str, tok, 'href');
              if (href) {
                const h = mkField(tok, 'cta.href', { attr: 'href' });
                h.segs.push({ cs: href.vs, ce: href.ve });
                h.parts.push({ t: 0 });
                h.text = href.value;
              }
            }
          }
        }
      }

      stack.push(frame);
      continue;
    }

    if (tok.type === 'close') {
      if (tok.name === 'main') inMain = false;
      const idx = (() => {
        for (let i = stack.length - 1; i >= 0; i -= 1) if (stack[i].name === tok.name) return i;
        return -1;
      })();
      if (idx < 0) continue; // unbalanced closing tag: ignore, never repair
      const frame = stack[idx];
      for (let i = stack.length - 1; i >= idx; i -= 1) {
        const fr = stack[i];
        if (fr.chip && fr.chip.cs != null) fr.chip.ce = fr.chip.ce == null ? tok.s : fr.chip.ce;
        if (fr.field) finishField(fr.field, fr.tok);
      }
      stack.length = idx;
      if (frame.field && frame.sectionName) {
        const txt = frame.field.text;
        if (txt) {
          const id = (attrValue(str, frame.tok, 'id') || { value: '' }).value;
          sections.push({ n: txt, id });
          curSection = sections.length - 1;
          frame.field.sec = curSection;
          frame.field.ord = 0;
        }
      }
      continue;
    }
  }

  function finishField(f, tok) {
    if (f.done) return;
    f.done = true;
    const bits = [];
    for (const p of f.parts) {
      if (p.t != null) bits.push(norm(str.slice(f.segs[p.t].cs, f.segs[p.t].ce)));
      else if (p.w != null) bits.push(' ');
      else if (p.c != null && p._chip && p._chip.cs != null) bits.push(norm(str.slice(p._chip.cs, p._chip.ce)));
    }
    f.text = norm(bits.join(' '));
    for (const p of f.parts) delete p._chip;
  }

  // header fields: <title> and the JSON-LD mirrors of the title and description
  const headFields = [];
  const addHead = (sh, s, e, text) => {
    if (str.slice(s, e) !== text) return null;
    const f = { sh, tag: 'head', sec: -1, ord: 0, segs: [{ cs: s, ce: e }], parts: [{ t: 0 }], text, chips: [], done: true };
    headFields.push(f);
    return f;
  };
  if (headTitle) addHead('title', headTitle.s, headTitle.e, headTitle.text.trim());
  if (ldJson) {
    const re = /"(name|headline|description)"\s*:\s*"((?:[^"\\]|\\.)*)"/g;
    let m;
    const seen = new Set();
    while ((m = re.exec(ldJson.text))) {
      const key = m[1];
      const rawVal = m[2];
      if (rawVal.includes('\\')) continue; // never touch an escaped value
      // m[0] is `"key":"value"`: the value's opening quote is the first quote
      // after the key's closing quote.
      const keyEnd = m[0].indexOf('"', 1);
      const valQuote = m[0].indexOf('"', keyEnd + 1);
      if (valQuote < 0) continue;
      const valStart = ldJson.s + m.index + valQuote + 1;
      const valEnd = valStart + rawVal.length;
      if (ldJson.text.slice(m.index + valQuote + 1, m.index + valQuote + 1 + rawVal.length) !== rawVal) continue;
      const isTitle = headTitle && rawVal === headTitle.text.trim();
      const isDesc = metaDesc && rawVal === metaDesc;
      let sh = null;
      if ((key === 'name' || key === 'headline') && isTitle) sh = 'ld.name';
      else if (key === 'description' && isDesc) sh = 'ld.description';
      if (!sh) continue;
      const k = sh + ':' + valStart;
      if (seen.has(k)) continue;
      seen.add(k);
      addHead(sh, valStart, valEnd, rawVal);
    }
  }

  const out = headFields.concat(fields).filter((f) => {
    if (f.fileOnly) return true;
    if (!f.segs.length) return false;
    return f.segs.some((sg) => str.slice(sg.cs, sg.ce).trim().length > 0);
  });
  return { fields: out, sections, stats: { tokens: toks.length } };
}

/** Convert a field's char spans into the compact manifest entry. */
export async function serializeField(str, bytes, byteMap, f, hash) {
  const segs = [];
  for (const sg of f.segs) {
    const s = byteMap[sg.cs];
    const e = byteMap[sg.ce];
    segs.push({ s, e, h: await hash(bytes.subarray(s, e)) });
  }
  const parts = [];
  for (const p of f.parts) {
    if (p.t != null) parts.push({ t: p.t });
    else if (p.w != null) parts.push({ w: p.w });
    else if (p.c != null) parts.push({ c: p.c, x: '' });
  }
  // chip text, in order
  let ci = 0;
  for (let i = 0; i < f.parts.length; i += 1) {
    const p = f.parts[i];
    if (p.c != null) {
      const chip = f.chips[ci];
      ci += 1;
      if (chip && chip.cs != null) parts[i].x = norm(str.slice(chip.cs, chip.ce)).slice(0, 120);
    }
  }
  const entry = {
    k: f.sh + '@' + f.sec + '.' + f.ord,
    sh: f.sh,
    sec: f.sec,
    tag: f.tag,
    segs,
    parts,
    x: (f.text || '').slice(0, 200),
  };
  if (f.attr) entry.attr = f.attr;
  if (f.src) entry.src = f.src;
  return entry;
}

/* ---------- byte splicing ---------- */

/** Replace exact byte spans. edits: [{s, e, data: Uint8Array}] (any order). */
export function spliceBytes(bytes, edits) {
  const sorted = [...edits].sort((a, b) => a.s - b.s);
  let outLen = bytes.length;
  for (const ed of sorted) outLen += ed.data.length - (ed.e - ed.s);
  const out = new Uint8Array(outLen);
  let src = 0;
  let dst = 0;
  for (const ed of sorted) {
    if (ed.s < src) throw new Error('overlapping edit');
    const n = ed.s - src;
    out.set(bytes.subarray(src, ed.s), dst);
    dst += n;
    out.set(ed.data, dst);
    dst += ed.data.length;
    src = ed.e;
  }
  out.set(bytes.subarray(src), dst);
  return out;
}

export const enc = (s) => new TextEncoder().encode(s);
export const dec = (b) => new TextDecoder('utf-8').decode(b);

/** The git blob sha1 of a byte array, as 40 hex characters. */
export async function gitBlobSha(bytes) {
  const header = enc('blob ' + bytes.length + '\u0000');
  const buf = new Uint8Array(header.length + bytes.length);
  buf.set(header, 0);
  buf.set(bytes, header.length);
  return toHex(await crypto.subtle.digest('SHA-1', buf));
}

export async function sha256Hex(bytes) {
  return (await toHex(await crypto.subtle.digest('SHA-256', bytes))).slice(0, 16);
}

export function toHex(buf) {
  const b = new Uint8Array(buf);
  let s = '';
  for (let i = 0; i < b.length; i += 1) s += b[i].toString(16).padStart(2, '0');
  return s;
}

export function b64encode(bytes) {
  let s = '';
  const chunk = 0x8000;
  for (let i = 0; i < bytes.length; i += chunk) {
    s += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
  }
  return btoa(s);
}

export function b64decode(str) {
  const clean = str.replace(/\s+/g, '');
  const bin = atob(clean);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i += 1) out[i] = bin.charCodeAt(i);
  return out;
}
