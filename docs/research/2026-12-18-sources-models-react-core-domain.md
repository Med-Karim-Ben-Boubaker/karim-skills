# Primary sources: let-models-judge, write-production-react, design-the-core, let-the-domain-drive-design, ports-and-adapters

Researched 2026-12-18. Pages were fetched with `curl` and searched for the exact term; PDFs were converted with `pdftotext`; journal metadata came from Crossref.

Status:
- **checked**: the source page or PDF was opened, and it uses the term in this sense.
- **secondary**: the attribution rests on a search summary, a catalogue record, or a copy of the text, or the page was blocked (ACM, O'Reilly and Crossref returned 403 or 429).
- **disputed**: credible sources disagree; the note names both sides.
- **unknown**: no coiner or canonical source was found. Nothing is guessed.

Earlier tables for overlapping terms: the 2026-12-17 term table for the principle skills (in this folder) and [the 2026-12-17 ports-and-adapters table](2026-12-17-ports-and-adapters-sources.md). This file supersedes them where the two disagree.

## principle-let-models-judge

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| LLM-as-a-component | — | — | — | — | — | unknown | Repo vocabulary. Nearest primary source: Anthropic's "augmented LLM" (an LLM with retrieval, tools and memory) in "Building effective agents" (2024), https://www.anthropic.com/engineering/building-effective-agents (checked: term present). |
| Structured output | OpenAI (author on page: Michelle Pokrass) | "Introducing Structured Outputs in the API" | 2024 | OpenAI blog, 6 Aug 2024 | https://openai.com/index/introducing-structured-outputs-in-the-api/ | checked | This is the vendor feature name. Docs: https://platform.openai.com/docs/guides/structured-outputs and https://docs.anthropic.com/en/docs/build-with-claude/structured-outputs (both checked). The general idea (constrained decoding to a schema) predates both. |
| Grounding | — (nearest: Patrick Lewis et al.) | "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" | 2020 | arXiv 2005.11401; comments field: "Accepted at NeurIPS 2020" | https://arxiv.org/abs/2005.11401 | unknown | The arXiv abstract page does **not** contain "ground". RAG is the canonical retrieval method; "grounding" as a term has no single coiner. For grounding answers in cited spans: Liu, Zhang, Liang, "Evaluating Verifiability in Generative Search Engines" (2023), https://arxiv.org/abs/2304.09848 (checked), and Anthropic Citations docs, https://docs.anthropic.com/en/docs/build-with-claude/citations (checked). |
| Pointer-based extraction | — | — | — | — | — | unknown | Repo vocabulary. Closest vendor feature: Anthropic Citations (`cited_text` with character or page locations), link above. |
| Schema validation | JSON Schema project | JSON Schema specification (Validation vocabulary) | 2020-12 draft | json-schema.org | https://json-schema.org/specification | checked | This is the spec for the format, not the coiner of the general term. |
| Patch prompting | — | — | — | — | — | unknown | Repo vocabulary. |
| Prompt overfitting | — | — | — | — | — | unknown | No primary source found. The underlying idea is generic ML overfitting. |
| Few-shot examples | Tom B. Brown et al. | "Language Models are Few-Shot Learners" | 2020 | arXiv 2005.14165, 28 May 2020 (NeurIPS 2020 from memory; not on the page) | https://arxiv.org/abs/2005.14165 | checked | Defines zero-, one- and few-shot in-context learning. Vendor guide: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting (checked). |
| Data leakage | Shachar Kaufman, Saharon Rosset, Claudia Perlich | "Leakage in Data Mining: Formulation, Detection, and Avoidance" | 2011 | KDD '11, pp. 556–563, doi:10.1145/2020408.2020496 | https://www.cs.umb.edu/~ding/history/470_670_fall_2011/papers/cs670_Tran_PreferredPaper_LeakingInDataMining.pdf | checked | PDF opened: title and three authors match. Journal version: *ACM TKDD* 6(4), Dec 2012, doi:10.1145/2382577.2382579, which adds Ori Stitelman (Crossref, checked). Cite 2011 for the original and 2012 for the journal version. |
| Contamination (eval-set leakage into training) | Chunyuan Deng et al. | "Investigating Data Contamination in Modern Benchmarks for Large Language Models" | 2023 | arXiv 2311.09783 | https://arxiv.org/abs/2311.09783 | checked | This is the LLM-specific form of leakage. One of several papers on it, not the coiner. |
| Eval set | — | — | — | — | — | unknown | Generic ML term. Vendor guide: Anthropic, "Define success criteria and build evaluations", https://docs.anthropic.com/en/docs/test-and-evaluate/develop-tests (page opened; eval and grading terms present). Practitioner source: Hamel Husain, "Your AI Product Needs Evals" (29 Mar 2024), https://hamel.dev/blog/posts/evals/ (page opened; the literal "eval set" not found). |
| Held-out set | — | — | — | — | — | unknown | Generic ML term (train/validation/test split). No single coiner. |
| LLM-as-a-judge | Lianmin Zheng et al. | "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" | 2023 | NeurIPS 2023 Datasets & Benchmarks; arXiv 2306.05685, 9 Jun 2023 | https://arxiv.org/abs/2306.05685 | checked | Names the judge biases: position, verbosity, self-enhancement. Practitioner survey: Eugene Yan, "Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge)" (2024), https://eugeneyan.com/writing/llm-evaluators/ (checked). |
| Hill climbing | — | — | — | — | — | unknown | Classic search/optimisation term (in AI textbooks such as Russell and Norvig). Its use for iterating a prompt against an eval has no primary source; "hill climb" not found in Husain's field guide. |
| Cost per document | — | — | — | — | — | unknown | Repo vocabulary. |
| Known limits | — | — | — | — | — | unknown | Repo vocabulary. |
| Error analysis (behind "a wrong answer is not a code bug") | Hamel Husain | "A Field Guide to Rapidly Improving AI Products" | 2025 | hamel.dev, 24 Mar 2025 | https://hamel.dev/blog/posts/field-guide/ | checked | "Look at your data" and error analysis before changing prompts or models. |

**Essential primary texts**
1. Brown et al., "Language Models are Few-Shot Learners" (2020): what in-context examples do, and why they teach a class rather than a case.
2. Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (2023): when a model may grade a model, and the biases to control for.
3. Kaufman, Rosset, Perlich, "Leakage in Data Mining" (KDD 2011): why eval items must never leak into prompts or examples.
4. Ribeiro et al., "Beyond Accuracy: Behavioral Testing of NLP Models with CheckList" (ACL 2020, per the arXiv page), https://arxiv.org/abs/2005.04118 (checked): tests a model by capability and case class, not accuracy alone.
5. Husain, "Your AI Product Needs Evals" (2024) and "A Field Guide to Rapidly Improving AI Products" (2025): the practitioner loop of looking at data, error analysis, small evals and judges.
6. Anthropic, "Building effective agents" (2024), plus Anthropic and OpenAI structured-output docs: how vendors split work between the model and the code around it.

## principle-write-production-react

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Pure render | React team (react.dev) | "Keeping Components Pure" | 2023 (react.dev launch) | react.dev, Learn | https://react.dev/learn/keeping-components-pure | checked | |
| Derived state | React team | "You Might Not Need an Effect" | 2023 | react.dev, Learn | https://react.dev/learn/you-might-not-need-an-effect | checked | The page says "Avoid: redundant state and unnecessary Effect" and calculates values during render. |
| Single source of truth | React team | "Sharing State Between Components" | 2023 | react.dev, section "A single source of truth for each state" | https://react.dev/learn/sharing-state-between-components | checked | **Not** on "Thinking in React" or "Choosing the State Structure" (exact phrase absent). |
| Lifting state up | React team | "Sharing State Between Components" | 2023 | react.dev | https://react.dev/learn/sharing-state-between-components | checked | |
| Minimal state / avoid contradictions | React team | "Thinking in React" (step 3); "Choosing the State Structure" | 2023 | react.dev | https://react.dev/learn/thinking-in-react ; https://react.dev/learn/choosing-the-state-structure | checked | "Find the minimal but complete representation of UI state"; "Avoid contradictions in state". |
| Server state vs client state | Dominik Dorfmeister (TkDodo) | "React Query as a State Manager" | 2021 | tkdodo.eu (first date on page: Aug 20, 2021) | https://tkdodo.eu/blog/react-query-as-a-state-manager | checked | TanStack docs, "Does TanStack Query replace client state?", say what is left is "usually very tiny": https://tanstack.com/query/latest/docs/framework/react/guides/does-this-replace-client-state (checked). |
| Query invalidation | TanStack | "Query Invalidation" guide | current | tanstack.com | https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation | checked | Key factories: TkDodo, "Effective React Query Keys", https://tkdodo.eu/blog/effective-react-query-keys (checked: "one Query Key factory per feature"). |
| Race condition (effects) | React team | "Synchronizing with Effects"; "You Might Not Need an Effect" | 2023 | react.dev | https://react.dev/learn/synchronizing-with-effects | checked | The `ignore` flag pattern is on the page. |
| AbortController | WHATWG / MDN | DOM Standard; MDN "AbortController" | — | MDN Web API reference | https://developer.mozilla.org/en-US/docs/Web/API/AbortController | checked | The normative source is the WHATWG DOM Standard (not opened). |
| Synchronizing with effects | React team; Dan Abramov | "Synchronizing with Effects"; "A Complete Guide to useEffect" | 2023; 2019 | react.dev; overreacted.io | https://overreacted.io/a-complete-guide-to-useeffect/ | checked | Abramov's essay, section "Synchronization, Not Lifecycle". |
| Discriminated union, exhaustive switch | TypeScript team | Handbook, "Narrowing" | current | typescriptlang.org | https://www.typescriptlang.org/docs/handbook/2/narrowing.html | checked | Sections "Discriminated unions" and "Exhaustiveness checking". |
| Impossible states | Richard Feldman | "Making Impossible States Impossible" (talk) | 2016 | elm-conf; YouTube publishDate 2016-09-19 | https://www.youtube.com/watch?v=IcgmSRJHu_8 | checked | Video title and date confirmed. Kent C. Dodds's "Make Impossible States Impossible" (10 Sep 2018), https://kentcdodds.com/blog/make-impossible-states-impossible, is a later restatement. Root idea: Minsky (see design-the-core). |
| Boolean soup / status enum | Kent C. Dodds | "Stop using isLoading booleans" | 2020 | kentcdodds.com, 2 Mar 2020 | https://kentcdodds.com/blog/stop-using-isloading-booleans | checked | Cited in `references/state-and-data.md`. |
| Reducer | React team | "Extracting State Logic into a Reducer" | 2023 | react.dev | https://react.dev/learn/extracting-state-logic-into-a-reducer | checked | |
| State machine (UI) | David Harel (candidate) | "Statecharts: A Visual Formalism for Complex Systems" | 1987 | *Science of Computer Programming* 8(3) | — | unknown | Candidate from memory; not searched. The finite-state machine itself is older (Mealy 1955, Moore 1956). |
| Component identity, key reset | React team | "Preserving and Resetting State" | 2023 | react.dev | https://react.dev/learn/preserving-and-resetting-state | checked | "State is tied to a position in the render tree"; keys reset state. |
| Composition | React team | "Passing Props to a Component" ("Passing JSX as children"); legacy "Composition vs Inheritance" | 2023; legacy date unknown | react.dev; legacy.reactjs.org | https://react.dev/learn/passing-props-to-a-component | secondary | The pattern (children as JSX) is on the react.dev page, but no form of "compos" appears there. The legacy page title is from memory, not opened. |
| Custom hook | React team | "Reusing Logic with Custom Hooks" | 2023 | react.dev | https://react.dev/learn/reusing-logic-with-custom-hooks | checked | |
| Suspense boundary | React team | `<Suspense>` reference | current | react.dev | https://react.dev/reference/react/Suspense | checked | |
| Error boundary | React team | `Component` reference, "Catching rendering errors with an Error Boundary" | current | react.dev | https://react.dev/reference/react/Component | checked | |
| Code splitting | React team | `lazy` reference | current | react.dev | https://react.dev/reference/react/lazy | checked | |
| Feature folders, unidirectional imports | Alan Alickovic | bulletproof-react, `docs/project-structure.md` | current | GitHub | https://github.com/alan2207/bulletproof-react/blob/master/docs/project-structure.md | checked | The page says "organize most of the code within the features folder" and "enforce unidirectional codebase architecture". It is the reference codebase, not the coiner. |
| Testing Library | Kent C. Dodds | Testing Library "Guiding Principles" | 2018– | testing-library.com | https://testing-library.com/docs/guiding-principles | checked | "The more your tests resemble the way your software is used, the more confidence they can give you." |
| MSW | Artem Zakharchenko | Mock Service Worker docs | current | mswjs.io | https://mswjs.io/docs/ | checked | Intercepts requests at the network level. |

**Essential primary texts**
1. react.dev "Learn" track, especially "Thinking in React", "Choosing the State Structure", "Sharing State Between Components", "Preserving and Resetting State" and "You Might Not Need an Effect": the official model of state ownership and identity.
2. Dan Abramov, "A Complete Guide to useEffect" (2019): effects as synchronisation, not lifecycle.
3. TkDodo, "Practical React Query" series (2020–), especially "React Query as a State Manager": server state as a borrowed cache.
4. Richard Feldman, "Making Impossible States Impossible" (elm-conf 2016): status unions instead of boolean flags.
5. Testing Library "Guiding Principles" with the MSW docs: test through the user's view against a network-level fake.
6. bulletproof-react `docs/` (project structure, API layer, testing): a full reference architecture.

## principle-design-the-core

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Data dominates | Rob Pike | "Notes on Programming in C" | 1989 | Rule 5; dated 21 Feb 1989 | http://doc.cat-v.org/bell_labs/pikestyle | checked | The skill's citation is correct. |
| Make illegal states unrepresentable | Yaron Minsky | "Effective ML" (Harvard guest lecture); "Effective ML Revisited" (blog) | 2010 (talk); 2011 (text) | Jane Street blog: video posted 21 Aug 2010; Revisited, 9 Mar 2011 | https://blog.janestreet.com/effective-ml-revisited/ | checked | The phrase was found on the 2011 post, which recaps the 2010 talk. The 2010 video page does not contain the phrase, so the 2010 attribution is secondary. The skill's "2010" is defensible; add the 2011 URL as the citable text. |
| Algebraic data types | Rod Burstall, David MacQueen, Don Sannella (candidate) | "HOPE: An Experimental Applicative Language" | 1980 | LISP Conference 1980 | — | unknown | Candidate from memory; not searched. Usually credited as the first language with ADTs and pattern matching. |
| Sum types, discriminated unions, exhaustive pattern matching | — | — | — | — | https://www.typescriptlang.org/docs/handbook/2/narrowing.html | unknown | General type-theory terms, no single coiner. The TypeScript Handbook (checked) is a good language-level reference. |
| Finite state machine | George Mealy; Edward Moore (candidates) | "A Method for Synthesizing Sequential Circuits"; "Gedanken-experiments on Sequential Machines" | 1955; 1956 | *Bell System Technical Journal*; *Automata Studies* | — | unknown | Candidates from memory; not searched. Harel 1987 for statecharts. |
| Table-driven design | Steve McConnell | *Code Complete*, ch. 18 "Table-Driven Methods" (2nd ed.) | 1993 (1st ed.); 2004 (2nd ed.) | Microsoft Press | https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch18.html | secondary | The chapter title was confirmed by search and table of contents; O'Reilly returned 403. The chapter is canonical, but the technique predates it. |
| Value object | Eric Evans; Martin Fowler | *Domain-Driven Design*; *PoEAA*; bliki "Value Object" | 2003; 2002; 2016 | DDD Reference 2015 lists Value Objects unstarred | https://martinfowler.com/bliki/ValueObject.html | checked | Fowler's bliki (14 Nov 2016) cites Evans. Earlier ancestor: Ward Cunningham's "Whole Value" (CHECKS pattern language, 1994; not opened). |
| Newtype | Haskell committee | *Haskell 2010 Language Report*, §4.2.3 | 2010 (introduced in Haskell 1.3, 1996) | haskell.org | https://www.haskell.org/onlinereport/haskell2010/haskellch4.html | checked | The keyword is on the page; the 1.3 origin is secondary. |
| Primitive Obsession | Martin Fowler, Kent Beck | *Refactoring* (smell catalogue) | 1999 (Open Library) | Addison-Wesley | https://refactoring.guru/smells/primitive-obsession | secondary | Only the refactoring.guru summary was opened. Fowler's bliki "Code Smell" credits Kent Beck with "smell": https://martinfowler.com/bliki/CodeSmell.html (checked). |
| Parse, don't validate | Alexis King | "Parse, don't validate" | 2019 | lexi-lambda.github.io, 5 Nov 2019 | https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/ | checked | The skill's citation is correct. |
| Aggregate | Eric Evans | *Domain-Driven Design* | 2003 | Addison-Wesley | https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf | checked | Present in the DDD Reference (2015) and not starred as new, so it is in the book. |
| Invariant | C. A. R. Hoare (nearest) | "An Axiomatic Basis for Computer Programming" | 1969 | *CACM* 12(10) | — | unknown | General term. For class invariants: Meyer, *Object-Oriented Software Construction* (1988; not opened). |
| Total function | David Turner | "Total Functional Programming" | 2004 | *J.UCS* 10(7):751–768 | https://www.jucs.org/jucs_10_7/total_functional_programming/jucs_10_07_0751_0768_turner.pdf | checked | PDF opened: "total function" appears 37 times. The term is mathematical; Turner is the canonical programming text, not the coiner. |
| Define errors out of existence | John Ousterhout | *A Philosophy of Software Design*, ch. 10 | 2018 (2nd ed. 2021) | Yaknyam Press | https://web.stanford.edu/~ouster/cgi-bin/cs190-spring15/lecture.php?topic=errorHandling | checked | The phrase is on Ousterhout's own CS190 lecture page (spring 2015), which predates the book. The chapter number is from a table of contents found by search. The skill's citation is correct. |
| Dependency Rule | Robert C. Martin | "The Clean Architecture" (blog); *Clean Architecture* (book) | 2012; 2017 | blog.cleancoder.com, 13 Aug 2012; Prentice Hall | https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html | checked | "Source code dependencies can only point inwards." First stated in 2012; the book is 2017. |
| Dependency Inversion Principle | Robert C. Martin | "The Dependency Inversion Principle" (Engineering Notebook column) | 1996 | *C++ Report*, May 1996 (one course page says June) | https://cs.utexas.edu/~downing/papers/DIP-1996.pdf | checked | PDF opened: "third of my Engineering Notebook columns for The C++ Report" and "I call it 'The Dependency Inversion Principle'". The year 1996 is secondary (from the PDF's filename and search results); May versus June is unresolved. The 2026-12-17 table's "2000, Design Principles and Design Patterns" is a later restatement. |
| Functional core, imperative shell | Gary Bernhardt | "Functional Core, Imperative Shell" (screencast); "Boundaries" (talk) | 2012 | Destroy All Software; SCNA 2012 | https://www.destroyallsoftware.com/screencasts/catalog/functional-core-imperative-shell ; https://www.destroyallsoftware.com/talks/boundaries | checked | Both pages opened. "Boundaries" is "a talk by Gary Bernhardt from SCNA 2012", which settles the RubyConf-or-SCNA question left open in the 2026-12-17 table. The screencast page shows no date, so its year is secondary. |
| Humble Object | Gerard Meszaros | *xUnit Test Patterns*, p. 695 | 2007 (year from memory) | Addison-Wesley | http://xunitpatterns.com/Humble%20Object.html | checked | Term and book checked: the pattern page points to "page 695 of xUnit Test Patterns". The year was not fetched. |
| Service layer | Randy Stafford, in Fowler | *Patterns of Enterprise Application Architecture* (*PoEAA*), ch. 9 | 2002 | Addison-Wesley | https://martinfowler.com/eaaCatalog/serviceLayer.html | checked | The catalog page names Randy Stafford as the pattern's author. |

**Essential primary texts**
1. Rob Pike, "Notes on Programming in C" (1989): data structures first, then algorithms.
2. Yaron Minsky, "Effective ML" (2010 talk) and "Effective ML Revisited" (2011): use types so illegal states cannot be built.
3. Alexis King, "Parse, don't validate" (2019): turn input into precise types once, at the edge.
4. John Ousterhout, *A Philosophy of Software Design* (2018): deep modules, and defining errors out of existence.
5. Gary Bernhardt, "Boundaries" (SCNA 2012): values as boundaries, with a functional core and an imperative shell.
6. Scott Wlaschin, *Domain Modeling Made Functional* (Pragmatic, 2018; not opened): a whole-book worked example of domain rules in sum types, value objects and pipelines.

## principle-let-the-domain-drive-design

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Domain-driven design | Eric Evans | *Domain-Driven Design: Tackling Complexity in the Heart of Software* | 2003 (imprint ©2004) | Addison-Wesley | https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf | disputed | The year varies: Open Library gives 2003 (released Aug 2003), but Evans's own *DDD Reference* calls it "the 2004 book". Both are in use; 2003 is fine. |
| Core domain, generic subdomain, ubiquitous language, bounded context, context map | Eric Evans | *Domain-Driven Design* | 2003 | DDD Reference 2015 | (DDD Reference above) | checked | Each term found in the Reference text, unstarred. |
| Supporting subdomain | Vaughn Vernon; Vlad Khononov (candidates) | *Implementing Domain-Driven Design*; *Learning Domain-Driven Design* | 2013; 2021 | — | — | secondary | **Absent from Evans's DDD Reference** (0 hits), which names only Core Domain and Generic Subdomains. The three-type taxonomy is usually taught from Vernon and Khononov; their texts were not opened. |
| Shared kernel, customer–supplier, conformist, anticorruption layer, open-host service, published language, separate ways | Eric Evans | *Domain-Driven Design* | 2003 | DDD Reference 2015 | (DDD Reference above) | checked | Each term found in the Reference text, unstarred. |
| Partnership | Eric Evans | *Domain-Driven Design Reference* | 2015 | p. 30, starred "New term introduced since the 2004 book" | (DDD Reference above) | checked | **Not in the 2003 book.** |
| Transaction script, active record, domain model | Martin Fowler (with Rice, Foemmel, Hieatt, Mee, Stafford) | *Patterns of Enterprise Application Architecture* | 2002 | Addison-Wesley | https://martinfowler.com/eaaCatalog/transactionScript.html ; https://martinfowler.com/books/eaa.html | checked | The book page gives 2002 and lists the contributors. |
| Value object, entity, aggregate, domain service | Eric Evans | *Domain-Driven Design* | 2003 | DDD Reference 2015 | (DDD Reference above) | checked | Found unstarred. Evans names the pattern "Services"; "domain service" as a phrase is 0 hits in the Reference. |
| Domain event | Eric Evans (2015 Reference); Vaughn Vernon | *DDD Reference*; *Implementing Domain-Driven Design* | 2015; 2013 | DDD Reference "Domain Events *"; IDDD, published 6 Feb 2013 | https://www.informit.com/store/implementing-domain-driven-design-9780321834577 | checked | Starred in the Reference as **new since the 2004 book**. Credit Vernon 2013 and Evans 2015, not Evans 2003. The InformIT page confirms IDDD's date. |
| Event sourcing | Martin Fowler; Greg Young | "Event Sourcing" | 2005 | martinfowler.com, 12 Dec 2005 | https://martinfowler.com/eaaDev/EventSourcing.html | checked | Young popularised the pattern alongside CQRS. |
| CQRS | Greg Young | "CQRS Documents" | 2010 | PDF, Nov 2010 | https://cqrs.files.wordpress.com/2010/11/cqrs_documents.pdf | checked | PDF opened, by Greg Young. Fowler's bliki: "a pattern that I first heard described by Greg Young", https://martinfowler.com/bliki/CQRS.html (checked). Built on Meyer's CQS (*OOSC*, 1988). |
| Transactional outbox | Chris Richardson | "Pattern: Transactional outbox" | — | microservices.io (no date on page) | https://microservices.io/patterns/data/transactional-outbox.html | checked | The skill gives no author; there is no earlier coiner found. |
| Saga | Hector Garcia-Molina, Kenneth Salem | "Sagas" | 1987 | SIGMOD '87, pp. 249–259, doi:10.1145/38713.38742 | https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf | checked | PDF opened (Princeton; ©1987 ACM). The skill's citation is correct. |
| Process manager | Gregor Hohpe, Bobby Woolf | *Enterprise Integration Patterns* | 2003 | Addison-Wesley | https://www.enterpriseintegrationpatterns.com/patterns/messaging/ProcessManager.html | checked | The pattern page is opened. The year 2003 is from Open Library; the imprint is often ©2004. |
| EventStorming | Alberto Brandolini | "Introducing Event Storming" | 2013 | ziobrando.blogspot.com, 18 Nov 2013 | https://ziobrando.blogspot.com/2013/11/introducing-event-storming.html | checked | Marked on the page as "the seminal article about EventStorming". The skill gives no year; add 2013. Book: *Introducing EventStorming* (Leanpub, ongoing; not opened). |
| Strangler fig | Martin Fowler | "Strangler Application", now "Original Strangler Fig Application" | 2004 | martinfowler.com, 29 Jun 2004 | https://martinfowler.com/bliki/OriginalStranglerFigApplication.html | checked | The skill's citation is correct. |
| Big ball of mud | Brian Foote, Joseph Yoder | "Big Ball of Mud" | 1997 | PLoP '97, Monticello, Sept 1997; tech report WUCS-97-34; reprinted in *PLoPD 4* (1999) | http://www.laputan.org/mud/ | checked | The skill's citation is correct. Evans added it to DDD later (starred as new in the Reference). |
| Heuristics, subdomain-to-pattern mapping | Vlad Khononov | *Learning Domain-Driven Design* | 2021 | O'Reilly; ISBN 978-1-098-10013-1 | https://www.oreilly.com/library/view/learning-domain-driven-design/9781098100124/ | secondary | The Amazon page confirms author and title; O'Reilly returned 403, so the year comes from general knowledge (Oct/Nov 2021). |

**Essential primary texts**
1. Eric Evans, *Domain-Driven Design* (2003), with the free *DDD Reference* (2015) for the terms added since.
2. Vaughn Vernon, *Implementing Domain-Driven Design* (2013): aggregates rules, domain events, and context-mapping practice.
3. Vlad Khononov, *Learning Domain-Driven Design* (2021): subdomain types, and heuristics that map each subdomain to an implementation pattern.
4. Martin Fowler et al., *Patterns of Enterprise Application Architecture* (2002): transaction script, active record, domain model, repository, service layer.
5. Greg Young, "CQRS Documents" (2010), with Garcia-Molina and Salem, "Sagas" (1987): the read/write split and long-running consistency.
6. Alberto Brandolini, "Introducing Event Storming" (2013): discovering the domain with domain experts.

## ports-and-adapters

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Hexagonal Architecture / Ports and Adapters | Alistair Cockburn | "The Hexagonal (Ports & Adapters) Architecture" | 2005 | HaT Technical Report 2005.02, dated 2005-09-04 | https://alistair.cockburn.us/hexagonal-architecture/ | checked | The skill's citation is correct. Book: Cockburn and Garrido de Paz, *Hexagonal Architecture Explained* (2024). |
| Port, adapter, driving/driven (primary/secondary) | Alistair Cockburn | (same) | 2005 | (same) | (same) | checked | See [the 2026-12-17 ports-and-adapters table](2026-12-17-ports-and-adapters-sources.md). |
| Configurable dependency | Alistair Cockburn | "Configurable Dependency" | ~2012 | read via Garrido de Paz's copy | https://jmgarridopaz.github.io/content/confdep.html | secondary | Carried over from the 2026-12-17 file; not re-fetched. |
| Composition root | Mark Seemann | "Composition Root" | 2011 | blog.ploeh.dk, 28 Jul 2011; also in *Dependency Injection in .NET* (Manning, 2011) | https://blog.ploeh.dk/2011/07/28/CompositionRoot/ | checked | The skill's citation is correct. |
| Dependency Rule | Robert C. Martin | "The Clean Architecture" | 2012 | blog, 13 Aug 2012 | https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html | checked | The skill cites the 2017 book. The term first appears in the 2012 post; add it. |
| Functional core, imperative shell | Gary Bernhardt | (see design-the-core) | 2012 | Destroy All Software | (see above) | checked | |
| Consumer-driven contracts | Ian Robinson | "Consumer-Driven Contracts: A Service Evolution Pattern" | 2006 | martinfowler.com, 12 Jun 2006 | https://martinfowler.com/articles/consumerDrivenContracts.html | checked | The skill's citation is correct. |
| Contract test | J. B. Rainsberger | "Integrated Tests Are a Scam" (now "Beware the Integrated Tests Scam"); "Getting Started with Contract Tests" | 2009; 2017 | blog.thecodewhisperer.com, 5 Apr 2009; 25 Jun 2017 | https://blog.thecodewhisperer.com/permalink/getting-started-with-contract-tests | secondary | The 2009 post (date checked) does **not** contain "contract test" in its current text. The term is checked only on the 2017 post. Rainsberger's coinage around 2009 (talks, series) is credible but unconfirmed. Cite 2009 for the argument and 2017 for the term. |
| Role interface | Martin Fowler | "Role Interface" | 2006 | bliki, Dec 2006 | https://martinfowler.com/bliki/RoleInterface.html | checked | The skill gives no year; add 2006. |
| Design by Contract | Bertrand Meyer | "Design by Contract" (tech report TR-EI-12/CO); "Applying 'Design by Contract'" | 1986; 1992 | Interactive Software Engineering; *IEEE Computer* 25(10):40–51, Oct 1992 | https://se.inf.ethz.ch/~meyer/publications/computer/contract.pdf | secondary | The 1992 paper is checked (PDF opened, Crossref doi:10.1109/2.161279). The 1986 report was not found. 1986 is widely cited, so it is not wrong, only unverified. |
| Liskov Substitution Principle | Barbara Liskov | "Keynote address – data abstraction and hierarchy" | 1987 | *SIGPLAN Notices* 23(5), pp. 17–34, doi:10.1145/62139.62141 (Crossref: issued 1987; vol. 23(5) is usually dated May 1988) | — | secondary | The ACM page returned 403; only Crossref metadata was checked. Not verified: that the keynote calls it a "principle" (the name is often credited to Robert C. Martin), and the formal follow-up, Liskov and Wing, *TOPLAS* 1994. |
| Command-Query Separation | Bertrand Meyer | *Object-Oriented Software Construction* | 1988 (year from memory) | Prentice Hall | https://martinfowler.com/bliki/CommandQuerySeparation.html | checked | Author and book checked on Fowler's page (5 Dec 2005): "coined by Bertrand Meyer in his book 'Object Oriented Software Construction'". The year is secondary. The skill gives no year. |
| Test double, fake | Gerard Meszaros | *xUnit Test Patterns* | 2007 (year from memory) | Addison-Wesley | http://xunitpatterns.com/Humble%20Object.html | secondary | The book exists (Humble Object page checked). The "Test Double" page and the year were not fetched. |
| Repository | Edward Hieatt, Rob Mee, in Fowler's *PoEAA* | *Patterns of Enterprise Application Architecture* | 2002 | Addison-Wesley | https://martinfowler.com/eaaCatalog/repository.html | checked | The catalog page credits Hieatt and Mee. "(Fowler, *PoEAA*, 2002)" is fine as the book citation. |
| Anticorruption layer | Eric Evans | *Domain-Driven Design* | 2003 | DDD Reference 2015 | (DDD Reference above) | checked | |

**Essential primary texts**
1. Alistair Cockburn, "Hexagonal Architecture" (2005) and *Hexagonal Architecture Explained* (with Garrido de Paz, 2024): the pattern itself.
2. Robert C. Martin, "The Dependency Inversion Principle" (*C++ Report*, 1996) and "The Clean Architecture" (2012): dependencies point at abstractions and inward.
3. Mark Seemann, *Dependency Injection in .NET* (2011) and "Composition Root" (2011): where the adapters get wired.
4. Gerard Meszaros, *xUnit Test Patterns* (2007): test doubles, fakes and Humble Object, for testing the core without the adapters.
5. Ian Robinson, "Consumer-Driven Contracts" (2006), with J. B. Rainsberger, "Integrated Tests Are a Scam" (2009): keeping adapters honest with contract tests instead of integrated tests.
6. Barbara Liskov, "Data Abstraction and Hierarchy" (1987), with Bertrand Meyer, "Applying Design by Contract" (1992): why any adapter can replace another behind a port.

## Wrong or weak citations in the skills

| Skill | Citation as written | Problem | Fix |
|---|---|---|---|
| principle-let-the-domain-drive-design | "domain event … (Evans, 2003; Vernon, 2013)" | The *DDD Reference* stars Domain Events as "new term introduced since the 2004 book". Domain events are not in Evans 2003. | Credit domain events to Vernon 2013 and Evans's *DDD Reference* (2015). Keep Evans 2003 for value object, entity, aggregate and domain service. |
| principle-let-the-domain-drive-design | "partnership" listed among the Evans 2003 context-map patterns | Starred in the Reference as new since the book. | Add "(Evans, *DDD Reference*, 2015)". |
| principle-let-the-domain-drive-design | "core, supporting and generic subdomain" right after "(Evans, *Domain-Driven Design*, 2003)" | Evans's DDD Reference has Core Domain and Generic Subdomains but 0 hits for "supporting subdomain". | Credit the three-way split to Vernon 2013 or Khononov 2021 (the skill's own source). |
| principle-let-the-domain-drive-design | "big ball of mud (Foote and Yoder, 1997)" | Correct. Note only: Evans added it to DDD later (starred in the 2015 Reference). | None. |
| ports-and-adapters | "Dependency Rule (Martin, *Clean Architecture*, 2017)" | Not wrong, but late: the term first appears in Martin's 13 Aug 2012 blog post. | "(Martin, 2012; *Clean Architecture*, 2017)". |
| ports-and-adapters | "contract test (Rainsberger, 2009)" | The 2009 post's current text does not contain "contract test"; the term is confirmed only on his 2017 post. | Weak, not proven wrong. Cite the 2009 post for the argument and the 2017 post for the term. |
| ports-and-adapters | "Design by Contract (Meyer, 1986)" | The 1986 tech report was not found. The standard citable paper is *IEEE Computer*, 1992. | Unverified, not wrong. Optionally add "Meyer, 1992". |
| ports-and-adapters | "Liskov Substitution Principle (Liskov, 1987)" | Matches Crossref (1987). The print issue is usually dated 1988. Who first called it a "principle" was not verified. | None needed. |
| principle-design-the-core | "Yaron Minsky, 'Effective ML' (2010)" | The talk is 2010, but the phrase is verifiable only in the 9 Mar 2011 "Effective ML Revisited" post. | Add the 2011 post as the readable source. |
| principle-design-the-core and ports-and-adapters | "functional core / imperative shell (Bernhardt, 2012)" | Correct. The venue is SCNA 2012, not RubyConf, which closes the 2026-12-17 open question. | None. |
| 2026-12-17 research table (not a skill) | Dependency Inversion Principle: "Design Principles and Design Patterns, 2000" | The original is Martin's *C++ Report* column, May 1996. | Use 1996. |
| 2026-12-17 research table (not a skill) | Kaufman et al. "2012" (also in the research brief) | The original is KDD 2011 (3 authors); the 2012 TKDD journal version adds Stitelman. | Cite 2011, and 2012 for the journal version. |

