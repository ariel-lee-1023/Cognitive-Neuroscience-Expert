# Open Neuroscience Initiative, First Edition — Austin Lim, PhD (DePaul University)
**Format**: pdf | **Pages**: ~377 | **Sections**: 16 chapters | **Depth**: study | **Type**: technical

## Mental Model (read first)
Which two events, locations or explanations must the observation distinguish? A method can separate two brief events yet combine activity from several sources. A preparation can isolate a source yet omit the behavior that motivated the question. Start with the contrast and name what the measurement leaves unresolved.

**Use for** choosing a measurement for a research question, judging spatial and temporal resolution, comparing study designs and asking whether a finding travels to another sample or preparation.

**Coverage.** The questions about design in Ch 1 and measurement in Ch 6 recur in the cases throughout this first edition. Chs 2–5 and 7–10 supply examples of what each readout preserves or discards. Chs 11–15 distinguish several kinds of behavior often bundled together. The opening comparison of model validity in Ch 16 is included. Clinical surveys, treatment discussions, equipment settings and preparation procedures are outside this module.

---

## Frameworks & Structure

### Ch 6: Methods of Neuroscience

#### What has to be resolved?
- **Spatial resolution** concerns the separation of locations. Electron microscopy can distinguish structures on the nanometer scale.
- **Temporal resolution** concerns the separation of events. Electrophysiological measurements can distinguish changes separated by fractions of a millisecond under suitable recording conditions.
- **A merged response** is compatible with one event and with several closely spaced events. Determine whether the signal, sampling and analysis can distinguish them.
- **Match resolution to the proposed contrast.** A finer image cannot by itself tell which event came first.

#### Experimental preparations — the control/generalizability axis
A simplified preparation can isolate a variable while removing interactions that matter in a functioning organism. Identify which link in the proposed explanation remains untested.

| | **in vivo** ("within life") | **ex vivo** | **in vitro** ("within glass") |
|---|---|---|---|
| What | intact living organism | a section of a living organism (brain slice, biopsy, detached frog leg) | cultured cells or isolated DNA/RNA/protein |
| Information retained | interacting systems and, when awake, potentially behavior | a subset of local relationships | selected cellular or molecular features |
| Main source of control | comparison across conditions | reduced influence of the rest of the organism | isolation of a narrower process |
| What remains open | whether the effect is specific to the proposed process | what intact inputs and behavior would change | whether the isolated effect persists in a circuit |

- **Name the missing context** (Ch 6, pp. 6-5–6-6 and §6.4.1). An intact but anesthetized preparation and an awake animal are both in vivo. They preserve different evidence about behavior. The preparation label alone cannot rank studies by relevance to a particular claim.
- **In silico** modeling makes assumptions explicit. Assess its relationship to the observed system through predictions, without placing it on a single scale of biological completeness.

#### Human vs. non-human subjects — the case on both sides
- **Human tasks** can exploit instructions about hypothetical outcomes and first-person reports. Ask whether either operation is essential to the proposed comparison.
- **Nonhuman tasks** can offer control over experience and context or access to a behavior specific to another species. Check whether the operation performed corresponds to the human task.
- **Genetic similarity** (Figure 6.4) does not establish that two species solve a problem in the same way. Specify the physiological or behavioral correspondence needed for the inference.
- **Sampling** (Figure 6.5). The first edition contrasts a study estimate of about 96% of psychology studies using Western, educated, industrialized, rich and democratic samples with about 12% of the world population. These have different denominators and describe the chapter’s historical comparison. The Müller-Lyer example asks whether even a seemingly basic perceptual result transfers across populations.
- **Individual context.** Prior experience and momentary state can also vary within a population. Distinguish these from a claim about a population as a whole.

