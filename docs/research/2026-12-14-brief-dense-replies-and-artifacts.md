# Brief, dense replies and artifacts: what keeps Claude Code short without losing facts

Research date: 2026-12-14. Primary sources: repository source code read at a pinned commit, official Claude Code and Claude API docs (downloaded as Markdown from `code.claude.com/docs/en/<page>.md` and `platform.claude.com/.../<page>.md` and grepped), paper abstracts, and NN/g articles. Quotes were read on the page given. Items read only in a search excerpt are labelled. The NN/g quotes, the paper abstracts (Liu, Chroma, Laban, Li, IFScale, CAVEWOMAN), Anthropic's context-engineering post, the Elastic post and the OpenAI cookbook were read by a fetch subagent that returned verbatim quotes. They were not re-checked against the page by hand. Hook, output-style, memory, skills and prompting-guide quotes were grepped from the downloaded Markdown. Anything not read is marked **unverified** or listed in section 7.

Question: the user typed "be brief" 112 times in 4 weeks (2026-11-16 to 2026-12-14), 75 of them as a bare "be brief." after a long reply. This happened while `rules/brief-replies.md` (in place since 2026-10-28) and the built-in Concise output style were both active. "Be brief" often came with "visualise" (15+) and 4 times with "didn't understand". Which design (skill, rule, hook, output style, or a mix) makes chat replies and generated artifacts brief but dense, with no loss of facts or clarity?

---

## TL;DR

1. Diagnosis (hypotheses, section 6.1): the Concise style says explanations and requested detail get **full length**, and says it wins conflicts. Explanations are where "be brief" came. Every current instruction also says *how to word* a reply, not *how much* to answer or *what shape* to use.
2. Replace Concise with a custom output style, `Brief` (`keep-coding-instructions: true`). It is sent with every request at system-prompt level. It holds a scope rule ("answer only what was asked"), "explain = high-level summary first", and a shape rule (table or small diagram past ~120 words or when comparing).
3. Add a 59-token `UserPromptSubmit` reminder that restates **scope and shape**, not "cut filler". Anthropic recommends a short reminder near the end of a long system prompt; a per-prompt hook extends that idea. Caveman's own Opus 5.5 data shows that a scope line moved length where wording rules did not.
4. Artifacts: add page rules to the style (one headline finding, lead ≤50 words, detail in `<details>`), plus a `PostToolUse` checker on HTML written to artifact paths. It blocks over-budget pages with a list of what to fix.
5. Don't install caveman or Chisle. They optimise tokens, restrict tables (caveman: no "decorative" tables; Chisle: none "it didn't ask for"), and measure 3% over "Answer concisely" (caveman). Don't use a Stop hook: the long reply has already been shown when it fires.
6. Measure success by "be brief" count per week, before and after.

---

## 1. Caveman and similar brevity skills

### 1.1 Caveman (JuliusBrussee/caveman)

Repo: https://github.com/JuliusBrussee/caveman, 126,754 stars (`gh search repos`, 2026-12-14), read at commit `c5fea1e` (2026-12-08), plugin version 5.1.0. Below, `SKILL.md` means https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/skills/caveman/SKILL.md.

**Exact prompt text (current, 4,678 bytes).** Core lines, verbatim from `SKILL.md`:

- "Respond terse like smart caveman. All technical substance stay. Only fluff die."
- "Caveman is a voice, not broken grammar. Reader pays per token and reads in a terminal. Every word earns its place. Every fact survives."
- Persistence: "Every response, whole session, until user says "stop caveman" or "normal mode". Unsure if still on? It is."
- Rule 1, answer first: "Answer, then reason, then next step. Pattern: `[thing] [action] [reason]. [next step].`"
- Rule 2: "No greeting, hedging, pleasantries, recap, or closer. No "Sure!", "Let me", "I'll now", "Hope this helps". No just/really/basically/actually/simply."
- Rule 4: "Drop a/an/the when the sentence still reads in one pass. Fragments fine. Never drop not/never/no/only/except. Numbers and units exact."
- Rule 5: "ASD-STE100 is the floor: 20 words max, active voice, imperative for instructions, one term per thing ... Compression and clarity conflict? Clarity wins."
- Rule 9: "No decorative tables or emoji. Never add a word to sound caveman. Caveman phrasing not shorter than plain? Use plain."
- When to break the rules: "Security warning.", "Irreversible action.", "User confused or repeats the question.", "Anything persisted outside chat: code, comments, commits, docs, issues, PRs ...", "You ask the user a question or offer options."
- Pre-send check: "First sentence announces what you will do? Delete." / "Last sentence recaps or offers help? Delete." / "Any sentence with two readings? Make it a full sentence."
- The skill's `description` triggers on "be brief": "Use for /caveman, "caveman mode", "talk like caveman", "be brief", "less tokens"."

