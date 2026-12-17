# Animation craft: theory and vocabulary for explainer motion

Research date: 2026-12-17. **secondary** = not the original text. **not reached** = source could not be fetched.

## 1. Disney's 12 principles (Thomas & Johnston, *The Illusion of Life*, 1981)

Primary text: archive.org OCR of the 1981 book, "The Principles of Animation": https://archive.org/stream/TheIllusionOfLifeDisneyAnimation/The%20Illusion%20of%20Life%20Disney%20Animation_djvu.txt (OCR garbled in places). Page numbers come from a secondary citation (Pressbooks, https://ecampusontario.pressbooks.pub/multimediacomm/chapter/principles-animation/).

| # | Term | Definition | Source |
|---|---|---|---|
| 1 | Squash and stretch | Gives "a marked rigidity" fix: a form "flattened out by great pressure or bunched up"; the stretched position "always shows the same form in a very extended condition." Volume stays constant (p. 49). | Book text; pp. 47-49 via secondary |
| 2 | Anticipation | "preceding each major action with a specific move that anticipates for the audience what is about to happen." | Book text; pp. 51-52 via secondary |
| 3 | Staging | "the presentation of any idea so that it is completely and unmistakably clear" (p. 53). | Book text; p. 53 via secondary |
| 4 | Straight ahead action and pose to pose | The two contrasting approaches to creating movement. | Lasseter 1987, https://courses.cs.washington.edu/courses/cse458/25au/resources/lasseter.pdf (secondary) |
| 5 | Follow through and overlapping action | The termination of an action and its relationship to the next. | Lasseter 1987 (secondary) |
| 6 | Slow in and slow out | The spacing of the inbetween frames to achieve subtlety of timing and movement. | Lasseter 1987 (secondary) |
| 7 | Arcs | The visual path of action for natural movement. | Lasseter 1987 (secondary) |
| 8 | Secondary action | The action of an object resulting from another action. | Lasseter 1987 (secondary) |
| 9 | Timing | Spacing actions to define the weight and size of objects and the personality of characters. | Lasseter 1987 (secondary) |
| 10 | Exaggeration | Accentuating the essence of an idea via the design and the action. | Lasseter 1987 (secondary) |
| 11 | Solid drawing | "Solid Drawing (same or different as Weight)". | https://www.frankanollie.com/PhysicalAnimation.html (secondary) |
| 12 | Appeal | Creating a design or an action that the audience enjoys watching. | Lasseter 1987 (secondary) |

All 12 names confirmed. Book order (per archive.org list) puts Arcs at 7; Lasseter's paper puts it at 8 and omits Solid Drawing.

## 2. Issara Willenskomer, "UX in Motion" 12 principles

Primary: "Creating Usability with Motion: The UX in Motion Manifesto", Medium, 31 Mar 2017, https://medium.com/ux-in-motion/creating-usability-with-motion-the-ux-in-motion-manifesto-a87a4584ddc (same text: https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto).

Grouping: "Easing and Offset & Delay relate to timing. Parenting relates to object relationship. Transformation, Value Change, Masking, Overlay, and Cloning all relate to object continuity. Parallax relates to temporal hierarchy. Obscuration, Dimensionality, and Dolly & Zoom both relate to spatial continuity."

| # | Principle | Definition (author's words, abridged) |
|---|---|---|
| 1 | Easing | "Object behavior aligns with user expectations when temporal events occur." Disney's "Slow In and Slow Out." |
| 2 | Offset & Delay | "Defines object relationships and hierarchies when introducing new elements and scenes." |
| 3 | Parenting | Linking one object's properties to another's, e.g. a child's scale and position to a parent's position. |
| 4 | Transformation | "Creates a continuous state of narrative flow when object utility changes." |
| 5 | Value change | "Creates a dynamic and continuous narrative relationship when value subject changes." |
| 6 | Masking | "Creates continuity... when utility is determined by which part of the object or group is revealed or concealed." |
| 7 | Overlay | "Creates narrative and object spatial relationship in visual flatland when layered objects are location dependent." |
| 8 | Cloning | "Creates continuity, relationship and narrative, when new objects originate and depart." |
| 9 | Obscuration | "Allows users to spatially orient themselves in relationship to objects or scenes not in the primary visual hierarchy." |
| 10 | Parallax | "Creates spatial hierarchy in visual flatland when users scroll." |
| 11 | Dimensionality | "Provides a spatial narrative framework when new objects originate and depart." |
| 12 | Dolly & Zoom | "Preserves continuity and spatial narrative when navigating interface objects and spaces." Dolly moves the viewpoint; zoom scales the object. |

