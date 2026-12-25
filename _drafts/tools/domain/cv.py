"""Change the address in both CV PDFs, as text and as a link. python3 cv.py <site repo>   (needs pymupdf; DejaVu Sans for the Arabic file)"""
import sys, os, pymupdf
OLD, NEW = 'ahmedelmawgod.github.io', 'ahmedelmawgod.com'; root = sys.argv[1]
def cut(p, r):
    p.add_redact_annot(r, fill=False); p.apply_redactions(images=0, graphics=1 if p.get_links() else 0)
f = root + '/assets/cv/ahmed-elmawgod-cv-en.pdf'; d = pymupdf.open(f); p = d[0]
LI = 'linkedin.com/in/ahmedelmawgod'; col = (0x1f/255, 0x3a/255, 0x5f/255); z = 9.5
a, b = p.search_for(LI)[0], p.search_for(OLD)[0]; base = 103.4
for s in p.get_text('dict')['blocks']:
    for l in s.get('lines', []):
        for q in l['spans']:
            if OLD in q['text']: base = q['origin'][1]
for k in p.get_links():
    if 'linkedin' in k.get('uri', '') or OLD in k.get('uri', ''): p.delete_link(k)
cut(p, pymupdf.Rect(a.x0 - 1, a.y0 + 1.5, b.x1 + 1, b.y1 + .5))
w = lambda t: pymupdf.get_text_length(t, 'helv', z)
x = (p.rect.width - w(LI + ' | ' + NEW)) / 2
for t, u in ((LI, 'https://' + LI), (' | ', None), (NEW, 'https://' + NEW)):
    p.insert_text((x, base), t, fontname='helv', fontsize=z, color=col if u else (0, 0, 0))
    if u:
        p.draw_line((x, base + 1.2), (x + w(t), base + 1.2), color=col, width=.5)
        p.insert_link(dict(kind=pymupdf.LINK_URI, uri=u, **{'from': pymupdf.Rect(x, base - 8, x + w(t), base + 3)}))
    x += w(t)
d.save(f + '.tmp', garbage=3, deflate=True); d.close(); os.replace(f + '.tmp', f)
f = root + '/assets/cv/ahmed-elmawgod-cv-ar.pdf'; d = pymupdf.open(f); p = d[0]
r = pymupdf.Rect(); [r.include_rect(q) for q in p.search_for(OLD)]; o = [q for q in p.search_for('github')][0]
base = [q['origin'][1] for s in p.get_text('dict')['blocks'] for l in s.get('lines', []) for q in l['spans'] if 'github' in q['text']][0]
z = 8.4376; font = pymupdf.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
p.add_redact_annot(pymupdf.Rect(r.x0 - 1, o.y0 + 1, r.x1 + .3, o.y1 - .5), fill=False); p.apply_redactions(images=0, graphics=0)
tw = pymupdf.TextWriter(p.rect, color=(0x4b/255, 0x5b/255, 0x66/255)); tw.append((r.x1 - font.text_length(NEW, z), base), NEW, font=font, fontsize=z); tw.write_text(p)
d.subset_fonts(); d.save(f + '.tmp', garbage=3, deflate=True); d.close(); os.replace(f + '.tmp', f)
for l in ('en', 'ar'):
    t = pymupdf.open(f'{root}/assets/cv/ahmed-elmawgod-cv-{l}.pdf')[0]; s = t.get_text(); print(l, 'old left:', OLD in s, '| new:', NEW in s, '| links:', [k.get('uri') for k in t.get_links()])
