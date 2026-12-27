# How We Learn: Why Brains Learn Better Than Any Machine … for Now — Stanislas Dehaene
**Format**: md | **Pages**: ~407 (extractor estimate, not printed pagination) | **Sections**: 10 chapters | **Depth**: study | **Type**: text

**Source edition:** Viking, first American edition, 2020, based in part on the French book published in 2018. The supplied Markdown has ten chapters in three parts, plus an introduction and conclusion; the extractor's 13 detected headings are not 13 chapters. The English title's machine comparison concerns its period, not the capabilities of current AI. Locators use chapter/subsection names or a named experiment in the supplied text.

## Mental Model (read first)
A learner brings an initial model to a task. Which information drew attention, what did the learner predict, what evidence could correct that prediction, and what remained available later? Dehaene's **four pillars of learning — attention, active engagement, error feedback, consolidation** connect these mechanisms to teaching. They are a framework for choosing and examining learning conditions, not a guarantee that a particular lesson works or a substitute for measuring retention and transfer.

**Use for:** planning study, interpreting failed retention, assessing educational claims, designing practice and feedback, and comparing biological and artificial learning. Combine [O'Reilly](reference-oreilly-comp-cog-neuro.md) for complementary learning systems and implemented mechanisms, [Dayan & Abbott](reference-dayan-abbott-theoretical-neuroscience.md) for formal learning rules, [Reading in the Brain](reference-dehaene-reading-brain.md) or [The Number Sense](reference-dehaene-number-sense.md) for domain-specific representations, and [Hernán & Robins](reference-hernan-robins-causal-inference.md) for a claimed intervention effect.

## Frameworks & Structure

### Chapters 7–10 — The four pillars as a design framework
**Locator:** Part Three, “The Four Pillars of Learning”; Chapters 7–10 and “Reconciling Education with Neuroscience.”

| Pillar | What changes in the learner | Design implication | What can mislead |
|---|---|---|---|
| **Attention** | Relevant information is selected and amplified | Make the target discrimination clear, manage competing demands, and check what the learner attends to | Looking at the screen or being entertained does not establish processing of the target |
| **Active engagement** | The learner generates, predicts, explains, or tests a representation | Elicit an answer or explanation before revealing one, at a manageable difficulty | Physical movement, clicking, or unguided discovery is not automatically cognitive engagement |
| **Error feedback** | The discrepancy between expectation and outcome informs a revision | Give specific corrective information and another chance to use it | A score or punishment alone may reveal little about what to change |
| **Consolidation** | Acquired representations become more stable, accessible, or efficient | Revisit material over time, retrieve it, and provide conditions for sleep and practice | Smooth performance immediately after rereading can conceal poor delayed retention |

**Editorial application:** choose the desired later behavior first. Diagnose whether failure arose from target selection, shallow engagement, uninformative correction, insufficient retrieval, or a mismatch between practice and transfer. Several constraints can coexist. The pillars do not license assigning every failure to motivation or adding all four as decorative lesson labels.

### Chapter 1 — Seven definitions of learning
**Locator:** “Seven Definitions of Learning,” seven bold subsection headings.

The definitions emphasize complementary aspects of learning, rather than seven mutually exclusive brain modules:

1. **Learning is adjusting the parameters of a mental model.** Experience changes a mapping or representation used for prediction/action. Specify the parameter and the prediction it changes; fitting data does not establish the brain's implementation.
2. **Learning is exploiting a combinatorial explosion.** A limited set of components or parameters can yield many configurations. Combinatorial capacity makes rich representation possible but creates a search problem; it is not a measure of actual knowledge.
3. **Learning is minimizing errors.** A discrepancy between prediction and outcome can guide adjustment. Gradient descent illustrates one way to reduce a loss; it neither guarantees a global optimum nor proves that the brain performs standard backpropagation.
4. **Learning is exploring the space of possibilities.** Local improvements can become trapped. Exploration, variable examples, and changing hypotheses can reveal alternatives; indiscriminate randomness is not a complete teaching method.
5. **Learning is optimizing a reward function.** Reinforcement can select actions without specifying each desired output. Separate reward from a detailed teaching signal and consider how credit is assigned to earlier actions.
6. **Learning is restricting search space.** Structural assumptions and reuse of computations reduce the possibilities that must be learned. Invariance or shared parameters can help if the assumptions fit the task; excessive or wrong constraints can obstruct learning.
7. **Learning is projecting a priori hypotheses.** Prior structure and expectations make induction possible. A Bayesian description combines a prior with evidence, but it does not identify a unique neural algorithm or show that a child explicitly calculates probabilities.

A single image can make the second and sixth definitions look contradictory. How can a learner represent a great many combinations and still learn from few examples? In “Learning Is Restricting Search Space,” a face detector can reuse the same operation across image locations. A face in one corner supplies information relevant elsewhere. The constraint is on how many distinct detectors must be learned, not on how many arrangements can occur. Sharing the operation already commits the learner to a hypothesis about what a change of location preserves.

**Formal bridge, editorial notation:** a simple delta rule has V_(t+1)=V_t+α(r_t−V_t), where V is an expectation, r an observed outcome, and α an update rate. In a compound-cue Rescorla–Wagner model, the discrepancy depends on the sum of predictions by the present cues, not merely one cue's value. These are specified models of learning, not universal equations for every synaptic change or every classroom error. Use the formal references for assumptions, competing algorithms, and recovery.

### Chapter 2 — Why our brain learns better than current machines
**Locator:** Chapter 2, list beginning “Learning abstract concepts,” discussions of hypotheses, social learning, and Sherlock Holmes.

Abstraction, compositional representations, efficient learning from limited examples, uncertainty, exploration, and communicative information are central dimensions of learning. These are comparison dimensions, not a single brain-versus-machine leaderboard. Translate an assertion such as “learns faster” into data efficiency, interaction cost, compute/energy, prior experience, generalization, or robustness under distribution shift.

**Abstraction and recombination:** successful recognition of familiar examples need not show that the learner has extracted the rule needed for a new combination. Test novel cases that preserve the relevant relation while changing superficial features. Conversely, success on one transfer task does not establish domain-general reasoning.

**Negative evidence:** an event that should have occurred under a hypothesis but did not occur can be informative. The inference depends on what the learner could reasonably expect and observe. An absent signal is not evidence of absence if the detection procedure was weak.

In the Sherlock Holmes example (“Learning Is Reasoning as a Scientist”), silence matters because the dog would probably bark at a stranger. If the two possible visitors were equally familiar, the same silence would tell us little. A proposed cortical mechanism sends predictions from higher areas to sensory regions, constraining what those regions expect to encounter. The inference from silence depends on the competing predictions. Whether the cortex implements that comparison through descending signals is a separate empirical question.

**Historical boundary:** claims about what “current machines” lack refer to the 2018–2020 setting. Do not infer a present-day ranking, impossibility theorem, or absence of a capability from the title. Comparing to a named current model requires current primary evidence and a specified task/budget. Human prior development and a machine's pretraining both count when defining the comparison.

### Chapter 3 — Babies' invisible knowledge
**Locator:** “Babies' Invisible Knowledge,” examples involving objects, number, probability, people, and language.

Infants can bring structured expectations to learning before being able to explain them or act fluently. An unrestricted blank-slate account cannot explain these structured expectations within this argument. Discrimination, anticipatory looking, habituation, and surprise paradigms reveal different aspects of that competence; they do not show an explicit adult theory in the infant's head.

**Which object could actually get out?** In “The Intuition of Probabilities,” a box contains more red balls than green ones. Longer looking at the rarer exit can at first be attributed to color or frequency. Changing the position of the balls, the available time or a partition changes which balls can reach the exit. Sensitivity to these changes suggests an expectation about possible events given the physical arrangement. Looking time still provides no direct readout of a verbal probability or a particular calculation.

**Prior knowledge versus prenatal and postnatal experience:** early emergence can constrain how much learning an account requires, but an early response is not by itself a direct genetic assay. Distinguish inherited biases, self-organization, sensory history, and test-specific learning. Likewise, an ability being learnable does not show that the starting architecture is unconstrained.

**Social learning:** the learner interprets what another person intends to communicate, rather than simply pairing every heard word with every visible object. Teaching can guide attention and hypothesis selection. It can also narrow exploration if learners reasonably assume the demonstration exhausted what matters; the instructional context changes what they infer from the same evidence.

### Chapter 4 — The birth of a brain
**Locator:** “The Birth of a Brain,” cortical organization, connectivity, and developmental variation.

Brain development is organized construction influenced by genetic programs, local interactions, and developmental conditions. Large-scale architecture and connection patterns constrain subsequent learning. Genes do not contain a verbatim list of learned words, and experience does not redesign every long-distance pathway without constraint.

**Self-organization:** local interaction rules can produce organized patterns without a detailed blueprint for every element. This is a mechanistic idea to specify, not a replacement for identifying the relevant developmental processes. **Variation** in anatomy and developmental trajectory need not map one-to-one onto a learner's observable performance.

Ch 4’s “Language Highways” distinguishes the existence of organized connections linking posterior language areas with frontal regions from what a listener eventually knows about a particular language. Ch 5 adds an important complication to interpreting change with age. Early production of connections can be followed by selective stabilization and elimination. A lower count at a later age is quite compatible with increasing specialization. Counting connections alone cannot measure how much has been learned.

**Boundary for disability claims:** early candidate-gene/neural-migration accounts in the book do not justify deterministic diagnosis. Brain-based variation and trainability can coexist. For current reading-disability genetics, use the explicitly later evidence and limits in [Reading in the Brain](reference-dehaene-reading-brain.md); do not repeat historical family-risk figures as an individual prediction.

### Chapter 5 — Nurture's share: plasticity has conditions
**Locator:** “Nurture's Share,” synaptic plasticity, perceptual learning, sensitive periods, and deprivation examples.

**Synaptic plasticity** includes changes in connection efficacy and structure; learning-related changes can also involve dendrites, axons, and myelination. A task improvement alone does not identify which biological change occurred. **Hebbian learning** links activity relationships to changed connections in a family of rules; it is not equivalent to the entire error-feedback account.

**Sensitive periods.** The same amount of exposure can have different consequences at different ages. Heightened early plasticity in one system can coexist with more constrained learning later. A claim about a closing window needs evidence for the function in question, the learner’s exposure history and the kind of learning still being tested.

**Enrichment and deprivation:** effects depend on what input or practice was absent, the developmental stage, and the task. An animal deprivation experiment does not establish the dosage or efficacy of a human educational intervention. A broad “more stimulation is better” rule ignores attention, stress, sleep, and the content of the activity.

### Chapter 6 — Recycle your brain
**Locator:** “Recycle Your Brain,” literacy and mathematical education examples.

**Neuronal niche:** a cultural invention is learned through circuits whose prior operations and connections can support the new demand. Learning changes the system while retaining constraints from its history. The account predicts neither arbitrary rewiring nor fixed inability to acquire a new practice.

Reading and exact mathematics connect acquired symbols with preexisting visual, linguistic, spatial, and quantity processes. Shared regional recruitment does not imply that their representations and algorithms are identical. For a learning difficulty, identify the specific mapping that must change rather than prescribing generic “brain training.”

The recycling proposal predicts changes to neighboring visual functions too. In “Reading Recycles the Circuits of Vision and Spoken Language,” repeated observations of the same children bracket the start of reading instruction. Responses to objects, houses and faces were distinguishable before a selective response to print appeared in left occipitotemporal cortex. Face responses changed more gradually, with increasing responses on the right. This sequence bears on reorganization. A loss of the ability to recognize faces would require a behavioral comparison of its own.

**Causal boundary:** differences between schooled and unschooled groups can motivate hypotheses about education, but schooling co-varies with many experiences. Claims that literacy caused a particular change need longitudinal/intervention evidence or a defensible causal design, not an appealing recycling explanation alone.

### Chapter 7 — Attention: select the information that should be learned
**Locator:** “Attention,” Posner's three systems, selective amplification, executive attention, multitasking, and pedagogical cues.

Attention includes distinct functions: **alerting** (readiness/when to attend), **orienting** (selection of relevant information), and **executive attention** (control of operations and competing demands). Asking a tired learner to “focus harder” does not identify which function is limiting. Nor does a gaze trace establish what distinction was encoded.

**Selection changes learning:** the same display can teach different things depending on the feature attended. State the relevant distinction, use cues that direct processing toward it, and test whether learners can apply it without those cues. A striking but irrelevant animation may absorb attention while leaving the intended rule poorly learned.

**Central bottlenecks:** unfamiliar controlled operations compete more than well-practiced routines. Task switching can feel fluent while imposing waiting time or omissions. Reduce concurrent demands during acquisition, while avoiding a universal claim that no two processes can run together. Automatization can change interference, but it must be demonstrated in the relevant tasks.

**A misleading cue can win despite intact arithmetic (Ch 7, “Learning to Attend”).** Mary owns 26 marbles, four more than Gregory. The word *more* invites addition. To recover Gregory’s number the learner must represent who has the larger set, then subtract four to obtain 22. A wrong answer of 30 raises a question about how the operation was selected. It does not yet demonstrate difficulty computing a difference.

### Chapter 8 — Active engagement: generate a model, not just a movement
**Locator:** “Active Engagement,” Held–Hein carousel experiment, critique of pure discovery, curiosity, metacognitive monitoring.

**Active inference in learning, in the ordinary sense used here:** make a prediction, choose a response, explain a relation, or test a hypothesis and compare it with the result. This wording does not identify the book with a specific contemporary Active Inference formalism. Physical activity can accompany engagement, but movement or clicking alone does not establish learning of the intended concept.

**Guided activity versus pure discovery:** Active engagement does not require leaving novices to rediscover a domain without help. Clear explanation and worked demonstrations can coexist with learner prediction and application. Choose guidance according to prior knowledge, error patterns, and task complexity; do not classify an entire teaching tradition by a single label.

**Curiosity / expected learning progress:** learners seek information they expect to make sense of. Material can be uninteresting because it is already mastered or because it seems impenetrable. Break an excessive challenge into a tractable question; let a knowledgeable learner progress. This is a mechanism-oriented hypothesis for adapting difficulty, not a calibrated formula prescribing a universal success rate.

**Guidance also conveys how much remains to discover.** In Schulz’s toy example (“Three Ways School Can Kill Curiosity”), children explore a device with several concealed functions. A teacher’s demonstration of the music box sharply reduces subsequent exploration. A cooperative observer can reasonably infer that an informed teacher would have shown the interesting parts. Successful transmission of one function and decreased search for others can therefore occur together. The educational synthesis preserves a role for explicit instruction while making room for a problem whose solution is still open.

**Metacognition:** confidence in knowing something can diverge from the ability to retrieve or explain it. Require an attempt before showing the solution and compare confidence with actual performance. Familiarity from repeated exposure is weak evidence of transferable mastery.

### Chapter 9 — Error feedback: make the discrepancy informative
**Locator:** “Error Feedback,” Rescorla–Wagner/classical conditioning, grades, retrieval practice, and distributed practice.

**Prediction error** concerns a gap between expectation and observed outcome, not just an overt mistake. In the Rescorla–Wagner account, a fully predicted outcome produces little update; this explains why merely repeating paired events is not always sufficient. A learner who gets a problem correct by guessing can still need corrective explanation, while an informative failed attempt can improve subsequent performance.

**Forward blocking (Ch 9, “Surprise”).** Once a light reliably predicts food, a bell is added and the same food follows both cues. Counting bell–food pairings predicts ample occasion to learn. In the weighted-sum account, the light alone already accounts for the outcome. The joint prediction leaves little error with which to change the bell’s weight. Testing the compound would conceal the difference because the light still works. The decisive question is how much control the new cue acquires on its own.

**Feedback content:** identify the relevant discrepancy and how to correct it. A grade collapses many possible errors into one number and may arrive too late to reconnect with the original reasoning. An answer explanation, a contrastive example, and a new attempt can reveal whether the learner revised the right representation. Non-punitive feedback aims to sustain willingness to attempt and update; humiliation is not an instructional mechanism.

**Retrieval practice / testing effect:** retrieving an answer can strengthen later access and reveal gaps. It differs from using tests only for ranking. Provide appropriate correction when attempts are wrong and adjust the task if the learner lacks prerequisites. A quiz made of familiar options may measure recognition more than the later target behavior.

In the word-list comparison in Chapter 9, all groups had eight short periods. Some spent all eight studying, others replaced two or four periods with tests. At 48 hours the groups with more retrieval opportunities remembered more despite having spent less time restudying. The useful control is the shared time budget. To apply it, show the cue alone before revealing the answer and compare later unaided recall after equal total practice. This contrast does not isolate the separate contributions of effort, correction and deciding what to review next.

**Spacing / distributed practice:** spreading encounters across time can improve durable learning relative to massing under suitable conditions. The interval should relate to the desired retention horizon and current success; the book does not supply a universally optimal schedule. Compare delayed retrieval and transfer, not just how easy a review session felt. Interleaving task types and spacing repetitions are related design choices but not identical manipulations.

### Chapter 10 — Consolidation: stabilize and free capacity
**Locator:** “Consolidation,” reading automatization, sleep/replay, and hidden-rule experiments.

**Automatization** can make a formerly slow, controlled operation efficient enough to support a larger task. In reading, improved access to word forms reduces the burden of serial decoding. Practice effects are task- and item-dependent; a flatter word-length function in a studied range is not a universal absence of length effects.

**Sleep and reactivation.** Participants first learned the locations of 50 pictures, each paired with a sound. Replaying half of the sounds in deep sleep was followed by better memory the next morning for the corresponding locations. The cue can bias which existing associations are retained. There is no test here of acquiring an unfamiliar language during sleep. A complementary-learning-systems interpretation distinguishes rapid episodic encoding from slower integration.

“Discoveries During Sleep” asks a different question. Participants practice a laborious calculation that admits an undisclosed shortcut. The reported sleep comparison concerns how many discover the shortcut later, including comparisons across testing times. Merely accelerating every practiced step would improve time without explaining a switch to the shorter solution. Dehaene takes the switch as a clue to reorganization. It neither identifies the content of a dream nor establishes that every difficult problem benefits from delay.

**Test alternative explanations:** time of day, elapsed time, interference, initial learning, and sleep opportunity must be considered in interpreting a sleep/wake comparison. An observed retention benefit does not uniquely identify replay or hippocampal transfer. Discovering a hidden rule after sleep in one task is evidence about that paradigm, not a guarantee of overnight creativity or improvement for every kind of memory.

## Worked Example
**Reconstruction from Chapter 1, prism adaptation.** A visual displacement makes a reach miss its target. Repeated reaching with information about the error produces compensatory adjustment. After the displacement is removed, an error in the opposite direction reveals that the mapping has changed: the learner was not merely succeeding by the original mapping.

This connects an internal parameter, a perturbation, feedback, and an aftereffect. The example illustrates model adjustment. The editorial caution is that an aftereffect constrains the explanation but does not identify the exact synapses changed, prove a single learning rate for all tasks, or rule out every explicit strategy. Ask what should generalize to another target or effector before claiming a general learning mechanism.

## Decision Rules & Judgment

- Specify what the learner should do after a delay and in a new case before selecting an activity.
- If immediate fluency and delayed performance diverge, test retrieval and transfer, then examine spacing, feedback, and consolidation conditions.
- If learners are busy but cannot explain or apply the rule, redesign the cognitive action rather than adding motion or clicks.
- If novice exploration repeatedly fails, supply structure or an example, then ask for a prediction and application; engagement is compatible with guidance.
- If errors persist, make feedback diagnostic and verify a changed strategy; a repeated score alone cannot tell the learner what to repair.
- If a biological explanation is used to sell instruction, separate mechanistic plausibility from evidence that this intervention improves a defined outcome in this population.
- If a developmental constraint is invoked, identify the function and exposure history; avoid universal age ceilings or biological fatalism.
- If comparing brains and AI, state the learning criterion, resources, and source vintage, and verify the contemporary system rather than relying on the book's title.

## Key Takeaways

1. Learning requires a model, structured evidence, and conditions for useful change; exposure alone is an incomplete explanation.
2. Attention, engagement, feedback, and consolidation identify practical questions, not a guaranteed recipe.
3. Guided explanation and active learner effort can reinforce one another.
4. Durable retention and transfer are stronger targets than immediate familiarity.
5. Brain mechanisms motivate hypotheses about instruction; causal outcome evidence evaluates an intervention.

**Coverage note:** All ten chapters and the concluding educational synthesis are represented. The seven definitions and four pillars retain their source formulations. Extensive anecdotes, historical AI rankings, exact sensitive-period ages, unsupported universal classroom effect sizes, and book-era genetic predictions are omitted or bounded. The delta-rule notation and instructional decision procedure are editorial connections to the existing library, not copied equations or a validated intervention package.
