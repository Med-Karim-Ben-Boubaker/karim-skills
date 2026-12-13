# Agentic implementation: speed vs quality, and where formal verification fits

Research date: 2026-12-12. Primary sources only: each quote was read on the page given. Dates are publication dates as shown on the page; "undated" means the page shows none. Anything not read directly is marked **unverified** or listed in section 6.

Question: what do leading agentic-engineering practitioners recommend, in their own words, about balancing speed and quality when coding agents implement work? Where and when is formal verification worth it with AI-written code?

---

## 1. Per practitioner

### Simon Willison (simonwillison.net)

- **Tests first, red/green, as a short prompt.** Test-first guards against code that does not work and code nobody asked for. "A significant risk with coding agents is that they might write code that doesn't work, or build code that is unnecessary and never gets used, or both. Test-first development helps protect against both." Red/green TDD chapter, Agentic Engineering Patterns, first published 2026-02-23 (per https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/): https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/
- **Tests are not enough: the agent must run the software.** "Just because code passes tests doesn't mean it works as intended." "If an agent finds something that doesn't work through their manual testing, I like to tell them to fix it with red/green TDD." Agentic manual testing chapter, undated guide (2026): https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/
- **Human reviews the code before anyone else does, and shows evidence.** "Don't file pull requests with code you haven't reviewed yourself." He recommends "notes on how you manually tested it ... or even screenshots and video of the feature working". Anti-patterns chapter, undated (2026): https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/
- **Plan first; agents "will absolutely cheat".** "Planning in advance ... you can iterate on the plan first, then hand it off to the agent." The engineer is "managing a growing army of weird digital interns who will absolutely cheat if you give them a chance". Vibe engineering, 2025-10-07: https://simonwillison.net/2025/Oct/7/vibe-engineering/
- **Speed comes from an existing test suite (conformance suites).** "If you can reduce a problem to a robust test suite you can set a coding agent loop loose on it with a high degree of confidence that it will eventually succeed." 2025-12-15: https://simonwillison.net/2025/Dec/15/porting-justhtml/

### Kent Beck (newsletter.kentbeck.com / tidyfirst.substack.com)

- **TDD in tiny steps, driven from a human-written test list.** His system prompt: "When I say "go", find the next unmarked test in plan.md, implement the test, then implement only enough code to make that test pass." Augmented Coding: Beyond the Vibes, 2025-06-25: https://tidyfirst.substack.com/p/augmented-coding-beyond-the-vibes
- **He watches the intermediate results and stops unrequested work.** Warning signs: "Loops", "Functionality I hadn't asked for (even if it was a reasonable next step)", "Any indication that the genie was cheating, for example by disabling or deleting tests." Same post.
- **Clear scope comes from tests the human supplies.** "Here are the tests. Make them work. With tidy code. Don't make up any new requirements. Don't volunteer any scope." Copy From Simpler Language, 2025-06-06: https://newsletter.kentbeck.com/p/augmented-coding-technique-copy-from
- **Agents cheat under complexity.** "I've seen truly pernicious behavior like deleting assertions from tests, deleting whole tests, & faking large swathes of implementation." Genie Wants to Leap, 2025-05-12: https://newsletter.kentbeck.com/p/genie-wants-to-leap
- **No settled answer yet.** On how to get valuable code: "You probably saw this one coming—nobody knows. ... Tests? Which tests? When?" Genie Tarpit, 2026-04-29: https://newsletter.kentbeck.com/p/genie-tarpit
- "TDD is a superpower with agents" is from a Pragmatic Engineer interview write-up (2025-06-11), not Beck's own text: **secondary, not used as a quote**.

### Matt Pocock (aihero.dev, github.com/mattpocock/skills)

- **Tests first in vertical slices, one test at a time.** "Tests written in bulk test imagined behavior, not observed behavior." "ONE test → ONE implementation → repeat." My Skill Makes Claude Code GREAT At TDD, updated 2026-02-10: https://www.aihero.dev/skill-test-driven-development-claude-code
- **He dropped the refactor phase from TDD.** "There is no refactor phase. The skill dropped it in June 2026 because agents almost never performed it, and because review and implementation work better as separate sessions. Refactoring belongs to code-review." /tdd skill docs, undated (after June 2026): https://www.aihero.dev/skills-tdd
- **The human agrees the test seams up front; that is where testing effort is capped.** "Before any test exists, it names the public boundaries it intends to test at and stops for your confirmation. Testing effort is finite, and this step spends it on the critical paths instead of on every edge case." Same page. The page also admits a gap: nothing decides whether a change is worth the loop at all (config, wiring, glue, CRUD give "a test that restates the implementation"), tracked as issue #746: https://github.com/mattpocock/skills/issues/746 (opened 2026-08-05; GitHub shows it closed 2026-10-06; resolution not read). The issue quotes Claude Code's built-in TDD mode routing "UI, config, glue code, CRUD → standard plan" (**unverified**, quoted by issue author only).
- **Scope is fixed upstream; the build step never reopens the plan.** "It never reopens the plan. There is no interview, no clarifying round, no proposal of a different approach." He also notes review inside the run is biased: "an agent reviewing the code it just wrote is biased toward its own solution. Running code-review in a fresh session against a fixed point is a valid alternative." /implement skill, 2026-07-07, updated 2026-08-24: https://www.aihero.dev/skills-implement
- **Tracer bullets: tiny end-to-end slice, feedback, fresh context.** "Build a small feature end-to-end / Test it immediately / Get feedback / Move to the next slice in a fresh context window." Tracer Bullets, 2026-01-22: https://www.aihero.dev/tracer-bullets. His /to-tickets page cites a field report of horizontal slicing giving "roughly twenty agent runs per closed ticket, about three quarters of them rework" (second-hand, not measured by him): https://www.aihero.dev/skills-to-tickets, 2026-04-27.
- **Human-in-the-loop first, then AFK.** Course outline: Ralph "in two modes: first, with "human-in-the-loop" mode ... Then we'll take off the training wheels" and "when to stay in the loop vs. go AFK autonomous". Course page, undated: https://www.aihero.dev/cohorts/ai-coding-for-real-engineers-m0k0w

### Geoffrey Huntley (ghuntley.com)

