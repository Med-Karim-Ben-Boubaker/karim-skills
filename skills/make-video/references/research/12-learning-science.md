# Learning from animated, narrated explanations: research findings

Scope: research on learning from animations and narrated multimedia. Sources are primary (the authors' papers, chapters or abstracts) unless marked **secondary**. Effect sizes are as the source reports them (d = standardised mean difference). Items marked **not verified** were not checked in this pass.

## 1. Cognitive Theory of Multimedia Learning (Mayer) and its principles

**Theory.** Learners process words and pictures through two channels, and three cognitive processes: selecting, organising and integrating. Three kinds of processing matter for design (Mayer 2017; Mayer & Fiorella 2014 handbook):
- **Extraneous processing**: processing unrelated to the goal, caused by poor design.
- **Essential processing**: mentally representing the material itself.
- **Generative processing**: making sense of the material.

Source: Mayer, R. E. (2017). "Using multimedia for e-learning." *Journal of Computer Assisted Learning* 33(5), 403-423. https://doi.org/10.1111/jcal.12197

**Principles, with median effect sizes from Mayer's 2017 review unless noted:**

| Principle | One-line definition | Effect size |
|---|---|---|
| Multimedia | Words plus graphics beat words alone | d = 1.67 (5 comparisons) |
| Coherence | Exclude extraneous material | d = 0.70 (2017); median 0.86 in 23 of 23 tests (Mayer & Fiorella 2014) |
| Signaling | Add cues that highlight the essential organisation | d = 0.46 (2017); 0.41 in 2014 handbook |
| Redundancy | No on-screen text that repeats narrated words | d = 0.87 (2017); 0.86 in 2014 handbook |
| Spatial contiguity | Put labels near the graphic they describe | d = 0.79 (2017); 1.10 in 2014 handbook |
| Temporal contiguity | Narrate while the matching animation plays | d = 1.30 (2017); 1.22 in 2014 handbook |
| Segmenting | Let learners pace short parts | d = 0.70 |
| Pre-training | Teach names and features of main concepts first | d = 0.46 |
| Modality | Speak the words rather than print them with graphics | d = 0.72 |
| Personalization | Use conversational language | d = 0.79 |
| Voice | Use a human voice with an appealing accent | d = 0.74 |
| Embodiment | On-screen agents with human-like gestures | d = 0.36 |
| Image | Speaker's image on screen | not verified: the Mayer ch. 14 page fetched returned the modality-effect abstract, not the image principle |

Sources:
- Mayer & Fiorella (2014). "Principles for reducing extraneous processing..." In Mayer (Ed.), *Cambridge Handbook of Multimedia Learning* (2nd ed.), ch. 12, pp. 279-315. https://www.cambridge.org/core/books/abs/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning-coherence-signaling-redundancy-spatial-contiguity-and-temporal-contiguity-principles/CD5B7AE1279A9AB81F8EEBB53DBEC86E
- Mayer & Fiorella (2021). "Principles for managing essential processing: segmenting, pre-training, modality." *Cambridge Handbook* ch. 19. https://www.cambridge.org/core/books/abs/cambridge-handbook-of-multimedia-learning/principles-for-managing-essential-processing-in-multimedia-learning/A9E77D0172F905AC957689D1771E2888
- Mayer, Sobko & Mautone (2003). "Social cues in multimedia learning: Role of speaker's voice." *J. Educ. Psych.* 95(2), 419-425. https://doi.org/10.1037/0022-0663.95.2.419 (voice effect: standard accent beat foreign accent; human beat machine voice)

**Seductive details.** Interesting but irrelevant material lowers learning.
- Harp & Mayer (1998). "How seductive details do their damage." *J. Educ. Psych.* 90(3), 414-434. https://doi.org/10.1037//0022-0663.90.3.414 . In 4 experiments, seductive details reduced recall of main ideas and transfer solutions. Highlighting, objectives or signalling did not remove the effect.
- Rey (2012). "A review of research and a meta-analysis of the seductive detail effect." *Educational Research Review* 7, 216-237. https://doi.org/10.1016/j.edurev.2012.05.003 . 39 effects; small to medium on retention, medium on transfer.
- Sundararajan & Adesope (2020). "Keep it coherent: a meta-analysis of the seductive details effect." *Educational Psychology Review* 32, 707-734. https://link.springer.com/article/10.1007/s10648-020-09522-4 . Confirms the effect; moderated by design features.

## 2. Congruence and Apprehension principles (Tversky, Morrison & Bétrancourt 2002)

- **Congruence Principle**: the structure and content of the external graphic should correspond to the structure and content of the internal concept.
- **Apprehension Principle**: the graphic should be readily and accurately perceived and comprehended. Animations are often too complex or too fast to be perceived accurately, and continuous events are often conceived as discrete steps.
- **Finding**: research on animation over static graphics "is not encouraging." Where animation seemed superior, the animated version usually carried more information or offered interactivity. The authors recommend schematic over realistic animation, slow pacing, annotation (arrows, highlighting), and learner control (play, pause, zoom). They expect benefit mainly for continuous change and microsteps.

Source: Tversky, B., Morrison, J. B., & Bétrancourt, M. (2002). "Animation: can it facilitate?" *Int. J. Human-Computer Studies* 57, 247-262. https://doi.org/10.1006/ijhc.2002.1017 . PDF: https://hci.stanford.edu/courses/cs448b/papers/Tversky_AnimationFacilitate_IJHCS02.pdf

**Meta-analysis that refines the 2002 claim.** Höffler & Leutner (2007). "Instructional animation versus static pictures: a meta-analysis." *Learning and Instruction* 17(6), 722-738. https://doi.org/10.1016/j.learninstruc.2007.09.013
- 26 studies, 76 comparisons: overall d = 0.37 (95% CI 0.25-0.49) favouring animation.
- Representational animation d = 0.40; **decorational animation d = 0.05 (not significant)**.
- Procedural-motor knowledge d = 1.06 (5 comparisons, all representational); declarative d = 0.44; problem-solving d = 0.24.
- Video-based d = 0.76; computer-based d = 0.36.
- Caveat from the authors: role, realism and knowledge type are confounded in the data.

## 3. Cognitive Load Theory (Sweller)

- **Intrinsic load**: set by the material, specifically by element interactivity (how many elements must be held at once). Instruction cannot change it.
- **Extraneous load**: caused by poor design. Instruction should reduce it.
- **Germane load**: effort that builds schemas. Instruction should increase it, while total load stays within working memory.

Source: Sweller, van Merriënboer & Paas (1998). "Cognitive architecture and instructional design." *Educational Psychology Review* 10, 251-296. https://doi.org/10.1023/A:1022193728205 . PDF: https://davidlewisphd.com/courses/EDD8121/readings/1998-Sweller_et_al.pdf

- **Split-attention effect**: separated sources (diagram and text) that must be mentally integrated cost extra load. Integrated layouts beat split layouts. The effect appears only when element interactivity is high. Same source.
- Origin: Sweller (1988), "Cognitive load during problem solving: effects on learning." *Cognitive Science* 12(2). https://doi.org/10.1016/0364-0213(88)90023-7 (abstract only checked).
- **Transient information effect**: information that disappears on its own (spoken narration, animation frames) must be held in working memory, adding load. Leahy & Sweller (2011). "Cognitive load theory, modality of presentation and the transient information effect." *Applied Cognitive Psychology* 25(6), 943-951. https://doi.org/10.1002/acp.1787
  - Experiment 1 (N=24): with long spoken text, written text plus diagram beat spoken text plus diagram (a reversed modality effect).
  - Experiment 2 (N=64): with shorter text, the normal modality effect returned.
  - Design implication: keep each narrated chunk short.
- Wong, Leahy, Marcus & Sweller (2012). "Cognitive load theory, the transient information effect and e-learning." *Learning and Instruction* 22(6), 449-457. https://doi.org/10.1016/j.learninstruc.2012.05.004 . Animations beat static graphics for short transient sections but lost that advantage for long sections. The modality effect followed the same pattern: audio-visual beat visual-only for short segments, and disappeared or reversed for long ones.
- **Human movement effect** (animation helps for human motor tasks despite transience): **secondary**, as reported in Singh (2015), a UNSW PhD thesis: https://unsworks.unsw.edu.au/server/api/core/bitstreams/dd139f79-d5b6-480e-858c-109926a27843/content . Singh also reports Mayer, Hegarty, Mayer & Campbell (2005) finding statics beat animations for mechanical systems. Not checked against the primary papers.

**Modality effect meta-analysis**: Ginns (2005). "Meta-analysis of the modality effect." *Learning and Instruction* 15(4), 313-331. https://doi.org/10.1016/j.learninstruc.2005.07.001 . 43 effects; overall d = 0.72. High element interactivity d = 0.62 vs low 0.10. System-paced d = 0.93; self-paced d = -0.14.

**Split-attention and contiguity meta-analysis**: Ginns (2006). "Integrating information: a meta-analysis of the spatial contiguity and temporal contiguity effects." *Learning and Instruction* 16(6), 511-525. https://doi.org/10.1016/j.learninstruc.2006.10.001 . 50 studies. Effects grow with material complexity. Pooled d not checked.

## 4. Attention cueing in animations

**Framework.** de Koning, Tabbers, Rikers & Paas (2009). "Towards a framework for attention cueing in instructional animations." *Educational Psychology Review* 21, 113-140. https://doi.org/10.1007/s10648-009-9098-7
- Three cue functions, based on Mayer's selecting, organising and integrating: (1) **selection** (guide attention to places), (2) **organisation** (emphasise structure), (3) **integration** (show relations between elements).
- **Finding**: selection cues guide attention and sometimes help learning. Organisational and relational cues, borrowed from static text and pictures, mostly showed no benefit in animations. The authors call the overall evidence "disappointing" and recommend cues designed for animations.

**Animation dynamics and salience.** Lowe's program, with Boucheix:
- **Perceptual salience vs thematic relevance**: learners extract what is perceptually salient, not what matters. Lowe (1999). "Extracting information from an animation during complex visual learning." *European J. Psych. Educ.* 14, 225-244. https://link.springer.com/article/10.1007/BF03172967 . **Perceptual dominance effect**: meteorology students recorded salient, not relevant, information and little causal explanation.
- Lowe (2003). "Animation and learning: selective processing of information in dynamic graphics." *Learning and Instruction* 13(2), 157-176. https://eric.ed.gov/?id=EJ672415 . Predictions from animation were better only where perceptual salience was high.
- Lowe & Boucheix (2008). "Learning from animated diagrams: how are mental models built?" *Diagrams 2008*. https://dl.acm.org/doi/10.1007/978-3-540-87730-1_25 . Five-stage processing model; behaviourally realistic animation risks losing low-salience, high-relevance information.
- Boucheix, Lowe, Putri & Groff (2013). "Cueing animations: dynamic signaling aids information extraction and comprehension." *Learning and Instruction*. https://doi.org/10.1016/j.learninstruc.2012.11.005 . N = 84, piano mechanism, eye tracking. Designed within the Animation Processing Model (APM), with dynamic contrast. **Relational event-unit cues** (progressive path, local coordinated) beat entity-based and uncued conditions on mental model quality and a manipulation test. Cue engagement was immediate, but cue loyalty was only partial.

## 5. Worked-example effect

- Sweller & Cooper (1985). "The use of worked examples as a substitute for problem solving in learning algebra." *Cognition and Instruction* 2(1), 59-89. https://doi.org/10.1207/s1532690xci0201_3 . Worked examples cut learning time and errors versus problem solving, for problems of the same structure.
- Sweller, van Merriënboer & Paas (1998), as above: worked examples reduce extraneous load versus means-ends search.
- Atkinson, Derry, Renkl & Wortham (2000). "Learning from examples: instructional principles from the worked examples research." *Review of Educational Research* 70(2). https://doi.org/10.3102/00346543070002181 . Effective instruction uses **multiple examples** per problem type, varies their format, uses surface features to signal deep structure, labels or segments the example, and prompts **self-explanation**.
- Renkl (2014). "Toward an instructionally oriented theory of example-based learning." *Cognitive Science* 38(1). https://onlinelibrary.wiley.com/doi/full/10.1111/cogs.12086 . The worked-example effect depends on self-explanation. Renkl notes that examples aim at initial skill acquisition, and that Kalyuga et al. (2001) found no example effect for more experienced learners. Example-problem pairs were used to keep learners motivated.
- **Implication for one concrete case**: the research tested several examples, not one. Renkl notes that a single example followed by practice corresponds to the control condition, not to learning from examples (Mevarech & Kramarski 2003, cited there).

## 6. Pre-attentive attributes and visual attention

- **Feature integration theory**: Treisman & Gelade (1980). "A feature-integration theory of attention." *Cognitive Psychology* 12, 97-136. https://doi.org/10.1016/0010-0285(80)90005-5 (DOI inferred from the PII; PDF: https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/TreismanGelade1980.pdf). Features register in parallel across the field. Conjunctions of features need serial search.
- **Visualisation review**: Healey & Enns (2012). "Attention and visual memory in visualization and computer graphics." *IEEE TVCG* 18(7), July 2012, from p. 1170. https://doi.org/10.1109/TVCG.2011.127 . A preattentive task takes under about 200-250 ms. Preattentive features include orientation, length, size, hue, luminance, flicker, direction of motion and velocity of motion. Conjunction targets are not found preattentively.
- **Motion onset**: Abrams & Christ (2003). "Motion onset captures attention." *Psychological Science* 14(5), September 2003. https://www.psychologicalscience.org/journals/psychological-science/1467-9280.01458/ . **Ongoing motion does not automatically attract attention. The onset of motion does**, even when the motion is uninformative.

## 7. Decorative motion and background animation

- **Decorative animation impairs recall (direct test).** Pink & Newton (2020). "Decorative animations impair recall and are a source of extraneous cognitive load." *Advances in Physiology Education*. https://journals.physiology.org/doi/full/10.1152/advan.00102.2019 . Silent slides, two topics. Content shown with a decorative animation was recalled worse than with a still image: combined d = -0.73 (Experiment 1, n = 96; Experiment 2, n = 416). The animations themselves were harder to recall (d = -0.82), and needed more mental effort (d = 0.52). The authors call decorative animations seductive details. Limit: no narration, and no moderator tests.
- **Decorative pictures in video.** Schneider, Nebel, Beege & Rey (2019). "The retrieval-enhancing effects of decorative pictures as memory cues in multimedia learning videos." doi:10.1037/edu0000432 . Four experiments (n = 104 to 176 each), marketing video. Decorative pictures shown only in the video lowered performance (seductive-detail effect). Repeating them at test helped (memory-cue effect).
- **Dynamic seductive illustrations.** Tsai, Wu & Chen (2019). *Applied Cognitive Psychology*. https://doi.org/10.1002/acp.3514 . Eye tracking, N = 60. Under low task load no achievement effect was found. Learners with animated seductive illustrations perceived more distraction than those with static ones.
- **Mixed results in video.** Brock, O'Dwyer & Rogers (2025). *J. Research in Science Teaching*. https://onlinelibrary.wiley.com/doi/10.1002/tea.70005 . UK high-school students, physics videos, N = 101. Seductive details harmed retention for one topic (dark matter) but not the other (tracers). The authors suggest details may help chunk content when prior knowledge is low.
- **Onset capture** (section 6): new motion pulls attention even when uninformative (Abrams & Christ 2003).
- **Limit**: no meta-analysis of decorative animation alone was found. The decorational set in Höffler & Leutner covers 17 comparisons.

## Implications for explainer video design

- **Animate only what changes over time, and only where the motion teaches.** Use static frames for everything else. Congruence (Tversky et al. 2002); representational animation d = 0.40 vs decorational d = 0.05 (Höffler & Leutner 2007).
- **Keep motion slow and schematic**, with arrows or highlights on the changing parts. Apprehension (Tversky et al. 2002).
- **No decorative or ambient motion.** Decorative animation lowered recall (Pink & Newton 2020, d = -0.73); seductive details (Harp & Mayer 1998; Rey 2012); new motion captures attention (Abrams & Christ 2003).
- **Cut seductive details**: any image, sound or aside the narration does not need. Coherence, d = 0.70 to 0.86 (Mayer 2017; Mayer & Fiorella 2014).
- **Cue the high-relevance part, and cue how parts interact** with animation-specific relational cues (Boucheix et al. 2013). Organisational cues borrowed from static graphics have shown little benefit (de Koning et al. 2009).
- **Narrate while the matching motion plays.** Temporal contiguity, d = 1.22 to 1.30 (Mayer 2017; Mayer & Fiorella 2014).
- **Put labels next to the part they name.** Spatial contiguity, d = 0.79 to 1.10 (Mayer 2017; Mayer & Fiorella 2014).
- **Don't print the narration on screen.** Redundancy, d = 0.86 to 0.87 (Mayer 2017; Mayer & Fiorella 2014).
- **Keep each narrated chunk short, and split long videos into segments.** Transient information (Wong et al. 2012; Leahy & Sweller 2011). Segmenting: small to medium effects, also confirmed for system-paced segmentation (Rey et al. 2019, https://link.springer.com/article/10.1007/s10648-018-9456-4).
- **Teach key terms before the animation.** Pre-training, d = 0.46 (Mayer 2017; Mayer & Fiorella 2021).
- **Use conversational wording and a human voice.** Personalization d = 0.79, voice d = 0.74 (Mayer 2017); standard accent and human voice beat foreign accent and machine voice (Mayer et al. 2003).
- **Show a procedure on several cases, not one**, and prompt viewers to explain each step. Atkinson et al. 2000; Renkl 2014.
- **Keep text and picture integrated, not split.** Split attention matters when element interactivity is high (Sweller et al. 1998).
- **Expect the largest gains for motor or procedural content**: d = 1.06, against 0.44 declarative and 0.24 problem-solving (Höffler & Leutner 2007, with the confounding caveat).
- **Treat effect sizes as direction and rough size.** Most come from one author's reviews, and they vary with moderators such as prior knowledge, pacing and element interactivity (Mayer 2017; Ginns 2005).
