High mutual information means that observing the cell’s response reduces uncertainty about which stimulus appeared. **The animal’s accuracy still depends on which signals it reads and how it turns them into a choice.**

Suppose the animal must choose A or B. Define the response as a spike count or timing pattern available before the decision. On repeated trials, estimate how likely each response is under A and under B. An ideal observer chooses B when the likelihood ratio in favor of B exceeds a threshold set by stimulus probabilities and error costs. Raising that threshold reduces both hits and false alarms, even though the cell’s information stays the same.

For a population readout, record the candidate cells simultaneously. At a fixed stimulus, shared fluctuations can make similarly tuned cells repeat the same error when their counts are summed. If B increases one count and decreases another, subtracting the counts can cancel shared noise while preserving the signal. Adding single-cell information estimates misses this distinction. Test a plausible decoder on held-out, intact population trials. Compare its hits and false alarms with the animal’s under matched conditions. Agreement shows feasibility. A stronger test asks whether the decoder predicts which way the animal errs on repeated presentations of the same stimulus.

**Few trials can make the cell look too informative.** Mutual information equals overall response entropy minus average response entropy within each stimulus. Rare patterns go unobserved, especially in the smaller within-stimulus samples. This can depress the second estimate more than the first, inflating the difference. In the extreme, if every observed spike pattern occurs only once, each appears to identify its stimulus perfectly, even if responses are independent of the stimulus.

Check stability across trial counts, time bins and pattern durations. Compare with shuffled stimulus labels, report uncertainty, and collect more repeats if the estimate remains sensitive to sampling. Fine bins and long patterns require especially many trials.

See Dayan & Abbott, *Theoretical Neuroscience*, December 2000 draft, §1.5 and chapters 3–4.
