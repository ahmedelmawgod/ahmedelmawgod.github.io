"""Render a spec into one HTML file for a Google Doc: data table + Arabic article + English article."""
import sys, re, html, importlib.util, openpyxl, json
def load(p):
    s=importlib.util.spec_from_file_location('s',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SPEC
def plain_inline(t): return re.sub(r'</?bdi[^>]*>','',t)
S=load(sys.argv[1]); out=sys.argv[2]; status=sys.argv[3] if len(sys.argv)>3 else 'Draft'
plan_id=sys.argv[4] if len(sys.argv)>4 else ''
wb=openpyxl.load_workbook('' + __import__('os').path.join(__import__('os').path.dirname(__file__),'..','plan','content-plan.xlsx') + ''); ws=wb['Calendar']
row=None
for r in ws.iter_rows(min_row=2,values_only=True):
    if r[3]==plan_id or (r[9] and r[9].strip('/').endswith(S['slug'])): row=r; break
BASE='https://ahmedelmawgod.github.io'
def cell(k,v): return f'<tr><td style="border:1px solid #ccc;padding:4px 8px;font-weight:bold;background:#f3f5f7">{k}</td><td style="border:1px solid #ccc;padding:4px 8px">{v}</td></tr>'
data=[('ID',row[3] if row else plan_id),('Status',status),('Cluster',row[4] if row else ''),('Type',row[5] if row else ''),('Priority',row[6] if row else ''),
 ('URL (EN)',f'{BASE}/articles/{S["slug"]}/'),('URL (AR)',f'{BASE}/ar/articles/{S["slug"]}/'),
 ('Main KW (AR)',f'{row[10]} — Egypt {row[11]} / Saudi {row[12]} per month' if row else ''),('Secondary KWs (AR)',row[13] if row else ''),
 ('Main KW (EN)',f'{row[14]} — Egypt {row[15]} / Saudi {row[16]} per month' if row else ''),('Secondary KWs (EN)',row[17] if row else ''),
 ('Intent',row[19] if row else ''),('Links to',row[20] if row else ''),('Notes',row[21] if row else ''),
 ('Volume source','Google Keyword Planner (Google Ads API), average monthly searches, pulled 23 Dec 2026'),
 ('Title tag (EN)',S['en']['title']),('Meta description (EN)',S['en']['desc']),('Title tag (AR)',S['ar']['title']),('Meta description (AR)',S['ar']['desc'])]
def article(L, rtl):
    d=' dir="rtl" style="direction:rtl;text-align:right"' if rtl else ''
    faq=''.join(f'<h3{d}>{plain_inline(q)}</h3><p{d}>{plain_inline(a)}</p>' for q,a in L['faq'])
    body=plain_inline(L['body'])
    body=re.sub(r'<aside class="inbody">.*?</aside>','',body,flags=re.S)
    return (f'<h1{d}>{plain_inline(L["h1"])}</h1><p{d}><i>{plain_inline(L["lede"])}</i></p>'
            f'<p{d}><b>{"الخلاصة السريعة:" if rtl else "Quick answer:"}</b> {plain_inline(L["answer"])}</p>{body}'
            f'<h2{d}>{"أسئلة شائعة" if rtl else "Questions"}</h2>{faq}')
h=(f'<html><head><meta charset="utf-8"></head><body><h1>{S["slug"]} — {plain_inline(S["en"]["og_title"])}</h1>'
   '<h2>Data</h2><table style="border-collapse:collapse">'+''.join(cell(k,html.escape('' if v is None else str(v)) if not str(v).startswith('http') else f'<a href="{v}">{v}</a>') for k,v in data)+'</table>'
   '<hr><h2 dir="rtl" style="direction:rtl;text-align:right">المقال بالعربية</h2>'+article(S['ar'],True)+'<hr><h2>English article</h2>'+article(S['en'],False)+'</body></html>')
open(out,'w',encoding='utf-8').write(h)
print(json.dumps({'id':row[3] if row else plan_id,'slug':S['slug']}))
