**Generally, no.** Suppose the goal is to compare the mean outcome at the end of follow-up if everyone eligible at baseline received treatment at every visit versus at none. A regression that holds symptoms fixed can remove part of the very effect you want to measure.

Symptoms between visits play two roles. They mediate part of the earlier treatment’s effect on the outcome, and they confound the later treatment–outcome comparison. Omitting them leaves that later comparison confounded. Holding them fixed blocks the earlier pathway and can also introduce collider bias if an unmeasured factor affects both symptoms and the outcome. This is **treatment–confounder feedback**.

Regression can still help estimate the total effect through the **longitudinal g-formula**. Start with the same baseline population under both strategies. Model how symptoms evolve after each treatment decision, apply the next decision prescribed by the strategy, then average predicted outcomes over **each strategy’s own symptom histories**. Compare those two averages.

The distinction matters even with perfect predictions. In Hernán and Robins’ illustrative Table 21.1, the always-treated mean is eight units lower within each intermediate state. Yet the strategies produce different proportions in those states, and both overall means equal 60.

Identification requires well-defined treatment versions and consistency, no unmeasured confounding at each decision given the recorded history, and a positive chance of each prescribed action wherever its strategy can lead. Estimation also depends on how well the models capture symptom changes and outcomes.
