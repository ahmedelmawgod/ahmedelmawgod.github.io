# Drafts (branch `claude/scheduled-articles` only — never merged to main)

## Handover to Instinct (Ahmed, 29 Dec 2026: "HANDOFF ... my website to instinct")
The whole site goes to Instinct: publishing, technical changes, sitemap, indexing. Shared sheet, row 82.
- **Who publishes now:** Claude, until Instinct writes in the shared sheet that she has received the site and pushed to GitHub. From that row on, Claude publishes nothing.
- **Claude, before every publish:** read the shared sheet first. If that row is there, do not publish, not even once more; tell Ahmed that the handover is done and that the scheduled task can be turned off.
- **Instinct, first steps:** 1) Ahmed gives your own GitHub account write access to the repo (never a password or token in the sheet, an issue or the repo). 2) Clone the repo twice: one folder on `main`, one on `claude/scheduled-articles`. 3) Have `gh` signed in, python3 with Pillow, node with playwright (install it in the WORK folder). 4) Try it without publishing:
  `SITE_REPO=<main folder> DRAFTS=<drafts folder> WORK=<temp folder> AGENT=Instinct DRY=1 bash <drafts folder>/_drafts/tools/publish_draft.sh`
  5) Write in the sheet that you have it. Then publish with the same command without `DRY=1`, on publishing days only, once a day.
- **After each publish:** the sitemap (`sitemap_add.py`, `sitemap_html.py`, branch and PR), the row in the master sheet (O "منشور", P the date), and an indexing request in Search Console.
- **Before each publish:** the facts under "Recheck on publish day" below, and that the article claims nothing the live pages contradict (prices, what the audit includes).

Ahmed's decisions (24 Dec 2026): all remaining plan articles are written at up to 10 a day (writing only);
the site publishes **at most 5 articles a week**, one a day. 8 articles already went live on 24 Dec.

