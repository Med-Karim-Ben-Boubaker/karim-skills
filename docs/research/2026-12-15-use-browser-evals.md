# use-browser evals, 2026-12-15

Three cases in `skills/use-browser/evals/`, one run each per configuration, Opus 5.5 at effort medium (the model under test), real browser runs except the LinkedIn dry run.

| Case | With skill (iteration 2) | Without skill | What the difference was |
|---|---|---|---|
| proves-panel-animation | 6/6 | 4/6 | The baseline drove a Playwright script and proved the animation with stills and a GIF built from frames; it recorded no video. With the skill: agent-browser, an MP4, its contact sheet looked at frame by frame, a 19 KB GIF, session closed. |
| debugs-empty-list | 4/4 | 3/4 | Both found the 404 on `/api/items.json`. The baseline used the Playwright MCP; the skill run used agent-browser's `network requests` in the repro session. |
| reads-linkedin-feed | 4/4 | 4/4 | Both planned read-only `opencli linkedin timeline` and `connections`. |
| **Total** | **14/14 (100%)** | **11/14 (79%)** | Time 52 s vs 64 s on average; tokens about equal (~65k). The skill-creator benchmark averages per-case rates instead: 100% vs 81%. |

**Iteration 1 → 2.** In iteration 1 the skill run planned `opencli linkedin feed`, a command that doesn't exist (LinkedIn's feed is `timeline`): it took the dry run's "touch no browser" to forbid `opencli --help` too. The skill now says `opencli list` and `--help` read only opencli's own command list and that command names are never guessed; iteration 2 looked them up and planned the right commands.

**Limits.** One run per configuration, so no variance estimate; iteration 2 reused iteration 1's baselines (same prompt, no skill). Each with-skill run was handed the skill's path, so these runs test what the skill makes the agent do, not whether it loads on its own. The cases where the baseline already succeeds (naming the cause, read-only plan) don't discriminate; the discriminating checks are the tool choice and the video.
