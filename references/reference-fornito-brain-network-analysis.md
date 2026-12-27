# Fundamentals of Brain Network Analysis — Alex Fornito, Andrew Zalesky & Edward T. Bullmore
**Format**: md (from pdf, Academic Press 2016) | **Pages**: ~1043 | **Sections**: 11 chapters | **Depth**: study | **Type**: technical

## Mental Model (read first)
Two connectomes can differ before a graph statistic is computed. Define the nodes, the observation that counts as an edge and the threshold that decides which edges survive. The resulting graph is a model of those observations.

Count triangles to describe a graph. To ask whether clustering is surprising, specify which features a comparison network must preserve. A null that fixes density and a null that also fixes each node’s degree answer different questions.

**Reach for this book when you need**: what a graph measure actually means; whether a network difference between groups is topology or an artifact of thresholding; how to define hubs, modules, or rich clubs defensibly; the multiple-comparisons problem at the scale of edges; or generative models of why the connectome is wired as it is.

**Coverage.** All eleven chapters contribute. The emphasis is on how sampling, representation and the proposed communication process determine what a graph comparison can mean. The acquisition catalogue, visualization software, full graph algorithms and classifier implementations are compressed. The inferential consequences of those choices remain in scope.

---

## Frameworks & Structure

### Ch 1: Graphs as models — what the abstraction buys and costs
- **Core idea**: a graph is a deliberately impoverished model of a complex system — nodes and the relations among them, and nothing else. The payoff is that a large body of mathematics becomes available; the cost is everything the abstraction discards.
- **The governing epistemic stance, repeated across the book**: "simple models are still useful, **provided that they are not too simple**." And the field's real challenge, stated at the end of Ch 3: "to determine the **minimal level of detail** required to gain a sufficiently comprehensive understanding of brain structure and function."

### Ch 2 — Changing the node can change the result

**Which population does a node represent?** A node can represent a neuron, a local population or a macroscopic region. For populations and regions, the boundary is part of the model. Anatomical landmarks and functional specialization need not identify the same population. Changing resolution changes both the units compared and which connections lie within a node and disappear from a between-node graph.

**A regional size effect can enter twice (§2.3.1).** A larger parcel offers a larger target for incoming and outgoing tracts. Averaging signals over more voxels can also improve the signal-to-noise ratio of its regional time series. Thus an apparent hub in both tractography and correlation networks need not be two independent confirmations of a special biological role. Both constructions used the same parcel.

**A distance effect can enter before topology (§2.3.2).** A long reconstructed pathway requires more propagation steps, each an opportunity to deviate, especially around intersecting fibers. A scarcity of distant links can reflect both anatomy and measurement. A null model preserving reconstructed edge lengths controls the observed distribution. It does not recover connections missed in the first place.

**What do two correlated measurements share?** The discussion of field potentials and BOLD signals (§§2.2.2, 2.3.3) stresses the population and geometry contributing to each measurement. Even a local increase in the hemodynamic signal can accompany changes in both excitatory and inhibitory activity. Correlation between two such summaries gives no direct sign to a putative synaptic interaction.

