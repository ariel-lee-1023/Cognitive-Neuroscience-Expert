**Maximum likelihood chooses the stimulus that makes the observed population counts most probable.** Independence lets us add each neuron’s evidence. Shared noise can change how much evidence a spike contributes.

### From tuning curves to a decoder

Let \(s\) be a fixed stimulus, \(f_i(s)\) neuron \(i\)’s mean rate in spikes per second, and \(n_i\) its observed count in \(T\) seconds. Write \(\mu_i(s)=Tf_i(s)\). If counts are independent conditional on \(s\), with Poisson means \(\mu_i(s)\), then

\[
L(s)=p(\mathbf n\mid s)
=\prod_i \frac{e^{-\mu_i(s)}\mu_i(s)^{n_i}}{n_i!}.
\]

Taking logs turns the product into a sum. Dropping only the stimulus-independent term \(-\sum_i\log(n_i!)\) gives

\[
\hat s_{\rm ML}=\arg\max_s
\left[\sum_i n_i\log\mu_i(s)-\sum_i\mu_i(s)\right].
\]

If \(\mu_i=0\), a positive count rules out that stimulus and a zero count contributes zero to the log likelihood.

The second term matters even for silent neurons. If every count is zero, the decoder favors the stimulus predicting the fewest total spikes. This term cancels only when total expected activity is constant across candidates.

For two stimuli \(A,B\) with positive rates, choose \(B\) over \(A\) when

\[
\sum_i n_i\log\frac{f_i(B)}{f_i(A)} > T\sum_i[f_i(B)-f_i(A)].
\]

This rule minimizes error probability for equal priors and equal error costs. Unequal priors add \(\log[p(A)/p(B)]\) to the threshold under the same costs.

### What shared variability changes

The relevant dependence is between trial-to-trial fluctuations **at fixed stimulus**. Similar tuning across stimuli alone leaves the derivation intact. With conditional dependence, maximize the joint likelihood. Multiplying marginals can count the same fluctuation twice.

Consider two counts \(N_1=X_1+Z\) and \(N_2=X_2+Z\), where \(X_1,X_2,Z\) are conditionally independent Poisson variables with means \(\mu_1-c,\mu_2-c,c\), respectively, and \(0\le c\le\min_i\mu_i\). Both marginal counts remain Poisson with their original means, yet their covariance is \(c\). To score each stimulus, sum over the possible shared counts.

\[
L(s)=\sum_{z=0}^{\min(n_1,n_2)}
p(Z=z\mid s)\prod_{i=1}^2 p(X_i=n_i-z\mid s).
\]

This joint likelihood allows two spikes to arise from one shared event. Tuning curves alone cannot determine it.

Since \(\operatorname{Var}(N_1\pm N_2\mid s)=\mu_1+\mu_2\pm2c\), positive covariance makes the sum noisier when both means rise together, but makes the difference more precise when the means move oppositely. Compare decoders on held-out, simultaneously recorded trials. Shuffling trials within stimulus erases the very dependence being tested. Establishing which readout an animal uses requires separate behavioral evidence.

*Background — Dayan & Abbott, Theoretical Neuroscience, December 2000 draft, §§1.4–1.5 and 3.2–3.3. The shared-count model is an illustrative construction.*
