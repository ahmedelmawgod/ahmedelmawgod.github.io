"""Redraw the address printed on the case-study, home and default share cards. python3 cards.py <site repo> [out dir for a contact sheet]
Finds the old address by its place on the card, measures its size, and draws the new one in the same font, size and colour."""
import glob, json, os, subprocess, sys, tempfile, base64, io
import numpy as np
from PIL import Image
root = os.path.abspath(sys.argv[1]); OLD, NEW = 'ahmedelmawgod.github.io', 'ahmedelmawgod.com'
jobs = []
for f in sorted(glob.glob(root + '/assets/img/case-*') + glob.glob(root + '/assets/img/home-*-20*.png') + glob.glob(root + '/assets/og-image*.png')):
    n = os.path.basename(f); im = Image.open(f).convert('RGB')
    if im.size != (1200, 630): continue
    ar = '-ar' in n
    # (rows to look in, columns to look in, weight, edge that stays put)
    if n.startswith('case-studies'): rows, cols, w = (555, 590), ((60, 330) if ar else (860, 1140)), 600
    elif n.startswith('case-'):      rows, cols, w = (594, 622), ((850, 1140) if ar else (60, 330)), 400
    elif n.startswith('home-'):      rows, cols, w = (545, 572), ((860, 1140) if ar else (60, 330)), 700
    else:                            rows, cols, w = ((553, 582) if '2026' in n else (560, 600)), (60, 420), 600
    side = 'right' if cols[0] > 600 else 'left'
    a = np.asarray(im).astype(int); bg = a[rows[0], cols[0]]; box = a[rows[0]:rows[1], cols[0]:cols[1]]
    d = abs(box - bg).sum(2); m = d > 60; ys, xs = np.where(m)
    y, x = np.unravel_index(d.argmax(), d.shape)
    jobs.append(dict(f=f, bg=[int(v) for v in bg], fg=[int(v) for v in box[y, x]], w=w, side=side,
                     x0=int(xs.min() + cols[0]), x1=int(xs.max() + cols[0] + 1), y0=int(ys.min() + rows[0]), y1=int(ys.max() + rows[0] + 1)))
js = r'''
const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const [jobsF,fontF]=process.argv.slice(2),jobs=JSON.parse(fs.readFileSync(jobsF));const b=await chromium.launch(),p=await b.newPage();
const font='data:font/woff2;base64,'+fs.readFileSync(fontF).toString('base64');
const out=await p.evaluate(async({jobs,font,OLD,NEW})=>{const ff=new FontFace('S3','url('+font+')',{weight:'200 900'});await ff.load();document.fonts.add(ff);
 return jobs.map(j=>{const c=document.createElement('canvas'),g=c.getContext('2d');const set=s=>g.font=j.w+' '+s+'px S3';
  set(100);let m=g.measureText(OLD);const size=100*(j.x1-j.x0)/(m.actualBoundingBoxLeft+m.actualBoundingBoxRight);
  c.width=j.x1-j.x0+12;c.height=j.y1-j.y0+12;g.fillStyle='rgb('+j.bg+')';g.fillRect(0,0,c.width,c.height);set(size);m=g.measureText(NEW);
  g.fillStyle='rgb('+j.fg+')';const w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight;
  g.fillText(NEW,(j.side==='left'?6:c.width-6-w)+m.actualBoundingBoxLeft,6+m.actualBoundingBoxAscent);return {size,png:c.toDataURL('image/png').split(',')[1]}})},{jobs,font,OLD:'%s',NEW:'%s'});
fs.writeFileSync(jobsF,JSON.stringify(out));await b.close()})()''' % (OLD, NEW)
with tempfile.TemporaryDirectory() as t:
    json.dump(jobs, open(t + '/j.json', 'w')); open(t + '/r.js', 'w').write(js)
    subprocess.run(['node', t + '/r.js', t + '/j.json', root + '/assets/fonts/source-sans-3-latin.woff2'], check=True)
    out = json.load(open(t + '/j.json'))
for j, o in zip(jobs, out):
    im = Image.open(j['f']).convert('RGB'); im.paste(Image.open(io.BytesIO(base64.b64decode(o['png']))).convert('RGB'), (j['x0'] - 6, j['y0'] - 6))
    im.save(j['f'], **(dict(quality=92, method=6) if j['f'].endswith('.webp') else dict(optimize=True)))
    print(os.path.basename(j['f']), f"{o['size']:.1f}px", j['side'], j['fg'])