### Ch 3: Connectivity matrices and brain graphs — the six properties, and where current methods fail
- **Connectivity matrix** (raw weights) vs. **adjacency matrix** (post-threshold, often binarized). Keep these distinct: nearly every reported topological measure is computed on the *adjacency* matrix, i.e. after a modelling choice.
- **The six properties of an ideal brain graph** — the book's most useful audit checklist:
  1. **Spatial embedding** — trivially available, since connectomes are usually built in a standard stereotactic space.
  2. **Heterogeneity of node properties** — **"commonly ignored in neuroscience."** The field defines each region "purely on the basis of its extrinsic connectivity." The defence offered is real but partial: functional specialization is *largely* determined by connectivity profile (Passingham et al., 2002). The cost is also real: thousands of neuron types at microscale; regional variation in cell density, chemoarchitecture, and signature cell types (cerebellar Purkinje cells, motor-cortex Betz cells). Tractable in *C. elegans*, where sensory/motor/interneuron classes can be distinguished; **not tractable at meso- and macroscale, where "it is difficult to delineate boundaries between nodes in a biologically meaningful way" and "the number of nodes that are delineated can be arbitrary given the lack of clearly defined spatial borders."**
  3. **Weighted connectivity** — readily captured, but "the validity of the weights… as an index of the weight of neuronal connectivity depends on the method used."
  4. **Directionality** — mappable by electron microscopy and tract tracing; **cannot be resolved by non-invasive human structural imaging**. Diffusion MRI in particular cannot recover direction. For functional networks, invasive recording or effective-connectivity models can, but computational burden has limited these to small networks.
  5. **Heterogeneity of edge types** — hard without invasive methods. Examples of doing it: separating chemical synapse from gap-junction networks in *C. elegans*; using **laminar organization of interregional projections** in macaque to distinguish feed-forward from feed-back (Felleman & Van Essen 1991; Markov et al. 2013); tract-tracing plus genetic labelling in *Drosophila* to separate excitatory from inhibitory; distinguishing positive from negative correlations in human fMRI.
  6. **Dynamism** — "traditionally been ignored," most studies analysing a single snapshot. **The consequence, stated plainly: "any cross-sectional snapshot of brain connectivity—be it structural or functional—will only offer a limited picture of brain organization."** Neuronal ensembles synchronize and desynchronize rapidly (Varela et al. 2001) and also show slower multi-timescale dynamics (Buzsáki & Draguhn 2004); fast timescales are accessible to invasive recording, EEG and MEG but **not directly to fMRI**.
- **The practical upshot**: as you demand more properties in the graph, **the set of methods able to deliver it shrinks**. "For example, diffusion MRI cannot be used to resolve directionality."

**Matrix ordering is an implicit comparison (§3.3.1, Figure 3.3).** Grouping rows and columns by hemisphere exposes two within-hemisphere blocks and two between-hemisphere blocks. Aligned homologous regions then produce a visible band of corresponding connections. Reordering the same node labels along both axes can remove that band from view without changing an edge. Evidence for a module requires an explicit comparison beyond the appearance of a sorted matrix.

### Ch 4–5: Node measures, centrality, and hubs
- **Node-level connectivity**: **degree** (number of edges) and **strength** (sum of edge weights) are the primitives; **degree distributions** and **weight distributions** characterize the network globally. Brain networks have **fat-tailed weight distributions** — a fact that later motivates *local* rather than global thresholding.

**Density can determine the average in advance (§4.1.3).** An undirected graph with N nodes, E edges and no loops has degree sum 2E. Mean degree is `2E/N = density × (N−1)`. At fixed N and fixed density the group difference in mean degree is forced to vanish. The distribution of that degree across nodes can still differ, as can the weights. A visibly heavy tail also does not establish scale freedom. The broad-scale alternative in §4.2.3 allows a range of approximate power-law behavior followed by a sharper falloff among highly connected nodes.
- **Centrality** is a family, not a measure: degree, strength, betweenness, closeness, eigenvector and related indices each formalize "importance" differently. **Ch 5's organizing point is that a node can be central on one measure and peripheral on another**, so a hub claim must name its centrality measure.
- **Identifying hub nodes** (5.2) — the practical problem is that there is no natural threshold for "hub." Standard approaches combine multiple centrality measures rather than relying on one, precisely because they disagree.

**Delta centrality (§5.1.4)** asks how much a specified property of the remaining network changes on removing a node. Its ranking depends on that property. A high degree and a large effect on communication after removal are distinct observations. The latter is a perturbation of the graph model and carries its chosen communication assumptions.

### Ch 6: Components, core–periphery, and rich clubs
- **Connected components (§6.1.2).** In a directed graph, ignoring edge direction identifies weak components. Within a strong component every member can reach every other by following directions. Weak connectivity of the whole graph can coexist with failure of return paths. In measured brain graphs, missing links and thresholding can also create components.
- **Core–periphery organization** and **rich clubs** — the rich club is the claim that high-degree nodes are more densely interconnected *among themselves* than expected. **The whole construct is null-model-dependent**: the rich-club coefficient φ(k) is compared against an empirical null distribution of φ(k) values generated from randomized networks (Ch 10). Without that normalization the coefficient rises with k trivially, because high-degree nodes have more chances to connect to each other.

