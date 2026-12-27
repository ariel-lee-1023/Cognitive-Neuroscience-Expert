# What each book contributes to a difficult question

The second review on 27 December 2026 changed all 23 source references and the optional numerical guide. The opening question for each work was which distinction a reader might lose on encountering a new case. For example, a larger lateralized signal may reflect changes in the distractor, a classifier may exploit scanner identity, and two fitted models can agree on observed choices while disagreeing about the next update. Those failures determined what to restore. A chapter count alone cannot show whether a reader can resolve them.

The [allocation comparison](depth-allocation-2026-12-27.md) records lengths separately. The [earlier source review](source-review-2026-12-27.md) is a snapshot of the preceding revision. The [local checks](depth-2026-12-27/validation.md) concern traceability and numerical implementation. The questions below are editorial checks. They were not given to a model as a scored assessment.

## Evidence and limits

Eighteen supplied English Markdown texts match the file digests in the preceding review. This establishes continuity with those files, including their OCR or conversion defects. Edition qualifications remain where front matter was missing or multiple drafts were concatenated. For Klingberg the supplied text is an English translation. Five other works were checked in the [original online teaching materials](depth-2026-12-27/online-sources.md). The fixed release and author-linked PDF can be distinguished from the three evolving sites. Their documentation could have changed since the original extraction.

The structural maps account for the argument by chapter, part or course group. They draw on contents lists and chapter headings. The evidence paragraphs identify the narrower passages actually examined in this pass. The review checked contrasts, derivations, boundary cases and relevant closing discussions. It did not reread every page, inspect every figure, verify every inherited sentence or independently reproduce the source authors’ experiments. Introductory material and appendices enter a map only when they alter the scope or interpretation of an argument. Back matter and lists of citations serve as locators.

The [window ledger](depth-2026-12-27/reading-ledger.json) records 1,113 requested windows in 143 documents, including two Python files. Nine returned no text after cleaning. In 817 windows only part of the normalized text was returned. The [reading report](depth-2026-12-27/reading-report.json) records 156,826 estimated input tokens and 9,268 distinct source line positions in the requested intervals. It counts 360 additional visits to line positions. The 76 repeat entries record a question and the reason for inspecting an overlapping interval. Several retrieved a different part of a long paragraph. These totals count the windows delivered by the extraction step, including irrelevant text, captions, code and clipped material. A line touched by a window can contain many unread words. The coverage fractions cannot be interpreted as proportions of the works understood or transcribed.

Each source consists of its listed documents in order, without intervening lines. Line intervals are one-based and inclusive. HTML extraction uses the article, main region or body, removes navigation and decorative elements, and records nonempty headings, paragraphs, list items, preformatted text and cells while skipping container entries with nested paragraphs, lists or cells. The PDF has a page marker followed by nonempty extracted lines. Markdown and Python retain their physical line numbers. Each document has its own digest. Online materials also have the digest of the retrieved original.

For each window, trim the selected lines, apply the bookrefs PDF, reStructuredText and blank-line filters to prose, collapse whitespace and take the zero-based, end-exclusive character interval. The digest in a read refers to that returned string. Searches for headings, metadata, source names and positions do not enter the estimates. No recorded source interval intersects the preceding review under the same document key. Source passages can still restate earlier ideas. Each work has at least two substantive new windows. Expenditure was compared with four times the upper end of the corresponding earlier editorial body range. No alert arose. That comparison is an accounting check only.

A [separate source check](depth-2026-12-27/source-cross-check.json) revisited selected claims in 22 works. It follows the units in the fly example, the null distribution in the recall exercise, the sensory control for lateralized attention, the consequence of the next action in a maze and the regional comparisons needed for a dissociation. These checks used the same editions, including the earlier capture of Appendix H in Andy’s Brain Book. They leave the reading-window totals above unchanged.

## Decisions by work

### Sian Beilock — How the Body Knows Its Mind: The Surprising Power of the Physical Environment to Influence How You Think and Feel (2017 Atria paperback, copyright 2015)

[Reference](../references/reference-beilock-body-knows-mind.md) · 26 windows · 4516 estimated input tokens

**Scope.** Chs 1 and 8 separate incidental affect and social judgments. Chs 2–5 address action-specific development, learning, spatial hints and gesture. Chs 6–7 compare inferred action and shared affect. Chs 9–11 distinguish exertion, regulation and surroundings. Biographies, treatment suggestions and speculative extrapolations are omitted.

Several examples named the intervention without specifying what changed. The natural-view warning missed the housing assignment constraint and the matched walk comparison. The handshake count depends on what defines an outcome. Experience grasping a toy changes what an infant notices in someone else’s reach. The two walks and the picture comparison distinguish an exercise-only account from a setting effect.

**Check.** If four hand pairings are exhaustive, what exactly changes when a fifth secret handshake is invented?

**Passages.** Ch 2, sticky mittens and visual cliff. Ch 3, Counting Handshakes. Ch 4, moving-dot convergence. Ch 5, molecular structure. Chs 6–7, hockey broadcast and Niedenthal’s expression shift. Chs 9–11, treadmill visits, wait-list retreat and Ann Arbor routes.

**Limits.** The comparison of surroundings leaves several exposures bundled. The later replication notes were retained without fresh appraisal.

### Sian Beilock — Choke: What the Secrets of the Brain Reveal About Getting It Right When You Have To (Free Press, 2010 jacket notice, exact edition unverified)

[Reference](../references/reference-beilock-choke.md) · 27 windows · 4938 estimated input tokens

**Scope.** Ch 1 and Chs 4–6 cover strategy under evaluation and the scope of writing effects. Chs 2–3 link opportunity and fixation. Chs 7–8 separate strategy from execution. Ch 9 combines these demands in speech. The opening and Roma epilogue illustrate pressure, without a separate test. Sports biographies and enhancement claims remain compressed.

