/* vault.js — قفل التوكن.

   اللي بيتحفظ على الجهاز (localStorage، مفتاح واحد):
     اليوزر اللي اختاره، ملح عشوائي، IV عشوائي، والتوكن مشفّر.
   مفيش توكن خام، ومفيش كلمة سر، ومفيش أي حاجة بتتبعت لأي مكان.

   المفتاح بيتولّد من اليوزر + كلمة السر مع بعض بـ PBKDF2-SHA256، والتشفير AES-GCM.
   يعني اليوزر مش زينة: من غيره المفتاح مش هيتولّد صح والتوكن مش هيفتح.
   التوكن المفكوك عايش في الذاكرة بس، وبيمسح أول ما تقفل الصفحة أو تدوس «اقفل». */

const K_VAULT = 'dash.vault.v1';
const K_ATTEMPTS = 'dash.lock.attempts.v1';
const K_LEGACY = 'dash.token.v1'; // النسخة القديمة كانت بتخزّن التوكن خام — بنمسحه

const KDF = { hash: 'SHA-256', iters: 600000, saltBytes: 16 };
const CIPHER = { name: 'AES-GCM', ivBytes: 12, tagBits: 128 };

export const MAX_ATTEMPTS = 5;
export const COOLDOWN_MS = 30000;

const enc = new TextEncoder();
const dec = new TextDecoder();

export class VaultError extends Error {
  constructor(code, message) {
    super(message || code);
    this.code = code;
  }
}

/* ---------- base64 <-> bytes ---------- */

function toB64(bytes) {
  let s = '';
  for (let i = 0; i < bytes.length; i += 1) s += String.fromCharCode(bytes[i]);
  return btoa(s);
}

function fromB64(str) {
  const s = atob(str);
  const out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i += 1) out[i] = s.charCodeAt(i);
  return out;
}

/* ---------- the stored blob ---------- */

const normUser = (u) => String(u == null ? '' : u).trim().toLowerCase();

function readMeta() {
  try {
    const raw = localStorage.getItem(K_VAULT);
    if (!raw) return null;
    const m = JSON.parse(raw);
    if (!m || m.v !== 1 || !m.salt || !m.iv || !m.ct || !m.user) return null;
    return m;
  } catch {
    return null;
  }
}

function writeMeta(m) {
  localStorage.setItem(K_VAULT, JSON.stringify(m));
}

let session = ''; // التوكن في الذاكرة بس — مفيش أي كتابة ليه على الجهاز

export function has() {
  return !!readMeta();
}

export function meta() {
  const m = readMeta();
  return m ? { user: m.user, iters: m.iters, created: m.created || 0 } : null;
}

export function isUnlocked() {
  return !!session;
}

export function token() {
  return session;
}

export function lock() {
  session = '';
}

export function clearLegacyToken() {
  try {
    localStorage.removeItem(K_LEGACY);
  } catch {
    /* private mode: nothing to clean */
  }
}

/* ---------- attempts (تذكير، مش حماية: الحماية الحقيقية هي التشفير) ---------- */

function readAttempts() {
  try {
    const v = JSON.parse(localStorage.getItem(K_ATTEMPTS) || '{}');
    return { n: v && v.n > 0 ? v.n : 0, until: v && v.until > 0 ? v.until : 0 };
  } catch {
    return { n: 0, until: 0 };
  }
}

function writeAttempts(a) {
  try {
    localStorage.setItem(K_ATTEMPTS, JSON.stringify(a));
  } catch {
    /* ignore */
  }
}

export function attempts() {
  return readAttempts();
}

export function noteFailure() {
  const a = readAttempts();
  const n = a.n + 1;
  const until = n % MAX_ATTEMPTS === 0 ? Date.now() + COOLDOWN_MS : 0;
  const next = { n, until };
  writeAttempts(next);
  return next;
}

export function resetAttempts() {
  try {
    localStorage.removeItem(K_ATTEMPTS);
  } catch {
    /* ignore */
  }
}

/* ---------- crypto ---------- */

