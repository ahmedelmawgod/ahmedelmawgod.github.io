# Drafts (branch `claude/scheduled-articles` only — never merged to main)

Ahmed's decision (24 Dec 2026): all remaining plan articles are written this week;
the site publishes **at most 5 articles a week** (one a day, Sunday–Thursday, Cairo time),
starting Sunday 27 Dec 2026. 8 articles already went live on 24 Dec.

- `_drafts/specs/NN_slug.py` — articles waiting to be published, in publish order (NN).
- `_drafts/published/` — specs already live.
- `_drafts/tools/` — gen.py (builds AR+EN pages, title cards and hub cards from a spec),
  publish_draft.sh (publishes one spec to main with today's date), render.js, audit.py.

Publishing one draft: `_drafts/tools/publish_draft.sh` (takes the lowest-numbered spec).
sitemap.xml / sitemap.html are Instinct's: post each new URL in the shared sheet.
