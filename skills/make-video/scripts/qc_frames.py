#!/usr/bin/env python3
"""Sample a rendered video for a QC panel: frames with burned-in timecode, tiled into 3x3 sheets.

Usage: qc_frames.py <video.mp4> <out dir> [--fps 2] [--width 640]

Writes <out>/frames/fNNNNN.png (frame N is at (N-1)/fps s) and <out>/sheets/sNNN.png, 9 frames each,
left-to-right, top-to-bottom. Default 2 fps: about half of the defects in QC pass 1 existed only
mid-transition, and 1 fps beat-boundary sampling missed them.
"""
import argparse, pathlib, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("out")
ap.add_argument("--fps", type=float, default=2); ap.add_argument("--width", type=int, default=640)
a = ap.parse_args()

out = pathlib.Path(a.out); frames = out / "frames"; sheets = out / "sheets"
for d in (frames, sheets):
    d.mkdir(parents=True, exist_ok=True)
    if any(d.iterdir()):
        sys.exit(f"{d} is not empty")

tc = r"%{pts\:hms}"
run = lambda *c: subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *c], check=True)
run("-i", a.video, "-vf",
    f"fps={a.fps},scale={a.width}:-2,drawtext=text='{tc}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black",
    str(frames / "f%05d.png"))
run("-framerate", "1", "-i", str(frames / "f%05d.png"), "-vf",
    "tile=3x3:padding=6:color=0x333333", str(sheets / "s%03d.png"))
print(f"{len(list(frames.iterdir()))} frames, {len(list(sheets.iterdir()))} sheets in {out}")
