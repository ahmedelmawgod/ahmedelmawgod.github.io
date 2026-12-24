#!/bin/bash
# Publish the lowest-numbered draft spec to main with today's Cairo date. Max 5 a week (enforced by caller).
set -e
R=/home/user/ahmedelmawgod.github.io; W=/tmp/claude-0/s/123096095789/scratchpad/pub; mkdir -p $W
cd $R && git fetch -q origin && git checkout -q claude/scheduled-articles && git pull -q --rebase origin claude/scheduled-articles
SPEC=$(ls _drafts/specs/*.py | sort | head -1); [ -n "$SPEC" ] || { echo "no drafts"; exit 0; }
cp $SPEC $W/spec.py; cp _drafts/tools/gen.py _drafts/tools/render.js _drafts/tools/audit.py $W/
SLUG=$(python3 -c "import importlib.util as u;s=u.spec_from_file_location('s','$W/spec.py');m=u.module_from_spec(s);s.loader.exec_module(m);print(m.SPEC['slug'])")
TODAY=$(TZ=Africa/Cairo date +%F)
git checkout -q main && git pull -q && git checkout -q -B claude/publish-$SLUG
KIND=$(python3 -c "import importlib.util as u;s=u.spec_from_file_location('s','$W/spec.py');m=u.module_from_spec(s);s.loader.exec_module(m);print(m.SPEC.get('kind','article'))")
if [ "$KIND" = page ]; then python3 $W/spec.py $R; PAGES="/$SLUG/ /ar/$SLUG/"; ADD="$SLUG ar/$SLUG"; else python3 $W/gen.py $W/spec.py --date=$TODAY; PAGES="/articles/$SLUG/ /ar/articles/$SLUG/ /articles/ /ar/articles/"; ADD="articles ar/articles assets/img"; fi
(curl -s localhost:8765/ >/dev/null || (python3 -m http.server 8765 >/dev/null 2>&1 &)); sleep 1
cd $W && OUT=$(NODE_PATH=$(npm root -g 2>/dev/null) node render.js $PAGES 2>&1); echo "$OUT"; [ -z "$OUT" ] || { echo RENDER ISSUES; exit 1; }
cd $R && git add $ADD && git commit -q -m "New $KIND (AR + EN): $SLUG

Scheduled publish from claude/scheduled-articles ($TODAY). Max 5 a week.
sitemap.xml / sitemap.html untouched.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_011gHdfkSXGbErVBjx11YHhZ"
git push -q -u origin claude/publish-$SLUG 2>&1 | grep -v '^remote' | tail -1 || true
N=$(gh api repos/ahmedelmawgod/ahmedelmawgod.github.io/pulls -f title="New article (AR + EN): $SLUG" -f head=claude/publish-$SLUG -f base=main -f body="Scheduled publish ($TODAY) from the drafts branch. Max 5 a week. Files changed: \`articles/$SLUG/\`, \`ar/articles/$SLUG/\`, \`assets/img/$SLUG-*\`, and the two article hubs.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_011gHdfkSXGbErVBjx11YHhZ" --jq .number)
sleep 4; gh api -X PUT repos/ahmedelmawgod/ahmedelmawgod.github.io/pulls/$N/merge -f merge_method=squash --jq '"merged \(.sha[:7])"'
git checkout -q claude/scheduled-articles && git mv $SPEC _drafts/published/ && git commit -q -m "Drafts: $SLUG published on $TODAY (PR #$N)" && git push -q origin claude/scheduled-articles
git checkout -q main && git pull -q; echo "PUBLISHED $SLUG PR $N"
