# Which tests a non-implementing stakeholder should agree on

Scope: which scenarios and test levels a manager or product owner should agree on before building, and which stay with engineers. Sources were fetched in this session. Where a fetch returned only comments or a secondary summary, that is said in the Gaps.

## How acceptance tests differ from unit and integration tests in audience and purpose

### Takeaway
Business-facing tests describe what the system must do, in domain terms. Technology-facing tests (unit, most integration) check how it is built, and they are for developers. Google, Fowler and Dodds all treat the business-facing layer as the top of the stack, with few tests, and none of them ask stakeholders to read unit tests.

### Cited Findings
- Marick's 2003 matrix sorts tests on two axes, technology-facing vs business-facing and support-the-team vs critique-the-product. The business-facing critique quadrant (Q3) holds functional and acceptance tests that critique the product. Source: [Crispin & Gregory, Agile Testing, ch.10 "Business-Facing Tests that Critique the Product"](https://www.oreilly.com/library/view/agile-testing-a/9780321616944/ch10.html) (page returned HTTP 403 to my fetch; this is cited from the search summary, see Gaps), and [WebSearch summary of the quadrants](https://www.oreilly.com/library/view/agile-testing-a/9780321616944/ch10.html).
- Crispin & Gregory's Q3 is described as tests that "critique the product by focusing on the business perspective"; examples include exploratory and usability testing. Source: [Browserstack agile testing quadrants guide](https://browserstack.com/guide/agile-testing-quadrants) (secondary).
- Quadrant wording changed later: "support" became "guide". Source: [Marick, "New names for the quadrants"](https://www.goodreads.com/author_blog_posts/5936281-new-names-for-the-quadrants) (Goodreads mirror; original at exampler.com was unreachable, certificate error).
- Fowler treats "customer facing" as a property separate from test layer: the two are "orthogonal characteristics". Complex business rules "could have tests captured in a customer-facing form, but run just on the relevant module much as unit tests are." Source: [Fowler, Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html).
- Farley defines a good acceptance test as "an executable specification of the behaviour of the system" and calls automated acceptance tests "an essential component of a Continuous Delivery style testing strategy". Source: [InfoQ on Farley, Craft 2017](https://www.infoq.com/news/2017/04/acceptance-testing-delivery) (secondary, via talk report).
- Farley's properties of good tests include "What" not "How", and "uses the language of the problem domain". Source: same InfoQ report, and [Farley slides summary on SlideShare](https://de.slideshare.net/AgileIndia2019/acceptance-testing-for-continuous-delivery-by-dave-farley-at-agileindia2019) (slides, secondary).
- Farley's minimal pipeline has three parts: "Commit Tests" (TDD), "Acceptance Tests" (Executable Specifications), and "Automated Deployment to Production". Source: [InfoQ on Farley](https://www.infoq.com/news/2017/04/acceptance-testing-delivery).
- Google describes its own tests as a responsibility of the engineers: "the engineers who build systems today play an active and integral role in writing and running automated tests for their own code". Source: [Abseil SWE book, ch.11 "Testing Overview"](https://abseil.io/resources/swe-book/html/ch11.html).

### Inferences
- The stakeholder's share is the top layer: which journeys and business rules must hold. Unit and most integration tests are not stakeholder material.
- Fowler's "orthogonal" point means a business rule can be expressed as a customer-facing example and still run as a fast module-level test. Stakeholders agree on the example, not on where it runs.
- Farley's "developers own acceptance tests" and Google's "engineers write tests" both put the writing with engineers. The stakeholder's role is to agree on the examples, not to write the code.

### Gaps
- Crispin & Gregory's own chapter text could not be fetched (HTTP 403). The Q3 description above rests on secondary summaries. Check the book before quoting it as theirs.
- Marick's original post could not be fetched (certificate error). The quadrant origin and the "guide" rename are from secondary sources.
- No primary source found that explicitly says "stakeholders should agree on Q3 tests and nothing else". That split is an inference from the above.

## Test pyramid, testing trophy and Google test sizes: which levels are business-facing?

### Takeaway
None of the three models names a test layer as the business-facing one. Fowler and Google put the top layer (UI or end-to-end) as the smallest and slowest, with the warning that it is brittle. Dodds' trophy puts the most effort in integration tests. Google's test sizes (small, medium, large) describe process boundaries, not audience.

### Cited Findings
- Fowler's pyramid has three layers: unit at the base, a service-layer middle that he calls "SubcutaneousTests", and UI or end-to-end at the top. Source: [Fowler, Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html).
- Fowler: UI tests that run end-to-end are "brittle, expensive to write, and time consuming to run." Source: same.
- Fowler: "If my high level tests are fast, reliable, and cheap to modify - then lower-level tests aren't needed." Source: same.
- Fowler, Practical Test Pyramid: "Due to their high maintenance cost you should aim to reduce the number of end-to-end tests to a bare minimum." Source: [Fowler, Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html).
- Fowler, Practical Test Pyramid: "The more high-level you get the fewer tests you should have." Source: same.
- Fowler, Practical Test Pyramid: UI tests "don't have to be end-to-end" and can cover REST APIs or command-line interfaces. Source: same.
- Fowler, Practical Test Pyramid: "there's no single team responsible for writing end-to-end tests" in a microservices setup. Source: same.
- Dodds' trophy: integration tests give the best trade-off; "Integration tests strike a great balance on the trade-offs between confidence and speed/expense." Source: [Dodds, Write tests](https://kentcdodds.com/blog/write-tests).
- Dodds: "Write tests. Not too many. Mostly integration." (quoted by Dodds, from Guillermo Rauch). Source: [Dodds, The Testing Trophy and Testing Classifications](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications).
- Dodds defines end-to-end tests as "the place where you attempt to validate that things work without any" mocking. Source: same.
- Dodds: "The more your tests resemble the way your software is used, the more confidence they can give you." Source: same.
- Google's test sizes: small tests "must run in a single process"; medium tests "can span multiple processes ... network calls, to localhost"; large tests "allowing the test and the system being tested to span across multiple machines." Source: [Abseil SWE book, ch.11](https://abseil.io/resources/swe-book/html/ch11.html).
- Google's mix by test count: "around 80% ... narrow-scoped unit tests," "15% medium-scoped integration tests," and "5% end-to-end tests." Each team's mix will vary. Source: same.
- Google's "Fixing the Test Hourglass" (2020) reportedly describes a few large end-to-end tests on top of small unit tests and well-designed integration tests. Source: [Google Testing Blog, Fixing the Test Hourglass](https://testing.googleblog.com/2020/11/fixing-test-hourglass.html) (only comments were retrieved; see Gaps).

### Inferences
- Size is about process boundaries and cost. Layer is about what is covered. Business relevance is a third axis (Fowler's "orthogonal" point).
- The top layer is the one a stakeholder can read and check. Google's 5% and Fowler's "bare minimum" both say keep it small. This is where the stakeholder agreement belongs.
- Dodds' trophy disagrees with Fowler on the middle layer. Dodds puts integration first, Fowler puts unit first. For stakeholders this disagreement does not matter: both keep unit tests away from them.

### Gaps
- Google's "Just Say No to More End-to-End Tests" (2015) and "Fixing the Test Hourglass" (2020) could not be read. The fetches returned only the title and reader comments. Quotes from them above are from comments, not the posts, and are not used as the posts' claims.
- Dodds' trophy post does not say which layer is business-facing. The attribution of "most effort" to integration rests on his "Write tests. Not too many. Mostly integration." line.

## What makes good acceptance criteria (Given/When/Then, rule-oriented checklists), and what is too detailed for stakeholders

### Takeaway
Good scenarios describe behaviour and value, not steps, UI or data plumbing. Given/When/Then is a shape: precondition, behaviour, expected change. Keep the procedure, selectors and fixtures in step definitions, out of the scenario the stakeholder reads.

### Cited Findings
- Cucumber, Better Gherkin: scenarios should "describe the intended behaviour of the system, not the implementation." Source: [Cucumber, Better Gherkin](https://cucumber.io/docs/bdd/better-gherkin/).
- Cucumber's test: "Will this wording need to change if the implementation does?" If yes, rework it. Source: same.
- Cucumber: "Procedures belong in the implementation details." Example: "When 'Bob' logs in", not a list of page visits and button presses. Source: same.
- Cucumber: declarative scenarios "read better as 'living documentation'"; imperative ones "often require more work to maintain." Source: same.
- Cucumber: "too many implementation details in a scenario, makes it harder to understand the intended behaviour." Source: same.
- Cucumber: input values and test data go into step definitions so that a UI change does not force scenario edits. Source: same.
- Cucumber gives no step-count rule. Source: same (the page does not address it).
- Fowler, Given-When-Then: Given is "the state of the world before you begin the behavior you're specifying"; When is "that behavior"; Then is "the changes you expect due to the specified behavior." Source: [Fowler, GivenWhenThen](https://martinfowler.com/bliki/GivenWhenThen.html).
- Fowler: the style was "developed by Daniel Terhorst-North and Chris Matts as part of Behavior-Driven Development." Source: same.
- Fowler: "you can use the Given-When-Then style with any kind of tests." Source: same.
- Farley: good acceptance tests use "the language of the problem domain" and say "What" not "How". Source: [InfoQ on Farley](https://www.infoq.com/news/2017/04/acceptance-testing-delivery).
- Adzic (Specification by Example): a complete set of specifications with examples, kept current, is "Living Documentation". Source: [InfoQ, Specification by example book](https://www.infoq.com/articles/specification-by-example-book) (secondary).

### Inferences
- A stakeholder-readable criterion has: one business rule or journey, a precondition in domain terms, an action, and an observable outcome in domain terms. Nothing about selectors, CSS, API paths, SQL, retries or timeouts.
- Too detailed for stakeholders: element names, click sequences, field-level validation messages unless the message is the rule, mock or fixture setup, and internal states.
- Rule-oriented checklists fit the same split: each rule is a line the stakeholder can confirm; examples under the rule are the tests.

### Gaps
- No primary source found giving a checklist of "stakeholder-ready" criteria beyond Cucumber's guidance. The checklist above is an inference from Cucumber and Farley.
- The Crispin & Gregory and Adzic books were not read in full (see first section). The book's stakeholder-specific guidance is not verified.

## How to choose end-to-end scenarios and keep them few: happy path plus key failure paths

### Takeaway
Keep end-to-end tests to a few critical user journeys (CUJs). Put edge cases and failure detail lower, in integration or unit tests. Google's 2021 post names CUJs as the unit of end-to-end selection.

### Cited Findings
- Google Testing Blog, "How Much Testing is Enough?" (2021): Critical User Journeys are "a critical goal plus the tasks a user takes to reach it," and one step is "perform end-to-end testing for Critical User Journeys." Source: [Google Testing Blog, How Much Testing is Enough?](https://testing.googleblog.com/2021/06/how-much-testing-is-enough.html) (text was seen only in search snippets; see Gaps).
- Same post warns: "developers often think that integration tests can be deprioritized or even skipped in favor of full end-to-end tests." Source: same (search snippet).
- Fowler's point, paraphrased (not a direct quote): focus end-to-end tests on a few high-value user journeys and push edge cases to lower layers. Source: [Fowler, Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html).
- Dodds: end-to-end tests are "slower and more expensive than unit tests" but "bring you much more confidence that your application is working as intended." Source: [Dodds, Write tests](https://kentcdodds.com/blog/write-tests).
- Google, Testing on the Toilet ("What makes a good end-to-end test", 2016): "we do often recommend that teams employ fully E2E tests sparingly." Source: [Google Testing Blog, What makes a good end-to-end test](https://testing.googleblog.com/2016/09/testing-on-toilet-what-makes-good-end.html) (only comments were retrieved; the quote is from the author's comment, see Gaps).
- Same source, author's comment: "a complex test is still software and will require maintenance effort proportional to its complexity." Source: same.
- Same source, reader's quote of the post: "Be prepared to allocate at least one week a quarter per test to keep your end-to-end tests stable." Source: same.
- Same source: recommend "human readable documentation, either in test comments or on the internal team wiki" listing known failure reasons. Source: same.
- Google's view of frequency: ideally E2E tests run before every commit, but because they are slow, teams often run them after commit or on a schedule. Source: same.

### Inferences
- The stakeholder agreement for E2E: one scenario per critical journey, plus one or two failure paths that the business cares about (payment declined, permission denied, offline). Everything else is a lower-layer test the stakeholder does not need to read.
- A useful test of "critical": if the journey breaks, does the business stop or lose money? If not, it is a lower-layer test.
- The budget for E2E is maintenance time, not just run time. Per Google's comment, a single E2E test can cost about a week a quarter to keep stable. That makes the count a real cost the manager should agree to.

### Gaps
- Google's 2021 "How Much Testing is Enough?" post was read only as search snippets. The wording above is from the snippets, not the full post.
- Google's 2016 "What makes a good end-to-end test" post was read only through comments. Quotes are attributed to the author's comments and a reader's quote, not the post body. Verify before quoting it as Google's policy.
- No primary source found that gives a fixed count for the happy path and failure paths. The "one happy path plus one or two key failures per journey" rule is my inference, not a source's.

## How teams present test coverage and proof to stakeholders

### Takeaway
Show the stakeholder the scenarios and their pass/fail status, not the coverage percentage. Living documentation (executable scenarios that report results) is the cited method. The sources here do not give a demo protocol.

### Cited Findings
- Adzic: Specification by Example produces "Living Documentation", a set of specifications with examples that stays current, unlike printed documents that go stale. Source: [WebSearch summary of Adzic book, citing InfoQ and publisher pages](https://www.infoq.com/articles/specification-by-example-book) (secondary).
- Publisher description (Adzic): the method helps assure delivery teams and business stakeholders that the software is "right for its purpose." Source: [O'Reilly, Specification by Example](https://www.oreilly.com/library/view/specification-by-example/9781617290084/) (secondary, publisher text).
- Farley: good acceptance tests are executable specifications, so they double as the pipeline's record of behaviour. Source: [InfoQ on Farley](https://www.infoq.com/news/2017/04/acceptance-testing-delivery).
- Gauge (InformIT video on Gauge): "Testers and business people can collaborate on editing the scenario files without having to know anything about the code." Source: [InformIT, Continuous Delivery: Architecture and Process for Acceptance Tests](https://informit.com/articles/article.aspx?p=2438412) (video summary, secondary).
- Google: testing is "everyone's job"; engineers write and run tests for their own code. Source: [Abseil SWE book, ch.11](https://abseil.io/resources/swe-book/html/ch11.html).

### Inferences
- Present the stakeholder with: the list of agreed scenarios (in domain language), each with pass/fail from the latest run, and the failure paths they chose. Coverage percentages measure engineers' work, not the agreement.
- The living-docs record is the proof. Each agreed scenario should map to one automated acceptance test that runs in the pipeline.

### Gaps
- No primary source found that gives a demo format or a stakeholder report template. The presentation advice above is an inference from living-documentation sources.
- Gauge's and Farley's material is from talk summaries and slides. Their exact wording is not verified against the original.

## Sources that failed or were partial (for the writer)
- Crispin & Gregory ch.10 and ch.11 (oreilly.com): HTTP 403.
- Cucumber, Fowler GivenWhenThen: fetched fine.
- Marick's exampler.com: TLS certificate error.
- Google "Just Say No" (2015) and "Fixing the Test Hourglass" (2020): body not captured; only comments.
- Farley: slides and talk reports only; no primary talk transcript fetched.
