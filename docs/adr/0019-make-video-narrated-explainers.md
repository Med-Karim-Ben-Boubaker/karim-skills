---
status: accepted
---

# Explainer videos are made by their own skill, as rendered motion graphics checked by a Haiku QC pass

Reading a book, a codebase or a diff to learn it takes hours; a short narrated video that explains the
idea takes minutes. Built over one session on 2026-12-17: three videos about an evals book, with the
user's feedback after each one. Part 1 read as a PowerPoint deck (too much text, too slow). Clip 2
fixed the motion ("much better"), but it used too many colours. Video 3 covered the whole book in
515 s with one design system, and the user called it "great". The user reported one overlap at 2:03.
A planted-defect test showed that a panel of Haiku reviewers finds such overlaps: 11 of 11 planted
defects in two passes. About 44 % of the real defects existed only mid-transition.

**Decision.** A new skill, `make-video`, makes a narrated explainer MP4 from a concept, book, paper,
codebase or change. The parts:

- **Script and voice.** A script of parts → beats → lines. Every video uses one OpenRouter TTS voice;
  its tone follows the content.
- **Motion and render.** HyperFrames renders the video; a GSAP toolkit, `motion.js`, holds the
  motion-design terms.
- **Design system.** A dark-whiteboard look: four accent colours with fixed roles, and palette gates.
- **Craft rubric.** A rubric grounded in perception, cognitive-load, motion, visual and editing
  theory.
- **QC.** One QC pass: Haiku reviewers per dimension on 2 fps contact sheets, calibrated by planted
  defects. Every major finding is checked on full-resolution frames, and defects are fixed at the
  class level in `motion.js`.

The skill keeps a feedback log, so each video's feedback changes the skill, not only that video.
Four other descriptions were shortened to keep the description budget at 1,800 words.

**Considered options.**

- *Claude Motion.* Not adopted: its MP4 export needs a person to press Export, and it can't carry the
  voice.
- *Manim or Remotion.* Not adopted: HyperFrames renders HTML/GSAP headless with a lint, layout and
  motion check built in.
- *Opus as the QC reviewer.* Not adopted at the user's request: Haiku found every planted defect.
  Its severity ratings are unreliable (4 of 19 majors were right at the stated severity), so every
  major is verified on full-resolution frames.
- *QC loops until a pass is clean.* Not adopted: too slow for the user. One pass, one re-render, then
  a self-check of the fixed moments.

**Revisit when:** the user reports a visual defect that the QC pass missed, or Haiku misses a planted
defect; or a video needs a mode not built yet (walking through a diff, browser proofs); or the voice
model changes.
