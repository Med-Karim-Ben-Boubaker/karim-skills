---
status: accepted
---

# One browser tool per job, and video proof for anything that moves

Agents had seven ways to reach a browser (agent-browser, opencli, Playwright MCP, chrome-devtools MCP, Claude in Chrome, the desktop app's built-in browser, T3 Code's preview) and no rule for which to use, so the choice changed per session and the user couldn't predict it. UI proofs were screenshots, which can't show an animation, a transition or a flow working.

**Decision.** A new skill, `use-browser`, gives each job one tool. `agent-browser` tests, dogfoods, debugs (network, console, DOM, traces, React) and records proof, in its own Chromium with one named session per task. `opencli` reads data from sites the user is logged in to, through their own Chrome, running `[read]` commands freely and `[write]` commands only on an explicit ask. T3 Code's preview is for pages the user watches. Committed e2e suites stay on the repo's test library. Anything that happens over time is proven with a short MP4 (`agent-browser record … --contact-sheet`) plus a GIF for the PR; the agent judges it from the contact sheet, because it can't watch video. `prove-change`, `write-pr`, `diagnose-bug`, `diagram-code` and the run-recipe template point to it. `scripts/install-browser-tools.sh` installs the programs, since plugins can't.

**Considered options:** chrome-devtools MCP for debugging: agent-browser already exposes network, console, HAR, traces and profiles from the same session as the repro; add it only for its performance analysis. Playwright MCP: same job as agent-browser with larger snapshots. Claude in Chrome for the logged-in browser: overlaps opencli, which has per-site commands tagged read or write.

**Revisit when:** a browser job comes up that agent-browser or opencli can't do, or reviewers find GIF proofs too large or too slow to read.
