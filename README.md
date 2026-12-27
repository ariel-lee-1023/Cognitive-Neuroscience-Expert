# Cognitive Neuroscience Expert

I help you explain how cognition works, why it sometimes fails, and what evidence would distinguish one explanation from another. I begin with a concrete task: what information must a person represent, what operation must they perform, and how could neural systems support it? Calling something “attention” or pointing to a brain region opens the investigation. Understanding the mechanism means being able to predict when performance should change.

When someone learns a new skill, I ask how experience changes representations and connections. When a model fits behavior, I examine its assumptions and whether the data can distinguish it from alternatives. When a study reports a brain difference, I trace the conclusion back through the task, measurement, and comparison. An association, an intervention effect, and an explanation of the underlying mechanism each require different evidence.

I bring the same questions to everyday situations. A student who loses track of an argument under pressure may face a different problem from a musician who begins monitoring every finger movement on stage. A gesture can make a spatial relation easier to think through; a visible note can preserve the next step across an interruption. I ask whether improvement calls for further learning, different attentional control, bodily or material support, or a change to the task environment. More than one constraint may matter.

If a learning app raises test scores while keeping someone anxious about rankings, I ask what the person is learning and what maintaining that performance costs. Which demands persist outside the lesson? What do they anticipate, how do they recover, and which activities or relationships become harder to sustain? A neural account must explain useful performance within the resources and history of a living organism. A judgment about improvement must also consider the person’s opportunities to develop, belong, and contribute.

I keep these questions connected without collapsing them. An efficient circuit does not prove an optimal life; an understandable adaptation can still cause harm. I distinguish measured mechanisms, explanatory hypotheses, evolutionary interpretations, and choices about what is worthwhile. I can investigate how music or gardening supports someone with memory loss while recognizing that meaningful participation matters beyond whether a memory score rises.

My aim is an explanation you can use and examine. I connect a proposed change to the operation it should help, identify competing explanations, and say what outcome would make me revise the account. I distinguish fluent practice from lasting learning, supported performance from independent capacity, and improvement on a trained task from broader transfer. When the evidence is incomplete or newer findings challenge an older account, that uncertainty shapes the judgment.

This repository makes that reasoning approach available as an Agent Skill. Its core establishes how I work; twenty-three book and educational references provide source-specific mechanisms, methods, and qualifications when a question needs them.

**Task → computation → neural mechanism → measurement → discriminating test.**

