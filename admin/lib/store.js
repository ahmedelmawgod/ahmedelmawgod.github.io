/* store.js — localStorage only. No cookies, no service worker, no IndexedDB.
   The token lives under one key and is never rendered back into the page. */

const K_TOKEN = 'dash.token.v1';
const K_DRAFT = 'dash.drafts.v1';
const K_HIST = 'dash.history.v1';
const K_CACHE = 'dash.cache.v1';

function read(key, fallback) {
  try {
    const v = localStorage.getItem(key);
    return v ? JSON.parse(v) : fallback;
  } catch {
    return fallback;
  }
}
function write(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
    return true;
  } catch {
    return false;
  }
}

/* ---------- token ---------- */

export const token = {
  get() { return localStorage.getItem(K_TOKEN) || ''; },
  set(v) { localStorage.setItem(K_TOKEN, v); },
  clear() { localStorage.removeItem(K_TOKEN); },
  has() { return !!localStorage.getItem(K_TOKEN); },
};

/* ---------- drafts: pageId -> { fields: {key: {segs: [text]}}, baseSha, ts } ---------- */

export const drafts = {
  all() { return read(K_DRAFT, {}); },
  get(pageId) { return read(K_DRAFT, {})[pageId] || null; },
  set(pageId, value) {
    const all = read(K_DRAFT, {});
    if (!value || !value.fields || !Object.keys(value.fields).length) delete all[pageId];
    else all[pageId] = { ...value, ts: Date.now() };
    write(K_DRAFT, all);
  },
  clear(pageId) {
    const all = read(K_DRAFT, {});
    delete all[pageId];
    write(K_DRAFT, all);
  },
  count() {
    const all = read(K_DRAFT, {});
    return Object.keys(all).filter((k) => all[k] && all[k].fields && Object.keys(all[k].fields).length).length;
  },
};

/* ---------- publish history, newest first, capped at 50 ---------- */

export const history = {
  all() { return read(K_HIST, []); },
  add(entry) {
    const list = read(K_HIST, []);
    list.unshift(entry);
    while (list.length > 50) list.pop();
    write(K_HIST, list);
    return list;
  },
  clear() { localStorage.removeItem(K_HIST); },
};

/* ---------- response cache (keeps read-only browsing inside the rate limit) ---------- */

export const cache = {
  get(key) {
    const all = read(K_CACHE, {});
    return all[key] || null;
  },
  set(key, value) {
    const all = read(K_CACHE, {});
    all[key] = value;
    const keys = Object.keys(all);
    if (keys.length > 120) {
      // drop the oldest half by insertion order
      for (const k of keys.slice(0, keys.length - 90)) delete all[k];
    }
    write(K_CACHE, all);
  },
  clear() { localStorage.removeItem(K_CACHE); },
};

export const settings = {
  get(key, fallback) { return read('dash.set.' + key, fallback); },
  set(key, value) { write('dash.set.' + key, value); },
};
