# Engineer-manager altitude: which decisions go to a manager, which the engineer decides

## Key Question 1: What do staff engineers say about communicating with managers and executives?

### Takeaway
Sources agree that a staff engineer's job includes keeping managers informed, but they give little explicit guidance on which technical decisions to escalate. The usable guidance is: do not surprise the manager, bring information rather than a problem to solve, back opinions with data, and keep a partnership with the manager.

### Cited Findings
- Managers should not be left to learn about staff-level work after the fact. The staffeng guide on staying aligned says "Never surprise your manager" and, if surprises recur, agree on "controls" to stay in sync — [StaffEng, Staying aligned with authority](https://staffeng.com/guides/staying-aligned-with-authority/) (paraphrased by the fetch tool, not a verbatim quote).
- Frame what you bring up as information, not a problem to solve: "Be clear that you're not bringing them a problem to solve, rather conveying information you believe will be useful." — same source (paraphrased).
- "Opinions are helpful, but even more helpful is data when you can find it." — same source (paraphrased).
- Will Larson: "most organizations build their information flows around managers communicating key information to other managers." — [Larson, Managing staff-plus engineers](https://lethain.com/managing-staff-plus-engineers/)
- Larson warns that managers often offload management work onto staff engineers, and says to "minimize the amount and ensure it's a temporary overflow rather than a permanent one." — same source.
- Larson describes the staff-plus relationship with a manager as "a partnership," and notes staff-plus engineers "are going to start leading more, which will sometimes include surprising you." — same source.
- Staff archetypes differ in how close they sit to leadership. Tech Lead "partner[s] closely with a single manager" and is "the first person called when the roadmap needs to be shuffled." Solver is "tightly aligned with executive priorities" and works on problems "identified by organizational leadership as critical." Right Hand "attend[s] their leader's staff meetings" and works "with the borrowed authority of a senior leader." — [StaffEng, Staff archetypes](https://staffeng.com/guides/staff-archetypes/)
- The archetype page says the Architect is "responsible for the direction, quality, and approach within a critical area." Escalation rules are not stated for any archetype. — same source.
- Tanya Reilly's book, per a secondary summary, argues managers belong in major technical decisions because they assign headcount to technical initiatives. — Secondary only: [O'Reilly, The Staff Engineer's Path, ch. 1](https://oreilly.com/library/view/the-staff-engineers/9781098118723/ch01.html) (the primary page returned HTTP 403, so this claim is from a search snippet and is unverified).

### Inferences
- Escalate the decisions a manager can resource, approve or be surprised by: scope, timeline, cross-team commitments, and any decision that changes who else must act. Report everything else after the fact.
- Keep the message to information plus one stated ask. Do not hand the manager an open technical problem.
- Dropping into the manager's staff meeting level of detail is the wrong altitude; the archetype pages describe closeness and alignment, not detail.

### Gaps
- Larson's book *Staff Engineer* and Reilly's book were not read directly; the book chapters returned 403 or were not fetched. No primary text was found that gives an explicit list of what to escalate.
- The Pragmatic Engineer deep dives by Gergely Orosz on staff archetypes and on engineering-manager overlap are paywalled; only search-snippet text was available.

## Key Question 2: Which design-doc or RFC sections are for stakeholders and which are for engineers?

### Takeaway
Google's guidance puts goals, non-goals, alternatives and trade-offs at the centre, and treats detailed design, code and copied schemas as engineer material that a design doc should avoid. The stakeholder-facing part is the decision and its trade-offs, not the design itself.

### Cited Findings
- "A good design document should cover the goals of the design, its implementation strategy, with an emphasis on their individual trade-offs." — [Google SWE book, ch. 10 Design Documents](https://abseil.io/resources/swe-book/html/ch10.html)
- "The best design documents suggest design goals and cover alternative designs, denoting their strong and weak points." — same source.
- Design docs are for decisions, not reference: "Design docs should rarely contain code, or pseudo-code except in situations where novel algorithms are described." — [Industrial Empathy, Design docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)
- "withstand the temptation to copy-paste formal interface or data definitions into the doc." — same source.
- Non-goals are "things that could reasonably be goals, but are explicitly chosen not to be goals." — same source.
- Alternatives are described as "one of the most important" sections, focused on "the trade-offs that each respective design makes." — same source.
- Cross-cutting concerns (security, privacy, observability) should "always be taken into consideration" — same source.
- Length guidance: a large project may run about 10 to 20 pages, and a "mini design doc" of 1 to 3 pages is acceptable for smaller work. Docs should be "short enough to actually be read by busy people." — same source.
- A document "should have, in general, a singular purpose, and stick to it," and "you should avoid discussing design decisions in an API document." — [Google SWE book, ch. 10](https://abseil.io/resources/swe-book/html/ch10.html)
- Review: design discussions "act as a form of code review before any code is written," and are reviewed by domain experts. — same source.
- Nygard-style ADRs have sections Context, Decision, Status, Consequences. Status can be "proposed" "if the project stakeholders haven't agreed with it yet", and Consequences is written so that "Developers and project stakeholders can see the ADRs." — [Nygard, Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

### Inferences
- Stakeholder sections: problem and goals, non-goals, options with trade-offs, and consequences. Each should fit on about one screen.
- Engineer sections: interface and schema detail, code paths, and internal structure. The sources say these belong in code, API docs or the module itself. They are not design-doc content at all.
- So "data schema" and "interfaces" are only manager-level as a boundary decision: that two parts communicate through a given contract, and what that costs to change. The field-level detail is not.

### Gaps
- No Google text found that lists a stakeholder-only and an engineer-only section set; the split above is inferred.
- Uber and Squarespace RFC templates were not fetched.

## Key Question 3: One-way vs two-way door decisions and ADRs: which need stakeholder sign-off?

### Takeaway
Amazon's framing separates reversible decisions (light process, quick, by a small group) from irreversible ones (slow, deliberate). Nygard's ADR template makes architecturally significant decisions the ones that get recorded and shown to stakeholders. Sign-off belongs on the irreversible or structural ones.

### Cited Findings
- From the 2016 Amazon letter: "Many decisions are reversible, two-way doors. Those decisions can use a light-weight process." — [Bezos, 2016 Letter to Shareholders](https://www.aboutamazon.com/md/news/company-news/2016-letter-to-shareholders)
- The Type 1 / Type 2 wording (irreversible: slow and deliberate; reversible: quick, by capable individuals or small groups) is reported in secondary sources as coming from the 2015 letter. Business Insider reports that the 2015 letter says Type 2 decisions "can and should be made quickly by high judgment individuals or small groups" — [Business Insider, Bezos: two types of decisions](https://businessinsider.in/jeff-bezos-there-are-two-types-of-decisions-to-make-and-dont-confuse-them/amp_articleshow/51706758.cms). The primary 2015 letter URL returned HTTP 404, so this quote is unverified against the primary source.
- Bezos's warning, reported secondhand: as organizations grow, they apply the heavy Type 1 process to Type 2 decisions; the bigger danger is the reverse, using the light Type 2 process on Type 1 decisions. — Business Insider (above), secondary.
- Nygard: architecturally significant decisions are "those that affect the structure, non-functional characteristics, dependencies, interfaces, or construction techniques." — [Nygard, Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- Shape Up's betting table gives a fixed budget per cycle: "The pitch defines a specific payout that makes the bet worth making," and "the output of the call is a cycle plan." — [Shape Up, ch. 8](https://basecamp.com/shapeup/2.2-chapter-08)

### Inferences
- Ask for sign-off when a decision is one-way: it changes an interface other teams depend on, a data store that holds history, a dependency with a lock-in cost, or it spends the appetite.
- Decide and report when the choice is reversible inside one module: internal structure, naming, a library within an already chosen stack, function-level logic.
- Mark a decision "proposed" in its record until the people it affects agree (Nygard's Status), so the agent can work ahead on reversible parts while waiting.

### Gaps
- No primary source found that defines a sign-off threshold by role or by cost in currency or person-weeks.

## Key Question 4: What do product engineers ask about a feature request? (Problem, user, metric, scope, non-goals, edge cases; Shape Up appetite, boundaries, rabbit holes, no-gos)

### Takeaway
Shape Up gives the clearest primary list: five ingredients, with appetite as a fixed time budget and rabbit holes and no-gos written down so the builder does not have to ask. Marty Cagan and SVPG were not checked, so the success-metric and discovery questions are unsourced here.

### Cited Findings
- Shape Up's five ingredients of a pitch: "Problem: The raw idea, a use case, or something we've seen that motivates us to work on this." "Appetite: How much time we want to spend and how that constrains the solution." "Solution: The core elements we came up with, presented in a form that's easy for people to immediately understand." "Rabbit holes: Details about the solution worth calling out to avoid problems." "No-gos: Anything specifically excluded from the concept: functionality or use cases we intentionally aren't covering." — [Shape Up, ch. 6 Write the Pitch](https://basecamp.com/shapeup/1.5-chapter-06)
- Appetite is "a time budget for a standard team size," not an estimate: "The amount of time we want to spend on a project, as opposed to an estimate." — [Shape Up, ch. 3 Shaping](https://basecamp.com/shapeup/1.2-chapter-03)
- Shaping starts with "setting boundaries on what we're trying to do." Rabbit hole is defined as "Part of a project that is too unknown, complex, or open-ended to bet on." — same source.
- On rabbit holes: "This is the kind of thing that's not central to the concept, but spelling it out patches a potential rabbit hole." — [Shape Up, ch. 6](https://basecamp.com/shapeup/1.5-chapter-06)
- On no-gos: "given the appetite it was important to mark this as a no-go." — same source.

### Inferences
- The product-side questions that need an answer before build: the problem and who has it, the appetite (how long), what is excluded (no-gos), and the known traps (rabbit holes). Ask the product owner for these four; take the solution shape as the engineer's call.
- A rabbit hole the engineer finds mid-build is a sign to stop and re-shape, not to decide alone. Shape Up's fixed appetite makes that a scope question for the manager.

### Gaps
- Success metric and user-segment questions: no primary source fetched (Cagan/SVPG pages were not checked). Not sourced here.
- The Shape Up no-gos chapter text beyond chapter 6's quotes was not separately confirmed.

## Key Question 5: Which questions are too detailed for a manager (naming, library, function-level) and should be decided and reported?

### Takeaway
No source fetched names library choice or naming as "too detailed" for a manager in those words. The support is indirect: design docs exclude code and copied definitions, and Shape Up keeps the solution loose. Treat the list below as an inference from those sources.

### Cited Findings
- Design docs "should rarely contain code, or pseudo-code" and should not hold copied interface or data definitions. — [Industrial Empathy, Design docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)
- Shape Up's solution is "presented in a form that's easy for people to immediately understand," and the pitch states constraints, not implementation. — [Shape Up, ch. 6](https://basecamp.com/shapeup/1.5-chapter-06)
- A design doc that is "only how we are going to implement it" without trade-offs "may be better replaced by writing the program." — [Industrial Empathy](https://www.industrialempathy.com/posts/design-docs-at-google/)

### Inferences
Synthesis for the agent (the objective's ask), in two lists. These are inferences from the findings above, not quotes.

Manager-level (consult the human before deciding):
- Goals, scope, non-goals and no-gos.
- Appetite: how much time the work may take.
- Trade-offs with lasting cost: anything one-way (see Q3).
- Component boundaries: which parts exist and what each owns.
- Interfaces between teams or services, and how parts communicate: the contract and its cost to change.
- Data: where history is kept and what is permanent, since append-only or migrated data is hard to reverse. Field-level schema is not in this list.
- Why a path was chosen over the listed alternatives.

Engineer-level (decide, then report in one line):
- Function signatures, internal class and module layout, and private helpers.
- Naming of variables, functions and modules inside an agreed boundary.
- Library choice within the stack already in use, when reversible.
- Field-level schema inside one module, and index or query tuning.
- Error handling, retries and logging details that stay inside one component.

Caveat for the agent: the sources do not say schemas or interfaces are manager-level as such. They say the design doc should not contain them. The manager-level part is that a boundary exists and its cost, not its fields. Where a choice is reversible inside one module, it is engineer-level even if it touches the schema.

### Gaps
- No primary source found on how often a manager should be consulted, or a threshold by team size.
- Naming and library-choice classification rests on inference from the design-doc and Shape Up sources above, not on an explicit statement.

## Sources not reached
- Staff Engineer (Larson) and The Staff Engineer's Path (Reilly): book text not fetched; only the secondary and blocked items cited above.
- Pragmatic Engineer articles by Gergely Orosz: paywalled; search snippets only.
- Marty Cagan / SVPG: not checked.
- Uber and Squarespace RFC templates: not checked.
- Amazon 2015 letter primary text: URL returned 404.
