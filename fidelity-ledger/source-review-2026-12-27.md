# Source and argument review, 27 December 2026

This maintenance pass checked 23 English works against 23 existing references. The separate [demonstration guide](../references/computational-demonstrations.md) uses five of them. Its additional evidence is the repository’s teaching code. Earlier provenance, coverage and test records still describe their respective builds. This is a targeted review of arguments and source locations. It does not establish full coverage, new behavioral acceptance or a change in measured performance.

## How the checks were made

The review began with a question the reader might need to settle. It compared the proposed mechanism, a limiting condition and a case that could change the inference with the corresponding passage. The direct-statement check covered the opening, relevant explanation, worked comparison and downstream advice. Names remain where ownership, historical context or a competing account matters. Teaching examples, later qualifications and editorial tests are distinguished from reported results. Each entry records the result of that review and the reasons to keep or leave out detail. Earlier supplemental papers were outside the scope of this pass.

Eighteen supplied Markdown texts were available. Thirteen match prior SHA-256 records. For Stocco, Fornito and colleagues, Forstmann and Turner, Seriès, and Luck and Kappenman, identification rests on the supplied edition’s front matter and contents. A filename, metadata and opening-text search did not locate the other five original packages. The linked author, project or institution versions supply those checks. The live HTML sites may differ from the original build. The chapter labels below apply to the cited versions. No source text is bundled here.

The [reading ledger](review-2026-12-27/reading-ledger.json) records the selected evidence windows. The [reading report](review-2026-12-27/reading-report.json) aggregates the intervals by work, with a separate record for the teaching code. Coordinates are one-based and inclusive. For multi-page sites, concatenate the listed documents in order without separator lines. Each interval also has coordinates within its document. For these sites, coverage fractions use only the documents listed. They cannot describe the percentage of an entire site or book read.

Markdown chapters and Python use original line numbers. For HTML, use the article, main content or body, omit navigation, script, style, header, footer, sidebar and anchor decorations, then collapse whitespace within nonempty heading, paragraph, list item, code block and cell entries, skipping parent entries with nested paragraphs, list items or cells. PDF text uses one page marker followed by nonempty extracted lines per page. The document digest is for the line-addressable text. Online entries also include the retrieved file digest. Titles, chapter numbers and named examples are the stable locators when layout or extraction differs.

There were 258 recorded windows, of which 252 returned text and 6 were empty after cleaning. The empty probes supply no evidence. Token estimates count the cleaned slice returns with the bookrefs PDF, reStructuredText and blank-line filters, or plain text for Python. One repeated line records a direct Markdown check of the Figure 8.6 caption omitted by those filters. They measure the requested windows, including any irrelevant material, without claiming that every returned token was reviewed. Locator searches, metadata checks and redisplay of prior results are outside this count. The expenditure check uses each proposed body range’s upper endpoint. Every total also falls below four times its lower endpoint. Body ranges exclude headings, front matter and bibliography.

## Findings by reference

### Carl F. Craver — Explaining the Brain: Mechanisms and the Mosaic Unity of Neuroscience (OUP, 2007)

[`reference-craver-explaining-brain.md`](../references/reference-craver-explaining-brain.md) · Chs 2 and 4, voltage clamp and gating charge. Ch 7 §4.1 and bottom-up accommodation.

The gating-charge discussion distinguishes a by-product that every candidate must explain from evidence that would actually choose among them. Ch 7 works both ways. A lower-level account of potentiation leaves the role of the hippocampal map open, while the H.M. example can change how one partitions the capacity. Recast the opening as an evidential question, retaining ownership of mutual manipulability and the historical status of the proposed links. The bibliography located during the probe supplies no new evidence.

**3,450–5,350 body tokens.** The audit needs seven connected distinctions, including explanatory adequacy, intervention and constitution, levels and cross-field integration. A single gating case can test several of these. Shorten the history of rival philosophies.

### Peter Dayan & L. F. Abbott — Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems (December 2000 drafts)