**A clique, a core and a club answer different questions.** A clique requires every pair to be joined. In §6.2.2 a k-core is found by repeatedly removing nodes with fewer than k remaining neighbors. Removing one node can bring another below the threshold. Selecting high-degree nodes once in the original graph therefore need not recover the core. Rich-club analysis asks whether the selected nodes are unusually well connected to one another relative to an explicit comparison. A nonempty k-core alone does not answer that question.

### Ch 7: Paths and communication models — what a "short path" presupposes
- **Walks, trails, paths, cycles**, then **shortest-path routing**, **diffusion processes**, and **navigation**.
- **Shortest paths as description and as explanation.** Computing a geodesic is a property of the specified graph and edge lengths. Interpreting that distance as a transmission cost additionally assumes traffic can follow those routes. A model of communication needs to explain how the required route would be selected.
**Disconnected pairs separate two summaries (§7.2.2, Eq. 7.5).** A pair without a route has infinite shortest-path distance. Including it in an ordinary arithmetic mean of distances gives no finite characteristic length. Global efficiency instead averages reciprocal distances over ordered pairs of distinct nodes, with zero contribution for an unreachable pair. Restricting the calculation to the largest component changes the population of pairs. It can make a fragmented system look efficient by discarding precisely the failures of communication.

**A short route can be hard to find (§7.3).** Search information is `−log₂ P(route)` for a random walker following that route by chance. Many alternative exits along the path lower this probability without adding a hop. The reverse walk can face different choices on the very same undirected edges. Communicability asks a different question, summing contributions from walks of many lengths. Entries of powers of the adjacency matrix count these walks, and the matrix exponential downweights long ones.

**Local navigation (§7.4).** In the acquaintance-chain example, each person selects one contact using local knowledge of the destination. Only some letters arrive. A short mean among the successful chains and a high probability of successful delivery are separate achievements. Interpreting the first without reporting the second obscures failed routes.

### Ch 8: Motifs, clustering, and small worlds
- **Network motifs** — recurring subgraph patterns, counted against a null expectation.
- **Redundancy and degeneracy (§8.2.2).** Duplicate elements can back one another up. Structurally different elements can also overlap in function, potentially meeting other demands when no backup is needed. Triangles can supply alternative routes around a missing link. A count of triangles alone cannot show that either route can perform a specific computation.
- **Network economy** (8.3) — the wiring-cost framing: brain topology reflects a **trade-off between minimizing wiring cost and achieving topological efficiency**, not the optimization of either alone. This is the conceptual bridge to the generative models in Ch 10.

The minimally wired benchmarks in §8.3.2 retain node locations and edge count while favoring short connections. In the cortical and worm comparisons those benchmarks lengthen paths relative to the empirical networks. A longer physical connection can buy a much shorter topological route. Minimizing material and minimizing hops are different optimization problems.
- **Small-worldness is a ratio against a null**, so everything in Ch 10 applies. It is also strongly affected by density, so everything in Ch 11 applies too.

### Ch 9: Modularity — communities and node roles
- **Defining modules** (9.1). Look for denser connections within than between groups. Competing partitions can score almost equally well. Even a repeatable optimum may merge small groups because the expected number of links between them depends on the wider network. Inspect the resolution parameter separately from variation between optimization runs. Raw modularity scores can be misleading across graphs with different numbers of nodes and modules.

**What enters Q (§9.1.2)?** In the undirected configuration-model example, the expected edge contribution between i and j is `kᵢkⱼ/(2E)`. Subtract that expectation from the observed adjacency entry, keep pairs assigned to the same community, sum over ordered pairs and divide by 2E to normalize. Q measures normalized *excess* within-module connectivity. It is not an observed-to-expected ratio. A pair of high-degree nodes contributes less unexpected connectivity than the same adjacency entry between low-degree nodes.
- **Node roles** (9.2) — once a partition exists, nodes can be classified by whether their connections stay within their module or span modules (provincial vs. connector hubs). **This is the construct that carries most cognitive weight**: "integration" claims usually reduce to connector-hub or between-module connectivity claims.
- **Consensus (§9.3.3).** Count for each pair of nodes how often they share a module across runs. The resulting coclassification matrix survives arbitrary permutations of module labels. A consensus within a person summarizes optimization variability. A second consensus across people summarizes between-person agreement. Pooling all runs immediately can conflate these sources of disagreement.
- **Dynamic modularity (§9.4.1, Figure 9.13).** Independent partitions in successive windows ignore temporal dependence. A multilayer model can connect each node to itself in adjacent layers. The coupling now rewards persistence. Apparent stability depends on that coupling as well as on the measured data and within-layer resolution.