#### 6.1 Structural imaging and anatomy
- **Historical framing with a methodological moral**: Broca's autopsy of **"Patient Tan"** (severe language deficit, could say only "tan") revealed highly localized left-hemisphere damage. Contemporaneously, **Gall's phrenology** claimed personality from skull bumps. **Both support localization of function** — the difference is that phrenology "is a fad unsupported by the rigorous methodology of science." *The shared conclusion does not validate the method; the method has to stand on its own.* Modern addition: connections *between* areas matter as much as areas.
- **CT / CAT scan** — *"Does the patient have a brain tumor, and where?"* A 3D X-ray: an X-ray gun revolves around the body, a computer detector opposite compiles 2D slices into a 3D reconstruction. Dense material (bone) → white; less dense (air, CSF) → dark. **Spatial resolution ~0.5 mm**; temporal resolution not a consideration (used to track change over days). Strengths: **noninvasive**, usable on the living, **minutes** for a full head scan. Cost: **X-rays are highly mutagenic** (they interfere with DNA replication); a single head CT ≈ a few months of background exposure — prescribed when diagnostic value outweighs the risk.
- **DTI (Diffusion Tensor Imaging, 1994)** — *"Is this white matter tract's volume important for normal language processing?"* Uses MRI to detect water movement. **Isotropic diffusion**: a molecule in a cup moves any direction with equal probability. **Anisotropic diffusion**: in biological tissue movement is constrained — water diffuses easily *along* a white matter tract, poorly *across* it. DTI reads out that anisotropy. **Spatial resolution ~millimeters. Key limitation: DTI cannot give the *directionality* of axonal projections** (soma-to-terminal orientation is invisible). *Cite this whenever a tractography result is read as a directed connection.*
- **CLARITY (Deisseroth lab, 2013).** A transparent structural preparation can reveal fine features of a projection that are obscured in intact, opaque tissue. The 2021 example compares this with a mold of a hand. The mold preserves the fingers’ shape but cannot demonstrate grip. Tracing a projection leaves open what it transmits in a behaving animal.

#### 6.2 Imaging brain *function*
- **Anatomy and function.** Similar structure at one scale can accompany radically different activity. Measuring a projection and observing its activity answer different questions.
- **EEG (Hans Berger, 1920s)** — *"At what times of night does the sleeping brain show synchronized activity?"* Ion movement during action potentials changes the charge of adjacent regions; when millions of cortical neurons fire together the currents are detectable **outside the skull**. Conductive **NaCl gel** plus 20–128 adhesive electrodes, each sensitive to ~10 μV. Decomposes waveforms into frequency components — **beta (13–30 Hz)** to **delta (0–4 Hz)** and everything between.
  - **Resolution trade-off.** In the example, 10,000 samples per second per electrode give 0.1 ms between samples. That spacing alone cannot identify the sources of the voltage. The roughly 7 cm³ figure for a 128-electrode arrangement is the first edition’s illustration of spatial uncertainty, not a universal localization limit.
  - Other strengths: noninvasive, harmless, **cheap and mobile** — "all the machinery needed to run an EEG can be contained within a backpack." Uses: **polysomnography** (our best characterization of sleep phases rests on EEG), depth of anesthesia, **epilepsy** (large synchronous cortical discharge), migraine (waves of unusual cortical activity), and candidate roles in Alzheimer's, depression, possibly ADHD.
- **PET scan** — *"Which areas decrease in activity in mild cognitive impairment?" "Do drug-dependent people have high opioid receptor density?"* A **tracer** with a radioactive isotope (³H, ¹⁸F) is injected; it emits **positrons**; each positron annihilating with a nearby electron emits **two gamma particles at perpendicular angles**, detected by the scanner. **FDG (fluorodeoxyglucose-F18)** is a radioactive glucose analog taken up by metabolically active tissue; energetically demanding regions get more glucose via vasodilation.
  - **Second, distinct use worth separating: receptor density in vivo** — radiolabeled ligands binding specific receptors (**[¹¹C]raclopride** for dopamine receptors, **[¹⁸F]ASEM** for acetylcholine receptors). *This is a molecular measurement, not an activity measurement — do not conflate the two PET literatures.*
  - **Resolution: poor on both axes** — differences visible only at **5–10 cm³** (nothing below ~1 cm³ detectable), and **tens of seconds to minutes** for a signal change. Costs: **mutagenic** radiation exposure; **tissue boundaries are hard to identify**, so PET is frequently run **simultaneously with CT** for anatomical reference. Largely superseded by fMRI for task-related activity.
