#!/usr/bin/env python3
"""Voice one part of a video script.

Usage: voice.py <script.json> <part-id> <out-dir>

Reads the part's beats, voices every line with the fixed voice (one TTS call per line, cached by
text + tone + voice), normalises loudness, joins the clips with the pauses the script asks for, and
writes into <out-dir>:
  audio/<line-id>.mp3   one clip per line (cache)
  narration.mp3         the whole part, clips plus silences
  timing.json           {"DUR": total, "<line-id>": start, "<line-id>.end": end, "<beat-id>": start, ...}
"""
import hashlib
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "explainer-video"
SAMPLE_RATE = 48000
LINE_GAP = 0.25   # seconds between lines of one beat (user: pace was too slow at 0.35)
BEAT_GAP = 0.6    # seconds after a beat unless it sets pause_after
LEAD_IN = 0.4     # silence before the first line
TAIL = 1.5        # silence after the last line


def load_env(name):
    env = {}
    for line in (CONFIG_DIR / name).read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def tts(text, tone, speed, out, secrets, voice, tempo=1.0):
    body = {
        "model": voice["OPENROUTER_TTS_MODEL"],
        "voice": voice["OPENROUTER_TTS_VOICE"],
        "input": text,
        "instructions": tone,
        "speed": speed,
        "response_format": "mp3",
    }
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/audio/speech",
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {secrets['OPENROUTER_API_KEY']}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    tmp = out.with_suffix(".raw.mp3")
    tmp.write_bytes(raw)
    # Loudness-normalise each clip so tone changes between beats don't jump in volume.
    subprocess.run(
        ["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(tmp),
         "-af", f"atempo={tempo},loudnorm=I=-18:TP=-1.5:LRA=11", "-ar", str(SAMPLE_RATE), "-ac", "1", str(out)],
        check=True,
    )
    tmp.unlink()


def duration(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def main():
    script_path, part_id, out_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    script = json.loads(Path(script_path).read_text())
    part = next(p for p in script["parts"] if p["id"] == part_id)
    secrets, voice = load_env("secrets.env"), load_env("voice.env")
    audio = out_dir / "audio"
    audio.mkdir(parents=True, exist_ok=True)

    timing, pieces, t = {}, [], LEAD_IN
    pieces.append(("silence", LEAD_IN))
    for beat in part["beats"]:
        timing[beat["id"]] = round(t, 3)
        tone = beat["tone"]
        tempo = script.get("tempo", 1.1)  # pitch-preserving speed-up; Qwen reads ~130 wpm, the user found that slow
        speed = beat.get("speed", 1.0)
        for i, line in enumerate(beat["lines"]):
            key = hashlib.sha1(json.dumps([line["text"], tone, speed, voice, tempo]).encode()).hexdigest()[:10]
            clip = audio / f"{line['id']}.{key}.mp3"
            if not clip.exists():
                print(f"voicing {line['id']}: {line['text'][:60]}", flush=True)
                tts(line["text"], tone, speed, clip, secrets, voice, tempo)
            d = duration(clip)
            timing[line["id"]] = round(t, 3)
            timing[line["id"] + ".end"] = round(t + d, 3)
            pieces.append(("clip", clip))
            t += d
            gap = line.get("pause_after", LINE_GAP if i < len(beat["lines"]) - 1 else beat.get("pause_after", BEAT_GAP))
            pieces.append(("silence", gap))
            t += gap
    timing[part_id + ".end"] = round(t, 3)
    t += TAIL - pieces[-1][1]
    pieces[-1] = ("silence", TAIL)
    timing["DUR"] = round(t, 3)

    # Join with ffmpeg concat over a list of clips and generated silences.
    lst = out_dir / "concat.txt"
    with lst.open("w") as f:
        for kind, v in pieces:
            if kind == "clip":
                f.write(f"file '{v.resolve()}'\n")
            else:
                sil = audio / f"silence-{v:.3f}.mp3"
                if not sil.exists():
                    subprocess.run(
                        ["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "lavfi",
                         "-i", f"anullsrc=r={SAMPLE_RATE}:cl=mono", "-t", f"{v:.3f}", str(sil)],
                        check=True,
                    )
                f.write(f"file '{sil.resolve()}'\n")
    subprocess.run(
        ["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
         "-i", str(lst), "-ar", str(SAMPLE_RATE), "-ac", "1", "-b:a", "160k", str(out_dir / "narration.mp3")],
        check=True,
    )
    real = duration(out_dir / "narration.mp3")
    (out_dir / "timing.json").write_text(json.dumps(timing, indent=1))
    words = sum(len(l["text"].split()) for b in part["beats"] for l in b["lines"])
    print(f"{part_id}: {timing['DUR']:.1f}s planned, {real:.1f}s joined, {words} words, "
          f"{words / (timing[part_id + '.end'] - LEAD_IN) * 60:.0f} wpm incl. pauses")


if __name__ == "__main__":
    main()
