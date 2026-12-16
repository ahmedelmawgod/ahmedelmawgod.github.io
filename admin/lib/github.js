/* github.js — the only network client the dashboard has.
   Every request goes to https://api.github.com and nowhere else. */

const API = 'https://api.github.com';

export class GhError extends Error {
  constructor(status, body, headers) {
    super((body && body.message) || 'HTTP ' + status);
    this.status = status;
    this.body = body || {};
    this.headers = headers;
  }
  get rateLimited() {
    return this.status === 403 && this.headers && this.headers.get('x-ratelimit-remaining') === '0';
  }
  get kind() {
    if (this.rateLimited) return 'rate';
    if (this.status === 401) return 'auth';
    if (this.status === 403) return 'forbidden';
    if (this.status === 404) return 'missing';
    if (this.status === 409 || this.status === 422) return 'conflict';
    return 'other';
  }
}

let token = null;
export function setToken(t) { token = t || null; }
export function hasToken() { return !!token; }

async function req(path, { method = 'GET', body } = {}) {
  const headers = {
    Accept: 'application/vnd.github+json',
    'X-GitHub-Api-Version': '2022-11-28',
  };
  if (token) headers.Authorization = 'Bearer ' + token;
  let res;
  try {
    res = await fetch(API + path, {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: 'no-store',
      credentials: 'omit',
      referrerPolicy: 'no-referrer',
    });
  } catch (e) {
    throw new GhError(0, { message: 'network' }, null);
  }
  if (!res.ok) {
    let j = null;
    try { j = await res.json(); } catch { /* not json */ }
    throw new GhError(res.status, j, res.headers);
  }
  if (res.status === 204) return null;
  return res.json();
}

const encPath = (p) => p.split('/').map(encodeURIComponent).join('/');

export function repoPath(repo, sub) {
  return `/repos/${encodeURIComponent(repo.owner)}/${encodeURIComponent(repo.repo)}${sub}`;
}

/** Repo metadata + the token's own permissions on it. */
export async function getRepo(repo) {
  const r = await req(repoPath(repo, ''));
  return {
    default_branch: r.default_branch,
    permissions: r.permissions || {},
    private: r.private,
    pushed_at: r.pushed_at,
    html_url: r.html_url,
  };
}

export async function getRef(repo, branch) {
  const r = await req(repoPath(repo, '/git/ref/heads/' + encodeURIComponent(branch)));
  return { sha: r.object.sha, type: r.object.type };
}

export async function getCommit(repo, sha) {
  const r = await req(repoPath(repo, '/git/commits/' + sha));
  return { sha: r.sha, tree: r.tree.sha, message: r.message, parents: r.parents.map((p) => p.sha) };
}

/** One file's blob sha and bytes at a ref. */
export async function getFile(repo, path, ref) {
  const r = await req(repoPath(repo, '/contents/' + encPath(path) + '?ref=' + encodeURIComponent(ref)));
  if (Array.isArray(r)) throw new GhError(422, { message: 'path is a directory' }, null);
  const bin = atob((r.content || '').replace(/\s+/g, ''));
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i += 1) bytes[i] = bin.charCodeAt(i);
  return { sha: r.sha, bytes, size: r.size };
}

export async function createBlob(repo, bytes) {
  const b64 = toB64(bytes);
  const r = await req(repoPath(repo, '/git/blobs'), { method: 'POST', body: { content: b64, encoding: 'base64' } });
  return r.sha;
}

export async function createTree(repo, baseTree, entries) {
  const r = await req(repoPath(repo, '/git/trees'), {
    method: 'POST',
    body: { base_tree: baseTree, tree: entries },
  });
  return r.sha;
}

export async function createCommit(repo, message, tree, parents) {
  const r = await req(repoPath(repo, '/git/commits'), {
    method: 'POST',
    body: { message, tree, parents },
  });
  return r.sha;
}

export async function updateRef(repo, branch, sha) {
  const r = await req(repoPath(repo, '/git/refs/heads/' + encodeURIComponent(branch)), {
    method: 'PATCH',
    body: { sha, force: false },
  });
  return r.object.sha;
}

/** Latest Pages build, when the token is allowed to read it. */
export async function latestPagesBuild(repo) {
  const r = await req(repoPath(repo, '/pages/builds/latest'));
  return { status: r.status, commit: r.commit, updated_at: r.updated_at, url: r.url };
}

function toB64(bytes) {
  let s = '';
  const chunk = 0x8000;
  for (let i = 0; i < bytes.length; i += chunk) {
    s += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
  }
  return btoa(s);
}