[`reference-dayan-abbott-theoretical-neuroscience.md`](../references/reference-dayan-abbott-theoretical-neuroscience.md) · Ch 6, Rall equivalent cable. §9.2, Table 9.1 and inhibitory conditioning, blocking and overshadowing.

Read the cable reduction and conditioning arguments in the supplied drafts. The first comparison needs both membrane area and a segment-specific length scale. The second needs the training histories and a transfer comparison to separate zero from negative cue weight. Added those constraints directly to the cable and worked sections, keeping the numerical example a reconstruction. The Ch 1 bibliography only identified further reading. The final published text was not substituted.

**4,600–7,300 body tokens.** Ten technical chapters require equations, variable meanings, physiological assumptions and contrasting predictions. A controlled algebraic example is more useful than repeated derivations or a catalogue of simulations.

### Miguel A. Hernán & James M. Robins — Causal Inference: What If (February 21, 2020)

[`reference-hernan-robins-causal-inference.md`](../references/reference-hernan-robins-causal-inference.md) · Fine Point 12.2, checking positivity. Technical Point 21.2, the g-null paradox.

Checked the paired examples in Fine Point 12.2 against the weighting and standardization sections. The new diagnostic makes the support issue concrete without inviting a clinical decision. The existing g-null warning already separates incompatibility under a sharp null from appreciable bias in any particular data set. Kept that cautious account and the direct distinction between identification and estimation. A timing search also reached the bibliography and is excluded from the substantive check.

**5,000–7,900 body tokens.** Retain the dependencies among estimand, identification, estimation and follow-up across 22 chapters. Group adjacent methods but allow space for an empty-cell diagnostic, a worked standardization and changing treatment histories.

### Steven J. Luck — An Introduction to the Event-Related Potential Technique (first edition, 2005)

[`reference-luck-erp-technique.md`](../references/reference-luck-erp-technique.md) · Ch 4, Figures 4.2–4.3, latency variability and adjacent-response overlap. Amplifier discussion, impulse responses.

Checked the P3 and oscillation examples and the omitted-stimulus thought experiment. The variable-phase case extends the amplitude warning to a vanished average. The omission design fails when a missed event generates a new response. Rewrote both as measurement tests. The amplifier passage supports inspecting an impulse response, without turning first-edition equipment preferences into current settings. Preserved the existing caution about the source’s interpretation of a p-value.

**4,550–6,950 body tokens.** Eight chapters cover design, acquisition, processing, analysis and localization. Preserve causal links from each processing choice to distortion and one timed search comparison. Equipment shopping lists age quickly.

### Andrea Stocco — Explanatory Computational Models in Cognitive Neuroscience (January 24, 2023 draft)

[`reference-stocco-explanatory-models.md`](../references/reference-stocco-explanatory-models.md) · Introduction, Figure 1, Fitts’s law as theory and measure. Part I Ch 1, eligibility traces and Watkins’s Q(λ).

Checked the knight, the conditional mouse–touch example and the trace rule spanning Figure 15. The fitted slopes have meaning only if the device relation is adequate. The crossover and the warning about incomplete states are applications of the equations, not measured device advantages or a blanket claim that traces solve hidden-state problems. Replaced quoted introductions with the problem they solve, and retained the separately marked actor–critic correction. An empty line found between text and figure contributes no evidence.

**4,650–7,650 body tokens.** The mathematical account needs task features, parameter roles, contrasting learning updates and memory equations. Two familiar cases can carry the epistemic distinctions. Leave most feedforward and recurrent network mechanics to the network source.

### Alex Fornito, Andrew Zalesky & Edward T. Bullmore — Fundamentals of Brain Network Analysis (2016)

[`reference-fornito-brain-network-analysis.md`](../references/reference-fornito-brain-network-analysis.md) · Ch 9, modularity resolution. §10.2.1 and Figure 10.4, edge swaps. §11.1 and Figure 11.1, thresholds.

