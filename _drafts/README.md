# Drafts (branch `claude/scheduled-articles` only — never merged to main)

Ahmed's decisions (24 Dec 2026): all remaining plan articles are written at up to 10 a day (writing only);
the site publishes **at most 5 articles a week** (one a day, Sunday–Thursday, Cairo time),
starting Sunday 27 Dec 2026. 8 articles already went live on 24 Dec.

- `_drafts/specs/NN_slug.py` — articles waiting to be published, in publish order (NN).
- `_drafts/published/` — specs already live.
- `_drafts/tools/` — gen.py (builds AR+EN pages, title cards and hub cards from a spec),
  publish_draft.sh (publishes one spec to main with today's date), render.js, audit.py.

Publishing one draft: `_drafts/tools/publish_draft.sh` (takes the lowest-numbered spec).
sitemap.xml / sitemap.html are Instinct's: post each new URL in the shared sheet.

## Google Docs and the master sheet (Ahmed, 24 Dec)
- Every article also gets its own Google Doc (data table + Arabic + English), built with
  `_drafts/tools/doc.py <spec> <out.html> "<status>" <ID>` and uploaded as text/html into the Drive folder
  1ZBelGL_KVPNWpQMOOH7ARgq83VFLroSt (shared: anyone with the link can view; Instinct can edit).
- Master sheet of all 100 (A/C = months 1–3, B01–B52 = months 4–6, rows 50–101): spreadsheet 1kIzf9U137Iy9rj-Otz1QYPom412hbx_viUg2aIPSFkE (column B = ID).
  Update the row's status (O), publish date (P), live URLs (Q, R) and Doc link (S).

## Next up (24 Dec, end of day)
- Written so far (24 Dec, 21:10 UTC): 8 published + drafts 01-32 = 40 of 100. 24 Dec (Cairo) reached its 40 (Ahmed raised the pace to 40 a day that night).
  Drafts 13-32: A19, A22, A23, A25, A28, A42, A43, A44, A45, A21, A24, A26, A27, A29, A30, A31, A32, A33, A34, A35.
  Next in calendar order: A36 youtube-seo (33), A37 seo-strategy, A38 seo-report, A39 seo-checklist, A40, A41, A46, A47, then B02, B08, B03, B14, B04, B01 and on in the master-sheet order.
  How: write a compact source file and run `python3 _drafts/tools/mk.py <source> _drafts/specs` (format at the top of mk.py), then `_drafts/tools/checkall.py <new specs>`
  (for more than 3, in parallel shards: SHARD=1 ... & SHARD=2 ... & wait). Links may only point to live pages or lower-numbered drafts.
  Prices in A25 (Semrush, Ahrefs) are from Dec 2026: recheck them on the day it is published (planned 13 Jan or later).
- `01_seo_expert.py` (C02, /seo-expert/) is written: a commercial page, SPEC kind="page", built from /seo-cairo/ by its own build().
  publish_draft.sh handles kind=page. It goes first on Sun 27 Dec. Instinct must add /seo-expert/ and /ar/seo-expert/ to the sitemap.
- Also live outside the cap: /articles/ecommerce-seo-data/ (data asset, PR #25, 24 Dec).
- `_drafts/tools/draft.sh <spec> <ID>` runs the throwaway-worktree check, commits the spec here, and builds the doc HTML.
  Note that its paths point at the session scratchpad, so adjust them in a fresh clone.

## Free tools links (Ahmed, 24 Dec)
- Header nav and footer link the free tools (/tools/, /ar/tools/) on main (PR #28); gen.py copies both from /articles/sitemap/, so new articles inherit them.
- gen.py adds a "Free tools" box before the FAQ of every new article: the closest tool or template picked from the slug (TOOL_BY_WORD), plus the hub.
  Override in a spec with SPEC["tools"] = ["schema-generator", "tpl:keyword-plan"] (max 2), or [] for no box. Skipped if the body already links /tools/.
