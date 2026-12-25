"""Move the site to its own domain. Rerunnable: always run it on a fresh copy of main.

  python3 move_domain.py <site repo> [--sitemap]      text, robots.txt, llms.txt, CNAME
  python3 move_domain.py --drafts <drafts repo>       BASE in the draft tools and any absolute link in a spec

--sitemap also changes sitemap.xml, sitemap-index.xml and sitemap.html. They are Instinct's files, so it is off
by default: use it on the day of the switch only, after telling her in the shared sheet.
The repository keeps its name (ahmedelmawgod.github.io), so repository names in admin/ are left alone.
"""
import os, re, subprocess, sys
OLD, NEW = 'ahmedelmawgod.github.io', 'ahmedelmawgod.com'
SITEMAPS = {'sitemap.xml', 'sitemap-index.xml', 'sitemap.html'}
TEXT = ('.html', '.txt', '.xml', '.css', '.js', '.mjs', '.md', '.json', '.webmanifest', '.py')
URL = re.compile(rf'(https?://){re.escape(OLD)}(?![\w.-])')
BARE = re.compile(rf'(?<![\w./@-]){re.escape(OLD)}(?![\w-])')          # the address printed as text (cv pages, css comment)

args = sys.argv[1:]; flags = {a for a in args if a.startswith('--')}
root = [a for a in args if not a.startswith('--')][0]
files = subprocess.run(['git', '-C', root, 'ls-files', '-z'], capture_output=True, text=True, check=True).stdout.split('\0')
changed = left = 0
for f in filter(None, files):
    if not f.endswith(TEXT): continue
    if '--drafts' in flags:
        if not f.startswith('_drafts/') or f.startswith('_drafts/tools/domain/'): continue
    elif f.startswith('admin/manifest/'): continue                      # rebuilt by the GitHub workflow after the merge
    if os.path.basename(f) in SITEMAPS and '--sitemap' not in flags: continue
    p = os.path.join(root, f); s = open(p, encoding='utf-8', newline='').read()
    t = URL.sub(rf'\g<1>{NEW}', s)
    if '--drafts' in flags: t = t.replace(f"u.netloc!='{OLD}'", f"u.netloc!='{NEW}'")
    elif not f.startswith('admin/'): t = BARE.sub(NEW, t)
    if t != s:
        open(p, 'w', encoding='utf-8', newline='').write(t); changed += 1
if '--drafts' not in flags:
    open(os.path.join(root, 'CNAME'), 'w').write(NEW + '\n')
print(f'changed {changed} files')
