# Motion craft: the theory behind the rules

Every rule below names the professional term and the theory it comes from. Speak in these terms in
plans, reviews and feedback. Full citations and effect sizes:
[research/11-animation-craft.md](research/11-animation-craft.md),
[research/12-learning-science.md](research/12-learning-science.md),
[research/13-visual-design-film.md](research/13-visual-design-film.md); key sources at the end.

The failure this file prevents: **slides that move** (a held layout with captions swapped in).

## The five theories

```
 Perception  ──  where the eye goes            (pre-attentive attributes, Gestalt, focal point)
 Cognition   ──  what the mind can hold        (multimedia learning, cognitive load, congruence)
 Motion      ──  how things move               (Disney's principles, UX-in-motion, motion specs)
 Visual      ──  how things look               (semantic colour, hierarchy, data-ink, icon system)
 Editing     ──  how moments connect           (continuity, match on action, eye-trace, establishing shot)
```

### 1. Perception: where the eye goes

| Term | Meaning | Rule |
|---|---|---|
| **Pre-attentive attributes** (Treisman; Healey) | motion, colour, size, orientation are seen before attention | Spend them on the one thing that matters now. |
| **Motion onset** (Abrams & Christ 2003) | a thing that *starts* moving grabs attention; steady motion does not | Every onset is a cue: start a move only where you want the eye. |
| **Focal element** (Material motion) | one element anchors each moment | One focal element at a time; dim the rest (opacity .35). |
| **Common fate** (Wertheimer) | things that move together read as one group | Move a group as one unit (**parenting**); move it apart to split a concept. |
| **Common region, proximity, similarity** (Palmer; Wertheimer) | a boundary or nearness groups things | Group by region and position, not by connecting lines. |
| **Figure / ground** | the figure owns a clear edge | Strong outline on a flat ground; nothing competes with the figure. |

### 2. Cognition: what the mind can hold

| Term | Meaning | Rule |
|---|---|---|
| **Congruence principle** (Tversky, Morrison & Bétrancourt 2002) | the structure of the animation matches the structure of the idea | Animate only what changes in the idea. Representational animation helps (d = 0.40); decorational doesn't (d = 0.05, Höffler & Leutner 2007). |
| **Apprehension principle** (same) | motion must be slow and simple enough to perceive | One move at a time, schematic shapes, no simultaneous unrelated moves. |
| **Coherence / seductive details** (Mayer; Rey 2012) | extraneous material lowers learning | No decorative particles, glows, gradients or icons the narration doesn't need. Decorative animation: d = −0.73 on recall (Pink & Newton 2020). |
| **Signaling / cueing** (Mayer; de Koning 2009; Boucheix 2013) | cues direct attention to what's relevant | Cue the relevant part *and the relation* (a dot travelling along the arrow), not only the part. |
| **Temporal contiguity** (Mayer, d ≈ 1.2) | words and the matching picture together | The action lands on the spoken word (`{{s12@0.4}}`). |
| **Spatial contiguity** (Mayer, d ≈ 0.8–1.1) | label next to what it names | Labels on or touching their object; no legend. |
| **Redundancy** (Mayer, d ≈ 0.87) | printed text that repeats the narration hurts | On screen: keywords, numbers, short labels. Sentences stay spoken. |
| **Segmenting; transient information effect** (Mayer; Rey 2019; Leahy & Sweller 2011) | narration vanishes, so chunks must be short | One idea per beat; beats ≤ ~45 s; return to the establishing shot between them. |
| **Pre-training** (Mayer, d = 0.46) | name the parts before the process | Introduce each component (with its colour) before it acts. |
| **Personalization, voice** (Mayer, d ≈ 0.75) | conversational words, a human voice | "You", contractions; one consistent natural voice. |
| **Worked example** (Sweller; Renkl; Atkinson 2000) | show the method done on cases, then name it | Show the method on a concrete case, ideally 2–3 varied cases, then name it. |

### 3. Motion: how things move

