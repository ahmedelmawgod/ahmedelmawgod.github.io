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
- Written so far (24 Dec, 18:40 UTC): 8 published + data page + drafts 01 C02, 02 A01, 03 A02, 04 A03, 05 A04, 06 A05, 07 A06, 08 A08, 09 A09 = 17 of 100.
  Next in calendar order: A12 types-of-seo, A16 backlink-check, A17 ai-overviews, A19 google-indexing, A22 hreflang, A23, A25, A28, A42, A43, A44, A45.
  Check a new spec with scratchpad check.sh (throwaway main worktree; links to earlier-numbered drafts show as BROKEN and are fine).
- `01_seo_expert.py` (C02, /seo-expert/) is written: a commercial page, SPEC kind="page", built from /seo-cairo/ by its own build().
  publish_draft.sh handles kind=page. It goes first on Sun 27 Dec. Instinct must add /seo-expert/ and /ar/seo-expert/ to the sitemap.
- Also live outside the cap: /articles/ecommerce-seo-data/ (data asset, PR #25, 24 Dec).
- `_drafts/tools/draft.sh <spec> <ID>` runs the throwaway-worktree check, commits the spec here, and builds the doc HTML.
  Note that its paths point at the session scratchpad, so adjust them in a fresh clone.
