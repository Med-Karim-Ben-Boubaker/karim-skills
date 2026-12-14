#!/usr/bin/env python3
"""Check an HTML artifact against the Brief output style's page budgets.

Runs as a Claude Code hook:
- PostToolUse on Write|Edit: checks the written .html file when its path looks
  like an artifact (BRIEF_ARTIFACT_PATHS), and asks Claude to rewrite it.
- PreToolUse on the artifact publish tools: checks the page before it is
  published, and denies the publish until it fits.

Pages with little prose (prototypes, tools, diagrams) are never blocked for a
missing headline or lead; only prose-heavy pages are held to the budgets.
A page the user asked to get in full carries <!-- brief:full --> and is skipped.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

LEAD_MAX = 50
PROSE_MAX = 600
PARA_MAX = 70
PROSE_PAGE = 150  # below this many visible prose words a page is not a report
FILLER = ["in this report", "it's worth noting", "it is worth noting", "in conclusion",
          "let's dive", "as mentioned above", "in summary,", "this page provides"]
ARTIFACT_PATHS = os.environ.get(
    "BRIEF_ARTIFACT_PATHS", r"/scratchpad/|/artifacts?/|/docs/research/|/reports?/")
SKIP = {"script", "style", "details", "table", "pre", "code", "svg", "nav", "footer", "template"}
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "col", "area", "base", "embed", "track"}


class Walk(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.h1 = False
        self.blocks = []
        self.cur = None
        self.lead = None

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        if tag in SKIP:
            self.skip += 1
        if tag == "h1":
            self.h1 = True
        if tag in ("p", "li") and not self.skip:
            self.cur = [tag, []]

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        if tag in ("p", "li") and self.cur:
            text = " ".join(self.cur[1]).strip()
            self.blocks.append((self.cur[0], text))
            if self.lead is None and self.cur[0] == "p" and self.h1 and text:
                self.lead = text
            self.cur = None

    def handle_data(self, data):
        if self.cur is not None and not self.skip:
            self.cur[1].append(data)


def words(text):
    return len(re.findall(r"\w[\w'’-]*", text))


def check(html):
    if "brief:full" in html:
        return []
    w = Walk()
    w.feed(html)
    prose = sum(words(t) for _, t in w.blocks)
    if prose < PROSE_PAGE:
        return []
    out = []
    if not w.h1:
        out.append("no <h1>: state the one finding as the headline")
    if w.lead is None:
        out.append("no lead paragraph after the <h1>: put the bottom line first")
    elif words(w.lead) > LEAD_MAX:
        out.append(f"lead paragraph has {words(w.lead)} words (max {LEAD_MAX})")
    if prose > PROSE_MAX:
        out.append(f"{prose} visible prose words (max {PROSE_MAX}): cut, or move detail into <details> or a table")
    low = html.lower()
    out += [f"filler phrase: \"{f}\"" for f in FILLER if f in low]
    long_blocks = [(tag, t) for tag, t in w.blocks if words(t) > PARA_MAX]
    for tag, t in long_blocks[:3]:
        out.append(f"<{tag}> of {words(t)} words (max {PARA_MAX}): \"{t[:60]}...\"")
    if len(long_blocks) > 3:
        out.append(f"{len(long_blocks) - 3} more paragraphs over {PARA_MAX} words")
    return out


def pages(data):
    """Yield the HTML of every page this tool call writes or publishes."""
    tool = data.get("tool_name", "")
    inp = data.get("tool_input") or {}
    if tool in ("Write", "Edit", "MultiEdit"):
        path = inp.get("file_path", "")
        if path.endswith((".html", ".htm")) and re.search(ARTIFACT_PATHS, path):
            try:
                with open(path, encoding="utf-8") as f:
                    yield f.read()
            except OSError:
                pass
    elif "publish" in tool:
        if isinstance(inp.get("content"), str):
            yield inp["content"]
        for item in inp.get("files") or []:
            served = item.get("as", "") if isinstance(item, dict) else ""
            if served.endswith((".html", ".htm")) and item.get("path"):
                try:
                    with open(item["path"], encoding="utf-8") as f:
                        yield f.read()
                except OSError:
                    pass
        path = inp.get("file_path", "")
        if path.endswith((".html", ".htm")):
            try:
                with open(path, encoding="utf-8") as f:
                    yield f.read()
            except OSError:
                pass


def main():
    data = json.load(sys.stdin)
    problems = []
    for html in pages(data):
        problems += check(html)
    if not problems:
        return
    reason = "Page is over the Brief artifact budget. Fix these, then write it again:\n- " + "\n- ".join(problems)
    if data.get("hook_event_name") == "PreToolUse":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                 "permissionDecision": "deny",
                                                 "permissionDecisionReason": reason}}))
    else:
        print(json.dumps({"decision": "block", "reason": reason}))


if __name__ == "__main__":
    main()