| Term | Source | Rule |
|---|---|---|
| **Slow in and slow out (easing)** | Disney | No linear moves except constant flow (dots on a wire). |
| **Entrance = decelerate, exit = accelerate** | Material 3, Carbon | Arrivals ease out; exits ease in and are shorter (the exit "is permanent"). |
| **Anticipation** | Disney | A small counter-move or pause before a big move (a dip before a split). |
| **Follow-through / overlapping action** | Disney | Parts settle at different times; overshoot then settle (`back.out`). |
| **Arcs** | Disney | Things that travel follow an arc, not a straight line. |
| **Staging** | Disney | Present one idea so it can't be mistaken: clear silhouette, clear focal element. |
| **Timing, exaggeration** | Disney | Big ideas get bigger, slower moves; small ones get quick ones. |
| **Offset and delay (stagger)** | Willenskomer | Related items arrive in sequence, not together. |
| **Transformation (container transform)** | Willenskomer; Material 3 | One object turns into the next state; it never cuts away. |
| **Value change** | Willenskomer | Numbers count to their value; bars grow to it. |
| **Masking, parallax, dolly and zoom** | Willenskomer | Reveal by masks; depth by parallax; reach the next subject by camera. |
| **Duration scaled to distance** | Carbon | Bigger moves take longer. |
| **Productive vs expressive motion** | Carbon | Productive (quick, quiet) for routine moves; expressive (larger, slower) for the 2–3 peaks. |

### 4. Visual: how things look

See [design-system.md](design-system.md) for the tokens.

| Term | Source | Rule |
|---|---|---|
| **Semantic colour** (colour roles) | Ware 2013 | Each accent means one role for the whole video. ≤ 4 accents (Ware: never more than ~10 codes). |
| **Colour as ink, not paint** | measured on the reference frames (see below) | Accents draw strokes and text on a neutral ground; they don't fill large areas. |
| **Data-ink ratio; chartjunk** | Tufte | Erase ink that carries no information: gradients, glows, shadows, decorative frames. |
| **Small multiples** | Tufte | Repeated things share one design; only values change. |
| **Visual hierarchy** | — | Title > subject > labels > context, by size, then contrast, then colour. |
| **Icon system** | Lucide, Material Symbols | One stroke weight, round caps and joins, outline only. |
| **Title-safe area** | SMPTE ST 2046-1 | Titles inside 90 % of the frame; key parts inside 93 %. |
| **Contrast** | WCAG 1.4.3, 1.4.11 | Text ≥ 4.5:1; strokes and large text ≥ 3:1. |

### 5. Editing: how moments connect

| Term | Source | Rule |
|---|---|---|
| **Continuity** | film editing | The viewer never loses where they are: same objects, same places, same directions. |
| **Match on action; graphic match** | film editing | A transition continues a motion or matches a shape (a dot becomes a card). |
| **Eye-trace** | Murch, *In the Blink of an Eye* | The next focal point appears where the eye already is, or the eye is led there by motion. |
| **Screen direction** (180° rule) | film editing | Flow always runs the same way (left → right for data). |
| **Establishing shot** | film editing | The whole system shown first; return to it at each beat with the active part lit. |
| **J-cut** | film editing | The voice may start the next idea a beat before the picture changes. |
| **Push-in, pan, rack focus, multiplane** | camera grammar; Disney | Camera moves only to reach the next subject; it rests while the subject acts. |
| **Hook** | motion-graphics practice | The first 1–3 s pose the question with a picture, not a title. |

## Production vocabulary

| Term | Here |
|---|---|
| **Script** | `script.json` |
| **Boards** (storyboard) | the motion plan in `plan.md`: per line, the picture and the action |
| **Style frame** | one fully designed still of the key moment, checked against the design system before animating |
| **Animatic** | the boards timed to the narration: the first `build.py` output with static positions |
| **Beat** | one idea with its narration; `beats[]` in the script |
| **Hold** | a stretch where nothing moves; measured by `hyperframes measure events` |
| **Motion spec** | the duration and easing tokens in design-system.md |

