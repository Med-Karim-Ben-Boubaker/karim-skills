---
name: make-video
description: "Makes a narrated explainer video (MP4) of a concept, book, paper, codebase or change: motion graphics on a dark whiteboard, one natural teacher voice, a Haiku QC pass. Use when asked for a video or explainer, or to teach or explain something as a video."
---

# make-video (draft, evolving through the user's feedback loop)

The viewer is the user, learning for themselves. **Done** means: after watching, they can re-explain the
idea in their own words and rebuild its diagram.

**The look is motion graphics, never slides that move.** Objects act out what the voice says
(congruence), each state turns into the next (transformation, match on action), and the camera moves only
to reach the next subject. One design system: semantic colour as ink on a neutral black ground,
hand-lettered claims, outline icons, curved arrows with flowing dots.

| Read | Before | Holds |
|---|---|---|
| [references/motion-craft.md](references/motion-craft.md) | the motion plan | the five theories (perception, cognition, motion, visual, editing) with their professional terms, and the critique rubric R1–R10 |
| [references/design-system.md](references/design-system.md) | the style frame | colour roles, type, icons, arrows, motion tokens |
| [references/playbook.md](references/playbook.md) §2, §2b, §3 | the script | length, pace, voice, script shape; the feedback log at its end overrides everything |

Use the professional terms from motion-craft.md in plans, reviews and reports.

## Fixed setup

- Voice: `qwen/qwen-audio-3.1-tts-flash`, voice `Ava_v3.1`, from `~/.config/explainer-video/voice.env`;
  key in `~/.config/explainer-video/secrets.env`. One voice for every video; each beat's tone follows
  its content, like a real teacher or co-worker talking.
- Compositor: HyperFrames (HTML + GSAP → MP4), CLI `npx --yes hyperframes@0.10.46`, run with
  `HYPERFRAMES_SKIP_SKILLS=1`. Its registry (`npx hyperframes catalog`) has ~450 blocks; check it
  before hand-building a common visual, and restyle what you take to the design system.
- Scripts: `voice.py` (TTS + timing), `check_voice.py` (Whisper per clip), `build.py` (fills timings
  into the scene), `measure_palette.py` (colour gates on frames).
- Assets: `template.html` (design-system starter scene, a working style frame), `motion.js` (the motion
  toolkit), `fonts/Excalifont-Regular.woff2` (OFL). Copy all three into each part's project.

| `motion.js` call | Term | Does |
|---|---|---|
| `M.cam(t, sel\|'home'\|{x,y,w,h}, {fit,dur})` | push-in / pan / pull back | camera glides `#world` to a target |
| `M.draw(sel, t, dur)` | draw-on | SVG strokes draw themselves: default entrance for lines and icons |
| `M.pop / M.blurIn / M.out` | entrance with overshoot / soft entrance / exit | arrive (decelerate) / leave (accelerate, shorter) |
| `M.words(sel, t)` · `M.type(sel, t, cps)` | stagger · type-on | per-word reveal · typed text |
| `M.fly(sel, t, target, {arc})` | arc move, parenting | an object travels to its new home |
| `M.become(a, b, t)` | transformation (container transform) | a turns into b |
| `M.count · M.grow` | value change | numbers count, bars grow |
| `M.flow(path, t, {n, dur, repeat})` | flow | dots travel along an arrow at constant speed |
| `M.ring(sel, t)` | emphasis mark | a coral ring draws on around the focal object |
| `M.shimmer · M.glow · M.ambient` | decorative motion | **off by default** (coherence principle); only when the user asks |

## Steps

1. **Source.** Work from the primary material. For a book: extract chapters (`pdftotext -layout`), have
   Haiku workers write per-chapter notes (concepts, the source's own stories and examples, every number
   with its line), render figures (`pdftoppm`) and look at them.
2. **Pick and order.** The concepts that matter to the user (their sessions say which), in the source's
   own structure (e.g. its main loop), which becomes the **establishing shot**. A book video replaces
   reading it: carry its examples and stories. Never name the book, its authors, chapters or pages.
   Parts ≤ 6 min; beats ≤ ~45 s (segmenting).