- **fMRI** — *"Which areas change activity when planning a motor action?"* Mechanism, in order: protons spin and align **with or against** a strong magnetic field (hospital magnets ~1 Tesla / 10,000 gauss, "strong enough to lift a car"; research up to 10 T); a **radio wave** knocks them into a high-energy state; as they relax back they **release detectable energy**. **Oxygenated hemoglobin is diamagnetic; deoxygenated hemoglobin is paramagnetic** — so magnetic sensitivity indexes oxygenation. Active regions demand more oxygen, adjacent vessels dilate, and the resulting change is the **BOLD (blood oxygenation level-dependent) signal**.
  - **Resolution**: spatial ~millimeters (better with stronger magnets); **temporal limited by the speed of vessel dilation — seconds to tens of seconds.** *The hemodynamic response, not the scanner, is the temporal bottleneck.*
  - **Four questions for interpreting an image**
    1. **How large is the change, and in what quantity?** The first edition cites a 0.4% perfusion estimate from one study. A perfusion percentage cannot stand in for a general BOLD effect size.
    2. **How many tests were made?** The dead-salmon example illustrates how a map can contain apparent activation in the absence of the proposed neural response. Check the family of tests and the error control.
    3. **Does vascular coupling hold in this comparison?** A change in blood flow need not track the magnitude of a neural change proportionally.
    4. **Who could complete the task?** Noise, confinement and study eligibility can affect who contributes data. That selection limits generalization. Equipment-specific eligibility rules belong to the current study protocol.

#### 6.3 Imaging the *cells*
- **Microscopy** — from van Leeuwenhoek (~40×) to standard lab scopes (400–1,000×) to **electron microscopes (1930s)** resolving nanometers, up to ~1,000,000×. **Fluorescence microscopy** uses filtered light or lasers at specific wavelengths to excite proteins such as **GFP**, which emit at a different wavelength.
- **Staining** — chemical affinities for cell parts: **Luxol Fast Blue** (myelin), **cresyl violet** (neurons), **DAPI** (nuclear genetic material). **The Golgi stain** (Camillo Golgi, late 1800s) is silver-based and fills the entire neuron black — **and works precisely because it is taken up by fewer than 1% of neurons**, so individual cells can be traced in their entirety. *The sparseness is the feature, not a defect.* It fueled the Golgi–Cajal dispute over whether neurons are continuous.
  - **Required chemistry**: **fixation** (e.g. **paraformaldehyde/PFA**) covalently cross-links adjacent proteins so they become "fixed in time"; the thorough route is **perfusion** — flushing fixative through the arteries to hijack the circulatory system. Fixatives kill microorganisms and inactivate degradative enzymes, and are "particularly nasty carcinogens that can permeate easily through latex gloves." Then a **microtome** (down to ~100 μm) or **cryostat** (down to ~10 μm) sections the tissue, because stains do not reliably penetrate thick tissue.
  - **Tract tracing**: **anterograde** trace stains soma → axon terminal; **retrograde** trace is taken up by terminals and stains the soma. **This is how directionality is recovered — the thing DTI cannot give you.**
  - **Preparation limit in this section:** the fixed-tissue staining procedures described here do not measure ongoing activity in living tissue; do not generalize that preparation requirement to every use of stains or labels.
- **Immunohistochemistry (IHC)** — higher specificity than chemical stains, localizing **specific proteins at subcellular resolution**. Uses **antibodies** binding **antigens** with high specificity; protocol typically uses a **primary antibody** chosen for the target (anti-NeuN for NeuN) plus a secondary. Requires fixed, thin-sectioned tissue.

