#!/usr/bin/env python3
"""Measure how a frame uses colour, against the design system's gates.

Usage: uv run --with numpy --with pillow python measure_palette.py FRAME.png [...]

Per frame prints:
  ground_rgb     mean colour of the darkest half of pixels (the ground)
  ground_chroma  mean max-min channel spread of the ground (0 = neutral grey)
  accent_px      share of pixels that are saturated (>0.35) and bright (>0.45): accent "ink"
  hue_families   12-bin hue histogram bins holding >4 % of accent pixels
  mean_sat       mean HSV saturation over the whole frame
Gates (design-system.md): ground_chroma <= 0.02, accent_px <= 0.06, mean_sat <= 0.35.
Exit 1 when any frame fails a gate.
"""
import colorsys
import sys

import numpy as np
from PIL import Image

GATES = {"ground_chroma": 0.02, "accent_px": 0.06, "mean_sat": 0.35}


def measure(path):
    im = np.asarray(Image.open(path).convert("RGB").resize((480, 270)), dtype=float) / 255
    flat = im.reshape(-1, 3)
    mx, mn = flat.max(1), flat.min(1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    ground = flat[np.argsort(mx)[: len(flat) // 2]]
    acc = flat[(sat > 0.35) & (mx > 0.45)]
    sample = acc[:: max(1, len(acc) // 4000)]
    hues = np.array([colorsys.rgb_to_hsv(*c)[0] * 360 for c in sample])
    hist, _ = np.histogram(hues, bins=12, range=(0, 360))
    return {
        "ground_rgb": tuple(int(x * 255) for x in ground.mean(0)),
        "ground_chroma": float((ground.max(1) - ground.min(1)).mean()),
        "accent_px": len(acc) / len(flat),
        "hue_families": int((hist > 0.04 * max(1, hist.sum())).sum()),
        "mean_sat": float(sat.mean()),
    }


failed = False
for p in sys.argv[1:]:
    m = measure(p)
    bad = [k for k, lim in GATES.items() if m[k] > lim]
    failed |= bool(bad)
    print(f"{p.split('/')[-1]:32s} ground={m['ground_rgb']} chroma={m['ground_chroma']:.3f} "
          f"accent_px={m['accent_px']:.3f} hues={m['hue_families']} sat={m['mean_sat']:.3f}"
          + (f"  FAIL {','.join(bad)}" if bad else "  ok"))
sys.exit(1 if failed else 0)
