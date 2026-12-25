#!/usr/bin/env python3
"""Compact source -> article specs.   python3 mk.py <source.txt> <specs dir>

=== NN ID slug YYYY-MM-DD            starts an article (several per file are fine)
@tools a b                          optional: SPEC['tools'] (see gen.py)
@en / @ar                           starts a language
title: (site name is appended)   desc:   h1:   card: line 1 | line 2   pill:   crumb:
lede:   ans:   about: a; b   rel: /url/ | title | sub (x3)   next: closing text
optional: og: (default h1), ogd: and cd: (default desc)
body:
## id | Heading      ### Heading      - bullet      1. numbered (a list that starts at 7. gets start=7)      plain line = paragraph
| a | b |            table rows (first row = header)      ``` ... ``` code block
faq:
? question
> answer
Inline: **bold**, `code`, [text](/url/). In Arabic, internal links get /ar, Latin runs get <bdi>,
and U+2060 goes between a closing tag and Arabic punctuation."""
import re, sys, html, pprint, datetime as dt
W = '\u2060'
AR_M = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر']
TOK = (r"(?:[A-Za-z][A-Za-z\-]*=\"[A-Za-z0-9 _\-]+\""          # rel="ugc sponsored"
       r"|\d{1,3}(?:,\d{3})+(?:\.\d+)?%?"                       # 6,000 (one run, or it shows as 000,6)
       r"|[A-Za-z0-9](?:[A-Za-z0-9./&'’_:@#%+=\-–]*[A-Za-z0-9%+])?)")
LAT = re.compile(rf"[+\-]?{TOK}(?: (?:[&\-–|›] )?{TOK})*")   # "Click - Just Links" stays one left-to-right run
PRE = ('<pre style="direction:ltr;text-align:left;background:#F4F6F8;border:1px solid #DDE3EA;border-radius:12px;padding:14px;overflow-x:auto;'
       'font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;line-height:1.7">')