#### 6.4 Changing nervous system activity (causal intervention)
- **Precedents**: **Galvani** (electrically activating a nerve contracts the frog leg — hence "galvanized to action"). **Wilder Penfield (1950s)**: developing an epilepsy treatment, he resected scalp over the skull under **local anesthetic** and stimulated the exposed cortex **in a fully awake patient** — possible because **the brain surface has no pain receptors**. Moving incrementally across motor cortex, he mapped which region controls which muscles.
- **Electrophysiology** can record electrical activity and, in some designs, alter it. Distinguish a measurement of what happened from evidence about what would change under a perturbation.
  - **Range.** A signal from one channel, the firing of a neuron and performance during a task require distinct interpretations even if the recordings belong to the same method family.
  - **Preparation.** The narrower preparation can answer a question about a local process precisely while leaving the influence of intact inputs unresolved.
- **Transcranial magnetic stimulation** (Figure 6.28). Different cortical sites can yield different observed responses under electromagnetic induction. The comparison concerns the contribution of the targeted system to the measured response. Historical therapeutic discussion is outside this method-selection example.
- **Genetic models** vary the presence, expression or context of a gene. Distinguish the intended change from its downstream consequences and specify what is actually observed.
  - **Generalization.** An effect can depend on the strain and on interactions with other features of the organism. Its relevance to a different species requires separate evidence.
- **Intervention specificity** (§6.4.4). A region contains several cell populations and axons that pass through it. A regional effect can therefore leave both the responding population and the route of influence ambiguous.
  - **Optogenetic examples** relate a light-sensitive change in cellular activity to a response on a short timescale. Check which cells actually changed and when.
  - **Chemogenetic examples** use a receptor-mediated change. Its duration can make a sustained state easier to investigate while leaving the order of brief events unresolved.
  - **Interpretation.** A method name does not establish temporal precision or selectivity in the data. Evaluate those claims separately.
  - **Historical scope.** The 2021 chapter frames both as nonhuman research techniques. That is the context of the examples, not a current survey of applications.

#### Sidebar: Introduction to Computational Neuroscience — three model types
A taxonomy worth using when someone says "we built a model":
1. **Descriptive models** — characterize **what** nervous systems do. Qualitatively describe data via **neural encoding** (relationship between stimulus and neuronal response) and **neural decoding** (reconstructing already-encoded information — predicting the sensory stimulus purely from action potentials).
2. **Mechanistic models** — determine **how**, in relation to known anatomy and physiology; simulate a neuron or network.
3. **Interpretive models** — explain **why** the nervous system operates a particular way.
- **The stated tension**: a model that focuses on rendering biology in mathematical terms "may stray from its intended purpose and not accurately reflect neural behavior"; conversely a mathematical model "may oversimplify neural behavior and may lead to false conclusions." Hence the emphasis on **biologically plausible** neural networks. *Compare [[reference-oreilly-comp-cog-neuro]], which takes an explicit position in this debate — constrain at as many levels as possible and generate predictions.*
- **in silico** as a preparation label.

### Ch 1: Introduction — research design and epistemics

#### Where each design gets its comparison
- **Experiment.** Identify the assigned condition, the measured outcome and the source of variation that makes the groups comparable. Random assignment supports an interpretation of the assigned contrast.
  - **Study time and examination scores** (Ch 1, pp. 1-4–1-5). The teaching example compares students with similar amounts of sleep. First ask when sleep was measured. Prior sleep could affect both the choice to study and recall. Sleep lost because an extra study session displaced it could mediate the effect of the session.
  - **Editorial implication.** The effect of assigning an extra session and the effect of studying more with sleep held constant are different questions. Conditioning on a consequence of assignment can change the comparison. For identification assumptions see [Hernán & Robins](reference-hernan-robins-causal-inference.md).
  - **Participation effects.** Being observed may add pressure or prompt greater effort. Check whether those influences differ across groups and whether they would occur in the setting of interest.