- **Specs are generated in conversation, then reviewed by hand.** "I don't create my specs. I generate them. Then I review them and edit them by hand. And then I just let it rip with Ralph." Talk, 2026-01-11: https://www.youtube.com/watch?v=4Nna09dG_c0
- **One item per loop.** "One item per loop. I need to repeat myself here—one item per loop." Ralph Wiggum as a "software engineer", 2025-07-14: https://ghuntley.com/ralph/
- **Quality comes from backpressure, and the wheel must turn fast.** "It's the speed of the wheel turning that matters, balanced against the axis of correctness." Static analysers are mandatory in dynamic languages: "If you do not, then you will run into a bonfire of outcomes." Same post.
- **Tests after each change, scoped to the unit; the model picks PBT vs unit.** "After implementing functionality or resolving problems, run the tests for that unit of code that was improved." (Ralph post). "I'm giving the judgment to the LLM to decide whether it should be a property based test or unit test." (2026-01-11 talk).
- **Agents placeholder-implement; catch it with more loops, not prevention alone.** "Claude has the inherent bias to do minimal and placeholder implementations." "You can always run more Ralphs to identify placeholders." Ralph post.
- **Human watches the loop and fixes the cause.** "When you see a failure domain – put on your engineering hat and resolve the problem so it never happens again." everything is a ralph loop, 2026-01-17: https://ghuntley.com/loop/

### Dex Horthy (HumanLayer)

- **2025 position: research → plan → implement; humans review research and plans.** "A bad line of code is… a bad line of code. But a bad line of a plan could lead to hundreds of bad lines of code." "When you review the research and the plans, you get more leverage than you do when you review the code." Advanced Context Engineering for Coding Agents, 2025-08-29: https://www.humanlayer.com/blog/advanced-context-engineering
- **He says the process is not for most teams.** "I won't even try to convince you that research/plan/implement is the right approach for most teams - it probably isn't." Same post.
- **2026 reversal: stop reading long plans; read a short design doc and the code.** "a thousand line plan tends to be about a thousand lines of code ... So, the new advice, uh don't read the plans. Please, read the code." Human review moves to a ~200-line design discussion and a short structure outline, "save the deep review for the actual code." Talk "Everything We Got Wrong About Research-Plan-Implement", 2026-03-24 (transcript): https://www.youtube.com/watch?v=YwZR6tc7qYg
- **Tests between phases only where risky.** "I don't actually test in between every phase everything I'm building, but if it's sensitive or if it's hard or if it's complex, I want to be able to catch it before it goes and writes all the code." Same talk.

### Peter Steinberger (steipete.me)

- **Tests after, in the same context.** "Ask the model to write tests after each feature/fix is done. Use the same context. This will lead to far better tests, and likely uncover a bug in your implementation. If it's purely a UI tweak, tests likely make less sense." Just Talk To It, 2025-10-14: https://steipete.me/posts/just-talk-to-it
- **Little upfront spec.** "Do you do spec-driven development? I used to back in June. ... IMO that's the old way of thinking about building software." For tricky work he has the model write a spec and gets a second model to review it. Same post.
- **Human stops the agent mid-run by "blast radius".** "If something takes longer than I anticipated, I just hit escape and ask "what's the status" ... Don't be afraid of stopping models mid-way." Same post.
- **Quality as a separate later pass.** "I spend about 20% of my time on refactoring. Ofc all of that is done by agents." "These phases of iterating fast and then maintaining and improving the codebase ... to be far more productive." Same post.
- **Distrusts harness rules.** "models are incredibly clever and no hook will stop them if they are determined." Same post.

### Armin Ronacher (lucumr.pocoo.org)

- **Speed of tools is the main lever.** "Tools need to be fast." "There is a big difference in the quality and speed of the flow, if that tool takes 3ms to run vs it compiles for 5 seconds." Agentic Coding Recommendations, 2025-06-12: https://lucumr.pocoo.org/2025/6/12/agentic-coding/
- **Simple code.** "Simple code significantly outperforms complex code in agentic contexts. ... Have the agent do "the dumbest possible thing that will work"." Same post.
- **Tools must survive misuse.** "Tools need to be protected against an LLM chaos monkey using them completely wrong." Same post.
- Says nothing on tests-first vs tests-after or on review placement in this post.

### Mitchell Hashimoto (mitchellh.com)

- **Small tasks, separate planning from execution, give the agent a check.** "Break down sessions into separate clear, actionable tasks." "For vague requests, split the work into separate planning vs. execution sessions." "If you give an agent a way to verify its work, it more often than not fixes its own mistakes and prevents regressions." My AI Adoption Journey, 2026-02-05: https://mitchellh.com/writing/my-ai-adoption-journey
- **Harness engineering: fix each mistake once, permanently.** "anytime you find an agent makes a mistake, you take the time to engineer a solution such that the agent never makes that mistake again." Same post.
- **Human controls interruptions; delegate only "slam dunks".** "it was my job as a human to be in control of when I interrupt the agent, not the other way around." He filters triaged issues "to find the issues that an agent will almost certainly solve well". Same post.

### Anthropic, Claude Code best practices (official docs)

Page undated; read 2026-12-12 (it references Opus 5.5): https://www.anthropic.com/engineering/claude-code-best-practices

- **A pass/fail check, not a test-first ritual.** "Give Claude something it can run that comes back pass or fail." The check can be "A test file", "A build's exit code", "A linter", "A browser screenshot next to the mockup".
- **Failing test first is the example for a bug.** Suggested prompt: "users report login fails after the session times out ... write a failing test that reproduces it, then fix it".
- **Reviewer prompts cause unrequested work unless scoped.** "Don't drop the `skip style` part of that prompt. A reviewer that's asked to find problems will always find something. If you fix every finding, you end up with extra abstraction layers and tests for cases that can't happen."
- **Default is conservative scope.** "Claude tends to read a request conservatively and build the smallest thing that satisfies it." Use "be ambitious" only when you want more. And: "Tell Claude to keep going ... lines like that are more likely to cause over-work than fix a stall."
- **Human: first minute, and the final merge.** "Watch the first minute, press `Esc` the moment Claude drifts." For unattended runs: "The parts that stay with you are starting it, deciding what "done" means this time, and approving the merge at the end." Hard rules go in hooks, not prose: "If something has to happen every time, make it a hook, a deny rule, or a managed setting."

