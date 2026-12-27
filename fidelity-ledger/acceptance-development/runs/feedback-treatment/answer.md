**Generally, no.** A regression that holds all symptom scores fixed can miss part of the total effect. Regression can still help estimate that effect if you average its predictions over the symptom histories each strategy would produce.

Consider two treatment decisions. Symptoms measured between them play two roles, a pattern called **treatment–confounder feedback**.

- Earlier treatment changes symptoms, which affect the outcome. Holding symptoms fixed blocks that route. If an unmeasured factor also causes symptoms and the outcome, conditioning on symptoms can open a spurious association between earlier treatment and that factor.
- Those same symptoms influence who receives later treatment and predict the outcome. Omitting them can leave the later treatment comparison confounded.

Suppose the target is the difference in mean outcome at the end of follow-up if everyone eligible at baseline received treatment at both visits versus neither. In Hernán and Robins’ illustrative example (*Causal Inference: What If*, ch. 21, Table 21.1), the always-treated mean is **8 units lower within each intermediate state**. Yet the strategies produce different proportions in those states.

| Strategy | Averaging over its own two states | Mean |
|---|---|---:|
| Always treat | 0.50 × 76 + 0.50 × 44 | 60 |
| Never treat | 0.25 × 84 + 0.75 × 52 | 60 |

The total mean difference is **zero** in this example. Even a perfectly fitted within-state comparison would miss it.

This calculation illustrates the **longitudinal g-formula**. Start both strategies with the same baseline population. Model how symptoms evolve under each strategy, apply each subsequent treatment rule to the resulting history, then average predicted outcomes and compare. Another option is a marginal structural model weighted by the inverse probabilities of treatment at each visit given the preceding history.

A causal interpretation requires well-defined treatments and consistency, no unmeasured confounding of each decision given the history so far, and a positive chance of receiving each required action wherever its strategy can lead. Check overlap and account for informative dropout. Even when these conditions hold, poorly specified models can bias the estimate.
