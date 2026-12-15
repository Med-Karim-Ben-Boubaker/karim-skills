# DDD shared language: agreeing terms and the domain model with non-technical stakeholders

Scope: how Domain-Driven Design reaches agreement on terms and the domain model between domain experts or managers and developers. Output feeds an AI coding agent that agrees terms with a human manager, respects a GLOSSARY.md, and asks precise questions.

Source quality: Evans's DDD Reference (2015) and the ddd-crew and EventStorming handbook texts were read directly. Martraire, Hilton, Domain Storytelling and Verraes are partly secondary, and several sources came from search snippets only. Each gap is listed under its question.

## 1. Ubiquitous language: how it is built and kept, and what mismatches signal

### Takeaway
Evans defines the ubiquitous language as a language "structured around the domain model and used by all team members within a bounded context to connect all the activities of the team with the software". Mismatch between experts' speech and code terms is the warning sign. The fix is to speak one language in one bounded context, not to translate between dialects.

### Cited findings
- DDD is summarised as three points: focus on the core domain; explore models in "a creative collaboration of domain practitioners and software practitioners"; "Speak a ubiquitous language within an explicitly bounded context." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Part I
- Definition: "A language structured around the domain model and used by all team members within a bounded context to connect all the activities of the team with the software." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Definitions
- Mismatch signal: "Domain experts use their jargon while technical team members have their own language tuned for discussing the domain in terms of design. The terminology of day-to-day discussions is disconnected from the terminology embedded in the code." Also "even the same person uses different language in speech and in writing." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Ubiquitous Language
- "Translation blunts communication and makes knowledge crunching anemic." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Ubiquitous Language
- Division of duty: "Domain experts should object to terms or structures that are awkward or inadequate to convey domain understanding; developers should watch for ambiguity or inconsistency that will trip up design." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Ubiquitous Language
- Keeping it alive: "Play with the model as you talk about the system. Describe scenarios out loud using the elements and interactions of the model... take those new ideas back down to the diagrams and code." Commit the team to "exercising that language relentlessly in all communication within the team and in the code." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Ubiquitous Language
- Continuous Integration pattern: "Relentlessly exercise the ubiquitous language to hammer out a shared view of the model as the concepts evolve in different people's heads"; use automated tests "to flag fragmentation quickly." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Continuous Integration
- Glossary as a living artefact: Martraire's core recommendation is "Extract the glossary of the ubiquitous language from the source code," with a caveat that it "won't always work in practice." — [Hilton, summarising Martraire](https://hilton.org.uk/blog/living-glossary)
- Martraire's book has a chapter on living glossaries, including "Creating a Glossary Within a Bounded Context." — [Living Documentation, Pearson](https://www.pearson.com/en-us/subject-catalog/p/living-documentation-continuous-knowledge-sharing-by-design/P200000009531/9780134689326) (search snippet only, not read)
- A search snippet attributes to Martraire the view that difficulty creating a living glossary signals that DDD is being done wrong. — [InfoQ, DDD living documentation](https://www.infoq.com/news/2015/06/ddd-living-documentation/) (search snippet only; not verified against the article)

### Inferences
- Evans's test for a mismatch is the gap between how experts talk, how the team designs, and what the code says. A term that exists in only one of the three is a finding to record, not a detail to skip.
- A GLOSSARY.md is the artefact Evans's pattern needs: one language per bounded context, with the context named. Hilton's practice of tagging entries with the bounded context that owns them follows the same logic ([Hilton](https://hilton.org.uk/blog/living-glossary)).

### Gaps
- Evans's book chapter 2 (the full "Ubiquitous Language" text, including its glossary advice) was not read. The reference booklet above is the only Evans text checked.
- Martraire's glossary chapter was not read; the claims above come from secondary sources.

## 2. Facilitator questions: EventStorming, Domain Storytelling, Context Mapping

### Takeaway
Facilitators ask "what happened here?", "what triggers this?", "who triggers it?", and "what happens next?" to build the event sequence. They record conflicts in language as hotspots, not as decisions. Domain Storytelling asks "who does what with what, why". Context mapping asks about influence and dependency between teams. The exact question wording is not fixed in the primary sources.

### Cited findings
- EventStorming handbook: "It's more important to ask 'what happened here?' rather than describing how it happened in terms of purely technical implementation details. If you find it difficult to avoid using software language in the events, then this is often a sign that there are implicit business concepts that need to be made explicit." — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf), events section (the sample's event-naming text)
- Events are written in business language: "'Submitted Order' rather than 'Saved to Database' or 'Clicked Submit.' If people are unsure how to express something in business language instead of technical language, ask one of the business people in the session." — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf)
- Invitation: attend "the right mixture of the ones who know the questions to ask... and the ones who know the answers." Business people "providing information and answering questions (e.g. POs, PMs, stakeholders, subject matter experts)" and others "asking questions (everyone else - programmers, testers, UX, Scrum Masters, etc.)." — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf), 2.7 The Invitation
- Hotspots: "Capture questions and pain points as 'hot spots' to avoid getting bogged down in details at the start." Hotspots capture "Questions" and similar items; a participant writes an unanswered question on a pink sticky so the session is not bogged down. — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf), 2.4 Capturing Questions
- Hotspots are for conflicts: "Conflicts caused by, and not exclusive to, inconsistencies (in language), frictions, questions, dissent, objections, issues or procrastinating going deep to explore for later." — [ddd-crew EventStorming cheat sheet](https://github.com/ddd-crew/eventstorming-glossary-cheat-sheet), Hotspot
- Terminology review step: "Review and clarify any differences in terminology for events (use pink stickies to call out differences)" and "Stack exact duplicates (but don't remove them… yet)." — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf), timeline clean-up
- Facilitator stance: "Know when to step back. Don't do the modelling, guide the modelling." "Interrupt long discussions. Visualise both opinions." "ask both parties if they feel their opinion is accurately represented." — [Verraes, Facilitating Event Storming](https://verraes.net/2013/08/facilitating-event-storming/)
- Example questions asked in sessions: "Is there something missing here? Why is there a gap?", "How does this make money?", "For whom is this event of importance (end user, business, tenant,…)?", "I can't see this particular role, or type of user, in this model. Should they be on here somewhere?" — [Verraes, Facilitating Event Storming](https://verraes.net/2013/08/facilitating-event-storming/)
- Per-event questions used in third-party facilitation guides (search results, not fetched in full): "What triggers this event?" (blue command note) and "Who triggers it?" (yellow actor note); "What happens next?" in timeline review. Found in a search summary of several guides, e.g. [Event storming facilitation, ready-to-release](https://ready-to-release.github.io/eac/explanation/specifications/discovery/event-storming-facilitation). Not Brandolini's own wording; see Gaps.
- Domain Storytelling: the moderator "guides the domain experts by asking questions, for example who does what with what, why." — [Open Practice Library, Domain Storytelling](https://openpracticelibrary.com/practice/domain-storytelling)
- Domain Storytelling: "A Domain Story covers one concrete example." — [Open Practice Library, Domain Storytelling](https://openpracticelibrary.com/practice/domain-storytelling)
- Domain Storytelling purpose: "Domain Storytelling is a technique to transform domain knowledge into effective business software." — [domainstorytelling.org](https://domainstorytelling.org/)
- Context mapping questions, from the ddd-crew context-mapping material: "how does the model of a given system propagate through an application landscape?", "which kind of influence does a certain team have on others?", "who has an influence on a given team?", "how are politics being played?" — [ddd-crew context-mapping](https://github.com/ddd-crew/context-mapping), "Small context maps for explicit questions"
- The ddd-crew modelling process orders the work: Discover ("Discover the domain visually and collaboratively"; "As a starting point, we recommend EventStorming"), then Decompose, Strategize, Connect, Organise, Define ("Define the roles and responsibilities of each bounded context"), Code. Discover involves "People who have domain knowledge", "People who understand product and business strategy", "People who understand the customers' needs and problems", and "Real end users." — [ddd-crew starter modelling process](https://github.com/ddd-crew/ddd-starter-modelling-process)
- Relationship labels: Upstream/Downstream, Mutually Dependent, Free; patterns include Conformist, Anticorruption Layer, Shared Kernel, Partnership, Customer/Supplier, Published Language, Separate Ways, Big Ball of Mud. — [ddd-crew context-mapping](https://github.com/ddd-crew/context-mapping); pattern wording in [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Bounded Context / Published Language

### Inferences
- The questions that build a shared model are causal and sequential ("what triggers this?", "what happens next?"), plus one about the actor ("who?"). They are not technical questions. An agent that asks "what happens before this?" or "who triggers this?" uses the same move.
- Hotspots are a usable artefact for an agent: an unresolved term or question is written down and marked, then resolved later with the right person.

### Gaps
- Brandolini's official list of facilitator questions was not found in a primary source. The EventStorming site fetch returned no questions. "What happens next?" and "What triggers this event?" come from a secondary guide only.
- Domain Storytelling: the official Quick-Start Guide was not readable (the fetch failed with a certificate error). The sentence-numbering and element rules (actor, work object, activity) were not verified against a primary source.
- Context-map questions above come from a workshop-adjacent page; the source does not say they are a standard workshop script.

## 3. Ambiguous or overloaded terms (same word, different meanings across contexts)

### Takeaway
Evans treats the same word with two meanings as a sign of two bounded contexts, not as a term to fix in one place. The fix is to name the context and keep the term consistent inside it. Between contexts, translation or a published language replaces a shared term.

### Cited findings
- Bounded Context problem: "Multiple models are inevitable, yet when code based on distinct models is combined, software becomes buggy, unreliable, and difficult to understand. Communication among team members becomes confused. It is often unclear in what context a model should not be applied." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Bounded Context
- Resolution: "Explicitly define the context within which a model applies... Apply Continuous Integration to keep model concepts and terms strictly consistent within these bounds." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Bounded Context
- Definition of context: "The setting in which a word or statement appears that determines its meaning. Statements about a model can only be understood in a context." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Definitions
- Between contexts: "The translation between the models of two bounded contexts requires a common language." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Published Language
- Event naming disagreement is recorded, not decided: "use pink stickies to call out differences" in event terminology — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf)
- Glossary scope can be cut to the part a context owns: Hilton's team "limited our glossary's scope to terms the user interface uses, for maintainability" and tagged entries "with bounded contexts that indicate their ownership." — [Hilton, Living glossary](https://hilton.org.uk/blog/living-glossary)

### Inferences
- Detection in practice (inferred, not sourced as a method): look for one term that two people define differently, or a term that changes between a document and the code. Evans's CI-test idea suggests a check that fails when one term is defined twice in the same context.
- The agent should ask "which context does this term belong to?" before it accepts a definition.

### Gaps
- No primary source gave a detection procedure for overloaded terms. The rules above are Evans's framing plus EventStorming's hotspot practice. A tool-based detection (e.g. a build-time glossary check) is suggested by Hilton but was not validated.

## 4. What a business stakeholder agrees on vs what is implementation

### Takeaway
Stakeholders agree on the language and the events, the rules, and the context boundaries. They do not decide code structure. Evans says the model's concepts and names must be the team's language, and the model must reflect deeper insight into the domain, yet code structure is for developers. Evans also says experts should object to terms that do not convey domain understanding.

### Cited findings
- Evans: "Domain experts should object to terms or structures that are awkward or inadequate to convey domain understanding." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Ubiquitous Language. This gives experts a say on terms and structures as they relate to the domain.
- Evans on model elements: the team should "Design a portion of the software system to reflect the domain model in a very literal way"; "Give the modules names that become part of the ubiquitous language." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Continuous Integration; Modules
- Evans on aggregates and services: names "should conform to the ubiquitous language." State assertions "in the ubiquitous language of a specific bounded context." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Services; Aggregates
- EventStorming: events in business language, "Submitted Order" not "Saved to Database". — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf)
- Core domain: "Define a core domain and provide a means of easily distinguishing it... Make the core small." "Justify investment in any other part by how it supports the distilled core." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Core Domain. This is a business-value decision, and the stakeholder is the natural judge.
- Role split in discovery: business people answer; technical people ask (see question 2). — [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf), 2.7

### Inferences
- Stakeholder-agreed (ask the manager): the terms and their meanings within a context; the events and their order; business rules and invariants stated in business words; which context owns which term; which parts are core and which are support.
- Developer-owned (don't ask the manager): aggregate internals, repository and persistence choices, module layout, the code's own names for technical objects. Ask only if such a choice changes a business term.
- Mapping to Evans's test: if the manager can object to a term or boundary in plain words, it belongs to the agreed model. If it only matters to the compiler or the database, it is implementation.

### Gaps
- No primary source in this pass gave an explicit list of "invariants" a business stakeholder signs off on. The split above is inferred from Evans and EventStorming, not quoted.
- Vernon's *Implementing Domain-Driven Design* (aggregate rules) was not read.

## 5. Keeping a glossary alive (living documentation)

### Takeaway
Keep the glossary in the repo, next to the code, and check it against the code. Scope it to one context, tag each term with its owner, and create blank entries for undefined core concepts so a missing term is visible. Treat a hard-to-maintain glossary as a design signal.

### Cited findings
- Living glossary built from source: Martraire, "Extract the glossary of the ubiquitous language from the source code." — [Hilton, Living glossary](https://hilton.org.uk/blog/living-glossary)
- Build-step proposal: "The software build could use the Notion API to create blank glossary entries for undefined core concepts," then "notify the glossary maintainers (product managers) that a term needs defining." — [Hilton, Living glossary](https://hilton.org.uk/blog/living-glossary)
- Glossary as single source of truth: "a collaboratively-maintained domain glossary, which represents a single source of truth for various artefacts." — [Hilton, Living glossary](https://hilton.org.uk/blog/living-glossary)
- Evans's CI rule: merge often and run tests "to flag fragmentation quickly." — [Evans, DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), Continuous Integration
- Martraire's book covers living glossaries and "Creating a Glossary Within a Bounded Context" — [Living Documentation, Pearson](https://www.pearson.com/en-us/subject-catalog/p/living-documentation-continuous-knowledge-sharing-by-design/P200000009531/9780134689326) (search snippet)
- Martraire's glossary processor reads source code and annotations to keep the glossary current. — [InfoQ, DDD living documentation](https://www.infoq.com/news/2015/06/ddd-living-documentation/) (search snippet only)

### Inferences
- A GLOSSARY.md for an agent works best when: one file per context or clearly sectioned; each entry has a term, a one-sentence meaning, the owning context, and a status (agreed, hotspot, undefined); undefined core terms appear as blank entries; a hotspot is resolved by a named person.
- Hilton's point that glossaries cover only what the UI uses (for maintainability) suggests keeping the glossary to terms that appear in a context's code or interface, not every noun in the business.

### Gaps
- Martraire's principles page and glossary article were not retrievable (only navigation text). Claims about Martraire rest on search snippets and Hilton's summary.
- No source gave a tested format for GLOSSARY.md. The entry fields above are an inference.

## Sources read directly
- [Evans, DDD Reference (2015)](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf): read by text extraction of the fetched PDF.
- [ddd-crew starter modelling process](https://github.com/ddd-crew/ddd-starter-modelling-process)
- [ddd-crew context-mapping](https://github.com/ddd-crew/context-mapping)
- [ddd-crew EventStorming cheat sheet](https://github.com/ddd-crew/eventstorming-glossary-cheat-sheet)
- [Brandolini, EventStorming handbook sample](https://s3.amazonaws.com/samples.leanpub.com/eventstorming_handbook-sample.pdf): 8-page sample only.
- [Verraes, Facilitating Event Storming](https://verraes.net/2013/08/facilitating-event-storming/)
- [Open Practice Library, Domain Storytelling](https://openpracticelibrary.com/practice/domain-storytelling)
- [Hilton, Living glossary](https://hilton.org.uk/blog/living-glossary)
- [domainstorytelling.org](https://domainstorytelling.org/): home page only.

## Not reached (to do next)
- Evans, *Domain-Driven Design* (2003), chapter 2 on the ubiquitous language and glossary.
- Vernon, *Implementing Domain-Driven Design*, on glossaries and aggregates.
- Brandolini, *Introducing EventStorming* full text (the 8-page sample lacks the question list).
- Hofer & Schwentner, *Domain Storytelling* (Addison-Wesley, 2021), quick-start and question set.
- Martraire, *Living Documentation*, glossary chapter.