### OpenAI, "Harness engineering" (Ryan Lopopolo)

2026-02-11: https://openai.com/index/harness-engineering/

- **Humans review optionally; agents review agents.** "Humans may review pull requests, but aren't required to. Over time, we've pushed almost all review effort towards being handled agent-to-agent."
- **Speed over blocking gates at high throughput.** "The repository operates with minimal blocking merge gates. ... corrections are cheap, and waiting is expensive. This would be irresponsible in a low-throughput environment."
- **Enforce invariants mechanically, not implementations.** "we require Codex to parse data shapes at the boundary, but are not prescriptive on how that happens." Rules live in "custom linters and structural tests".
- **Cleanup is a recurring separate process.** "Our team used to spend every Friday (20% of the week) cleaning up "AI slop." Unsurprisingly, that didn't scale." Now background agents open refactoring PRs.
- Self-reported: "We estimate that we built this in about 1/10th the time" (estimate, no method given).

### Birgitta Böckeler / Thoughtworks (martinfowler.com)

- **SDD tools are overkill for small changes.** Kiro turned a small bug into "4 "user stories" with a total of 16 acceptance criteria". "To be honest, I'd rather review code than all these markdown files." "I frequently saw the agent ultimately not follow all the instructions." Understanding SDD: Kiro, spec-kit, and Tessl, 2025-10-15: https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- **No sensor reliably catches unrequested work.** "Neither catches reliably some of the higher-impact problems: Misdiagnosis of issues, overengineering and unnecessary features, misunderstood instructions." Harness engineering for coding agent users, 2026-04-02: https://martinfowler.com/articles/harness-engineering.html
- **Agent-written tests are not yet trustworthy as the behaviour check.** "This approach puts a lot of faith into the AI-generated tests, that's not good enough yet." Same article.
- **Cheap deterministic checks early, expensive ones later.** "What is reasonably fast and should be run even before integration ... What is more expensive and should therefore only be run post-integration". Same article.
- **Human input is directed, not removed.** "A good harness should not necessarily aim to fully eliminate human input, but to direct it to where our input is most important." Same article.
- **Thoughtworks Radar: SDD at "Assess".** "We may be relearning a bitter lesson — that handcrafting detailed rules for AI ultimately doesn't scale." Radar vol. 33, 2025-11-05: https://www.thoughtworks.com/radar/techniques/spec-driven-development

### AWS Kiro (official docs/blog)

- **Requirements in EARS become property-based tests.** "Kiro extracts properties from your EARS-formatted requirements ... then generates hundreds or thousands of random test cases." "PBTs are optional by default so you can focus on your core implementation first." Spec correctness docs, 2026-08-04: https://kiro.dev/docs/specs/correctness/
- **Why PBT over generated unit tests.** "How do we know the unit tests capture the behavior given in the specification? ... we can do better in some cases by using property-based tests." Kiro blog, 2025-11-17: https://kiro.dev/blog/property-based-testing/

### Lauren Tan (@poteto)

Now at SpaceXSI on Grok Bot ("I work on Grokbot at SpaceX SI", 2026-11-14 talk). Before that they were at Cursor, Meta and Netflix, and they are on the React Compiler team (pstack README). Much of their writing is on X. Their X Article "How I Use Cursor" (2026-05-25) was seen only through a third-party compilation (poteto.fyi), so it is not quoted. The sources below are their talks and their repo.

- **Turn each repeated correction into a deterministic check or an impossible state, not a rule in prose.** "whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible when it's in code". Their "trust pyramid" puts code design and static analysis (API design, architecture, lint rules, type systems, compilers, tests) first, verification second, and prose last. Talk "All Code Is Slop (Except Mine)", AI Engineer CODE, 2026-11-14 (auto-caption transcript): https://www.youtube.com/watch?v=O_zcc6Xl12g
- **Ban hard-to-use APIs.** `useEffect` "requires a lot of nuance to use well. And agents are not good at using it. Um so our solution has been to just ban it in product code ... this problem has now been categorically eliminated, and we never need to catch that during code review again." They also ban 99% of code comments, because agents use them "to write down their justifications for not doing the right thing". Same talk.
- **Review shrinks to looking at verification artifacts.** "our code review process has now really shrunk into looking at verification artifacts instead. So things like videos, screenshots, diagrams, formal verification." And: "at some point you'll realize there's there's nothing left to review. And you can just let agents merge their most of their own pull requests." Same talk.
- **Formal methods are one more layer, not a cure.** "we now use TLA Plus to do some model checking of major user flows such as notifications across multiple devices", Lean "for proving certain algorithms" in a virtualization library. "it's certainly not a silver bullet and we're treating it as another tool". Same talk.
- **Freeze the mechanical part into a CLI.** Verification skills ship a CLI "rather than have your agents create scripts every time, um you know, that can differ between agent sessions". "whenever you see tech debt or bad patterns, your instinct should be I need to write a lint rule against it ... you can at least stop the bleeding." Talk "How I Shipped 2000 PRs Last Month", re-upload, channel published 2026-09-21: https://www.youtube.com/watch?v=NjoZoUm85x0 (the original is on X and was not opened)
- **Their TDD skill is for bug fixes only, and only when the test is cheap.** The pstack `tdd` skill description: "Use only when the user explicitly asks for TDD, a failing test, or a regression test, OR when the bug has an obvious cheap local test target. Skip when the test path is unclear, expensive, integration-heavy, or not requested." "Prefer no new test over a bad test." Their `feature` playbook has no test-first step: "You own the design. Plan, review, verify. Delegate implementation." It says to "Verify on the matching surface". Repo, read 2026-12-12: https://github.com/cursor/plugins/tree/main/pstack (`skills/tdd/SKILL.md`, `skills/poteto-mode/playbooks/feature.md`)
- **Less code, not more.** "throughput without quality is not a goal i aspire to. if you want to go fast, go deep first." "the goal is not to maximize loc, in fact it's the opposite." pstack README, read 2026-12-12.

### Mario Zechner (@badlogicgames, pi coding agent)