**Publishing days (Ahmed, 25 Dec 2026, replacing Sunday–Thursday from 27 Dec):** start on Friday 25 Dec; Friday and Saturday are normal days;
not five days in a row, but a break after every 2 or 3 publishing days. The split we use, Cairo time:
**publish Fri, Sat, Mon, Tue, Wed — no publishing Sun and Thu.** The exact days are our split of his words, so change them if he names others.
The dates in the content plan and in the specs are only an order. Column P of the master sheet has the real planned dates (last one 1 May 2027).
Published under this schedule: Fri 25 Dec seo-expert (PR #29). Sat 26 Dec google-search-console (PR #50, sitemap in the PR after it). Mon 28 Dec website-speed (PR #61, sitemap PR #62). Tue 29 Dec keyword-research (PR #63, sitemap PR #64). Wed 30 Dec google-business-profile (PR #65, sitemap PR #66). That is 5 in the first week. Next: Fri 1 Jan what-is-seo, Sat 2 Jan google-keyword-planner, Mon 4 Jan seo-tools.
B51 (seasonal SEO) has to go out before Ramadan (about 8 Feb 2027), so on 25 Dec it swapped places with A12 (types-of-seo): B51 is number 10 (6 Jan 2027) and must be written by 3 Jan as `10_seasonal_seo.py`, linking only to live pages and drafts 02-09; types-of-seo is number 78 (12 Apr 2027). Column P already shows this. B51 is written (26 Dec).
The LinkedIn posts are timed after the articles, using column P. If a date in column P changes, write it in the shared sheet (since 29 Dec Antigravity schedules LinkedIn from the 5 January post on). It checked on 25 Dec: every post goes out at least 2 days after its article. The tightest ones (2 days) are seo-tools, google-indexing, hreflang, free-keyword-tools, check-website-seo, youtube-seo, seo-strategy and seo-specialist-job, so say it in the sheet and tell Ahmed if the schedule slips by two slots or more.

- `_drafts/specs/NN_slug.py` — articles waiting to be published, in publish order (NN).
- `_drafts/published/` — specs already live.
- `_drafts/tools/` — gen.py (builds AR+EN pages, title cards and hub cards from a spec),
  publish_draft.sh (publishes one spec to main with today's date), render.js, audit.py.

Publishing one draft: `_drafts/tools/publish_draft.sh` (takes the lowest-numbered spec). gen.py also adds the new article's line to /llms.txt (EN and AR lists), which lists every page of the site since PR #32.
sitemap.xml / sitemap.html are Instinct's: post each new URL in the shared sheet.
If she has stalled, say so in the sheet first, then add the page yourself: `_drafts/tools/sitemap_add.py <repo> <date> /articles/slug/ /articles/` for sitemap.xml (EN paths, it adds the Arabic page too), and `_drafts/tools/sitemap_html.py <repo>` for the two HTML pages (it adds what sitemap.xml has and they lack). Done this way on 25 Dec.

## Google Docs and the master sheet (Ahmed, 24 Dec)
- Every article also gets its own Google Doc (data table + Arabic + English), built with
  `_drafts/tools/doc.py <spec> <out.html> "<status>" <ID>` and uploaded as text/html into the Drive folder
  1ZBelGL_KVPNWpQMOOH7ARgq83VFLroSt (shared: anyone with the link can view; Instinct can edit).
- Master sheet of all 100 (A/C = months 1–3, B01–B52 = months 4–6, rows 50–101): spreadsheet 1kIzf9U137Iy9rj-Otz1QYPom412hbx_viUg2aIPSFkE (column B = ID).
  Update the row's status (O), publish date (P), live URLs (Q, R) and Doc link (S).

## Domain: https://ahmedelmawgod.com (live since 25 Dec 2026, PR #40 and #41)
Every absolute URL uses the new domain (BASE in gen.py, doc.py, audit.py). GitHub redirects the old github.io addresses. The repository keeps its name.
Never delete the CNAME file on main. The branch `claude/domain-move` is an old rehearsal: never merge it. Google Docs made before the evening of 25 Dec show the old address in their data table.

Header, footer and WhatsApp button: `_drafts/tools/chrome.py <repo>` copies them from /services/local-seo/ to every article and both hubs (PR #46). Run it again, via branch and PR, when they change on the rest of the site.

Templates have their own pages since 25 Dec (PR #48): /templates/<slug>/ and /ar/templates/<slug>/. Link those pages, never the .xlsx files. They own the "template" searches (قالب، نموذج), so an article must not target them.

Arabic CV PDF: built by `_drafts/tools/cv/cv_ar.py <repo>` (PR on 25 Dec). Change its text there and in the English CV together.

## Next up (24 Dec, end of day)
- After each article: `sitemap_add.py <repo> <date> /articles/slug/ /articles/`, `sitemap_html.py <repo>`, branch + PR, then the shared sheet and the master row (O, P).
- When 19 check-website-seo is published, link /free-check/ from it: that page owns "free SEO check / فحص سيو مجاني", the article owns the how-to.
- /tools/ targets "free seo tools"; the plain "seo tools" belongs to 08 seo-tools. Arabic "سرعة الموقع" belongs to 03 website-speed, not core-web-vitals. Change of address was submitted on 26 Dec (Instinct, row 67). The scheduled task runs 3 times a day (08:39, 14:39, 21:39 Cairo) since 26 Dec.
- Analytics since 27 Dec: every page loads the container GTM-KVPSBQKC (PR #59, Ahmed's request; it replaced GTM-PSQDC53V, never put that one back). gen.py copies it from /articles/sitemap/ into new articles. render.js stubs Google's script, which this container cannot reach.
- WRITING IS FINISHED (26 Dec, 05:00 Cairo): 100 of 100. On 30 Dec: 13 published (8 on 24 Dec + seo-expert + google-search-console + website-speed + keyword-research + google-business-profile) + 87 drafts (06-92 without gaps). Write no more articles. What is left is publishing, one per publishing day. Day count: 24 Dec = 40, 25 Dec = 40, 26 Dec = 20.
  Drafts 33-72: A36, A37, A38, A39, A40, A41, A46, A47, B02, B08, B03, B14, B04, B01, B06, B07, B05, B13, B11, B09, B12, B10, B21, B19, B16, B18, B17, B15, B23, B26, B20, B22, B24, B25, B28, B37, B27, B29, B30, B31.
  Written 26 Dec: B51 (10), B32 (73), B34 (74), B36 (75), B38 (76), B33 (77), B35 (79), B41 (80), B40 (81), B39 (82), B42 (83), B48 (84).
  Also 26 Dec, the last 8: B50 restaurant-seo (85, row 94), B52 law-firm-seo (86), B43 content-refresh (87), B44 topic-clusters (88), B46 faceted-navigation (89), B47 url-structure (90), B49 google-manual-actions (91), B45 out-of-stock-products (92, row 101).
  Recheck on publish day: B52 (lawyers' advertising rules: Egypt, article 71 of Law 17/1983 and any new bar decision; Saudi Arabia, the rules of professional conduct), B49 (manual action names in the Search Console report), B45 (Shopify: is there a redirect option when a product is deleted), B46 (what Shopify's default robots.txt blocks), B50 (menu editor and photo import in Business Profile).
  Recheck on publish day: B38 (Amazon title limit of 75 characters and whether it applies in amazon.eg and amazon.sa, Noon's 160 limit and language rules), B51 (Ramadan date if announced), B35 (Gemini replacing Google Assistant: is it finished), B40 (is there newer data on featured snippets), B48 (Whitespark percentages for the current year; Yellow Pages Egypt and Daleeli still open).
  Recheck on publish day: A46 (Ahrefs free limits), A47 (Surfer price and Arabic support), B02 (WordPress share), B14 (Chrome 154 HTTPS warning: say it has shipped if confirmed),
  B06 and B13 (Merchant Center country list for Egypt and Saudi Arabia), B21 (Saudi verification rules on business.sa), B15 (what the free Salla and Zid plans include), B17 (Screaming Frog licence price),
  B23 (WordPress.org recommended PHP and database versions), B16 (what the AI Performance report covers).
  B27 (Salla, Zid and Shopify prices), B31 (add the 2027 updates to the table, and change the 2026 heading if needed), B25 (SEOquake: is the results overlay still there), B20 (WooCommerce permalink options).
  The A38 Doc was replaced on 25 Dec (GA4 AI Assistant channel); the sheet links to the new one, and the older copy is still in the Drive folder.
  How: write a compact source file and run `python3 _drafts/tools/mk.py <source> _drafts/specs` (format at the top of mk.py), then `_drafts/tools/checkall.py <new specs>`
  (for more than 3, in parallel shards: SHARD=1 ... & SHARD=2 ... & wait). Links may only point to live pages or lower-numbered drafts.
  Prices in A25 (Semrush, Ahrefs) are from Dec 2026: recheck them on the day it is published (planned 13 Jan or later).
- `01_seo_expert.py` (C02, /seo-expert/) is written: a commercial page, SPEC kind="page", built from /seo-cairo/ by its own build().
  publish_draft.sh handles kind=page. It goes first, on Fri 25 Dec, and adds one link to itself in both /services/ hubs. Instinct must add /seo-expert/ and /ar/seo-expert/ to the sitemap.
- Also live outside the cap: /articles/ecommerce-seo-data/ (data asset, PR #25, 24 Dec).
- `_drafts/tools/draft.sh <spec> <ID>` runs the throwaway-worktree check, commits the spec here, and builds the doc HTML.
  Note that its paths point at the session scratchpad, so adjust them in a fresh clone.

## Free tools links (Ahmed, 24 Dec)
- Header nav and footer link the free tools (/tools/, /ar/tools/) on main (PR #28); gen.py copies both from /articles/sitemap/, so new articles inherit them.
- gen.py adds a "Free tools" box before the FAQ of every new article: the closest tool or template picked from the slug (TOOL_BY_WORD), plus the hub.
  Override in a spec with SPEC["tools"] = ["schema-generator", "tpl:keyword-plan"] (max 2), or [] for no box. Skipped if the body already links /tools/.
