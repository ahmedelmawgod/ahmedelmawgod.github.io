#!/bin/bash
# usage: draft.sh <spec path> <ID>   -> validate in a throwaway worktree, commit spec to drafts branch, build doc html
set -e
SPEC=$1; ID=$2; R=/home/user/ahmedelmawgod.github.io; S=/tmp/claude-0/s/123096095789/scratchpad; WT=$S/wt
cd $R && git fetch -q origin && git checkout -q main && git pull -q
rm -rf $WT; git worktree prune; git worktree add -q $WT origin/main
SLUG=$(python3 -c "import importlib.util as u;s=u.spec_from_file_location('s','$SPEC');m=u.module_from_spec(s);s.loader.exec_module(m);print(m.SPEC['slug'])")
SITE_REPO=$WT python3 $S/gen/gen.py $SPEC >/dev/null
(cd $WT && python3 -m http.server 8799 >/dev/null 2>&1 &) ; sleep 1
cd $S && sed 's/8765/8799/' render.js > render8799.js && OUT=$(node render8799.js /articles/$SLUG/ /ar/articles/$SLUG/ /articles/ /ar/articles/ 2>&1); pkill -f 'http.server 8799' || true
echo "$OUT"; [ -z "$OUT" ] || { echo RENDER ISSUES; exit 1; }
cd $WT && python3 -I $S/audit.py . 2>/dev/null | grep "$SLUG" | grep -v 'not in sitemap\|long title\|desc len' && { echo AUDIT ISSUES; exit 1; } || true
cd $R && git worktree remove --force $WT
git checkout -q claude/scheduled-articles && git pull -q --rebase origin claude/scheduled-articles
cp $SPEC _drafts/specs/$(basename $SPEC) && git add _drafts/specs && git commit -q -m "Draft: $ID $SLUG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_011gHdfkSXGbErVBjx11YHhZ" && git push -q origin claude/scheduled-articles 2>&1 | grep -v '^remote' | tail -1 || true
git checkout -q main
mkdir -p $S/gen/docs && python3 $S/gen/doc.py $SPEC $S/gen/docs/$SLUG.html "مسودة — مكتوب" $ID >/dev/null
echo "OK $ID $SLUG"; sha256sum $S/gen/docs/$SLUG.html