Verified the thresholds and densities in the surrounding prose, since the converted graph is damaged. The two distributions in Figure 11.1 illustrate a possibility, not a theorem about every pair of means. Rewrote the worked audit to ask whether the extra edges are actually unreliable. The swap example distinguishes a descriptive graph statistic from an excess against a null. Preserved the resolution caution without relying on the mangled two-column modularity equation.

**5,050–7,750 body tokens.** A defensible network comparison needs graph construction, path assumptions, community scale, edge randomization and inference at several levels. Retain a numerical density example and a valid swap instead of reproducing the full catalogue of graph metrics.

### Birte U. Forstmann & Brandon M. Turner, eds. — An Introduction to Model-Based Cognitive Neuroscience (2nd ed., 2024)

[`reference-forstmann-model-based-cogneuro.md`](../references/reference-forstmann-model-based-cogneuro.md) · Ch 3 §§4.1–4.2, regressor validity. Ch 4, contaminants. Ch 14, two-stage critique and p. 379.

Checked Man & O’Doherty’s value-only fit, Smith & Ratcliff’s contaminant comparison and the control chapter’s missing response times and uncertainty critique. The new sequence follows what each design actually observes. The criterion for a useful neural constraint is an excluded prediction, so the opening and decision rules no longer rank methods on a single scale. Reconciled the worked fitting advice with the conditional estimator guidance. The simulation checks are recommendations for the design, not results from new simulations.

**6,050–9,450 body tokens.** Allow space for competing links, diffusion parameters and distributions, spike-based constraints, control and recovery. Use the reinforcement-learning chapter for its model-checking contribution, leaving the RL algorithm catalogue elsewhere.

### Peggy Seriès, ed. — Computational Psychiatry: A Primer (MIT Press, 2020)

[`reference-series-computational-psychiatry.md`](../references/reference-series-computational-psychiatry.md) · §2.5, simulated data. §10.2.3, overlapping MRI cohorts. Figure 10.5 and Ch 11, measurement validity.

Compared the artificial-data checks with the Tourette classifier cohorts, the proposed habit-learning circuit and the closing reliability discussion. The same participants can support several analyses without supplying independent tests. The module now asks which data would test the circuit separately from the classifier and explicitly distinguishes recovery from stability. The 2020 hypothesis stays conditional. Removed an overgeneralized treatment claim from the example and retained the audited clinical-use boundaries. No clinical recommendation or current diagnostic performance is inferred.

**5,100–8,150 body tokens.** Keep distinct model families and fitting assumptions, plus disorder-specific examples that test identifiability, replication and validity. Compress symptom catalogues and omit treatment directions.

### Steven J. Luck & Emily S. Kappenman, eds. — The Oxford Handbook of Event-Related Potential Components (OUP, copyright 2012)

[`reference-kappenman-luck-erp-components.md`](../references/reference-kappenman-luck-erp-components.md) · Ch 1, overlap and isolating components by subtraction. Ch 15, discourse, Figure 15.10.

Read the Ch 1 P3/N400 and lateralized subtraction cautions alongside the story-context experiment in Ch 15. Brought both original traces back into the worked procedure. Added the unusually informative context reversal and kept its study attribution. The opening describes the mixture and the experimental contrast directly. Hardware and filtering stay with the complementary methods volume. The interpretation is bounded by the task and the assumptions of the subtraction. The title leaf credits Steven J. Luck and Emily S. Kappenman as editors. The authors of Ch 1 are listed in the opposite order. The contents (source lines 213–248) end with Ch 22 on p. 611 and the index on p. 627. Corrected the inherited count of 23 and identified Parts II and III as the sources of the component inventory.

**4,500–7,450 body tokens.** Keep the overlapping-source simulations, distinctions among definitions, representative component contrasts and limits across populations. One counterintuitive language example adds interpretive value without duplicating the methods textbook.

### Stanislas Dehaene — Consciousness and the Brain: Deciphering How the Brain Codes Our Thoughts (Viking, 2014)

[`reference-dehaene-consciousness-brain.md`](../references/reference-dehaene-consciousness-brain.md) · Ch 1, Figure 5. Ch 4, P3 delay during the attentional blink. Ch 6, “Conscious Novelty Detection.”

