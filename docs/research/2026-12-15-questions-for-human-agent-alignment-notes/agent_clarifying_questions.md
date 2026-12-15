# How AI coding agents ask clarifying questions and confirm understanding before building

Scope: 2023–2026 evidence on when, what, and how many clarifying questions an agent should ask, and how it should play back a contract (spec or plan) for the human to confirm. Sources were read via arXiv abstracts, official docs pages, and search summaries. Full paper texts were not read, so numbers from the papers are limited to what the abstracts state. Where a number came only from a search summary, it is marked.

## KQ1. Research on clarifying questions for LLM code generation

### Takeaway
Clarifying questions help code generation when the questions target real ambiguity, and asking fewer, well-chosen questions beats asking many. Models rarely ask on their own: they recognize ambiguity but default to answering.

### Cited Findings
- ClarifyGPT (Oct 2023) detects ambiguity with a code-consistency check, then asks targeted questions, then refines the requirement before the final code. Human study with 10 participants: GPT-4 Pass@1 on MBPP-sanitized rose from 70.96% to 80.80%. Simulated-user evaluation across four benchmarks: GPT-4 68.02% to 75.75%, ChatGPT 58.55% to 67.22%. — [ClarifyGPT abstract](https://arxiv.org/abs/2310.10996)
- TiCoder (Microsoft Research, 2022) formalizes intent as generated tests and asks the user about them. Reported gains with Codex on pass@1 were 22.49–37.71 points on MBPP and 24.79–53.98 points on HumanEval, using 1 to 5 simulated user queries. Note: 2022, outside the 2023–2026 window, included for the pattern. — [TiCoder abstract](https://arxiv.org/abs/2208.05950)
- HumanEvalComm (2024) defines a good communication skill as asking clarifying questions when a problem has inconsistency, ambiguity, or incompleteness. It introduces Communication Rate and Good Question Rate metrics and an agent, Okanagan. The abstract gives no numbers. — [HumanEvalComm abstract](https://arxiv.org/abs/2406.00215)
- Position paper (Aug 2023): top engineers ask clarifying questions, so LLMs should too, to reduce ambiguity in requirements and in the code. Argument only, no experiment in the abstract. — [Wu, arXiv 2308.13507](https://arxiv.org/abs/2308.13507)
- Orchid benchmark (Apr 2026), 1,304 function-level tasks with lexical, syntactic, semantic, and vagueness ambiguity: ambiguity lowers performance for all tested LLMs, the effect is largest for the most advanced models, models often produce functionally divergent code for the same ambiguous requirement, and they cannot identify or resolve the ambiguity on their own. — [Orchid abstract](https://arxiv.org/abs/2604.21505)
- "Knowing but Not Showing" (May 2026): models recognize ambiguity when asked to judge it, but in ordinary QA they overwhelmingly answer directly instead of asking. Retrieved context widens this gap. — [arXiv 2605.25284](https://arxiv.org/abs/2605.25284)
- "Asking What Matters" (Apr 2026, Neubig group): using Shapley attribution, the authors find two properties of useful clarification: task relevance and user answerability. Their 8B CLARITI model matches GPT-5's resolution rate on underspecified issues while generating 41% fewer questions. — [arXiv 2604.14624](https://arxiv.org/abs/2604.14624)
- Search summary of CLARITI (not verified in the abstract): trained model asked 3.0 questions on average versus 5.1 for a baseline, and performance plateaued or declined with more questions. Verify before quoting. — [arXiv 2604.14624](https://arxiv.org/abs/2604.14624)
- ClarifyMT-Bench (Dec 2025) notes that existing evaluations rarely test when an LLM should ask, what it should ask, and when it should stop asking. Found in search only, not read. — [arXiv 2512.21120](https://arxiv.org/html/2512.21120v1)

### Inferences
- Question count is the lever that matters: the 2026 work optimizes for fewer questions at equal resolution, not for more questions.
- Two failure modes exist. Agents ask too little (they silently assume, as Orchid and "Knowing but Not Showing" show) and ask too much (CLARITI's reported plateau). A useful interview skill needs a stopping rule, not just a trigger.
- Question quality is measured by whether the user can answer and whether the answer changes the outcome (task relevance, answerability). Generic questions are not enough.

### Gaps
- Full-text question counts and Good Question Rates for HumanEvalComm, and the per-question-count results for ClarifyGPT, were not read. Only abstracts were available.
- No primary source found for ClarifyGPT's question count per requirement.

## KQ2. Spec-driven development tools: artifacts and what humans approve

### Takeaway
Spec Kit and Kiro both make the agent write a document in stages (spec, plan, tasks) and make the human approve each stage. Spec Kit caps clarification at five questions per run. Kiro asks the human to approve requirements, then design, then tasks.

### Cited Findings
- GitHub Spec Kit: the chain is /speckit.constitution, /speckit.specify, /speckit.clarify, /speckit.plan, /speckit.checklist, /speckit.tasks, /speckit.analyze, /speckit.implement. Only /speckit.specify is strictly required before /speckit.plan. Clarify, checklist, and analyze are optional quality gates. — [Spec Kit Agentic SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- /speckit.clarify "asks up to five targeted questions about underspecified areas of the current spec and encodes your answers back into spec.md." You may run it repeatedly, each time on a different area, and pass a focus area as an argument. — [Spec Kit Agentic SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Spec Kit's /speckit.specify is meant to state what and why (user-facing behavior and goals), and the tech stack belongs in /speckit.plan. — [Spec Kit Agentic SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Spec Kit's checklist command is described as "unit tests for your requirements": it checks whether the spec is complete, clear, unambiguous, and consistent. — [Spec Kit Agentic SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Kiro Feature Specs produce requirements.md (user stories, acceptance criteria, system behaviors in EARS format "WHEN ... THE SYSTEM SHALL ..."), design.md (architecture, sequence diagrams, data models, error handling, testing strategy), and tasks.md (discrete tasks with dependencies). Requirements-First runs requirements, then design, then tasks. Design-First runs design, then requirements, then tasks. — [Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/)
- Kiro's stated human role at each phase: review and iterate on requirements, "confirm when requirements meet your needs"; then review the design and "confirm the design is feasible"; then review the task breakdown. — [Kiro Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)
- Kiro offers "Analyze Requirements" before design, which looks for logical inconsistencies, ambiguities, conflicting constraints, and gaps. — [Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/)
- Kiro Quick Spec runs all three phases without approval gates: "You answer clarifying questions up front and land directly on the task list." — [Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/)
- Kiro's EARS guidance: "Unambiguous and testable," "Easy to translate into test cases." — [Kiro Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)

### Inferences
- Both tools use a fixed artifact per stage, so the human approves a short document, not a chat transcript. Approval is per stage, not per question.
- The approval level is the requirement list (behavior and acceptance criteria) and the task list. Stack and internal design are approved as a separate, later gate.
- Spec Kit's five-question cap is an explicit budget. Kiro's quick path shows that the up-front question round can replace approval gates for familiar features.

### Gaps
- Kiro's concepts page (kiro.dev/docs/specs/concepts) returned not found. Used the feature-specs pages instead.
- No source found on how many questions Kiro asks in its requirements phase.

## KQ3. Anthropic Claude Code guidance and Cursor plan mode

### Takeaway
Anthropic's official best-practices page recommends separating exploration from coding with plan mode. The "interview me" pattern is in the same page, as a recommended prompt. Cursor plan mode was not researched.

### Cited Findings
- Claude Code best practices: "When you don't know exactly what you want yet, you don't have to work it all out before you prompt. Ask Claude to interview you instead." Example prompt: "I want to add rate limiting to the public API but haven't thought it through yet. Interview me until you could write the spec, then write it to SPEC.md." — [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- The same page recommends an explore, plan, implement, commit workflow, using plan mode to separate exploration from execution. Example planning prompt: "I want to add Google OAuth. What files need to change? What's the session flow? Create a plan." — [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (the plan-mode example is from the search summary of the same page; the interview quote was verified in the fetched page text)
- The page's framing: a prompt, CLAUDE.md, or skill is non-deterministic (the model decides); hooks and deny rules are deterministic (the harness enforces). Team rules that must always hold belong in hooks. — [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- Third-party guides (search summary only, not verified): a plan that keeps growing past one screen means the request is not yet clear, so return to the interview. A community DeepWiki page names an AskUserQuestion tool used during plan mode. Treat both as unverified. — [Towards AI write-up](https://pub.towardsai.net/claude-code-plan-mode-review-the-plan-before-the-code-19ceb632b102), [DeepWiki](https://deepwiki.com/shanraisshan/claude-code-best-practice/9.3-plan-mode-and-phase-gated-development)

### Inferences
- The Anthropic guidance puts the interview at the start, when the request is vague. It does not ask for a question round on every task.
- The same page's rule ("Claude is usually better placed to make that call than a rule you wrote in advance") argues for letting the model decide when to ask, with a hook only for must-always rules.

### Gaps
- Cursor plan mode: not researched. No source read.
- The exact AskUserQuestion tool behavior and its question limit are not confirmed in an official source.

## KQ4. Matt Pocock's grill-me skill and its criticisms

### Takeaway
grill-me is a short skill that makes the agent interview the user about every branch of a plan until both agree, with a recommended answer for each question. The author's post describes it as the most useful skill he has written. No published criticism of its question count was found.

### Cited Findings
- The full skill text (author's post, Mar 23, 2026): "Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree resolving dependencies between decisions one by one. If a question can be answered by exploring the codebase, explore the codebase instead. For each question, provide your recommended answer." — [Matt Pocock, "My 'Grill Me' Skill Went Viral"](https://www.aihero.dev/my-grill-me-skill-has-gone-viral)
- The recommended-answer line was added later: "When the AI asks a question with an obviously good answer, it now recommends that answer... you can just say 'yes' to the recommendation." — [same post](https://www.aihero.dev/my-grill-me-skill-has-gone-viral)
- Sessions "often last about 45 minutes." The author says the skill suits early-stage work, when requirements must be found by talking them through. — [same post](https://www.aihero.dev/my-grill-me-skill-has-gone-viral)
- A non-coding variant drops the codebase line. — [same post](https://www.aihero.dev/my-grill-me-skill-has-gone-viral)
- The skill is listed as "grill-me" in mattpocock/skills and is installed with `npx skills@latest add mattpocock/skills`. — [same post](https://www.aihero.dev/my-grill-me-skill-has-gone-viral)
- Search summaries say some installs ask one question at a time and that grill-me's body depends on a separate "grilling" skill. Not verified against the repo. — [AIHero grilling page](https://www.aihero.dev/skills-grilling) (search summary)

### Inferences
- grill-me has no question cap, no stopping rule beyond "until shared understanding," and no question-type rule. It is the opposite of Spec Kit's five-question budget. That is the most likely source of any "too many questions" complaint, but no source states that complaint.
- The recommended-answer line is the feature that lowers the cost per question. Keeping it is cheap and matches the "yes to recommendation" pattern.

### Gaps
- No published criticism of grill-me found. Searches for user complaints returned only tool listings. The claim "too many questions" is unverified.
- The repo's grill-me and grilling SKILL.md files were not read directly.

## KQ5. Playback and read-back of understanding before execution

### Takeaway
Agent tools play back understanding as a written document the human edits and approves (Spec Kit spec.md, Kiro requirements.md, Claude Code SPEC.md or plan). Aviation read-back and similar human practices were not researched and have no sources here.

### Cited Findings
- Kiro: the human confirms each stage's document before the next stage is generated. — [Kiro Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)
- Spec Kit: clarify answers are written back into spec.md, so the document stays the single record of agreed behavior. — [Spec Kit Agentic SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- Claude Code: Ctrl+G opens the plan in an editor for direct edits before Claude proceeds (search summary of best-practices and plan-mode guides, not verified). — [DataCamp plan mode](https://www.datacamp.com/tutorial/claude-code-plan-mode)
- Kiro's Quick Spec skips the approval gates between phases for familiar features. — [Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/)

### Inferences
- The playback that works in these tools is a document with testable statements (EARS, acceptance criteria) that the human can mark up. A chat summary is not a contract.
- The approval point is the document, after answers are written into it. The agent should then re-read the document, not its own memory of the chat.

### Gaps
- Aviation read-back ("repeat back the instruction") and human-practice evidence on read-back were not searched. No source cited.
- No study compared playback formats (summary vs. document vs. test cases) for correctness.

## KQ6. Evidence on over-asking

### Takeaway
Clarifying questions have a measured cost: more questions do not always help, and questions can change how users review the output. The evidence for user frustration specifically is thin.

### Cited Findings
- CLARITI (Apr 2026): 41% fewer questions than the baseline at matching resolution rate, and the authors argue that questions must be ones the user can answer. — [arXiv 2604.14624](https://arxiv.org/abs/2604.14624)
- Search summary of the same paper: performance often plateaus or declines with more questions while user burden rises (not verified in the abstract). — [arXiv 2604.14624](https://arxiv.org/abs/2604.14624)
- "Is That Clear?" (Oct 2026, N=180, six decision scenarios): clarifying questions increased perceived understanding and satisfaction, but participants reviewed responses less and accepted more responses unchanged, including erroneous ones. — [arXiv 2611.01087](https://arxiv.org/abs/2611.01087)
- Same study: participants accepted responses containing violations adjacent to the questions asked more often than violations elsewhere. — [arXiv 2611.01087](https://arxiv.org/abs/2611.01087)
- "Fewer Clarifications, Better Code" (Jul 2026, CAPA benchmark): the authors frame repeated clarification as a cost to users and propose reusing same-user history to cut it. Benchmark results were not read. — [arXiv 2607.26611](https://arxiv.org/abs/2607.26611)

### Inferences
- The best-supported risk of over-asking is user burden with diminishing returns. Satisfaction can rise while scrutiny falls, which argues for a playback step that forces the human to read the contract, not for more questions.
- Questions that the user can answer from their own context are cheap. Questions about internal design the user does not own are the ones to skip.

### Gaps
- No controlled study found that measures user frustration from question count in coding tools.
- No measurement of how many questions a coding agent asks per task in practice.

## Overall implications for the interview skill

These follow from the findings above. They are inferences, not sourced claims.
- Ask only big decisions: behavior, scope, acceptance criteria, and anything that changes the outcome. Skip questions the codebase answers (grill-me already says this).
- Cap the round. Spec Kit's five-question limit is a tested budget; CLARITI's results suggest fewer, better-chosen questions.
- Give a recommended answer with each question, as grill-me does. It lets the human approve quickly.
- End with a playback contract: a short document of testable behavior statements (EARS-style or acceptance criteria), written into a file, that the human approves before any build step.
- Keep the design and stack decisions for a separate, later confirmation, as Kiro and Spec Kit do.

## Sources not used or not reached
- Cursor plan mode: not researched.
- Aviation and clinical read-back: not researched.
- Kiro concepts page: returned not found.
- Full texts of HumanEvalComm, ClarifyGPT, and CLARITI: only abstracts read.