No numeric values in the manifesto.

## 3. Material Design 3 (official, m3.material.io)

### 3a. Motion physics system (current, since M3 Expressive, May 2025)

Source: https://m3.material.io/styles/motion/overview/how-it-works

- "The physics system is replacing the previous system based on easing and duration."
- Schemes: **expressive** "should be used for most situations, particularly hero moments and key interactions"; **standard** "feels more functional with minimal bounce."
- Spring attributes: stiffness, damping ("A damping value of 1 completely removes spring bounce"), initial velocity.
- Spatial springs "overshoot the final value and bounce into place." Effects springs (opacity, color) have "no overshoot."
- Speeds: default, fast, slow.

### 3b. Easing and duration (legacy; still used for transitions)

Source: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs ("no longer maintained").

- **Emphasized** set: "the most common because it captures the expressive style of M3." Used with long durations for "large expressive transitions."
- **Standard** set: "used for simple, small, or utility-focused transitions."
- Each set has base, decelerate and accelerate variants. Values are in section 6.

### 3c. Transition patterns (current)

Source: https://m3.material.io/styles/motion/transitions/transition-patterns

Six patterns: container transform, forward and backward, lateral, top level, enter and exit, skeleton loaders.

- **Container transform:** "used to seamlessly transform an element to show more detail, like a Card expanding into a details page."
- **Forward and backward:** "navigating between screens at consecutive levels of hierarchy." Android fades while sliding; iOS uses parallax.
- **Lateral:** "navigating between peer content at the same level of hierarchy"; elements "slide in unison."
- **Top level:** "The exiting screen quickly fades out and then the entering screen fades in."
- **Enter and exit:** components "expand away from the device edge."
- **Skeleton loaders:** "hint at where content will appear once it's loaded"; content "quickly fades in on top of the skeleton loader."

