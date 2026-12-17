# Primary sources: verification, testing and operations skills

Sources behind the terms in four skills: `principle-take-small-verified-steps`, `principle-test-what-breaks` (with `fault-checklist.md`), `tdd` (with `first.md`, `mocking.md`, `tests.md`) and `principle-design-for-operations`. Builds on the previous pass, the 2026-12-17 term-source table in this folder: its `checked` rows are reused, its `unknown` and `secondary` rows were re-searched.

**Status**

- `checked`: a primary page was opened (this pass, or the previous one where the Note says so) and uses the term that way. That page is the paper or its abstract page, the author's own site, a publisher excerpt or a table of contents showing the term. A publisher page alone proves only that a book exists, so it does not count.
- `secondary`: the term was confirmed only through someone else's page.
- `disputed`: two credible origins. Both are named.
- `unknown`: no coiner found, or the term is generic.

Searched 2026-12-18. URLs are pages that were opened or returned by a search, never constructed.

`tdd` has no **Terms:** line. Its terms come from the named concepts in its body.

## principle-take-small-verified-steps

| Term | Author | Title | Year | Where (chapter/page) | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Baby steps | Kent Beck | *Test-Driven Development: By Example* (Addison-Wesley) | 2002 | Ch. 1 ("teensy tiny steps"); Test Method pattern ("play 'Baby Steps'") | https://www.oreilly.com/library/view/test-driven-development/0321146530/toc.xhtml | checked | Text read in Beck's July 2002 draft. TOC from O'Reilly. |
| Spike | Kent Beck (named it); Ward Cunningham (described it) | "Spike Solution", c2 wiki | ~1997–99 | Page cites an OOPSLA '97 example | http://c2.com/xp/SpikeSolution.html | checked | Cunningham: "Kent dubbed this a Spike." James Shore traces the term to Cunningham's EPISODES pattern language (1995). *XP Explained* was not opened. |
| Vertical slice | unknown | — | — | — | — | unknown | Generic term. |
| Tracer bullet | Andy Hunt, Dave Thomas | *The Pragmatic Programmer* (Addison-Wesley) | 1999 | 2nd ed. (2019): Topic 12, "Tracer Bullets" | https://www.oreilly.com/library/view/the-pragmatic-programmer/9780135956977/f_0030.xhtml | checked | 2nd-edition excerpt opened. The 1999 origin is confirmed by an Artima interview (2003): https://www.artima.com/articles/tracer-bullets-and-prototypes |
| Walking skeleton | Alistair Cockburn | *Crystal Clear* (Addison-Wesley) | 2004 (©2005) | Ch. 3, Strategy 3 "Walking Skeleton" (p. 68 of the 2004 manuscript; printed page not checked) | https://www.informit.com/store/crystal-clear-a-human-powered-methodology-for-small-9780132800075 | checked | Definition read in the 2004 manuscript. Cockburn's bio dates the term to 1996: https://www.alistaircockburn.com/Bio. The same chapter contrasts it with a spike and names tracer bullets as a similar idea. |
| Gall's law | John Gall | *General Systemantics* (General Systemantics Press, 1975); reissued as *Systemantics* (Quadrangle/NYT, 1977) | 1975 | 1977 ed.: ch. VII "Elementary Systems-Functions", pp. 51–53; Appendix I, laws 15–16 | https://www.bussigel.com/systemsforplay/wp-content/uploads/2013/12/Systemantics.pdf | checked | Scan of the 1977 edition (third-party host). The book never calls it "Gall's law". |
| Red-green-refactor | Kent Beck | *Test-Driven Development: By Example* | 2002 | Preface: "Red/green/refactor. The TDD's mantra." | https://www.oreilly.com/library/view/test-driven-development/0321146530/toc.xhtml | checked | Ottinger (2008) calls the three-node diagram "origin unknown". |
| FIRST tests | Tim Ottinger, Brett Schuchert (Object Mentor) | Earliest found: Ottinger, "TDD on Three Index Cards" (Object Mentor blog, 7 Mar 2008), card 2 "FIRST Principles (Brett and Tim at Object Mentor)"; then Robert C. Martin, *Clean Code* (Aug 2008), ch. 9 "F.I.R.S.T."; then Ottinger & Langr, "Unit Tests Are FIRST", *PragPub* (Jan 2012) | 2008 | *Clean Code* p. 132, footnote "Object Mentor Training Materials" | https://blog.objectmentor.com/articles/2008/03/06/tdd-on-three-index-cards | checked | *Clean Code* TOC: https://ptgmedia.pearsoncmg.com/images/9780132350884/samplepages/9780132350884.pdf. Ottinger & Langr say Ottinger and Schuchert devised it: https://medium.com/pragmatic-programmers/unit-tests-are-first-fast-isolated-repeatable-self-verifying-and-timely-a83e8070698e. The letters vary: *Clean Code* has I = Independent, S = Self-Validating; Ottinger has Isolated and Self-verifying. |
| Mutation testing | Richard DeMillo, Richard Lipton, Frederick Sayward | "Hints on Test Data Selection: Help for the Practicing Programmer", *IEEE Computer* 11(4) | 1978 | pp. 34–41 | https://ieeexplore.ieee.org/document/1646911/ | secondary | IEEE page opened; its abstract names the "coupling effect" but not "mutation". Full text not opened. The idea is commonly traced to a 1971 paper by Lipton (not verified). |
| Test impact analysis | Paul Hammant | "The Rise of Test Impact Analysis" (martinfowler.com) | 2017 | First published 7 Aug 2017 | https://www.martinfowler.com/articles/rise-test-impact-analysis.html | checked | Canonical description, not proven first use. The page credits earlier Microsoft work. |
| Preparatory refactoring | Martin Fowler (the name); Kent Beck (the quote) | "An example of preparatory refactoring" | 2015 | 5 Jan 2015 | https://martinfowler.com/articles/preparatory-refactoring-example.html | checked | Fowler quotes Beck: "make the change easy, then make the easy change". |
| "Make the change easy, then make the easy change" | Kent Beck | Tweet | 2012 | 25 Sep 2012 | https://twitter.com/KentBeck/status/250733358307500032 | secondary | Tweet not opened. Date and URL are cited by Fairbanks, *IEEE Software* 2020 (doi:10.1109/MS.2020.3017445). The full tweet adds "(warning: this may be hard)". |
| Atomic commits | unknown | — | — | — | — | unknown | Generic term. |
| Premature optimisation | Donald Knuth | "Structured Programming with go to Statements", *ACM Computing Surveys* 6(4):261–301 | 1974 | p. 268 | https://doi.org/10.1145/356635.356640 | secondary | Page 268 and the exact wording were confirmed via two pages that quote the scan. Paper not opened. See Misattributions (Hoare). |
| Critical path | James E. Kelley Jr., Morgan R. Walker | "Critical-Path Planning and Scheduling", Eastern Joint Computer Conference | 1959 | Proceedings no. 16, p. 160 | https://dl.acm.org/doi/10.1145/1460299.1460318 | checked | Proceedings TOC scan: http://bitsavers.computerhistory.org/pdf/afips/1959-12_%2316.pdf |
| Back-of-the-envelope estimation | Jeff Dean (canonical software use) | "Designs, Lessons and Advice from Building Large Distributed Systems", LADIS keynote | 2009 | Slides "Numbers Everyone Should Know" and "Back of the Envelope Calculations" | https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf | checked | Same slides in a 2007 Stanford talk. The phrase itself is generic. Bentley's *Programming Pearls* column was not checked. |
| Noise floor | unknown | — | — | — | — | unknown | Generic term (signal processing). |
| Profiling | unknown | — | — | — | — | unknown | Generic term. |
| Flame graph | Brendan Gregg | "Flame Graphs" (author site); "The Flame Graph", *ACM Queue*, reprinted *CACM* 59(6) | not verified | Origin section | https://www.brendangregg.com/flamegraphs.html | checked | Gregg: "I invented flame graphs when working on a MySQL performance issue". Year not on the page; first talk USENIX LISA 2013. |
| USE method | Brendan Gregg | "Thinking Methodically about Performance", *ACM Queue* 10(12) | 2012 | 11 Dec 2012; reprinted *CACM* Feb 2013 | https://queue.acm.org/doi/full/10.1145/2405116.2413037 | checked | Also https://www.brendangregg.com/usemethod.html (previous pass). |
| Bottleneck | unknown | — | — | — | — | unknown | Generic term. |
| Amdahl's law | Gene Amdahl | "Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities", AFIPS Spring Joint Computer Conference | 1967 | pp. 483–485 | https://doi.org/10.1145/1465482.1465560 | checked | Paper opened: https://www.cs.cmu.edu/~18742/papers/Amdahl1967.pdf. It argues in words and contains no formula. Critique: Gustafson, "Reevaluating Amdahl's Law", *CACM* 31(5):532–533, 1988, https://dl.acm.org/doi/10.1145/42411.42415 (checked). |
| Percentiles | unknown | — | — | — | — | unknown | Generic term. |
| Tail latency | Jeffrey Dean, Luiz André Barroso | "The Tail at Scale", *CACM* 56(2) | 2013 | pp. 74–80 | https://cacm.acm.org/research/the-tail-at-scale/ | checked | DOI 10.1145/2408776.2408794. |

