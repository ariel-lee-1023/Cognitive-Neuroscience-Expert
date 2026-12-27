Use **linear time and a logarithmic vertical axis** for the exponential. For the power law, **use logarithmic axes for both time and retention**.

Taking natural logs converts products to sums and brings exponents down as multipliers.

**Exponential**
$$
\ln P(t)=\ln(0.8\cdot 0.9^t)=\ln 0.8+t\ln 0.9.
$$
With $x=t$ and $y=\ln P$, the slope is $\ln 0.9\approx-0.10536$. Each additional time unit leaves 90% of the preceding retention level. Logging time alone would leave the curve nonlinear.

**Power law**
$$
\ln P(t)=\ln(0.8\cdot t^{-0.9})=\ln 0.8-0.9\ln t.
$$
With $x=\ln t$ and $y=\ln P$, the slope is $-0.9$. Each **doubling** of time leaves $2^{-0.9}\approx53.6\%$ of the preceding retention level.

Both lines have intercept $\ln 0.8$, but $x=0$ means $t=0$ for the exponential and $t=1$ for the power law. Both plots require $P>0$. The power law also requires $t>0$ and, if $P$ is a probability, $t\ge 0.8^{1/0.9}\approx0.7804$ to keep $P\le1$.

**Visual straightness alone cannot select a model.** Over a short range, noise can hide curvature. Logging the response also magnifies a given absolute error at low retention. For independent recall trials, compare both models on the same observed success counts using a binomial likelihood. Check for systematic errors across delays and compare predictions at held-out delays where the curves diverge. At $t=4$, for example, the two formulas predict about 52.5% and 23.0% recall, respectively. Even a clear predictive winner would leave the underlying memory mechanism open.