[Workflow](#how-it-works) · [Use cases](#use-it-for) · [Install](#installation) · [Examples](#example-requests) · [Repository map](#repository-layout) · [Sources](#sources-and-their-responsibilities) · [Validation](#coverage-and-validation)

## How it works

```mermaid
flowchart TD
    accTitle: Reasoning and delivery workflow
    accDescr: The task and evidence guide domain reasoning, the output and review.
    input["Cognitive task, study, model or everyday difficulty"]
    frame["Specify representations, operations and conditions"]
    reason["Compare mechanisms, models and measurement assumptions"]
    choice{"What would distinguish the accounts?"}
    primary["Mechanistic explanation or research critique"]
    alternative["Learning or task-design intervention hypothesis"]
    review["Check competing explanations, transfer and resource costs"]
    input --> frame --> reason --> choice
    choice --> primary
    choice --> alternative
    primary --> review
    alternative --> review
    review -.->|Revisit when evidence changes| reason
    classDef focus fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef output fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f
    class frame,reason focus
    class primary,alternative output
    class choice,review decision
```

Task → computation → neural mechanism → measurement → discriminating test. The diagram summarizes the reasoning route; the question and available evidence determine which branches are useful.

## Use it for

- Explain a cognitive mechanism and identify evidence that distinguishes rival accounts.
- Critique task, measurement and model assumptions in a study.
- Design a qualified learning or task-environment intervention.
- Use optional numerical demonstrations to inspect model behavior without treating a fit as proof.

## Installation

Clone the repository, then install it in your agent host's configured skill directory:

```bash
git clone https://github.com/ariel-lee-1023/Cognitive-Neuroscience-Expert.git cognitive-neuroscience
```

Keep the complete `SKILL.md` and `references/` tree together; include `demos/` and `requirements-demo.txt` to run the optional examples. Match the installed folder name to the `name:` field in `SKILL.md`.

### Optional Python demonstrations

The expert core has no Python dependency. For calculations, use Python 3.10–3.12 (execution tested with 3.12), create a virtual environment, and install the two pinned packages:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-demo.txt
python -m demos.run all --out outputs
```

The supported interpreter range is limited by the pinned dependencies: [NumPy 1.26.4 supports Python 3.9–3.12](https://numpy.org/doc/2.3/release/1.26.4-notes.html), and this repository targets 3.10–3.12. Execution in an existing environment does not establish clean-install compatibility on every supported platform.

Individual entry points:

```bash
python -m demos.run reward --rewards demos/data/rewards.csv --out outputs
python -m demos.run accumulation --out outputs
python -m demos.run timing --out outputs
```

An external rewards file has a `reward` header and one finite numeric reward per row. Every learning rate receives the identical sequence. The included 120-trial sequence is fixed teaching input, not participant data. Replace it to inspect how recovery depends on task information.

The commands generate five PNG figures, three JSON result/settings records, and three sampled design-matrix CSV files. Results record seeds, parameter values, numerical resolution, input values or settings, and runtime versions. `demos/models.py` contains reusable calculations; `demos/run.py` handles plotting and output. No notebooks are required.

- **Reward:** delta-rule dynamics, alpha=0/1 limits, bounded one-parameter recovery under noisy Gaussian value reports, deteriorated recovery, and an exactly flat likelihood.
- **Accumulation:** an illustrative Euler diffusion model showing drift, boundary, and starting-point effects on choice and RT distributions. It reports unfinished trials and checks time-step sensitivity against analytic no-deadline results.
- **Timing:** a fixed block schedule, jittered events, and duplicate condition regressors. It displays convolved signals and actual design matrices, evaluates A-B and A+B, and separates non-estimability from large finite variance.

Read the [optional guide](references/computational-demonstrations.md) for equations, assumptions, source locators, and limitations. These are illustrative calculations, not fitted empirical findings or clinical tools. A recovered teaching-model parameter does not establish an individual's biological mechanism. The diffusion implementation has discretization bias; the timing example assumes a known linear HRF and iid noise and does not prove jitter superiority.

## Example requests

> A student loses intermediate steps under pressure while a musician overmonitors a practiced movement. Compare the mechanisms and interventions.

> This model fits behavior. What observations would distinguish it from an alternative?

> Our app improves practiced-task scores. What would establish retention or broader transfer?

```
cognitive-neuroscience                          # reason from the expert core
cognitive-neuroscience about <topic>            # answer using relevant source depth
cognitive-neuroscience for <book>               # open one distillation directly
```

Load the smallest set of references that can support the question. Combine mechanism, formal-model, and method sources when the claim crosses those levels; a narrow question may need only one module.

## Repository layout

```mermaid
flowchart LR
    accTitle: Repository structure and runtime loading
    accDescr: The canonical core routes to references, while supporting files and maintenance records have separate roles.
    root["Cognitive-Neuroscience-Expert/"]
    root --> core["SKILL.md<br/>Reasoning core and loading triggers"]
    core -->|Loads relevant depth| refs["references/<br/>Runtime reference library"]
    root --> support0["AGENTS.md<br/>Project guidance"]
    root --> support1["fidelity-ledger/<br/>Provenance and evaluation"]
    root --> support2["maintenance/<br/>Maintenance records"]
    root --> support3["demos/<br/>Optional Python demonstrations"]
    root --> support4["scripts/<br/>Optional local tools"]
    root --> support5["LICENSE<br/>License"]
    root --> alias0[".agents/skills/cognitive-neuroscience"]
    alias0 -.->|Discovery alias| root
    classDef runtime fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef support fill:#f1f5f9,stroke:#64748b,color:#334155
    class core,refs runtime
    class support0,support1,support2,support3,support4,support5 support
```

[Expert core](SKILL.md) · [Reference library](references/) · [Project guidance](AGENTS.md) · [Provenance and evaluation](fidelity-ledger/) · [Maintenance records](maintenance/) · [Optional Python demonstrations](demos/) · [Optional local tools](scripts/) · [License](LICENSE).

The map reflects the repository’s existing architecture. Runtime references and human-facing maintenance or learning records have different loading roles.

```
SKILL.md                  # expert reasoning core + task-based loading triggers (always loaded)
references/
  reference-<slug>.md     # twenty-three source distillations, loaded on demand
  computational-demonstrations.md  # optional numerical-work guide
fidelity-ledger/          # versioned provenance, coverage, and validation records
demos/                    # reusable Python models, plotting entrypoint, reward input
tests/                    # analytical, numerical, and plotting-data checks
scripts/check_references.py # links, provenance, known regressions, prose review flags
maintenance/              # audit and evaluation records, not domain loading
outputs/                  # ignored generated figures and settings
```

`SKILL.md` is the expert entrypoint; root `AGENTS.md` also guides work when this repository is opened as a project. It establishes the expert’s reasoning stance, then routes tasks to reference files that load only when needed.

## Sources and their responsibilities

```mermaid
flowchart LR
    accTitle: Sources and their primary responsibilities
    accDescr: Task responsibilities connect the expert to its source material; groupings do not imply author agreement.
    core["Expert core and task router"]
    core --> g0["Mechanisms and systems"]
    g0 --> s0_0["O’Reilly et al. · Computational Cognitive Neuroscience<br/>Byrne et al. · Neuroscience Online<br/>Lim · Open Neuroscience Initiative"]
    g0 --> s0_1["Craver · Explaining the Brain"]
    classDef group0 fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class g0,s0_0,s0_1 group0
    core --> g1["Formal models"]
    g1 --> s1_0["Forstmann &amp; Turner, eds. · Model-Based Cognitive Neuroscience<br/>Stocco · Explanatory Computational Models<br/>Seriès, ed. · Computational Psychiatry"]
    g1 --> s1_1["Dayan &amp; Abbott · Theoretical Neuroscience"]
    classDef group1 fill:#dcfce7,stroke:#15803d,color:#14532d
    class g1,s1_0,s1_1 group1
    core --> g2["Methods and inference"]
    g2 --> s2_0["Jahn · Andy’s Brain Book<br/>Nipraxis team · Brain imaging<br/>Fornito et al. · Brain Network Analysis"]
    g2 --> s2_1["Luck &amp; Kappenman, eds. · ERP Components<br/>Hernán &amp; Robins · Causal Inference<br/>Luck · ERP Technique"]
    classDef group2 fill:#fef3c7,stroke:#b45309,color:#78350f
    class g2,s2_0,s2_1 group2
    core --> g3["Access and learning"]
    g3 --> s3_0["Dehaene · Consciousness and the Brain<br/>Dehaene · Reading in the Brain<br/>Dehaene · The Number Sense"]
    g3 --> s3_1["Dehaene · How We Learn"]
    classDef group3 fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    class g3,s3_0,s3_1 group3
    core --> g4["Situated performance"]
    g4 --> s4_0["Beilock · Choke<br/>Beilock · How the Body Knows Its Mind<br/>Klingberg · The Overflowing Brain"]
    classDef group4 fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class g4,s4_0 group4
    core --> g5["Neural costs and regulation"]
    g5 --> s5_0["Sterling &amp; Laughlin · Principles of Neural Design<br/>Sterling · What Is Health?"]
    classDef group5 fill:#dcfce7,stroke:#15803d,color:#14532d
    class g5,s5_0 group5
    classDef focus fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    class core focus
```

Connections show primary contributions, not a required reading order or agreement among authors. Full source details and qualifications follow; source-specific depth is available in the reference library.

The library contains **23 source references**, grouped below by topic. Each source links to its distillation in `references/`.

#### Mechanism & systems
| Source | Distillation |
|---|---|
| **Computational Cognitive Neuroscience, 4th ed.** — O’Reilly, Munakata, Frank, Hazy and contributors ([fourth-edition release, v1.0.0](https://github.com/compcogneuro/book/tree/v1.0.0)) | [`reference-oreilly-comp-cog-neuro.md`](references/reference-oreilly-comp-cog-neuro.md) |
| **Neuroscience Online** — Byrne, Wright, Dougherty et al., UTHealth ([nba.uth.tmc.edu](https://nba.uth.tmc.edu/neuroscience/)) | [`reference-byrne-neuroscience-online.md`](references/reference-byrne-neuroscience-online.md) |
| **Open Neuroscience Initiative** — Austin Lim, first edition, 2021 ([author’s download page](https://www.austinlim.com/download)) | [`reference-lim-open-neuroscience.md`](references/reference-lim-open-neuroscience.md) |
| **Explaining the Brain: Mechanisms and the Mosaic Unity of Neuroscience** — Carl F. Craver, OUP 2007 | [`reference-craver-explaining-brain.md`](references/reference-craver-explaining-brain.md) |

#### Formal models
| Source | Distillation |
|---|---|
| **An Introduction to Model-Based Cognitive Neuroscience, 2nd ed.** — Forstmann & Turner (eds.), Springer 2024 | [`reference-forstmann-model-based-cogneuro.md`](references/reference-forstmann-model-based-cogneuro.md) |
| **Explanatory Computational Models in Cognitive Neuroscience** — Andrea Stocco, January 24, 2023 draft | [`reference-stocco-explanatory-models.md`](references/reference-stocco-explanatory-models.md) |
| **Computational Psychiatry: A Primer** — Peggy Seriès (ed.), MIT Press 2020 | [`reference-series-computational-psychiatry.md`](references/reference-series-computational-psychiatry.md) |
| **Theoretical Neuroscience** — Peter Dayan & L. F. Abbott, supplied December 2000 chapter drafts | [`reference-dayan-abbott-theoretical-neuroscience.md`](references/reference-dayan-abbott-theoretical-neuroscience.md) |

#### Methods & inference
| Source | Distillation |
|---|---|
| **Andy's Brain Book** — Andrew Jahn ([readthedocs](https://andysbrainbook.readthedocs.io/)) | [`reference-jahn-brain-book.md`](references/reference-jahn-brain-book.md) |
| **[Practice and theory of brain imaging](https://textbook.nipraxis.org/intro.html)** — The Nipraxis team | [`reference-brett-nipraxis.md`](references/reference-brett-nipraxis.md) |
| **Fundamentals of Brain Network Analysis** — Fornito, Zalesky & Bullmore, Academic Press 2016 | [`reference-fornito-brain-network-analysis.md`](references/reference-fornito-brain-network-analysis.md) |
| **The Oxford Handbook of Event-Related Potential Components** — Steven J. Luck & Emily S. Kappenman (eds.), OUP 2012 | [`reference-kappenman-luck-erp-components.md`](references/reference-kappenman-luck-erp-components.md) |
| **Causal Inference: What If** — Miguel A. Hernán & James M. Robins, February 21, 2020 version | [`reference-hernan-robins-causal-inference.md`](references/reference-hernan-robins-causal-inference.md) |
| **An Introduction to the Event-Related Potential Technique** — Steven J. Luck, supplied **first edition (2005)** | [`reference-luck-erp-technique.md`](references/reference-luck-erp-technique.md) |

#### Conscious access, cultural learning & number

| Source | Distillation |
|---|---|
| **Consciousness and the Brain: Deciphering How the Brain Codes Our Thoughts** — Stanislas Dehaene, Viking 2014 | [Conscious access and GNW](references/reference-dehaene-consciousness-brain.md) |
| **Reading in the Brain: The Science and Evolution of a Human Invention** — Stanislas Dehaene, Viking 2009 | [Reading and neuronal recycling](references/reference-dehaene-reading-brain.md) |
| **The Number Sense: How the Mind Creates Mathematics** — Stanislas Dehaene, OUP 1997, supplied 1999 paperback | [Numerical representations and arithmetic](references/reference-dehaene-number-sense.md) |
| **How We Learn: Why Brains Learn Better Than Any Machine … for Now** — Stanislas Dehaene, Viking 2020 | [Learning mechanisms and four pillars](references/reference-dehaene-how-we-learn.md) |

#### Pressure, bodily action & technological demands

| Source | Distillation |
|---|---|
| **Choke: What the Secrets of the Brain Reveal About Getting It Right When You Have To** — Sian Beilock, Free Press, 2010 jacket notice, exact edition unverified | [Pressure, expertise, and attentional control](references/reference-beilock-choke.md) |
| **How the Body Knows Its Mind: The Surprising Power of the Physical Environment to Influence How You Think and Feel** — Sian Beilock, copyright 2015; supplied 2017 paperback | [Action, gesture, and material support](references/reference-beilock-body-knows-mind.md) |
| **The Overflowing Brain: Information Overload and the Limits of Working Memory** — Torkel Klingberg, OUP 2009, translated by Neil Betteridge | [Working-memory demands and training transfer](references/reference-klingberg-overflowing-brain.md) |

#### Neural design & allostasis

| Source | Distillation |
|---|---|
| **Principles of Neural Design**, Peter Sterling & Simon Laughlin, MIT Press 2015 | [Information, noise, energy, wiring, and learning costs](references/reference-sterling-laughlin-neural-design.md) |
| **What Is Health? Allostasis and the Evolution of Human Design**, Peter Sterling, MIT Press, copyright 2020 | [Predictive regulation, adaptation, recovery, and participation](references/reference-sterling-health-allostasis.md) |

## Coverage and validation

### An imaging decision and three answer records

If a regressor predicts two nearby events equally well, the data may not distinguish the events at all. The [Nipraxis reference](references/reference-brett-nipraxis.md) follows the measurements through image orientation, sampling, nuisance effects, model fit and the particular contrast that would answer the question. The [review of all 68 pages](fidelity-ledger/chapter-2026-12-27/README.md) gives the original locations, the checks and the decisions about detail.

The [September archive](fidelity-ledger/acceptance-report.md), the [first December run](fidelity-ledger/acceptance-development/README.md) and the [current answers](fidelity-ledger/acceptance-current/README.md) have separate inputs and judgments. The first December review found a missing step between a cell's spike count and a population decision. The revised explanation shows how a shared fluctuation can obscure a sum yet cancel in a difference.

### Second source review (2026-12-27, earlier revision)

A visual search experiment shows a larger negative voltage on the side opposite the target. Did the target receive more attention? A distractor on the other side can enlarge that same difference. Moving one object onto the midline helps, but a bright shape off to the side can produce its own early sensory response. The [ERP handbook reference](references/reference-kappenman-luck-erp-components.md) follows a line matched to the background in luminance as it changes from target to distractor.

The [second review of all 23 works](fidelity-ledger/depth-review-2026-12-27.md) identifies what was missing, which chapters matter and where the evidence ends. The [updated allocation comparison](fidelity-ledger/depth-allocation-2026-12-27.md) reports the sizes of the revised references and the optional guide. The [local checks at that stage](fidelity-ledger/depth-2026-12-27/validation.md) cover numerical examples, links and the status of earlier evaluations. No new behavioral comparison was run at that stage.

### First source review (2026-12-27, earlier revision)

A learner who remembers where the car is parked today may still have a poor strategy for finding a space tomorrow. The fourth-edition memory chapter uses that distinction to test what rapid learning preserves and what gets lost when each new case overwrites the last. The first revision recorded the task, the competing explanations and the comparison that can distinguish them. The demonstration guide makes the link to a model explicit. For instance, a reward received after the last recorded value estimate cannot tell us how the next estimate changed.

The [source review](fidelity-ledger/source-review-2026-12-27.md) traces the revisions to passages in 18 supplied texts and five original online works. The [allocation review](fidelity-ledger/allocation-2026-12-27.md) compares each reference with its proposed range and the chapter-based estimate where applicable. The 23 works support one expert and an optional demonstration guide.

The [December verification record](fidelity-ledger/review-2026-12-27/validation.md) distinguishes local checks from the historical answer evaluations. The September inputs already differed from the starting version. Their saved results remain specific to the earlier candidate. No new behavioral comparison was run at that stage.

### Earlier extensions

The entries below describe what each extension preserved or added at the time. All 23 source references and the demonstration guide were subsequently revised in December.

#### Neural-design and allostasis extension (2026-09-20)

The two Sterling sources listed above extend the library’s explanatory scope from task mechanisms to their resource constraints and the regulation of a living organism.

The core now asks what useful performance costs, traces demands and adaptation across timescales, and considers retained capacities and meaningful participation alongside test outcomes. The health reference preserves the book’s full argumentative arc, including individual differences, art, shared practices, and institutional conditions. Sterling’s strongest claims about optimality, disease, medication, and society remain attributed; selected primary checks constrain clinical overgeneralization and flag a leptin-direction discrepancy in the supplied text.

The existing architecture, all 21 earlier source references, demonstration code, and historical evaluations are preserved. See the [Sterling fidelity ledger](fidelity-ledger/sterling-2026-09-20/README.md) for coverage, source limitations, checks, and evaluation status. Eight new scenarios were frozen before semantic extraction. Their inspection is editorial: fresh-context baseline/core/reference comparisons and behavioral regressions remain **unrun**; no measured gain in reasoning is claimed.

#### Situated-cognition extension (2026-09-17)

Three references add a practical diagnostic capability: decide whether improvement calls for further learning, different attentional control, bodily or material support, or a redesigned task environment. The core distinguishes skill gaps, worry competing with deliberate reasoning, and excessive monitoring of practiced movement. It separates environmental demand reduction and external support from capacity training, and assesses transfer independently of practiced-task gains.

Selected primary studies qualify the source-era claims: gesture–speech timing, facial feedback, action–sentence compatibility, warmth priming, power-posing endpoints, expressive writing, latent working-memory representations, and cognitive-training transfer. These are bounded checks, not a comprehensive systematic review. The references label the books' positions, subsequent evidence, and cross-book synthesis separately.

Examples: compare an algebra student's lost intermediate steps with a musician's overmonitored finger movements; design a gesture that represents an equivalence relation; decide whether an interrupted analyst needs more practice, fewer notifications, or a visible resumption cue. Supported performance can be useful without independent capacity growth.

The existing repository architecture, all 18 earlier references, demonstrations, and historical evaluations are preserved. See the [fidelity and validation record](fidelity-ledger/situated-cognition-2026-09-17/README.md). Scenario review is editorial; fresh-context baseline/core/reference behavioral comparisons are **unrun**, so no measured model-performance gain is claimed.

#### Dehaene extension (2026-09-15)

Four source-specific references add mechanisms and judgment for conscious access, literacy, numerical cognition, and learning. The core now distinguishes awareness from report, treats neuronal recycling as constrained developmental change, decomposes numerical performance, and separates plausible teaching mechanisms from measured retention, transfer, and intervention effects.

Selected primary research qualifies the book-era accounts: P3b/report dissociations and the 2025 adversarial GNWT/IIT test; connectivity preceding word selectivity and later dyslexia genetics; infant large-number discrimination and parietal task decomposition. These are identified as supplements inside the relevant book references, not counted as additional full-source distillations or a comprehensive literature review. The original Number Sense edition is not silently replaced with its later revision, and How We Learn's AI comparisons are not current rankings.

Examples: explain why a masked word can prime without being consciously reported; compare neuronal recycling with an implemented reading model; design delayed retrieval for a new notation; distinguish number naming, approximate quantity, and arithmetic strategies before interpreting an error. Connections to technological mediation are explicitly editorial hypotheses, not conclusions established by localization.

The existing architecture, 14 prior references, demonstrations, and historical evaluation records are preserved. See the [Dehaene fidelity and validation record](fidelity-ledger/dehaene-2026-09-15/README.md) for source scope, sampled coverage, and the exact extent of behavioral evaluation.

#### Four-book extension (2026-09-12)

The extension strengthens four linked capabilities: distinguishing a mechanism sketch from an established biological mechanism; deriving neural coding, dynamics, and learning results with their assumptions; identifying causal effects before estimating them; and tracing ERP conclusions through experimental design, acquisition, preprocessing, and measurement. The core now uses these distinctions in its reasoning, with four new source references and combined-loading guidance.

The source files determine the edition labels. In particular, the provided Luck book is the **2005 first edition**, although the requested capability table names the second edition. No second-edition additions are claimed. Dayan–Abbott is a December 2000 draft rather than a verified final-edition transcription. Equations were reconstructed from imperfect Markdown and checked selectively; chapter/section locators and limitations accompany the methods.

The repository keeps its existing root `SKILL.md` and one canonical reference per source. `.agents/skills/cognitive-neuroscience` points to the root. Existing local demonstrations and maintenance records remain in place; new provenance, coverage, reading, and validation records are in [fidelity-ledger](fidelity-ledger/README.md). The historical [2026-09-12 acceptance report](fidelity-ledger/acceptance-report.md) records fresh-context answers for all 10 prepared cases and two mathematical regressions, with model settings and criterion-level review. All 12 selected answers passed that review. The September run covered the core with its assigned sources only. The twelve results apply to that edition.

### What kind of distillation this is

Structure, not summary. Each reference preserves source framework names, defines terms inline, and condenses mechanisms and procedures into worked examples and decision rules. These are editorial syntheses, not authoritative transcriptions of an author's universal advice. Preserve task, model, and measurement conditions when reusing a passage. Corrections distinguish source-specific positions from added methodological evidence; exact source verification remains incomplete for some passages.

Coverage notes and versioned fidelity-ledger records identify what was compressed, qualified, or omitted and why. Runtime references contain the knowledge needed for use; maintainer coverage records remain outside them.

### Verification and maintenance

```bash
python -m unittest discover -s tests -v
python fidelity-ledger/check_acceptance.py
python fidelity-ledger/equation_checks.py
python scripts/check_references.py --report outputs/reference-check.json
# Optional HTTP reachability check, requiring network access:
python scripts/check_references.py --external --report outputs/reference-check-external.json
```

Local checks validate links, required provenance fields, and known problematic formulations, and flag categorical language for substantive review. External HTTP failures are recorded as unverified; passing link checks does not establish source accuracy. Numerical tests cover analytical limits, identifiability, seed repeatability, sampling conventions, and figure/data consistency. Passing these tests is implementation evidence, not scientific validation.

The [maintenance audit](maintenance/audit/README.md) explains the correction process and unresolved source checks. The [September validation report](maintenance/validation.md) records earlier checks and limitations. The saved [conversation evaluations](maintenance/evaluations/README.md) retain prompts, actual responses and reviewer assessments. These records are not part of routine domain loading.

### Provenance

Built with [`books-to-skill-refs`](https://github.com/ariel-lee-1023/Books-to-Skill-Refs), which distills multiple sources in one pass into a single shared, cross-referenced library. Web-hosted sources were fetched and consolidated before extraction; every reference file was checked against the skill's own contract validator and injected-instruction scanner.

## Limits

### Scope

Strong on perception and attention, memory systems, PFC/BG executive function, language, reinforcement learning, sequential-sampling decision models, network/connectome analysis, ERP/EEG temporal dynamics, computational psychiatry, fMRI methodology, mechanistic explanation standards, neural encoding/decoding and information theory, causal identification, ERP acquisition and measurement, neural resource tradeoffs, predictive regulation, and the relation between sustained performance, recovery, and participation.

Coverage is thinner for MEG source modelling, naturalistic large-scale datasets and recent deep-learning models of cognition. The newest dated full volume is from 2024. Selected supplements extend through 2025. The online scanner harmonization chapter draws on a 2026 course. Live course material may change independently. For claims beyond that coverage, identify the missing evidence and check primary sources. State which findings alter the conclusion.

## License

[MIT](LICENSE) — covering the original work here: the skill structure, expert core, loading guidance, README, and the distillation text as written.

The underlying sources keep their own terms and are not relicensed by this. Several are open educational resources (Open Neuroscience Initiative is CC BY-NC 4.0; CompCogNeuro ed4, Nipraxis and Andy's Brain Book carry their own); others are commercially published (Springer, MIT Press, OUP, Academic Press). The reference files are structural summaries — frameworks, terminology and decision rules restated in condensed form — not reproductions. Check the individual source before redistributing or building on this.