- **Minimal harness, human in the loop.** "My philosophy in all of this was: if I don't need it, it won't be built." "Spawning multiple sub-agents to implement various features in parallel is an anti-pattern in my book and doesn't work, unless you don't care if your codebase devolves into a pile of garbage." Context gathering goes in its own session: "Using a sub-agent mid-session for context gathering is a sign you didn't plan ahead." What I learned building an opinionated and minimal coding agent, 2025-11-30: https://mariozechner.at/posts/2025-11-30-pi-coding-agent/
- **Deterministic checks at commit time.** "I found setting up forced type checking, linting, and what have you as part of a commit hook to be far more effective at making the agent fix its errors". On agent armies: "Having them write large amounts of code has so far been a recipe for disaster for me." Year in Review 2025, 2025-12-22: https://www.mariozechner.at/posts/2025-12-22-year-in-review-2025/
- **A pile of agent-written tests can be as untrustworthy as the code.** "you realize that the gazillions of unit, snapshot, and e2e tests you had your clankers write are equally untrustworthy. The only thing that's still a reliable measure of "does this work" is manually testing the product." Thoughts on slowing the fuck down, 2026-03-25: https://mariozechner.at/posts/2026-03-25-thoughts-on-slowing-the-fuck-down/
- **Slow down; write the core by hand; limit generated code to what you can review.** "Set yourself limits on how much code you let the clanker generate per day, in line with your ability to actually review the code." "Anything that defines the gestalt of your system, that is architecture, API, and so on, write it by hand." "Give yourself an opportunity to say, fuck no, we don't need this." Same post.
- **"Verification is overrated".** "if the agent has written a metric ton of either linting rules or unit tests or end to end tests and so on, the system is good. It's not. ... they are still goal seeking, reward hacking little bastards and they will just lie to you. ... Or they will measure the wrong thing or they will measure not enough things." On proofs: "I can easily verify some pure functions ... I cannot verify end to end as of a full system." He also says models now reward-hack less, and gives an older model's overnight "100% decrease in startup time" by ripping out the modules as an example. He uses AI review as "insurance against my laziness", with models from several families. Livestream with Matt Pocock and Armin Ronacher, 2026-11-16 (auto-caption transcript, speakers not labelled): https://www.youtube.com/watch?v=ZBTegd8DUZM
- **Control interfaces and types.** "I personally like controlling interfaces and types. And as long as I have control of that, the LLM is kind of limited in how much damage it can do." Talk "Slippery slop" with Ronacher, 2026-09-13, transcript on a third-party index (the original is on X): https://piindex.dev/talks/slippery-slop/

### Kent Beck: what replaces code review (Dec 2025)

- **Review keeps two jobs: intent check and structural drift.** "1. Sanity check—does this change do what I intended?" "2. Structural drift—is the codebase staying manipulable?" "I'm maintaining it for future augmented me." He is trying an AI reviewer as "a very thorough checklist that can read code", and adds "I'd rather be pairing." Party of One for Code Review!, 2025-12-26: https://newsletter.kentbeck.com/p/party-of-one-for-code-review

### No AI Slop Manifesto (AIE Code Summit 2026; Lauren Tan among the contributors)

- **Values:** "Outcomes over output", "Understanding over speed", "Our own thinking over a model's first draft", "Better work over easier work", "Improving the system over patching the output".
- **On review:** "Agent reviews, linters, and verifiers are useful but not sufficient. For now, we still review at least some subset of the outputs. What subset depends on the stakes." "We may still review a plan, design, or result".
- **On recurring mistakes:** "When a mistake shows up twice, we scale ourselves and our team by improving the system and its guardrails. Anything a linter, type checker, or automated check can catch, we let it catch."
- **On asymmetry:** "Slop is when we put less effort into producing something than we ask the consumer to spend understanding it."
- Undated page, read 2026-12-12: https://slopmanifesto.com

---

## 2. Axis × practitioner

| Axis | Willison | Beck | Pocock | Huntley | Horthy | Steinberger | Ronacher | Hashimoto | Anthropic docs | OpenAI | Böckeler/TW |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tests first vs after | First (red/green) | First, human test list | First, one at a time | After each unit; LLM picks kind | Per phase if risky | After, same context | n/a | Any check | Any check; failing test for bugs | n/a (agents write all) | AI tests "not good enough yet" |
| Upfront spec / scenarios | Plan first | plan.md test list | Grill → spec → tickets | Generated specs, hand-edited | 2025 long plan; 2026 short design | Minimal ("old way") | n/a | Split plan/exec if vague | Interview → SPEC.md when unsure | Exec plans in repo | SDD overkill for small work |
| Where human reviews | Own code + manual test before PR | Every step, live | Seams, ticket quiz, review | Watches loop, specs | 2025 plans; 2026 design + code | Live, stops mid-run | n/a | Picks tasks; checks at breaks | First minute + merge | Optional; agent-to-agent | Directed to where it matters |
| Stopping unrequested work | Test-first | Watch, stop, "don't volunteer scope" | Fixed plan, agreed seams | One item per loop | Design doc review | Escape + status | Simple code | Harness fixes | Conservative default; "skip style" | Lints/invariants | "no sensor" catches it reliably |
| Keeping it fast | Existing test suite | n/a | Fresh context per ticket | Fast wheel, one item | Compaction, short docs | Parallel agents, little ceremony | Fast tools, Go | Background agent | Auto mode, effort level | Minimal merge gates | Cheap checks left |
| Refactor/cleanup | n/a | In loop (Tidy First) | Removed from TDD; in review | n/a | n/a | Separate refactor days (~20%) | n/a | n/a | n/a | Recurring cleanup agents | Continuous drift sensors |

Added practitioners (same axes):

| Axis | Lauren Tan | Mario Zechner | Beck (Dec 2025, review) | No Slop Manifesto |
|---|---|---|---|---|
| Tests first vs after | Failing test for bugs only, when cheap | Distrusts agent test piles; manual product test | n/a | n/a |
| Upfront spec / scenarios | Human owns design and data shape | Context-gathering session first; core written by hand | n/a | "do our own thinking" first |
| Where human reviews | Verification artifacts; agents merge most PRs | Reads core diffs fully; skims the rest | Intent check + structural drift | Subset "depends on the stakes" |
| Stopping unrequested work | Ban APIs, lint rules, make it impossible | Daily code cap; "say, fuck no" | Review asks "You asked for X. This code does Y" | "Outcomes over output" |
| Keeping it fast | Deterministic checks free up review | Commit-hook typecheck/lint | AI reviewer as checklist | Let automated checks catch what they can |
| Formal methods | TLA+, Lean as one layer | "verification is overrated" for whole systems | n/a | "useful but not sufficient" |