All other author and year citations in the five skills were confirmed (Meszaros 2007 by book and page, not year): Pike 1989, King 2019, Ousterhout 2018, Meszaros 2007, Evans 2003, Fowler *PoEAA* 2002, Vernon 2013, Young 2010, Garcia-Molina and Salem 1987, Hohpe and Woolf 2003, Fowler 2004 (strangler), Foote and Yoder 1997, Khononov 2021 (secondary), Cockburn 2005, Seemann 2011, Robinson 2006. Brandolini, the role interface (Fowler) and CQS (Meyer) are cited without a year; add 2013, 2006 and 1988 (1988 is secondary).

## Common misattributions in practice

- **"Make impossible states impossible"** is Richard Feldman's 2016 elm-conf talk, not Kent C. Dodds (2018 restatement). The root idea is Minsky's 2010 talk.
- **LSP as named by Liskov:** she stated the substitution property in 1987. The "principle" naming is commonly credited to Robert C. Martin (not verified here). The SOLID acronym is usually credited to Michael Feathers (secondary, per the 2026-12-17 file).
- **CQRS is not CQS.** CQS is Meyer's (1988); CQRS is Greg Young's (2010), built on it.
- **Repository and Service Layer "by Fowler":** in *PoEAA* they were written by Hieatt and Mee, and by Stafford.
- **Domain events, Partnership and Big Ball of Mud "from the blue book":** all three were added after it.
- **"Supporting subdomain" from Evans:** absent from his DDD Reference; the core, supporting and generic taxonomy is taught from Vernon and Khononov.
- **Evans's book year:** 2003 (release) and 2004 (imprint, and Evans's own usage) both appear.
- **Data leakage:** Kaufman et al. is often cited as 2012 (the journal version); the original is KDD 2011.
- **"Grounding" via the RAG paper:** Lewis et al. (2020) introduced RAG; the abstract does not use "grounding". Cite RAG for retrieval, and attribution papers for grounding.
- **"Single source of truth" from "Thinking in React":** the exact phrase is on "Sharing State Between Components", not on "Thinking in React".
