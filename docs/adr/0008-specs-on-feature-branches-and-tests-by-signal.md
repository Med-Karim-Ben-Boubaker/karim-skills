---
status: accepted, amended by ADR-0013
---

# A spec always builds on a feature branch, and testing techniques apply by signal

An audit of the branch that added `principle-test-what-breaks` and `break-change` (ADR 0007) found the new skills too strict and at odds with older ones: the principle applied in full to any change that took outside data or called a service, `break-change` wanted a test or a written reason for each of 36 checklist items, `tdd` forbade the call counts the principle required, and `break-change` wrote tests after the code while `tdd` demanded each test be seen red first. The same audit found the skills treating a feature branch as the exception and asking the user to approve every child's merge, which stops a spec's workers from running on their own.

**Decision.**

- **A spec always gets one feature branch.** Its child tickets merge into it without the user's approval, once their own tests, `break-change`, `review-code` and `prove-change` pass. The user approves one merge per spec, the feature branch into the default branch, and every merge of a ticket that stands alone. This replaces "A ticket goes straight to the default branch unless the spec says why it needs a feature branch" from ADR 0005, and the user's approval on each merge into an integration branch from ADR 0002.
- **No pipeline per child.** A child runs the tests of what it changed; the full suite, e2e and the pipeline run when the feature branch merges into the default branch. `principle-test-what-breaks`'s "every change triggers the loop" is scoped to changes headed for the default branch.
- **A merge request is opened as a draft at the first push and marked ready when the checks pass.** The skills said both "open a draft after the first push" and "open it only when they pass"; "opened" now reads "marked ready", which rewords ADR 0002's rule of 2026-11-17 and keeps its aim: the full checks pass locally before a person is asked to look.
- **Techniques apply by signal.** `principle-test-what-breaks` replaces its all-or-nothing line with a table from a signal in the change (outside data, a cap, an external service, a per-item cost, unattended runs, auth or money, production size) to the technique it earns. Property-based tests, fuzzing, contract tests and data quality checks each name their own condition.
- **`break-change` reports attacks, not the checklist.** The checklist prompts error guessing; an item the change cannot meet needs no mention. Its tests are exempt from FIRST's *Timely*, and a passing attack is kept only after it was seen red once.
- **The always-loaded rules follow.** `rules/engineering-defaults.md` names the seventh principle and carries one sentence of its core (ADR 0001 put six there); `rules/act-on-the-ask.md` asks before a merge into the default branch, not before a child's merge into its feature branch.
- **One meaning per rule.** Call counts are a red flag only on internal collaborators; a database stand-in is a unit test only when it runs in memory within FIRST's limits; a run that continues past a bad item is the user's choice, written in the spec; robustness tests the spec names are requested work; a high seam is not a large test; `remove-comments` yields to a repo standard that requires a comment.

**Considered options:** keeping the user's approval on each child's merge would keep a person in every loop, at the cost of a spec that cannot run unattended; the feature branch's merge request already shows the whole of the work. Giving skills evals before changing them was left for a separate job.

**Revisit when:** a defect reaches the default branch that a child's review should have caught before its auto-merge, or a feature branch lives longer than a week and its merge into the default branch conflicts badly.
