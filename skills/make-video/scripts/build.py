#!/usr/bin/env python3
"""Fill a part's scene template with narration timings.

Usage: build.py <scene.src.html> <timing.json> <out index.html>

In the template, {{line-id}} becomes that line's start second, {{line-id.end}} its end,
{{beat-id}} the beat's start, {{DUR}} the part's total duration. Ids use letters, digits, _ and . only. Arithmetic is allowed:
{{s3+0.4}}, {{s3.end-0.2}}, and {{s20@0.33}} = a third of the way through line s20
(place a visual where its words fall in the sentence: the share of characters before them). Every placeholder must resolve, or the build fails.
"""
import json
import re
import sys
from pathlib import Path

src, timing_path, out = sys.argv[1:4]
T = json.loads(Path(timing_path).read_text())
html = Path(src).read_text()


def sub(m):
    expr = m.group(1).strip()
    mm = re.fullmatch(r"([A-Za-z0-9_]+(?:\.end)?)(?:@([0-9.]+))?\s*([+-]\s*[0-9.]+)?", expr)
    if not mm or mm.group(1) not in T:
        sys.exit(f"unresolved placeholder {{{{{expr}}}}}")
    key, frac, off = mm.groups()
    v = T[key]
    if frac:  # fraction of the line's spoken duration, e.g. {{s20@0.33}}
        v = T[key] + float(frac) * (T[key + ".end"] - T[key])
    if off:
        v += float(off.replace(" ", ""))
    return f"{v:.3f}"


html = re.sub(r"\{\{([^}]+)\}\}", sub, html)
Path(out).write_text(html)
print(f"wrote {out} ({T['DUR']:.1f}s)")