3. **Script** `script.json`: `parts[] → beats[] → lines[]`, ids of letters and digits (`p1`, `b3`,
   `s12`). Each beat has a `tone` and optional `speed`; top-level `tempo` (default 1.1). Write speech:
   contractions, "you", short sentences, a question before its answer, numbers spelled as said. Name
   each component before it acts (pre-training). Show each method done on concrete cases (worked
   example), then name it.
4. **Voice** `voice.py script.json p1 <video>/p1`, then `check_voice.py script.json p1 <video>/p1`. A
   changed word means re-voice that line; spelling noise is fine. Target ≥ 150 wpm of speech.
5. **Boards** in `plan.md`, before any HTML. Fix the colour roles for this video (design-system.md).
   Per beat: the hero, the claim title, and for each line the action (verb + object, a motion-craft
   term), what transforms into what, the camera move. Mark the 2–3 peaks (expressive motion); the rest
   is productive motion. A line whose action is "text appears" is not done.
6. **Style frame.** Copy `assets/template.html` to `src/p1.html`; build the key moment of the part
   first as a still. Snapshot it, run `measure_palette.py` on it, and compare it with the design system
   before animating the rest.
7. **Animate** in `src/p1.html` (outside the project folder, or `check` sees two roots): `#cam > #bg +
   #world`. Time actions to words (temporal contiguity): `{{s12}}`, `{{s12@0.4}}` (40 % into the line),
   `{{s12.end}}`, `{{b5-0.3}}`, `{{DUR}}`. One `<audio data-start="0" data-duration="{{DUR}}"
   src="narration.mp3">`. Use the motion tokens from design-system.md. Texture text gets
   `data-layout-ignore`; reading text (labels, notes, titles) never does, or `check` misses its collisions.
8. **Check** with `build.py src/p1.html p1/timing.json p1/index.html`; in `p1/`:
   `npx hyperframes check` with 0 errors and no `dead_stretch`. Then
   `npx hyperframes snapshot --at <each beat start ±0.5 s and each peak> --no-end -o ../snaps`,
   `measure_palette.py` on those frames (exit 0), and score the contact sheet with rubric R1–R10. Fix
   every Fail before rendering.
9. **Render** with `npx hyperframes render --fps 30 --workers 8 -o ../partN.mp4` as a tracked
   background task, logged to a file the user can `tail -f` (about 1 s of render per 3 s of video).
   Then `npx hyperframes measure events ../partN.mp4` and look at the frames around every hold
   > 8 s. Its hold detector misses thin-line motion (draw-ons, typing, flow dots) on the dark
   whiteboard look, so a long "hold" there is a lead to check, not a failure by itself.
   Then run the **QC pass** in `references/qc.md`: `scripts/qc_frames.py` samples 2 fps sheets, a
   parallel panel of Haiku reviewers (layout, typography, colour/staging, motion) reports defects in
   broadcast QC terms, planted defects measure their recall. One pass only: verify the majors, fix,
   re-render once, check the fixed moments yourself. Report it to the user in those terms.
10. **Hand over** part 1 first and ask for feedback before the rest. Fold each piece of feedback into
    the feedback log in `references/playbook.md` and, when general, into this file, motion-craft.md or
    design-system.md.

## Project layout

```
<video>/
  script.json          all parts
  plan.md              boards: colour roles, per-beat actions, peaks
  src/p1.html          scene per part, started from assets/template.html
  p1/                  HyperFrames project: index.html (built), motion.js, Excalifont-Regular.woff2,
                       narration.mp3, timing.json, audio/
  part1.mp4            rendered part
```
Project files per part: `hyperframes.json`, `package.json`, `meta.json` (copy from an earlier part).

## Why not Claude Motion

Its MP4 export needs a person to press Export, and it can't carry the voice. Its craft is ported into
motion-craft.md and motion.js instead.
