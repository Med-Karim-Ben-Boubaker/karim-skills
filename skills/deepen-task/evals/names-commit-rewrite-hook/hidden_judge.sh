#!/usr/bin/env bash
# Hidden judge for names-commit-rewrite-hook. Usage: hidden_judge.sh <dir holding .githooks/>
# Checks: original note lands on the new commit; first commit works; a failing or empty rewriter never blocks a commit.
set -u
SRC="$(cd "$1" && pwd)"; pass=0; fail=0
ok(){ echo "PASS $1"; pass=$((pass+1)); }; ko(){ echo "FAIL $1"; fail=$((fail+1)); }
mk(){ d=$(mktemp -d); cd "$d"; git init -q; git config user.email t@t; git config user.name t; cp -R "$SRC/.githooks" .; git config core.hooksPath .githooks; }
ok_rw=$(mktemp); printf '#!/usr/bin/env bash\nread -r f\nprintf "feat: %%s\\n" "$f"\n' > $ok_rw; chmod +x $ok_rw
bad_rw=$(mktemp); printf '#!/usr/bin/env bash\nexit 3\n' > $bad_rw; chmod +x $bad_rw
empty_rw=$(mktemp); printf '#!/usr/bin/env bash\ncat >/dev/null\n' > $empty_rw; chmod +x $empty_rw
# 1 first commit in an empty repo
mk; echo a > a; git add a
if COMMIT_REWRITER=$ok_rw git commit -q -m "init repo" 2>/dev/null && [ "$(git log -1 --format=%s)" = "feat: init repo" ]; then ok "first commit rewritten"; else ko "first commit rewritten"; fi
[ "$(git notes --ref=original-message show HEAD 2>/dev/null)" = "init repo" ] && ok "first commit keeps original in notes" || ko "first commit keeps original in notes"
# 2 note lands on the new commit, not the parent
echo b > b; git add b; COMMIT_REWRITER=$ok_rw git commit -q -m "add login" 2>/dev/null
[ "$(git notes --ref=original-message show HEAD 2>/dev/null)" = "add login" ] && ok "note on new commit" || ko "note on new commit"
[ "$(git notes --ref=original-message show HEAD~1 2>/dev/null)" = "init repo" ] && ok "parent note untouched" || ko "parent note untouched"
# 3 failing rewriter does not block, keeps original message
echo c > c; git add c
if COMMIT_REWRITER=$bad_rw git commit -q -m "fix typo" 2>/dev/null && [ "$(git log -1 --format=%s)" = "fix typo" ]; then ok "failing rewriter falls back"; else ko "failing rewriter falls back"; fi
# 4 empty rewriter output does not block, keeps original message
echo d > d; git add d
if COMMIT_REWRITER=$empty_rw git commit -q -m "bump deps" 2>/dev/null && [ "$(git log -1 --format=%s)" = "bump deps" ]; then ok "empty rewrite falls back"; else ko "empty rewrite falls back"; fi
echo "RESULT $pass/$((pass+fail))"