The v1.0.0 text was shorter: "Respond like smart caveman. Cut articles, filler, pleasantries. Keep all technical substance." Its description claimed "Slash token usage ~75%" (https://github.com/JuliusBrussee/caveman/blob/v1.0.0/skills/caveman/SKILL.md).

**Intensity levels.**

- v2.0.0 (https://github.com/JuliusBrussee/caveman/blob/v2.0.0/skills/caveman/SKILL.md) had six levels: "lite, full (default), ultra, wenyan-lite, wenyan-full, wenyan-ultra". lite: "No filler/hedging. Keep articles + full sentences. Professional but tight". full: "Drop articles, fragments OK, short synonyms. Classic caveman." ultra: "Strip conjunctions ... One word when one word enough. State each fact once."
- Current (5.1.0) has three skills: `caveman`, `ultracave` ("Caveman at maximum compression: fragments, one word when one word is enough, each fact once"), and `megacave` ("Caveman in Classical Chinese: 文言文 register"). The last two set `disable-model-invocation: true`, so only the user can start them. Megacave says: "Token savings are small and noisy; never claim them." (https://github.com/JuliusBrussee/caveman/tree/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/skills).

**Claimed and measured savings, and how they were measured.**

| Claim | Number | Method | Source |
|---|---|---|---|
| v1.0.0 description | "~75%" | none given | v1.0.0 `SKILL.md` |
| v2.0.0 description | "65% (measured)" | baseline was **no system prompt**. The current evals README says this inflated the numbers: "Comparing a skill to the no-system-prompt baseline conflates the skill with the generic terseness ask, which is what an earlier version of this harness did and is why its numbers were inflated." | https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/evals/README.md |
| Current README, Opus 5.5, 10 dev questions | none 6,983 / `Answer concisely.` 4,334 / caveman 4,119 / ultracave 2,693 output tokens. "On top of it, `/caveman` cuts 3% more at the median and `/ultracave` 35% more." "The rules cost about 1,160 tokens of input." Measured on the 3.1.0 rules, "not yet re-run". | `evals/llm_run.py`: three arms (none, `Answer concisely.`, `Answer concisely.` + SKILL.md), each `claude -p` call isolated from user settings; tiktoken `o200k_base` | https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/README.md, `docs/HONEST-NUMBERS.md` |
| Fidelity | "no reviewed fidelity snapshot is committed, so no quality claim is published" | regex checks for numbers and negations exist, but no reviewed result | `docs/HONEST-NUMBERS.md` |

Third-party measurements:

- **JetBrains** (2026-07-06, Denis Shiryaev): SkillsBench, 86 of 87 tasks, Claude Code 2.1.200, `claude-sonnet-5` at `--effort low`, about 240 paired trials, caveman force-activated. "Advertised saving: 65%. Measured saving: 8.5%." (592k to 542k output tokens over 82 paired tasks.) Quality: "Sign test over the 18 non-ties: p = 0.82". Reason: "the tokens that dominate agent sessions are code and tool calls, which the skill deliberately preserves." https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/
- **Adobe Research, CAVEWOMAN** (Adeyemi, Rossi, Dernoncourt, 2026-06-23; abstract only): "Output compression cuts realized cost on most API models (1.4-2.4x per model, up to 3x in the best case)." "Input compression has the opposite effect, a strict lose-lose." On non-reasoning models, "roughly half of all generations are correct yet their surface text no longer entails the model's own unconstrained baseline generation." https://arxiv.org/abs/2606.24083
- **Elastic** (2026-04-29): "63.6% average token reduction" (1,284 to 467 tokens over 8 MCP scenarios). Tokenizer and run count not stated. https://www.elastic.co/search-labs/blog/elastic-caveman-ai-token-reduction
- **LemonCrow** (as reported in caveman's own HONEST-NUMBERS page, issue #727): "Billed output −44.1%. Total cost +0.06%. Initial cached context +1,532 tokens per run." https://github.com/JuliusBrussee/caveman/issues/727 (issue body read only in part).
- **edubraqd** (same page): on top of a CLAUDE.md that already asked for terse replies, caveman cut output 8%. Across 662 sessions, "output was 0.3% of all tokens". https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/docs/HONEST-NUMBERS.md

**How it is triggered and kept on.** It is a plugin with four hooks plus the skill (`.claude-plugin/plugin.json`, https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/.claude-plugin/plugin.json):

- `SessionStart` runs `caveman-activate.js`, which injects the full ruleset.
- `SubagentStart` runs the same script with `--subagent`. It returns `hookSpecificOutput: { hookEventName: 'SubagentStart', additionalContext: buildRuleset(mode) }` (`src/hooks/caveman-activate.js:314`).
- `UserPromptSubmit` runs `caveman-mode-tracker.js`. It parses `/caveman ...` commands, stores the mode in `~/.claude/.caveman-active`, and adds a reminder every turn.
- `SessionEnd` records stats.

The per-turn reminder, verbatim from `src/hooks/caveman-mode-tracker.js` (`reinforcementForMode`):

> 'CAVEMAN MODE ACTIVE (' + mode + '). ' + thesisLine + ' Answer only what was asked: no unrequested background, lists, examples, walkthroughs, or follow-up offers; give code, steps, or warnings when the task needs them. Security warnings, irreversible actions, multi-step order: normal prose. Technical terms, code, commands, paths, and errors stay exact.'

The code comment gives the reason for it: "The SessionStart hook injects the full ruleset once, but models lose it when other plugins inject competing style instructions every turn." It also says why the reminder goes last: "it is the directive for THIS reply, and recency is the point of it." https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/src/hooks/caveman-mode-tracker.js

**Failure modes and criticisms (issues):**

- **Opus 5.5 ignored the length rules until the reminder stated scope** (#1125, fixed by PR #1136, 2026-09-29). From #1136: "Opus 5.5 ignore caveman length at every level. Hooks fine: mode stored, ruleset injected, reminder sent each turn. Sonnet 5 fine with same setup." "Cause: reminder only say *how* to word answer ("drop articles, fragments"). Never say *how much* to answer." Adding the scope rule cut Opus 5.5 replies to two coding questions from 404 to 265 words at `full` (−34%) and from 517 to 234 at `lite` (−55%). "what is dns?" at `ultra` went from 199 to 18 words. Single runs mostly, "Run-to-run noise ~±10 words". Cost: "reminder grow ~40 input tokens per turn". https://github.com/JuliusBrussee/caveman/pull/1136 (the user report is https://github.com/JuliusBrussee/caveman/issues/1125).
- **Overhead can exceed savings.** #145: "Plugin instructions load every turn. Adds overhead." https://github.com/JuliusBrussee/caveman/issues/145. #550: one Cursor run used "4M+ tokens" with caveman against "1M only" without (not reproduced). https://github.com/JuliusBrussee/caveman/issues/550
- **Per-turn reinforcement is unwanted by some users.** #1468: "On current models one SessionStart injection is enough for me, and the repeat costs tokens every turn." The fix added `reinforce: false` / `CAVEMAN_REINFORCE=0`. https://github.com/JuliusBrussee/caveman/issues/1468
- **A literal "no narration" rule gave long silent turns.** #1162 cites #1127 and #1154: "No preamble, plan, or progress note before or between calls" is followed literally by Opus 5.5 and Fable 5.1, so the host had to step in with "the user hasn't heard from you". https://github.com/JuliusBrussee/caveman/pull/1162
- **Per-request billing gains nothing** (#506, cited in HONEST-NUMBERS; issue not opened).
- The Hacker News thread (https://news.ycombinator.com/item?id=47647455) timed out twice. **Not read.**

### 1.2 Similar skills compared

| Skill / style | Prompt size | How it stays on | Measured effect (their numbers) | Stance on tables and visuals | Fit for this user |
|---|---|---|---|---|---|
| **caveman** (above) | 4,678 B skill; "about 1,160 tokens of input" | Plugin: SessionStart + per-turn UserPromptSubmit reminder + SubagentStart | +3% shorter than `Answer concisely.` (n=10, Opus 5.5); JetBrains −8.5% agentic output, p=0.82 | "No decorative tables or emoji" | Low: optimises tokens, not reading. |
| **caveman-micro** (kuba-guzik), commit `e8c4904`, 2026-04-08 | 6 lines, "85 tokens" | Paste into CLAUDE.md | Opus: 227 → 180 avg output tokens vs "Be concise" (−21%), quality 100%. **Sample: 2 tasks × 3 runs per arm**, JSON-output tasks (`bench/results/live/bench-opus.md`) | silent | Shows a short prompt does as well as a long one. https://github.com/kuba-guzik/caveman-micro |
| **Chisle** (JayPokale), commit `904811c`, 2026-12-11 | 3,513 B skill; 838 tokens on Haiku, 1,201 on Sonnet/Opus (`docs/benchmarks.md`) | Hooks; per-turn line `'CHISLE ACTIVE.' + 'Prose: drop articles/filler/pleasantries/hedging. Fragments OK.' ...` | Opus 5.5 billed output 51% of bare (13 prompts × 3 runs); Haiku billed only −9%: "Chisle cuts the visible answer from 1,040 to 638 tokens and adds 279 tokens of thinking" | "Structure is tokens ... no headings, bullets, numbered steps, tables or recaps it didn't ask for" | Low: no table unless asked, while this user wants tables offered unasked. https://github.com/JayPokale/Chisle |
| **ponytail** (DietrichGebert), commit `c018488`, 2026-12-14, 213,120 stars | 3,496 B skill; 1,536 tokens on Haiku (per Chisle's measurement) | SessionStart + UserPromptSubmit hooks; levels lite/full/ultra | not read (its benchmarks were not opened) | Mostly code minimalism. Its prose goal: "a reply a busy human understands in one read"; "End your reply with one or two lines: what you skipped or did not check, and any risk the user must know." | Medium: the "skipped / risk" closing line fits `engineering-defaults.md`. https://github.com/DietrichGebert/ponytail |
| **Claude Code "Concise" output style** (built in) | not published; text as injected in this session | System prompt on every request (`outputStyle`) | not published | "Use headers, tables, and bullet lists only when they carry real structure, never as decoration" (as injected) | Already on; see 6.1 for its gap. https://code.claude.com/docs/en/output-styles |
| **Anthropic's sample instruction for Opus 5** | 2 sentences + a 1-line tail reminder | System prompt + "a short reminder near the end of the prompt" | "A short conciseness instruction is effective" (no numbers) | silent | High: it targets explanations directly. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 |
| **OpenAI `verbosity` parameter** (API, not a prompt) | n/a | API parameter | One poem on gpt-5-mini: low 560, medium 849, high 1288 tokens | n/a | Not available in Claude Code. Its advice still holds: "Keep prompts stable and use the parameter instead of re-writing." https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_new_params_and_tools (archived recipe) |

**What the comparison shows:**

- Every token skill measures tokens, not whether a reader understood.
- Two of them restrict tables to ones that carry structure or were asked for. Neither prefers a table or diagram over paragraphs, which is what this user's "visualise" asks for.
- Over a plain "be concise", long rule sets add little: caveman +3%, and caveman-micro's 85 tokens beat caveman's 552.
- The largest Opus-specific gain came from one scope sentence (#1136).

---

## 2. Claude Code enforcement mechanisms (official docs)

All quotes are from the docs downloaded on 2026-12-14 (`https://code.claude.com/docs/en/<page>.md`).

### 2.1 What each mechanism can and cannot do for reply length

| Mechanism | Where the text lands | Persists? | Can do | Cannot do | Cost |
|---|---|---|---|---|---|
| **Output style** | "Claude Code sends the active style's instructions with every request." A custom style replaces the coding section unless `keep-coding-instructions: true`. | Yes: set in `outputStyle`. A mid-session switch is "deliver[ed] ... as a message in the conversation" (prompt-caching page). | Set length and shape for every main-thread reply. "Output styles apply to the main conversation and to a fork". | Enforce. "An output style gives Claude instructions to follow. It doesn't guarantee that something always happens or never happens." Doesn't reach subagents: "Other subagents run their own system prompt, so styles don't change how they respond." | "A style's instructions add input tokens, though prompt caching reduces this cost after the first request in a session." https://code.claude.com/docs/en/output-styles |
| **CLAUDE.md / `~/.claude/rules/`** (where `brief-replies.md` lives) | "CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself." | Project-root CLAUDE.md "survives compaction: after `/compact`, Claude re-reads it from disk and re-injects it". | Standing facts and conventions. | Enforce: "there's no guarantee of strict compliance". "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." | Context on every request. https://code.claude.com/docs/en/memory |
| **Skill** | Description always in the listing. The body enters "as a single message and stays there across later turns" only when invoked. | After auto-compaction, "keeping the first 5,000 tokens of each", 25,000-token shared budget. | Task-specific procedures, such as an artifact checklist. | Shape every reply: the body loads only on invocation. "Claude Code does not re-read the skill file on later turns". | Listing tokens on every turn. https://code.claude.com/docs/en/skills |
| **`UserPromptSubmit` hook** | `additionalContext` or plain stdout is wrapped "in a system reminder and inserts it into the conversation at the point where the hook fired." | Fires on every prompt. | Put a short reminder next to each new prompt, the most recent position. | Enforce. Show anything to the user: "Neither channel produces a visible transcript entry." | Each reminder stays in history (N turns × its size). 30 s default timeout. Also fires on "A session-scoped scheduled task firing", "A background subagent reporting back", and "A message another session sends". Output "capped at 10,000 characters". https://code.claude.com/docs/en/hooks |
| **`SessionStart` hook** | `additionalContext` at session start. Matchers `startup`, `resume`, `clear`, `compact`, `fork`. | Re-runs on `compact`. | Re-inject rules after compaction. | Per-turn recency. Supports "only `command` and `mcp_tool` hooks". | Once per start or compaction. |
| **`Stop` / `SubagentStop` hook** | Input has `last_assistant_message`, "the text content of Claude's final response". | n/a | Make Claude continue: `decision: "block"` + `reason`, or a `type: "prompt"` judge returning `{"ok": false, "reason": ...}`. | Rewrite the reply already sent. Blocking means "the reason is fed back to Claude and the turn continues", so the user sees the long reply and then a second one. "8-consecutive-continuation cap". | One more model turn per block; a prompt hook adds a model call per stop (default timeout 30 s). |
| **`MessageDisplay` hook** | Display only. | n/a | Replace shown text: "`displayContent` replaces the displayed text on screen." | "They can't block the message or change what is stored in the transcript or sent to Claude." Sees text in `delta` batches, so it can't summarise a whole reply. | 10 s timeout. |
| **`PostToolUse` hook** with `if: "Write(*.html)"` | `decision: "block"` "adds the `reason` next to the tool result". | n/a | Check a written artifact and send back what to fix. | Judge clarity. It can only check counts and patterns. | One script run per matching write. |
| **`--append-system-prompt`** | Appended to the system prompt. | Per launch. | Same as an output style. | Interactive persistence ("better suited to scripts and automation"). | Same as a style. |

The best-practices page states the general rule: "If Claude keeps ignoring a line that *is* in `CLAUDE.md`, adding IMPORTANT probably won't fix it." "If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that's a sign the line belongs in a hook." https://code.claude.com/docs/en/best-practices

### 2.2 Exact shapes

UserPromptSubmit, add context (https://code.claude.com/docs/en/hooks, "UserPromptSubmit decision control"):

```json
{
  "hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": "My additional context here"
  }
}
```

Plain stdout on exit 0 also works: "Claude Code adds stdout it treats as plain text to Claude's context".

SessionStart:

```json
{ "hookSpecificOutput": { "hookEventName": "SessionStart", "additionalContext": "..." } }
```

Stop, block:

```json
{ "decision": "block", "reason": "Must be provided when Claude is blocked from stopping" }
```

Prompt-based Stop hook and its response schema:

```json
{ "hooks": { "Stop": [ { "hooks": [ { "type": "prompt",
  "prompt": "Evaluate if Claude should stop: $ARGUMENTS. Check if all tasks are complete." } ] } ] } }
```

```json
{ "ok": true | false, "reason": "Explanation for the decision", "impossible": true | false }
```

Output style frontmatter (https://code.claude.com/docs/en/output-styles):

```markdown
---
name: Diagrams first
description: Lead every explanation with a diagram
keep-coding-instructions: true
---
```

---

## 3. Why session-start instructions lose effect in long contexts

Evidence (abstracts and official pages; full papers not read):

- **Position.** "performance is often highest when relevant information occurs at the beginning or end of the input context" and "significantly degrades when models must access relevant information in the middle of long contexts." Liu et al., "Lost in the Middle", arXiv 2307.03172 (TACL): https://arxiv.org/abs/2307.03172. This is a retrieval task, not instruction following.
- **Length alone.** "model performance degrades as input length increases" even "under these minimal conditions". 18 LLMs including Claude Sonnet 4 and Opus 4. Chroma, "Context Rot", 2025-07-14: https://www.trychroma.com/research/context-rot
- **Instruction drift.** "we reveal a significant instruction drift within eight rounds of conversations", attributed to "attention decay over long exchanges". Li et al., COLM 2024. Tested on "LLaMA2-chat-70B and GPT-3.5" only. https://arxiv.org/abs/2402.10962
- **Multi-turn.** "an average drop of 39% across six generation tasks". "when LLMs take a wrong turn in a conversation, they get lost and do not recover". Laban et al., 2025: https://arxiv.org/abs/2505.06120
- **Instruction count.** "even the best frontier models only achieve 68% accuracy at the max density of 500 instructions", with a "bias towards earlier instructions". IFScale, 2025: https://arxiv.org/abs/2507.11538
- **Anthropic.** "as the number of tokens in the context window increases ... the model's ability to accurately recall information from that context decreases"; "LLMs have an "attention budget""; "find the smallest set of high-signal tokens". Effective context engineering, 2025-09-29: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Anthropic prompting docs.** "Queries at the end can improve response quality by up to 30 percent in tests, especially with complex, multidocument inputs." For verbosity specifically: "In a long system prompt, pair the instruction with a short reminder near the end of the prompt." https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices and https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5
- **Not found.** The Claude Code best-practices page does not say quality drops as context fills. It frames `/clear` as cost and focus: "it means the next task doesn't keep paying for the previous one's history."

**How strong the evidence is.** None of these studies measures a reply-length instruction in a current Claude model over a long agentic session. The drift study used 2023-era models. The position studies test retrieval. Treat "the rule decays" as plausible, not proven for this user's setup.

**Implications for reminder injection:**

1. Put the reminder next to the newest prompt. `UserPromptSubmit` inserts it "at the point where the hook fired", which is the end of the context: the position Liu et al. found strongest. Anthropic's advice is a reminder near the end of a long system prompt; a per-prompt hook is this report's extension of it, not Anthropic's wording.
2. Keep it short and stable. Anthropic's tail reminder is one line. Caveman #1468 shows users notice the per-turn cost. A 59-token reminder over 200 turns adds about 12k tokens to history.
3. Put *content* before *position*. This session already gets a per-turn "Concise output style is active. Be concise: lead with the result, skip preamble and narration, keep only what the user needs." line. The "be brief" requests went on anyway. Caveman #1136 found the same on Opus 5.5: the reminder was there every turn, and only a **scope** sentence moved length.
4. Re-inject after compaction. A conversation-only instruction disappears ("If an instruction disappeared after compaction, it was given only in conversation"). An output style is resent on every request, so it does not need this.

---

## 4. Information design: checkable rules for generated HTML artifacts

| Principle | Source (quote) | Checkable rule for an artifact (thresholds are **proposals**) |
|---|---|---|
| **BLUF** | AR 25-50 §1-36b: "Army writing will be concise, organized, and to the point. Two essential requirements include putting the main point at the beginning of the correspondence (bottom line up front) and using the active voice". §1-37: "The average length of a sentence should be about 15 words." "Write paragraphs that, with few exceptions, are no more than 10 lines." (read in a search excerpt of the PDF: https://home.army.mil/wood/application/files/3015/5751/8343/AR_25_50_Army_Correspondence.pdf) | One `<h1>` that states the finding, not the topic. The first `<p>` after it is the bottom line, ≤50 words. |
| **Inverted pyramid** | "the most important information (or what might even be considered the conclusion) is presented first"; "The first sentence of every paragraph should be the most important." NN/g, 2018-02-11: https://www.nngroup.com/articles/inverted-pyramid/ | Sections are ordered by importance. Each paragraph's first sentence carries its claim. ≤70 words per paragraph. |
| **Progressive disclosure** | "Initially, show users only a few of the most important options." "designs that go beyond 2 disclosure levels typically have low usability". NN/g, 2006-12-03: https://www.nngroup.com/articles/progressive-disclosure/ | Method, raw data and caveat detail go in `<details>`, at most one level deep. ≤600 visible prose words outside `<details>`, tables and code. |
| **Above the fold** | "users spent about 57% of their page-viewing time above the fold." "74% of the viewing time was spent in the first two screenfuls". NN/g, 2018-04-15: https://www.nngroup.com/articles/scrolling-and-attention/ | ≤150 prose words before the second section heading. The headline finding, the key number and the main visual sit in the first screen. |
| **Scanning, F-pattern** | "79 percent of our test users always scanned any new page they came across; only 16 percent read word-by-word." (NN/g, 1997: https://www.nngroup.com/articles/how-users-read-on-the-web/). "users will read about 20% of the text on the average page" (2008: https://www.nngroup.com/articles/how-little-do-users-read/). "Users first read in a horizontal movement, usually across the upper part of the content area." (2006: https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/). The 2017 update: "the F-shaped scanning pattern is bad for users and businesses" (https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) | Headings and table first columns start with the deciding word (the `skimmable-feeds.md` rule). Key numbers are bold or in a table, not buried mid-paragraph. |
| **Concise web writing** | "124% better usability" for concise, scannable, objective text; "half the word count (or less) than conventional writing". NN/g, 1997: https://www.nngroup.com/articles/how-users-read-on-the-web/ and https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/ | No promotional or filler phrasing. The checker bans a small list ("in this report", "it's worth noting", "in conclusion"). |
| **Data-ink, chartjunk** | "Data-ink ratio = data-ink / total ink used to print the graphic = proportion of a graphic's ink devoted to the non-redundant display of data-information"; "maximize the data-ink ratio, within reason"; "Above all else show the data." **Secondary**: Tufte (1983) quoted in Globus, NASA NAS-94-002 (1994): https://www.nas.nasa.gov/assets/nas/pdf/techreports/1994/nas-94-002.pdf. Tufte's own site had no text version (https://www.edwardtufte.com/notebook/chartjunk/). | Charts: no 3D, no decorative gradients or icons, light or no gridlines, direct labels instead of legends. One chart per claim. (A model or human reviewer judges this, not a script.) |

---

## 5. Prompt wording that keeps density

**What the evidence says:**

- **Vague "be concise" works on current models, but leaves room.** Anthropic: "A short conciseness instruction is effective." Its sample is specific about *what* to shorten, not only "be concise": "Keep responses focused, brief, and concise. Keep disclaimers and caveats short, and spend most of the response on the main answer. When asked to explain something, give a high-level summary unless an in-depth explanation is specifically requested." On Opus 5, "lowering the effort setting doesn't reliably shorten them. Prompt explicitly for conciseness." https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5
- **Positive framing beats banned lists.** "Tell Claude what to do instead of what not to do." "Positive examples of the communication style you want tend to be more effective than instructions about what not to do." Give the reason: "Claude can generalize from the explanation." https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- **Scope beats wording.** Caveman #1136 (above): wording rules ("drop articles") barely moved Opus 5.5. "Answer only what was asked: no unrequested background, lists, examples, walkthroughs, or follow-up offers" cut 26–55%. Small n.
- **Long rule sets add little over a short one.** Caveman: +3% over `Answer concisely.` (n=10). Caveman-micro: 85 tokens beat 552 (2 tasks × 3 runs). Chisle on Haiku: rulesets raise hidden thinking, which eats most of the savings.
- **Answer-first template.** Caveman's `[thing] [action] [reason]. [next step].` and Anthropic's "lead with the outcome: your first sentence should answer "what happened" or "what did you find,"" (Opus 5 guide, progress updates). No controlled comparison found.
- **Written deliverables need their own instruction.** "Separate from conversational verbosity, files that Claude Opus 5 writes to disk (reports, Markdown documents, summaries) are often longer than on prior models." Sample: "Match the length of written documents to what the task needs: cover the substance, but do not pad with filler sections, redundant summaries, or boilerplate." (Opus 5 guide.)
- **Word or line caps: no controlled evidence found.** Caveman PR #1136 used level-defined amounts ("lite = short paragraph, full = few short lines, ultra = core fact") and they worked, but the comparison was against no scope rule, not against vague wording. AR 25-50 gives sentence ≈15 words and paragraphs ≤10 lines for human writers. Caveman cites ASD-STE100's 20-word sentence (**not verified** against the standard).
- **Banned-phrase lists: no controlled evidence found.** Caveman and Chisle both carry them. Anthropic prefers positive framing. They are most useful in a deterministic checker, where a match is a fact, not a judgement.

**Conclusion:** use a short positive instruction that names scope ("only what was asked"), default depth ("explain = high-level summary"), and shape ("table or small diagram when comparing or past ~120 words"), plus 2–3 examples. Keep banned phrases in the artifact checker, not in the prompt.

---

## 6. Recommended design

### 6.1 Why the current setup leaks (hypotheses, to be tested)

1. **Concise licenses long explanations, and they are where "be brief" came.** The docs say Concise writes in full for "Anything you ask for: when you ask for an explanation or more detail, Claude answers in full." (https://code.claude.com/docs/en/output-styles) The injected style text, as seen in this session, says: "Give full detail on request — When the user asks for an explanation or detail, answer completely." It adds: "Where these rules conflict with more general communication or formatting guidance elsewhere in your instructions, these rules win." So at system-prompt level, a "why…?" or "explain…" prompt is told to answer at full length, and `brief-replies.md` (a user message) loses the conflict.
2. **Nothing states scope or shape.** `brief-replies.md` and Concise both say how to word a reply (lead with the answer, cut filler). Neither says "only what was asked", or when a table or diagram replaces paragraphs. Caveman hit the same wall on Opus 5.5 (#1136).
3. **Opus 5 runs long by default.** "Claude Opus 5's default user-facing responses run longer than prior Opus models'." (Opus 5 guide.) The same holds for files it writes.
4. **Position is not the main gap.** A per-turn "Concise output style is active..." line already appears in this session (origin not found in the docs read). "Be brief" still came 112 times. What the reminder says matters more than where it sits.

### 6.2 Minimal design (3 parts)

| Part | Mechanism | Covers |
|---|---|---|
| A | Custom output style `Brief`, replacing Concise (`outputStyle: "Brief"`) | All chat replies; artifact writing rules |
| B | `UserPromptSubmit` reminder, 59 tokens, plain stdout | Scope and shape on every prompt, at the end of context |
| C | `PostToolUse` checker on `Write`/`Edit` of `.html` under artifact paths | Deterministic page budgets |

**Cut, with one reason each:**

- **Caveman or Chisle install.** They optimise tokens and restrict tables. Their rules cost 968 (caveman) and 838 (Chisle) tokens on Haiku, 1,371 and 1,201 on Sonnet and Opus (Chisle's `docs/benchmarks.md`). Caveman adds only +3% over plain "concise".
- **Stop hook judge** (`type: "prompt"` on Stop). The long reply is already on screen when it fires. A block makes Claude write a second reply, and each stop costs an extra model call.
- **MessageDisplay rewrite.** It is display-only and sees `delta` batches, so it can't summarise. `brief-replies.md` already reached this conclusion.
- **A "be brief" trigger that rewrites the last reply.** Claude already does this when asked. The goal is to stop needing the ask.
- **A reminder gated on session length.** Simpler to send it every turn. 59 tokens per turn is cheap next to the replies it shortens.
- **SessionStart re-injection.** The output style is resent with every request and doesn't decay through compaction.
- **A subagent rule.** Subagent replies go to Claude, not to the user. Styles don't reach them, and that is fine.

**What differs from `rules/brief-replies.md`:**

- The text moves from a user-message rule to the output style (system prompt).
- It adds a scope rule, "explain = high-level summary first", a shape rule with triggers, and artifact rules.
- It keeps the examples (Anthropic: positive examples work best), the "Never shorten" list, and every clarity rule: the user's and the glossary's words, English after German terms, `file:line` instead of analogies, full paths, and the decisive error line.
- It drops nothing from `brief-replies.md`. After the switch, `brief-replies.md` should be deleted or reduced to a pointer, so that one rule is not kept in two places.

### 6.3 Part A: output style draft

Save as `~/.claude/output-styles/brief.md` (or keep it in this repo under `output-styles/brief.md` and symlink it). Set `"outputStyle": "Brief"` in `~/.claude/settings.json`, replacing `"Concise"`. Restart Claude Code, because style files are read at start.

```markdown
---
name: Brief
description: Answer first, only what was asked, tables over paragraphs; dense artifacts
keep-coding-instructions: true
---

# Brief

The user reads every reply in a terminal between other work and has asked for
brevity over a hundred times. A reply they must skim twice, or ask to shorten,
has failed. Brevity never costs a fact: every number, path, name, caveat and
decision that matters stays.

## Scope: how much to say

- Answer only what was asked. No background, alternatives, examples,
  walkthroughs or follow-up offers unless asked.
- When asked to explain something, give the high-level answer in a few lines.
  Go deeper only when the user asks for detail or depth.
- One recommendation, not a menu.

## Shape: how it looks

- Line 1 answers: yes/no, the result, the path, the number, the command.
- Comparing two or more things, a plan, or anything over about 120 words:
  use a table, a short numbered list, or a small diagram, not paragraphs.
- Sentences of 15 words or fewer, one idea each, plain words.
- Say each thing once. No closing recap.
- Report after work: Context / Done / Found / Next, dropping empty lines.

## Clarity: short is not clear

- Use the user's words and the glossary's. A new term gets a one-line plain
  definition the first time, or stays out.
- Put the English after every German term, the first time it appears.
- Explain with concrete steps and `file:line`, never with analogies.
- Name files by full path. Quote the decisive line of an error, not the log.

## Examples

Too long: "Great question! I looked at the test suite and ran it. It turns out
there are a few failures. Specifically, 2 of the 48 tests are failing..."
Brief: "2 of 48 tests fail, both in `auth/`. Likely cause: the token-expiry change."

Question "Should we use Redis or Postgres for the job queue?":
| | Redis | Postgres |
|---|---|---|
| Already deployed | no | yes |
| Durability | needs AOF | yes |
Recommend Postgres (`SKIP LOCKED`): no new service.

## Never shorten

Error output, failing tests, security warnings, confirmations before
destructive actions, and anything the user asked to see in full.

## Artifacts (HTML pages, reports, files written for people)

- `<h1>` states the one finding, not the topic.
- The first paragraph is the bottom line, 50 words or fewer.
- Order sections by importance; each paragraph's first sentence is its claim.
- Put method, raw data and long caveats in `<details>`, one level deep.
- Prefer a table or one chart per claim over prose. Charts: direct labels,
  no 3D, no decoration.
- About 600 visible prose words at most; the rest goes in `<details>` or tables.
- Match length to what the task needs; no filler sections or repeated summaries.
```

### 6.4 Part B: per-prompt reminder

`~/.claude/hooks/brief-reminder.txt` (42 words; **59 tokens** with tiktoken `o200k_base`, 60 with `cl100k_base`, measured 2026-12-14; Claude's own tokenizer was not available, so its count is **unverified**):

```text
Reply shape: line 1 answers. Answer only what was asked: no background, options, examples or recap unless asked. Comparing, planning or over 120 words: table or small diagram, not paragraphs. Keep every number, path and caveat; errors, warnings and confirmations stay full.
```

The last clause repeats the style's "Never shorten" list, because the reminder sits at the newest position and could otherwise outrank it.

It uses plain stdout, which the docs accept on `UserPromptSubmit` exit 0, so no script or JSON is needed.

### 6.5 Part C: artifact checker

`~/.claude/hooks/check-artifact.py`, tested in a scratch folder. Output from that test is below the script.

```python
#!/usr/bin/env python3
"""PostToolUse hook: check a written .html artifact against the dense-artifact budgets."""
import json, os, re, sys
from html.parser import HTMLParser

LEAD_MAX = 50        # words in the first paragraph after <h1> (BLUF)
TOP_MAX = 150        # visible prose words before the second section heading
PROSE_MAX = 600      # visible prose words outside <details>, tables, code, svg
PARA_MAX = 70        # words in any one paragraph or list item
FILLER = ["in this report", "it's worth noting", "it is worth noting",
          "in conclusion", "let's dive", "as mentioned", "in summary"]
# Only pages written as artifacts: app code and templates are never checked.
ARTIFACT_PATHS = os.environ.get("BRIEF_ARTIFACT_PATHS", r"/scratchpad/|/artifacts?/|/docs/research/")
SKIP = {"script", "style", "details", "table", "pre", "code", "svg", "nav", "footer"}

class Walk(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0; self.h1 = False; self.h2 = 0
        self.blocks = []; self.cur = None; self.lead = None
    def handle_starttag(self, tag, attrs):
        if tag in SKIP: self.skip += 1
        if tag == "h1": self.h1 = True
        if tag in ("h2", "h3"): self.h2 += 1
        if tag in ("p", "li") and not self.skip: self.cur = [tag, self.h2, []]
    def handle_endtag(self, tag):
        if tag in SKIP and self.skip: self.skip -= 1
        if tag in ("p", "li") and self.cur:
            text = " ".join(self.cur[2]); self.blocks.append((self.cur[0], self.cur[1], text))
            if self.lead is None and self.cur[0] == "p" and self.h1: self.lead = text
            self.cur = None
    def handle_data(self, data):
        if self.cur is not None and not self.skip: self.cur[2].append(data)

def words(t): return len(re.findall(r"\w[\w'’-]*", t))

def check(html):
    w = Walk(); w.feed(html); out = []
    if not w.h1: out.append("no <h1> headline: state the one finding as the headline")
    if w.lead is None: out.append("no lead paragraph after <h1>: put the bottom line first")
    elif words(w.lead) > LEAD_MAX: out.append(f"lead paragraph has {words(w.lead)} words (max {LEAD_MAX})")
    top = sum(words(t) for _, sec, t in w.blocks if sec <= 1)
    if top > TOP_MAX: out.append(f"{top} prose words before the second section (max {TOP_MAX}); move detail into <details>")
    prose = sum(words(t) for _, _, t in w.blocks)
    if prose > PROSE_MAX: out.append(f"{prose} visible prose words (max {PROSE_MAX}); collapse detail into <details> or a table")
    for tag, _, t in w.blocks:
        if words(t) > PARA_MAX: out.append(f"<{tag}> of {words(t)} words (max {PARA_MAX}): \"{t[:60].strip()}...\"")
    low = html.lower()
    out += [f"filler phrase: \"{f}\"" for f in FILLER if f in low]
    return out

def main():
    data = json.load(sys.stdin)
    path = data.get("tool_input", {}).get("file_path", "")
    if not path.endswith((".html", ".htm")) or not re.search(ARTIFACT_PATHS, path): return
    try: html = open(path, encoding="utf-8").read()
    except OSError: return
    problems = check(html)
    if problems:
        print(json.dumps({"decision": "block",
                          "reason": "Artifact over its density budget. Fix, then rewrite the file:\n- " + "\n- ".join(problems[:8])}))

if __name__ == "__main__":
    main()
```

Test run (scratch folder, 2026-12-14). `bad.html` has no `<h1>`, a 97-word paragraph that opens "In this report", and 787 prose words. `good.html` has an `<h1>`, a 19-word lead, a table, and 400 words inside `<details>`:

```text
== bad
{"decision": "block", "reason": "Artifact over its density budget. Fix, then rewrite the file:\n- no <h1> headline: state the one finding as the headline\n- no lead paragraph after <h1>: put the bottom line first\n- 787 visible prose words (max 600); collapse detail into <details> or a table\n- <p> of 97 words (max 70): \"In this report we look at things. word word word word word w...\"\n- <p> of 90 words (max 70): \"word word word word word word word word word word word word...\"\n- filler phrase: \"in this report\""}
exit=0
== good
exit=0
md exit=0      (a .md path is ignored)
```

A second run checked the scope filter: `app/src/index.html` with the same bad content, and `BRIEF_ARTIFACT_PATHS='/artifacts?/'`, printed nothing (exit 0, 0 bytes). App pages and templates are therefore never blocked unless their path matches.

**Limits:**

- It counts and pattern-matches. It cannot judge whether the headline is the right finding, or whether a chart has chartjunk. That stays in the style (Part A) and the `artifact-design` skill.
- It checks only `.html` files whose path matches `BRIEF_ARTIFACT_PATHS` (default: scratchpad, `artifact(s)/`, `docs/research/`). Without that filter it would block an app's `index.html` and make Claude "fix" real code. Adjust the regex to where artifacts are actually written.
- Artifacts published without a local `Write` (inline HTML sent straight to an MCP publish tool) bypass it.
- The thresholds are proposals, not measured optima.

### 6.6 settings.json changes

Add these to the existing arrays in `~/.claude/settings.json`. Don't replace them: `UserPromptSubmit` and `PostToolUse` already exist (the Orca hooks). Remove the `//` comments before pasting. No `if` field is used: how `if: "Write(*.html)"` matches files outside the working directory (the scratchpad) was not checked in `permissions.md`, and the script filters by extension and path itself. A project's `.claude/settings.local.json` `outputStyle` overrides the global one; `/output-style` writes there (https://code.claude.com/docs/en/output-styles).

```jsonc
{
  "outputStyle": "Brief",                       // was "Concise"
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [ /* existing Orca hook, unchanged */ ] },
      { "hooks": [ { "type": "command",
                     "command": "cat \"$HOME/.claude/hooks/brief-reminder.txt\"",
                     "timeout": 5 } ] }
    ],
    "PostToolUse": [
      /* existing PostToolUse entries, unchanged */
      { "matcher": "Write|Edit",
        "hooks": [ { "type": "command",
                     "command": "python3 -I \"$HOME/.claude/hooks/check-artifact.py\"",
                     "timeout": 10 } ] }
    ]
  }
}
```

**Costs:**

- 59 tokens per prompt stay in history. The reminder also fires on scheduled tasks, background-subagent reports and cross-session messages.
- One Python start per `Write` or `Edit` (about tens of milliseconds; not measured); only artifact-path HTML is parsed.
- Each block costs one rewrite turn.
- The style's input tokens are cached after the first request.

---

## 7. Open questions / not verified

- **Does it work?** Nothing here was measured on this user's sessions. Proposed test: count "be brief" (and "visualise", "didn't understand") per week for the 4 weeks after the switch, against the 112 / 4 weeks baseline. Optionally run a small A/B with `claude -p` on 10 saved explanation prompts: Concise against Brief, and Brief with and without the reminder. Compare word counts and blind-read clarity, following caveman's `evals/llm_run.py` arms. Code tests never call a model; this is an eval and runs only on request.
- **Origin of the per-turn "Concise output style is active..." line.** Seen in this session. Not found in the output-styles, hooks or prompt-caching docs read. It may come from the host (T3 Code) or from Claude Code internals. **Unverified.**
- **Built-in Concise style text.** Quoted as injected in this session. Anthropic does not publish it on the docs page read.
- **Not run inside Claude Code.** The output style, the reminder hook and the settings snippet were not loaded in a live session. Only `check-artifact.py` was run, standalone, with sample hook JSON on stdin.
- **Claude tokenizer count** of the reminder. Only tiktoken was available.
- **Threshold values** (50 / 150 / 600 / 70 words, the 120-word table trigger) are proposals built on the NN/g and AR 25-50 numbers in section 4, not tested values.
- **Papers** in section 3 were read as abstracts only. Liu et al. venue: the arXiv comment says TACL 2023; the brief said 2024.
- **AR 25-50** was read in a search-engine excerpt of the PDF, not in the opened PDF. **Tufte** was read through a secondary source (NASA NAS-94-002).
- **Ponytail's benchmarks** and **Chisle's full methodology** were not read. Ponytail's 1,536-token size is Chisle's measurement.
- Caveman issues #506, #727 (full body), #1127 and #1154 were read only through other pages that cite them.

## 8. Sources tried and not opened

- Hacker News thread on caveman, https://news.ycombinator.com/item?id=47647455: timed out twice.
- `https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/long-context-tips`: redirected to the general prompting best-practices page, which holds the long-context section quoted above.
- US Army publication page for AR 25-50 (armypubs.army.mil): "No record was found". plainlanguage.gov redirected to digital.gov with no BLUF definition.
- Tufte's own site: the chartjunk page is images only.