**Essential primary texts**

1. Kent Beck, *Test-Driven Development: By Example* (2002). Gives the baby-step rhythm, red/green/refactor, and choosing the next test (One Step Test).
2. Andy Hunt and Dave Thomas, *The Pragmatic Programmer* (1999; 2nd ed. 2019). Tracer bullets and prototypes: build end-to-end early and steer by feedback.
3. Alistair Cockburn, *Crystal Clear* (2004), ch. 3. Walking skeleton, Early Victory and Incremental Rearchitecture; distinguishes a skeleton (kept) from a spike (thrown away).
4. John Gall, *Systemantics* (1975/1977), ch. VII. The original statement that working complex systems evolve from working simple ones.
5. Brendan Gregg, "Thinking Methodically about Performance" (*ACM Queue*, 2012). The USE method and other ways to find the bottleneck before tuning.
6. Jeffrey Dean and Luiz André Barroso, "The Tail at Scale" (*CACM*, 2013), with Dean's LADIS 2009 slides. Why percentiles beat averages, and how to estimate before measuring.

## principle-test-what-breaks

| Term | Author | Title | Year | Where (chapter/page) | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Functional testing | Gayathri Mohan (the skill's reference, not the coiner) | *Full Stack Testing* (O'Reilly) | 2022 | Ch. 3 "Automated Functional Testing" | https://www.oreilly.com/library/view/full-stack-testing/9781098108120/ | checked | TOC opened; published June 2022. The term itself is generic. |
| Data testing | Gayathri Mohan | *Full Stack Testing* | 2022 | Ch. 5 "Data Testing" (databases, caches, batch, event streams) | https://www.oreilly.com/library/view/full-stack-testing/9781098108120/ | checked | Source of the fault checklist's sections. No earlier coiner found. |
| Shift left | Larry Smith | "Shift-Left Testing", *Dr. Dobb's Journal* 26(9) | 2001 | Sep 2001, p. 56 | https://drdobbs.com/shift-left-testing/184404768 | checked | "Shift-left testing is how I refer to…" Mohan, ch. 1, also uses it. |
| Defect prevention over defect detection | Gayathri Mohan (as a heading) | *Full Stack Testing* | 2022 | Ch. 12 | https://www.oreilly.com/library/view/full-stack-testing/9781098108120/ | secondary | Heading confirmed in the TOC. Older quality-movement origin not traced. |
| Operating envelope | unknown | — | — | — | — | unknown | Generic engineering term. |
| Little's law | John D. C. Little | "A Proof for the Queuing Formula: L = λW", *Operations Research* 9(3) | 1961 | pp. 383–387 | https://pubsonline.informs.org/doi/10.1287/opre.9.3.383 | checked | Abstract opened. The paper proves the formula. The name "Little's law" came later. |
| Data skew | unknown | — | — | — | — | unknown | Generic term. |
| Lost update | Hal Berenson, Phil Bernstein, Jim Gray, Jim Melton, Elizabeth O'Neil, Patrick O'Neil | "A Critique of ANSI SQL Isolation Levels", SIGMOD '95 | 1995 | §4.1, phenomenon P4 | https://dl.acm.org/doi/10.1145/223784.223785 | checked | Defines P4 (Lost Update) and Snapshot Isolation. |
| Replication lag: read-your-writes, monotonic reads | Douglas Terry, Alan Demers, Karin Petersen, Mike Spreitzer, Marvin Theimer, Brent Welch | "Session Guarantees for Weakly Consistent Replicated Data", PDIS '94 | 1994 | pp. 140–149 | https://ieeexplore.ieee.org/document/331722/ | checked | Abstract names "read your writes" and "monotonic reads" (Bayou project, Xerox PARC). |
| Consistent prefix reads | Martin Kleppmann (as used here) | *Designing Data-Intensive Applications* (O'Reilly) | 2017 | Ch. 5, "Problems with Replication Lag" | https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/ch05.html | secondary | DDIA TOC shows the term. Coinage commonly credited to Terry ("Replicated Data Consistency Explained Through Baseball", 2013); not verified. |
| STRIDE | Loren Kohnfelder, Praerit Garg | "The Threats to Our Products", Microsoft *Interface* (internal) | 1999 | 1 Apr 1999 | https://shostack.org/resources/early-threat-modeling | secondary | Authorship confirmed by Shostack and by Kohnfelder's own book site (https://designingsecuresoftware.com/page/references/). The paper itself was not opened. Mohan ch. 7 covers it. |
| Abuser stories | unknown | — | — | — | — | unknown | Not traced this pass. |
| Boundary value analysis | Glenford Myers | *The Art of Software Testing* (Wiley) | 1979 | Ch. 4 "Test-Case Design" | https://topics.libra.titech.ac.jp/en/recordID/catalog.bib/BA2412743X?caller=xc-search&hit=-1 | checked | Library record with the full 1979 TOC. Also https://dl.acm.org/doi/10.5555/539883 |
| Error guessing | Glenford Myers | *The Art of Software Testing* | 1979 | Ch. 4 | (as above) | checked | Same TOC. |
| Resource budget test | unknown | — | — | — | — | unknown | Repo's own term. |
| Fault-based testing | Larry J. Morell | "A Theory of Fault-Based Testing", *IEEE TSE* 16(8) | 1990 | pp. 844–857 | https://ieeexplore.ieee.org/document/57623 | checked | Title uses the term. DOI 10.1109/32.57623. |
| Property-based testing | Koen Claessen, John Hughes | "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs", ICFP '00 | 2000 | pp. 268–279 | https://dl.acm.org/doi/10.1145/351240.351266 | secondary | Abstract: "Properties … can be automatically tested on random input". The exact phrase "property-based testing" is not in the abstract, so the label is unconfirmed; full text not opened. |
| Fuzzing | Barton P. Miller, Lars Fredriksen, Bryan So | "An Empirical Study of the Reliability of UNIX Utilities", *CACM* 33(12) | 1990 | pp. 32–44, §2.1 "Fuzz" | https://cacm.acm.org/research/an-empirical-study-of-the-reliability-of-unix-utilities/ | checked | Paper PDF opened: https://ftp1.cs.wisc.edu/par-distr-sys/papers/fuzz.pdf. The PDF says "Lars Fredriksen"; the CACM page says "Louis". |
| Model checking | Edmund Clarke, E. Allen Emerson; independently Jean-Pierre Queille, Joseph Sifakis | Clarke & Emerson, "Design and Synthesis of Synchronization Skeletons Using Branching Time Temporal Logic", LNCS 131; Queille & Sifakis, "Specification and Verification of Concurrent Systems in CESAR" | 1981 / 1982 | CE81 pp. 52–71; QS82 pp. 337–350 | https://dl.acm.org/doi/fullHtml/10.1145/1592761.1592781 | disputed | Simultaneous independent discovery; the three shared the 2007 Turing Award. Clarke says the term "Model Checking" comes from CE81: http://www.cs.cmu.edu/afs/.cs.cmu.edu/Web/People/emc/papers/Conference%20Papers/The%20Birth%20of%20Model%20Checking.pdf. QS82 has a June 1981 technical report. |
| Fault injection | unknown | — | — | — | — | unknown | Generic term (hardware reliability). |
| Chaos engineering | Ali Basiri, Niosha Behnam, Ruud de Rooij, Lorin Hochstein, Luke Kosewski, Justin Reynolds, Casey Rosenthal (Netflix) | "Chaos Engineering", *IEEE Software* 33(3) | 2016 | pp. 35–41 | https://arxiv.org/pdf/1702.05843 | checked | "We use the term 'Chaos Engineering'". Principles: https://principlesofchaos.org/ |
| Consumer-driven contract test | Ian Robinson | "Consumer-Driven Contracts: A Service Evolution Pattern" (martinfowler.com) | 2006 | 12 Jun 2006 | https://martinfowler.com/articles/consumerDrivenContracts.html | checked | Date now confirmed. |
| Data quality checks (completeness and other dimensions) | Richard Wang, Diane Strong | "Beyond Accuracy: What Data Quality Means to Data Consumers", *J. Management Information Systems* 12(4) | 1996 | p. 5 ff.; completeness defined | https://web.mit.edu/tdqm/www/tdqmpub/beyondaccuracy_files/beyondaccuracy.html | checked | 20 dimensions in 4 categories. Uniqueness and validity are not in their list and were not traced. |
| Dead letter queue | Gregor Hohpe, Bobby Woolf | *Enterprise Integration Patterns*, "Dead Letter Channel" | 2003 | Messaging Channels | https://www.enterpriseintegrationpatterns.com/patterns/messaging/DeadLetterChannel.html | checked | The pattern page says "dead letter queue (DLQ)" comes from MQSeries. |
| Scale test | unknown | — | — | — | — | unknown | Generic term. |
| Soak test | unknown | — | — | — | — | unknown | Only folk etymology found (hardware burn-in). |
| Smoke test | unknown | — | — | — | — | unknown | Only folk etymology found (plumbing or electronics). |
| Escaped defect | unknown | — | — | — | — | unknown | Generic term. |
| Mutation testing | — | — | — | — | — | secondary | See principle-take-small-verified-steps. |
| "A metric made into a target gets gamed" | Marilyn Strathern (the wording); Charles Goodhart (the law) | Strathern, "'Improving ratings': audit in the British University system", *European Review* 5(3):305–321; Goodhart, *Papers in Monetary Economics* (Reserve Bank of Australia) | 1997 / 1975 | — | https://www.cambridge.org/core/journals/european-review/article/abs/improving-ratings-audit-in-the-british-university-system/FC2EE640C0C44E3DB87C29FB666E9AAB | secondary | Abstract opened; the quote is not in it. Confirmed via a Cambridge DAMTP page and a 2021 *JGME* editorial (PMC7901608). |

**Essential primary texts**

1. Glenford Myers, *The Art of Software Testing* (1979), ch. 4. The original test-case design techniques: equivalence partitioning, boundary values, cause-effect graphing, error guessing.
2. Gayathri Mohan, *Full Stack Testing* (2022). The skill's frame: shift-left, data testing by system type, security (STRIDE), performance and chaos, defect prevention.
3. Barton Miller, Lars Fredriksen, Bryan So, "An Empirical Study of the Reliability of UNIX Utilities" (1990). Fuzzing's founding study: random input crashed 24–33% of utilities.
4. Koen Claessen and John Hughes, "QuickCheck" (2000). Properties checked against generated input; the model for Hypothesis and fast-check.
5. Basiri et al., "Chaos Engineering" (*IEEE Software*, 2016). Fault injection in production as a hypothesis-driven experiment.
6. Martin Kleppmann, *Designing Data-Intensive Applications* (2017), chs. 5, 7, 8. Replication lag, isolation anomalies, partial failure: the source of most of the fault checklist's database and stream items.

## tdd

| Term | Author | Title | Year | Where (chapter/page) | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| FIRST | Tim Ottinger, Brett Schuchert | (see principle-take-small-verified-steps) | 2008 | *Clean Code* ch. 9, p. 132 | (as above) | checked | The skill's letters (Isolated, Self-validating) mix both published versions. |
| Thorough (the "T" variant) | unknown | — | — | — | https://blog.objectmentor.com/articles/2008/03/06/tdd-on-three-index-cards | unknown | Not in either FIRST source. A reader comment on Ottinger's post lists "Thorough" in A-TRIP from "Pragmatic Programmers" (likely Hunt & Thomas, *Pragmatic Unit Testing*, 2003); not verified. |
| Resistance to refactoring | Vladimir Khorikov | *Unit Testing Principles, Practices, and Patterns* (Manning) | 2020 | Ch. 4 "The four pillars of a good unit test" | https://livebook.manning.com/book/unit-testing/chapter-4 | checked | Manning's concept index defines the term: https://livebook.manning.com/learn/unit-testing |
| Test pyramid | Mike Cohn | *Succeeding with Agile* (Addison-Wesley), "Test Automation Pyramid" | 2009 | — | https://martinfowler.com/bliki/TestPyramid.html | secondary | Fowler's etymology note: Cohn drew it with Lisa Crispin in 2003–04 and presented it at a Scrum gathering in 2004; Jason Huggins arrived at the same idea independently around 2006. Cohn's book was not opened. |
| Ice cream cone | Alister Scott | "Introducing the software testing ice-cream cone (anti-pattern)", watirmelon blog | 2012 | 31 Jan 2012 | http://watirmelon.com/2012/01/31/introducing-the-software-testing-ice-cream-cone/ | secondary | Original not opened. Credited to Scott by Pereira (2014) and others. |
| Cupcake | Fabio Pereira (with colleagues Patrick and Tarso) | "Introducing the Software Testing Cupcake (Anti-Pattern)", Thoughtworks blog | 2014 | 11 Jun 2014 | https://www.thoughtworks.com/insights/blog/introducing-software-testing-cupcake-anti-pattern | checked | Tarso suggested the name. |
| Service test | Mike Cohn (middle layer of the pyramid) | via Fowler, "Test Pyramid" | 2012 | — | https://martinfowler.com/bliki/TestPyramid.html | secondary | Fowler calls the middle layer "SubcutaneousTests". Mohan ch. 3 also has "Service Tests". |
| Seam | Michael Feathers | *Working Effectively with Legacy Code* (Prentice Hall) | 2004 | Ch. 4 "The Seam Model", p. 31 | https://ptgmedia.pearsoncmg.com/images/0131177052/samplechapter/0131177052_ch04.pdf | checked | Feathers: "a place where you can alter behavior in your program without editing in that place". The skill uses "seam" for a module's public interface, which is broader. |
| Deep module | John Ousterhout | *A Philosophy of Software Design* (Yaknyam Press) | 2018 | Ch. 4 "Modules Should Be Deep", §4.4 "Deep modules" | https://external.dandelon.com/download/attachments/dandelon/ids/DE0012CB5DBB06A590C33C12582B900391C1B.pdf | checked | Library-catalogue TOC. First edition April 2018. |
| Test double | Gerard Meszaros | *xUnit Test Patterns* (Addison-Wesley) | 2007 | p. 522 | http://xunitpatterns.com/Test%20Double.html | checked | Author's draft site; the page points to p. 522 of the book. |
| Fake (Fake Object) | Gerard Meszaros | *xUnit Test Patterns* | 2007 | p. 551 | http://xunitpatterns.com/Fake%20Object.html | checked | "a much lighter-weight implementation". |
| Humble Object | Gerard Meszaros | *xUnit Test Patterns* | 2007 | p. 695 | http://xunitpatterns.com/Humble%20Object.html | checked | Upgrades the previous pass's `secondary`. |
| Mock object | unknown | — | — | — | — | unknown | Not searched this pass. Usually credited to Mackinnon, Freeman and Craig (XP2000). |
| Replace dependencies at system boundaries only ("only mock types you own") | Steve Freeman, Nat Pryce | *Growing Object-Oriented Software, Guided by Tests* (Addison-Wesley) | 2009 | — | https://khorikov.org/posts/2020-06-15-mocking-types-that-you-own/ | secondary | Confirmed only through Khorikov's posts. The book was not opened. |
| Equivalence partitioning | Glenford Myers | *The Art of Software Testing* | 1979 | Ch. 4 | https://topics.libra.titech.ac.jp/en/recordID/catalog.bib/BA2412743X?caller=xc-search&hit=-1 | checked | Library TOC. |
| Decision table | unknown | — | — | — | — | unknown | Predates software testing. Not traced. |
| State transition testing | Tsun S. Chow | "Testing Software Design Modeled by Finite-State Machines", *IEEE TSE* SE-4(3) | 1978 | pp. 178–187 | https://ieeexplore.ieee.org/document/1702519 | secondary | Abstract opened. Foundational FSM test method; the label "state transition testing" came later (not traced). |
| Pairwise testing | Robert Mandl; D. M. Cohen, S. R. Dalal, M. L. Fredman, G. C. Patton | Mandl, "Orthogonal Latin Squares: An Application of Experiment Design to Compiler Testing", *CACM* 28(10); Cohen et al., "The AETG System", *IEEE TSE* 23(7) | 1985 / 1997 | — | https://doi.org/10.1145/4372.4375 | checked | Mandl tests every pair of factor levels in one context. AETG names "pairwise" coverage: https://doi.org/10.1109/32.605761 |
| Boundary values, error guessing | — | — | — | — | — | checked | See principle-test-what-breaks. |
| Red-green-refactor | — | — | — | — | — | checked | See principle-take-small-verified-steps. |
| Walking skeleton | — | — | — | — | — | checked | See principle-take-small-verified-steps. GOOS (2009) uses it as the first end-to-end test. |
| Horizontal or vertical slicing (of tests) | unknown | — | — | — | — | unknown | Generic term. |
| Tautological test | unknown | — | — | — | — | unknown | Blog term. Not traced. |
| Transaction script, active record | Martin Fowler | *Patterns of Enterprise Application Architecture* | 2002 | — | — | unknown | Not searched this pass (carried over). |
| Consumer-driven contract test | — | — | — | — | — | checked | See principle-test-what-breaks. |

**Essential primary texts**

1. Kent Beck, *Test-Driven Development: By Example* (2002). The loop, its patterns (Fake It, Triangulate, Obvious Implementation) and step size.
2. Gerard Meszaros, *xUnit Test Patterns* (2007). The vocabulary of test doubles (stub, mock, fake, spy, dummy), test smells and Humble Object.
3. Vladimir Khorikov, *Unit Testing Principles, Practices, and Patterns* (2020). The four pillars, including resistance to refactoring, and when mocks make tests fragile.
4. Michael Feathers, *Working Effectively with Legacy Code* (2004). Seams and dependency-breaking: how to get code under test.
5. Steve Freeman and Nat Pryce, *Growing Object-Oriented Software, Guided by Tests* (2009). Outside-in TDD from a walking skeleton, and mocking only types you own. Not opened this pass.
6. Tim Ottinger and Jeff Langr, "Unit Tests Are FIRST" (*PragPub*, Jan 2012). The FIRST criteria explained by one of their authors.

## principle-design-for-operations

| Term | Author | Title | Year | Where (chapter/page) | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Crash-only software | George Candea, Armando Fox | "Crash-Only Software", HotOS IX | 2003 | pp. 67–72 | https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea_html/ | checked | Previous pass. |
| Fail-fast | Jim Shore | "Fail Fast" | 2004 | — | https://www.jamesshore.com/v2/blog/2004/fail-fast | checked | Previous pass. Also Nygard, *Release It!* (2007), §5.5 "Fail Fast", TOC: https://media.pragprog.com/titles/mnee/toc.pdf |
| Timeouts on every remote call | Michael T. Nygard | *Release It!* (Pragmatic Bookshelf) | 2007 | §5.1 "Use Timeouts"; 2nd ed. (2018) "Timeouts" | https://media.pragprog.com/titles/mnee/toc.pdf | checked | TOC extract from the publisher. |
| Idempotence | unknown | — | — | — | — | unknown | Mathematical term; origin not traced. |
| Idempotency key | Brandur Leach (Stripe) | "Designing robust and predictable APIs with idempotency", Stripe blog | 2017 | 22 Feb 2017 | https://stripe.com/blog/idempotency | checked | Canonical description of the `Idempotency-Key` header, not proven first use. Being standardised in an IETF draft: https://github.com/ietf-wg-httpapi/idempotency |
| Reconciliation loop | Kubernetes project | "Controllers" (kubernetes.io docs) | — | Concepts › Architecture | https://kubernetes.io/docs/concepts/architecture/controller/ | secondary | The page says "control loop", not "reconciliation"; it moves current state toward desired state. No single coiner (control theory). |
| Atomicity (ACID) | Theo Haerder, Andreas Reuter | "Principles of Transaction-Oriented Database Recovery", *ACM Computing Surveys* 15(4) | 1983 | p. 289 ff. | https://dl.acm.org/doi/10.1145/289.291 | checked | Coins "ACID" and builds on Jim Gray, "The Transaction Concept: Virtues and Limitations", VLDB 1981 (cited in the paper; not opened). |
| Transactional outbox | Chris Richardson | microservices.io pattern; *Microservices Patterns* (Manning) | 2018 | Ch. 3, §3.3.7 "Transactional messaging" | https://livebook.manning.com/book/microservices-patterns/chapter-3 | checked | Chapter summary lists "Transactional outbox". |
| At-least-once delivery plus an idempotent consumer | Chris Richardson | *Microservices Patterns* | 2018 | §3.3.6 "Handling duplicate messages" | https://www.oreilly.com/library/view/microservices-patterns/9781617294549/OEBPS/Text/03.html | secondary | TOC shows the section, not the phrase. The idea is older than the book. |
| Single-writer principle | Martin Thompson | "Single Writer Principle", Mechanical Sympathy blog | 2011 | 22 Sep 2011 | https://mechanical-sympathy.blogspot.com/2011/09/single-writer-principle.html | checked | Upgrades the previous pass's `unknown`. |
| Optimistic concurrency | H. T. Kung, John T. Robinson | "On Optimistic Methods for Concurrency Control", *ACM TODS* 6(2) | 1981 | pp. 213–226 | https://dl.acm.org/doi/pdf/10.1145/319566.319567 | checked | First page opened. |
| Compare-and-swap | unknown | — | — | — | — | unknown | Hardware instruction; origin not traced. |
| Fencing token | Martin Kleppmann | "How to do distributed locking" (blog); *Designing Data-Intensive Applications*, ch. 8 | 2016 | 8 Feb 2016, section "Making the lock safe with fencing" | https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html | checked | Replaces the 404 URL in the previous pass. The post cites Chubby (Burrows, OSDI 2006) as prior art. DDIA ch. 8 was confirmed only through notes. |
| Exponential backoff with jitter | Marc Brooker (AWS) | "Exponential Backoff And Jitter", AWS Architecture Blog | 2015 | 4 Mar 2015 | https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ | checked | Byline and date now confirmed. Exponential backoff itself is older (not traced). |
| Functional data engineering | Maxime Beauchemin | "Functional Data Engineering — a modern paradigm for batch data processing" | 2018 | 8 Jan 2018 | https://maximebeauchemin.medium.com/functional-data-engineering-a-modern-paradigm-for-batch-data-processing-2327ec32c42a | checked | Source of the skill's partition and backfill rules. |
| Write–audit–publish | Michelle Ufford (Netflix) | "Whoops, the Numbers Are Wrong! Scaling Data Quality @ Netflix", DataWorks/Hadoop Summit San Jose | 2017 | Slide 22 "Write-Audit-Publish ETL pattern" | https://www.slideshare.net/slideshow/whoops-the-numbers-are-wrong-scaling-data-quality-netflix/77278406 | checked | Slides name the speaker Michelle Ufford; a lakeFS post names her Michelle Winters (likely the same person under another surname). Not proven first use. |
| Medallion architecture | Databricks | "What is Medallion Architecture?" | 2022 (blog date) | — | https://www.databricks.com/blog/what-is-medallion-architecture | checked | Vendor term. Individual coiner unknown. |
| Twelve-Factor App | Adam Wiggins (Heroku) | *The Twelve-Factor App* | 2011 | — | https://12factor.net/ | checked | Repository started 3 Jun 2011 (https://github.com/adamwiggins/12factor). Wiggins's own archive lists "Nov 2011 on 12factor.net" (https://adamwiggins.com/archive/2013/). |
| Backing service | Adam Wiggins | *The Twelve-Factor App*, factor IV | 2011 | Factor IV | https://12factor.net/ | checked | Previous pass. |
| Immutable release | Adam Wiggins | *The Twelve-Factor App*, factor V "Build, release, run" | 2011 | Factor V | https://12factor.net/ | checked | Previous pass. "Immutable release" is the skill's wording; the factor text was not reread. |
| Disposability | Adam Wiggins | *The Twelve-Factor App*, factor IX | 2011 | Factor IX | https://12factor.net/ | checked | Previous pass. |
| Dev/prod parity | Adam Wiggins | *The Twelve-Factor App*, factor X | 2011 | Factor X | https://12factor.net/ | checked | Previous pass. |

**Essential primary texts**

1. George Candea and Armando Fox, "Crash-Only Software" (HotOS 2003). One way to stop, one way to recover; the root of the skill's rerun test.
2. Michael Nygard, *Release It!* (2007; 2nd ed. 2018). Stability antipatterns and patterns: timeouts, circuit breaker, bulkheads, fail fast, let it crash.
3. Martin Kleppmann, *Designing Data-Intensive Applications* (2017), chs. 7–9, and "How to do distributed locking" (2016). Transactions, fencing tokens, the limits of leases and clocks.
4. Adam Wiggins, *The Twelve-Factor App* (2011). Config, backing services, releases, disposability, parity, logs.
5. Maxime Beauchemin, "Functional Data Engineering" (2018). Immutable partitions, pure tasks, backfills as reruns.
6. Marc Brooker, "Exponential Backoff And Jitter" (2015), with Chris Richardson, *Microservices Patterns* (2018), ch. 3. Retries that don't stampede, plus outbox and idempotent consumers for effectively-once processing.

## Misattributions common in practice

1. **FIRST.** Credited to Robert C. Martin (*Clean Code*) or to Ottinger and Langr. Tim Ottinger and Brett Schuchert devised it: Ottinger's March 2008 post says "Brett and Tim", *Clean Code* footnotes it to "Object Mentor Training Materials", and Langr co-wrote only the 2012 article. The previous pass and this task's brief both repeat a version of this error. The letters also drift between sources: Independent or Isolated, Self-validating or Self-verifying.
2. **"Premature optimization is the root of all evil."** Credited to Tony Hoare. Knuth wrote it (*Computing Surveys*, 1974, p. 268). Knuth himself later called it "Hoare's dictum" (1989), and Hoare said he had no recollection of it.
3. **"When a measure becomes a target, it ceases to be a good measure."** Quoted as Goodhart's law. The wording is Marilyn Strathern's (1997). Goodhart's 1975 wording is "Any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes."
4. **Test pyramid and its anti-patterns.** Cohn described the pyramid in his 2009 book and drew it in 2003–04; Fowler's 2012 bliki popularised it and records that history. The ice-cream cone is Alister Scott's (2012) and the cupcake is Fabio Pereira's (2014), not Cohn's.
5. **Gall's law.** The book never calls it "Gall's law", and the date is often given as 1977. It first appeared in *General Systemantics* (1975).
6. **Amdahl's law.** The formula is cited to Amdahl (1967), but the paper makes the argument in words; it contains no equation.
7. **Spike.** Credited to *XP Explained*. Cunningham's c2 page says Beck named it while the two worked together, and Shore traces it to Cunningham's EPISODES (1995).
8. **Model checking.** Often credited to Clarke and Emerson alone. Queille and Sifakis found it independently; all three shared the 2007 Turing Award.
9. **Mutation testing.** The 1978 DeMillo–Lipton–Sayward paper is cited as the origin; the idea is also traced to a 1971 student paper by Lipton (not verified).
