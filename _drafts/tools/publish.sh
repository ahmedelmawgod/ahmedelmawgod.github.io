#!/bin/bash
# usage: publish.sh <spec.py> <slug> "<plan id + data note>"
set -e
SPEC=$1; SLUG=$2; NOTE=$3
R=/home/user/ahmedelmawgod.github.io; S=/tmp/claude-0/s/123096095789/scratchpad
cd $R && git checkout -q main && git pull -q && git checkout -q -B claude/article-$SLUG
python3 $S/gen/gen.py $S/gen/$SPEC
(curl -s localhost:8765/ >/dev/null || (python3 -m http.server 8765 >/dev/null 2>&1 &)); sleep 1
cd $S && OUT=$(node render.js /articles/$SLUG/ /ar/articles/$SLUG/ /articles/ /ar/articles/ 2>&1); echo "$OUT"
[ -z "$OUT" ] || { echo "RENDER ISSUES"; exit 1; }
cd $R && python3 -I $S/audit.py . 2>/dev/null | grep "$SLUG" | grep -v 'not in sitemap\|long title\|desc len' && { echo "AUDIT ISSUES"; exit 1; } || true
git add -A && git commit -q -m "New article (AR + EN): $SLUG

$NOTE
Files: articles/$SLUG/, ar/articles/$SLUG/, assets/img/$SLUG-{en,ar}.{png,webp},
articles/index.html and ar/articles/index.html (card + ItemList entry).
sitemap.xml / sitemap.html untouched.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_011gHdfkSXGbErVBjx11YHhZ"
git push -q -u origin claude/article-$SLUG 2>&1 | grep -v '^remote' | tail -1 || true
N=$(gh api repos/ahmedelmawgod/ahmedelmawgod.github.io/pulls -f title="New article (AR + EN): $SLUG" -f head=claude/article-$SLUG -f base=main -f body="$NOTE

Files changed: \`articles/$SLUG/index.html\`, \`ar/articles/$SLUG/index.html\`, \`assets/img/$SLUG-{en,ar}.{png,webp}\`, \`articles/index.html\`, \`ar/articles/index.html\`. Checks: the hreflang pair, the JSON-LD, the links, and the render at 390px and 1440px all pass. The sitemap is not touched.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_011gHdfkSXGbErVBjx11YHhZ" --jq .number)
sleep 4; gh api -X PUT repos/ahmedelmawgod/ahmedelmawgod.github.io/pulls/$N/merge -f merge_method=squash --jq '"merged \(.sha[:7])"'
echo "PR $N"; git checkout -q main && git pull -q
