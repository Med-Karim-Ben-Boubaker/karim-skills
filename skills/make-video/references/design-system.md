# Design system: dark whiteboard

One look for every video. It was derived from the user's 7 reference frames (black ground, outline
icons, hand-lettered titles, curved arrows), with colours sampled from them on 2026-12-17. The theory
behind each token is in [motion-craft.md](motion-craft.md) §4. Status: v1, refine when the user sends
reference videos.

## Colour: semantic ink on a neutral ground

| Token | Hex | Role (one meaning for the whole video) |
|---|---|---|
| `--ground` | `#0B0B0C` | the frame. Flat, neutral, no gradient, no vignette, no glow |
| `--surface` | `#151517` | panels: code windows, tables, cards (fill only; the outline carries the colour) |
| `--grid` | `#FFFFFF0A` | optional faint grid / frame corners |
| `--ink` | `#EDEDED` | neutral text and lines: everything that has no role |
| `--muted` | `#7A7A80` | context, dimmed (non-focal) things, secondary labels |
| `--cyan` | `#53BDCF` | **the system**: the thing being explained (servers, the model, the pipeline) |
| `--amber` | `#F0BB54` | **people and data**: users, requests, inputs, notes, records |
| `--coral` | `#FE6F73` | **problem**: failure, error, bottleneck, the bad case |
| `--violet` | `#A98BFA` | **infrastructure / tooling**: the thing around the system (load balancer, judge, CDN); estimated, few samples |

Rules:
- Pick roles per video in the motion plan and keep them. A fifth role is a design smell; reuse ink.
- Accents are **ink**: strokes, lettering, small dots, glyphs. Fills are `--surface`, or an accent at
  ≤ 12 % alpha behind an outlined object.
- Colour is never the only signal: pair it with a shape, label or position.
- Gates (`scripts/measure_palette.py` on the snapshot frames): ground chroma ≤ 0.02, accent pixels
  ≤ 6 %, mean saturation ≤ 0.35. Reference frames: 0.000–0.008, 1.3–4.0 %, 0.06–0.26; clip 02 (rejected): 0.11, up to 13.5 %, 0.62–0.66.

## Type

| Role | Face | Size at 1080p |
|---|---|---|
| Title (a claim: "Failure #2 — the database overloads") | Excalifont (`assets/fonts/Excalifont-Regular.woff2`, OFL) | 64–80 px, in the role colour of its tone |
| Labels on objects | Excalifont | 28–40 px |
| Numbers that matter | Inter, weight 700, tabular | 56–120 px |
| Code, queries, records | a monospace (JetBrains Mono / system mono) | 28–32 px, inside a `--surface` window |

- Title top-centre inside the 90 % title-safe area; one title at a time; it states the claim of the beat.
- Excalifont covers Latin only (U+20–7E, Latin-1). Declare it with `@font-face`.
- ≤ 12 words of non-label text in any frame.

## Lines, icons, arrows

- Stroke 3 px at 1080p (the Lucide 2 px on a 24 px grid, scaled for viewing distance), round caps and
  joins, everywhere. Icons are outline only, drawn as inline SVG: phone, server stack, database
  cylinder, document, person, gear, queue, globe.
- Arrows are curved (quadratic Bézier) with a small open head; flow is shown by a 10 px dot
  travelling along the path (`MotionPathPlugin`), at constant speed (linear is right for flow).
- Draw-on (`M.draw`) is the default entrance for lines and icons; a hand-drawn feel, not a fade.
- Emphasis: a coral ring around the focal object, or a strike-through, or a shake. Never a glow.

## Motion spec (tokens)

Video is watched, not operated, so it sits at the slow end of the UI motion specs (Material 3 long /
extra-long, Carbon slow), per the apprehension principle.

| Token | Duration | GSAP ease | Use |
|---|---|---|---|
| `quick` | 0.25 s | `power2.out` | small value changes, highlights |
| `enter` | 0.5 s | `expo.out` (≈ M3 emphasized decelerate) | an object arrives |
| `exit` | 0.25 s | `power3.in` (≈ M3 accelerate) | an object leaves: half the entrance |
| `move` | 0.7–1.2 s, scaled to distance | `power2.inOut` (≈ M3 standard) | an object travels, transforms |
| `camera` | 1.0–1.6 s | `power2.inOut` | push-in, pan, pull back |
| `peak` | 1.2–2.0 s | `expo.inOut` / `back.out(1.4)` | the 2–3 expressive moments |
| `stagger` | 0.06–0.12 s | — | items of one group, in reading order |
| `flow` | constant | `none` | dots travelling along arrows |

## What changes in `motion.js`

`M.ambient` (drifting motes, glow blobs) is off by default: it is decorative motion (coherence).
Use it only when the user asks for atmosphere. `M.glow` is replaced by a coral ring for emphasis.
