# Practice and theory of brain imaging — The Nipraxis team

**Format**: online HTML and notebook outputs | **Pages**: 68 web pages | **Sections**: 67 lessons in seven groups plus the introduction | **Depth**: study | **Type**: technical

**Source**: [Nipraxis, Practice and theory of brain imaging](https://textbook.nipraxis.org/intro.html), English online edition, site copyright 2022. Each lesson has a link to its page in the relevant discussion.

## Mental Model (read first)

A voxel statistic depends on a sequence of claims. A particular location supplied this time series, these events predict this response, and this contrast tests this difference. Rebuilding an operation with elementary tools makes its assumptions visible. Keeping enough of the analysis to regenerate the result lets another person challenge those assumptions. (`intro`, `the_problem`, `whole_image_statistics`)

## Frameworks & Structure

### Challenging an imaging result

**The “makes-sense” level.** A familiar explanation may sound convincing while leaving the listener unable to challenge it. Neuroanatomy and physiology, physics, signal and image processing, data analysis, linear algebra and statistics all bear on an imaging result. Gaps in one discipline invite reliance on lab practice. The many choices in even a familiar procedure then become difficult to retrace. Recovering what happened can consume the attention needed to ask what a finding means physiologically or what would disprove the hypothesis. ([`the_problem`](https://textbook.nipraxis.org/the_problem.html), Typical practice and The tyranny of the typical)

**Making a problem simple.** In Rich Hickey’s distinction, familiarity makes an operation easy. Separating the ideas tangled up in it makes it simple. The test of understanding by building is whether one could reconstruct a basic analysis using general scientific tools if the specialized package disappeared. Code expresses both the operations on the data and the conditions under which to repeat, change or omit them. That distinction matters when heterogeneous inputs must be moved, rearranged or repaired. Clicking through a familiar interface can conceal the sequence even from the person who chose it. (`the_problem`, Understanding by building, [`to_code`](https://textbook.nipraxis.org/to_code.html))

**Three checks on trust.**

- The Royal Society’s *Nullius in verba* and Richard Feynman’s account of scientific doubt apply to the teacher and the accepted procedure. A learner can repeat a conclusion and still lack the means to test it.
- Pervasive computational error gives a concrete reason for Buckheit and Donoho’s WaveLab standard. The software environment and instructions that generated a figure belong with the work. Organizing the computation while doing it makes checking and collaboration easier, and the practice carries into the next project. Reconstructing it at publication costs time again on each project.
- Feynman’s *Cargo Cult Science* adds a disclosure obligation. Others need the information that could weaken the proposed interpretation as well as the information supporting it. (`the_problem`, The tyranny of the typical, references Fey69, BD95, DMR+09, Fey74 and MBBP18)

**When the interface absorbs attention.** Write down a puzzling error or task away from the keyboard, work through possible explanations and return to test them. In pair programming the driver types while the navigator observes the work, questions it and offers alternatives. Exchange roles between exercises. The navigator can attend to the logic without also operating the computer. The laptop note-taking study concerns learning from talks and serves here as an analogy for divided attention. ([`surviving_computers`](https://textbook.nipraxis.org/surviving_computers.html))

### Tracking the computation behind a displayed value

**Which process ran?** Python executes the code. NumPy supplies arrays and SciPy supplies scientific routines. Matplotlib handles plotting and NiBabel reads and writes imaging formats. Git tracks the work. The installation choice depends on platform and collaborators. A common distribution simplifies troubleshooting in a class. Checking the working directory, the interpreter version and the course installation test answers three different questions about the setup. An editor can hold a substantial program while the notebook remains useful for small interactive experiments. ([`the_software`](https://textbook.nipraxis.org/the_software.html), [`installation`](https://textbook.nipraxis.org/installation.html))

**Which state produced the output?** The Jupyter web client sends an input to a kernel and displays the result it receives. A blank input prompt has no execution number. A number records the order of execution and pairs an input with its output. An asterisk can mean the kernel is busy, even just waiting. Interrupting a long operation can return control. Restarting replaces the kernel, discarding its variables. The cells that created them must run again before later calculations can use them. ([`more_on_jupyter`](https://textbook.nipraxis.org/more_on_jupyter.html), The prompts and Interrupting, restarting)

**Which expression ran?** A 15% tip on £10.50 and £9.25 together should be near £3. Multiplication before addition gives £11.8875 if only the second price is multiplied and the first is then added. Grouping the two prices before multiplying gives £2.9625 for the tip. The total including the tip is a separate quantity. A comment or text cell can record the intent while the kernel evaluates a different operation. ([`using_jupyter`](https://textbook.nipraxis.org/using_jupyter.html), Alex and Billie)

**Which object changed?** Assignment binds a name to an object. If a second name refers to the same list, replacing an element through one name changes what the other displays. A full list slice creates a new list with the same elements. A tuple disallows element replacement. A comparison with `==` evaluates equality and leaves both operands unchanged. ([`brisk_python`](https://textbook.nipraxis.org/brisk_python.html), Equals, Lists are mutable, Slicing and Tuples)

**Which observations entered the operation?** Index zero selects the first element, −1 the last. A forward slice includes the start and excludes the stop. Likewise `range(5)` generates indices 0 through 4. Within a loop, `continue` skips the rest of one iteration, whereas `break` ends the loop. In a function call, named arguments can expose which defaults changed. A function that reaches the end without returning a result yields `None`, which normally produces no notebook display. (`brisk_python`, Range, loops, Functions and Default values)

### Paths, bytes and the image header

**Locate the input.** A relative path such as `.` depends on the current working directory. Its absolute form locates that directory on the filesystem. Joining path components with `/` makes a new path, as does replacing the final suffix with `with_suffix`. A `glob` pattern selects matching paths and returns a generator. Materializing it as a list reveals the matches. Text can be split into lines, whereas raw bytes preserve the representation needed for a binary header. ([`pathlib`](https://textbook.nipraxis.org/pathlib.html), Selecting files with glob, `brisk_python`, Files)

**Decode the header from the bytes.** The structural image `ds114_sub009_highres.nii` illustrates three different objects. A file holds the bytes. A NiBabel image object interprets the file and exposes its header, shape and coordinate mapping. Calling `get_fdata()` supplies an array for computation. Loading the image object can defer loading the large data array. The file may be a single `.nii` or a compressed `.nii.gz`. The byte inspection here uses the uncompressed file. ([`what_is_an_image`](https://textbook.nipraxis.org/what_is_an_image.html), [`images_3d`](https://textbook.nipraxis.org/images_3d.html), `intro_to_4d`, Saving memory)

The exercise inspects the first 352 bytes. The NIfTI-1 header itself reports `sizeof_hdr` of 348. The prefix examined, the size of the header and the offset to the data are distinct quantities. The numeric `datatype` entry occupies bytes 70 and 71, selected with the half-open slice `[70:72]`. The similarly named `data_type` field is empty here. Decoding those two bytes as a short integer with the corresponding byte order gives the code 16. The displayed little-endian header identifies float32 and 32 bits per voxel. (`what_is_an_image`, binary decoding and printed header)

**Storage and calculation.** For a volume of shape $I\times J\times K$ with $S$ bytes per voxel, the voxel data occupy $IJKS$ bytes before compression. The high-resolution grid is $256\times156\times256$. The file header specifies float32 while the retrieved array in this example has dtype float64. Shape describes how many samples occur along each axis. The datatype controls the representation of each sample. Comparing the grid and the storage type answers a different question from inspecting the array used for numerical work. (`images_3d`, NIfTI and `get_fdata` outputs)

### From trial intervals to events on the scanner clock

**Choose an origin before changing units.** The behavioral table has 320 trials. Its first interstimulus interval measures time from the experimental software start. Each later interval is relative to the preceding stimulus. A cumulative sum gives experiment-relative onsets. Because the scanner started 4,000 ms earlier, add 4,000 ms to each cumulative value. Divide by 2,000 ms per scan only after expressing times relative to the scanner. For intervals of 2,000, 1,000, 2,500 and 1,500 ms, the first four scanner onsets are 6,000, 7,000, 9,500 and 11,000 ms, or 3, 3.5, 4.75 and 5.5 scans. Fractional values carry timing information. ([`numpy_intro`](https://textbook.nipraxis.org/numpy_intro.html), The task and Array mathematics)

**Keep intervals, timestamps and missing responses distinct.** A one-dimensional array of intervals has shape `(320,)` and a common dtype. Adding a scalar shifts every timestamp. Adding an equal-shaped array of latencies pairs each stimulus with the response from the same trial. A response 427 ms after a stimulus at 22,500 ms occurs at 22,927 ms. But zero in this file encodes an absent response. Adding zero merely reproduces the stimulus time. The Boolean comparison `response_times > 0` identifies the response trials. The first 15 trials give just two positive latencies, 427 and 369 ms. Apply those positions to the corresponding onsets to select response events. (`numpy_intro`, Processing reaction times, [`boolean_arrays`](https://textbook.nipraxis.org/boolean_arrays.html))

**A series of coordinates.** `arange` returns an array and allows fractional steps. Multiplying indices 0 through 9 by 0.5 and adding 4 gives ten positions from 4 through 8.5. This construction separates the count, the spacing and the origin. The line plot takes matching horizontal and vertical coordinates. Omitting the horizontal coordinates gives element positions, as in the eight-value intensity profile. ([`arange`](https://textbook.nipraxis.org/arange.html), [`plot_lines`](https://textbook.nipraxis.org/plot_lines.html), `arrays_and_images`)

### Reading dimensions and displays

**Stacking and reshaping answer different questions.** Stacking two vectors of 320 entries along the new axis 1 puts the scanner onset and latency side by side for each trial. Reshaping rearranges the same number of elements under a specified traversal order. In the default order the last index changes fastest. Flattening the first 15 rows of this table gives 30 alternating entries, onset then latency. `ravel` produces a one-dimensional sequence. In a reshape a single −1 asks NumPy to infer that length from the other dimensions and the element count. ([`reshape_and_2d`](https://textbook.nipraxis.org/reshape_and_2d.html), 2D arrays and Reshape and -1)

Stacking two 4 × 3 planes on axis 2 gives shape `(4, 3, 2)`. Fixing the last index recovers one plane. The ordinary array display groups by the first index, putting corresponding values of the two planes next to one another. With values 0 through 23 reshaped to `(2, 3, 4)`, each row-column position uses four successive values across planes. Plane zero therefore contains rows [0, 4, 8] and [12, 16, 20]. A displayed block and a plane perpendicular to the third axis can contain quite different sets of values. ([`arrays_3d`](https://textbook.nipraxis.org/arrays_3d.html), Three dimensions, [`reshape_and_3d`](https://textbook.nipraxis.org/reshape_and_3d.html))

**Three views of values.** A colormap assigns display colors to the array values. A colorbar exposes that assignment. In the 15 × 8 letter image, changing to gray alters the display while the row at index 8 still has peaks of 99 in columns 3 and 4. Thresholding above 50, in contrast, creates a Boolean image. Slicing the first four rows from column 3 onward isolates the dot of the letter. A histogram of all 120 flattened values gives the distribution while discarding their arrangement. ([`arrays_and_images`](https://textbook.nipraxis.org/arrays_and_images.html))

**What a slice shows.** In the structural image, fixing the first index at 127 leaves a 156 × 256 plane. Fixing the second index at 78 leaves a 256 × 256 coronal view in this acquisition. For the displayed middle slice along the third axis, transposing exchanges the two axes and flipping vertically puts the display into the illustrated viewer convention. An orthogonal viewer presents three intersecting planes. The histogram of the entire volume is dominated by background near zero and extends beyond 3,000 in a small number of bright voxels. A histogram confined to values strictly between 0 and 1,000 exposes the intervening distribution. That interval serves a display purpose in this particular image. (`images_3d`)

A figure can contain separate plotting axes. A two-row, one-column arrangement puts two curves one above the other. Each plotting area has its own `Axes` object for lines and images. ([`subplots`](https://textbook.nipraxis.org/subplots.html))

### Matching masks to axes

**A comparison is an array.** A Boolean selection has one truth value per tested position. The count of true entries predicts the number selected. Of six disciplines’ average course-easiness scores, four exceed 3. The same mask selects the four scores or the four corresponding discipline names when their positions agree. On the left of an assignment a mask identifies the locations to replace. ([`boolean_indexing`](https://textbook.nipraxis.org/boolean_indexing.html), Select values and Setting values)

**Combine conditions element by element.** A Python truth test on an array with several elements is ambiguous. Use `logical_and`, `logical_or` and `logical_not` for elementwise operations, or equivalently `&`, `|` and `~` on Boolean arrays. Parenthesize each comparison. In `(first == 1) & (second == 1)` the two tests produce masks before the conjunction. Without grouping the bitwise operator binds earlier, leaving a chained comparison that attempts a single truth test. ([`numpy_logical`](https://textbook.nipraxis.org/numpy_logical.html), Bitwise, brackets)

**Which axes survive?** When a single mask matches the leading axes, those axes collapse into one selection axis with one entry per true position. All remaining axes retain their lengths. For a 4 × 3 × 2 array the examples distinguish three operations. ([`boolean_indexing_nd`](https://textbook.nipraxis.org/boolean_indexing_nd.html), Another summary of the rule)

| Mask alone in brackets | Selection | Resulting shape |
|---|---|---|
| Length 4 with two true entries | Two entire rows, all columns and both planes | 2 × 3 × 2 |
| 4 × 3 with five true entries | Five row-column pairs, both planes for each | 5 × 2 |
| 4 × 3 × 2 with ten true entries | Ten individual values | One axis of length 10 |

A one-dimensional mask can select a different axis when placed there explicitly. With all rows and columns retained, `[False, True]` on the final axis selects the second plane and leaves a length-one plane axis. An integer plane index removes that axis. (`boolean_indexing_nd`, Using 1D Boolean arrays on other axes, `arrays_3d`)

### Voxel histories and reduction axes

**Space and time.** The functional image `ds114_sub009_t2r1.nii` has shape `(64, 64, 30, 173)`. Holding the last index fixed picks one three-dimensional volume. Holding the spatial indices at (42, 32, 19) and varying the last yields a 173-value voxel time course. Averaging over that last axis produces a mean image. Applying a maximum across the whole array instead gives one number, 6,793 in this run. ([`intro_to_4d`](https://textbook.nipraxis.org/intro_to_4d.html))

**Reduction removes the axis that varies.** Think of a sum or mean as collecting a one-dimensional slice while keeping all other indices fixed, then replacing the slice with a scalar. For a 2 × 3 matrix, summing over axis 0 produces three column totals. For a 2 × 3 × 4 array, summing over axis 2 produces 2 × 3 totals. Array methods and NumPy functions often express the same calculation, as with `a.sum()` and `np.sum(a)`. ([`array_reductions`](https://textbook.nipraxis.org/array_reductions.html), [`methods_vs_functions`](https://textbook.nipraxis.org/methods_vs_functions.html))

**A check on vectorization.** Multiplying the three spatial lengths gives 122,880 positions per volume. Flattening those axes while retaining time as the last axis puts each voxel’s time course in one row. This representation suits an operation that treats each voxel separately. The spatial mean at each time is a reduction over axis 0 of this 122,880 × 173 array. Alternatively, extract each 3D volume and average all its voxels. The first mean is about 414.4011. The two 173-element results agree to floating-point tolerance. This comparison tests the volume means. ([`reshape_and_4d`](https://textbook.nipraxis.org/reshape_and_4d.html), [`voxels_by_time`](https://textbook.nipraxis.org/voxels_by_time.html))

**Restoring an axis for subtraction.** A 4 × 3 array gives four row means when reduced over axis 1. The result has shape `(4,)`. To subtract each mean throughout its own row, add a final axis with `[:, None]` or `[:, np.newaxis]`, giving `(4, 1)`. Adding the axis at the beginning instead gives a row. Broadcasting uses the singleton column repeatedly across all three columns. Explicitly taking the outer product of the four means and three ones produces the same replicated values at the cost of a full temporary array. Recompute the four row means after subtraction. Each should be near zero. ([`newaxis`](https://textbook.nipraxis.org/newaxis.html), [`subtract_means`](https://textbook.nipraxis.org/subtract_means.html))

**Products and shapes.** The vector dot product sums matched products. For vectors 0 through 4 and 10 through 14 it gives 130. Matrix multiplication takes each row of the left matrix against each column of the right. A 2 × 3 times a 3 × 2 yields four such sums. A 1 × 3 row times a 3 × 1 column yields a 1 × 1 array. Reversing the order gives an outer product, with the nine pairwise products laid out in a 3 × 3 array. Elementwise multiplication alone performs no summation. ([`dot_outer`](https://textbook.nipraxis.org/dot_outer.html), Vector and matrix dot products, The outer product)

Taking one column with an integer index yields a one-dimensional vector. When paired with a matrix, `@` treats such a vector on the left as a row and on the right as a column. The result in either case is one-dimensional. Supplying a two-dimensional row or column explicitly keeps the singleton dimension available for the next operation. (`dot_outer`, Dot, vectors and matrices)

### Which code ran and from where?

**A shared operation needs one definition.** A mean across voxels in each volume gives a series suited to checking unusual volumes. In `ds107_sub012_t1r2.nii`, flagging deviations below minus two standard deviations gives indices 6, 12, 49, 50 and 69. The intended two-sided calculation compares the absolute deviation with twice the standard deviation and also finds index 165. The rule changed which volumes were flagged. Correcting a copied function in one notebook leaves the other copy intact. A shared module lets the notebooks call one corrected and tested function. ([`on_modules`](https://textbook.nipraxis.org/on_modules.html), Introducing modules)

**Importing and executing.** Importing a new module executes its top-level statements, including any unguarded calculations. Importing it again in the same process usually finds the loaded module. Editing the file on disk need not change what the existing session runs. Reloading with `importlib.reload` executes the edited module. The demonstration changes a printed result from doubling 2 to doubling 13, and the new result of 26 appears on reload. (`on_modules`, Changing the module, reloading)

The value of `__name__` is the module name on ordinary import and `"__main__"` on direct execution. Guarding the report with the latter test lets the file provide functions on import and print its outlier indices when run as a script. In the command-line version the script name occupies `sys.argv[0]` and the first supplied argument selects the image. Running the same calculation on `ds114_sub009_t2r1.nii` flags index 0. These are outcomes of a particular diagnostic on two series. (`on_modules`, On scripts and Command line arguments)

**Finding the file.** The illustrated script and its helper live in sibling directories. The module file exists but its containing directory is absent from `sys.path`. Appending that directory in a notebook fixes the import in the notebook process. A separate terminal process still fails. Appending a relative directory inside the script works only where that relative name resolves correctly. Constructing the helper directory from the script’s own `__file__`, through its parent to the sibling directory, works from both launch locations in the example. Installation as a package is another route to making it importable. ([`sys_path`](https://textbook.nipraxis.org/sys_path.html))

**Exposing a function.** An ordinary package with `__init__.py` can hold several modules. In the example the function is first accessible through the imported submodule. A relative import from that submodule in the initializer exposes the function directly on the package. The running interpreter still raises `AttributeError` until the package is reloaded. Then both access routes give 90 for the argument 9. ([`module_directories`](https://textbook.nipraxis.org/module_directories.html), Making mydirmod into a module)

**Readable design.** Consistent formatting leaves attention for the algorithm. Pylint can check some PEP 8 conventions. A docstring, a string literal at the start of a function, class or module, makes the writer formulate its purpose during design. Users can consult it through `help`, an IPython question mark or the object’s `__doc__` attribute. A standard format such as the NumPy docstring convention also allows tools such as Sphinx to generate documentation. ([`coding_style`](https://textbook.nipraxis.org/coding_style.html), [`docstrings`](https://textbook.nipraxis.org/docstrings.html))

### What the tests must distinguish

**Choose inputs on which the mistake matters.** The intended operation takes the first argument modulo two, then divides the remainder by the second argument. Using an equality comparison in place of an assignment silently discards a truth value and leaves the numerator unchanged. First arguments 0 and 1 happen to equal their remainders. Both tests pass. For arguments 3 and 3 the faulty function gives 1 and the expected value is one third. The failing assertion identifies the discrepancy. Replacing the comparison with assignment makes that test pass. Keeping the test, in the module or a separate test module collected by pytest, lets later changes face the same comparison. Success on a few inputs also leaves open behavior in another configuration. ([`on_testing`](https://textbook.nipraxis.org/on_testing.html), Keep looking for problems and Test modules)

**An assertion tests truth.** A nonempty list or a nonzero number passes an enabled assertion. An empty list, zero or `None` triggers `AssertionError`. Optimization can remove assertions. They express expectations for development, testing or debugging. Raise an exception explicitly when an anticipated runtime condition must stop the operation. ([`assert`](https://textbook.nipraxis.org/assert.html), Warning)

**Numerical comparisons.** The approximation 3.1415926 fails exact equality with the numerical value of $\pi$ but passes the illustrated `allclose` test, also when paired with its double. A closeness test allows the small discrepancies expected from finite representation. Its tolerance determines how close the values must be. ([`allclose`](https://textbook.nipraxis.org/allclose.html))

**Randomness in a repeatable test.** A random number generator carries state. Two successive 4 × 2 draws of normal values from a generator initialized with seed 42 start near 0.3047 and −0.0168. A second generator started with the same seed and given the same calls reproduces those arrays in order. Seeding sets the starting state of the sequence. Consecutive calls advance it. ([`numpy_random`](https://textbook.nipraxis.org/numpy_random.html), Making random numbers predictable)

### Correlation with an on-off prediction

An fMRI signal follows neural activity through a hemodynamic response. Two models intervene between an event and the measured time course. One predicts the neural activity evoked by the event. The other predicts how the hemodynamic signal responds to that activity. A binary task indicator embodies a particular assumption about the first stage. (`on_convolution`, Neural and hemodynamic models)

In the first comparison at voxel (42, 32, 19), one atypical initial volume is removed from the 173-volume run. The task indicator is made on the original grid with repetition time (TR) 2.5 seconds, then its first entry is removed as well. Each of the remaining 172 observations corresponds to an on or off value. The off-diagonal entry in the two-series correlation matrix is about 0.54285. The ones on the diagonal are self-correlations. ([`voxel_time_courses`](https://textbook.nipraxis.org/voxel_time_courses.html))

For series with nonzero spread, subtract each series’ own mean and divide by its own standard deviation. With the divisor $n$ used for the variances in this calculation, the mean of the products of corresponding standardized scores gives the correlation,

$$
r=\frac{1}{n}\sum_i z_{x,i}z_{y,i}.
$$

The separate calculation reproduces the off-diagonal entry to floating-point precision. It measures correspondence with the specified on-off series. A delayed response to a neural event calls for a different predictor. (`voxel_time_courses`, A reminder on correlation, `convolution_background`)

### Building and sampling a hemodynamic predictor

**Choose the input.** A visual stimulus beginning at 4 seconds and lasting 5 seconds can be represented by a boxcar, with constant firing above baseline from 4 up to 9 seconds. A gradual rise or an initially high response that decays would give different neural inputs. For a very brief event, replace the sustained interval with an impulse at one sample. A hemodynamic response function (HRF) gives the predicted response at each delay after a unit impulse at time zero. An average over many brief events can supply an empirical estimate. ([`on_convolution`](https://textbook.nipraxis.org/on_convolution.html), The neuronal firing model and The impulse response)

**Shift, scale and add.** Under time invariance the same impulse at a later onset produces a shifted copy of the same response. Under linearity a doubled input doubles that response and overlapping contributions add. Thus impulses of sizes 2, 1 and 3 at 4, 10 and 20 seconds contribute copies of the HRF shifted to those times and weighted by those sizes. On a 0.1-second grid a 0.5-second event can be represented by five adjacent inputs. Each contributes its own shifted response. This treatment of duration is a modeling assumption. (`on_convolution`, Building the hemodynamic output from the neural input)

For discrete input $u$ of length $N$ and sampled response $h$ of length $M$, initialize the output to zero. For each $i$, add $u_i h$ into the $M$ output positions beginning at $i$. Equivalently, with $h$ zero outside its sampled range,

$$
b_k=\sum_{i=0}^{N-1}u_i h_{k-i}.
$$

The final input at index $N-1$ contributes through index $N+M-2$. This explains why full convolution gives $N+M-1$ outputs and why a vector confined to the input length loses a tail. (`on_convolution`, Working out an algorithm)

**Choose the response shape.** A smooth mathematical approximation can avoid carrying measurement noise from an empirical response into the predictor. The shift-and-add demonstration uses $t^{8.6}\exp(-t/0.547)$. The separate scanner-grid calculation uses gamma densities $g_k$ with shape $k$. It forms $v(t)=g_6(t)-0.35g_{12}(t)$ and scales the sampled values by $0.6/\max(v)$. The later component produces an undershoot. These are two illustrative response models. (`on_convolution`, The impulse response, [`convolution_background`](https://textbook.nipraxis.org/convolution_background.html), Constructing a hemodynamic response function)

**Match acquisition times.** Sampling the second function from zero up to but excluding 30 seconds at 2.5-second intervals yields 12 kernel samples. The 173-value neural series gives 184 values after full convolution. Index 172 corresponds to 430 seconds, the final volume onset. Index 173 falls at 432.5 seconds. Removing the 11 tail values preserves the prediction through the final observed time. The convolved series is saved to six decimal places and read back for an approximate comparison. (`convolution_background`)

**Events between acquisitions.** The original task blocks last 12 TRs. A separate event schedule includes starts at 1.34 and 5.104 TRs and amplitudes from 1 to 3. Rounding to the nearest volume onset can displace an event by as much as half a TR, here 1.25 seconds. In the linear model an amplitude of 3 predicts three times the response to amplitude 1 under the same timing. ([`non_tr_onsets`](https://textbook.nipraxis.org/non_tr_onsets.html), event-related condition file)

The finer grid divides each 2.5-second TR into 100 intervals of 0.025 seconds. Convert starts and durations from seconds to scans and multiply by 100, then round to array indices. The first two starts become 134 and 510. Each illustrated duration occupies 120 intervals. Fill the corresponding intervals with the event amplitude. Convolution requires a common physical time step for the neural series and the HRF. A step of 0.01 TR here is 0.025 seconds. Using 0.01 seconds as the step in a gamma density would put 100 lags in one second while 100 neural steps span 2.5 seconds. Trim the result to the 17,300 entries of the input and take positions 0, 100, 200 and so on for the original 173 volume onsets. (`non_tr_onsets`, high-resolution prediction and subsampling)

### Fitting a line to a predictor and an outcome

**Prediction, estimate and residual.** In simple regression each observation pairs a predictor $x_i$ and an outcome $y_i$. The fitted line gives $\hat y_i=b x_i+a$. The slope $b$ is the change in predicted outcome per unit increase in the predictor. The intercept $a$ is the predicted outcome at zero. For observation $i$ the residual $e_i=y_i-\hat y_i$ is the signed vertical distance from the prediction. The model approximates $y_i$ with a line. The decomposition $y_i=\hat y_i+e_i$ holds exactly by construction, even when predictions are poor. ([`regression_notation`](https://textbook.nipraxis.org/regression_notation.html), Fitted values and errors, Approximation and errors)

**Why squares?** In the illustrative twelve-student data the predictor is a skin conductance measure and the outcome a questionnaire score. Start with a slope of 0.9 and intercept 10. Reverse the slope and move the intercept to $10+1.8\bar x$. Both lines give a sum of signed errors near 4.7882 because large errors of opposite signs cancel. The sum of absolute errors separates them, 49.491 versus 67.6568. Squaring gives large discrepancies extra influence. The mean squared errors are about 21.31 and 49.14. For the same observations, minimizing the mean squared error (MSE) and minimizing the sum of squared errors give the same coefficients. ([`on_regression`](https://textbook.nipraxis.org/on_regression.html), A bad measure and A better measure)

**Finding the minimum.** Standardize both variables. With both means at zero, the intercept minimizing squared error is zero for any fixed slope. Varying the intercept at slopes 0.6 and 0.2 demonstrates the same minimizing intercept despite different minimum errors. Searching slopes in increments of 0.001 gives 0.518. The exact least-squares slope in standardized units is the correlation $r$, about 0.517878 here. The small difference reflects the search grid. (`on_regression`, To z-scores)

Undoing the scaling of the outcome multiplies the slope by its standard deviation $s_y$. Undoing the scaling of the predictor divides the slope by $s_x$. Restoring the means translates the line through $(\bar x,\bar y)$, so that

$$
b=r\frac{s_y}{s_x},\qquad a=\bar y-b\bar x.
$$

The recovered slope is about 0.999257 and the intercept 10.071286. Separate searches around the original-scale values and the regression routine agree to their respective precision. This argument concerns one predictor and an intercept. Adding other explanatory variables changes the meaning of a fitted slope. (`on_regression`, Best fit line for the original data, `glm_intro`, Multiple regression)

### Reading a general linear model from its design

**Columns encode the model.** The general linear model (GLM) represents $n$ observations by

$$
y=X\beta+\varepsilon,\qquad \hat y=X\hat\beta,\qquad e=y-\hat y.
$$

The $n\times p$ design matrix $X$ has a row per observation and a column per regressor. The population parameters $\beta$ are unknown. Their sample estimates $\hat\beta$ depend on observed outcomes. A row $[x_i,1]$ applied to a parameter vector containing slope then intercept reproduces the line. Adding age gives a row $[x_i,\mathrm{age}_i,1]$ with distinct coefficients on the continuous predictors. A change in one predictor is now represented with the other term held fixed. ([`glm_intro`](https://textbook.nipraxis.org/glm_intro.html), Simple regression in matrix form, Multiple regression and Population, sample, estimate)

**Estimating the coefficients.** Ordinary least squares minimizes $e^T e$. At the optimum each design column is orthogonal to the residual vector. Premultiplying the decomposition $y=X\hat\beta+e$ by $X^T$ therefore gives

$$
X^T e=0,\qquad X^TX\hat\beta=X^Ty.
$$

With linearly independent design columns, $X^TX$ is invertible and the unique estimate is $(X^TX)^{-1}X^Ty$. More generally, $X^+y$ uses the pseudoinverse. When columns are linearly dependent, many parameter vectors solve the least-squares problem. The pseudoinverse supplies one such vector. Individual entries can depend on the chosen solution. The minimum residual sum of squares in the two-column student example is about 252.926, down from 255.751 for the initial guess. (`glm_intro`, Solving the model with matrix algebra)

**What a contrast names.** A contrast assigns one weight to each parameter in its design order. The scalar $c^T\hat\beta$ estimates the chosen linear combination. With the predictor first and the constant second, the slope has weights $[1,0]$. With the constant first it has weights $[0,1]$. Identical numerical weights can therefore select different parameters in two fits of the same line. (`glm_intro`, Contrasts, `hypothesis_tests`, General linear model reprise)

**Group membership and adjustment.** In the illustrative group model the first four observations belong to Berkeley, the next four to Stanford and the last four to MIT. Three indicator columns, with a single 1 in each row and no separate constant, predict a mean for each group. This is a one-way analysis of variance (ANOVA) design. The three estimates are 10.74225, 11.3355 and 18.03425, the directly calculated sample means. The contrast $[-0.5,-0.5,1]$ compares the third mean with the average of the first two. Its statistic is about 2.34036 and its upper-tail probability about 0.022. (`glm_intro`, Dummy coding and the general linear model)

Analysis of covariance (ANCOVA) adds a continuous covariate to the group model. With the conductance measure in column four, the contrast $[0,0,0,1]$ asks what it contributes after allowing each group its own level. The slope with a common intercept gave $t\approx1.91439$. With the group indicators, the common slope gives $t\approx-0.01066$. Differences in the predictor also occur between groups. Once those levels enter the model, the predictor contributes little in these twelve observations. (`glm_intro`, ANCOVA in the General Linear Model)

**Inspecting the design.** A single intensity scale can hide a column varying between zero and one beside a column spanning a thousand units. For display, rescale the varying columns individually by subtracting each minimum and dividing by its range. The illustrated display function treats ranges no greater than $10^{-8}$ as effectively constant and shows those columns as ones. The resulting image emphasizes variation down each column. (`glm_intro`, Displaying the design matrix as an image)

### From residuals to uncertainty in a contrast

**Two factors determine precision.** Repeating the same task at a voxel gives new realizations of the error and hence different parameter estimates. The ordinary least-squares test here assumes independent, identically distributed normal errors with mean zero and common variance $\sigma^2$. For full column rank the parameter covariance is $\sigma^2(X^TX)^{-1}$. The design and the contrast determine one factor in the variance of the contrast estimate. The residuals provide the estimate of the noise factor. (`glm_intro`, contrast routine, `test_one_voxel`)

Let $r_X=\operatorname{rank}(X)$ count independent design columns. The fit uses $r_X$ degrees of freedom. The residual degrees of freedom are $\nu=n-r_X$. With positive residual degrees of freedom, estimate the error variance from the residual sum of squares (RSS). An estimable contrast has the same value across equivalent least-squares solutions. For a test of that contrast against zero,

$$
\widehat{\sigma}^2=\frac{e^Te}{\nu},\qquad
d_c=c^T(X^TX)^+c,\qquad
SE(c^T\hat\beta)=\sqrt{\widehat{\sigma}^2d_c},\qquad
t=\frac{c^T\hat\beta}{SE(c^T\hat\beta)}.
$$

Adding a linear combination of existing columns leaves the rank unchanged. Once the proposed design and contrast are specified, $d_c$ is known. It allows comparisons of expected precision at a fixed noise variance. Even a common $d_c$ leaves voxel-specific slopes and noise estimates to be measured. ([`hypothesis_tests`](https://textbook.nipraxis.org/hypothesis_tests.html), Unbiased estimate of population variance and t tests using contrast vectors, `whole_image_statistics`)

**The mean as a one-column model.** The standard error of a statistic is the standard deviation of its sampling distribution. Drawing 100,000 samples of ten observations from a large simulated population with standard deviation near 5 gives a standard deviation of sample means near 1.578. The population calculation $5/\sqrt{10}$ gives about 1.581. This sampling variation of a mean differs from the spread of individual observations. With only a sample, the estimate of the standard error itself varies from sample to sample. ([`mean_test_example`](https://textbook.nipraxis.org/mean_test_example.html), What is the standard error of the mean?)

In the paired example each observation is one within-couple questionnaire difference, in the specified male-minus-female direction. There are ten differences. The design consists of ten ones, so $X^TX=10$, $X^Ty$ sums the differences, and the pseudoinverse weights each difference by 0.1. The estimate is their mean, 0.70314. With rank one, dividing the residual sum of squares by nine gives the variance estimate with Bessel’s correction. Its square root is about 1.17719. With contrast $[1]$, the design factor is $1/10$, giving a standard error of 0.37226 and $t\approx1.88885$ on nine degrees of freedom. The one-sample calculation and the GLM agree. (`mean_test_example`, t statistic, SEM and Testing using the general linear model, `hypothesis_tests`)

**Which tail?** In the twelve-observation regression there are ten residual degrees of freedom. The slope estimate of 0.999257 divided by its standard error of about 0.521972 gives $t\approx1.91439$. The contrast routine uses the upper tail $1-F_{t,10}(t)$, about 0.042295. The simple regression output reports about 0.084590 for a two-sided comparison. The fitted line agrees. A comparison in the positive direction and a comparison against departure in either direction assign different tail areas. (`glm_intro`, Contrasts, `on_regression`, Automating the best-slope calculation with Scipy)

**A joint question.** A nested-model F test compares a full design $X_f$ containing the terms under test with a reduced design $X_r$ retaining all the other terms. Fit both to the same observations. Let $q=\operatorname{rank}(X_f)-\operatorname{rank}(X_r)$ and $\nu_f=n-\operatorname{rank}(X_f)$. For positive $q$ and $\nu_f$, compare the reduction in residual sum of squares per added independent dimension with the full model’s residual variance,

$$
F_{q,\nu_f}=\frac{(RSS_r-RSS_f)/q}{RSS_f/\nu_f}.
$$

Dropping the single slope and retaining the constant takes the rank from two to one. Here $F_{1,10}\approx3.66489$, the square of the t statistic for the same slope. The square loses its sign. With several added dimensions the statistic concerns their collective improvement over the reduced fit. (`hypothesis_tests`, F tests)

### Reconciling one voxel with a whole-image fit

**Match each predictor to its observations.** The convolved regression uses voxel (42, 32, 19) and drops four initial volumes to avoid an artifact. Removing the same four entries of the saved hemodynamic predictor leaves 169 pairs. Their correlation is about 0.70446. The earlier correlation of 0.54285 used an unconvolved on-off predictor and dropped just one volume. The two analyses differ in both predictor and sample. ([`regress_one_voxel`](https://textbook.nipraxis.org/regress_one_voxel.html), `voxel_time_courses`)

**Two coefficient calculations.** Multiplying the new correlation by the ratio of signal to predictor standard deviations gives a slope of 31.18551. The mean-based intercept is 2,029.36769. In the matrix fit the convolved predictor comes first and the constant second. The 2 × 169 pseudoinverse applied to the voxel vector gives the same two numbers in that order. The average squared residual is 245.00340. For inference the same residual sum of squares is divided by 167 instead of 169, yielding an estimated error variance of 247.93757. (`regress_one_voxel`, Using correlation-like calculations, [`model_one_voxel`](https://textbook.nipraxis.org/model_one_voxel.html), [`test_one_voxel`](https://textbook.nipraxis.org/test_one_voxel.html))

**Residual spread, slope uncertainty and the test statistic.** The residual standard deviation is about 15.746. The slope standard error, derived from the first diagonal entry of the estimated parameter covariance, is about 2.43128. The slope in units of its own standard error is $t\approx12.82678$. The R fit lists the intercept first and reproduces the slope, its standard error and the residual degrees of freedom. The direct upper-tail subtraction displays 0.0. The simple regression routine reports a two-sided probability around $1.18\times10^{-26}$ and the R table prints $p<2\times10^{-16}$. The displayed zero arises from the finite precision of the subtraction. (`test_one_voxel`, Compare our manual estimation to R, `regress_one_voxel`)

**One design, many time courses.** For a twelve-row design with linear trend and constant, the pseudoinverse has two rows and twelve columns. Applying it to three separate vectors gives three slope-intercept pairs. Stacking the same vectors into a 12 × 3 matrix $Y$ and computing $B=X^+Y$ gives those pairs in three columns of one 2 × 3 matrix. Each row of $B$ corresponds to one design column and each column of $B$ to one data vector. This depends on all three vectors using the same design. ([`multi_multiply`](https://textbook.nipraxis.org/multi_multiply.html))

For the functional image, reshape to voxels by time and transpose to 169 × 122,880. The whole-image design puts the constant first and the convolved regressor second. The coefficient matrix is 2 × 122,880. Contrast $[0,1]$ selects the second row, the slopes. The contrast variance factor is about 0.0238412 for every voxel in this fit. Squaring the residuals and summing down the time axis supplies a separate RSS per voxel, each divided by 167. Equal slopes can therefore yield different statistics. Reshaping a complete result vector to 64 × 64 × 30 restores its grid. (`whole_image_statistics`, Analysis on whole volume, reshaped)

### Defining the tested family and interpreting a map

**An undefined statistic.** At (0, 0, 15) the observed time course is all zero. Both the fitted slope and the residual variance vanish. The ratio $0/0$ gives an undefined statistic (`NaN`), displayed as white at the edge of this unrestricted t map. ([`whole_image_statistics`](https://textbook.nipraxis.org/whole_image_statistics.html), Analysis on whole volume, reshaped)

**A value never tested.** Applying Otsu’s method to the image of temporal means produces an intensity threshold near 849.709 for this run. A mask of values above it selects 21,604 locations. Indexing the four-dimensional data with that spatial mask retains a full series at each selected voxel, giving 21,604 × 169. Transpose, fit and assign the output vector back through the same mask. Only those positions receive calculated t statistics and upper-tail probabilities. Outside the mask the initialized p array still holds zeros. A threshold on the entire array turns those zeros white as well. Those locations have no test result. (`whole_image_statistics`, Analysis on voxels within the brain and Multiple comparison correction)

**The error event.** For a family of $m$ tests under the joint null, the family-wise error event is at least one p-value at or below a threshold $\theta$. With independent uniform null p-values the probability all exceed the threshold is $(1-\theta)^m$. Its complement is the family-wise error probability. Setting that probability to $\alpha$ gives the Šidák threshold

$$
\theta_{\mathrm{Sidak}}=1-(1-\alpha)^{1/m}.
$$

**Why Bonferroni needs no independence.** For two events the union probability equals the sum of the two probabilities minus their intersection probability. Omitting that nonnegative subtraction gives an upper bound. Boole’s inequality extends the bound to the union of all the false-positive events $A_j$. For valid individual tests with each null event probability at most $\theta$,

$$
\Pr\left(\bigcup_j A_j\right)\leq\sum_j\Pr(A_j)\leq m\theta.
$$

Choosing $\theta=\alpha/m$ controls the family-wise error at or below $\alpha$. Overlap among rejection events can make the bound conservative. For ten tests at family level 0.05 the independent-test calculation gives about 0.005116 and Bonferroni gives 0.005. For one test both give 0.05. ([`bonferroni_correction`](https://textbook.nipraxis.org/bonferroni_correction.html), Family-wise error and the two derivations)

The masked family has 21,604 tests, giving $0.05/21{,}604\approx2.31439\times10^{-6}$ per test. That calculation uses the length of the vector of tested probabilities. The zero-filled background in the display contributes no tests to that vector. (`whole_image_statistics`, Multiple comparison correction)

### Estimating simultaneous slices from staggered acquisitions

**The slice order belongs to the run.** The separate `ds108_sub001_t1r1.nii` example has 192 volumes of 64 × 64 × 24 with a 2-second TR. Tor Wager supplied the acquisition order for this study. The scanner acquired the even slice indices 0 through 22, then the odd indices 1 through 23. In the illustrated timing model, each slice takes $2/24$ seconds. The first two adjacent slices in space lie twelve acquisition slots apart in time. Slice 0 is sampled at 0, 2, 4 seconds and so on, while slice 1 is sampled at 1, 3, 5 seconds and so on. ([`slice_timing`](https://textbook.nipraxis.org/slice_timing.html), acquisition order and note 1)

This matters when one modeled hemodynamic time course will be compared with signals from an entire volume. One option is to evaluate the prediction at the actual times for each slice. Slice timing correction instead estimates what the measured series would have looked like at a common set of times. The example uses the beginning of each TR, from 0 through 382 seconds. (`slice_timing`, Slice timing is interpolation in time)

**Interpolate within a voxel’s own series.** Suppose its neighboring measurements are $y_1$ at time $t_1$ and $y_2$ at $t_2$. Linear interpolation assumes a straight segment between them. At an intervening time $t$ the estimate is

$$
\hat y(t)=y_1+\frac{t-t_1}{t_2-t_1}(y_2-y_1).
$$

For the desired value in slice 1 at 2 seconds, use that voxel’s observations at 1 and 3 seconds with equal weights. Slice 0 supplies the target time. Its measured signal contributes neither of those two values. At zero seconds there is no earlier observation in slice 1 to bracket the target. An estimate there extends beyond the observed interval. (`slice_timing`, manual interpolation and first ten time points)

The first-degree spline in the demonstration constructs one function from the source times and values, then evaluates it at the reference times. Repeating the operation over voxel histories keeps the reference slice unchanged and replaces the others with time-adjusted estimates. The selected spatial indices stay fixed during this temporal interpolation. (`slice_timing`, Slice time correction)

### Recovering a displacement and recognizing a false minimum

**Specify what moves.** For motion correction one can use a reference volume and try to match each later one to it. In the `ds107_sub012_t1r2.nii` exercise the first two volumes already look similar. To make the task observable, the slice from the second volume is artificially shifted eight voxels along the first array axis, with zeros filling the exposed strip. Call the target $X$, the moving image $Y$, and a transformed version $Y_t$. For a mismatch function $M$ that decreases with better agreement, the required parameter is

$$
\hat t=\operatorname*{argmin}_t M(X,Y_t).
$$

The rule that generates a candidate image and the rule that scores it play different roles. Both must be specified before choosing how to search. ([`optimizing_space`](https://textbook.nipraxis.org/optimizing_space.html), Formulating the matching problem)

**Choose a mismatch measure.** Signed intensity differences can cancel across pixels. The mean absolute difference makes both directions count. A second measure pairs corresponding intensities after flattening the images and uses their negative correlation. Where matching anatomy is expected to pair dark with dark and light with light, higher positive correlation means lower cost. In the example the original correlation is about 0.9981. After the imposed displacement it is about 0.4463. (`optimizing_space`, Choosing a metric for image mismatch)

**Moving values by a fraction of a voxel.** Integer translations can copy overlapping portions of the arrays. A half-voxel translation generally needs an intensity at a noninteger coordinate. A forward shift of +0.5 on the first axis takes an input coordinate to an output coordinate. To fill an output location, subtract 0.5 on that axis to locate the source. The illustrated order-one resampling interpolates bilinearly in two dimensions. This permits continuous translation parameters even though the stored image lies on an integer grid. (`optimizing_space`, Resampling in 2D)

**Search and starting point.** A discrete search from −25 through 14 voxels suggests a single minimum near −8. Powell’s method starts with a candidate parameter, evaluates transformed images and their costs and searches for a lower value. Starting at zero gives a compensating translation about −7.996 voxels with cost about −0.997, corresponding to a positive correlation near 0.997. Allowing a second translation gives about (−7.996, 0). Its reported progress can omit intermediate one-dimensional searches. (`optimizing_space`, Optimization and More than one parameter)

A broader search from −60 through 49 exposes a second minimum near +44. Starting the continuous optimization at +35 returns +43 with cost about +0.242, despite a successful termination message. Nearby changes fail to improve that answer. The solution near −8 has a lower cost and compensates for the known shift. Even a zero starting parameter can be far from a useful solution when the images start far apart. (`optimizing_space`, Getting stuck in the wrong place)

**Which freedoms were fitted?** A three-dimensional rigid transform allows three translations and three rotations while preserving shape. The volume exercise estimates only the three translations. After imposing shifts (8, 5, 0), the optimizer recovers approximately (−8, −5, 0) for moving the volume back. Resampling looks up source coordinates with the opposite offsets. This checks the translation calculation with a known perturbation. (`optimizing_space`, Full 3D estimate)

### Reading and composing image affines

**From indices to physical coordinates.** An image combines an array with metadata. An image affine maps a voxel coordinate to its location in a spatial coordinate system. For `ds107_sub012_highres.nii`, the printed header has scanner coordinate codes. Its three `srow` fields match the first three rows of the loaded affine. The linear part is the identity and the offset is approximately (−127, −83.3253, −90.0533). This direct reading works for this header. NiBabel extracts an image affine even when the header representation is less straightforward. ([`image_header_and_affine`](https://textbook.nipraxis.org/image_header_and_affine.html))

A NIfTI pair stores voxel data in the `.img` file and the header separately in the associated `.hdr` file. They form one image. A header-only change can then rewrite a small file, but interpreting the data still requires the corresponding header. A single `.nii` keeps them together. (`image_header_and_affine`, NIfTI pair example)

**Scale and offset.** With column-vector coordinate $v$ and transformed coordinate $w$, write $w=Mv+d$. A diagonal matrix $M=\operatorname{diag}(p,q,r)$ scales the coordinates separately. In homogeneous coordinates a fourth entry of one lets a single matrix represent the linear part and translation,

$$
\begin{bmatrix}w\\1\end{bmatrix}=
\begin{bmatrix}M&d\\0&1\end{bmatrix}
\begin{bmatrix}v\\1\end{bmatrix}.
$$

NiBabel’s `from_matvec` builds this matrix from a 3 × 3 linear part and an optional translation. Without the translation the top three positions of the last column are zero. `to_matvec` separates the components. ([`diagonal_zooms`](https://textbook.nipraxis.org/diagonal_zooms.html), [`nibabel_affines`](https://textbook.nipraxis.org/nibabel_affines.html))

For scale factors (3, 4, 5) followed by translation (11, 12, 13), the point (0, 1, 2) maps to (11, 16, 23), and (3, −2, 1) maps to (20, 4, 18). With coordinate triples stored in the rows of $P$, the calculation becomes $(MP^T)^T$ plus a translation broadcast across rows. `apply_affine` accepts arrays with the three coordinates on the last axis, including a full spatial grid with shape $I\times J\times K\times3$. ([`nibabel_apply_affine`](https://textbook.nipraxis.org/nibabel_apply_affine.html))

**Rotations depend on the ordered pair of changing axes.** For a planar rotation about the origin, the rule on a column vector is

$$
\begin{bmatrix}u'\\v'\end{bmatrix}
=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}
\begin{bmatrix}u\\v\end{bmatrix}.
$$

In the right-handed three-dimensional convention, looking down the positive rotation axis toward the origin fixes which ordered pair enters this formula. A rotation around $z$ leaves $z$ unchanged and acts on $(x,y)$. Around $x$ the pair is $(y,z)$, and around $y$ it is $(z,x)$. Thus a rotation around $y$ gives $x'=x\cos\theta+z\sin\theta$ and $z'=z\cos\theta-x\sin\theta$. ([`rotation_2d_3d`](https://textbook.nipraxis.org/rotation_2d_3d.html))

**Compose in application order.** With column vectors the rightmost operation acts first. If $A$ rotates about $x$ by −0.2 radians, $B$ rotates about $y$ by 0.4 radians and $C$ translates by (10, 20, 30), the combined affine $D=CBA$ first rotates about $x$, next about $y$, then translates. The resulting first row is about $[0.9211,-0.0774,0.3817,10]$. The translation occupies the final column because it acts after the rotations. ([`images_and_affines`](https://textbook.nipraxis.org/images_and_affines.html), Affines, inverses)

**Recover an unknown component.** With invertible factors, isolate $A$ by undoing the known later transformations on the left, $A=(CB)^{-1}D$. To recover the part that follows $A$, cancel the initial operation on the right, $CB=DA^{-1}$. For an invertible square matrix the same inverse works on either side of that matrix. It must still be multiplied next to the factor it cancels. In the example, comparing each reconstructed matrix with the original confirms both operations to numerical tolerance. (`images_and_affines`, Manipulating affines with inverses)

### Resampling onto another image’s grid

**The output chooses the lookup.** To move image $J$ onto the grid of image $I$, create an output $K$ on the grid of $I$. For every desired voxel $v_I$, find the corresponding coordinate $v_J$ in the source, interpolate the value of $J$ there and place it at $K[v_I]$. This is pull resampling. An invertible forward map from $J$ to $I$ needs inversion for this purpose. A map already going from $I$ to $J$ is the required lookup. ([`resampling_with_ndimage`](https://textbook.nipraxis.org/resampling_with_ndimage.html), pull and push)

**An implied grid.** The affine resampler uses a linear matrix and an offset applied after the matrix. In the example the desired lookup from the first volume to the second combines a rotation of 0.2 radians about $x$ and an offset of (1, 2, 3) voxels. The second volume supplies the intensities. The default output takes the input shape, here 64 × 64 × 35. Specifying an output shape of 65 × 65 × 36 changes the set of output indices that the matrix and offset must map into the input. The illustrated interpolation order is one. (`resampling_with_ndimage`, Resampling with images of different shapes)

**Two image affines.** Let $A_s$ map the structural grid to millimeter coordinates and $A_f$ map the functional grid to the same physical frame. The calculation for sampling the mean functional data onto the structural grid uses

$$
v_f=A_f^{-1}A_s v_s
$$

in homogeneous coordinates. First map an output structural index through $A_s$. Next use the inverse functional affine to locate the input sample. The structural shape defines the output grid. The functional data provide the values. The calculation presupposes the correspondence represented by the affines. ([`map_coordinates`](https://textbook.nipraxis.org/map_coordinates.html), structural-to-mean voxel matrix and resampled mean, `image_header_and_affine`)

**An explicit grid.** An affine cannot express every nonlinear deformation. A general resampler can instead take one input location for every output voxel. For three spatial dimensions `map_coordinates` expects the coordinate components first and the output grid axes after them. An array of shape `(3, I, J, K)` supplies a triple at `[:, i, j, k]` and implies output shape `(I, J, K)`. (`map_coordinates`)

The affine example gives a way to follow the same lookup through the two interfaces.

1. Generate the structural voxel indices with matrix indexing in `meshgrid`. The stacked coordinates have shape (3, 256, 156, 256). At grid positions (0, 0, 0) and (1, 0, 0) the coordinate triples initially equal those indices.
2. Move the coordinate axis to the end for `apply_affine`. Transform the triples with $A_f^{-1}A_s$.
3. Move the component axis back to the front for `map_coordinates`, then sample the mean functional data. The comparison uses structural plane 150 to display the resampled values and the reference anatomy for both implementations. (`map_coordinates`, meshgrid and axis transpositions, `nibabel_apply_affine`)

### From an initial alignment to a nonlinear registration

**Initial correspondence.** In the DIPY demonstration the individual structural scan is moving and the MNI ICBM152 anatomical template is fixed. Both have voxels outside the brain set to zero to remove skull and face from the matching problem. The subject image used FSL brain extraction, while the template has a supplied brain mask. The initial identity transform still uses both image affines and grid shapes. Overlaying the resampled moving image with the template in three planes shows the correspondence already encoded by the headers. ([`dipy_registration`](https://textbook.nipraxis.org/dipy_registration.html), Affine registration)

**Use the preceding fit as the starting point.** The affine stages use a mutual-information metric with 32 bins. The demonstrated multiresolution schedule uses factors 4, 2 and 1 and smoothing sigmas 3, 1 and 0. These settings accompany this pair of images. (`dipy_registration`, metric and optimization strategy)

| Stage | Starting information | Result inspected in the demonstration |
|---|---|---|
| Translation | Image affines and the two masked volumes | Offsets near (−1.856, 39.657, −22.091) substantially improve the initial overlay. |
| Rigid body | Estimated translation | Joint rotations and translations preserve shape. The additional rotations are small and change the overlay little. |
| Full affine | Rigid estimate | A less constrained linear part with translation is fitted, with the per-level iteration limits raised from (10, 10, 5) to (1,000, 1,000, 100). |

**A local deformation.** Symmetric diffeomorphic registration starts from the full affine. This nonlinear fit uses a three-dimensional cross-correlation metric and a (10, 10, 5) iteration schedule. The resulting mapping warps the moving image to the template grid. Overlaying the warped image with the template shows their spatial agreement. Agreement of a particular anatomical structure requires a local comparison. (`dipy_registration`, Non-linear registration, `anterior_cingulate`)

## Worked Example — Where should area 24 land?

A high-resolution match between an individual structural MRI and the MNI ICBM152 template poses a local question. Which features of the anterior cingulate cortex should correspond across the two images? A prediction about that correspondence is needed to judge the warp. ([Anterior cingulate](https://textbook.nipraxis.org/anterior_cingulate.html), Match brain to template in high resolution and Reviewing anatomy)

**Identify the anatomical alternatives.** About 65% of hemispheres have a single cingulate sulcus in the anatomical account used here (Vogt, Nimchinsky, Vogt and Hof, 1995). The double pattern adds a superior cingulate sulcus and gyrus. Segmentation is another distinction. In the medial surface drawings, a single sulcus can be continuous or divided into three segments. The double pattern can itself be segmented. In the continuous single example there are also secondary sulci. The number of visible grooves alone leaves their correspondence uncertain. (`anterior_cingulate`, Vogt et al., figures 1 and 2)

**Relate the landmark to the region.** The two coronal drawings at comparable levels differ in sulcal depth and in the distribution of areas 24a, 24b, 24c and 32′. In the double pattern, 32′ occupies cortex between the two sulci in the illustration. The three subdivisions of area 24 lie toward the callosal side of that region. These drawings motivate an anatomical estimate from visible landmarks. The region to estimate on MRI combines 24a, 24b and 24c. (`anterior_cingulate`, Vogt et al., figure 3)

1. **Predict the correspondence.** Inspect each hemisphere of the individual and the template separately, using sagittal views to distinguish the sulcal patterns. Sketch the medial surfaces and draw arrows between the landmarks that should match. Preserve the prediction before inspecting the warped anatomy.
2. **Define the region in the individual.** Start on a coronal slice just posterior to the genu of the corpus callosum. Draw the left and right estimates of area 24, combining a, b and c, across five neighboring slices, moving posteriorly one slice at a time. Scroll back through the series to check continuity and omissions. Save the volume of interest and convert it to a NIfTI region image.
3. **Apply the registration.** Estimate the high-resolution nonlinear registration using the subject and template with their brain masks. The computation can run while the region is being drawn. Resample the subject’s region definition into the template grid using the corresponding mapping.
4. **Compare three views.** Overlay the warped individual on the template and vary the blend. Then overlay the resampled region separately on the template and on the warped individual. Compare its location in each with the predicted correspondence.

The relevant outcome is whether the estimated region occupies the expected position relative to both sets of landmarks. The drawings relate folding to possible cytoarchitectonic boundaries. The transferred region remains a prediction about those boundaries. (`anterior_cingulate`, Reviewing anatomy, Vogt et al., *Journal of Comparative Neurology* 359, 490–506)

## Decision Rules & Judgment

| Question | Discriminating check |
|---|---|
| Could the result be regenerated and challenged? | Identify the code and environment that produced the figure, reconstruct the critical operation and include information that could weaken the interpretation. (`the_problem`) |
| Did the edited code run? | Distinguish the imported object in the current kernel from the file on disk. Check the search path in the process actually running the analysis. (`on_modules`, `sys_path`) |
| Could the test pass with the wrong operation? | Use an input for which the incorrect and intended operations give distinct results. Keep the failing example after the repair. (`on_testing`) |
| Is the result per time or per location? | Name the reduced axis. A spatial mask on the first three axes of a functional image retains the time dimension. (`array_reductions`, `boolean_indexing_nd`) |
| Which timing problem is present? | For events between scans, model the input and HRF on a finer common grid before sampling. For staggered slices, account for the slice times in the prediction or interpolate the observed histories to common times. (`non_tr_onsets`, `slice_timing`) |
| What does a small p-value concern? | Reconstruct the contrast in column order, the rank-based degrees of freedom and the chosen tail. For an image, identify the tested locations and the family before interpreting the display. (`glm_intro`, `hypothesis_tests`, `whole_image_statistics`) |
| Which correction follows from the assumptions? | With independent uniform null probabilities the Šidák product gives the stated family level. A union bound provides Bonferroni control without that independence assumption. (`bonferroni_correction`) |
| Which direction should the transform run? | Specify the grid to fill and the image supplying intensities. For pull resampling, transform each output location into the input. (`resampling_with_ndimage`) |
| What does a successful registration establish? | Compare the attained cost with competing minima or an imposed displacement where available. For an anatomical target, compare the warped location with a prediction from the individual and template landmarks. (`optimizing_space`, `anterior_cingulate`) |

## Key Takeaways

1. An inspectable analysis preserves the ability to ask what operation produced a finding and what would count against it. (`the_problem`)
2. Array axes identify which measurements travel together. Image metadata relate their spatial indices to physical coordinates. (`intro_to_4d`, `image_header_and_affine`, `map_coordinates`)
3. A task model and an impulse response jointly generate a hemodynamic prediction under linearity and time invariance. Acquisition times determine which values enter the comparison. (`on_convolution`, `convolution_background`, `slice_timing`)
4. A contrast defines the quantity tested. Its precision depends both on the design and on the estimated noise. Error control across an image additionally depends on which tests constitute the family. (`test_one_voxel`, `whole_image_statistics`, `bonferroni_correction`)
5. Optimization answers a question about a specified mismatch measure. Anatomical correspondence at a particular structure requires a local comparison. (`optimizing_space`, `anterior_cingulate`)
