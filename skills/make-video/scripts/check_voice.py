#!/usr/bin/env python3
"""Check that every voiced line says what the script says.

Usage: check_voice.py <script.json> <part-id> <part-dir>

Transcribes each line's clip on its own with Whisper (a joined narration makes Whisper carry
context across sentences and swap words that were spoken correctly) and prints every line whose
transcript differs from the script beyond number and spelling noise. Exit 1 if any line differs.
"""
import difflib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

NUM = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7",
       "eight": "8", "nine": "9", "ten": "10", "percent": "%"}


def norm(s):
    s = s.lower().replace("-", " ").replace("%", " percent")
    words = re.sub(r"[^a-z0-9' ]", " ", s).split()
    return [NUM.get(w, w) for w in words]


def main():
    script, part_id, part_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    part = next(p for p in json.loads(Path(script).read_text())["parts"] if p["id"] == part_id)
    lines = [l for b in part["beats"] for l in b["lines"]]
    clips = {}
    for l in lines:
        found = sorted((part_dir / "audio").glob(f"{l['id']}.*.mp3"), key=lambda p: p.stat().st_mtime)
        clips[l["id"]] = found[-1]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["whisper", *map(str, clips.values()), "--model", "small", "--language", "en",
                        "--output_format", "txt", "--output_dir", tmp],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        bad = 0
        for l in lines:
            hyp = (Path(tmp) / (clips[l["id"]].stem + ".txt")).read_text()
            a, b = norm(l["text"]), norm(hyp)
            ratio = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
            if ratio < 0.97:
                bad += 1
                print(f"{l['id']} ({ratio:.2f})\n  script: {l['text']}\n  heard:  {hyp.strip()}")
    print(f"{len(lines) - bad}/{len(lines)} lines match")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