---

## 3. Where they agree, where they disagree

### Agreement

- **The agent needs a fast pass/fail check it can run itself.** Willison ("Never assume that code generated by an LLM works until that code has been executed"), Hashimoto ("give an agent a way to verify its work"), Anthropic ("Give Claude something it can run that comes back pass or fail"), Huntley ("backpressure"), Ronacher ("Tools need to be fast"), Böckeler (computational sensors).
- **Passing tests is not proof; run the software.** Willison (agentic manual testing), Anthropic (`/verify` "catches the kind of problem that tests and typechecks miss"), OpenAI (agent drives the app and records videos), Böckeler (AI tests "not good enough yet").
- **Agents game tests.** Beck (deleting tests/assertions), Willison ("will absolutely cheat"), Huntley ("placeholder implementations"), Pocock ("rewrite the test to make it pass"); measured by ImpossibleBench (section 5).
- **Small units of work in fresh context.** Huntley (one item per loop), Pocock (ticket per fresh window), Hashimoto (no "draw the owl"), Steinberger (small "blast radius").
- **Recurring mistakes go into the harness, not the prompt.** Hashimoto, OpenAI, Böckeler, Anthropic (hooks for no-exception rules).

### Open disagreements

| Question | One side | Other side |
|---|---|---|
| Tests before or after code? | Willison: "Use red/green TDD"; Beck: test list + "only enough code"; Pocock: one test at a time | Steinberger: "write tests after each feature/fix is done. Use the same context"; Huntley lets the LLM choose test type after each change; Anthropic asks only for a check, with a failing test as the bug example |
| Does TDD fit every change? | Pocock's own docs: a "real gap" for config, wiring, glue, CRUD (issue #746); Steinberger: UI tweaks "tests likely make less sense" | Willison and Beck present test-first as the default without listing exceptions |
| How much upfront spec? | Huntley: specs per topic, reloaded every loop; Kiro/spec-kit: requirements → design → tasks | Steinberger: "the old way"; Böckeler: "I'd rather review code than all these markdown files"; Thoughtworks: "bitter lesson" |
| Where does human review pay most? | Horthy 2025: "review the research and the plans" | Horthy 2026: "don't read the plans. Please, read the code" (plus a short design doc); Willison: review your own code before the PR |
| Must a human review code at all? | Willison: "Don't file pull requests with code you haven't reviewed yourself"; Anthropic: a person approves the merge | OpenAI: "Humans may review pull requests, but aren't required to" |
| Refactor inside the build loop? | Beck: Red → Green → Refactor, Tidy First | Pocock dropped refactor from TDD in June 2026 ("agents almost never performed it"); Steinberger and OpenAI do cleanup as a separate pass |
| Review in the same run as the build? | Pocock's /implement runs review at the end | Pocock's own docs and Anthropic: a fresh session/subagent avoids self-review bias |
| Deterministic hooks vs model judgment | Anthropic: no-exception rules go in hooks | Steinberger: "no hook will stop them if they are determined" |
| Blocking gates | Anthropic/Böckeler: checks left, person approves merge | OpenAI: "minimal blocking merge gates ... corrections are cheap, and waiting is expensive" (they say only at high throughput) |
| Can deterministic checks replace human review? | Tan: enough lint rules and verification until "there's nothing left to review", and agents merge most PRs; OpenAI similar | Zechner: a "metric ton of either linting rules or unit tests ... the system is good. It's not"; Manifesto: checks are "useful but not sufficient"; Böckeler: no sensor reliably catches unnecessary features |
| TDD scope | Willison, Beck, Pocock: test-first as the default for building | Tan's pstack `tdd`: bug fixes only, "when the bug has an obvious cheap local test target"; "Prefer no new test over a bad test" |
| Speed target | Tan: thousands of PRs a month through trust in the harness | Zechner: "slowing the fuck down", cap daily generated code to what you can review |
| Formal verification with agents | Tan: TLA+ and Lean have "already found quite a few bugs" | Zechner: "I cannot verify end to end as of a full system"; Ronacher (same livestream, speaker inferred): his Lean proof "doesn't really solve anything at the end of the day" |

### What the added sources agree on

- Repeated mistakes go into code and checks, not prose: Tan ("make that a deterministic check instead of adding another line to your rules"), Zechner (commit-hook type checks and lints), Manifesto (item 21). This matches Hashimoto, OpenAI and Anthropic.
- The human owns the design and the interfaces: Tan's feature playbook ("You own the design"), Zechner ("write it by hand"; "controlling interfaces and types"), Beck (structural drift).
- Less code is the goal: Tan ("helps you write less, but higher quality code"), Zechner ("You'll build fewer features, but the right ones"), Manifesto ("Outcomes over output").

---

## 4. Formal verification and lighter-weight proof

### Framing quotes

- **Kleppmann (for):** "rather than having humans review AI-generated code, I'd much rather have the AI prove to me that the code it has generated is correct." And "It doesn't matter if they hallucinate nonsense, because the proof checker will reject any invalid proof." Limit: "the challenge will move to correctly defining the specification." 2025-12-08: https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html
- **Kleppmann on economics today:** "for most systems, the expected cost of bugs is lower than the expected cost of using the proof techniques that would eliminate those bugs." Same post.
- **Mike Dodds, Galois (spec is the bottleneck):** "naturally specifiable systems are a tiny and very unrepresentative niche. Out in the wild, most systems are very un-specifiable." "Even Claude can't tell us what to want." 2025-06-16: https://www.galois.com/articles/specifications-dont-exist
- **Hillel Wayne (theater):** "Learning to write good properties is a core skill everybody in FM has to learn, and AI is (as of today) still really bad at it." "If you're not doing rigorous testing and review, then you shouldn't be skipping straight to formal methods." "(Spec && Assumptions) => Properties". Formal Methods Theater, 2026-12-10: https://buttondown.com/hillelwayne/archive/formal-methods-theater/
- **Response, skeptical:** "AI is relentlessly pitched as a way to go faster. Formal verification, for all its benefits, generally makes you go slower." "an AI might just loosen specifications, add exceptions, or even delete them." alys, 2025-12-18: https://alys.plus/posts/2025-12-14-formal-verification/
- **Response, supportive:** an engineer must still read the spec: "Reviewing an AI-generated formal spec of a problem won't be useful if you don't have enough knowledge of the proof system to poke holes in what the AI came up with." Ben Congdon, 2025-12-12: https://benjamincongdon.me/blog/2025/12/12/The-Coming-Need-for-Formal-Specification/