- **Observational study / quasi-experimental design** — used when a true experiment is impractical or unethical. **No random assignment**, so uncontrolled variables persist.
  - **Worked example**: *Do people with traumatic brain injury have worse hand-eye coordination?* You cannot ethically inflict head injuries, so you compare an already-diagnosed group against a demographically similar undiagnosed group.
  - **Direction remains open in this comparison.** Coordination difficulties could precede an injury. A difference measured after the event is consistent with more than one temporal sequence.
  - Real instance cited: the **CDC Adverse Childhood Experiences (ACEs)** study, ~17,000 people, linking childhood trauma to premature death.
- **Case evidence.** H.M., Tan, S.M. and Phineas Gage illustrate how an unusual pattern can separate functions that normally change together. State the preserved capacities as well as the impaired ones.
  - **Scope.** A detailed record of one person leaves the frequency of that pattern in a wider population open. Injury extent and prior performance matter to a proposed mechanism.
  - **A changed question.** The memory impairment in H.M. motivates a more specific question about forming navigational memories. A comparison in another species also changes the task and the population. State what would connect the new result to the original observation.

#### What neuroscience is NOT — myths and their refutations
- **"We only use 10% of our brain."** False. We use every part, and most of the brain is active most of the time — **just not all at the same time**. **Ramachandran's traffic-light analogy**: does a traffic light only use 33% of its lights? A properly functioning one uses all three at **precisely controlled times**. And the consequence of failure is real: if too many cells were active at the wrong times — green and red simultaneously — **chaos ensues; one cause of seizures is excessive neural activity.**
- **"Forming memories causes new neurons to be born."** False as a general account. Memories are most likely stored at **synapses**; the mechanism is **change in how neurons connect and communicate**, not creation of new neurons. **The nuance that must accompany the correction**: **neurogenesis** does occur in a few areas — notably the **hippocampus** and the **olfactory epithelium** — so the myth is a mislocation of a real phenomenon, not a pure fabrication.
- **"The brain cannot repair itself."** Overstated. **Plasticity** — the ability to change over time — lets the brain "rewire itself," carrying out functions without the damaged connections, which is how people spontaneously recover from stroke. **The honest limit is stated too**: **neurodegenerative** conditions (Parkinson's, Alzheimer's) progressively worsen, lack simple risk-free treatments, and "there isn't strong evidence that the brain can recover from the destruction caused by these diseases."
- **"Analytical = left-brained, creative = right-brained."** False. "Nearly every function that the left half of the brain can do, the right half can do just as well, and vice versa" — sensory processing, voluntary muscle control, memory. **The genuine exception is language**, heavily left-lateralized in most people for reasons unknown. Separately real, and often confused with the myth: **contralateral organization** — left brain signals the right body and vice versa, a distinguishing feature of the vertebrate brain.

#### Localization vs. distributed processing — the standing tension
- **Localization theory** (Broca, mid-1800s): specific areas carry out specific functions. Evidence: language comprehension in a small left-hemisphere patch; face perception in cells at the base of the brain; balance and motor coordination in cerebellum.
- **Distributive processing theory**: behavioral functions require activation across several areas. Complex behaviors — emotion, consciousness, **cognition** (defined as "the act of generating knowledge through a combination of senses, memories, and thoughts") — require coordinated action across distinct areas.
- **The verdict offered, and it is the right one to carry**: *"Most likely, some behaviors are more localized than others, but still rely on signals from across many other brain areas. **As with most fields of biology, absolutes are rare in neuroscience.**"*

