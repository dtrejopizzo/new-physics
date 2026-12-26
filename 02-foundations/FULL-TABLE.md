# Cost of certifying the five-mode memory from the full port record

## Record check

13 December 2026. [Design and post-inspection decisions](../03-research/phase-039-training-cost/DESIGN.md#fixed-full-table-witnesses), [screen](../03-research/phase-039-training-cost/bibliography/), [register through 039-430](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-430 with both feasible and separating witnesses for the same [GNV5 apparatus](PROBE-COST.md). The finite-count refinements use properties of these witnesses beyond the GNV7 affinity.

**Decision.** The null is one stationary five-mode channel with optimal corrected entanglement fidelity at most .95. The alternative is .998 scalar capture with otherwise unconditional reset to the reference. The test has to keep both worst-case error probabilities below .0022. The conditional channel follows the [GDT4 pole](CROSS-TANGENTS.md). On pole failure return a uniform port, with no additional loss flag. The incident laws include these failures. Allow a stationary TV perturbation at most .0001 on each conditional five-port distribution separately, preserving the fair bit. Trial outputs are independent conditional on the actions and the fixed table. No side channel, environment access, entangled inputs, quantum memory across launches or postselection. These assumptions leave room for classical randomized adaptive control with a hard cap. The count concerns verification of one channel property, separate from learning a nine-symbol response in phase 039.

**Fixed menu.** Each action chooses one of the eight original signed incident shapes and one of two GNV5 analyzers. A fresh hidden random output parity, as in GNU2, gives a bit and a port. Set the perpendicular axis of each GNV5 real plane along the common residual, so the perpendicular component is positive. The first axis points along the first projected vector minus the second. These axes, rather than the earlier GNS4 orientation, are part of the experiment. This analysis does not optimize the apparatus over other readout bases.

## GNW1 · NUMERICAL · One common channel gives the hard pair

Write p and q for the null and alternative conditional five-port laws, with action a, parity b and port l implicit. For each action use affinity $A_a=\frac12\sum_{bl}\sqrt{p_{abl}q_{abl}}$ and let $\rho=\max_{p,q}\min_a A_a$. The [witness data](table-witness.json) and [verifier](table-bounds.py) give
$$
 1-\rho<7.605\,10^{-8}.
$$
In detail, J is positive with input marginal identity in the [GNT2 Choi convention](PHASE-CYCLE.md), $I\otimes Y-J$ is positive and $\mathrm{tr}Y=23.75$. Thus J satisfies the null for arbitrary recovery. With transmitted input z, analyzer ray o after accounting for parity, and known pole probability h, set
$$
 E=h|\bar z\otimes o\rangle\langle\bar z\otimes o|,\quad
 p^0=\mathrm{tr}(EJ)+(1-h)/5,\quad
 q^0=.998h|\langle o,z\rangle|^2+(1-.998h)/5 .
$$
The perturbed tables are $p=p^0+\mathrm{tv}/2$, $q=q^0-\mathrm{tv}/2$. Each perturbation has zero sum and TV at most .0001. All entries are positive. For every action $\sum_{bl}(\sqrt p-\sqrt q)^2/4$ is below the displayed bound. The same witness has $|\log(q/p)|/2<.00115$ everywhere by the checked bidirectional ratio bound 1.0023.

## GNW2 · NUMERICAL · A separating score for all channels

Let $\nu_a$ be the positive design weights, summing to one. Use the witness coefficient f at each port and set
$$
 t=1-f/\nu_a>0,\qquad g=\nu_a(1-1/t).
$$
The verification establishes $R\succeq0$, $\mathrm{tr}_{\rm in}R=\lambda I$ and
$$
 X\otimes I+R+\sum_{abl}f_{abl}E_{abl}\succeq0.
$$
For every admissible null J the recovery dual yields $\mathrm{tr}(RJ)\le23.75\lambda$. Thus for all p and q,
$$
 \sum fp\ge d_0=-\mathrm{tr}X-23.75\lambda+
                  \sum f(1-h)/5-.0001\sum_{ab}\mathrm{range}_l(f),
 \qquad
 \sum gq\ge d_1=\sum gq^0-.0001\sum_{ab}\mathrm{range}_l(g).
$$
These sums do not yet include the bit probability. Under design $\nu$, $\mathbb E_p t\le1-d_0/2$ and $\mathbb E_q(1/t)\le1-d_1/2$. By the arithmetic-geometric mean inequality on each word,
$$
 7.600\,10^{-8}<(d_0+d_1)/4\le1-\rho<7.605\,10^{-8}.
$$
This is an enclosure of the optimum, not a claim that either displayed table is exactly extremal. It gives explicit trials and a score without having to compute an optimizer during the experiment.

## GNW3 · PROVED · A finite adaptive converse from bounded increments

Here is a refinement of the lower half of GNV7. Use the particular GNW1 pair. Give a hypothetical observer an additional independent binary observation conditional on each action, chosen to lower that action's affinity to the common value $1-b$, $b=7.605\,10^{-8}$. This can only help discrimination. If the original affinity is A use swapped binary laws with affinity $(1-b)/A$. For example probabilities proportional to $(e^w,e^{-w})$ and their swap have affinity $1/\cosh w$, and $w<.0004$ since $1+.0004^2/2>1/(1-b)$. One may continue to choose actions using the full preceding record. Shorter policies can be padded to the hard cap.

At each history normalize the pointwise geometric mean of the two extended conditional laws to a probability law by dividing by $1-b$. Under this path law put $X_i=\tfrac12\log(q_i/p_i)$ for the conditional ratio including the added observation. Action randomization has the same conditional distribution under both models and contributes no log ratio. Define $S_N=\sum X_i$. For this pair the minimum equal-prior error on the extended transcript is
$$
 \frac{(1-b)^N}{2}\mathbb E\exp(-|S_N|).
$$
This follows by writing the smaller likelihood as the geometric mean times the exponential. It lower bounds the maximum error of any original test.

All the next moment bounds hold conditional on every past. With $h_*=.0016$, $u=2b/(1-b)$, we have
$$
 |X_i|\le h_*,\quad \mathbb E\sinh X_i=0,\quad
 \mathbb E\cosh X_i=1/(1-b),\quad
 |\mathbb E X_i|\le h_*u/5,\quad
 0\le u-\mathbb E X_i^2\le h_*^2u/10 .
$$
The first three follow from the ratio and normalization. For the last two use the power series bounds $|\sinh x-x|\le|x|^3/5$ and $0\le2(\cosh x-1)-x^2\le x^4/10$ on the indicated interval.

**Smoothing with an explicit remainder.** Put $H_v(x)=\mathbb E e^{-|x+\sqrt v Z|}$ for a standard normal Z. For $v\ge v_0=.01$, $|H_v'|\le1$, $H_v''=H_v-2\phi_v$ with $\phi_v$ the centered normal density of variance v (differentiate the two integrals on either side of zero). Thus $|H_v''|\le11$ and $|H_v'''|\le1+.5/v$ using the maximum derivative of that density. Replacing one conditional step by $\sqrt u Z$ in the expectation of $H_v$ costs at most
$$
 u(h_*/5+11h_*^2/20)
 +u(h_*+.0008)(1+.5/v)/6 .
$$
This is Taylor's formula through order two, since $\mathbb E|X_i|^3\le h_*u$ and $\mathbb E|\sqrt u Z|^3<.0008u$. Start with the last step and proceed backwards, using $H_{v+u}(x)=\mathbb E H_v(x+\sqrt u Z)$. This order permits adaptive actions. The sum of $u/v$ along this grid is at most $u/v_0+\log[(v_0+Nu)/v_0]$. At N = 52,500,000 the logarithm is below 7 and the total error is below .0072.

Finally $e^{-|x|}\ge e^{-v_0/2}H_{v_0}(x)$ by the one-sided exponential on the side of x. At $v=v_0+Nu$ we have $H_v(0)=2e^{v/2}\Phi(-\sqrt v)\ge\sqrt{2/\pi}\sqrt v/(1+v)$ by integration by parts of the normal tail. Use $(1-b)^N\ge e^{-Nb/(1-b)}$. This argument has no unpriced Gaussian approximation and uses no asymptotic sample limit.

## GNW4 · NUMERICAL · Certified lower cap

The [receipt](table-bounds.txt) checks the rational guards in GNW3. The equal-prior error at **52,500,000** attempts exceeds .00223, above the requested .0022. In particular no adaptive classical policy with this cap succeeds uniformly over the two table sets. The extra binary observations were a mathematical relaxation only.

## GNW5 · PROVED · A stationary test with a squared-score check

Draw each action independently from $\nu$. On the complete observed word use
$$
 c=.9999996823526,\quad Y=t/c-1,\quad D=\log(1+Y).
$$
Accept the scalar alternative only if $\sum D\ge0$ and $\sum Y^2/N\ge1.49\,10^{-7}$. The second check rules out null tables with an unusually concentrated score. This procedure uses the action index, the bit and the port on every trial. The rules are fixed before sampling.

**Verified hypotheses.** The two GNW2 prices with this c imply $\mathbb E_p e^D,\mathbb E_q e^{-D}\le1-7.6\,10^{-8}$. The port coefficients give $|Y|<.00111$, $|D|<.00112$. Every alternative table satisfies $\mathbb E_q Y^2>1.51\,10^{-7}$ by direct evaluation at the scalar table and a TV allowance on the squared score. These are finite numerical inputs checked separately.

**Proof of the risk bound.** On each side let X be D under the null and $-D$ under the alternative. Write $m=\mathbb E e^X$ and tilt the one-trial law by $e^X/m$. Under the tilted law the trials are still independent and identically distributed. For $S=\sum X$ the probability of any erroneous event contained in $S\ge0$ equals $m^N\mathbb E_{\rm tilt}[e^{-S}\mathbf1_{\rm event}]$. Under the alternative, the additional failure of the squared-score check has probability below $e^{-50}$ by Hoeffding at N = 56,000,000, since $Y^2$ has range at most $.00111^2$. Under the null, if the tilted mean of $Y^2$ is below $1.47\,10^{-7}$ the probability of passing that check under the tilt is below $e^{-50}$ by the same bound. Under the tilted alternative this mean exceeds $1.47\,10^{-7}$ since the tilt factor is at least $1/(1+.00111)$.

If the tilted mean of X is below $-.00002$, Hoeffding makes $S\ge0$ less likely than $e^{-50}$. If it exceeds .00002, use Hoeffding below $.00001N$ and $e^{-S}\le e^{-.00001N}$ above it. In the remaining case the tilted variance of X exceeds $1.45\,10^{-7}$ by $|D|\ge|Y|/(1+.00111)$ and the squared-score condition.

**Density bound for the last case.** Let $\varphi$ be the tilted characteristic function of X and $\sigma^2$ its variance. Applying $1-\cos t\ge t^2/2-t^4/24$ to the difference of independent copies gives
$$
 |\varphi(s)|^N\le\exp[-N\sigma^2 s^2(1-(2\cdot.00112s)^2/12)/2]
$$
when the parenthesis is positive. Add G, an independent centered Gaussian of standard deviation .01, solely in this bound. Fourier inversion gives a density for $S+G$ bounded above by .142. Indeed up to frequency 10 the parenthesis exceeds .9999, and the full integral of the resulting Gaussian divided by $2\pi$ is below .141. From 10 through 1000 use the parenthesis above .5, giving an integrand below $e^{-50}$. Above 1000 use only $e^{-.00005s^2}$ from G. Integration of its tangent exponential bounds the two tails together by $20e^{-50}$. The outer bands together contribute less than .001.

By symmetry $\mathbb E[e^{-G}\mathbf1_{|G|\le.04}]\ge\Pr(|G|\le.04)>.9999$ by the normal upper tail bound. Thus
$$
 \mathbb E_{\rm tilt}[e^{-S}\mathbf1_{S\ge0}]
 \le \mathbb E_{\rm tilt}[e^{-(S+G)}\mathbf1_{S+G\ge-.04}]/.9999
 \le .142 e^{.04}/.9999 .
$$
Multiplication by $m^N$ and addition of the exceptional probabilities completes the comparison. The Gaussian is absent from the decision rule.

## GNW6 · CONDITIONAL · Physical count interval

At **56,000,000** incident signals the [checked](table-bounds.py) bound for each error is below .0021. Together with GNW4 the minimum is between **52,500,001 and 56,000,000**, conditional on the fixed menu and stationarity assumptions above. The upper endpoint is at most 1.067 times the lower. These are sample count bounds, not a measured detection rate. Calibration, pulse synthesis, setting isolation and reset remain extra costs. The 400,000-signal auxiliary comparison uses different probes. The 4,000,000 exclusion of GNV3 allowed arbitrary output readers. The stronger GNW4 exclusion applies only to the specified fixed menu.

## Reproduction and scope

Run `python3 -I -S -B 02-foundations/table-bounds.py`. The [integer data](table-witness.json) use the stored common scale $10^{20}$. Complex entries are real-imaginary pairs. In order from slowest to fastest, use the GDT4 direction order, positive then negative input, first then second analyzer, positive then negative parity, and ports zero through four. The first three indices give the sixteen actions. Replace the last design weight by one minus the first fifteen, and the last perturbation of each five-word row by minus the sum of the other four. Complete the last input-index block of R and the last output-index block of J by the stated partial traces and set the last diagonal entry of Y by its trace. These exact corrections precede all checks. Only f and the corrected design weights are needed for the test.

The verifier imports the digest-checked GNV arithmetic. It rebuilds both spectral projectors using 215 exact sign bisections inside each simple-root bracket, interpolation on the four eigenvalues and outward interval arithmetic on a $10^{-105}$ grid. It uses the upper Cholesky factor of the real tangent Gram and the positive common residual orientation. All Hermitian price tests operate on realifications. Round each upper-triangle entry to a $10^{-34}$ grid after bounding its enclosure width by one grid unit. The error per real entry is under two units. Subtract $4n$ grid units on the diagonal of the $2n$ realification before exact fraction-free leading-minor tests. This covers the maximum row sum. The probability, exponential and tail checks use directed intervals or fractions. The printed lower prices are rounded down for display. Use the actual verified constants in the decision.

**Pilot limitations.** A local floating Newton search used logarithmic barriers for J, its recovery slack, the TV subset inequalities and the epigraph of the maximum of the quadratic deviations $\sum_{bl}(p-q)^2/(2q^0)$ across actions. Each conditional perturbation was split symmetrically. The search used NumPy 2.0.2, initial depolarizing J, scalar Y of trace 23.75, zero shifts and barrier weights $.01/4^i$ through $i=19$. The retained trial was $i=18$. Some matrix products emitted floating warnings. Neither the search nor its convergence is evidence. All claims are verified from the rounded witnesses without relying on that pilot or any solver package. No measured data, independent scientific priority review or general uncertainty reformulation is implied.

**OPEN.** Can a different calibrated port orientation at the same physical inputs, optimum displacement sensitivities and late-bit resources reduce this cost?