Compared the dual-task account with the P3 passage and the local/global tone sequence. Successful reports of both targets are compatible with delay under the proposed bottleneck. The same physical sound can play different roles, and active counting affects the late signal. Replaced author-led framing with the access problem while naming the GNW proposal. Retained the dated interpretation and the existing, separate later-evidence cautions. No inference about an individual’s experience follows from a waveform alone.

**3,600–5,800 body tokens.** The access distinction, proposed workspace, four signals, alternative interpretations and asymmetric negative inference require separate treatment. Keep a matched auditory contrast and chapter-specific qualifications, compress historical debates.

### Stanislas Dehaene — How We Learn: Why Brains Learn Better Than Any Machine … for Now (Viking, 2020)

[`reference-dehaene-how-we-learn.md`](../references/reference-dehaene-how-we-learn.md) · Ch 5, child-directed interaction. Ch 9, retrieval, eight study periods and the delayed translation cue. Ch 10, sleep cues and image locations.

The interaction passage distinguishes relevant engagement from exposure. The retrieval passages then supply an explicit time budget and a delayed test, plus a cue-before-answer manipulation. Used those examples to specify the learning question directly. The improvement under the combined schedule leaves its mediators unresolved. Left broad claims about lifelong bilingual effects outside the teaching argument. The nighttime example requires prior learning of locations. It tests selective retention.

**3,700–5,850 body tokens.** Ten chapters connect prior organization and plasticity to attention, prediction, correction and consolidation. Retain the fixed-time comparison and criteria for transfer. Avoid a catalogue of exercises or fixed prescriptions.

### Stanislas Dehaene — Reading in the Brain: The Science and Evolution of a Human Invention (Viking, 2009)

[`reference-dehaene-reading-brain.md`](../references/reference-dehaene-reading-brain.md) · Ch 1, invariant letter recognition and lexical access. Ch 7, Figure 7.4, mirror generalization.

Compared the reading pipeline with the wire-frame training conditions and figure caption. The unexpected recovery at a large rotation makes the invariant testable. The near-mirror geometry is material. The macaque result does not establish the developmental wiring of literacy. State the observation first, then mark the dorsal–ventral interaction as a proposed explanation. Retained the chapter and experiment attribution.

**3,750–5,950 body tokens.** The argument spans visual coding, script demands, reading acquisition, competing impairment accounts and a cross-case priming example. Preserve both a useful invariant and its failure case. Compress cultural extrapolations.

### Stanislas Dehaene — The Number Sense: How the Mind Creates Mathematics (OUP, 1997, supplied 1999 paperback)

[`reference-dehaene-number-sense.md`](../references/reference-dehaene-number-sense.md) · Ch 3, concentric circles and subitizing. Ch 7, split-brain comparisons, p. 182 and following.

Read the concentric-circle exception and the split-brain digit and dot comparisons. Added the conditions that distinguish spatial selection from a universal small-number limit and transfer from identification. The module now opens with the different tasks. Preserved Mr. N as a separate case and kept the later triple-code label distinct from the book’s own diagram. A damaged figure caption was not used for quantitative inference.

**3,800–6,050 body tokens.** Separate quantity, access to symbols, retrieval and procedure across nine chapters. Allocate room for controlled displays, impairment contrasts and cultural tools. The details of prodigies and imaging hardware are secondary.

### Peter Sterling & Simon Laughlin — Principles of Neural Design (MIT Press, 2015)

[`reference-sterling-laughlin-neural-design.md`](../references/reference-sterling-laughlin-neural-design.md) · Ch 8, source line 5316, high-acuity photoreceptors. Ch 12, lines 7529–7545, relay costs and information per spike.

The photoreceptor and relay passages use different denominators. Extra bandwidth in a high-acuity region supports a task even as efficiency declines. The LGN example distinguishes gating from timing improvement before divergence. State the trade-offs directly while retaining the chapter-specific estimate and scope. Did not reconstruct the damaged contact-count figure or promote local efficiencies to universal optima.

