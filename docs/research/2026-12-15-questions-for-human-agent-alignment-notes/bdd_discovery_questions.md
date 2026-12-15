# BDD discovery questions for requester-builder alignment

Caveat on sources: most primary pages were read through a fetch tool that returns a model-written summary of the page. Passages marked "quote (fetched)" are close to the page's wording but should be checked against the live page before being quoted externally. Items marked "snippet" come from search-result text only and were not opened.

## Key question 1: Which practices structure the conversation, and what question types does each use?

### Takeaway
Example Mapping (Matt Wynne, Cucumber) is the most concrete primary source. It gives four card types: story, rules, examples and questions. Questions that nobody in the room can answer go on red cards instead of being debated. Three Amigos and Feature Mapping are the framing around it. Adzic's and the BDD Books' question lists were not found.

### Cited Findings
- Example Mapping cards: yellow = the story, blue = rules ("rules that summarise a bunch of examples, or express other agreed constraints about the scope of the story"), green = examples under the rule they illustrate, red = questions nobody in the room can answer. Source: [Wynne, "Introducing Example Mapping" (quote, fetched)](https://cucumber.io/blog/example-mapping-introduction), first published 8 Dec 2015 per the page.
- Examples are named in "Friends episode" style, e.g. "The one where the product is damaged." Same source.
- Unknown outcomes are not examples: "When the outcome (Then) is unclear, you don't have an example, you have a question." Same source.
- Do not debate the outcome in the session: capture the question and move on. "As we discuss these examples, we may uncover questions that nobody in the room can answer." Same source.
- Product person's role: "my preference is for the product person to spend their time and energy in the example mapping session." The Gherkin is written by the other two amigos, and the product person gives feedback on the draft. Same source.
- Prompts for the room, snippet only: "Have we reached the boundaries of the rule?" and "What happens when the rule fails?" — [Xebia, "example mapping steering the conversation" (snippet)](https://xebia.com/blog/example-mapping-steering-the-conversation/). Not opened.
- Red cards written as "What if ..." — snippet only, source not opened: [Xebia (snippet)](https://xebia.com/blog/example-mapping-steering-the-conversation/).
- Three Amigos purpose: "higher quality"; the recommended technique is Example Mapping, which surfaces rules, examples and open questions. [Andy Knight, "The Behavior-Driven Three Amigos" (2017-02-20)](https://automationpanda.com/2017/02/20/the-behavior-driven-three-amigos/). The article gives no question list.
- Feature Mapping principles, snippet only: "Questions challenge everything", "Examples illustrate Rules" (Jan Molak workshop slides drawing on BDD in Action) — [slideshare, "feature mapping workshop" (snippet)](https://www.slideshare.net/slideshow/feature-mapping-workshop/81819661). Not opened.
- Discovery is about conversation; Formulation is Given/When/Then examples; Automation is tooling. Snippet only, from the BDD Books listing: [Leanpub, The BDD Books – Formulation](https://leanpub.com/sh/ZISr26WJ) and [Leanpub, The BDD Books – Discovery](https://leanpub.com/sh/YsjsKxBY). Not opened.
- Effect Mapping ladder (Adzic), snippet only, from a slide summary: why = business goal, who = stakeholder, how = stakeholder activity, what = epic. [Slideshare "Spec by example" (snippet)](https://www.slideshare.net/slideshow/spec-byexample/49931810).

### Inferences
- Example Mapping gives a fixed slot for each thing the builder needs: rules (what is the scope), examples (what happens in a case), and questions (what nobody knows). A requester interview can mirror those slots.
- The requester gives examples and rules; the builder writes the scenarios. That suits a coding agent asking the manager for behaviour and leaving the wording to itself.

### Gaps
- Adzic's own question wording: not found. Snippet-level hints only ("How would you check this?", "What would you do if the system didn't work?") from unverified speaker notes. Read the book, *Specification by Example* (Manning).
- Seb Rose and Gáspár Nagy's Discovery book question list: not found. The BDD Books are paywalled and the search did not return their question text.
- Liz Keogh's question wording: not found. The search returned no exact "Is there a case where" phrase.
- Dan North's "What's in a Story?" full text: not retrieved (the page fetch failed). Only the opening is in snippets: stories are outside-in, scenarios use Given/When/Then.

## Key question 2: What question templates do practitioners recommend?

### Takeaway
The primary sources recommend few scripted question templates. Their guidance is structural: ask for rules, then examples, and treat unknown outcomes as questions. The concrete prompts ("Have we reached the boundaries of the rule?", "What happens when the rule fails?", "What if ...") come from secondary sources.

### Cited Findings
- Wynne gives no formal question template. The rule for handling a gap: an unclear Then is a question, not an example. [Wynne (quote, fetched)](https://cucumber.io/blog/example-mapping-introduction)
- Rule-seeking prompt, snippet: "Have we reached the boundaries of the rule?" and "What happens when the rule fails?" [Xebia (snippet)](https://xebia.com/blog/example-mapping-steering-the-conversation/)
- Red cards start "What if ...", snippet only. [Xebia (snippet)](https://xebia.com/blog/example-mapping-steering-the-conversation/)
- Context question, named but not described: Keogh's "Context Questioning" appears in a Concordion page snippet. [Concordion (snippet)](https://concordion.org/discussing/java/html). Not opened.
- Keogh's claim, snippet only: "If you're not having conversations, you're not doing BDD." [Keogh, InfoQ interview (snippet)](https://www.infoq.com/interviews/keogh-BDD-cynefin)

### Inferences
- Stable prompts across sources: boundary ("where does the rule stop?"), failure ("what happens when it fails?"), and unknown ("what if ...?"). These three map to Example Mapping's rule, example and question cards.
- Templates ask for a case, not a design. None of the sources found asks the stakeholder how to implement something.

### Gaps
- No primary source found with the exact wording of "Can you give me an example?" or "Is there a case where this rule doesn't apply?" in an authored text. Those phrasings appear in the brief only, not in the sources read.
- Verbatim prompts from Wynne's and Adzic's own writing: not retrieved.

## Key question 3: Declarative vs imperative Gherkin: what detail belongs in a business-readable scenario?

### Takeaway
The Cucumber guidance is clear: scenarios describe behaviour and value, not UI steps. Remove clicks, field names and steps that would change when the implementation changes. Keep the actor, the trigger and the outcome in the words the business uses.

### Cited Findings
- "Declarative style describes the behaviour of the application, rather than the implementation details." "A declarative style helps you focus on the value that the customer is getting." [Cucumber, "Better Gherkin" (quote, fetched)](https://cucumber.io/docs/bdd/better-gherkin/). Author not shown on the page.
- Imperative tests "are harder to maintain" because they are "closely tied to the mechanics of the current UI." Same page.
- Example of too much detail: "When I type ... in the email field", "And I press the 'Submit' button". Good version: "When Free Frieda logs in with her valid credentials", "Then she sees a Free article". Same page.
- Test to apply, quoted: "Will this wording need to change if the implementation does?" Same page.
- "procedures belong in the implementation details." Same page.
- Too much implementation makes "harder to understand the intended behaviour it illustrates." Same page.
- Three Amigos article: scenarios are "simple, high-level, and written in plain language." [Automation Panda (2017)](https://automationpanda.com/2017/02/20/the-behavior-driven-three-amigos/) (paraphrase via fetch).
- Wynne's Example Mapping gives examples in "Friends episode" form, which is business-level, not step-level. [Wynne (fetched)](https://cucumber.io/blog/example-mapping-introduction)

### Inferences
- A requester-facing scenario: actor, precondition in business terms, action in business terms, outcome as an observable business result. No field names, buttons, URLs or API calls.
- Too detailed: UI steps ("types", "presses", "clicks"), field names, routes ("/login"), and anything that names a tool or a database.
- The Cucumber "Better Gherkin" page does not set a step count. Length guidance: none found.

### Gaps
- No numeric limit on steps or scenario length was found.
- Dan North's and Adzic's own wording on declarative style: not retrieved.

## Key question 4: What signals show a story is understood well enough?

### Takeaway
Wynne gives the clearest signals: a 25-minute timebox, red and blue card counts, and a thumb vote. A story that takes longer, or has many red cards, is too big or too uncertain. Slice it or send the product person away to do homework.

### Cited Findings
- A well-sized story should be mapped in "about 25 minutes." Longer means "the story may be too big or too uncertain." [Wynne (fetched)](https://cucumber.io/blog/example-mapping-introduction)
- Remedy when it runs long: slice the story, or send the product person away to do homework. Same source.
- Many red cards: "the team still has a lot to learn about the story." Same source.
- Many blue cards: the story is big and complicated and may need slicing. Same source.
- A rule with many examples may be over-complex and might need splitting into multiple rules. Same source.
- After 25 minutes, Cucumber's team runs a quick thumb vote to decide whether the story is ready. Remaining questions may be acceptable if the group considers them minor. Same source.
- Scope is clear "until the group is satisfied ... or we run out of time." Same source.

### Inferences
- Stop criteria for an interview agent, derived from the above: no open red questions on the outcome; each rule has at least one example; no rule has an unbounded set of examples; the requester confirms the outcome of each example.
- A time or turn budget is the Wynne equivalent. The 25-minute figure is for a human group, so the agent's budget should be measured in questions asked, not minutes. That is an inference, not a source claim.

### Gaps
- No numeric threshold for "too many" red or blue cards. Wynne gives the signals, not the counts.
- No study on how many questions an interview should contain.

## Key question 5: Known failure modes (scenarios by engineers alone, over-specification, BDD as tooling)

### Takeaway
The sources agree that the conversation matters more than the tooling, that the product person should join the discovery session, and that too much implementation in a scenario makes it brittle. Evidence that engineers writing scenarios alone fails was not found as a primary claim.

### Cited Findings
- Conversation over tooling, snippet only: Keogh's view that the conversation, not the tooling, is the most important part of BDD. [InfoQ, "bdd conversation not tooling" (snippet)](https://www.infoq.com/news/2014/04/bdd-conversation-not-tooling). Not opened.
- Product person does not write the Gherkin. The other two amigos write it, and the product person reviews it. [Wynne (fetched)](https://cucumber.io/blog/example-mapping-introduction)
- Imperative scenarios break when the UI changes. [Cucumber, "Better Gherkin" (fetched)](https://cucumber.io/docs/bdd/better-gherkin/)
- Rose's Q&A on "Are BDD and test automation the same thing?" addresses whether BDD is just test automation and whether the business-readable documentation is overhead. Topic list only, snippet. [Cucumber blog, Seb Rose (snippet)](https://cucumber.io/blog/authors/seb/authors/2).

### Inferences
- Failure mode: the requester is absent from discovery, so the scenarios become engineers' guesses. The fix is the Example Mapping structure, with the requester giving the examples.
- Failure mode: over-specified scenarios that pin UI or API details. The fix is the declarative test above.
- Failure mode: BDD used only as test tooling. The fix is to keep the discovery conversation as the main artefact, with tests as a by-product.

### Gaps
- No primary source found that quantifies how often engineer-only scenarios fail.
- Full text of the Keogh and Rose pieces on tooling was not read.

## Summary for the agent interview design (inference, not a source claim)
- Ask for rules first, then examples per rule, then unknowns as questions.
- Use the three prompt families the sources share: boundary ("where does this rule stop?"), failure ("what happens when it fails?"), unknown ("what if ...?").
- Record unanswered outcomes as open questions. Do not invent them.
- Write Then as a business outcome. Do not ask about UI, fields, routes or implementation.
- Stop when every rule has examples and no open questions block the outcome, or when the question budget runs out, then report what is open.

## Gaps across the whole note
- Primary texts not opened or not retrieved: Adzic's *Specification by Example*, the BDD Books (Discovery and Formulation), Dan North's full "What's in a Story?", Liz Keogh's blog, John Ferguson Smart's material.
- The Cucumber docs discovery-workshop page redirects to a 404 in the fetch tool. Not read.
- Verbatim question templates from the authors: only Wynne's text was read, and it contains no formal prompt list.
