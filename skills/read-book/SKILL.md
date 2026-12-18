---
name: read-book
description: "Reads a book (PDF or EPUB) for the user's goal: asks what they want from it, skips what they know, and writes the core ideas, patterns and advice as prose notes with page references. Use when asked to read, summarize or get the core of a book."
---

# Read book

**Get the user the core of a book for their goal, in a fraction of a full read: what matters to them, explained in prose they can learn from, with the pages to read themselves.**

A book has no core apart from why someone reads it. The same chapter is core for one reader and filler for another, so the user's goal drives every cut. Run the steps in order, in one go.

1. **Ask what they want from the book.** One round, at most three questions, each with your guess from the conversation as the recommended answer:
   - What problem or decision is this book for?
   - What do they already know well enough to skip? (A book on evals that also explains how LLMs work: the LLM chapters go.)
   - What should come out: patterns to apply, advice, the author's philosophy, or all of them?

   Skip any question the conversation already answers. Done when the goal, the known ground and the wanted output are each one sentence.

2. **Turn the book into text with locations.** PDF: `pdftotext -layout` page by page, so every passage keeps its page number. EPUB: unzip it and strip the tags of each chapter file, keeping chapter and section titles as locations. Done when every chapter has its text and its page range or section.

3. **Map the book.** Read the contents, the preface, the introduction, the conclusion, and the first and last pages of each chapter. Write one line per chapter: what it claims, not what it covers. Done when every chapter has a claim.

4. **Sort the chapters** into **Read**, **Skim** or **Skip** against the answers from step 1, one reason each. Read: it serves the goal and is new to the user. Skim: it holds one or two useful points among known ground. Skip: it serves another reader. Show the table to the user and carry on; they can re-sort at any time.

5. **Extract.** Read every Read chapter in full and the Skim chapters at their openings, headings and endings. For a book over about 150 pages, give each Read chapter to a subagent on Haiku 5.5 (`model: haiku`), in parallel, with the goal from step 1 and this brief:
   > Read <chapter file>. Return every claim, pattern, piece of advice and principle that serves <goal>, each with its page, the author's reason for it, and the example that best shows it in use. Quote the author's key sentence for each. Leave out what the reader already knows: <known ground>.

   Done when every Read chapter has its extract and every Skim chapter its one or two points.

6. **Write the notes** yourself from the extracts, in the shape below. Save them next to the book as `<book file name>.notes.md` and tell the user the path.

## Shape of the notes

Write the notes as connected prose, the way a colleague who read the book would explain it. Each idea is a paragraph of three to six sentences that flow into each other: the claim, why the author holds it (*because*), what it changes in practice (*so*), and where it stops applying (*but*). The reasoning between sentences is what lets the user teach the idea and use it, so keep it. Lists are for items that are truly parallel: the passages to read and the recall questions.

1. **The book in one paragraph:** its thesis and the argument that carries it, for this reader.
2. **Core ideas:** one paragraph each, most important first, each ending with its page reference.
3. **Patterns and advice:** one paragraph each: the situation it fits, what to do, why it works, the page.
4. **Philosophy:** one paragraph on the author's stance and where the user might disagree with it.
5. **Read these yourself:** the passages worth the user's own time, with page ranges and one line on why. Always include the worked examples behind patterns the user plans to apply, because examples teach the use of an idea that a summary only names. Extracts miss things, so the page references let the user check anything that matters.
6. **Sorted chapters:** the table from step 4, so the user sees what was skipped and why.
7. **Recall questions:** five questions on the core ideas, to answer from memory the next day and a week later. Recalling from memory is what makes the ideas stay.