**5,750–8,650 body tokens.** Fifteen chapters and ten principles connect physical limits to coding, energy, wiring and learning. Keep the reconstructed equations, short cross-scale checks and fly contrast comparison. Omit detailed molecular catalogues.

### Peter Sterling — What Is Health? Allostasis and the Evolution of Human Design (MIT Press, copyright 2020)

[`reference-sterling-health-allostasis.md`](../references/reference-sterling-health-allostasis.md) · Ch 1, lines 782–790, allostery. Ch 2, lines 1219–1221, preparation for waking. Ch 3, lines 1731–1736, thermoregulation.

Read the before-waking and endothermy passages as illustrations of the source’s control model. Sequence can distinguish anticipatory preparation from correction, while different responses can leave different reserves despite a similar reading. Recast the person-level opening accordingly and retained the disagreement about homeostasis, the separate source correction and uncertainty about single-cell measurements. These are conceptual comparisons, with no treatment inference. A molecular change in conformation by itself supplies no test of anticipation.

**4,950–7,800 body tokens.** Keep the nine regulatory commitments, objections, demand–response case and separation of biological arguments from social proposals. A few coupled systems carry the reasoning. Exclude treatment directions.

### Sian Beilock — Choke: What the Secrets of the Brain Reveal About Getting It Right When You Have To (Free Press, 2010 jacket notice, exact edition unverified)

[`reference-beilock-choke.md`](../references/reference-beilock-choke.md) · Ch 1, modular arithmetic and shortcut trials. Chs 7–8, yips, “Just Do It!” and “Focus on the Goal.”

Verified the two arithmetic examples and the shortcut, the practiced putting comparison and the conditions of the cue manipulation. A higher final score can include a preexisting practice advantage. The text now separates the two comparisons and treats a whole-stroke word as distinct from an external aiming point. Retained the alternative explanation for involuntary movement. Anecdotes and historical sports rules do not support general intervention claims. The title and jacket identify Free Press and a 2010 notice. The edition leaf remains unverified.

**2,700–4,600 body tokens.** The account needs two pressure mechanisms, a strategy-sensitive worked example, different effects of pausing and the skill-stage exception. Detailed sports biographies and unsupported general prescriptions add little.

### Sian Beilock — How the Body Knows Its Mind: The Surprising Power of the Physical Environment to Influence How You Think and Feel (2017 Atria paperback, copyright 2015)

[`reference-beilock-body-knows-mind.md`](../references/reference-beilock-body-knows-mind.md) · Ch 3, Fischer’s ruler and clip. Ch 5, two-finger equivalence gesture and block rotation. Chs 1 and 8, pencil judgments and investment game.

Checked the ruler demonstration, the exact grouping in the equation and the transition from spontaneous gestures to instruction. The example changes the position of a fixed mass. The transfer prompt is an application, not a result of the classroom vote. Replaced general claims about movement with the particular relation it makes available. Preserved the distinction between narrative illustration, experimental evidence and the later speech–gesture comparison. The pencil, cartoon-rating and investment examples now name their different outcomes. Retained later replication notes as separate evidence.

**3,250–5,100 body tokens.** Keep the mechanisms that distinguish informative action, retrieval cues, external supports and incidental influences. The controlled physical contrast and the equality gesture support transfer checks without retelling each vignette.

### Torkel Klingberg — The Overflowing Brain: Information Overload and the Limits of Working Memory (OUP, 2009, English translation by Neil Betteridge)

[`reference-klingberg-overflowing-brain.md`](../references/reference-klingberg-overflowing-brain.md) · Ch 6, unifying capacity. Ch 10, grid, blocks and adult updating. Later comparison of commercial training games.

Compared the shared-resource proposal with the child and adult training descriptions and a game result that failed a direct control comparison. Recast the evidence around the operation and the comparator. A delayed grid-to-block result need not imply an equally broad change in daily life. The historical comparisons remain separate from later evidence, and the adjacent discussion of medical treatment was outside scope. No product recommendation follows.