Rules (https://m3.material.io/styles/motion/transitions/applying-transitions): with reduced-animation on, "Use subtle fades instead of intense sliding or scaling" and "Disable decorative effects like parallax or shape morphing." "Fully fade out content before fading new content in." "Elements are grouped and move along a primary axis."

### 3d. Choreography

No current M3 definition was reached. Legacy M2 (https://m2.material.io/design/motion/choreography.html):

- "Transition choreography is a coordinated motion sequence that holds the user's focus while an interface adapts."
- Element types: **outgoing** (exits), **incoming** (enters), **persistent** (start and end on screen).
- Fade types: **fade**, **cross-fade**, **fade through** ("an outgoing element fading out entirely before an incoming element fades in").
- **Peak velocity:** "the fastest moment in a transition." Fades are applied there.
- **Focal element:** "a persistent element that is significant to the overall hierarchy of elements in a transition."

Legacy M1 (https://m1.material.io/motion/choreography.html): "Begin each item's staggered entrance no more than 20ms apart."

## 4. IBM Carbon motion (official, carbondesignsystem.com)

Source: https://carbondesignsystem.com/elements/motion/overview/

- Two styles: **productive** ("efficiency and responsiveness, while remaining subtle") and **expressive** ("enthusiastic, vibrant, and highly visible"). "Reserve expressive motion for occasional, important moments."
- Three easing curves: standard, entrance, exit. "Strictly linear movement appears unnatural to the human eye."
- **Exit easing:** "The element speeds up as it exits from view, implying that its departure from the screen is permanent." A side panel that stays nearby uses standard easing instead.
- **Duration** "should be dynamic": "the larger the change in distance (traveled) or size (scaling) of the element, the longer the animation takes." "Carbon uses a non-linear duration scale."
- Strategy steps: define goals, establish hierarchy, identify journey, identify key moments, assign productive or expressive, prototype and test.

Token page (/elements/motion/motion-tokens/): not reached (CRAWL_NOT_FOUND). Token values are from the overview page (section 6).

## 5. Apple HIG motion

Source: https://developer.apple.com/design/human-interface-guidelines/motion. The fetch returned only the title; the wording below comes from the `.md` version indexed by search (https://developer.apple.com/design/human-interface-guidelines/motion.md).

- "Add motion purposefully, supporting the experience without overshadowing it. Don't add motion for the sake of adding motion."
- "Make motion optional."
- "Aim for brevity and precision in feedback animations."
- "In apps, generally avoid adding motion to UI interactions that occur frequently."
- "Let people cancel motion."

Accessibility (https://developer.apple.com/design/human-interface-guidelines/accessibility.md): under Reduce Motion, "reducing automatic and repetitive animations, including zooming, scaling, and peripheral motion"; "Tightening animation springs to reduce bounce effects"; "Replacing transitions in x-, y-, and z-axes with fades."

Reduced Motion criteria (https://developer.apple.com/help/app-store-connect/manage-app-accessibility/reduced-motion-evaluation-criteria/): when motion carries meaning, "consider providing a new animation that avoids motion... such as a dissolve, highlight fade, or color shift."

## 6. Production terms (motion graphics)

| Term | Definition | Source |
|---|---|---|
| Style frame | "One fully designed still that shows how the finished film will look: palette, type, texture, composition. Clients sign off on these before animation starts." | https://motionimo.xyz/vocabulary (secondary) |
| Storyboard / boards | "Storyboard: A visual script that outlines a video's key components." "Boards: Short for Storyboards... still designs." | School of Motion dictionary, https://schoolofmotion.com/blog/motion-design-dictionary (secondary) |
| Animatic | "The storyboard timed to the music or voice-over, played as a rough film." | motionimo (secondary); School of Motion, https://schoolofmotion.com/blog/what-are-animatics-and-why-are-they-important ("very rough black and white sketches") (secondary) |
| Design board | Not defined in any reached source. | not found |
| Keyframe | "A specific value in time." | School of Motion dictionary (secondary) |
| Graph editor | "An illustrated graph used to manipulate and visualize animation movement via a 2D chart." Value graph: a steep part of the curve is fast, a flat part is slow. | School of Motion dictionary; motionimo (secondary) |
| Ease in / ease out | Ease in: "Starts slow and speeds up." Ease out: "Starts fast and slows to a stop." Ease in and out: "Slow at both ends, fastest in the middle." | motionimo (secondary) |
| Hold | "A keyframe that keeps its value until the next one, then jumps. No in-between at all." | motionimo (secondary) |
| Beat | "A run of scenes that does one job in the story: the hook, the problem, the product intro..." | Launchscene, https://launchscene.app/launch-video-glossary (secondary) |
| Hero element | Not defined in any reached source. M3 calls persistent hero images "persistent elements" that "remain persistent throughout the transition." | M3 applying-transitions (primary, partial) |
| Kinetic typography | "Text that moves to carry meaning and rhythm, often timed to a voice or a beat. The words are the image." | motionimo (secondary) |
| Match cut | "a method of transitioning between two scenes using similar action, and or having consistent framing that match one another." Cut on the momentum: "if you have a twelve frame move and decide to cut on frame six, pick-up the next shot on frame seven." | https://schoolofmotion.com/blog/match-cuts (secondary) |
| Transition | School of Motion's six: hard cut, dissolve, cut on action, match cut, dynamic zoom, morph. Launchscene: a cut is "One image replaces the other at once." | https://schoolofmotion.com/blog/six-essential-motion-design-transitions-tutorial (secondary) |
| Hook | "The opening seconds that catch attention before the product is named." Motiongist: "usually its first one to three seconds." | Launchscene; https://motiongist.com/glossary (secondary) |
| Lower third | "A graphic overlay placed in the lower part of the frame... that shows information such as a speaker's name, a title, a location or a topic." | Motiongist (secondary) |
| Stagger | "The same move on several elements, each starting a beat after the one before." | motionimo (secondary) |
| Title and action safe | "Margins inside the frame that keep text and key action away from edges that may be cropped." | motionimo (secondary) |

## Numbers

| Value | Meaning | Source |
|---|---|---|
| M3 emphasized cubic-bezier(0.05, 0.7, 0.1, 1.0); accelerate (0.3, 0.0, 0.8, 0.15) | emphasized decelerate / accelerate | m3 easing-and-duration/tokens-specs |
| M3 standard cubic-bezier(0.2, 0.0, 0, 1.0); decelerate (0, 0, 0, 1); accelerate (0.3, 0, 1, 1) | standard set | same |
| M3 short1-4: 50, 100, 150, 200 ms | | same |
| M3 medium1-4: 250, 300, 350, 400 ms | | same |
| M3 long1-4: 450, 500, 550, 600 ms | | same |
| M3 extra-long1-4: 700, 800, 900, 1000 ms | | same |
| M3 examples: selection controls 200 ms; FAB to sheet 400 ms; card to full screen 500 ms; carousel auto-advance 1000 ms | | same |
| Stagger entrances "no more than 20ms apart" | legacy M1 | m1.material.io/motion/choreography.html |
| Damping 1 = "completely removes spring bounce" | unitless | m3 overview/how-it-works |
| Carbon productive standard cubic-bezier(0.2, 0, 0.38, 0.9); expressive (0.4, 0.14, 0.3, 1) | | carbondesignsystem.com motion/overview |
| Carbon entrance productive (0, 0, 0.38, 0.9); expressive (0, 0, 0.3, 1) | | same |
| Carbon exit productive (0.2, 0, 1, 0.9); expressive (0.4, 0.14, 1, 1) | | same |
| Carbon duration-fast-01 70 ms; fast-02 110 ms; moderate-01 150 ms; moderate-02 240 ms; slow-01 400 ms; slow-02 700 ms | | same |
| Carbon After Effects curve influence: productive standard outgoing 20% / incoming 62%; expressive standard 40% / 70%; productive exit 20% / 0% | AE easing panel | same |
| Avoid oscillation near 0.2 Hz ("one oscillation per 5 seconds") | frequency | https://developer.apple.com/videos/play/wwdc2023/10078/ (search excerpt) |
| Games: "consistent frame rate of 30 to 60 fps" | frame rate | Apple HIG motion .md (search excerpt) |
| Frame rates: 24 or 25 "feels like film"; 30 or 60 "like screens"; 12 "choppy charm" | fps | motionimo (secondary) |
| Median launch film: about 12 cuts per minute; median scene 2 s; median 4 beats; median music 120 BPM | production stats, n=13,045 films | Launchscene (secondary) |
| Hook: first "one to three seconds" | duration | Motiongist (secondary) |

No numeric values were found for Disney's or Willenskomer's principles, or for the School of Motion terms.

## Ten most useful terms

1. **Ease in / ease out** (motionimo, secondary): ease in starts slow; ease out starts fast and settles.
2. **Exit easing** (Carbon): speeds up as it leaves, "implying that its departure... is permanent."
3. **Duration scaled to distance** (Carbon): the larger the move or scale, the longer it takes.
4. **Fade through** (M2, legacy): outgoing fades fully before incoming fades in, so partial transparencies never overlap.
5. **Focal element** (M2, legacy): a persistent element that anchors the hierarchy of a transition.
6. **Peak velocity** (M2, legacy): the fastest moment of a transition, where fades are timed.
7. **Stagger** (motionimo, secondary; M1: no more than 20 ms apart).
8. **Match cut** (School of Motion, secondary): cut between shots with similar action or framing, continuing the momentum.
9. **Parallax** (Willenskomer): "Creates spatial hierarchy in visual flatland when users scroll."
10. **Animatic** (School of Motion, secondary): the storyboard timed to voice-over or music.

## Gaps

- Apple HIG motion page body: not reached in full (`.md` excerpts used).
- Current M3 choreography: not reached; legacy M2 and M1 used.
- Hero element and design board: no definition in any reached source.
- Book text for Disney principles 4-12: not reached; Lasseter 1987 used (secondary).
- Carbon motion-tokens subpage: CRAWL_NOT_FOUND.