### Ch 10: Null models — the inferential core of the whole field
- **Generative models** specify rules for building networks. Reproducing a measured property shows that those rules can generate it, leaving competing rules to test.
- **Two uses of a generative model** depend on which parts of the network are allowed to vary.
  1. **Uncover constraints on wiring** — specify a model that reproduces observed topology; competing models are competing hypotheses about developmental, aging, or disease constraints. "If we find that the **Erdős–Rényi** model provides a poor fit… we should think about other possible models with additional rules."
  2. **Set expectations under the null** — generate an ensemble of random networks, sample the null distribution of the property, and ask whether the observed value is unlikely under it. Null networks also **normalize** measures so they can be compared across datasets.
- **Ask what the comparison rules out.** A rich club could exceed a prediction based on edge count alone yet be unremarkable given the observed degrees.
- **Maslov–Sneppen rewiring** (§10.2.1, Figure 10.4). On four distinct nodes in a simple undirected graph, replace edges A–B and C–D with A–D and B–C. Reject a proposal if either new edge already exists. Each node loses and gains one neighbor. Repeating valid swaps preserves every degree as well as graph size and density. Degree itself cannot be tested against this ensemble.
- **Functional connectivity networks need their own nulls** (10.3), because correlation matrices have structural constraints (e.g. transitivity of correlation) that edge-swapping ignores — randomizing a correlation matrix as if it were a free graph can produce matrices no correlation structure could generate.

The HQS example in §10.3 constructs random covariance matrices matching the mean and variance of the observed off-diagonal covariances and the mean diagonal variance. These constraints address a different problem from preserving node degree. Agreement on those moments need not reproduce all higher-order dependencies or the time structure of the original observations. Specify which properties matter for the statistic being tested.
- **Generative models of the connectome — the substantive findings**:
  - **Exponential distance rule (EDR)**: $p_{ij} \propto e^{-\eta D_{ij}}$, where $D_{ij}$ is physical distance and $\eta$ tunes the distance penalty. **At $\eta = 0$ this reduces to Erdős–Rényi** — so the distance penalty is the single added ingredient. Motivated by empirical negative-exponential decay of connection probability with distance. Ercsey-Ravasz et al. (2013) found EDR reproduced, in a dense 29-region macaque tract-tracing connectome, the asymmetries in unidirectional connections, the three-node motif frequency spectrum, the eigenvalue spectrum, and the core structure.
  - **Axonal growth models** (Song et al. 2014) — seed axons in a modelled cranium, grow along linear trajectories with exponentially distributed lengths, targets set by distance-dependent attraction. Reproduced distance-dependence of edge weights, in/out-degree distributions, clustering distribution, and motif spectrum.
  - **Economical clustering model** (Vértes et al. 2012): $p_{ij} \propto k_{ij}^{\gamma} D_{ij}^{-\eta}$, where $k_{ij}$ is the number of **common neighbours**. **Explicitly a trade-off**: adding an edge between nodes with many shared neighbours completes many triangles, "but this favoritism is tempered by wiring length." $\gamma$ and $\eta$ set the balance and are fitted by **simulated annealing**. **The negative result is the informative one: "simple distance-based or preferential attachment models were not sufficient"** to reproduce degree distribution, clustering and global efficiency of human fMRI networks — a clustering bias was required.
  - **Developmental timing as a constraint** (Nicosia et al. 2013): the neuron–synapse relationship in *C. elegans* undergoes a **phase transition at hatching** ($E \sim N^2$ before, linear after), captured by a model trading a long-range-connection penalty against preferential attachment, where the worm's elongation increases distances and hence the penalty.
  - **The collective conclusion**: this work "**underscored the important role of spatial constraints** in determining brain network organization, while also highlighting a role for additional constraints."

