# QC pass: a Haiku panel reviews the rendered video

A broadcast-style technical/visual QC pass on the rendered MP4, before hand-over. Reviewers are Haiku
subagents (the user asked for Haiku, not Opus, here), one per dimension and half of the video, run in
parallel. You consolidate, verify and fix. **One pass only** (the user's time limit): after the
fixes, re-render and snapshot just the fixed windows at 0.3 s steps yourself; no second panel.

## Steps

1. **Sample.** `qc_frames.py <video>.mp4 <video>/qcN` → frames at 2 fps with burned-in timecode, tiled
   into 3×3 sheets. 2 fps, not beat boundaries: in pass 1 on video 03, 8 of 18 real defects (44 %)
   existed only mid-transition, and the beat-boundary snapshots caught none of them.
2. **Seed (calibration).** Replace 4–5 random frames with copies that carry a planted defect, one per
   dimension: a label collision, a title clipped at the frame edge, an off-palette fill, a 35 % ghost
   of an earlier element, 6 px text. Re-tile those sheets. Keep the answer key in the scratchpad, never
   in the QC folder. Seeds measure recall; a reviewer that misses its seed gets rerun on Opus once.
3. **Panel.** 8 Haiku agents in one message: dimensions layout, typography, colour/staging, motion ×
   first and second half of the sheets. Each gets the shared brief below (with its sheet paths and
   output file `findings-<dim>-<half>.md`) plus its dimension's checklist.
4. **Consolidate** into `qcN/qc-report.md`: dedupe, map each line to a class below, and look at every
   major/critical frame yourself (crop it). Score: seeds found / planted (recall); real / sampled
   majors (precision). Expected false alarms: the slow camera push read as "jitter", a deliberate
   fast exit read as "popping", dimmed context read as "ghosting".
5. **Fix the class, then the instance.** A defect that comes from `motion.js` or the design tokens
   gets fixed there (and noted in design-system.md); the rest in `src/pN.html`. Rebuild, `check`,
   snapshot the fixed window at 0.3 s steps, re-render once. Majors fixed and checked = done.

Never put `data-layout-ignore` on reading text (labels, notes, titles): in video 03 it hid the notes
collision at 2:03 from `check`. Only background texture gets it.

## Shared brief (paste, fill the brackets)

```
You are a post-production QC reviewer doing a technical/visual QC pass on a narrated motion-graphics
explainer (1920×1080). You review sampled frames only; there is no audio.

Material: contact sheets [paths]. Each sheet holds 9 frames, 3×3, left-to-right, top-to-bottom,
[2] frames per second of video. Each frame has its timecode burned in at its top-left (white on a
black box): ignore that box. The grey lines between frames are the sheet grid, not the video.

Intended design (not defects):
- Flat near-black ground; thin outline shapes; hand-lettered labels; four accent colours with fixed
  roles (cyan system, amber people/data, coral failure, violet evaluation tools); white/grey neutral.
- Non-focal elements are deliberately dimmed (about 25–35 % opacity). A dimmed element is a defect
  only if it overlaps or obscures something, or lingers where it no longer belongs.
- The camera pans and zooms across a large canvas; partially visible objects at the frame edge during
  a pan are normal. Mid-transition frames are normal, but elements that cross, stack or cover text in
  them are defects: judge what the viewer actually sees.

Report ONLY defects in your dimension [dimension + checklist]. For each, one line:
`HH:MM:SS | <category term> | <critical/major/minor> | <what is wrong, which elements, where> | <fix>`
critical = content unreadable or wrong; major = a clearly visible flaw a viewer notices; minor = polish.
A defect over several frames: first timecode plus "(to HH:MM:SS)". Concrete, no generic advice.
Write the lines to [output file], then reply with the count per severity.
```

## Dimensions and their vocabulary

| Dimension | Category terms (use these words in the report) |
|---|---|
| Layout | collision / overlap, occlusion, overflow / clipping, title-safe violation, misalignment, crowding, unbalanced composition, spatial contiguity (label far from what it names) |
| Typography | legibility floor (text under ~24 px at 1080p), bad line break / widow, text overflow, inconsistent type size, label collision |
| Colour / staging | off-palette colour, colour-role break, low contrast, competing focal points, dead frame, lingering element |
| Motion | popping (appears or vanishes with no transition), ghosting (semi-transparent leftover), orphaned element, z-order error, flight-path collision, continuity error across a cut, jitter, camera framing |

Severity, as broadcast QC uses it: critical blocks delivery (unreadable, wrong content); major is a
flaw a normal viewer notices; minor is polish a professional notices.

## Classes found in video 03 and where they were fixed

| Class | Cause | Fixed in |
|---|---|---|
| Ghosting / off-palette glow | blur in `M.become` left soft copies | motion.js: no blur in become |
| Overflow / camera framing | `M.cam` fit up to 0.95 plus the slow push | motion.js: fit capped at 0.9; drift 1.5 % ending at scale 1 |
| Flight-path collision | notes flew into regions all at once, landing on each other | scene: free landing slots, staggered 0.12 s, regions drawn after the notes land |
| Lingering element | rings held forever | motion.js: `ring` fades after `hold` |
| Clipping / orphaned element | a pile placed outside the pushed-in frame | scene: placement inside the region |
| Superimposition (title through title) | `M.become` crossfaded both at once | motion.js: old gone by 35 %, new from 30 % |
| Ring crossing a card | ellipse inside a tall card's box | motion.js: rounded-box highlight on tall bordered cards |
| Camera framing | push-in framed a part of the card, cutting its border | scene: frame the whole object; zoom only into what has no border |
| Orphaned label | a group's parts exit at different times | scene: a bar, its label and its caption exit together |

## How far to trust the panel (passes 1–2)

Recall on seeds 11/11. Precision 10/12 and 13/19; at the stated severity only 4/19 in pass 2. Haiku
rates legibility as major and reads deliberate motion (a slow push, a stack, a moving threshold) as a
defect. Verify every major on full-resolution frames: `ffmpeg -ss <t> -i video.mp4 -frames:v 1` at
the timecode and ±0.3 s.