def inline(t, ar):
    keep = []
    def hold(s): keep.append(s); return f'\x00{len(keep)-1}\x01'
    def code(m):
        c = html.escape(m.group(1), quote=False)
        st = ' style="word-break:break-all"' if len(c) > 22 else ' style="white-space:nowrap"' if re.search(r'[-/ ]', c) else ''
        return hold(f'<code{" dir=" + chr(34) + "ltr" + chr(34) if ar else ""}{st}>{c}</code>')
    t = re.sub(r'`([^`]+)`', code, t)
    def link(m):
        u = m.group(2)
        if ar and u.startswith('/') and not u.startswith('/ar/'): u = '/ar' + u
        return hold(f'<a href="{u}">') + m.group(1) + hold('</a>')
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, t)
    t = re.sub(r'\*\*(.+?)\*\*', lambda m: hold('<strong>') + m.group(1) + hold('</strong>'), t)
    if ar:
        t = ''.join(p if i % 2 else LAT.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', p) for i, p in enumerate(re.split(r'(\x00\d+\x01)', t)))
    else:
        t = re.sub(r'&(?!\w+;|#)', '&amp;', t)
    t = re.sub(r'\x00(\d+)\x01', lambda m: keep[int(m.group(1))], t)
    if ar: t = re.sub(r'(</(?:bdi|a|strong|code)>)(?=[،.؛؟:!)»])', r'\1' + W, t)
    return t

def body(lines, ar):
    d = ' dir="rtl"' if ar else ''; out = []; i = 0; I = lambda s: inline(s, ar)
    while i < len(lines):
        l = lines[i].rstrip()
        if not l.strip(): i += 1; continue
        if l.startswith('```'):
            j = i + 1
            while not lines[j].startswith('```'): j += 1
            code = '\n'.join(lines[i+1:j])
            if re.search('[\u0600-\u06ff]', code) and not re.search('[<{=]', code):     # an Arabic message or template, not code
                out.append(PRE.replace('direction:ltr;text-align:left', 'direction:rtl;text-align:right;white-space:pre-wrap').replace(
                    'font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px', 'font-family:inherit;font-size:15px')
                    + re.sub(r'\[[A-Za-z][^\]]*\]', lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', html.escape(code, quote=False)) + '</pre>')
            else: out.append(PRE + html.escape(code, quote=False) + '</pre>')
            i = j + 1; continue
        if l.startswith('### '): out.append(f'<h3{d}>{I(l[4:])}</h3>'); i += 1; continue
        if l.startswith('## '):
            a, h = l[3:].split('|', 1); out.append(f'\n        <h2 id="{a.strip()}"{d}>{I(h.strip())}</h2>'); i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            n = len(rows[0]); st = f' style="min-width:{ {2: 440, 3: 560}.get(n, 680)}px"'
            wr = ' style="white-space:normal"' if ar else ''
            t = f'<div class="ex-scroll"><table class="stat-table"{st}>\n          <thead><tr>' + ''.join(f'<th{d} scope="col">{I(c)}</th>' for c in rows[0]) + '</tr></thead>\n          <tbody>'
            for r in rows[1:]:
                assert len(r) == n, r
                t += f'\n            <tr><th{d} scope="row"{wr}>{I(r[0])}</th>' + ''.join(f'<td{d}>{I(c)}</td>' for c in r[1:]) + '</tr>'
            out.append(t + '\n          </tbody>\n        </table></div>'); continue
        m = re.match(r'(- |\d+\. )', l)
        if m:
            tag = 'ul' if l.startswith('- ') else 'ol'; pat = r'- ' if tag == 'ul' else r'\d+\. '; items = []
            while i < len(lines) and re.match(pat, lines[i]):
                items.append(f'\n          <li{d}>{I(re.sub("^" + pat, "", lines[i].strip()))}</li>'); i += 1
            st = '' if tag == 'ul' or m.group(1) == '1. ' else f' start="{m.group(1)[:-2]}"'
            out.append(f'<{tag}{st}>' + ''.join(items) + f'\n        </{tag}>'); continue
        out.append(f'<p{d}>{I(l.strip())}</p>'); i += 1
    return '\n' + '\n'.join(x if x.startswith('\n') else '        ' + x for x in out) + '\n'

def lang(lines, ar):
    f = {'rel': []}; b = []; q = []; mode = None
    for l in lines:
        if mode is None or l.strip() == 'faq:':
            if l.strip() == 'body:': mode = 'b'; continue
            if l.strip() == 'faq:': mode = 'q'; continue
            if not l.strip(): continue
            k, v = l.split(':', 1); v = v.strip(); k = k.strip()
            if k == 'rel': f['rel'].append([x.strip() for x in v.split('|')])
            else: f[k] = v
        elif mode == 'b': b.append(l)
        elif l.startswith('? '): q.append([l[2:].strip(), ''])
        elif l.startswith('> '): q[-1][1] = l[2:].strip()
    I = lambda s: inline(s, ar); name = 'أحمد عبد الموجود' if ar else 'Ahmed Abd-Elmawgoud'
    c = [x.strip() for x in f['card'].split('|')]
    rel = [((('/ar' if ar else '') + u), t, s) for u, t, s in f['rel']]
    assert len(q) >= 3 and len(rel) == 3 and all(a for _, a in q), (f['title'], len(q), len(rel))
    return {'title': f"{f['title']} | {name}", 'desc': f['desc'], 'og_title': f.get('og', f['h1']), 'og_desc': f.get('ogd', f['desc']),
            'card': (c[0], c[1] if len(c) > 1 else ''), 'pill': f['pill'], 'card_desc': f.get('cd', f['desc']), 'crumb': f['crumb'],
            'h1': I(f['h1']), 'lede': I(f['lede']), 'answer': I(f['ans']), 'about': [x.strip() for x in f['about'].split(';')],
            'body': body(b, ar), 'faq': [(I(a), I(z)) for a, z in q], 'related': rel, 'read_next': I(f['next'])}

def main(src, out):
    for part in re.split(r'(?m)^=== ', open(src, encoding='utf-8').read())[1:]:
        head, rest = part.split('\n', 1); nn, pid, slug, d = head.split()
        x = dt.date.fromisoformat(d)
        S = {'slug': slug, 'id': pid, 'date': d, 'date_en': f"{x:%B} {x.day}, {x.year}", 'date_ar': f'{x.day} {AR_M[x.month-1]} {x.year}'}
        m = re.search(r'(?m)^@tools (.+)$', rest)
        if m: S['tools'] = m.group(1).split()
        en, ar = rest.split('\n@ar\n'); en = en.split('@en\n', 1)[1]
        S['en'] = lang(en.split('\n'), False); S['ar'] = lang(ar.split('\n'), True)
        for L, lim in ((S['en'], 165), (S['ar'], 165)):
            if len(L['desc']) > lim: print(f'NOTE {slug}: description {len(L["desc"])} chars')
            t = L['title'].split(' | ')[0]
            if len(t) > 62: print(f'NOTE {slug}: title {len(t)} chars')
        p = f'{out}/{nn}_{slug.replace("-", "_")}.py'
        open(p, 'w', encoding='utf-8').write(f'# {pid} — built by _drafts/tools/mk.py; edit here directly.\nSPEC = ' + pprint.pformat(S, width=100000, sort_dicts=False) + '\n')
        w = lambda L: len(re.sub(r'<[^>]+>', ' ', L['body'] + ' '.join(a + ' ' + z for a, z in L['faq'])).split())
        print('built', p.split('/')[-1], 'words EN', w(S['en']), 'AR', w(S['ar']))
main(*sys.argv[1:3])
