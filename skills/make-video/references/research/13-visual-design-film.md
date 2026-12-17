# Visual design and film grammar for dark whiteboard explainers

Scope: facts with sources for graphic design and editing grammar. Opinions are marked as such. Source type: **P** = primary (original author, standard body, vendor guideline), **S** = secondary (review, glossary, blog, textbook summary).

Gaps: the hierarchy and whitespace items (item 2), the minimum text size for 1080p video (item 4), and the camera terms pan, tilt, dolly, zoom, rack focus (item 7) were not sourced in this pass. They are marked as gaps below.

## 1. Gestalt grouping

- **Proximity**: elements close together group. Wertheimer's first law, 1923. Source: Wagemans et al. 2012, "A Century of Gestalt Psychology", Psychological Bulletin 138(6) (https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144/), **S** review by Palmer and others.
- **Similarity**: similar colour, size or orientation groups. Wertheimer 1923. Wagemans 2012, **S**.
- **Common region**: elements inside one bounded area group. Palmer 1992, cited in Wagemans 2012, **S**. Brooks 2014 calls the ecological basis "a single object" (leopard spots, face features), **S**.
- **Continuity (good continuation)**: lines are seen as continuing through a junction. Wertheimer 1923. Brooks 2014, **S**.
- **Closure**: closed figures group. Can override continuity (Wagemans 2012), **S**.
- **Figure/ground**: the boundary belongs to the figure, which looks closer. Rubin 1915/1921. Palmer's MITECS entry lists surroundedness, size, contrast, convexity and symmetry as factors, **S** (Palmer, encyclopedia entry, http://ai.ato.ms/MITECS/Articles/palmer.html).
- **Common fate**: elements moving together group. Wertheimer 1923 ("uniform destiny"). Brooks 2014: "items that move together" group, usually with parallel motion vectors of equal magnitude, **S** (https://doi.org/10.1093/oxfordhb/9780199686858.013.060). Wagemans 2012 notes common fate and proximity are both special cases of similarity, with velocity and position as the property.
- **Ceteris paribus**: Palmer states these laws hold "all else being equal" and do not predict results when factors conflict, **S** (MITECS).

## 2. Hierarchy, data-ink, small multiples

- **Data-ink ratio**: "proportion of a graphic's ink devoted to the non-redundant display of data-information = 1.0 - proportion of a graphic that can be erased without loss of data-information." Tufte, *The Visual Display of Quantitative Information*, 2nd ed., 2001, ch. 4 "Data-Ink and Graphical Redesign", **P**.
- **Erase non-data-ink, within reason**: Tufte 2001, ch. 4, **P**.
- **Chartjunk**: "non-data-ink or redundant data-ink", "interior decoration of graphics" that adds ink without information. Tufte 2001, ch. 5 "Chartjunk: Vibrations, Grids, and Ducks", **P**.
- **Dark grid lines**: "Dark grid lines are chartjunk." Tufte 2001, ch. 5, **P**. Grids "should usually be muted or completely suppressed". Tufte 2001, ch. 5, **P**.
- **Small multiples**: "a series of graphics, showing the same combination of variables, indexed by changes in another variable. The design remains constant through all the frames, so that attention is devoted entirely to shifts in the data." Tufte 2001, ch. 8 "Data Density and Small Multiples", **P**.
- **Constant design**: "the constancy of the design allows the viewer to focus on changes in the data rather than on changes in graphical design." Tufte 2001, ch. 8, **P**.
- **Gap**: visual hierarchy, focal point, scale and whitespace theory were not sourced in this pass.

## 3. Colour

- **Colour roles (semantic colour)**: a fixed colour means one category. Ware, *Information Visualization: Perception for Design*, 3rd ed. (Elsevier, 2013), ch. 4 "Color": "the two primary considerations must be visual distinctness, to support visual search operations, and learnability, so that particular colors come to 'stand for' particular entities." **P** (Ware's book; chapter PDF at https://courses.grainger.illinois.edu/cs519/fa2017/InfoVisPerceptionForDesign-Chapter4.pdf).
- **Category count**: Ware: "between 6 and 12" colours in published studies. "No more than a dozen" codes can be used reliably where symbols are small. Ware (ch. 4) also cites Healey 1996: "between about five and ten codes". Ware's guideline G4.15: "Do not use more than ten colors for coding symbols if reliable identification is required." **P** (Ware 2013, ch. 4).
- **Unique hues first**: red, green, yellow, blue, then pink, brown, orange, grey, purple. Ware 2013, ch. 4, **P**.
- **Colour-blind safety**: "ensure variation in the yellow-blue direction" (G4.14). Ware 2013, ch. 4, **P**.
- **Dark background and colour names**: Post and Greene (1986), cited by Ware: only eight colours plus white were named consistently on a black surround, and "the data was obtained with a black background". Ware 2013, ch. 4, **P**.
- **Pre-attentive colour**: colour "pops out" from other features. Ware calls the term "a misnomer" and suggests "tunable". Pop-out is under 0.1 s, per Ware. Source: Ware 2nd ed. excerpt (http://jpaulgibson.synology.me/~jpaulgibson/TSP/Teaching/Teaching-ReadingMaterial/Ware10.pdf), **P**. Pop-out features listed: colour, orientation, size, motion and stereoscopic depth.
- **Gap**: the 60-30-10 rule. No measured source found. Houseland (2026) finds no colour-science source, and Design Vocabulary (secondary) calls it "a trade convention, not an experimentally validated perceptual law" (https://designvocabulary.com/en/entries/sixty-thirty-ten/), **S**. Its origin is interior design. Apartment Therapy (2025) gives the same split, **S**. Treat 60/30/10 as a heuristic for area, not a fact.
- **Dark-mode surface**: Material Design says to "use dark grey – rather than black – to express elevation and space". The recommended surface is #121212. Material: "Dark surfaces and 100% white body text have a contrast level of at least 15.8:1." Source: https://m2.material.io/design/color/dark-theme.html, **P** (Google vendor guideline).
- **Elevation overlay**: a semi-transparent white overlay makes higher surfaces lighter. Overlay values run 0% (0dp) to 16% (24dp). Material dark theme, **P**.
- **Desaturated accents**: "A dark theme should avoid using saturated colors, as they don't pass WCAG's accessibility standard of at least 4.5:1 for body text against dark surfaces. Saturated colors also produce optical vibrations against a dark background." Material dark theme, **P**. Also: "Apply limited color accents... so the majority of space is dedicated to dark surfaces." **P**.
- **Brand colour exception**: brand colours "can be used at full saturation... limited to one or two branded elements". Material dark theme, **P**.
- **Lighter tones**: use tones 200-50 rather than saturated 900-500 on dark surfaces. Material dark theme, **P**.
- **Why grey, not black**: Google design library: "The background is rendered in a dark gray rather than pure black, because that saturation contrasts well against bright pixels". Source: https://design.google/library/material-design-dark-theme, **P**. Chris Banes (Material, 2020): pure black gives high contrast with photos and animations, which "can increase eye strain", **P** (https://m3.material.io/blog/android-dark-theme-tutorial).

## 4. Typography and safe areas

- **WCAG 1.4.3 Contrast (Minimum)**: text needs **4.5:1**. Large text needs **3:1**. Large text is "18 point text or 14 point bold text". The ratios are thresholds: "4.499:1 would not meet the 4.5:1 threshold". W3C Understanding SC 1.4.3, **P** (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
- **Point to pixel**: "1pt = 1.333px", so 14pt and 18pt are about 18.5px and 24px. W3C Understanding 1.4.3, **P**.
- **WCAG 1.4.11 Non-text Contrast**: graphics and UI parts "required for understanding" need **3:1** against adjacent colours. Exception: "A graphic with text embedded or overlaid conveys the same information". Text inside a graphic must still meet 1.4.3. W3C Understanding SC 1.4.11, **P** (https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Thin lines may render fainter through anti-aliasing. The W3C page encourages avoiding particularly thin lines.
- **SMPTE safe areas**: SMPTE ST 2046-1 defines **Safe Action** as **93%** of width and height of the production aperture. **Safe Title** is **90%**. Both are concentric with the image. Source: NAB TV TechCheck quoting SMPTE, 2010 (https://nab.org/xert/scitech/2010/TVTechCheck/TV031510.asp), **P** (quoted standard). Also SMPTE ST 2046-1:2009 (https://smpte.io/doc/2046/). The old 1968 values were 90% action and 80% title, with rounded corners, for CRT displays. Same source, **P**.
- **Use**: keep titles inside the 90% rectangle and key diagram parts inside the 93% rectangle. PBS technical specification 2015 uses the same values (http://bento.cdn.pbs.org/…/TOS%20Pt%201%20Submission%202015.pdf), **S**.
- **Gap**: minimum text size for 1080p video was not sourced. Compute from the WCAG 18pt/24px threshold only if the video is treated as a web page.
- **Hand-lettered display face**: Excalidraw's default is **Excalifont**, "based on the original handwritten Virgil font carefully curated to improve legibility while preserving its hand-drawn nature". Excalifont was launched in 2024. Virgil is the older font, OFL-1.1 licensed. Sources: https://plus.excalidraw.com/excalifont and https://plus.excalidraw.com/blog/excalidraw-in-2024, **P** (vendor). Excalidraw says the legibility change was made "from feedback". Virgil remains available in old drawings.
- **Workhorse sans**: no source gathered in this pass.

## 5. Iconography

**Lucide** (outline icon set), **P** vendor specification (https://lucide.dev/contribute/icons/specification):
- 24 × 24 px canvas, square. Strokes at least 1 px from the edge.
- Strokes **2 px** wide, centred on the path, with **round** joins and **round** caps on open paths.
- Corners: 2 px radius for elements 8 px or larger. 1 px radius for smaller elements. Diagonal 90° lines about 2.41 px.
- Spacing: at least 2 px between distinct elements.
- Visual weight: match `circle` and `square`.

**Material Symbols / System icons**, **P**:
- System icons are 24 × 24 dp. "System icons use a consistent stroke width of 2dp" (https://m2.material.io/design/iconography/system-icons.html).
- Weight axis: "The minimum weight for this size should be 200" for 24dp symbols. Material 3 (https://m3.material.io/styles/icons/applying-icons).
- Optical size: 20dp to 48dp, which keeps stroke weight constant as the icon scales. Use 20dp for dense layouts, 40–48dp for primary actions. Same source.
- Grade: "To reduce glare for a light symbol on a dark background, use a low grade." Example grade -25. Material Symbols guide (https://developers.google.com/fonts/docs/material_symbols), **P**.
- Symbols with text: "Shift down the baseline of symbols to approximately 11.5% of the text size." Material 3, **P**.

## 6. Film editing grammar

Definitions are from secondary glossaries and textbooks, except Murch.

- **Continuity editing**: "a formalized set of conventions" whose purpose is "to maintain consistent screen direction". Largely developed from the 1910s. Uhlin, *Introduction to Film & TV*, OKState Open Library (https://open.library.okstate.edu/introfilmtv/part/editing/), **S**.
- **180-degree rule**: "as long as the camera remains on one side of the axis of action, then consistent screen direction will be maintained." Uhlin (OKState), **S**. Breaking the rule "creates a sense of unease or disruption". MCF 4000 glossary (https://mcf4000oer2023.commons.gc.cuny.edu/glossary/), **S**.
- **Eyeline match**: "A shot of a character looking off-camera cut with a shot of an object. The cut suggests that the object is a point-of-view shot." MCF 4000 glossary, **S**. NYFA: "viewers want to see what on-screen characters are seeing" (https://www.nyfa.edu/student-resources/a-beginners-guide-to-film-editing-vocabulary/), **S**.
- **Match on action / cut on action**: "a shot is cut as a moving object leaves the frame and then is matched with the succeeding shot in which the object enters the frame; the illusion of continuous motion renders the cut almost invisible." Gardner, *Close-Ups: An Introduction to Film*, Ohio State (https://ohiostate.pressbooks.pub/introfilm/chapter/sound-editing/), **S**.
- **Graphic match-cut**: "two successive shots that are discontinuous in either space or time are linked by the repetition of a visual element (a color, a shape, etc.) positioned similarly in the frame." Uhlin (OKState), **S**. Kubrick's bone-to-spaceship cut in *2001* is the example given. Continuity editing makes the cut "invisible". Discontinuity makes the non-sequitur "jarring". MCF 4000 glossary, **S**.
- **J-cut**: "a type of sound bridge that bleeds the next scene's sound into the first scene's image". The sound of the next shot starts before its picture. MCF 4000 glossary, **S**. Gardner (Ohio State) gives the same, **S**.
- **L-cut**: sound of the current shot continues over the next picture. MCF 4000 glossary, **S**. Gardner, **S**.
- **Rule of Six** (Murch, *In the Blink of an Eye*, Silman-James, 1995; 2nd ed. cited, p. 17-20). Criteria, top to bottom, with Murch's percentages:
  1. Emotion, 51%
  2. Story, 23%
  3. Rhythm, 10%
  4. Eye-trace, 7%
  5. Two-dimensional plane of screen, 5%
  6. Three-dimensional space of action, 4%

  Murch's caveat: "The values I put after each item are slightly tongue-in-cheek, but not completely." Murch's text: "sacrifice your way up, item by item, from the bottom." **P** (book quoted in full at https://sciencepolicy.colorado.edu/students/fysm1000-01/murch_2001_pp5-26.pdf). Eye-trace is defined by Murch as "the location and movement of the audience's focus of interest within the frame". The percentages are not measured. The Cut Daily (2021) confirms the figures, **S**.
- **Eye-trace**: Murch's term for "the concern with the location and movement of the audience's focus of interest within the frame". **P**.

## 7. Camera vocabulary for 2D motion

- **Multiplane camera**: Disney's rig split a scene into planes. "Separate planes are used for the foreground, middle ground, and background." For a forward move, foreground and middle planes move toward the camera while the background stays still. Walt Disney Family Museum (https://www.waltdisney.org/sites/default/files/030114_MultiplaneGuideFINAL.pdf), **S** (institutional). First used on *The Old Mill* (1937). Academy Award 1938 for the development, per D23 (https://d23.com/a-to-z/multiplane-camera/), **S**. D23: the stand "could hold up to six background layers."
- **Why it matters**: a zoom makes everything grow, including the moon. A multiplane move keeps the far layer still. D23 and Disney Museum, **S**.
- **Gap**: pan, tilt, push-in/dolly, zoom, rack focus and "camera rests while subject acts" were not sourced in this pass.

## Applied to a dark whiteboard explainer

- **Group by proximity and common region, not by lines.** Put a label inside the region it names. Source: Wagemans 2012 (Palmer 1992 common region), **S**.
- **Make one element move as a unit.** Elements that move together read as one object. Source: Wertheimer 1923 common fate, via Brooks 2014, **S**.
- **Draw figure against ground with a clear boundary, not a faint one.** The figure owns its edge. Source: Palmer MITECS on figure/ground, **S**.
- **Erase any ink that carries no data.** Dark grid lines, shadows and decorative frames go. Source: Tufte 2001 ch. 5, **P**.
- **Repeat one diagram layout across a series.** Same box, same arrow, same position; change only the values. Source: Tufte 2001 ch. 8 (small multiples), **P**.
- **Use at most about 4 accent colours, each with one meaning.** Ware's guideline is no more than 10 codes (G4.15). Source: Ware 2013 ch. 4, **P**.
- **Make sure colour is never the only signal.** Pair each accent with a shape, label or position. Source: Ware 2013 ch. 4 (colour-blind design), **P**; the 60-30-10 heuristic is not a law, **S**.
- **Use a dark grey background, not #000, with desaturated accents.** Material recommends #121212 and light, low-saturation tones. Source: Material dark theme, **P**.
- **Keep body text at 4.5:1 and large titles at 3:1.** Check each text colour against its background. Source: WCAG 1.4.3, **P**.
- **Keep each diagram part at 3:1 against its background.** A box outline or arrow needed to read the diagram must meet 3:1. Source: WCAG 1.4.11, **P**.
- **Use 2 px outline strokes with round joins and caps, one stroke weight for every icon.** Source: Lucide specification, **P**. Material uses 2dp for the same reason, **P**.
- **Keep titles inside the 90% rectangle and key diagram parts inside the 93% rectangle.** Source: SMPTE ST 2046-1, **P** (via NAB 2010).
- **Lower the grade for light icons on dark grounds to reduce glare.** Source: Material Symbols guide, **P**.
- **Use a hand-lettered face for labels, and keep it legible.** Source: Excalidraw 2024, **P**.
- **Animate a change as continued motion, not as two still frames.** Source: match on action, Gardner (Ohio State), **S**.
- **Keep the viewer's eye on the moving part.** Murch ranks eye-trace above planar and spatial continuity. Source: Murch 1995, **P**.
- **Keep arrow direction consistent across steps.** Source: 180-degree rule, Uhlin (OKState), **S**.
- **For a forward move, move the foreground and hold the background.** Source: Disney Museum multiplane guide, **S**.