function subtle() {
  if (!window.crypto || !window.crypto.subtle) {
    throw new VaultError('insecure', 'المتصفح ده مش بيسمح بالتشفير على الصفحة دي، فمش هنقدر نفتح اللوحة.');
  }
  return window.crypto.subtle;
}

async function deriveKey(user, pass, salt, iters) {
  const s = subtle();
  const material = await s.importKey(
    'raw',
    enc.encode(normUser(user) + '\u0000' + String(pass == null ? '' : pass)),
    'PBKDF2',
    false,
    ['deriveKey'],
  );
  return s.deriveKey(
    { name: 'PBKDF2', salt, iterations: iters, hash: KDF.hash },
    material,
    { name: 'AES-GCM', length: 256 },
    false,
    ['encrypt', 'decrypt'],
  );
}

async function seal(user, pass, tok, iters) {
  const s = subtle();
  const salt = crypto.getRandomValues(new Uint8Array(KDF.saltBytes));
  const iv = crypto.getRandomValues(new Uint8Array(CIPHER.ivBytes));
  const key = await deriveKey(user, pass, salt, iters);
  const ct = await s.encrypt(
    { name: CIPHER.name, iv, tagLength: CIPHER.tagBits, additionalData: enc.encode(normUser(user)) },
    key,
    enc.encode(tok),
  );
  return {
    v: 1,
    user: String(user).trim(),
    kdf: 'PBKDF2-' + KDF.hash,
    iters,
    alg: CIPHER.name,
    salt: toB64(salt),
    iv: toB64(iv),
    ct: toB64(new Uint8Array(ct)),
    created: Date.now(),
  };
}

/* ---------- the public flow ---------- */

export async function create(user, pass, tok) {
  const u = String(user || '').trim();
  const p = String(pass || '');
  const t = String(tok || '').trim();
  if (u.length < 3) throw new VaultError('user', 'اليوزر لازم ٣ حروف على الأقل.');
  if (p.length < 8) throw new VaultError('pass', 'كلمة السر لازم ٨ حروف على الأقل.');
  if (t.length < 20) throw new VaultError('token', 'التوكن شكله ناقص. الصق التوكن كامل من جيت هاب.');
  const m = await seal(u, p, t, KDF.iters);
  writeMeta(m);
  session = t;
  resetAttempts();
  return meta();
}

export async function unlock(user, pass) {
  const m = readMeta();
  if (!m) throw new VaultError('novault', 'مفيش توكن محفوظ على الجهاز ده.');
  let plain;
  try {
    const s = subtle();
    const key = await deriveKey(user, pass, fromB64(m.salt), m.iters || KDF.iters);
    const buf = await s.decrypt(
      { name: CIPHER.name, iv: fromB64(m.iv), tagLength: CIPHER.tagBits, additionalData: enc.encode(normUser(user)) },
      key,
      fromB64(m.ct),
    );
    plain = dec.decode(buf);
  } catch (e) {
    if (e instanceof VaultError) throw e;
    // wrong username, wrong password, or a damaged blob: one answer for all of them
    throw new VaultError('bad', 'اليوزر أو كلمة السر غلط.');
  }
  if (!plain) throw new VaultError('bad', 'اليوزر أو كلمة السر غلط.');
  session = plain;
  resetAttempts();
  return plain;
}

export async function rekey(user, pass) {
  if (!session) throw new VaultError('locked', 'اللوحة مقفولة. افتحها الأول.');
  const u = String(user || '').trim();
  const p = String(pass || '');
  if (u.length < 3) throw new VaultError('user', 'اليوزر لازم ٣ حروف على الأقل.');
  if (p.length < 8) throw new VaultError('pass', 'كلمة السر لازم ٨ حروف على الأقل.');
  const m = await seal(u, p, session, KDF.iters);
  writeMeta(m);
  resetAttempts();
  return meta();
}

export function wipe() {
  try {
    localStorage.removeItem(K_VAULT);
  } catch {
    /* ignore */
  }
  session = '';
  resetAttempts();
}
