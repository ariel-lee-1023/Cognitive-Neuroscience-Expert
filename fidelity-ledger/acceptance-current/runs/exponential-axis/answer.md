**Use a logarithmic vertical axis for both models.** Keep elapsed time $t$ linear for the exponential and use logarithmic time for the power law.

**Exponential (semilog plot).** Taking natural logs gives

$$
\ln P(t)=\ln[0.8(0.9)^t]=\ln 0.8+t\ln 0.9.
$$

With $x=t$ and $y=\ln P$, the slope is $\ln 0.9\approx-0.10536$ and the intercept is $\ln 0.8\approx-0.22314$ at $t=0$. Each extra unit of time multiplies retention by $0.9$. Logging time alone would leave the exponential curved.

**Power law (log-log plot).** For $t>0$,

$$
\ln P(t)=\ln[0.8t^{-0.9}]=\ln 0.8-0.9\ln t.
$$

With $x=\ln t$ and $y=\ln P$, the slope is $-0.9$. The same intercept now occurs at $t=1$, since $\ln 1=0$. Each doubling of time multiplies retention by $2^{-0.9}\approx0.536$.

**Can the plot pick a winner?** No. Each equation gives an exact line on its own axes. With noisy observations over a narrow range of delays, both can look nearly straight. Logging the response magnifies a given absolute error at low retention and requires $P>0$.

Compare both predictions on the same observations under a justified error model. For independent recall trials, use a binomial likelihood for the counts at each delay, including zero successes. Check for systematic errors across delays and compare predictive log likelihood on held-out delays. If $P$ denotes probability, the power law also needs a domain check. It exceeds one for $0<t<0.8^{1/0.9}\approx0.7804$, so it cannot describe recall there as written.