### Ch 11: Statistical connectomics — thresholding and inference
#### Thresholding: the choice that generates most artifacts
- **Before thresholding**, decide whether density differences are a nuisance or part of the phenomenon. Many topological measures vary with edge count.
- **Weight-based thresholding** fixes a cutoff. In Figure 11.1, $\tau = 0.20$ retains 53% of possible links in the patient example and 75% in the control. Different portions of their weight distributions exceed the same cutoff.
- **Density-based thresholding** — let $\tau$ vary per person to fix density $\kappa$. In the same example, matching $\kappa = 0.20$ requires $\tau \approx 0.30$ for the patient and $\approx 0.41$ for the control.
- **Examine the added edges.** The lower cutoff in the patient example admits more weak correlations. If these are spurious and located nearly at random, the resulting graph can look more random under either binary or weighted analysis. This is a possible explanation for a group contrast. The threshold alone cannot establish which weak links are false.
- **Vary both cutoffs.** Matching density can discard a meaningful group difference. Matching weights can leave different edge counts. Show which features persist across the two comparisons and what changes when density itself is the outcome.
- **Group-level thresholds** — retain connections statistically robust across the sample (e.g. one-sample *t*-test against zero). Shown to reduce false positives and negatives in diffusion MRI (de Reus & van den Heuvel 2013). **Two costs**: they reduce inter-individual variability in binary structure, so remaining variation is carried almost entirely by weights; and **"any reconstruction bias that consistently generates a false positive connection across the sample will also be declared significant"** — a one-sample *t*-test cannot suppress consistent false positives.
- **Signed weights** need an explicit decision. A positive edge implies "functional cooperation or integration," a negative one "segregation or antagonism." To keep both, threshold on the **absolute** value and carry polarity into later analyses; to keep only positive connections, threshold the signed matrix directly.
- **Network fragmentation**: stringent thresholds split the network into disconnected components, violating the expected node-connectedness and breaking path-based measures. Fixes: restrict the range of $\tau$/$\kappa$ to values preserving connectedness, or **build up from the minimum spanning tree (MST)**, adding edges in decreasing weight order until the target density is reached — which guarantees node-connectedness by construction.
- **Local thresholding** — motivated by the fat-tailed weight distribution: a global threshold "penalizes" connections to nodes with low average connectivity and misses multi-scale structure.
  - **Disparity filter** (Serrano et al. 2009): normalize each edge weight by the node's strength, then compare against a null in which $k-1$ points are dropped uniformly on the unit interval. **The property to understand before using it**: it "will only declare edges significant when there is considerable heterogeneity in the edge weights attached to a given node." Worked counterexample — a node with three edges each of weight 0.70 gives normalized weights of 0.33 each, exactly the chance-expected spacing, so **none is significant despite high raw correlations**. Hence the name: it filters on *disparity*, not magnitude. Edges may be asymmetric after normalization; retain if significant for either endpoint. Does not enforce a target density.
  - **MST + k-nearest-neighbour graph** (Alexander-Bloch et al. 2010): start from the MST, add edges by increasing $k$ until the target density is reached. Cannot hit a density exactly, since one increment of $k$ may add several edges.