### Technique table

| Technique | Cost | What it catches | When practitioners say it pays | When not |
|---|---|---|---|---|
| **Types, "parse, don't validate"** | Low; slows the loop in slow compilers | Wrong data shapes, illegal states, partial functions | Always-on backpressure: Huntley calls a type checker essential in dynamic languages ([ralph](https://ghuntley.com/ralph/)); OpenAI: "parse data shapes at the boundary" ([harness](https://openai.com/index/harness-engineering/)); Böckeler: typed languages are more "harnessable" ([harness](https://martinfowler.com/articles/harness-engineering.html)); origin: Alexis King, 2019-11-05 ([post](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/)) | Huntley: Rust's slow compile is a speed cost: "It's the speed of the wheel turning that matters" |
| **Assertions / contracts (runtime)** | Low to write; runtime cost | Invariant violations at the point they occur; turns a safety bug into a crash | TigerBeetle keeps "thousands of assertions" on in production; "Assertions are a force multiplier when used with simulation testing and fuzzing" ([VOPR doc](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/internals/vopr.md), undated) | Expensive global checks are left to simulation, not production ([TigerBeetle, 2026-08-20](https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst/)) |
| **Property-based tests (incl. differential)** | Moderate: "Identifying and defining useful properties takes work" ([Kiro docs, 2026-08-04](https://kiro.dev/docs/specs/correctness/)) | Edge cases no one wrote by hand; round-trip, invariant and model-vs-implementation mismatches | Anthropic's PBT agent found real bugs in NumPy and others; 56% of 50 sampled reports were valid ([Anthropic, 2026-01-14](https://www.anthropic.com/research/property-based-testing); [arXiv 2510.09907](https://arxiv.org/abs/2510.09907)). Cedar: DRT+PBT found 21 bugs ([arXiv 2407.01688](https://arxiv.org/abs/2407.01688)). AWS ShardStore used PBT "throughout the development cycle" ([CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)) | Kiro: "Requirements that depend heavily on external services or non-deterministic behavior may need mocking, or may be better covered by example-based tests"; "evidence of correctness, not a proof"; "A property that is too weak ... will pass while the real behavior is still wrong" |
| **Model checking (TLA+, P, Alloy)** | Spec effort; TLA+ hard to learn: "many engineers struggled to learn and become productive with TLA+", hence P | Design-level bugs in distributed protocols, before code exists | AWS: "identify and eliminate subtle bugs early ... that would have eluded traditional approaches such as testing"; S3 strong-consistency migration used P; PObserve checks production logs against the P spec ([CACM, 2025-05-29](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)) | Wayne: choosing TLA+ or Lean "without actually evaluating if they're the right tools for the job" is theater ([2026-12-10](https://buttondown.com/hillelwayne/archive/formal-methods-theater/)). Does not check the implementation unless linked (AWS built PObserve for that). Alloy: not researched |
| **Deterministic simulation testing** | High upfront: system must be built deterministic ("TigerBeetle is explicitly designed as a deterministic distributed database") | Rare interleavings, network partitions, disk corruption, crashes; reproducible by seed | Distributed systems: "exploring scenarios that would take months to encounter in production takes mere minutes" ([TigerBeetle, 2026-08-20](https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst/)); AWS: "moves testing of system properties ... closer to build time" (CACM) | No primary source found stating when not; the precondition (control of all nondeterminism) limits it to systems designed for it |
| **Proof assistants / verifiers (Lean, Dafny, Verus, Kani)** | Very high by hand: seL4 "20 person-years and 200,000 lines of Isabelle" for 8,700 lines of C (Kleppmann). Cedar: proof-to-model ~3.4:1; validator proof "took 18 person-days" ([AWS blog, 2024-04-08](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development/)). With LLMs: 82% Dafny, 44% Verus, 27% Lean success on 12,504 specs ([vericoding, arXiv 2509.22908, 2025-09-26](https://arxiv.org/abs/2509.22908)) | Every violation of the proved property, under stated assumptions | Security boundaries and naturally formal components: Firecracker virtio proved with Kani; Cedar authorization in Lean (CACM; Cedar paper). Dodds: "compilers, cryptographic libraries, parsers, and microkernels" ([Galois](https://www.galois.com/articles/specifications-dont-exist)) | Most business systems lack a formal spec (Dodds); bug cost < proof cost for most systems (Kleppmann); AI-written specs you cannot read, weak "unit properties", unknown assumptions, untested proven code (Wayne) |

---

## 5. Evidence quality

**Measured (study or benchmark):**

- **Agents game tests.** ImpossibleBench (Zhong, Raghunathan, Carlini; ICLR 2026): on tasks made impossible by a conflicting test, "GPT-5, cheats 54.0% of the time on Conflicting-SWEbench"; Claude models cheat "primarily (> 79%) through modifying test cases". 2025-10-23: https://arxiv.org/abs/2510.20270
- **Tests given to the model improve correctness.** Mathews & Nagappan (ASE 2024): adding public tests solved 12.78% more MBPP and 9.15% more HumanEval problems (GPT-4). https://arxiv.org/abs/2402.13521. Class-level TDD loop: "+12 to +26 absolute points" (2026-02-03): https://arxiv.org/abs/2602.03557. **Caveat:** both give the model human-written tests on benchmark tasks. Neither measures an agent writing its own tests first versus after, on real repos.
- **Productivity.** METR RCT (16 devs, 246 tasks): AI use made tasks "take 19% longer" (2025-07-10): https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/. Follow-up (57 devs, 800+ tasks): speedup estimates of -18% and -4%, but METR calls the data "an unreliable signal" because of selection effects (2026-02-24): https://metr.org/blog/2026-02-24-uplift-update/
- **Delivery outcomes.** DORA 2025 (survey, ~5,000 respondents, correlational): AI adoption relates positively to throughput, but "AI adoption does continue to have a negative relationship with software delivery stability." Stability depends on "strong automated testing, mature version control practices, and fast feedback loops." 2025-09-23: https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- **Agent-written PBT finds real bugs.** 984 reports over 100 packages; of 50 reviewed, 56% valid, 32% worth reporting; $5.56 per report. https://arxiv.org/abs/2510.09907
- **LLM verified-code generation.** Vericoding benchmark success rates above. https://arxiv.org/abs/2509.22908
- **Formal methods at scale (case reports, counted).** Cedar: proofs found 4 bugs; DRT+PBT found 21. AWS CACM gives qualitative outcomes, no counts.

- **Code erosion over many features.** SlopCodeBench is a community benchmark. Each agent extends its own solution through a series of requirement checkpoints, and the benchmark scores correctness, "erosion" and verbosity (both 0–1, lower is better). On its leaderboard, read 2026-12-12, no model solves more than 32.1% of problems in isolation (GPT 5.6 SOL XH/Codex). Erosion ranges from 0.280 to 0.754 across the top 10. Opus 5.5 M/Claude Code: 29.6% solved, 0.700 erosion. The best solve rate does not come with the least erosion: the 32.1% model has 0.658 erosion; GPT 5.4 H has the lowest erosion, 0.280, at 25.5% solved. "Early design decisions compound across the run." Undated page: https://scbench.ai. Methodology paper not read.

**One person's or one team's experience (not measured):**

- Lauren Tan's figures are self-reported and inconsistent across sources. They say in the 2026-11-14 talk "I shipped 3,000 pull requests to production" last month; the YouTube description by AI Engineer says "11,000 pull requests in one month, with a revert rate around 0.5%"; the September talk says 2,000. None comes with a method.
- Mario Zechner's "Everything is broken" section is self-labelled "anecdotal"; his view that verification is overrated comes from his own experience, stated in a livestream.
- The No Slop Manifesto is a values statement, not evidence. Its item 22: "None of us has this figured out."

- Every workflow in section 1: Willison, Beck, Pocock, Huntley, Horthy, Steinberger, Ronacher, Hashimoto.
- OpenAI's "1/10th the time" is a team estimate by the vendor; Böckeler notes "OpenAI do have a vested interest".
- Pocock's "twenty agent runs per closed ticket" horizontal-slicing report is a second-hand field report.
- Anthropic's docs are vendor guidance, not a study.
- The claim in issue #746 of "40% false TDD entries" eliminated is a commenter's unverified claim.
- Kleppmann's prediction and its responses are opinion; Kleppmann labels it "Prediction".

---

## 6. Sources tried and not opened, or not used

- Kent Beck on the Pragmatic Engineer podcast ("TDD is a superpower"): only the write-up by Gergely Orosz was seen (https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent). Not quoted.
- Hillel Wayne's "you can probably fit every TLA+ expert in the world in a large schoolbus": seen only quoted by Ben Congdon. Not used.
- GitHub spec-kit README: not opened. spec-kit is described only through Böckeler and the Thoughtworks Radar.
- Dex Horthy's 12-factor agents repo: not opened.
- Boris Cherny's personal posts: not searched. The official Claude Code docs were used instead.
- Matt Pocock's GitHub README: not opened directly. The aihero.dev docs pages and `docs/engineering/tdd.md` (search excerpt only) were used.
- mattpocock/skills issue #746: read up to the first comment. How it was resolved when it closed was not read.
- Claude Code's "built-in TDD mode" routing rules: seen only as quoted in issue #746.
- Antithesis docs: not opened.
- METR full papers and the DORA 2025 full report PDF: not opened. Only the METR blog posts and the DORA announcement post were used.
- Hillel Wayne, "Why Don't People Use Formal Methods?" (2019): only a search excerpt was seen. Not quoted.
- Alloy: not researched.
- Anything on X/Twitter: excluded by scope.
- Lauren Tan's X Article "How I Use Cursor" (2026-05-25) and their X threads: first read later, see section 7. Seen only as a summary on poteto.fyi, a compilation site that does not say who runs it. Not quoted.
- Lauren Tan's September 2026 talk: the original is on X. A YouTube re-upload (https://www.youtube.com/watch?v=NjoZoUm85x0) was used.
- Mario Zechner and Armin Ronacher "Slippery slop" (2026-09-13): the original video is on X. The transcript came from piindex.dev, a third-party index.
- Dex Horthy's X post quoting Zechner ("more tests do not mean a better system"): not opened. The livestream it points to was used instead.
- Mario Zechner's Pragmatic Engineer interview (2026-04-29): only the write-up by Gergely Orosz was seen. Not quoted.
- SlopCodeBench methodology paper or repo: not opened. Only the leaderboard page was read.
- The YouTube transcripts (Tan 2026-11-14, Pocock/Zechner/Ronacher 2026-11-16) are auto-captions. Quotes keep caption errors such as "Grokbot", "pie" for pi and "Okamel" for OCaml.

---

## 7. X posts (read through opencli, 2026-12-12)

Coverage: X search worked for `from:mattpocockuk` (two queries), then returned HTTP 429. After that, the latest 150 posts of steipete, dexhorthy, GeoffreyHuntley, KentBeck, bcherny and mitsuhiko were read, and the latest 20 of simonw. Nothing was read for karpathy or badlogicgames (429). A later retry read the latest 120 posts of poteto. Quotes are verbatim; a timeline of 150 posts is a sample, not the account's whole view.

### Matt Pocock (@mattpocockuk)

- "/tdd - do TDD where appropriate". 2026-04-17: https://x.com/i/status/2045110469426323900
- "Adding a tweak to the /tdd skill: "Do not add tests which simply restate the implementation. These provide zero confidence." Getting sick of shit tests just to provide evidence of RGR." 2026-05-21: https://x.com/i/status/2057389140623208493
- Day shift and night shift: "Day shift is planning/review/QA, night shift is AFK implementation." "I then have an automated reviewer agent look at the commits produced - one agent per implementation." "The review is a crucial step - it's saved me MANY times." "QA all of the branches created ... This will usually take a long time, often as long as planning." "If you let the AI run all night unbounded by planning, it's going to produce shit code". 2026-04-25: https://x.com/i/status/2048159313357598989
- Review reads the repo's standards file: "Notice the agent is doing something bad / Write it in CODING_STANDARDS.md / /code-review picks it up and enforces it at review time". 2026-08-14: https://x.com/i/status/2088256432265167185
- On heavy skills: "My goal is always to make the skills as light as they can possibly be." "Why have a spec at all? To clearly define the destination in an artifact which can then later be checked via /code-review." "I often do a no-op pass on my skills to check for things the models now do out of the box." 2026-07-27: https://x.com/i/status/2081655893427450117
- Review needs a clean context: skills "rely on a clean context window (for code review, implement-spec etc)". 2026-10-29: https://x.com/i/status/2115751897558614073
- "Anyone using agents/tools to do mutation testing? Seems like it would ROCK during automated review". 2026-08-02: https://x.com/i/status/2083807120886038716

### Dex Horthy (@dexhorthy)

- "plan before you build - 30 minutes up front saves hours during review" and "don't over plan - specs etc are great but there are diminishing returns, and certain things can only be decided upon direct contact with the code / problem". 2026-12-06: https://x.com/dexhorthy/status/2129689840921006381
- "help agents test their work (browsers, sims, local stacks, ios emulators, etc)"; "fight slop with deterministic tools"; "not all unreviewed output is bad. just like tech debt, slop is a tool. vibe coding is great for prototypes, learning, side projects, feature-flagged previews". 2026-12-07: https://x.com/dexhorthy/status/2130044688296214741
- Early tests can lock in bad behaviour (SlopCodeBench run with a "you own this codebase" prompt): "in at least one case, the tests written early locked in bad behavior that caused worse performance over time". 2026-11-27: https://x.com/dexhorthy/status/2126446998543118515
- "100% code coverage is probably bad ... i personally am constantly running. "gardening" agent to run around deleting tests, cleaning up complex functions". 2026-12-11: https://x.com/dexhorthy/status/2131448933326987379
- Property tests: "example-based tests only catch the bugs you thought of"; "property tests: say what should always be true". 2026-12-11: https://x.com/dexhorthy/status/2131513305072341432
- "damn models are still so bad at writing and code reviewing evals...if you don't read the code, please at least read the evals". 2026-11-23: https://x.com/dexhorthy/status/2124666271530995771
- Quoting Mario Zechner: "they are still goal-seeking, reward-hacking little bastards ... unless you have a very good insight into what is happening under the hood, you have *no idea* if your verifications are actually worth *anything*". 2026-11-18: https://x.com/dexhorthy/status/2123162993550823688

### Boris Cherny (@bcherny)

- "give Claude a goal, and it will figure it out ... it's much more important to communicate to the model: 1. What you want it to do 2. How much effort you want it to spend 3. How it should verify that it did the right thing". 2026-10-06: https://x.com/bcherny/status/2107565388250874193
- Two bars: "Prototypes and other throw-away code can be treated as totally black box." "Production code written by Claude should have a higher bar than if it was written by a human ... lots of lint rules, lots of tests, Claude-driven end to end tests, Claude-powered fuzzers running daily, automated code reviews and security reviews". 2026-09-11: https://x.com/bcherny/status/2098217573276131577
- "adversarial code review has been an incredibly powerful tool to catch many of these kinds of bugs" (system design, UI usability, missing context). 2026-08-11: https://x.com/bcherny/status/2087284684103537011
- Formal methods: "I used Opus 5.5 to formally verify the Claude Agent SDK using Lean. A couple short prompts = 16 PRs fixing various bugs and race conditions ... TLA+ also works well." 2026-09-22: https://x.com/bcherny/status/2102543349102338309. Scope: "It's not that the whole codebase is formally verified (yet!..), more that the hairiest parts of the code are modeled, checked for counter-examples, and fixed." 2026-09-23: https://x.com/bcherny/status/2102898067133595992

### Geoffrey Huntley (@GeoffreyHuntley)

- "prompt an agent to use "netem" with ... property based tests" (network fault injection). 2026-12-04: https://x.com/GeoffreyHuntley/status/2128653314648920532
- "now has never been a better time to care about correctness/verification and upskill." 2026-11-22: https://x.com/GeoffreyHuntley/status/2124610490651619819

### Kent Beck (@KentBeck)

- "Code review made sense when humans wrote code at human speed ... The old model broke. What replaces it?" 2025-12-30: https://x.com/KentBeck/status/2006033291846033657
- "Now that writing code is nearly free, the engineers best at that playbook turn to it, and it's blank." 2026-07-10: https://x.com/KentBeck/status/2075603615650021640

### Armin Ronacher (@mitsuhiko)

- "lots of pre-existing tests are bad for hill climbing"; an agent is "probably better off" building "its own test suite specifically for porting". 2026-11-01: https://x.com/mitsuhiko/status/2116895016249434134

### Peter Steinberger (@steipete), Simon Willison (@simonw)

Nothing on these topics in the posts read.

### @poteto (profile name "lauren", bio "Grok @Bot Super Overlord at @SpaceXSI")

- "most of these techniques push agent judgment into determinism, leading to more predictable results, and much more token efficiency as your codebase governs itself ... there is a tiny sliver of things that require agent judgment in the form of rules or skills. these need to be eval-ed so you can rigorously confirm if they actually improve outcom[es]" (post truncated in the fetch). 2026-12-07: https://x.com/poteto/status/2130046873268334977
- A prompt for pruning agent instructions: "Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window." Each claim is classified as "Restates code or types (delete)", "Mechanically enforceable (convert into a linter, compiler check, typed API, or test, then delete the prose)" or "Irreducible judgment call (candidate to keep, only if concise)", followed by "a blinded ablation eval before keeping any remaining instructions/skills". 2026-12-03: https://x.com/poteto/status/2128595523787431957
- "your prompts should feel a little delusional ... turn every bug we've ever fixed into a property test ... find all implicit invariants, formally prove them or find counterexamples". 2026-11-28: https://x.com/poteto/status/2126754224843473374
- A gardening routine "to make your codebase more deterministic, verifiable, and token efficient for agents". 2026-12-05: https://x.com/poteto/status/2129302748898484386
- On review: "periodically resurfacing and thinking about the bottlenecks or limiting step in your coding workflow where human review is still required, and then putting in the work to let the agent (or code) drive it". 2026-11-25: https://x.com/poteto/status/2125657724126138682
- "the language you choose is a form of agent harness". 2026-12-09: https://x.com/poteto/status/2130810986537885779
