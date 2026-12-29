#!/bin/bash
# Publish the lowest-numbered draft spec to main with today's Cairo date. The caller checks the day (see README, "Publishing days").
# Drafts are read from the worktree of claude/scheduled-articles ($D); the site is built in the clone ($R).
set -e
# Another machine or agent: set SITE_REPO (clone on main), DRAFTS (worktree of claude/scheduled-articles), WORK (an empty temp folder)
# and AGENT (your name). DRY=1 builds and checks the article, then puts everything back: nothing is pushed. With AGENT set, the commit and PR carry your name and no Claude lines. Needs gh (signed in, write access), python3, node + playwright.
R=${SITE_REPO:-/home/user/ahmedelmawgod.github.io}; S=/tmp/claude-0/s/123096095789/scratchpad; D=${DRAFTS:-$S/wt}; W=${WORK:-$S/pub}; mkdir -p $W; export SITE_REPO=$R WORK=$W
cd $D && [ -z "$(git status --porcelain)" ] && git pull -q --rebase origin claude/scheduled-articles
SPEC=$(ls _drafts/specs/*.py | sort | head -1); [ -n "$SPEC" ] || { echo "no drafts"; exit 0; }
cp $SPEC $W/spec.py; cp _drafts/tools/gen.py _drafts/tools/render.js _drafts/tools/audit.py $W/
get() { python3 -B -c "import importlib.util as u;s=u.spec_from_file_location('s','$W/spec.py');m=u.module_from_spec(s);s.loader.exec_module(m);print(m.SPEC.get('$1','$2'))"; }
SLUG=$(get slug); KIND=$(get kind article); TODAY=$(TZ=Africa/Cairo date +%F)
cd $R && [ -z "$(git status --porcelain)" ] && git checkout -q main && git pull -q --rebase && git checkout -q -B claude/publish-$SLUG
if [ "$KIND" = page ]; then python3 $W/spec.py $R; PAGES="/$SLUG/ /ar/$SLUG/ /services/ /ar/services/"; ADD="$SLUG ar/$SLUG services ar/services"
else python3 $W/gen.py $W/spec.py --date=$TODAY; PAGES="/articles/$SLUG/ /ar/articles/$SLUG/ /articles/ /ar/articles/"; ADD="articles ar/articles assets/img llms.txt"; fi
python3 -m http.server 8765 >/dev/null 2>&1 & SRV=$!; trap 'kill $SRV 2>/dev/null || true' EXIT; sleep 1
cd $W && OUT=$(node render.js $PAGES 2>&1); [ -z "$OUT" ] || { echo "RENDER ISSUES: $OUT"; exit 1; }
cd $R && git add $ADD && [ -z "$(git status --porcelain | grep -v '^[AM]  ')" ]
FILES=$(git diff --cached --name-only | sed 's/.*/- `&`/')
[ -z "$DRY" ] || { git reset -q --hard && git checkout -q main && git branch -q -D claude/publish-$SLUG; echo "DRY RUN OK: $SLUG"; echo "$FILES"; exit 0; }
T='🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_011gHdfkSXGbErVBjx11YHhZ'
C='Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_011gHdfkSXGbErVBjx11YHhZ'
[ -z "$AGENT" ] || { T="Published by $AGENT"; C="Published-By: $AGENT"; }
git commit -q -m "New $KIND (AR + EN): $SLUG

Scheduled publish from claude/scheduled-articles ($TODAY). sitemap.xml / sitemap.html untouched.

$C"
git push -q -u origin claude/publish-$SLUG 2>&1 | grep -v '^remote' | tail -1 || true
N=$(gh api repos/ahmedelmawgod/ahmedelmawgod.github.io/pulls -f title="New $KIND (AR + EN): $SLUG" -f head=claude/publish-$SLUG -f base=main -f body="Scheduled publish ($TODAY). Files changed:

$FILES

The sitemap files are untouched.

$T" --jq .number)
sleep 4; gh api -X PUT repos/ahmedelmawgod/ahmedelmawgod.github.io/pulls/$N/merge -f merge_method=squash --jq '"merged \(.sha[:7])"'
git checkout -q main && git pull -q --rebase
cd $D && git mv $SPEC _drafts/published/ && git commit -q -m "Drafts: $SLUG published on $TODAY (PR #$N)

$C" && git push -q origin claude/scheduled-articles
echo "PUBLISHED $SLUG PR $N"; echo "$FILES"
