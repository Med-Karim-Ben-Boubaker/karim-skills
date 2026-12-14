import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

spec = importlib.util.spec_from_file_location(
    "check_artifact", os.path.join(os.path.dirname(__file__), "check-artifact.py"))
ca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ca)

FILLER_PARA = "<p>" + "word " * 90 + "</p>"
BAD = "<html><body><h2>Topic</h2><p>In this report we look at things.</p>" + FILLER_PARA * 8 + "</body></html>"
GOOD = ("<html><body><h1>Postgres wins: no new service</h1><p>Use Postgres SKIP LOCKED for the queue.</p>"
        "<table><tr><td>" + "cell " * 300 + "</td></tr></table>"
        "<details><summary>Method</summary>" + FILLER_PARA * 10 + "</details>"
        + "<p>" + "fact " * 40 + "</p>" * 1 + "</body></html>")
PROTOTYPE = "<html><body><div id=app><button>Run</button><p>Pick a town.</p></div><script>let x=1</script></body></html>"


def run(payload):
    buf = io.StringIO()
    sys.stdin = io.StringIO(json.dumps(payload))
    with redirect_stdout(buf):
        ca.main()
    out = buf.getvalue()
    return json.loads(out) if out else None


class CheckTest(unittest.TestCase):
    def test_bad_report_lists_problems(self):
        problems = ca.check(BAD)
        self.assertTrue(any("no <h1>" in p for p in problems))
        self.assertTrue(any("visible prose words" in p for p in problems))
        self.assertTrue(any("in this report" in p for p in problems))

    def test_good_report_passes(self):
        self.assertEqual(ca.check(GOOD), [])

    def test_prototype_without_headline_passes(self):
        self.assertEqual(ca.check(PROTOTYPE), [])

    def test_long_lead_flagged(self):
        page = "<h1>X wins</h1>" + ("<p>" + "w " * 60 + "</p>") * 3
        self.assertTrue(any("lead paragraph has 60" in p for p in ca.check(page)))

    def test_full_text_marker_skips_budget(self):
        self.assertEqual(ca.check("<!-- brief:full -->" + BAD), [])

    def test_void_tags_do_not_break_counting(self):
        page = "<h1>A</h1><p>short<br>lead</p>" + ("<p>" + "w " * 60 + "<img src=x></p>") * 3
        self.assertEqual(ca.check(page), [])


class HookTest(unittest.TestCase):
    def write(self, folder, html):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, folder), exist_ok=True)
        path = os.path.join(d, folder, "page.html")
        with open(path, "w") as f:
            f.write(html)
        return path

    def test_post_write_in_artifact_path_blocks(self):
        path = self.write("scratchpad", BAD)
        out = run({"hook_event_name": "PostToolUse", "tool_name": "Write", "tool_input": {"file_path": path}})
        self.assertEqual(out["decision"], "block")

    def test_post_write_in_app_path_ignored(self):
        path = self.write("app/src", BAD)
        self.assertIsNone(run({"hook_event_name": "PostToolUse", "tool_name": "Write",
                               "tool_input": {"file_path": path}}))

    def test_markdown_ignored(self):
        self.assertIsNone(run({"hook_event_name": "PostToolUse", "tool_name": "Write",
                               "tool_input": {"file_path": "/x/scratchpad/notes.md"}}))

    def test_publish_inline_content_denied(self):
        out = run({"hook_event_name": "PreToolUse", "tool_name": "mcp__claude-artifacts__publish_version",
                   "tool_input": {"content": BAD}})
        self.assertEqual(out["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_publish_files_reads_html_entry(self):
        path = self.write("anywhere", BAD)
        out = run({"hook_event_name": "PreToolUse", "tool_name": "mcp__claude-artifacts__publish_files",
                   "tool_input": {"files": [{"as": "index.html", "path": path}, {"as": "a.css", "path": "/nope"}]}})
        self.assertEqual(out["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_publish_good_page_allowed(self):
        self.assertIsNone(run({"hook_event_name": "PreToolUse", "tool_name": "mcp__claude-artifacts__publish_version",
                               "tool_input": {"content": GOOD}}))

    def test_missing_file_ignored(self):
        self.assertIsNone(run({"hook_event_name": "PostToolUse", "tool_name": "Write",
                               "tool_input": {"file_path": "/x/scratchpad/gone.html"}}))


if __name__ == "__main__":
    unittest.main()
