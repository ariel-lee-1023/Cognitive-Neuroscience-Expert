# Nipraxis: Introduction to Practical Neuroimaging in Python — Matthew Brett et al.
**Format**: md/Rmd (textbook.nipraxis.org) | **Pages**: ~245 | **Sections**: [67 lessons in 7 source groups](https://textbook.nipraxis.org/intro.html) | **Depth**: study

## Mental Model (read first)
Could you explain why a voxel moved, reproduce the number in a map and show what would make either result wrong? A long processing chain can hide a single consequential choice. Preserve enough of the inputs, code and decisions to rerun that choice and challenge its consequences.

Reproduce one small step from its inputs. Decode a field in the image header, follow a coordinate through an affine or compute a contrast from one voxel. Compare the answer with the software output. A disagreement gives you a concrete assumption to investigate.

**Use for** image representation, reproducible analysis, hemodynamic convolution, the general linear model, error control and anatomical checks on registration.

**Coverage note.** The six parts below regroup the course around the analysis problem, image coordinates, reproducibility, the linear model, multiple comparisons and registration. The current site is titled *Practice and theory of brain imaging*. Compressed: Python/NumPy mechanics (`arange`, `allclose`, broadcasting, reshaping, indexing, dunders, list comprehensions, path manipulation), Jupyter and git workflow, module and package structure — general scientific-computing skills that are prerequisites here rather than neuroscience content. The practical linear algebra and image-processing chapters are represented by their conceptual payload rather than their code.

---

## Frameworks & Structure

### Part I: The neuroimaging problem — why process is epistemology
- **Link practice to principle.** Trace a reported effect back through the computations and state what each transformation assumes.
- **Eight disciplines meet in an imaging result.** Anatomy and physiology constrain the proposed signal. Physics, signal processing and image processing affect how it reaches the array. Linear algebra, statistics and data analysis connect that array to an inference.
- **Three ways an analysis becomes difficult to challenge** follow from the examples in “The problem and the plan.”
  1. Familiar terminology makes a step sound plausible even when you could not predict its failure.
  2. A local convention fills the gap. Its original purpose may have disappeared when the scanner, task or data changed.
  3. Many individually defensible choices accumulate. Without a record it becomes hard to tell which choice moved the estimate.
- **Protect time for the hypothesis.** When reconstructing the analysis consumes all available attention, little remains for asking which result could refute the proposal.
- **Make each choice inspectable.** Preserve an intermediate case that can expose a mistake, automate repeated steps and give a collaborator enough information to rerun them.
- **Test received advice.** The maxim *Nullius in verba* applies as much to the analyst’s own familiar script as to a teacher’s recommendation.
- **Expect errors** even from experienced analysts. Choose a case with a known answer, then a realistic case whose expected answer is uncertain. These reveal different weaknesses.
- **The WaveLab reproducibility argument** (Buckheit & Donoho) makes regeneration of the figures a concrete test. Include the environment and instructions that connect inputs to outputs.
- **The integrity test** in Feynman’s “Cargo Cult Science” includes reporting evidence that weakens the preferred reading. An exact rerun can faithfully reproduce a flawed argument.
- **Record decisions as you go.** Reconstructing them after publication loses rejected alternatives and costs time on every later project.
- **Use code to express the proposed operation.** A function with a stated input and output gives a reader something they can inspect and change.

### Part II: What an image actually is
- **Start with a file.** Which bytes tell you the data type, and which numbers locate the array in space?
- **NIfTI-1** (“What is an image?” and “Three-dimensional images, NIfTI”). The exercise inspects the first 352 bytes. The structured header reports `sizeof_hdr = 348`. Keep the number of bytes inspected, the header size and the data offset separate. Decode `datatype` with the correct byte order. The similarly named `data_type` field serves a different purpose.
- **Check metadata against the data.** Verify that dimensions, numerical representation and coordinate information support the operation you plan to perform. A plausible-looking slice can have the wrong orientation.
- **The array progression the course builds through**: 1D → 2D (`reshape_and_2d`) → **arrays as images** → 3D volumes (`arrays_3d`, `images_3d`) → **4D time-series** (`intro_to_4d`) → the **voxels-by-time** reshape (`voxels_by_time`) that turns a 4D dataset into the time × voxels matrix the GLM operates on. **That single reshape is the pivot from "brain picture" to "design-matrix problem."**
- **Affines** (`nibabel_affines`, `nibabel_apply_affine`, `image_header_and_affine`, `images_and_affines`): the affine matrix maps **voxel indices → spatial coordinates**. This is what makes it meaningful to say "MNI 0, 20, 44," what makes two images comparable, and what any resampling must get right.
- **Boolean masking** (`boolean_arrays`, `boolean_indexing`, `boolean_indexing_nd`) as the mechanism for restricting analysis to in-brain voxels.

### Part III: Working reproducibly
- **Modules and the Python path** (`on_modules`, `sys_path`, `module_directories`). Put an operation used in multiple notebook cells into a function with explicit inputs. An importable module or package lets a test exercise that function independently of the order in which the cells ran.
- **Assertions** (`assert`). An enabled Python assertion checks an expression’s truth value. A false result raises `AssertionError`. This permits tests such as `assert len(samples)`, where any positive length passes.
  - Optimization can omit the check entirely. If the analysis must reject empty input even in an optimized run, test for that case explicitly and raise an exception. Reserve assertions for expectations in development and tests.
- **Coding style** — PEP8, with **Pylint** as a checker. The stated benefit is cognitive, not aesthetic: "Once you have learned the guidelines, you will spend less time thinking about formatting and more time thinking about **the algorithm and code structure**."
- **Docstrings** — the **numpy docstring standard**. Four reasons given, and the first is the important one: **"the process of writing the docstring forces you to explain the function to yourself, and therefore write clearer code with better design."** The others: others can read it; `help()` / `func?` retrieve it; Sphinx renders it. **Write the documentation *as* you write the code**, to help you find the cleanest design.
- **Testing** (`on_testing`) and **data validation** (`validating_data`) — verifying that the data you have is the data you think you have, before analyzing it.
- **Floating point** (`allclose`): rounding can make mathematically equal computed results differ. Use a tolerance appropriate to the scale and computation when approximate equality is intended; reserve exact comparison for values whose representation or identity is the property being checked.

### Part IV: Detecting activation — the model, built from primitives
- **Voxel time courses** (`voxel_time_courses`): the signal at one voxel across the run, the unit the whole model operates on.
- **Convolution** (`on_convolution`, `convolution_background`, `convolution_matrices`): implemented rather than invoked. The neural event sequence convolved with the hemodynamic response gives the **predicted BOLD time-course** — the regressor. Convolution is also expressible as a **matrix** operation, which is what connects it to the GLM.
- **Regression** (`on_regression`, `regress_one_voxel`, `regression_notation`) — fit one voxel first, with explicit notation, before generalizing.
- **The GLM in matrix form** — the notation needed to inspect the model:
  $$\vec{y} = \boldsymbol{X}\vec{\beta} + \vec{\varepsilon}$$
  where $\vec{y}$ is the data (time-points), $\boldsymbol{X}$ the **design matrix**, $\vec{\beta}$ the parameters, $\vec{\varepsilon}$ the errors.
- **The t-statistic, written out** — because the point is to know what your software computes:
  $$\hat\sigma^2 = \frac{1}{n - \textrm{rank}(\boldsymbol{X})}\sum e_i^2 \qquad t = \frac{\vec{c}^T\hat{\vec\beta}}{\sqrt{\hat\sigma^2\,\vec{c}^T(\boldsymbol{X}^T\boldsymbol{X})^{+}\vec{c}}}$$
  - **For an estimable contrast** in ordinary least squares with independent, equal-variance errors, the standard error combines estimated residual variance with a factor set by the design matrix and contrast. Compare the design factors before collecting data. Neither the observed coefficient nor a fixed fraction of the eventual t-statistic is known in advance.
  - **Degrees of freedom** are $n - \textrm{rank}(\boldsymbol{X})$ — note it is the *rank*, not the column count, so collinear regressors do not buy you what they appear to.
  - **The contrast vector $\vec{c}$** selects the combination of parameters being tested (e.g. the second row of the parameter array to test a slope against zero).
- **Whole-image estimation** (`whole_image_statistics`, `multi_multiply`): reshape 4D data to **time × voxels** and fit every voxel in one matrix operation. *This is the mass-univariate analysis made mechanically explicit.*
- **`nan` handling as a diagnostic, not a nuisance**: zero-valued out-of-brain time series can produce undefined t-statistics. Inspect how the specific pipeline converts and displays invalid values; do not treat `nan` as a significant p-value. Use an appropriate brain mask and validate finite, in-range p-values before correction and visualization.
- **Hypothesis testing** (`hypothesis_tests`, `mean_test_example`, `numpy_random`) — including simulation-based reasoning about null distributions.

### Part V: Multiple comparisons — the mathematics, derived
- **Family-wise error rate (FWER)**, defined: the Bonferroni threshold "treats a set of tests as one *family*, and the threshold is designed to control the probability of detecting **any** positive tests in the family, if the null hypothesis is true."
- **Šidák correction** starts with independent tests and null p-values uniform on the unit interval.
  - Probability all $n$ tests are *above* threshold $\theta$, **assuming tests are independent**: $(1-\theta)^n$
  - Probability one or more is $\le \theta$: $1 - (1-\theta)^n$
  - Set equal to the desired FWE rate: $\alpha_{fwe} = 1 - (1-\theta)^n$
  - Solve: $\boxed{\theta = 1 - (1-\alpha_{fwe})^{1/n}}$
- **Bonferroni** rests on **Boole's inequality**: the probability of one or more events is no greater than the sum of their individual probabilities,
  $$\mathbb{P}\Bigl(\bigcup_i A_i\Bigr) \le \sum_i \mathbb{P}(A_i)$$
  from which the threshold is simply $\alpha_{fwe}/n$ — "the desired family-wise error rate divided by the number of voxels."
- **Keep the derivations distinct.** The Šidák product formula above uses independence. Bonferroni follows from Boole's inequality without independence and controls family-wise error for valid individual tests under arbitrary dependence. Dependence affects conservatism; it does not make either cluster or permutation inference automatically appropriate. See the [source derivation](https://textbook.nipraxis.org/bonferroni_correction.html).

### Part VI: Space, registration, and its limits
- **Pull resampling** (“Images and affines” and “Resampling with scipy.ndimage”). To move image J onto grid I, visit each output index in I. Map it to the location in J from which the value should be taken, interpolate when necessary and write the result at that index in I. A forward J-to-I voxel transform must be inverted for this lookup. If the mapping already goes I-to-J, inverting it again moves the sample the wrong way.
- **Anatomical variability.** The anterior cingulate exercise uses a single cingulate sulcus in roughly 65% of hemispheres and a second sulcus in the remainder (Vogt et al., 1995). Their relationship to cytoarchitectonic boundaries motivates a local check.
- **Local registration quality.** Nonlinear registration to the MNI ICBM152 template can bring the gross outlines into alignment while leaving uncertainty about the individual location of area 24.

---

## Worked Example — testing whether normalization does what you assume (the anterior cingulate exercise)
A well-aligned brain outline leaves a local question. Where should the estimated borders of area 24 land in this individual?

1. **Inspect each hemisphere.** Identify the sulcal pattern in the individual and the template. If one has two sulci where the other has one, specify which landmarks you think correspond.
2. **Sketch the prediction before viewing the warp.** Draw arrows from the individual’s landmarks to the proposed template matches.
3. **Estimate the region from anatomy.** Using the Vogt diagram, draw the combined subdivisions of area 24 in both hemispheres across five neighboring coronal slices just behind the genu of the corpus callosum. Verify the drawing slice by slice and save the mask.
4. **Keep the registration separate.** The computation can run while you draw. Preserve the original prediction for comparison.
5. **Resample the mask** onto the template grid using the corresponding output-to-input map.
6. **Compare against your prediction, three ways**: warped subject vs. template visually, as an overlay with varying blend; your resampled region on the template; your resampled region on the warped subject.
7. **Interpret the discrepancy.** Compare the transformed estimate with the predicted correspondence. A mismatch can expose uncertain drawing, variable landmarks or poor local registration. Agreement supports that anatomical prediction. Neither image directly measures cellular boundaries.

**Apply the same check elsewhere.** Record what the operation is supposed to preserve, how the comparator was obtained and which errors the comparator itself can make. A known synthetic transform can test code. A hand-drawn landmark tests plausibility under an anatomical assumption.

---

## Decision Rules & Judgment

- **When you notice you are at the "makes-sense" level, say so and stop treating your belief as knowledge.** The test: can you challenge what you were taught, or only repeat it?
- **Challenge one consequential step.** Derive its effect, implement a small case, or compare it with a reference whose uncertainty is understood.
- **Organize for reproducibility from the first day of a project — rigor is hard to retrofit.** Retrofitted rigor costs more and does not transfer to the next paper; built-in rigor compounds.
- **Make the reported result reproducible.** Preserve instructions, code and the inputs or documented access conditions required to regenerate it.
- **Apply Feynman's leaning-over-backwards standard**: report the information that lets others judge your contribution, *including* what cuts against you — not only what points one way.
- **Expect error everywhere and design to catch it.** The relevant expertise signal is worrying more about your own mistakes as you get more experienced, not less.
- **Mask before you model.** Define an appropriate analysis mask and check undefined statistics from constant or invalid time series. Verify invalid-value handling before multiple-comparison correction; a display artifact is not evidence of significance.
- **Read the header separately from the data.** Datatype, dimensions, TR, orientation, and the affine live in metadata that can disagree with your assumptions; verify rather than trust.
- **Separate the two factors in the standard error.** Calculate the contrast-specific design factor for the proposed schedule. Estimate residual variation from the observations.
- **Use rank, not column count, for degrees of freedom.** Adding collinear regressors does not add information.
- **State the assumptions of the correction actually used.** Bonferroni uses a union bound and does not require independence; the Šidák product derivation does. Evaluate dependence, the testing family, and the assumptions of any proposed alternative.
- **Never `assert` for runtime error handling** — assertions are stripped under optimization and you do not control how your code is run. Raise exceptions for expected error conditions; reserve `assert` for development and tests.
- **Choose comparisons for the intended property.** Use justified absolute/relative tolerances for approximate numerical agreement; exact equality remains appropriate when exact representation is the requirement.
- **Document the function's purpose and assumptions as its design becomes clear.** Explain inputs, outputs, and non-obvious behavior; update the documentation when the implementation changes.
- **Make the analysis reproducible from a clean execution.** Extract reused or complex steps into testable modules when useful; a notebook can also be reproducible if dependencies and execution order are explicit.
- **Check registration at the structure that matters.** A whole-brain match leaves specific sulcal correspondences uncertain.

## Key Takeaways
1. **Disorganized analysis is an epistemic problem, not a tidiness problem** — it consumes the capacity you need to ask whether you believe your own result.
2. **The "makes-sense" level is a nameable failure state**: you can repeat the reasoning but not challenge it. Recognizing you are in it is the first step out.
3. **Rigor is hard to retrofit.** Reproducibility built in from the start repays across projects; bolted on afterward it pays once.
4. **An image is an array plus an affine plus a header.** Every spatial claim you make depends on metadata you should verify rather than assume.
5. **Build the GLM from primitives once** — convolution, design matrix, contrast, t-statistic — so you know what your software is computing and where its assumptions live.
6. **Design changes precision.** Compare the precision expected for the particular contrast while holding noise assumptions fixed.
7. **Bonferroni and Šidák have different derivations.** Bonferroni does not require independent tests; the Šidák product formula does. Choose error control for the design and intended inference.
8. **Mask before modeling**: the most "significant" voxels in an uncorrected whole-image map may be outside the brain entirely.