## Measured: references vs our clips

`hyperframes measure events` and `scripts/measure_palette.py`, 2026-12-17:

| | user's 7 reference frames | clip 01 (slides) | clip 02 (motion test) |
|---|---|---|---|
| Ground | neutral (9, 9, 9), chroma 0.000–0.008 | neutral light grey | navy (14, 23, 43), chroma 0.11 |
| Accent pixels | 1.3–4.0 % | 0.3–1.6 % | 1.3–13.5 % |
| Mean saturation | 0.06–0.09 (one 0.26) | 0.02–0.03 | 0.62–0.66 |
| Hue families | 1–6 | 1–3 | 2–6 |
| Median hold | — | 37.8 s (longest 119 s) | 2.7 s (longest 14 s) |

**Finding:** the "too many colours" verdict isn't about the hue count, which is similar (refs use 1–6).
It's about colour area and a tinted ground: the references put colour only in thin strokes and
lettering on a neutral black ground. Clip 02 painted the ground navy and filled whole notes amber,
which gives 7–10× the mean saturation. Clip 01 used colour as ink too, and its colour drew no complaint.
Hence the gates in design-system.md.

## Critique rubric

Score each item pass/fail per beat, with the term. Use it on the contact sheet before rendering and
when reviewing feedback.

| # | Item | Theory | Fail looks like | Measure |
|---|---|---|---|---|
| R1 | Every move depicts something the narration says | congruence | ambient or decorative motion | eyes |
| R2 | Nothing extraneous on screen | coherence, data-ink | glows, gradients, particles, decorative icons | eyes |
| R3 | No narration printed on screen | redundancy | sentences, bullet lists | ≤ 12 words of non-label text per frame |
| R4 | Labels sit on their object | spatial contiguity | legends, labels far from parts | eyes |
| R5 | One focal element at a time | signaling, staging | two unrelated things moving at once | eyes |
| R6 | States change by transformation | continuity, match on action | held layout with swapped captions, fade-through | holds ≤ 8 s, median ≤ 4 s |
| R7 | Colour is semantic ink on a neutral ground | semantic colour | tinted ground, coloured fills | `measure_palette.py` gates |
| R8 | One type and icon system | visual hierarchy, icon system | mixed fonts or stroke weights, a title that names a topic instead of a claim | eyes |
| R9 | Arrivals decelerate, exits accelerate, bigger moves take longer | easing, duration scaled to distance | linear or uniform moves | `hyperframes measure curve` |
| R10 | Each beat returns to the establishing shot | segmenting, establishing shot | no overview, or an agenda list | eyes |

Validation (2026-12-17): a blind reviewer given only this rubric, the measurements and contact
sheets of clips 01 and 02 named all 5 of the user's verdicts (01: slideshow, too much text; 02: flow
good, too much colour, weak design). Caveats: the rubric was written after those verdicts, so this
shows it encodes them, not that it generalises; R1 and R9 need the transcript and
`hyperframes measure curve` to be scored; R7 flagged 01's warm-white ground, which drew no complaint.

## Key sources

Thomas & Johnston, *The Illusion of Life* (1981); Willenskomer, "UX in Motion Manifesto" (2017);
Material Design 3 motion (m3.material.io); IBM Carbon motion (carbondesignsystem.com); Mayer,
*Multimedia Learning* (3rd ed., 2020) and Mayer & Fiorella (2014); Tversky, Morrison & Bétrancourt,
"Animation: can it facilitate?" (2002); Höffler & Leutner (2007); Pink & Newton (2020); Rey (2012);
de Koning et al. (2009); Boucheix et al. (2013); Abrams & Christ (2003); Sweller et al. (1998);
Leahy & Sweller (2011); Tufte, *The Visual Display of Quantitative Information* (2001); Ware,
*Information Visualization* (2013); Murch, *In the Blink of an Eye* (1995); SMPTE ST 2046-1; WCAG 2.1.
