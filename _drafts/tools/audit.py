import os,re,json,sys,html
from html.parser import HTMLParser
from urllib.parse import urlparse,urljoin
root=sys.argv[1]; BASE="https://ahmedelmawgod.github.io"
pages={}
for d,_,fs in os.walk(root):
    if '/.git' in d: continue
    for f in fs:
        if f.endswith('.html'):
            p=os.path.join(d,f); rel=os.path.relpath(p,root)
            pages[rel]=open(p,encoding='utf-8',errors='replace').read()
def url_of(rel):
    u='/'+rel
    if u.endswith('index.html'): u=u[:-10]
    return BASE+u
def exists(path):
    path=path.split('#')[0].split('?')[0]
    if not path.startswith('/'): return True
    fp=os.path.join(root,path.lstrip('/'))
    if path.endswith('/'): return os.path.isfile(os.path.join(fp,'index.html'))
    return os.path.isfile(fp) or os.path.isfile(os.path.join(fp,'index.html')) or os.path.isfile(fp+'.html')
issues=[]; titles={}; descs={}
canon={}; hre={}
for rel,s in sorted(pages.items()):
    if rel.startswith('admin/') or re.match(r'google.*\.html',rel): continue
    me=url_of(rel)
    noindex=bool(re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex',s,re.I))
    t=re.findall(r'<title>(.*?)</title>',s,re.S)
    if len(t)!=1: issues.append((rel,f'title count {len(t)}'))
    else: titles.setdefault(t[0].strip(),[]).append(rel)
    if t and len(t[0])>65: issues.append((rel,f'long title {len(t[0])}'))
    d=re.findall(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)',s,re.I)
    if len(d)!=1: issues.append((rel,f'meta desc count {len(d)}'))
    else:
        descs.setdefault(d[0],[]).append(rel)
        if len(d[0])>165 or len(d[0])<70: issues.append((rel,f'desc len {len(d[0])}'))
    c=re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)',s,re.I)
    if len(c)!=1: issues.append((rel,f'canonical count {len(c)}'))
    elif c[0]!=me and not noindex: issues.append((rel,f'canonical {c[0]} != {me}'))
    canon[rel]=c[0] if c else None
    h1=len(re.findall(r'<h1[\s>]',s,re.I))
    if h1!=1: issues.append((rel,f'h1 count {h1}'))
    if not re.search(r'<html[^>]+lang=',s): issues.append((rel,'no html lang'))
    hl=dict((a,b) for b,a in re.findall(r'<link[^>]+rel=["\']alternate["\'][^>]+hreflang=["\']([^"\']+)["\'][^>]*href=["\']([^"\']+)',s,re.I)) 
    hl2=re.findall(r'<link[^>]+hreflang=["\']([^"\']+)["\'][^>]*href=["\']([^"\']+)',s,re.I)+[(b,a) for a,b in re.findall(r'<link[^>]+href=["\']([^"\']+)["\'][^>]*hreflang=["\']([^"\']+)',s,re.I)]
    hre[me]=dict(hl2); hre[me]['_noindex']=noindex
    for m in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>',s,re.S):
        try: json.loads(m)
        except Exception as e: issues.append((rel,f'bad JSON-LD: {e}'))
    for tag,attr,v in re.findall(r'<(a|link|img|script|source)\b[^>]*?\s(href|src)=["\']([^"\']+)',s,re.I):
        if v.startswith(('mailto:','tel:','javascript:','data:','#','whatsapp:')): continue
        full=urljoin(me,v); u=urlparse(full)
        if u.netloc!='ahmedelmawgod.github.io': continue
        if not exists(u.path): issues.append((rel,f'broken {tag} {v}'))
    for img in re.findall(r'<img\b[^>]*>',s,re.I):
        if 'alt=' not in img: issues.append((rel,'img without alt'))
# hreflang reciprocity
for me,h in hre.items():
    for lang,u in h.items():
        if lang.startswith('_'): continue
        if u==me or lang=='x-default': continue
        other=hre.get(u)
        if other is None: issues.append((me,f'hreflang {lang} -> {u} not a page'))
        elif me not in other.values(): issues.append((me,f'hreflang {lang} -> {u} not reciprocal'))
for t,l in titles.items():
    if len(l)>1: issues.append((','.join(l),f'dup title: {t[:60]}'))
for t,l in descs.items():
    if len(l)>1: issues.append((','.join(l),f'dup desc'))
sm=open(os.path.join(root,'sitemap.xml')).read()
locs=re.findall(r'<loc>([^<]+)</loc>',sm)
for l in locs:
    p=urlparse(l).path
    if not exists(p): issues.append(('sitemap.xml',f'loc missing file {l}'))
    if l in hre and hre[l]['_noindex']: issues.append(('sitemap.xml',f'noindex url in sitemap {l}'))
for me,h in hre.items():
    if not h['_noindex'] and me not in locs and '404' not in me: issues.append((me,'indexable page not in sitemap'))
import collections
dup=[l for l,c in collections.Counter(locs).items() if c>1]
for l in dup: issues.append(('sitemap.xml',f'dup loc {l}'))
print(len(pages),'pages', len(locs),'sitemap locs')
for r,i in issues: print(r,'|',i)
