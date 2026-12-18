# Commit message hook

Install: `git config core.hooksPath .githooks`

Every commit message is rewritten by `llm-rewrite` (set `COMMIT_REWRITER` to use another command) into our house style. The author's original message is kept in git notes under `refs/notes/original-message`, so `git notes --ref=original-message show <commit>` returns what the author typed.

For local testing, `COMMIT_REWRITER=./fake-rewriter.sh` stands in for the LLM.

Contract other tools rely on: the hook reads `COMMIT_REWRITER`, and originals live in `refs/notes/original-message` on the commit they belong to.