#### Inference
- **Global (omnibus) testing** — test a single global measure (average clustering, global efficiency, Humphries' small-worldness) against diagnosis, age, or ability. **Nonparametric statistics are recommended** because "it is often difficult to know the population distribution of most network measures a priori."
  - **Its failure mode, stated precisely**: "simple and offers insight into global network properties, but **lacks specificity and may lack power when the effect of interest is limited to only a few connections or nodes**. For example, if the clustering coefficient shows a difference at a single node in a network of hundreds of nodes, an omnibus test performed on the average clustering coefficient is unlikely to reveal a significant effect."
- **Mass univariate testing** — the same test run independently across many nodes or edges, yielding a **statistical parametric network** (Ginestet & Simmons 2011). Localizes effects but creates the multiple-comparisons problem at a brutal scale.
  - **The scale asymmetry that determines your correction strategy**: with a family of **nodes**, $J = N$, and "controlling the FDR may provide sufficient statistical power." With a family of **edges**, $J \approx N^2$ — which is why "most connectome-specific multiple comparison procedures have been designed for the case when the family comprises connections."
  - **Error control.** For J tests, a Bonferroni cutoff of α/J targets familywise error. False discovery rate procedures target a different quantity. In a simple undirected graph with no loops, testing every distinct edge gives exactly N(N−1)/2 hypotheses. A test built around subnetworks changes the unit of inference.
  - You may **constrain the family a priori** to a subset of nodes or edges to reduce the correction burden — the network analogue of a confirmatory ROI.

**What a network-based statistic establishes (§11.2, Figure 11.4).** First compute an edge statistic for each distinct connection. Retain edges that pass a chosen component-forming threshold and identify connected components of that statistic graph. They are connected sets of *effects*, which can differ from components of either group’s anatomical graph.

In the group-label example, permute the labels of whole networks under the null, recompute the statistics and components, and record the largest component size each time. Compare an observed component against those maxima. Preserving whole networks retains the within-network dependence. The label exchange must be justified by the design. A stringent primary threshold favors compact strong effects. A lower one can link more diffuse differences.

The network-based statistic here gives weak control of the familywise error rate under the complete null. Rejection applies to the connected set of effects as a whole. Even a striking edge that joins two clusters has no individual significance test from that result. Spatial pairwise clustering changes which effects count as neighbors by using the positions of their endpoints. The subnetwork detected can change even when the edge statistics stay fixed.

**A classifier answers a third question (§11.3.1).** The support vector machine combines connection features to separate labeled training examples. Validation asks whether the fitted combination classifies new individuals. Selecting edges by group difference before reserving validation data would allow their labels to influence the selection. Repeat selection within the training portion of each split. Independent acquisition settings pose a further generalization test. Successful classification in one contrast neither validates every contributing edge nor establishes performance on a harder comparison.
- **Reading a group difference map.** A reduction in structural connectivity can coexist with increases in some functional connections and decreases in others. Such mixed patterns occur in the schizophrenia and multiple sclerosis examples in Ch 11. Follow what happens in connected regions over time (Figure 11.2.1). Reduced activity in structurally intact tissue is compatible with diaschisis. Later structural deterioration raises the possibility of transneuronal degeneration. Loss of specialization could reflect dedifferentiation. To argue that increased recruitment elsewhere compensates for damage, ask whether it helps preserve performance. A map of stronger and weaker connections alone cannot answer that question.

---

## Worked Example — auditing a "patients show more random network topology" claim
A claim of greater randomness in one group depends on how the networks were built and what counts as random (Ch 11).

1. **What are the nodes?** Which parcellation, how many, and were boundaries biologically motivated or arbitrary? Node count changes nearly every measure, and at macroscale "the number of nodes that are delineated can be arbitrary."
2. **What are the edges?** Structural or functional; weighted or binary; directed (and if human diffusion MRI, direction is *not* recoverable); how were negative weights handled?
3. **Which edge weights differ between groups?** Compare distributions and the reliability of edges near the proposed cutoffs. A difference of means alone does not determine which links survive.
4. **Which thresholding was used?**
   - *Density-matched* — does one group need a lower cutoff? If the additional links are unreliable and dispersed, they could create the apparent randomization.
   - *Weight-matched* → densities differ between groups, and most topological measures are density-dependent → **the difference may be a density effect rather than a topology effect**.
   - Identify which interpretation would change if the retained links were equally reliable or the density difference were itself the finding.
5. **Did they show results across a range of thresholds and both methods?** This is the recommended defence, and its absence is a real limitation.
6. **Did networks fragment?** Report unreachable pairs and the convention used for them. Restricting to one component, adding a spanning tree and assigning zero reciprocal distance to unreachable pairs answer different questions.
7. **What does the null preserve?** Distinguish normalized rich-club density, small-world comparisons and modularity’s normalized excess. Check degree, spatial embedding and the constraints of a correlation matrix where relevant.
8. **If specific edges were reported, how was FWER controlled** across $J \approx N^2$ hypotheses?
9. **Finally, what mechanism does the map imply?** Transneuronal degeneration, dedifferentiation, impaired synchronization — or is the map being presented as though it were itself an explanation?

---

## Decision Rules & Judgment

- **Report the node definition, edge definition, and threshold before any topological result** — they are modelling choices, not preprocessing, and the result is conditional on all three.
- **A brain graph ignores node heterogeneity by default.** If your claim depends on regional specialization (cell types, chemoarchitecture, laminar structure), a connectivity-only graph does not carry it.
- **Never infer directionality from diffusion MRI.** Direction requires tract tracing, electron microscopy, invasive recording, or an effective-connectivity model.
- **Treat any cross-sectional graph as a snapshot of a dynamic system**, and note that fMRI cannot access the fast timescales that EEG/MEG can.
- **Density matching can admit weaker links in one group.** If they are unreliable and dispersed, they can mimic greater randomness. Establish whether those conditions hold.
- **Weight-matched thresholding leaves densities unequal, and most measures are density-dependent.** There is no free choice here: decide explicitly whether a density difference is a confound or a finding, and say which.
- **Test sensitivity to consequential threshold choices.** Compare defensible thresholds and density/weight treatments when they could change a group result. Explain a prespecified single threshold and its limits rather than treating every single-threshold analysis as uninterpretable.
- **Report connectedness and directionality.** A spanning tree can preserve reachability by construction. Global efficiency can also describe a fragmented network when unreachable pairs contribute zero.
- **Group-level thresholds cannot suppress consistent false positives** — a reconstruction bias present in every subject will be declared significant by a one-sample *t*-test.
- **Consider local thresholding (disparity filter) when heterogeneous weight distributions motivate it.** It tests local heterogeneity rather than absolute magnitude; compare that target with the scientific question before choosing it.
- **Name the null for an excess or deficit.** A count describes the observed graph. The claim that the count is unusual depends on the comparison and the properties it preserves.
- **Use a correlation-appropriate null for functional networks**; edge-swapping randomization ignores the constraints on correlation matrices.
- **Treat a generative model as a hypothesis about wiring constraints, and report the models that failed.** Vértes et al.'s finding that distance and preferential attachment were *insufficient* is what makes the clustering term informative.
- **Module partitions are unstable**: report the resolution parameter, run the detection many times, and aggregate or compare partitions rather than reporting one.
- **Distinguish global from localized effects before choosing a test.** Omnibus tests on global measures miss effects confined to a few nodes; mass univariate localizes but costs you $J \approx N^2$ comparisons.
- **Choose edge-family error control for the hypothesis.** Topology-exploiting procedures can improve power under suitable assumptions but may change the unit of inference. Compare those requirements with valid edge-wise alternatives and define the family before testing.
- **Shortest-path measures assume globally optimal routing.** If you interpret efficiency as communication capacity, state that assumption; diffusion and navigation models are the alternatives.
- **A difference map is not a mechanism.** Ask which process — transneuronal degeneration, dedifferentiation, impaired synchronization — the pattern implies, and note that structural and functional changes frequently move in opposite directions within the same disorder.

## Key Takeaways
1. **Node definition, edge definition, and threshold are modelling choices** made before analysis, and they determine the result more often than biology does.
2. **The six-property audit** (spatial embedding, node heterogeneity, weights, directionality, edge types, dynamics) tells you what your graph does *not* represent — and current methods deliver few of them at once.
3. **Density matching can mimic a more random topology** if it retains many weak, spurious links in one group.
4. **A null model encodes the hypothesis.** Name the property that is free to vary and the constraints held fixed.
5. **Compare wiring rules on the same targets.** For the human functional networks in the economical clustering example, adding a preference for shared neighbors helped reproduce properties that the tested distance-only model missed.
6. **Choose the unit of inference before testing.** A global effect, a connected subnetwork and a particular edge require different claims about localization and error control.
7. **Module partitions are non-unique.** Report resolution and aggregate across runs.
8. **Interpret difference maps against candidate disease mechanisms**, and expect structural and functional changes to dissociate.