The warning about excessive control omitted a problem where the costly strategy stays correct. The writing comparison lacked its control and the teaching caveat lacked the timing of interference. The same correct quantity can conceal needless persistence. The writing study compares private reflection with waiting, and describing an expert stroke can affect the next attempt. The workplace example distinguishes suppression from maintaining a target.

**Check.** If both water-jar solutions give 20, what measurement could reveal the cost of a well-maintained rule?

**Passages.** Ch 1, opening mod-math conditions. Ch 2, youth-sport cutoff. Ch 3, Luchins jars, p. 71. Ch 4, test framing. Chs 5–6, written intermediate results and Writing Can Do Wonders. Chs 7–8, When Paying Attention Is a Good Thing and Anderson–Flegal. Ch 9, Wegner and the Trier task.

**Limits.** Arithmetic is reconstructed from the printed capacities. The laboratory percentages belong to that comparison. The exact Free Press printing and current intervention effectiveness remain outside verification.

### Matthew Brett et al. — Nipraxis: Introduction to Practical Neuroimaging in Python (online teaching text)

[Reference](../references/reference-brett-nipraxis.md) · 70 windows · 8727 estimated input tokens

[Original contents or edition record](https://textbook.nipraxis.org/intro.html) · [Individual pages and release files](depth-2026-12-27/online-sources.md)

**Scope.** All seven source groups mapped to six analysis sections. The problem (1) and tools (7) supply the reproducibility argument. Images and code (14) and array notes (11) support shape and tolerance checks. Working reproducibly (7) supplies a failing test. Detecting activation (15) and spatial processing (12) supply the numerical examples. Installation, routine plotting and generic language exercises are condensed.

The previous module reversed the first reshape, hid the later transpose, conflated two outside-mask artifacts and omitted between-volume timing, nested-model reasoning and an actual failing test. The reader can trace a 173-volume run through exclusion, masking, contrast and family size. A check on incompatible displayed grid intervals is separated from the lesson. A known translation supplies a direction test, and interleaved slices show where interpolation ends.

**Check.** Why could a border stay white after masking even though the model never fitted those voxels, and would changing the multiplicity threshold solve it?

**Passages.** Online groups and lesson slugs. the_problem, to_code, using_jupyter, voxels_by_time, subtract_means, allclose, on_testing (3,3 assertion), non_tr_onsets (time grid and HRF), regress_one_voxel, hypothesis_tests, whole_image_statistics (169 × 21,604 after transpose), bonferroni_correction, slice_timing, optimizing_space and dipy_registration.

**Limits.** The English HTML lesson bodies include rendered code and output. Static comparison, arithmetic and array shapes were checked. Neither the external data nor the software pipeline was run. An apparent unit mismatch is documented conditionally. The older converted collection is not certified identical.

### John H. Byrne, Anthony Wright et al. — Neuroscience Online: An Electronic Textbook for the Neurosciences (online edition)

[Reference](../references/reference-byrne-neuroscience-online.md) · 70 windows · 8430 estimated input tokens

[Original contents or edition record](https://nba.uth.tmc.edu/neuroscience/m/) · [Individual pages and release files](depth-2026-12-27/online-sources.md)

**Scope.** S1 introduction and 1–3 frame impulses. Chs 6–9 and 13 contribute summation, plasticity, compartment and receptor distinctions. S1 4–5, 10–12 and 14–15 remain peripheral molecular detail. S2 1–5 map body and modality, 6–8 use the localization contrast in 7, 9 gives odor coding, 10–11 link stabilization via 10, 12–15 compare sound and vision. S3 1–5, 7–8 separate force, selection, recalibration and gaze. Ch 6 clinical survey omitted. S4 1–4 represented through 3–4 on feedback, 5–11 retain cognition and measurement, 12 omitted. Ranges are organizational, not claims that each body was read.

S2 was practically absent. The motor section did not distinguish selection from force or recalibration. A probabilistic classifier was treated as if improvement proved an implicit strategy. Reversing pulley load while preserving movement direction, changing magnification while retaining the reflex, comparing frequency maps with localization, and changing the left-hand matching probe all expose different ambiguities.

**Check.** If the compensatory eye movement still occurs, what observation would distinguish intact reflex generation from failed learning of a new visual gain?

**Passages.** Official index and chapter pages. S1 §§1.2, 2.9, 3.3, 6.4–6.5, 7.4, 8.5, 9.1, 13.9. S2 §§2.3, 2.5, 4.6, 5.4, 5.8, 7.5, 9.4, 10.2, 12.4, 13.1, 14.5, 15.1–15.2. S3 §§1.12, 2.3, Figures 3.7–3.8, 4.8–4.9, 5.8–5.10 and §§7.10, 8.3–8.4. S4 §§3.6, 4.5, 5.6, 6.6, Figure 7.10, Figure 8.5, Figure 9.12, Ch 10 aging list and §§11.3, 11.5.

**Limits.** English mobile text of the original UTHealth site. The online index supports the four-section count and the separate introduction. Selected chapter prose and captions were reviewed. Interactive animations, quiz answers, clinical conclusions and identity with a historical converted copy were not validated.

### Carl F. Craver — Explaining the Brain: Mechanisms and the Mosaic Unity of Neuroscience (OUP, 2007)

[Reference](../references/reference-craver-explaining-brain.md) · 37 windows · 4217 estimated input tokens

**Scope.** Chs 1–3 compare criteria of explanation, derivation and manipulation. Ch 4 separates sketch, support, organization and component evidence. Chs 5–6 distinguish local nesting from a hierarchy of kinds and test contrasts at multiple levels. Ch 7 integrates constraints. Extended philosophical debates and experimental procedures stay compressed.

The account could identify a how-possibly sketch but lacked a way to choose the right contrast among nested descriptions, a concrete invalid level generalization and the failure of the converse stimulation test. A reader can test the scarlet, red and colored alternatives, specify which activity belongs to a hippocampal explanation, and explain why both an increase and a decrease can be compensated. Spatial fit and multilevel support have separate roles.

**Check.** If changing shades within red has no effect on pecking, what additional comparison is needed before red can be called the relevant property?

**Passages.** Ch 1 §5, epicycles. Ch 2 §5, flagpole. Ch 3 §5, manipulation, explanatory depth and stochastic relations. Ch 4 §§5 and 8.2.2. Ch 5 pp. 192–193, Figures 5.7–5.8. Ch 6 pp. 207–210, paper color and freezing. Ch 7 pp. 248 and 263–267, esp. §4.2.3.

**Limits.** The argument is Craver’s 2007 account. The conceptual switch-point examples do not supply an estimator. Two late probes reached the bibliography and supply no substantive mechanism evidence.

### Peter Dayan & L. F. Abbott — Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems (December 2000 drafts)

[Reference](../references/reference-dayan-abbott-theoretical-neuroscience.md) · 49 windows · 5759 estimated input tokens

**Scope.** Chs 1–4 separate spike statistics, input transformations, estimation and information. Chs 5–7 connect conductance, geometry and network modes. Chs 8–10 distinguish stabilization, credit assignment and latent inference. The mathematical appendix and dated exercises support notation and comparisons. Bare exercise headings 11–12 are not substantive chapters. Derivations and kinetics remain selective.

The equations were present but their failure conditions and discriminating calculations were thin. The exercises had unresolved references and a misleading pair of trailing headings. A near-zero linear estimate can hide a doubled-frequency response. Two extrapolations give the H1 information rate. Exact policy values give nonzero action-specific prediction errors. The hard-clustering limit and the failure of premature saturation are explicit.

**Check.** How can a critic with the correct value at the start of the maze still emit a reliably positive error on left turns?

**Passages.** §1.4 Figures 1.14–15, §2.5 Figure 2.24, §3.3 Figure 3.7, §4.3 Figure 4.7, §§5.2 and 6.3 Figure 6.13, §7.4 Eq. 7.27, §8.3 Figure 8.3, §9.4 Eq. 9.23, §10.3 mixture and factor models plus ICA. February exercises Chs 3–4 and bare closing headings.

**Limits.** Supplied 2000 drafts only. Arithmetic and limiting cases are reconstructions from intact prose and legible terms. Incomplete exercise references, malformed display tables and original simulation outputs have not been repaired or rerun.

### Stanislas Dehaene — Consciousness and the Brain: Deciphering How the Brain Codes Our Thoughts (Viking, 2014)

[Reference](../references/reference-dehaene-consciousness-brain.md) · 17 windows · 3256 estimated input tokens

**Scope.** The introduction sets the question of access. Chs 1–2 establish report and priming contrasts. Chs 3–5 connect sequencing, temporal signatures and workspace dynamics. Ch 6 distinguishes state and response evidence. Ch 7 tests transfer to infants, other species and machines. Historical anecdotes and intervention proposals carry no independent rule here.

The account listed signatures and controls but left unclear why a predictive difference can precede the target, why semantic transfer needs two controls and how to distinguish internal monitoring from item difficulty. Different tests now isolate shape matching, learned item-response pairs, the routing of a computed value, preconditions of access and post-choice confidence. An infant result shows why a fixed adult latency test can fail.

**Check.** Would more withdrawals on harder stimuli suffice, or do withdrawn decisions have to be less accurate at the same stimulus before feedback?

**Passages.** Ch 1, Primacy of the Subjective. Ch 2, Unconscious Arithmetic. Ch 3, The Human Turing Machine. Ch 4, The Tipping Point and Its Precursors. Ch 5, Simulating a Conscious Ignition. Ch 6, Detecting Spontaneous Thought. Ch 7, Figure 35 and Self-Conscious Monkeys?

**Limits.** The infant and animal examples rely on indirect contrasts. The book’s 2014 interpretation and the existing later-evidence section remain distinct. No clinical inference or new adjudication of competing theories.

### Stanislas Dehaene — How We Learn: Why Brains Learn Better Than Any Machine … for Now (Viking, 2020)

[Reference](../references/reference-dehaene-how-we-learn.md) · 36 windows · 6128 estimated input tokens

**Scope.** Part I (Chs 1–2) links search constraints to testing hypotheses. Part II (Chs 3–6) covers infant expectations, organized development, selective change and cultural reuse. Part III (Chs 7–10) distinguishes selection, engagement, informative error and consolidation. The closing recommendations are integrated with these comparisons. Historical machine rankings, nutrition prescriptions and broad policy claims are omitted.

Four pillars and seven definitions were present, but competing cues, the cost of exhaustive demonstration and the distinction between a faster procedure and a newly discovered rule lacked worked comparisons. The connection between reusing a detector and restricting search, the mechanics of forward blocking, alternative readings of an arithmetic error and learning from a teacher’s apparent completeness can be reconstructed.

**Check.** Why could a teacher who has successfully shown one feature reduce subsequent discovery, and which outcome would reveal that cost?

**Passages.** Chs 1–2, restricting search and the silent dog. Ch 3, The Intuition of Probabilities. Chs 4–6, Language Highways, a sensitive period and longitudinal print selectivity. Ch 7, Mary and Gregory. Ch 8, Schulz’s toy. Ch 9, light and bell. Ch 10, Born’s shortcut. Conclusion, Thirteen Take-Home Messages.

**Limits.** The claims retain the 2020 edition’s examples and evidential limits. This pass does not establish the comparative abilities of present-day AI, an individual’s learning needs or a universal timetable.

### Stanislas Dehaene — The Number Sense: How the Mind Creates Mathematics (OUP, 1997, supplied 1999 paperback)

[Reference](../references/reference-dehaene-number-sense.md) · 22 windows · 3556 estimated input tokens

**Scope.** Part I (Chs 1–3) compares approximate responses, small sets and automatic symbolic access. Part II (Chs 4–6) follows place value, arithmetic competition and specialized calculation. Part III (Chs 7–9) joins dissociations and imaging to the status of formal arithmetic. Catalogues of notation, biographical rankings and broken numerical layouts are omitted.

Magnitude, symbolic format and fact retrieval were named, but two correct representations of 25, the response-time signature of calendar reconstruction and the book’s own weak imaging contrast were missing. A correct count can hide a failure to exploit base ten. The reference separates competing operations from adjacent table entries and preserved verbal sequences from calculation. The parietal comparison now includes the author’s difficulty and timing caveats.

**Check.** How could two people both construct 25 correctly while only one gives evidence of using place value?

**Passages.** Ch 1, Figure 1.3. Ch 2, two and three in varying displays. Ch 3, Henik and Tzelgov. Ch 4, 503 and the tens-bar comparison. Ch 5, competitors of seven times six. Ch 6, calendar calculation p. 170. Ch 7, Mr. M. Ch 8, comparison versus multiplication and Mrs. B. Ch 9, successor axioms and notation p. 247.

**Limits.** Original English edition only. The damaged Mental Bugs layout, superscripts and digit sizes were not reconstructed. Comparisons use intact prose. The recollection of the cases is the author’s.

### Stanislas Dehaene — Reading in the Brain: The Science and Evolution of a Human Invention (Viking, 2009)

[Reference](../references/reference-dehaene-reading-brain.md) · 25 windows · 4750 estimated input tokens

**Scope.** The opening paradox is resolved through Chs 1–3 on recognition, convergence and a proposed code. Ch 4 considers the history of signs. Chs 5–7 test acquisition, difficulty and mirror invariance. Ch 8 and the conclusion distinguish recycling from a broader account of transmission. Clinical proposals, historical catalogues and damaged glyphs are excluded.

The existing account missed the reversal across successive word lists, the difference between local and absolute performance across scripts and the status of bigram cells in the 2009 model. It now explains why an early vocabulary advantage can hide later interference, distinguishes within-language controls from raw accuracy and gives a specific visual convergence comparison separate from the hypothesis of bigram units.

**Check.** If a learner recognizes more of the first list after one day, what happens to access to those words after the next list and without fresh exposure?

**Passages.** Ch 1, Every Word Is a Tree. Ch 2, Position Invariance and Japanese and Its Two Scripts. Ch 3, Bigram Neurons. Ch 4, Figure 4.2 and the character for horse. Ch 5, ski and McCandliss. Ch 6, Paulesu and the subsequent Chinese report. Ch 7, Breaking the Mirror. Ch 8, primate objection and Conclusion.

**Limits.** The 2009 account is kept distinct from later selected checks. Missing images of characters or reversed strings remain unverified. The comparison across alphabets is historical and carries no individual assessment rule.

### Alex Fornito, Andrew Zalesky & Edward T. Bullmore — Fundamentals of Brain Network Analysis (2016)

[Reference](../references/reference-fornito-brain-network-analysis.md) · 56 windows · 8221 estimated input tokens

**Scope.** Chs 1–3 establish topology, recording scale and matrix construction. Chs 4–6 separate degree, removal effects, components and cores. Chs 7–9 distinguish communication, costs, clustering and modularity. Chs 10–11 cover constraints, error control and prediction. The acquisition and software catalogues remain selective. The previous exclusion of matrix visualization and multivariate inference is reversed where those choices affect interpretation.

The old worked audit treated modularity as a ratio, overgeneralized fragmentation to efficiency, and dropped multivariate validation as tooling. It did not show why component-level rejection cannot license an edge claim. The normalized difference defining Q, reciprocal distances, search probability, recursive k-core and NBS maxima now change concrete decisions. Selection for a classifier stays inside training. Parcel-size bias can be shared across modalities.

**Check.** If a component survives a network-based permutation test, can its single bridging edge be named individually, and would a classifier using it answer that question?

**Passages.** §1.1.2, §§2.2.2–2.3.3, Figure 3.3, §§4.1.3, 4.2.3, 5.1.4, 6.1.2 and 6.2.2. Eq. 7.5 and §§7.3–7.4. §§8.2.2 and 8.3.2, Eqs. 9.1–9.2 and following normalization, §9.3.3 and Figure 9.13. §10.3 HQS. Figure 11.4 and §11.3.1.

**Limits.** The text supports the inferential distinctions. Corrupted table cells, threshold signs and graphical details are not treated as executable procedures. No empirical network or classifier was rerun.

### Birte U. Forstmann & Brandon M. Turner, eds. — An Introduction to Model-Based Cognitive Neuroscience (2nd ed., 2024)

[Reference](../references/reference-forstmann-model-based-cogneuro.md) · 82 windows · 12444 estimated input tokens

**Scope.** Chs 1–3 cover links, representation geometry and model-based fMRI. Chs 4–6 separate diffusion, inferred stages and spiking constraints. Chs 7–10 connect spatial resolution, electrophysiology, joint models and a rotation test. Chs 11–14 cover working memory, free recall, neuroeconomics and control. Equipment construction, full numerical routines and exercise solutions remain compressed.

Nine contributions had been compressed or excluded under presumed overlap, and the closing rules made the drift and bias interpretations too categorical. The reference restores the comparisons between a sixth EEG bump and a variable stage, neural and vascular interpretations of laminar timing, crossed rotation links and selective removal. In the recall exercise, an intact score can beat many permutations and still lie in the middle of the distribution.

**Check.** Does a better recall fit show event-specific reinstatement if trial-swapping the neural series preserves the improvement?

**Passages.** Ch 1 §1.1. Ch 2 §§9–10. Ch 3 §§2–4 and exercises. Ch 4 §§4, 8–9. Ch 5 Figures 2–4. Ch 6 §2 and Eq. 1. Ch 7 §§2–4. Ch 8 §§4–6. Ch 9 §§5–6 and Figure 5. Ch 10 Eq. 2 and Figures 3–4. Ch 11 §§2.1–2.4. Ch 12 Exercise 2, including the twenty trial permutations. Ch 13 Eqs. 1–3, 7–8. Ch 14 §3.2 Figure 3.

**Limits.** Second edition chapter arguments only. Unreadable figure elements were excluded. Exercise contrasts have been traced to the printed accounts, without rerunning the original data or inferring current software behavior.

### Miguel A. Hernán & James M. Robins — Causal Inference: What If (February 21, 2020)

[Reference](../references/reference-hernan-robins-causal-inference.md) · 75 windows · 9988 estimated input tokens

**Scope.** Part I (Chs 1–3, 4–5, 6–9, 10) covers population comparisons, modification versus co-intervention, causal paths, selection, proxies and uncertainty. Part II (Chs 11–13, 14–16, 17–18) covers smoothing, weighting, standardization, nested and instrumental models, survival and nuisance fitting. Part III (Chs 19–22) follows strategies, feedback, g-methods and emulation. Full data, code programs and proofs stay outside the module.

A correct longitudinal formula did not show why common baseline weights work for one comparison and fail for an intermediate state. Other weak points included selected strata without bias, the actual g-estimation search, structural survival models and who receives early events. Worked arithmetic reconstructs both standardized means and both weighting schemes. Another example exposes an eight-unit conditional difference alongside equal regime averages. Named contrasts separate identification, modeling, matching targets, latent compliance types and entry into a grace period.

**Check.** Why should both arms receive the same covariate distribution in Table 2.2 while doing so in Table 21.1 gives an eight-unit discrepancy instead of equal strategy means?

**Passages.** Chs 1–5, Tables 2.2 and 4.1, §§3.5 and 5.1. §§6.6, 7.4, 8.6, 9.3 and 10.4. Figure 11.3 and Figure 12.1. §§13.4, 14.5, 15.4, 16.4, 17.2, 17.6 and 18.4. §§19.2 and 20.3, Table 21.1 and printed arithmetic, §§21.3 and 21.5, §22.4 and Fine Point 22.1.

**Limits.** The 2020 worked examples are pedagogical and the arithmetic is reconstructed. Interleaved OCR tables and marginal notes preclude relying on the printed formulas alone. The original datasets and software programs have not been reanalyzed. No clinical recommendation.

### Andrew Jahn — Andy’s Brain Book (online tutorials, 1.0 documentation)

[Reference](../references/reference-jahn-brain-book.md) · 129 windows · 15008 estimated input tokens

[Original contents or edition record](https://andysbrainbook.readthedocs.io/en/latest/) · [Individual pages and release files](depth-2026-12-27/online-sources.md)

**Scope.** The live sidebar has 31 named groups. The full group-to-role map is in the depth review. FSL, AFNI and SPM enter by analysis level. Timing, FIR, modulation, surface and voxel measures, ASL, diffusion, connectivity, machine learning, site harmonization and meta-analysis each supply distinct questions. Installation, scripting, general statistics and viewer operations are condensed or omitted where they do not change the inference.

CONN and GingerALE were names in one bullet. A mask defined by an omnibus statistic was treated as automatically independent, a cross-run block as only same-condition cells, and a scanner effect as absent from the transfer problem. An older nested-page count looked like a chapter count. The model now distinguishes a canonical coefficient, a time course and a trial-wise slope. The site simulation shows why holding out people can leave scanners shared. The dissociation example identifies the within-region tests missing from the tutorial summary. An RSA block, package-specific analysis levels, streamlines, correlations, morphometry and convergence of foci each support different inferences.

**Check.** How can a classifier score AUC 0.809 under cross-validation after all genuine class signal is removed, and what transfer claim remains untested?

**Passages.** FSL Tutorials 3–5, 7–8 and Appendices A, H (criteria and Figure 5) and I. AFNI 7, SPM 8, Mixed Gambles mean-centering warning, FIR AFNI 1. ML Introduction and 1, 5, 7–9. Scanner Harmonization Block 3, When ComBat Fails and Site Effects in Machine Learning. CONN 6–8, MRtrix 7–8, TBSS 6, FreeSurfer 6 and 8, CAT12 4, ASL Techniques, BIDS, MRIQC and GingerALE 1.

**Limits.** Live English 1.0 documentation, including the separately authored harmonization course. The earlier 265-page RST collection was unavailable for line-by-line comparison. The 31 navigation groups are not chapters. Simulation values are reported by the contributors, not rerun. Some tutorial pages are explicitly unfinished. No software-default or clinical claim is updated.

**Mapping the 31 live navigation groups.** Counting topics rather than pages avoids confusing a short prerequisite or a set of nested installation instructions with a chapter of a monograph.

| Named sidebar groups | Count | Editorial decision |
| --- | ---: | --- |
| Install, Unix for Neuroimagers, Using the Supercomputer, Matlab for Neuroimagers, Python for Neuroimagers, Introduction to Neurodesk | 6 | Environment and language prerequisites. Omit machine-specific commands and setup. |
| fMRI Short Course with FSL, AFNI, SPM, E-Prime, fMRI Concepts | 5 | Retain the design, event table and differing meanings of analysis level. Omit stimulus-interface walkthroughs. |
| Parametric Modulation, Finite Impulse Response (FIR) Models, ASL Analysis | 3 | Distinguish an amount at decision time, an estimated series of delays and a perfusion readout. |
| Image Visualization with MRIcroGL, Advanced Normalization Tools (ANTs), Slicer, ITK-Snap, Frequently Asked Questions | 5 | Retain alignment, segmentation and selection checks. Omit viewer controls, installation and ancillary troubleshooting. |
| FreeSurfer, CAT12 | 2 | Compare surfaces and voxel summaries. Retain the intracranial-volume question. |
| Functional Connectivity with the CONN Toolbox, Introduction to the Human Connectome Project (HCP), Diffusion Analysis with MRtrix, Tract-Based Spatial Statistics (TBSS), Statistics | 5 | Keep the unit of an edge distinct from a local diffusion value and a temporal model. The Statistics group introduces GIMME. No HCP data retrieval. |
| Open Science, Scanner Harmonization, Statistics for Neuroimagers, Machine Learning for Neuroimagers, Meta-Analysis for fMRI | 5 | Keep the quality, site-transfer, decoding and convergence comparisons. Omit introductory arithmetic and command listings. |

The harmonization material is attributed on its overview page to Nicolás Nieto, Johanna Bayer, Gaurav Bhalerao, Emma Prevot and Jacob Turnbull. It was checked on the live site. It may postdate the earlier RST compilation.

### Steven J. Luck & Emily S. Kappenman, eds. — The Oxford Handbook of Event-Related Potential Components (OUP, copyright 2012)

[Reference](../references/reference-kappenman-luck-erp-components.md) · 54 windows · 6291 estimated input tokens

**Scope.** Part I (1–3) distinguishes component definitions, phase and single-trial timing. Part II (4–10) goes from input controls to face, change, target, anticipation, motor and error contrasts. Part III (11–16) covers selective attention, lateralization, storage, retrieval, language and appraisal. Part IV (17–22) tests developmental, aging, group and cross-species comparisons. Tables of recording settings and clinical applications are omitted.

A list of component names omitted the independent attention experiment in Ch 11 and often supplied the final label without the contrast. Treating the N2pc as a unitary measure obscured a distractor contribution with the same apparent sign. A standard with no response requirement isolates attention. The lateralized comparison follows the same red line across two roles because its luminance match reduced the early sensory difference. The opposite-polarity effects add in the ordinary target-relative difference. Reference loads distinguish storage and exclusion. Later chapters specify what comparison populations and follow-up can establish.

**Check.** How could an unchanged target response yield a larger contralateral negativity when the distractor moves from the midline to the opposite side?

**Passages.** Ch 1 on error timing. Figures 2.1, 3.2 and 4.1. Ch 5 front-view face/car control. Figures 6.1, 7.1, 8.1, Ch 9 Eq. 2, Figures 10.1, 10.11, 11.1 and 12.17, including the early sensory comparison for the lateral line. Ch 13 two and four red items, Ch 14 conceptual priming, Figure 15.1, Ch 16 reappraisal. Chs 17–18 conclusions, Ch 19 MMN specificity, Ch 20 target P3, Ch 21 prognosis and Ch 22 criteria for homology.

**Limits.** Supplied English conversion has split columns, broken words and incomplete figure images. Checks use legible prose and captions. The interpretations concern the volume’s evidence. No clinical validation is inferred.

### Torkel Klingberg — The Overflowing Brain: Information Overload and the Limits of Working Memory (OUP, 2009, English translation by Neil Betteridge)

[Reference](../references/reference-klingberg-overflowing-brain.md) · 35 windows · 6571 estimated input tokens

**Scope.** Chs 1–3 trace distraction, attention and span. Chs 4–6 test maintenance, supply and entry. Ch 7 asks about origin. Chs 8–10 separate plasticity, attention difficulties and training. Chs 11–13 compare lifestyle, games and population trends. Chs 14–15 return to costs, control and flow. Clinical procedures and enhancement prescriptions are outside scope.

The original runner example omitted the duration asymmetry. Filtering and competing developmental models were compressed into a common resource account. The reader can distinguish occupied capacity from target capacity, ask why faster transmission lost in one model and interpret the running-time code without inferring a general memory gain. An active game comparator can train a different task.

**Check.** What would 79 digits and six letters establish if practice time differs and the encoding rule breaks down?

**Passages.** Ch 3, prolonged number rehearsal. Ch 5, blood flow and rival developmental simulations. Ch 6, Vogel and McNab. Chs 7–9, Gould, intensity of use and attention. Ch 10, the runner and longitudinal imaging. Chs 11–15, Einstein Aging Study, game assignment, goal nesting, enhancement costs and flow.

**Limits.** The observations and design arguments belong to the book. No new trial synthesis, clinical reassessment or verification of the original experimental datasets was undertaken.

### Austin Lim — Open Neuroscience Initiative (first edition, 2021)

[Reference](../references/reference-lim-open-neuroscience.md) · 41 windows · 5493 estimated input tokens

[Original contents or edition record](https://www.austinlim.com/download) · [Individual pages and release files](depth-2026-12-27/online-sources.md)

**Scope.** Chs 1 and 6 retain design and measurement. Chs 2–5 now follow signal direction, conduction, refractory timing and receptors. Chs 7–10 connect vision, physical and chemical sensation to feedback during movement. Chs 11–15 each supply a paired readout. Ch 16 contributes its opening validity framework only. Clinical applications and procedures are excluded.

Chs 2–5 and 7–10 had effectively vanished. The higher-function chapters were titles and patient names. The S.M. line generalized selected observations to every possible experience of fear. The reader can separate conduction from firing rate, detection from resolution, pursuit from enjoyment, a sleep stage from cycle timing, and recognition from the output route used to report it. S.M. is scoped to the described situations.

**Check.** If an object presented in the left visual field goes unnamed, what would successful left-hand matching show about perception and access to speech?

**Passages.** First edition PDF. §§2.1, 3.3, 4.4–4.5, 5.3 and Figure 6.11 (PDF pp. 36, 64, 82, 84–85, 98–99, 120). Blind-spot sidebar p. 153, §8.3 pp. 178–181, §9.2 p. 201, §10.2 pp. 216 and 220, Figure 11.28 p. 259, §12.3 pp. 273–274, §13.1 p. 291, Figure 14.3 pp. 321–322, §15.3 pp. 344–345 and Ch 16 opening pp. 357–358.

**Limits.** Author-linked 2021 English PDF. The complete file is accessible. These are selected passages, with columns and captions checked in extracted page order. Historical examples are not clinical conclusions or current parameter estimates.

### Steven J. Luck — An Introduction to the Event-Related Potential Technique (first edition, 2005)

[Reference](../references/reference-luck-erp-technique.md) · 32 windows · 5660 estimated input tokens

**Scope.** Chs 1–2 cover field generation, controls and components. Chs 3–5 cover recording, time-locking, ocular events and filters. Chs 6–7 compare measurement with inverse inference. Ch 8 and the appendix cover event timing and electrical quantities. Device construction, catalogues and blanket acquisition settings are omitted.

The Hillyard and subtraction principles were present, but the visual-noise control making an N400 null informative, the exact rereference and the source of depth bias were missing. The lag-3 result is now compared with an equally disruptive perceptual manipulation. The mastoid derivation, amplitude versus power cutoffs, midpoint bias and compensating dipoles show how the measurement itself changes inference.

**Check.** Why does an unchanged N400 at a lag with poor reporting gain evidential weight when equally impaired behavior under visual noise reduces that N400?

**Passages.** Ch 1, Figure 1.4. Ch 2, Figure 2.5 and visual-noise control. Ch 3, average mastoids and aliasing. Ch 4, Figure 4.9. Ch 5, Figure 5.1. Ch 6, pp. 238–239 and Figure 6.3. Ch 7, BESA residual and minimum norm. Ch 8, Figure 8.2 and CRT timing. Electrical appendix pp. 335–336.

**Limits.** Verified first edition (2005) only. Historical display specifics stay dated. Bibliographic probes and broken waveform graphics supply no numerical evidence. No assertions about newer apparatus.

### Randall C. O’Reilly, Yuko Munakata, Michael J. Frank, Thomas E. Hazy and contributors — Computational Cognitive Neuroscience (fourth edition, v1.0.0, 2020)

[Reference](../references/reference-oreilly-comp-cog-neuro.md) · 48 windows · 7369 estimated input tokens

[Original contents or edition record](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/README.md) · [Individual pages and release files](depth-2026-12-27/online-sources.md)

**Scope.** All ten numbered chapters of v1.0.0. Ch 1 motivates independent model constraints. Chs 2–4 connect representation, dynamics and learning. Ch 5 organizes the modeled loops. Chs 6–10 each contribute a distinct comparison in perception, action, memory, language and control. Linked simulator exercises and later releases are excluded.

Despite its length, the module used a different version of the PVLV signal and circuit. It called the equilibrium a Bayesian optimum without its assumptions, glossed over two approximations in GeneRec and hid role supervision in the sentence model. The reader can tell when a cue evokes a response without training its own pathway, why second-order conditioning creates a problem, and when a phase difference approximates a gradient. The grammatical probe now distinguishes frequency-based prediction from context-sensitive revision.

**Check.** Can a cue-evoked burst train the very LV pathway that produced it, and what would the answer imply about second-order conditioning?

**Passages.** v1.0.0 Ch 1 Computational Approach and Emergent Phenomena. Ch 2 equilibrium and Bayesian appendix. Ch 3 distribution and feedback. Ch 4 Figure 4.11 and GeneRec appendix. Ch 5 motor and executive comparisons. Ch 6 Invariant Object Recognition. Ch 7 TD and Figure 7.8 PVLV paragraphs. Ch 8 recognition and priming. Ch 9 Figures 9.10–9.12 and online update. Ch 10 PBWM, SIR and Affective Influences.

**Limits.** The ten English Markdown chapter bodies were accessible. The two TD displays are inconsistent about discounting, now marked explicitly. No release substitution, live simulation, brain-wide dopamine claim or complete audit of all mathematical notation.

### Peggy Seriès, ed. — Computational Psychiatry: A Primer (MIT Press, 2020)

[Reference](../references/reference-series-computational-psychiatry.md) · 60 windows · 8690 estimated input tokens

**Scope.** Chs 1–3 connect developmental framing, model recovery and circuit hypotheses. Chs 4–5 restore control, transfer, utility and information. Chs 6–10 each retain a different research contrast. Ch 11 separates theoretical summaries from predictive use. Treatment recommendations and diagnostic assessment stay out of scope.

Cognitive control lacked a section. Valuation had a closing quotation without its reasoning. Several disorder sections collapsed competing parameter accounts into broad group labels. The toy task separates fixed and decreasing step sizes. Other examples distinguish learning structure from memorizing actions, belief updating from report noise, rate from reward sensitivity, volatility from unpredictable outcomes and acquisition from expression.

**Check.** Could a smaller response bias at a single training time distinguish slower learning from a smaller asymptotic reward scale?

**Passages.** §1.2 longitudinal prediction. §2.5.2 Eqs. 2.19–20. §3.3 delayed response. Figure 4.2 and §§4.2.4–4.3. §5.2 utility and information. Figures 6.2–6.4. §7.4 Figures 7.3 and 7.5. Figures 8.2–8.3. §§9.3–9.4, 10.3–10.4 and 11.2.

**Limits.** The 2020 authors’ interpretations remain group-level research claims. Broken equations and source tables were not silently completed. No clinical application, updated diagnostic performance or intervention effect is claimed.

### Peter Sterling — What Is Health? Allostasis and the Evolution of Human Design (MIT Press, copyright 2020)

[Reference](../references/reference-sterling-health-allostasis.md) · 16 windows · 2256 estimated input tokens

**Scope.** The introduction fixes the explanatory target. Chs 1–3 ask what an optimum is relative to, why local correction coexists with prediction and how priorities shift. Chs 4–5 contrast collective specialization with changes in opportunities. Chs 6–7 separate responsiveness, exposure history and social inference. Medical and institutional proposals retain explicit limits.

The nine principles and social argument were already substantial. The worked comparison did not bring out the consequential case of a preserved response range under costly high use. Figure 6.7 now distinguishes excursions from time spent at the extreme. A literal set point can coexist with prediction. A change in the resource used as denominator can reverse a claim about efficiency.

**Check.** Can unchanged response range during a short test exclude a cost of repeatedly occupying its upper end?

**Passages.** Introduction, Reverse Engineering. Ch 1, pp. 23–24. Ch 2, A Role for Feedback Regulation and Prediction versus Error Correction. Ch 3, Choosing a Behavior. Chs 4–5, community of experts and pp. 128–129. Ch 6, Figure 6.7 discussion pp. 154–155. Ch 7, Satisfaction Cannot Be Stored and p. 172.

**Limits.** The range comparison is a reconstruction of the author’s schematic. The social history and biochemical model are treated as proposals. There is no new clinical appraisal.

### Peter Sterling & Simon Laughlin — Principles of Neural Design (MIT Press, 2015)

[Reference](../references/reference-sterling-laughlin-neural-design.md) · 32 windows · 4584 estimated input tokens

**Scope.** The ten stated principles recur in Chs 1–4 on system design, scale and errors, Chs 5–7 on information, noise and energy, Chs 8–12 on visual coding from capture to readout, Chs 13–14 on wiring and retention, and Ch 15 on portability and limits. Detailed anatomy, molecular catalogues and illegible figure data are omitted.

The reference contained the principles and a contrast-code reconstruction. It lacked the quantitative gap between an ideal channel count and feasible transmission, and the scope of the cable cost comparison. The fly calculation compares the joint output of six terminals with 39 ideal channels and identifies the cost of splitting their shared signal. The fixed-length assumption in the cable estimate, opposite cost trends in a receptor, two kinds of action error and the limits of selective forgetting are explicit.

**Check.** What would have to be true of the inputs to 39 synapses before their nominal capacities could replace the observed parallel array?

**Passages.** Chs 1–4, Integrating across systems, conclusions, three transmission principles and Correcting errors. Chs 5–7, entropy bound, parallel array p. 135 and Figure 7.19. Chs 8–12, rod energy, R1–R6 and the array of 1,320 synapses before and after Figure 9.6, vestibular comparison, Figure 11.5 and Gabor filter. Chs 13–15, passive spread, Store only what is needed and pp. 440–441.

**Limits.** The reconstructions use the stated approximations. Broken superscripts, figure fragments and category-specific energy budgets have not been extrapolated to absolute population costs or a unique engineering optimum.

### Andrea Stocco — Explanatory Computational Models in Cognitive Neuroscience (January 24, 2023 draft)

[Reference](../references/reference-stocco-explanatory-models.md) · 66 windows · 8020 estimated input tokens

**Scope.** The introduction supplies the interpretation of fit. Part I Chs 1–3 cover planning, choices and retrieval. Part II Chs 4–5 cover hidden representations and associative networks. Ch 6 is a numbered outline with a substantive Elman paragraph and a vanishing-gradient warning. The race simulation, visual comparison and hippocampal application break off. Bare topic names stay explicitly incomplete.

A previous note treated the accumulation chapter as displaced by another book and summarized Part II mostly by name. The last takeaway overstated an anatomical mapping, and the pit comparison overstated what a backup says about risk. The draft’s own boundary coding, fan effect, retrieval–race mapping, XOR diagnosis, contrastive update, associative recall and limits of temporal context are now usable. The pit comparison separates risk from exploration and risk from transitions. Ties show why low temperature need not yield one certain choice. The title count reflects six chapter headings including an outline.

**Check.** Can two models predict the same choice frequencies from value differences while only one commits to a distribution of decision times?

**Passages.** Introduction, Inside a Model and fitting grid. Ch 1, Eqs. 8–10, Figures 12, 16, 18 and Table 4. Ch 2, Figures 19–23. Ch 3, Eqs. 25–28, Figure 31 and Connection to Accumulator Models. Ch 4, Figures 41, 45, 47–48. Ch 5, Figures 49 and 52–55. Ch 6, numbered outline before Bibliography.

**Limits.** January 2023 teaching draft. Fragmentary equations and unfinished examples remain marked. The reference does not complete them from another edition or assume a verified neural implementation.

### Computational demonstrations (support guide)

[Reference](../references/computational-demonstrations.md) · 8 windows · 1954 estimated input tokens

The guide draws on O’Reilly, Stocco, Forstmann and Turner, Brett and Jahn. Its additional primary evidence is the [model code](../demos/models.py) and [runner](../demos/run.py). It does not add another work to the collection.

**Scope.** The reward, accumulation and timing demonstrations reuse five books and add no title to the source count. The guide now follows the executable output of each demonstration, including the sensitivity comparison.

The equations and limiting cases were sound. A numerical reader could still conflate simultaneous changes in noise and trial count or use a conditional proportion as the unconditional rate. Concrete output comparisons explain a flat likelihood, two denominators for completion and the loss of precision before rank falls.

**Check.** Why does a wider boundary produce two reported upper-choice proportions even with the same number of upper crossings?

**Passages.** demos/models.py lines 6–25. demos/run.py lines 20–64, 65–118 and 121–163. Fresh local outputs from all three teaching examples.

**Limits.** Generated examples check implementation and interpretation of saved numbers. They do not re-evaluate the expert or reproduce a published empirical dataset.
