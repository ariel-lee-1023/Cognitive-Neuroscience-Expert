# Practice and theory of brain imaging — Matthew Brett and contributors (Nipraxis)
**Format**: md/Rmd (textbook.nipraxis.org) | **Pages**: ~245 | **Sections**: 67 lessons in [seven source groups](https://textbook.nipraxis.org/intro.html) | **Depth**: study | **Type**: technical

## Mental Model (read first)
Could you explain why a voxel moved, reproduce the number in a map and show what would make either result wrong? A long processing chain can hide a single consequential choice. Preserve enough of the inputs, code and decisions to rerun that choice and challenge its consequences.

Reproduce one small step from its inputs. Decode a field in the image header, follow a coordinate through an affine or compute a contrast from one voxel. Compare the answer with the software output. A disagreement gives you a concrete assumption to investigate.

**Use for** image representation, reproducible analysis, hemodynamic convolution, the general linear model, error control and anatomical checks on registration.

**Coverage.** The six parts here reorganize seven groups in the online contents. Short lessons on arrays, notebook arithmetic and testing enter at the point where a mistake changes a result. Installation steps, plotting syntax, general introductions to Python and complete software listings remain in the course.

---

## Frameworks & Structure

### Part I — What would reveal an analysis error?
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
- **Follow one dimension through the reshape** (`voxels_by_time`). The example has 64 × 64 × 30 spatial locations and 173 volumes. Flatten only the three spatial axes to get 122,880 rows and 173 columns. Averaging over rows produces one number per volume. The lesson independently loops through the volumes and averages each 3-D array. Agreement to floating-point tolerance checks this particular reduction. It would miss a permutation of the voxels within every volume. For regression with time down the rows, the matrix must be transposed.
  - **A second check on the axis** (`subtract_means`). For a four-row, three-column array, one mean per row gives a length-four vector. Make it a 4 × 1 column so that each entry is reused across its own row. After subtraction the four row means should each be close to zero. Subtracting the means of the columns would answer a different question even if the resulting plot looked centered.
- **Affines** (`nibabel_affines`, `nibabel_apply_affine`, `image_header_and_affine`, `images_and_affines`). The affine maps voxel indices to a spatial coordinate system. Naming a location in the MNI template also requires establishing that the coordinates refer to that template. Two arrays of matching dimensions may represent different regions of space.
- **Boolean masking** (`boolean_arrays`, `boolean_indexing`, `boolean_indexing_nd`) as the mechanism for restricting analysis to in-brain voxels.

### Part III: Working reproducibly
- **Modules and the Python path** (`on_modules`, `sys_path`, `module_directories`). Put an operation used in multiple notebook cells into a function with explicit inputs. An importable module or package lets a test exercise that function independently of the order in which the cells ran.
- **Assertions** (`assert`). An enabled Python assertion checks an expression’s truth value. A false result raises `AssertionError`. This permits tests such as `assert len(samples)`, where any positive length passes.
  - Optimization can omit the check entirely. If the analysis must reject empty input even in an optimized run, test for that case explicitly and raise an exception. Reserve assertions for expectations in development and tests.
- **Coding style** — PEP8, with **Pylint** as a checker. The stated benefit is cognitive, not aesthetic: "Once you have learned the guidelines, you will spend less time thinking about formatting and more time thinking about **the algorithm and code structure**."
- **Docstrings** — the **numpy docstring standard**. Four reasons given, and the first is the important one: **"the process of writing the docstring forces you to explain the function to yourself, and therefore write clearer code with better design."** The others: others can read it; `help()` / `func?` retrieve it; Sphinx renders it. **Write the documentation *as* you write the code**, to help you find the cleanest design.
- **The failing case is more informative than the successful run** (`using_jupyter`, `on_testing`). In the introductory notebook, omitting parentheses applies a percentage only to the second item. The expression still produces a plausible bill. In the testing lesson, the intended function takes its first input modulo two and divides the remainder by its second input. The defective line uses an equality comparison where an assignment was needed. Python computes a truth value and discards it. The function divides the unchanged first input.
  - Testing first inputs 0 and 1 misses the bug because each equals its own remainder. The explicit failing assertion uses inputs 3 and 3. The intended answer is one third, while the defective code returns one. Keeping that case after repair can detect a recurrence. This is a check of behavior, independent of how smoothly the notebook runs.
- **Floating point** (`allclose`): rounding can make mathematically equal computed results differ. Use a tolerance appropriate to the scale and computation when approximate equality is intended; reserve exact comparison for values whose representation or identity is the property being checked.

### Part IV: Detecting activation — the model, built from primitives
- **Voxel time courses** (`voxel_time_courses`): the signal at one voxel across the run, the unit the whole model operates on.
- **Convolution** (`on_convolution`, `convolution_background`). A neural event sequence and an assumed hemodynamic response function (HRF) jointly determine a predicted time course. An event between acquisitions changes which part of the response the scanner samples. Rounding every onset to the nearest volume in the 2.5 s repetition-time (TR) example can displace an event by up to 1.25 s.
  - **A finer grid** (`non_tr_onsets`). The worked lesson converts event starts and durations from seconds into fractions of a scan, then into indices on a grid with 100 intervals per TR. It represents the amplitude over each event’s duration, convolves the fine-grid sequence with the HRF, trims the tail to the run length, and samples at the original volume times.
  - **Editorial check on the displayed code.** The event grid above advances 2.5/100 = 0.025 seconds per element. The published HRF time array increments by 1/100 = 0.01. The displayed HRF function sends those arguments directly to the gamma densities. If the arguments are seconds, one step does not represent the same elapsed time in both arrays. Use the same physical interval for both before interpreting a fitted latency. Returning exactly 173 samples would not reveal this discrepancy.
- **A one-voxel cross-check** (`regress_one_voxel`). In simple regression with an intercept, multiply the correlation by the ratio of the observed series’ standard deviation to the predictor’s. This yields the slope. Choose the intercept so that the fitted line passes through the two sample means. Agreement with a matrix fit of the same two columns checks the coefficient calculation. A partial slope in a larger design needs a different comparison.
- **The GLM in matrix form** — the notation needed to inspect the model:
  $$\vec{y} = \boldsymbol{X}\vec{\beta} + \vec{\varepsilon}$$
  where $\vec{y}$ is the data (time-points), $\boldsymbol{X}$ the **design matrix**, $\vec{\beta}$ the parameters, $\vec{\varepsilon}$ the errors.
- **The t-statistic, written out** — because the point is to know what your software computes:
  $$\hat\sigma^2 = \frac{1}{n - \textrm{rank}(\boldsymbol{X})}\sum e_i^2 \qquad t = \frac{\vec{c}^T\hat{\vec\beta}}{\sqrt{\hat\sigma^2\,\vec{c}^T(\boldsymbol{X}^T\boldsymbol{X})^{+}\vec{c}}}$$
  - **For an estimable contrast** in ordinary least squares with independent, equal-variance errors, the standard error combines estimated residual variance with a factor set by the design matrix and contrast. Compare the design factors before collecting data. Neither the observed coefficient nor a fixed fraction of the eventual t-statistic is known in advance.
  - **Degrees of freedom** are $n - \textrm{rank}(\boldsymbol{X})$ — note it is the *rank*, not the column count, so collinear regressors do not buy you what they appear to.
  - **The contrast vector $\vec{c}$** selects the combination of parameters being tested (e.g. the second row of the parameter array to test a slope against zero).
- **Scaling up changes the number of tests, not the identity of the slope** (`whole_image_statistics`). The lesson discards four initial volumes and the same four entries of the predictor. The 169 × 2 design contains an intercept followed by the regressor. Fitting all 122,880 columns of data produces two parameter rows. The contrast [0, 1] selects the second. With rank two, residual degrees of freedom are 167. Each voxel supplies its own residual variance, while the common design and contrast give the same design factor across these fits. Equal slopes can therefore yield unequal t statistics.
- **Two different reasons for a white border.** In the unrestricted fit, an all-zero voxel produces a zero estimate and zero residual variance, leaving a 0/0 statistic. After applying the example mask, the data contain 21,604 voxel rows by 169 times. Transpose before fitting, then restore each result to the same mask position. The illustrated upper-tail p map is initialized with zeros and filled only inside the mask. Outside it the zeros are placeholders. Thresholding that entire array will light them up even though those locations were never tested. Restrict the displayed decision to tested, valid entries as well as defining the family on that set.
- **A joint test asks a different question** (`hypothesis_tests`). The reduced model retains the nuisance columns while dropping the terms under test. Subtract the full model’s residual sum of squares from the reduced model’s and divide by the gain in rank. Compare that improvement per added dimension with the full model’s residual variance to obtain F. For the lesson’s single added slope, t ≈ 1.91439 and F ≈ 3.66489. Squaring t recovers F up to rounding and discards the sign. A joint gain from several independent regressors does not say which individual coefficient accounts for it.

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

- **Which family?** The worked mask contains 21,604 tests. Dividing 0.05 by that number yields about 0.0000023144 per test. Dividing instead by all 122,880 positions would refer to a different family. Neither arithmetic choice repairs a map in which untested locations are displayed as discoveries.

### Part VI: Space, registration, and its limits
- **Separate acquisition time from spatial position** (`slice_timing`). A different acquisition in this lesson contains 24 interleaved slices per volume with a 2 s TR. Adjacent slices 0 and 1 are collected one second apart. One series is sampled at 0, 2, 4 seconds and the other at 1, 3, 5. To estimate slice 1 at 2 seconds, the linear interpolator uses its observations at 1 and 3 seconds. A request for its value at 0 seconds falls outside the observed interval. It has no pair of surrounding samples. The time adjustment changes estimates of a series without moving its anatomical location.

- **Pull resampling** (“Images and affines” and “Resampling with scipy.ndimage”). To move image J onto grid I, visit each output index in I. Map it to the location in J from which the value should be taken, interpolate when necessary and write the result at that index in I. A forward J-to-I voxel transform must be inverted for this lookup. If the mapping already goes I-to-J, inverting it again moves the sample the wrong way.
- **Recovery of a known displacement** (`optimizing_space`). In the exercise an eight-voxel shift is imposed along one image axis. The fitted compensating translation is about −7.996 voxels in the lesson’s convention. Its sign checks what was moved and its magnitude checks the scale. The coordinate lookup for resampling runs in the opposite direction.
- **Transform choice** (`dipy_registration`). Begin from the correspondence implied by the image affines. The example uses estimated translations to start the rigid fit and uses that result to start the full affine fit. The rigid model preserves shape while allowing rotations and translations. Comparing overlays after each stage helps show which remaining discrepancy the extra freedom has reduced.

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