**3,050–5,150 body tokens.** The core distinction is what must remain available under competing demands. Keep the dual-task alternative, transfer evidence, changed apparatus and practical work example. Separate dated training claims from the later checks.

### Matthew Brett et al. — Nipraxis: Introduction to Practical Neuroimaging in Python (online teaching text)

[`reference-brett-nipraxis.md`](../references/reference-brett-nipraxis.md) · “The problem and the plan”, assertions, NIfTI examples, convolution, “Testing a single voxel”, affine resampling and anterior cingulate exercise.

[Plan](https://textbook.nipraxis.org/the_problem.html) · [Assertions](https://textbook.nipraxis.org/assert.html) · [Image](https://textbook.nipraxis.org/what_is_an_image.html) · [3D NIfTI](https://textbook.nipraxis.org/images_3d.html) · [Header](https://textbook.nipraxis.org/image_header_and_affine.html) · [Affines](https://textbook.nipraxis.org/images_and_affines.html) · [Resampling](https://textbook.nipraxis.org/resampling_with_ndimage.html) · [Anterior cingulate](https://textbook.nipraxis.org/anterior_cingulate.html) · [Convolution](https://textbook.nipraxis.org/on_convolution.html) · [Single voxel](https://textbook.nipraxis.org/test_one_voxel.html)

Original English site checked by chapter. Historical build not identified.

The opening argument now asks for a reproducible challenge to one operation. The introductory byte exercise inspects 352 bytes, whereas two displayed NIfTI-1 headers report a 348-byte structure. The single-voxel calculation separates residual variance from the design factor. The pull-resampling example fixes the mapping direction. In the cingulate exercise the drawing is explicitly an estimate, so visual agreement cannot independently verify cellular boundaries. The convolution page also grounds the demo’s two-stage input model. The [current contents](https://textbook.nipraxis.org/intro.html) are headed *Practice and theory of brain imaging*. The seven groups have 1, 7, 14, 7, 15, 12 and 11 lessons, including the final notes group. The inherited name identifies the reference. The six-part arrangement is editorial. The assertion example differentiates a truth test from input validation that must survive optimized execution.

**3,650–6,150 body tokens.** Six editorial sections turn a file into a spatial and statistical claim. Keep enough equations to audit a voxel, error control and the direction of a spatial transform. Reduce introductory quotations and ordinary Python syntax.

### Andrew Jahn — Andy’s Brain Book (online tutorials, 1.0 documentation)

[`reference-jahn-brain-book.md`](../references/reference-jahn-brain-book.md) · fMRI Tutorial 9 and Appendices B, D, G and H. SPM Appendix D for the timing example.

[ROI tutorial](https://andysbrainbook.readthedocs.io/en/latest/fMRI_Short_Course/fMRI_09_ROIAnalysis.html) · [Bias](https://andysbrainbook.readthedocs.io/en/latest/fMRI_Short_Course/fMRI_Appendices/Appendix_B_BiasedAnalysis.html) · [Contrasts](https://andysbrainbook.readthedocs.io/en/latest/fMRI_Short_Course/fMRI_Appendices/Appendix_D_OtherStats.html) · [Reverse inference](https://andysbrainbook.readthedocs.io/en/latest/fMRI_Short_Course/fMRI_Appendices/Appendix_G_ReverseInference.html) · [Double dissociations](https://andysbrainbook.readthedocs.io/en/latest/fMRI_Short_Course/fMRI_Appendices/Appendix_H_DoubleDissociations.html) · [SPM design](https://andysbrainbook.readthedocs.io/en/latest/SPM/SPM_Short_Course/AppendixD_DesignOptimization.html)

Original English tutorial pages checked. The historical documentation snapshot is unpinned.

Compared the thresholding example, the proposed ROI sources and mask replacement with the broad paracingulate mask in the ROI tutorial. A mask can be independent but insensitive, or narrowly selected and biased. Appendix G’s activation frequency concerns a study set. The probability distinction is an editorial clarification. Preserved the five Appendix H criteria as that tutorial’s pattern and reconciled the worked checks and takeaways with them. Retained the previously audited design caveat where the SPM tutorial’s overlap analogy is stronger than the linear model warrants. The z-map preference and the reported contrast magnitude are separated explicitly. Three different coefficient pairs yielding one contrast illustrate why both condition estimates matter.

**6,800–11,450 body tokens.** A multi-course guide needs the analysis chain, competing inference errors, worked contrasts, quality checks and limits on decoding. Keep the operational distinctions while compressing menus, repeated warnings and scanner anecdotes.

### John H. Byrne, Anthony Wright et al. — Neuroscience Online: An Electronic Textbook for the Neurosciences (online edition)

[`reference-byrne-neuroscience-online.md`](../references/reference-byrne-neuroscience-online.md) · S1 Ch 7, Figures 7.1 and 7.5. S4 Chs 5–6, 7 (DRM and §§7.3–7.4), 8 (language, §§8.10–8.13), 9 (§9.2 and close), 10 (§§10.1, 10.4) and 11 (§§11.6–11.7).

[Contributors and contents](https://nba.uth.tmc.edu/neuroscience/m/) · [S1 Ch 7](https://nba.uth.tmc.edu/neuroscience/m/s1/chapter07.html) · [S4 Ch 5](https://nba.uth.tmc.edu/neuroscience/m/s4/chapter05.html) · [S4 Ch 6](https://nba.uth.tmc.edu/neuroscience/m/s4/chapter06.html) · [S4 Ch 7](https://nba.uth.tmc.edu/neuroscience/m/s4/chapter07.html) · [S4 Ch 8](https://nba.uth.tmc.edu/neuroscience/m/s4/chapter08.html) · [S4 Ch 9](https://nba.uth.tmc.edu/neuroscience/m/s4/chapter09.html) · [S4 Ch 10](https://nba.uth.tmc.edu/neuroscience/m/s4/chapter10.html) · [S4 Ch 11](https://nba.uth.tmc.edu/neuroscience/m/s4/chapter11.html)

Original English UTHealth chapters checked. These are live pages, not a recovered historical build.

The paired-pulse figures distinguish the contribution of a second response from combined voltage. The molecular figures show that changes in efficacy and structure can both matter, correcting a contradiction in the closing summary. The memory and hippocampus chapters differ in strength of inference. Their historical claims are scoped to those cases. Recast the opening and Piazza case around a change in which buildings can be reported. The original chapter’s full-storage conclusion is stronger than the comparison warrants. The gap-length and repetition comparisons qualify the classical model. The §8.13 table consists of simulated responses. The aging taxonomy remains historical and the metabolism comparison explicitly depends on coupling. The current index lists 50 numbered chapters plus an introduction, and credits contributors by chapter. The retained list now includes Dash.

**7,600–13,100 body tokens.** Four sections span synaptic transmission to behavioral dissociation. Keep mechanistic chains, distinct memory timescales, language comparisons, measurement limits and the viewpoint reversal. Avoid treating a catalogue of clinical signs as an algorithm.

### Austin Lim — Open Neuroscience Initiative (first edition, 2021)

[`reference-lim-open-neuroscience.md`](../references/reference-lim-open-neuroscience.md) · Ch 1, PDF pp. 12 and 14, sleep and case reasoning. Ch 6, PDF pp. 113–117, 121, 123, 127, 133, 135 and 138, methods and §§6.4.1–6.4.4.

[Author’s download page](https://www.austinlim.com/download) · [First-edition PDF](https://drive.google.com/file/d/1n08qgzhG5-RgkoqL_Aa4y1UBSycUcy5g/view)

Author-linked English PDF checked in slices. First edition confirmed on title leaf.

The 377-page PDF title leaf identifies the 2021 first edition. Matched the sleep and case examples to the original questions. The warning about conditioning on later sleep is an editorial application of causal reasoning. The paired firing-rate questions expose why precision alone cannot settle specificity, while the anesthesia example limits the preparation ranking. Framed the nonhuman examples and sampling percentages historically and omitted dated treatment lists. The author’s separate early chapter PDFs were excluded from the evidence. The EEG and perfusion values are scoped to the examples. An inherited eligibility list was replaced by the effect of study selection on inference.

**5,350–9,180 body tokens.** Methods and experimental inference carry the contribution. Retain a broad comparison of measurement families and a paired research question. Compress introductory anatomy, device trivia and clinical lists.

### Randall C. O’Reilly, Yuko Munakata, Michael J. Frank, Thomas E. Hazy and contributors — Computational Cognitive Neuroscience (fourth edition, v1.0.0, 2020)

[`reference-oreilly-comp-cog-neuro.md`](../references/reference-oreilly-comp-cog-neuro.md) · Chs 2–4, rate coding, gain and STDP. Table 5.1. Ch 6, Posner. Ch 7, Rescorla–Wagner. Ch 8, Figures 8.4 and 8.6. Ch 9, Figure 9.5 and Table 9.1. Ch 10, Figure 10.3 and output gating.

[Release citation](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/README.md) · [Authors](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/author.md) · [Ch 1](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-01.md) · [Ch 2](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-02.md) · [Ch 3](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-03.md) · [Ch 4](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-04.md) · [Ch 5](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-05.md) · [Ch 6](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-06.md) · [Ch 7](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-07.md) · [Ch 8](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-08.md) · [Ch 9](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-09.md) · [Ch 10](https://raw.githubusercontent.com/compcogneuro/book/v1.0.0/book/chapter-10.md) · [Later fourth-edition Ch 6](https://raw.githubusercontent.com/compcogneuro/book/055938ce20742cc30344855d28a556416f97d374/book/chapter-06.md)

Original English fourth-edition tag checked, including all ten chapter headings. Prior unpinned checkout unavailable.

The old ed4 URL now resolves to the fifth-edition project. The fourth-edition tag places motor learning, memory, language and executive function in Chapters 7, 8, 9 and 10 respectively. Fixed the four headings and the demo locator. The archived Ch 3 shows a range of gain settings, often around 2. The cueing, nonword scoring and delayed-credit examples now distinguish a model’s own choices from broader claims. The per-neuron overlap and the store–ignore–recall comparisons now state what would distinguish rival accounts. Ch 6 supports the bilateral contrast but the named Verfaellie, Rapcsak & Heilman (1990) attribution in the previous summary was not located in either checked fourth-edition text passage. It is preserved here as an unverified prior attribution. The simulation is described as reported, without claiming a new run or a unique biological mechanism. A prior numerical illustration used rates of 1 and 0.005 for a probability of 0.66. Those settings were not located in the tagged chapters. The Figure 8.6 parking comparison supplies the same decision about averaging over episodes. The CA1 mapping is marked as a model assumption.

**8,150–13,150 body tokens.** Ten implemented chapters need assumptions, equations, resulting behavior and rival predictions. Preserve the cueing contrast, memory, control and language cases. Numerical defaults and simulation names belong with the relevant model.

### Optional computational demonstrations

[`computational-demonstrations.md`](../references/computational-demonstrations.md) · demos/models.py, lines 27–178. O’Reilly Ch 7, Stocco Part I Ch 1, Smith & Ratcliff Ch 4, Nipraxis convolution and Jahn SPM Appendix D.

The guide reuses the chapters in O’Reilly and colleagues, Stocco, Forstmann and Turner, Brett and colleagues, and Jahn. The [model implementation](../demos/models.py) supplies the exact numerical conventions.

Compared the guide against the implementation and ran small numerical checks. The two reward histories produce identical likelihood curves for the same pre-update reports on the tested grid. The code marks unfinished trials with zero and missing time. A zero-drift check reproduced the symmetric limit. Duplicating the condition columns preserved the sum while leaving the difference unidentified. These examples are editorial deductions from the teaching code. The cited chapters supply context, with chapter credits and the fourth-edition locator corrected. No empirical result or new model fit is claimed.

**1,300–2,300 body tokens.** Three small simulations need equations, an observation rule and a limiting case for each. Fitting or empirical comparisons would need data and space beyond this guide.
