# Primary sources: principle-keep-it-simple, principle-fix-root-causes, codebase-design, model-domain

Builds on the 2026-12-17 term-sources file in this folder: its `checked` rows are reused, and its `unknown` and `secondary` rows are finished where a source could be found.

**Status rule.**
- `checked`: I opened, this session, an author or publisher page, a table of contents, an author-hosted excerpt, a DOI landing page or the full text, and it shows the term used this way.
- `secondary`: only a reliable secondary attribution was found.
- `disputed`: sources disagree. Both are named.
- `unknown`: no coiner was found, or the term is generic. Never guessed.

Some book texts (the first edition of *A Philosophy of Software Design*, the first edition of *Refactoring*, Martin's *Agile Software Development* 2002) were read in full-text copies that are not linked here because they are not authorised. The URL column then points to the author's or publisher's page or table of contents.

## principle-keep-it-simple

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| KISS | Kelly Johnson (attributed); US Navy, Rear Adm. Paul D. Stroop ("Project KISS") | Ben R. Rich, "Clarence Leonard (Kelly) Johnson 1910–1990", *Biographical Memoirs* vol. 67, National Academies Press; *Chicago Daily Tribune* | 1995 (memoir); 1960 (earliest print) | Memoir quotes Johnson: "Keep it simple, stupid—KISS—is our constant reminder." Tribune, 4 Dec 1960, p. 43 | https://www.nationalacademies.org/read/4894/chapter/12 ; https://listserv.linguistlist.org/pipermail/ads-l/2005-March/046930.html | disputed | The memoir is a primary source for Johnson's use, but it is a 1995 retrospective. The earliest print found is the 1960 Navy "Project KISS", seen only as an ADS-L transcription, not a scan. No source shows who coined it. |
| YAGNI | Ron Jeffries | "You're NOT gonna need it!" (XProgramming) | 1998 (4 Apr) | Whole article | https://ronjeffries.com/xprog/articles/practices/pracnotneed/ | checked | Dated, on the author's own site. Upgrades the previous pass's `secondary` row for the phrase. The page does not show the acronym "YAGNI", and who first used the acronym was not found. |
| Essential vs accidental complexity | Fred Brooks | "No Silver Bullet: Essence and Accidents of Software Engineering", *IEEE Computer* 20(4) | 1987 (Apr) | pp. 10–19 | https://doi.org/10.1109/MC.1987.1663532 | checked | The DOI and the IEEE Xplore page confirm the title and the pages. An earlier IFIP 1986 version is widely cited; not verified. |
| Simplest thing that could possibly work | Ward Cunningham (question put to Kent Beck) | Bill Venners, "The Simplest Thing that Could Possibly Work: A Conversation with Ward Cunningham, Part V", Artima | 2004 (19 Jan) | Section "What's the Simplest Thing that Could Possibly Work?" | https://www.artima.com/articles/the-simplest-thing-that-could-possibly-work | checked | Cunningham: "I'd stop and say, 'Kent, what's the simplest thing that could possibly work?'" He also says the question later "got turned into a command". |
| Rule of Three | Don Roberts (per Fowler) | Martin Fowler, *Refactoring: Improving the Design of Existing Code*, Addison-Wesley | 1999 | Ch. 2 "Principles in Refactoring", "The Rule of Three", p. ~58; tip "Three strikes and you refactor" | https://www.oreilly.com/library/view/refactoring-improving-the/0201485672/ (book page) | checked | Book text read in an unlinked copy: "Here's a guideline Don Roberts gave me." |
| Speculative Generality | Name suggested by Brian Foote; chapter by Kent Beck and Martin Fowler | *Refactoring*, Ch. 3 "Bad Smells in Code" | 1999 | Ch. 3 | https://www.oreilly.com/library/view/refactoring-improving-the/0201485672/ch03.html | checked | Book text: "Brian Foote suggested this name for a smell." The O'Reilly page shows the chapter is "by Kent Beck and Martin Fowler". |
| Shotgun Surgery | Kent Beck, Martin Fowler | *Refactoring*, Ch. 3 | 1999 | Ch. 3, p. ~80 | https://www.oreilly.com/library/view/refactoring-improving-the/0201485672/ch03.html | checked | Defined there as the opposite of Divergent Change. |
| Divergent Change | Kent Beck, Martin Fowler | *Refactoring*, Ch. 3 | 1999 | Ch. 3, p. ~79 | same | checked | — |
| Gold plating | unknown | — | — | — | — | unknown | A generic project-management term. No coiner. |
| Scope creep | unknown | — | — | — | — | unknown | A generic project-management term. No coiner. |
| Change amplification | John Ousterhout | *A Philosophy of Software Design*, Yaknyam Press | 2018 (2nd ed. 2021) | Ch. 2.2 "Symptoms of complexity" | https://web.stanford.edu/~ouster/cgi-bin/book.php ; TOC: https://external.dandelon.com/download/attachments/dandelon/ids/DE0012CB5DBB06A590C33C12582B900391C1B.pdf | checked | Book text: "a seemingly simple change requires code modifications in many different places." |
| Cognitive load (as a symptom of complexity) | John Ousterhout | same | 2018 | Ch. 2.2 | same | checked | The term itself comes from John Sweller, "Cognitive Load During Problem Solving", *Cognitive Science* 12(2):257–285, 1988, https://doi.org/10.1207/s15516709cog1202_4 (checked). Ousterhout borrows it. |
| Unknown unknowns | John Ousterhout (in this sense) | same | 2018 | Ch. 2.2 | same | checked | Book text: "Of the three manifestations of complexity, unknown unknowns are the worst." The phrase itself is older (see the 2026-12-17 file). |
| Strategic vs tactical programming | John Ousterhout | same | 2018 | Ch. 3 "Working Code Isn't Enough", 3.1–3.2 | same, plus the CS190 lecture page https://web.stanford.edu/~ouster/cs190-winter22/lectures/aposd/ | checked | — |
| Tactical tornado | John Ousterhout | same | 2018 | Ch. 3.1 | same | checked | Book text: "a developer who takes tactical programming to the extreme: a tactical tornado." This upgrades the previous pass's `unknown` row. |
| Four Rules of Simple Design | Kent Beck | *Extreme Programming Explained* (1st ed., "White Book"), per Fowler | 1999 | p. 57 (and an earlier form on p. 109), per Fowler | https://martinfowler.com/bliki/BeckDesignRules.html | secondary | Fowler's page (2 Mar 2015, opened) points to p. 57. Beck's book was not opened. |
| DRY | Andy Hunt, Dave Thomas | *The Pragmatic Programmer*, Addison-Wesley (1st ed.); 20th Anniversary ed. 2019 | 1999 | "The Evils of Duplication"; Tip 15, p. 31 (2019 ed.) | https://pragprog.com/tips/ ; https://media.pragprog.com/titles/tpp20/dry.pdf | checked | "Every piece of knowledge must have a single, unambiguous, authoritative representation within a system." The 2019 edition says the 1st edition "did a poor job" of saying that DRY covers knowledge, not lines. |
| Common Closure Principle | Robert C. Martin | "Granularity", *The C++ Report* (Engineering Notebook column); later *Agile Software Development: Principles, Patterns, and Practices*, Prentice Hall 2002 | 1996 (year per file name and course listings; not printed on the opened page) | Column 5; 2002 book ch. 20, p. 256 | https://www.cs.utexas.edu/~downing/papers/Granularity-1996.pdf ; https://objectmentor.com/resources/articles/granularity.pdf | checked | The original column was opened. The 2002 book restates CCP as "the Single-Responsibility Principle restated for packages". |
| Principle of least astonishment | no coiner; earliest print in *PL/I Bulletin* no. 5 (ed. R. N. Southworth), item "Proposal for PL/I Pseudo-name" (W. N. Holmes) | *ACM SIGPLAN Notices* 2(12) | 1967 (Dec) | PL/I Bulletin 5, p. 6 | https://doi.org/10.1145/1139502.1139504 ; scan: http://teampli.net/PLI_Bulletins/PLI_Bulletin_5.pdf | checked | The scan reads "this violates 'the law of least astonishment'", quoted as an existing folk law. Weinberg (SIGPLAN Notices, May 1969) also calls it "so-called". |
| Reader load | — | — | — | — | — | unknown | Repo vocabulary. No source. |
| Expand–migrate–contract / parallel change | Danilo Sato | "Parallel Change" (Fowler bliki) | 2014 | — | https://martinfowler.com/bliki/ParallelChange.html | checked | Reused from 2026-12-17. |
| Boy Scout Rule | Robert C. Martin, adapting Robert Baden-Powell | *Clean Code*, Prentice Hall; also "The Boy Scout Rule" in *97 Things Every Programmer Should Know* (O'Reilly, 2010) | 2008 | Ch. 1, p. 14, footnote 5 | https://www.informit.com/articles/article.aspx?p=1235624&seqNum=6 | checked | Martin's own footnote: "adapted from … Baden-Powell's farewell message to the Scouts: 'Try and leave this world a little better than you found it.'" |

**Essential primary texts**
1. Brooks, "No Silver Bullet" (*IEEE Computer*, 1987). The essence/accident split: which complexity the problem demands and which can be cut.
2. Ousterhout, *A Philosophy of Software Design* (2018; 2nd ed. 2021). Defines complexity by its symptoms, deep modules, and strategic vs tactical work.
3. Beck, *Extreme Programming Explained* (1999; 2nd ed. 2004; not opened). Simple design, YAGNI-style restraint, and the four rules.
4. Fowler (with Beck), *Refactoring* (1999; 2nd ed. 2018). Smells as triggers, the Rule of Three, and small behaviour-preserving changes.
5. Hunt and Thomas, *The Pragmatic Programmer* (1999; 20th anniv. ed. 2019). DRY as knowledge, orthogonality, and tracer bullets.
6. Martin, "Granularity" (1996) or *Agile Software Development* (2002). Package principles; CCP is "what changes together lives together".

## principle-fix-root-causes

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Root cause analysis | unknown | — | — | — | — | unknown | Generic quality term. |
| Symptom-fixing | unknown | — | — | — | — | unknown | Generic. |
| Special-case coding | unknown | — | — | — | — | unknown | Generic. The closest named source is Ousterhout ch. 10.9, "Design special cases out of existence" (checked in his TOC). |
| Duct-tape fix | unknown | — | — | — | — | unknown | Generic. |
| Arrow anti-pattern | Jeff Atwood (popularised) | "Flattening Arrow Code", Coding Horror | 2006 (10 Jan) | — | https://blog.codinghorror.com/flattening-arrow-code/ | checked | Uses "the Arrow Anti-Pattern" and recommends guard clauses. No earlier coiner was found. |
| Combinatorial explosion | unknown | — | — | — | — | unknown | Generic. |
| Magic numbers | unknown | — | — | — | — | unknown | Generic. |
| Replace Conditional with Polymorphism | Martin Fowler | *Refactoring* (1999; 2nd ed. 2018); online catalog | 1999 | Catalog entry | https://refactoring.com/catalog/replaceConditionalWithPolymorphism.html | checked | — |
| Five Whys | Taiichi Ohno (described it); Sakichi Toyoda (credited by Toyota lore) | *Toyota Production System: Beyond Large-Scale Production*, Productivity Press (Japanese original *Toyota seisan hōshiki*, Diamond, 1978) | 1988 (English); 1978 (Japanese) | Ch. 2, "Repeating Why Five Times", p. 17ff | https://www.oreilly.com/library/view/toyota-production-system/9781000056488/xhtml/11_Chapter02.xhtml ; front matter: https://api.pageplace.de/preview/DT0400.9781000056495_A39063242/preview-9781000056495_A39063242.pdf | disputed | Ohno's text was checked ("By asking why five times … we can get to the real cause"). The credit to Toyoda is secondary only, and the previous pass found a TWI paper crediting Isao Kato. |
| Scientific debugging | Andreas Zeller | *Why Programs Fail: A Guide to Systematic Debugging*, Morgan Kaufmann/Elsevier (2nd ed. 2009) | 2005 | Ch. 6 "Scientific Debugging", p. 145 (1st ed.) | https://www.whyprogramsfail.com/toc.php ; https://shop.elsevier.com/books/why-programs-fail/zeller/978-0-08-092300-0 | checked | — |
| Falsifiability | Karl Popper | *Logik der Forschung*, Springer, Vienna (imprint 1935, published autumn 1934); English: *The Logic of Scientific Discovery*, Hutchinson 1959 | 1934 | §6 "Falsifiability as a Criterion of Demarcation" | https://www.routledge.com/The-Logic-of-Scientific-Discovery/Popper/p/book/9780415278447 ; https://plato.stanford.edu/entries/popper/ | checked | §6 text and the translators' note were read in the Routledge edition. |
| Confirmation bias | P. C. Wason (the experiment); coiner of the term not found | "On the Failure to Eliminate Hypotheses in a Conceptual Task", *Quarterly Journal of Experimental Psychology* 12(3):129–140 | 1960 | Whole paper (2-4-6 task) | https://doi.org/10.1080/17470216008416717 | secondary | The abstract was opened. It describes seeking only confirming evidence but does not use the phrase "confirmation bias". |
| Sunk cost (effect) | Hal R. Arkes, Catherine Blumer; Richard Thaler earlier | "The Psychology of Sunk Cost", *Organizational Behavior and Human Decision Processes* 35(1):124–140 | 1985 | p. 124 defines the "sunk cost effect" | https://doi.org/10.1016/0749-5978(85)90049-4 | checked | Arkes and Blumer build on Thaler, "Toward a Positive Theory of Consumer Choice", *JEBO* 1(1), 1980 (cited inside, not opened). |
| Shotgun debugging | The Jargon File (Eric S. Raymond, ed.) | "shotgun debugging" | not on page | Entry | http://www.catb.org/jargon/html/S/shotgun-debugging.html | checked | The canonical definition: "relatively undirected changes … in the hope that a bug will be perturbed out of existence." No coiner. |
| Overfitting | unknown | — | — | — | — | unknown | Generic statistics/ML term. |
| Error masking | unknown | — | — | — | — | unknown | Generic. Ousterhout ch. 10.6 "Mask exceptions" uses the related idea in the opposite, approving sense. |
| Fail fast | Jim Shore (software practice); Jim Gray (fail-fast modules) | Shore, "Fail Fast" (blog entry 31 Aug 2004, linking to the full article); Gray, "Why Do Computers Stop and What Can Be Done About It?", Tandem TR 85.7 | 2004; 1985 | Gray: section "Fault containment through fail-fast software modules" | https://www.jamesshore.com/v2/blog/2004/fail-fast ; https://jimgray.azurewebsites.net/papers/TandemTR85.7_WhyDoComputersStop.pdf | checked | Gray (1985) already uses "fail-fast" and cites Schlichting. Shore did not coin it. Shore's full article is said to be in *IEEE Software* (Sept/Oct 2004); not verified. |
| Defect prevention | unknown | — | — | — | — | unknown | Generic quality term. |
| Mistake-proofing (poka-yoke) | Shigeo Shingo | *Zero Quality Control: Source Inspection and the Poka-yoke System*, Productivity Press (now Routledge) | 1986 | Ch. 6 "Using Poka-yoke Systems", ch. 7 (112 examples) | https://www.routledge.com/Zero-Quality-Control-Source-Inspection-and-the-Poka-Yoke-System/Shingo/p/book/9780915299072 | checked | Publisher page and TOC opened. This upgrades the previous pass's `secondary` row. |
| Regression test | unknown | — | — | — | — | unknown | Generic. |

**Essential primary texts**
1. Ohno, *Toyota Production System* (1978; English 1988). Five Whys and stopping the line to fix the cause.
2. Shingo, *Zero Quality Control* (1986). Source inspection and poka-yoke: make the defect impossible, not caught.
3. Zeller, *Why Programs Fail* (2005; 2nd ed. 2009). Debugging as the scientific method: hypothesis, experiment, logbook.
4. Popper, *The Logic of Scientific Discovery* (1934; English 1959). Falsifiability: test the claim with an observation that could refute it.
5. Gray, "Why Do Computers Stop" (Tandem TR 85.7, 1985). Fail-fast modules and fault containment, from measured failure data.
6. Shore, "Fail Fast" (2004). Why working around errors makes software fail later and mysteriously.

## codebase-design

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Deep module / shallow module | John Ousterhout | *A Philosophy of Software Design* | 2018 | Ch. 4 "Modules Should Be Deep", 4.4–4.5, p. 19ff | https://external.dandelon.com/download/attachments/dandelon/ids/DE0012CB5DBB06A590C33C12582B900391C1B.pdf | checked | TOC with page numbers. The skill rejects Ousterhout's depth-as-ratio framing. |
| Interface (everything a caller must know) | John Ousterhout | same | 2018 | Ch. 4.2 "What's in an interface?" | same | checked | The source of the skill's broad sense of interface. |
| Information hiding | David L. Parnas | "On the Criteria To Be Used in Decomposing Systems into Modules", *CACM* 15(12):1053–1058 | 1972 | Section "The Criteria" | https://doi.org/10.1145/361598.361623 | checked | Full text opened. The paper puts "information hiding" in quotes and cites ref. [4], so the term predates this paper. The reference list was not opened, so who wrote [4] is not verified. |
| Seam | Michael Feathers | *Working Effectively with Legacy Code*, Prentice Hall | 2004 (first printing Sept 2004; © 2005) | Ch. 4 "The Seam Model", p. 31 | https://ptgmedia.pearsoncmg.com/images/0131177052/samplechapter/0131177052_ch04.pdf | checked | Publisher sample chapter: "A seam is a place where you can alter behavior in your program without editing in that place." |
| Adapter (pattern) | Gamma, Helm, Johnson, Vlissides | *Design Patterns: Elements of Reusable Object-Oriented Software*, Addison-Wesley | 1994 (31 Oct; © 1995) | Ch. 4 Structural Patterns, "Adapter" | https://www.informit.com/articles/article.aspx?p=1398600 | checked | Publisher excerpt: "Convert the interface of a class into another interface clients expect." |
| Adapter / port (hexagonal sense) | Alistair Cockburn | "Hexagonal Architecture" | 2005 | — | https://alistair.cockburn.us/hexagonal-architecture/ | checked | Reuses the 2026-12-17 `checked` row "Ports and adapters" ("adapter" alone was `secondary` there). The page was behind a bot check this session. |
| Fake (object) / test double | Gerard Meszaros | *xUnit Test Patterns*, Addison-Wesley | 2007 | "Fake Object", p. 551 (book); "Variation of: Test Double" | http://xunitpatterns.com/Fake%20Object.html | checked | Author's pattern site. This upgrades the previous pass's `secondary` Test double row. |
| Contract test | Martin Fowler | "Contract Test" (bliki) | 2011 (12 Jan) | — | https://martinfowler.com/bliki/ContractTest.html | checked | Checks that test doubles match the real service. |
| Design it twice | John Ousterhout | *A Philosophy of Software Design* | 2018 | Ch. 11, p. 91 | TOC (dandelon) above; https://web.stanford.edu/~ouster/cs190-winter22/lectures/aposd/ | checked | — |
| Pass-through (deletion test's target) | John Ousterhout | same | 2018 | Ch. 7.1 "Pass-through methods"; ch. 4.6 "Classitis" | TOC above | checked | The "deletion test" itself is repo vocabulary; see the row below. |
| Module, implementation, depth (as leverage), leverage, locality, deletion test | — | — | — | — | — | unknown | Repo vocabulary. "Module" and "interface" in this sense follow Parnas and Ousterhout, but the skill's definitions are its own. |
| Accept dependencies, don't create them (dependency injection) | — | — | — | — | — | unknown | Not searched this session. Fowler's 2004 "Inversion of Control Containers and the Dependency Injection pattern" is the usual citation. Not verified. |

**Essential primary texts**
1. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules" (*CACM*, 1972). Modules hide design decisions likely to change.
2. Ousterhout, *A Philosophy of Software Design* (2018/2021). Deep vs shallow modules, interfaces as everything a caller must know, and design it twice.
3. Feathers, *Working Effectively with Legacy Code* (2004). Seams, enabling points, and breaking dependencies to get code under test.
4. Gamma et al., *Design Patterns* (1994). Adapter, Facade and Strategy: named shapes for what sits at a seam.
5. Meszaros, *xUnit Test Patterns* (2007). Test doubles (fake, stub, mock) and testing through the interface.
6. Cockburn, "Hexagonal Architecture" (2005). Ports owned by the application, adapters at its edge.

## model-domain

The skill has no **Terms:** line. These terms come from its text and from ADR-FORMAT.md and GLOSSARY-FORMAT.md.

| Term | Author | Title | Year | Where | URL | Status | Note |
|---|---|---|---|---|---|---|---|
| Ubiquitous language (the skill's "domain language") | Eric Evans | *Domain-Driven Design: Tackling Complexity in the Heart of Software*, Addison-Wesley; restated in *DDD Reference* (2015, CC-BY) | 2003 (pub. 20 Aug 2003; © 2004) | Reference p. 3 (book chapter not opened) | https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf ; https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217 | checked | Reference definition: "A language structured around the domain model and used by all team members within a bounded context." |
| Bounded context (the skill's "context") | Eric Evans | same | 2003 | Reference p. 2 and Definitions (book chapter not opened) | same | checked | The Reference also defines "context": "the setting in which a word or statement appears that determines its meaning." |
| Context map (the skill's GLOSSARY-MAP.md) | Eric Evans | same | 2003 | Reference p. 29 (book chapter not opened) | same | checked | — |
| Domain, model | Eric Evans | *DDD Reference* | 2015 | Definitions, p. vi | same | checked | — |
| Domain events (ADR-FORMAT example) | Eric Evans | *DDD Reference* | 2015 | p. 13, marked "new term introduced since the 2004 book" | same | checked | Not in the 2003/2004 book. |
| Knowledge crunching (challenge terms, invent scenarios) | Eric Evans | *Domain-Driven Design* | 2003 | Ch. 1 "Crunching Knowledge" (publisher sample chapter) | https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217 | secondary | The store page only lists the sample chapter "Designing Software by Crunching Knowledge"; its body was not opened. The skill does not use the term; it is the source of the practice. |
| Architecture decision record (ADR) | Michael Nygard | "Documenting Architecture Decisions", Cognitect blog | 2011 (15 Nov) | Whole post | https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions | checked | Defines the sections Title, Context, Decision, Status, Consequences; sequential numbering, never reused. |
| ADR status (proposed / accepted / deprecated / superseded) | Michael Nygard | same | 2011 | Section "Status" | same | checked | Matches the optional Status field in ADR-FORMAT.md. |
| Glossary | — | — | — | — | — | unknown | Generic. Evans's ubiquitous language is the concept it serves. |

**Essential primary texts**
1. Evans, *Domain-Driven Design* (2003; only the publisher page opened). Ubiquitous language, knowledge crunching, bounded contexts and context maps.
2. Evans, *Domain-Driven Design Reference* (2015, free). The author's own short definitions, including terms added after the book (domain events).
3. Nygard, "Documenting Architecture Decisions" (2011). The ADR: one decision, its forces and consequences, never deleted, only superseded.
4. Vernon, *Implementing Domain-Driven Design* (2013). Applies strategic design (contexts, maps) in practice. Named in Evans's Reference acknowledgements; not opened.

## Common misattributions

1. **"The simplest thing that could possibly work" → Kent Beck.** It was Ward Cunningham's question to Beck (Artima, 2004).
2. **Code smells → Fowler alone.** *Refactoring* ch. 3 is "by Kent Beck and Martin Fowler", and Beck came up with the smell idea. Brian Foote named "Speculative Generality".
3. **Rule of Three → Fowler.** Fowler credits Don Roberts.
4. **Fail fast → Jim Shore (2004).** Jim Gray used "fail-fast" modules in 1985, citing Schlichting.
5. **Information hiding coined in Parnas 1972.** The 1972 paper quotes the term and cites an earlier reference [4]. Who wrote [4] was not verified.
6. **Cognitive load → Ousterhout.** It is John Sweller's term (1988, educational psychology). Ousterhout applies it to code.
7. **KISS → Kelly Johnson as coiner.** Johnson used and popularised it, per Ben Rich's 1995 memoir. The earliest print found is the US Navy's "Project KISS", 1960.
8. **Five Whys → invented by Ohno.** Ohno described it (1978/1988). Toyota lore credits Sakichi Toyoda, and one source credits Isao Kato.
9. **"Confirmation bias" → coined by Wason (1960).** Wason ran the 2-4-6 experiment; his abstract does not use the term.
10. **Boy Scout Rule → original to Robert C. Martin.** Martin says he adapted Baden-Powell's "leave this world a little better than you found it".
11. **Poka-yoke → Toyota or Ohno generally.** The system and the book are Shigeo Shingo's (1986).
12. **DRY → "don't duplicate lines".** Hunt and Thomas define it as one representation of each piece of knowledge, and the 2019 edition corrects the line-level reading.
13. **Principle of least astonishment → one coiner.** It was already a "law" quoted as folklore in the PL/I Bulletin of 1967.
14. **Date slips that are not errors.** "No Silver Bullet": IFIP 1986, *IEEE Computer* 1987. *Logik der Forschung*: published 1934, imprint 1935. *Domain-Driven Design*: published Aug 2003, © 2004. *Working Effectively with Legacy Code*: printed Sept 2004, © 2005. *Design Patterns*: published Oct 1994, © 1995.