#### The field is provisional
- More neuroscience studies were published between 2015 and 2020 than in the previous seventy years.
- The history is a sequence of superseded frames: Egyptians (~2500 BCE) discarded the brain through the nose while preserving stomach, lungs, liver — "the brain, apparently, wasn't needed for the afterlife"; **Aristotle** placed the soul in the heart and made the brain a device for **cooling the blood** (hence "hot-blooded" impulsivity); Golgi vs. Cajal settled cellular structure only once microscopy arrived; the **electron microscope reached the synapse in 1954** (~20 nm, a thousandth the width of a hair); **fMRI arrived in neuroscience in 1991**; CLARITY is current.
- **The stance to adopt**: current understanding "is only a snapshot along the timeline of scientific discoveries," and some future findings "will find compelling evidence against long-standing accepted theories in the field, prompting a shift in the paradigm."

#### Neuroscience as an integrative field — the levels, and their directions
- **Biology** at the root, subdivided: **molecular** neurobiologists (proteins, gene regulation), **cellular** neurobiologists (network communication), **cognitive** neuroscientists (underlying causes of behavior). Also genetics (Huntington's as autosomal dominant), and ecology/evolution (**Toxoplasma** altering fear responses to move through the food web).
- **Psychology** contributes the **top-down** view — understand the whole organism, then its components — explicitly contrasted with biology's **bottom-up** view starting at cells or molecules. It brings the **mind-body problem** and the concept of **emergence** (the whole is greater than the sum of its parts).
- **Chemistry** — **endogenous** signaling molecules (acidic/basic, polar/fat-soluble, some gaseous) and **exogenous** influences (caffeine, cocaine).
- **Physics** — membrane voltages on the scale of tens of millivolts; signaling as temporary voltage change.
- **Use this as the cross-level checklist**: any complete mechanistic account should be locatable at molecular, cellular, systems, and behavioral levels, and should say which direction — top-down or bottom-up — the argument runs.

### From a pathway to an observed response (Chs 2–5)

**Direction is a property of a circuit, not of an image.** Somatosensory input reaches the dorsal side of the spinal cord. Many of the relevant cell bodies sit outside it in a dorsal root ganglion. Motor output leaves ventrally (§2.1). That direction comes from knowledge of the pathway. The preferential motion of water in an aligned bundle in Figure 6.11 gives an axis without the arrow that would identify the source of a signal.

**Conduction and renewed firing answer different timing questions.** Oligodendrocytes in the central nervous system and Schwann cells in the periphery contribute myelin in different anatomical arrangements (§3.3). Figure 4.19 follows an action potential as it travels along a myelinated axon. The refractory period in §4.4 concerns a different interval, the time until the same membrane can generate another spike. In the absolute phase the relevant sodium channels are inactivated. During the relative phase another spike is possible but harder to elicit. A shorter transit time between sites does not establish that the cell can produce more spikes per second.

**The link between release and response matters (§5.3).** At an ionotropic receptor, ligand binding controls the pore through which ions move. The metabotropic receptor acts through G proteins and downstream signals that can change excitability in either direction. Identifying a chemical messenger therefore leaves open the sign and timing of its effect in a particular receiving cell.

### Why a sensory report can mislead (Chs 7–10)

**One line, two explanations (§7.2, blind-spot sidebar).** In binocular viewing, part of the scene missing from one eye’s sample may still reach the other eye. That explanation cannot cover the monocular demonstration. A break in a line falling within the blind spot may appear filled in from its surroundings. A report of continuity does not establish uninterrupted sampling across the retina.

**One touch, two contacts (§8.3).** A pair of contacts separated by an inch can feel like one on the thigh. Change their separation until the two can be reported separately. That threshold bears on the spatial scale of the receptive fields contributing to the judgment. The initial failure to report two contacts was compatible with detecting the touch. The distinction parallels the difference between detecting an event and resolving two events in Ch 6.

**One sensation, different inputs (§§8.3 and 9.2).** Menthol can engage a receptor involved in sensing cold. The heat of a pepper involves a pathway also responsive to painful stimuli. Describing the experience as cold, hot or a flavor does not identify a physical temperature change or establish a separate basic taste. Sensory quality and the external variable producing it are distinct parts of the explanation.

**One movement, more than one source of information (§10.2).** The account of spinocerebellar input follows feedback about limb position as movement proceeds. The discussion of the putamen concerns acquired skills, including tracing with reversed visual feedback. Accuracy late in practice therefore invites separate questions about how movement is corrected as it happens and what is retained from earlier attempts. The tracing result alone cannot localize both processes.

### Which abilities can come apart? (Chs 11–15)
**Seeking and enjoyment (§11.6, Figure 11.28).** A hedonic explanation makes the pleasure of an outcome central to repeated pursuit. In the incentive sensitization account, cues associated with an outcome can come to elicit strong pursuit even as enjoyment of the outcome declines. The informative observation is a divergence between cue-triggered wanting and reported liking. Counting instances of pursuit measures neither side of that comparison in isolation.

**Sleep stage and timing (§§12.1, 12.3, Figure 12.12).** A recording can distinguish stages during an episode of sleep. A claim about the timing of the underlying cycle needs observations across successive days. The free-running examples compare timekeeping with and without external synchronizing cues. Daily drift can be invisible in a single night’s trace. The particular period estimates in the historical examples depend on the conditions of observation.

**Learning without remembering the lessons (§13.1).** H.M. traced the outline of a star while seeing his hand in a mirror. His speed and accuracy improved within sessions and across days, yet Milner repeatedly had to introduce herself and explain the task again. The across-day improvement matters. It goes beyond a temporary adjustment during a single session. Calling his memory simply intact or absent would erase the difference between retaining a skill and recalling the episodes of practice.

**Identifying without naming (§14.1, Figure 14.3).** In the split-brain example, a spoon shown briefly in the left visual field can go unnamed while the left hand selects the matching object behind a screen. The other hand need not succeed. A spoken answer requires access to a different output route from manual matching. The result depends on which field received the stimulus, which hand made the selection and whether information could pass between hemispheres. It gives no basis for a general division of people by hemisphere.

**Fear and other reactions (§15.3, the S.M. case).** The account distinguishes approaching animals, moving through a haunted house without hesitation, reporting excitement there, and recalling anger at a threat. Behavior, reported feeling and recollection supply different observations. The limited fear reported in these situations cannot be extended to every possible elicitor or to emotional experience as a whole.

### What would make a model informative? (Ch 16, opening discussion)

The first edition distinguishes **face validity**, resemblance to the observed behavior, from **construct validity**, correspondence of the proposed underlying process. **Predictive validity** asks whether results in the model anticipate the specified outcome in humans. Similar behavior can arise by different routes. A shared feature of the proposed mechanism may preserve only part of a complex phenomenon. Neither observation alone supplies the independent human outcome needed for the third comparison.

---

## Worked Example — what changed in the firing-rate question?
Compare the two questions in §§6.4.1 and 6.4.4. The following analysis separates the observations they require.

**How often do striatal neurons fire, and does a particular cortical input change that rate?**
1. **Name the outcome.** A rate estimate needs a defined set of neurons and a time window. It can answer the first question without identifying the input responsible.
2. **Identify the extra claim.** The second question concerns a change attributable to cortical glutamatergic input. Co-occurring signals alone cannot distinguish that route from shared drive.
3. **Check specificity.** A regional disturbance could involve several cell types or fibers of passage. Ask which evidence distinguishes the named input from these alternatives.
4. **Choose the timescale from the hypothesis.** A change in average rate across a prolonged state and the response immediately following a brief event impose different temporal requirements. The words “firing rate” do not choose between them.
5. **Check what the preparation retains.** Evidence about an isolated connection leaves open whether an intact circuit recruits it during a behavior.
6. **Limit the conclusion.** Even a measured rate change attributable to the input would leave the contribution of that change to behavior unresolved.

The key distinction is between resolving the response and isolating its cause. Greater temporal precision addresses the first question only when the hypothesis depends on event timing.

---

## Decision Rules & Judgment

- **Assess spatial and temporal resolution when they constrain the claim.** Use the acquisition, preprocessing, and analysis actually employed; source teaching estimates are not universal instrument limits. Explain the limitation that changes the inference rather than reciting numbers for every result.
- **Ask what could have merged.** A slow response may conceal several events. Compare their expected separation with the resolution of the measured signal.
- **Identify what the preparation omits.** An inference about an isolated mechanism needs additional evidence before it can explain behavior in context.
- **For BOLD, identify the limitations that bear on the inference.** Examine indirect neurovascular measurement, error control, and sampling or scanner constraints. A source example's signal-change estimate is not a universal maximum, and an uncorrected false-positive demonstration is not a verdict on every pipeline.
- **Before any regional stimulation or lesion interpretation, rule out fibers of passage** — the effect may belong to axons transiting the region, not cells within it. This is the specific problem optogenetics with cell-type-targeted expression was built to solve.
- **Match the intervention and protocol to the required timescale.** Optogenetic and chemogenetic methods offer different temporal control. Check onset, duration, targeting, readout, and adaptation in the actual protocol; a technique's name alone does not decide whether a chronic or rapid manipulation is valid.
- **Ask what the preparation preserves or destroys.** The clearing, staining, and IHC protocols described here examine preserved structure. They cannot directly record ongoing activity in the processed specimen; distinguish this from using structural evidence to constrain a functional model.
- **DTI gives tract volume and orientation, never directionality.** Directionality requires anterograde/retrograde tract tracing.
- **Assess causal identification rather than relying on the design label.** Examine assignment, confounding, temporal order, intervention specificity, and alternative explanations. The source's simple experiment/quasi-experiment/case-study contrast is a teaching guide, not a rule that settles every causal claim.
- **Use an informative case to discriminate hypotheses.** A pattern of spared and impaired capacities can challenge a proposed explanation without establishing its frequency or full mechanism.
- **Check the sample against the population.** The chapter’s WEIRD example concerns sampling and external validity, including perceptual judgments.
- **Genetic similarity is not behavioral similarity.** Macaques share ~93% of our genome and still differ metabolically, physiologically, and behaviorally.
- **Report the studied strain and context** when a claim depends on a genetic model. Establish relevance beyond that context separately.
- **A shared conclusion does not validate a method.** Phrenology and Broca both supported localization of function; only one was science.
- **When correcting a neuro-myth, give the real phenomenon it distorts.** Neurogenesis is real in hippocampus and olfactory epithelium; plasticity is real but does not extend to neurodegeneration; contralateral organization is real while left/right personality types are not. A correction without the nuance produces a new myth.
- **Default to "some functions are more localized than others."** Absolutes are rare in neuroscience.

## Key Takeaways
1. **Method selection runs from the claim, not from the tool**: causal vs. correlational → specificity needed → spatial and temporal resolution → readout → preparation → an explicit statement of what the design cannot support.
2. **Match spatial and temporal resolution to the question.** A difference in timing and a difference in location need different evidence.
3. **Control and transfer are separate judgments.** Identify both the comparison made possible and the part of the target system left out.
4. **BOLD is an indirect signal.** Check the measurement and inferential limitations relevant to the question; do not turn a source-era signal estimate into a fixed ceiling or a mandatory disclaimer.
5. **Specificity problems — cell-type heterogeneity and fibers of passage — are what modern causal tools exist to solve.** Invoke them whenever a regional intervention is read as a claim about a population.
6. **Design and identification assumptions constrain causal conclusions.** A design label alone neither proves causation nor exhausts what a study can establish.
7. **WEIRD sampling limits generalization even for perception.** Population validity is a substantive constraint, not a boilerplate disclaimer.
8. **The field is a snapshot.** Hold current frameworks provisionally, and expect some to be overturned by instruments not yet built.
