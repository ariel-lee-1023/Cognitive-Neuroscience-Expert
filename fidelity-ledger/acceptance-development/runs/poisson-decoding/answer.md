**Choose the stimulus that makes the observed population response most likely.** For example, to decode wind direction \(s\), let \(f_i(s)\) be neuron \(i\)'s mean firing rate in spikes per second. During a fixed \(T\)-second window, observe counts \(\mathbf n=(n_1,\ldots,n_m)\). The expected count is \(\mu_i(s)=T f_i(s)\).

### Independent counts at a fixed stimulus

Assume \(N_i\mid s\sim\mathrm{Poisson}(\mu_i(s))\) independently across neurons. Multiplying the probabilities and taking logs gives

\[
L(s)=\prod_i \frac{e^{-\mu_i(s)}\mu_i(s)^{n_i}}{n_i!},
\qquad
\log L(s)=\sum_i[n_i\log\mu_i(s)-\mu_i(s)-\log(n_i!)].
\]

The factorials are fixed by the observation, so the maximum-likelihood decoder is

\[
\hat s_{\rm ML}=\arg\max_s
\left[\sum_i n_i\log\mu_i(s)-\sum_i\mu_i(s)\right].
\]

Score each candidate direction with this expression. The second sum can be dropped only if total expected activity is constant across candidates. **Silence counts as evidence.** A silent neuron penalizes directions predicting many spikes. A zero predicted mean permits only a zero count.

Maximum likelihood uses no prior. Adding \(\log p(s)\) gives a MAP decoder, which minimizes error probability for discrete choices with equal misclassification costs. For squared error on a real-valued stimulus, the posterior mean minimizes expected loss.

### What shared variability changes

Similar tuning can make counts covary across directions. The factorization fails when counts remain dependent **across repetitions of the same direction**. Even Poisson marginals leave the joint likelihood undetermined.

For example, let \(N_1=X_1+Z\) and \(N_2=X_2+Z\), where \(X_1,X_2,Z\) are independent Poisson variables with means \(\mu_1-c,\mu_2-c,c\) at \(s\), with \(0\le c(s)\le\min_i\mu_i(s)\). Each count retains its original Poisson distribution, but their covariance is \(c\). Summing over the possible shared counts gives the joint likelihood to maximize.

\[
L(s)=\sum_{z=0}^{\min(n_1,n_2)}
P(Z=z\mid s)\prod_{i=1}^2 P(X_i=n_i-z\mid s).
\]

Here the sum of counts has variance \(\mu_1+\mu_2+2c\), while their difference has variance \(\mu_1+\mu_2-2c\). Independence can therefore overstate precision for a common increase and understate it for an opposing change. If \(c\) varies with direction, dependence itself can carry information. Compare joint and independent models on held-out simultaneous trials. Decoding success alone leaves the animal’s actual readout open.

*The independent model and decision rules follow Dayan & Abbott, Theoretical Neuroscience, December 2000 draft, §§1.2–1.5 and 3.3. The shared-count example is illustrative.*
