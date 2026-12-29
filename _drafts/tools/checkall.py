#!/usr/bin/env python3
"""checkall.py <spec> ...  Build specs in a throwaway worktree of main and check them (JSON-LD, links, overflow, broken images).
Links to earlier-numbered drafts are allowed. Prints only problems, then CHECKED n.
Check only new specs. For more than 3, run shards in parallel: SHARD=1 checkall.py a b & SHARD=2 checkall.py c d & wait"""
import sys, os, re, json, subprocess as sp, importlib.util, glob, time
S = os.environ.get('WORK', '/tmp/claude-0/s/123096095789/scratchpad'); R = os.environ.get('SITE_REPO', '/home/user/ahmedelmawgod.github.io'); N = int(os.environ.get('SHARD', '0')); V = S + (f'/vt{N}' if N else '/vt'); PORT = str(8810 + N); T = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
def sh(c, **k): return sp.run(c, shell=True, capture_output=True, text=True, **k)
def load(p):
    s = importlib.util.spec_from_file_location('s', p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SPEC
if not N: sh('git fetch -q origin main', cwd=R)
if not os.path.isdir(V): sh(f'git worktree add -q --detach {V} origin/main', cwd=R)
sh('git reset -q --hard && git clean -qfd && git checkout -q --detach origin/main', cwd=V)
os.makedirs(S + '/gen', exist_ok=True)
specs = [os.path.abspath(p) for p in sys.argv[1:]]
order = {load(p)['slug']: int(os.path.basename(p)[:2]) for p in glob.glob(T + '/../specs/*.py')}
srv = sp.Popen([sys.executable, '-m', 'http.server', PORT], cwd=V, stdout=sp.DEVNULL, stderr=sp.DEVNULL)
pages = []; bad = 0
try:
    for p in specs:
        r = sh(f'python3 {T}/gen.py {p}', env={**os.environ, 'SITE_REPO': V, 'PYTHONDONTWRITEBYTECODE': '1'}); slug = load(p)['slug']; nn = int(os.path.basename(p)[:2])
        if r.returncode: print('GEN FAIL', slug, r.stderr[-400:]); bad += 1; continue
        for u in (f'/articles/{slug}/', f'/ar/articles/{slug}/'):
            pages.append(u); s = open(V + u + 'index.html', encoding='utf-8').read()
            for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(b)
            for h in sorted(set(re.findall(r'href="(/[^"#?]*)', s))):
                if os.path.exists(V + h): continue
                m = re.fullmatch(r'(?:/ar)?(?:/articles)?/([a-z0-9-]+)/', h)
                if m and order.get(m.group(1), 999) < nn: continue
                print('BROKEN', u, h); bad += 1
            ids = re.findall(r' id="([^"]+)"', s); dup = {i for i in ids if ids.count(i) > 1}
            if dup: print('DUP ID', u, dup); bad += 1
    J = f'{S}/render{PORT}.js'; open(J, 'w').write(open(T + '/render.js').read().replace('8765', PORT))
    allp = pages + ['/articles/', '/ar/articles/']  # two browsers at once
    for q in [sp.Popen(['node', J, *allp[k::2]], cwd=S, stdout=sp.PIPE, stderr=sp.STDOUT, text=True) for k in (0, 1)]:
        x = q.communicate()[0].strip()
        if x: print(x); bad += 1
finally: srv.terminate()
print('CHECKED', len(specs), 'problems', bad)
