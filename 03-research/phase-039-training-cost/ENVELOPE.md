# A shared Fourier test and a finite energy support calculation

## Record check

13 December 2026. See the [design](DESIGN.md) and [bibliography](bibliography/) for pre-calculation sources, rivals and design. Retain the full original model and the [FCW learner](PAIRED.md), including clipping, table and all reference attempts. Change the counts and the confidence proof. The sources on probe design and scalar comparisons inform the choice of problem. The comparisons and constants below are derived here and make no priority claim.

## FCE1 · PROVED · Schedule and a smoothed exponential tilt

In FCW1 use $m=395000000$ and $d=.000185$, with the same $\gamma_i$ and $\lambda=.72$. Each of the three cyclic probe groups takes 434500000, 316000000 and 434500000 launches per phase respectively. Keep FCW1's dual constants, clipping guards, subset notation and state-frequency bound. For each subset representative with $W=W_S\ge10$ and $m\,u_j^2\ge16W$, multiply the FCW1 exponential upper bound by $1/5$ over the **entire** interval of nonnegative deterministic shifts. For negative shifts keep this improved bound at zero shift. This permits exactly the same convex vertex argument. The verifier rounds up the endpoint loss after division and leaves the separately charged baselines unreduced.

To prove this, write $U$ for the centered subset response scaled by m. It is a sum of independent centered Bernoulli variables with signed weights of magnitude at most 15. Its variance divided by m lies between $.9W$ and $W-5\eta_j$. Indeed $\sum_i\alpha_i^2<162$ by direct check, and each ceiling exceeds the true magnitude by at most $2.1\cdot10^{-6}$ by FCW1. Hence the gap to W is bounded by
$$
 5\eta_j+(.00102\cdot162+9\cdot24\cdot2.1\cdot10^{-6}/4)/.8<.26.
$$
Here .00102 covers the rounded variance bound minus the true variance of one Bernoulli indicator.

For $u_j\le t\le\eta_j$, tilt the law by the density $e^{zU}/\mathbb E e^{zU}$ with $z=t/W\le .001$. FCW1's exponential series gives $\log\mathbb E e^{zU}\le mWz^2/2$, since $W-5\eta_j\le W(1-5z)$. Under the tilt, independence remains and each Bernoulli variance changes by a factor at least $e^{-15z}$, by the odds multiplier $e^{z a}$ for weight a. Thus tilted variance is at least $.88mW$.

Adjoin an independent centered normal Z of standard deviation 80. Under the tilt, $U+Z$ has density everywhere below $.5/\sqrt{mW}$. Indeed, a tilted Bernoulli factor of parameter p and weight a contributes characteristic modulus at most $\exp(-2p(1-p)\sin^2(ar/2))$ at frequency r. For $|r|\le .1$, $|ar/2|\le .75$ and $\sin x/x\ge .9$ there by the cubic lower bound. The product is bounded by $e^{-.70mWr^2/2}$. Integrate its absolute bound divided by $2\pi$ to get less than $.48/\sqrt{mW}$. Outside this interval the normal factor alone costs at most $e^{-32}/(640\pi)$ by integrating with multiplier $|r|/.1$. The sum suffices since $W<51$. This Fourier inversion also follows by averaging the elementary Gaussian Fourier identity over the finite law.

The remaining tilted expectation in the tail bound is
$$
 \mathbb E_z[e^{-z(U-mt)}1_{U\ge mt}].
$$
Intersect with $|Z|\le160$, retaining at least $.9$ by independence, since the two-sided standard Gaussian tail beyond 2 is at most $e^{-2}/\sqrt{2\pi}$ by integrating with multiplier $|r|/2$. On this event $U\ge mt$ implies $U+Z\ge mt-160$, and the exponential is at most $e^{320z}e^{-z(U+Z-mt+160)}$. Integrate using the density bound. This gives $e^{320z}/(1.8z\sqrt{mW})<1/5$ since $e^{.32}<1.4$ and $z\sqrt{mW}\ge4$. Multiplication by $e^{-zmt}\mathbb E e^{zU}$ proves the claim.

## FCE2 · PROVED · A support test in six dimensions

Use $y=\sqrt u$, $W(y)=2y\cos^2(\pi(y^2-1.05)/2)$ and let L consist of three pairs $(2\cos\theta,-2\sin\theta)$ with angles $2\pi y^2,-32y,-32y-2\pi y^2$. By QM2 Step 1 in the QM1 model, for real six-vector v the required seminorm before the .04 factor is
$$
 I(v)=\int_{\sqrt{.05}}^{\sqrt{2.05}} W(y)|(L(y)-\mu)^tv|\,dy,
 \qquad \mu=\int W(y)L(y)\,dy.
$$
Let A be the real matrix of 1536 trapezoid rows on this interval, with $W(L-\mu)$ multiplied by the mesh width. Both endpoints vanish and we retain only the left endpoint. Use the integer approximation $A_*$ scaled by $10^9$ from the program. Put $J(v)=10^{-9}\|A_* v\|_1$.

The following checks suffice for $I(v)\le\sqrt{v^t Bv}$. First require $I(v)\le J(v)+.0014\|v\|_2$ and $1.5I_6<B<2.1I_6$. For every integral g on $\|g\|_\infty=8$, up to sign, require
$$
 J(g)^2\le .998^2(g^tBg-2.625).
$$
Indeed J is the maximum of finitely many real linear functionals from signing its rows. Choose one with maximal dual B norm M. If M is positive, scale the B-dual direction x to infinity norm eight, choosing the functional's sign so that the first extremal coordinate is positive. Round x to an integral g with the extremal coordinate retained. Its squared B distance from x is at most $2.1(5/4)=2.625$. The squared length of g projected onto the line of x in the B metric is therefore at least $g^tBg-2.625>0$. The functional's absolute value on g is M times this projected length. Thus $M\le .998$, also valid for zero M. Since $.0014/\sqrt{1.5}<.002$, the result follows.

## FCE3 · NUMERICAL · Enclosing the entire energy norm

The triangle inequality on the piecewise linear interpolant of the signed integrand gives the absolute trapezoid majorant with error bounded by the integrated chord remainder. The norms of $L-\mu,L',L''$ are below 3.5, 125, 5500 using $\|\mu\|<.011$, phase derivative bounds 18,32,50 and second derivative bounds 13,0,13. Each second derivative pair has norm at most twice the sum of the squared phase speed and the absolute phase acceleration. From $W=y(1+\cos(\pi(y^2-1.05)))$ obtain bounds 2.864, 15, 150 for W and its first two derivatives. Hence the product second derivative norm is below 21000. The mesh error is at most $21000(1.21)^3/(12\cdot1536^2)$ times $\|v\|_2$.

Use QM3 printed means within $10^{-9}$ per entry. ACS3 gives under $10^5$ units at $10^{-60}$ per starting phasor, since every argument is below 60 in magnitude. The few scaled products per node have individual magnitudes below ten before the final conversion to integers, and their propagated errors below $10^{-48}$. Even allowing $10^{-7}$ for all mean and pre-floor errors together and $1536\sqrt6/10^9$ for final floors gives total below .0014 on unit v.

The verifier checks the displayed B by positive rational pivots. The attached C helper runs through $(17^6-15^6)/2=6373472$ points by fixing the first extremal coordinate at +8, restricting previous coordinates to $[-7,7]$. With $u=10^9J(g)$ and $v=10^6g^t B g$ the squared comparison is $10^6u^2\le996004(v-2625000)10^{12}$. The checked entry bounds give absolute inner sums below $5\cdot10^8$ in 32-bit signed arithmetic, u below $8\cdot10^{11}$ and v below $7\cdot10^9$ in signed 64-bit, and final products below $10^{30}$ in signed 128-bit. This uses a C11 compiler with signed 128-bit extension. The input and sources are local with the helper source hash pinned. Use B in place of the enlarged covariance in FCV2, retaining the FCU4 coefficient transfer and rounding allowances.

## FCE4 · NUMERICAL · Weighted Fourier enclosure

For T and X take $D=\mathrm{diag}(.2,1.4,1.4)$ in FCV2 and 1536 midpoint nodes per ACS1 block in FCU4. Trace remains three, so both Parseval derivative bounds and the midpoint bound $16.5\Delta^2$ are unchanged in the transformed Frobenius units. The tail multiplier is at most 1.4. On transformed unit inputs the original coefficient norm is at most 1.4, and weighting amplitudes and errors costs at most $\sqrt{1.4}$. The arithmetic error per node is below $6(\sqrt6+10^{-18})1.4\cdot10^{-18}+9(1.4)^2/10^{21}$ by FCU4. The $10^{-10}$ integrated arithmetic allowance is ample. The new total additions, checked including both exterior tails, are .00030 and .00082 times the transformed squared Frobenius norm. The coordinate multipliers are $100/4,100/196,100/196$ on diagonals and $200/28,200/28,200/196$ on off-diagonal pairs. Use the unchanged FCU4 and FCV2 Gram construction and rounding.

## FCE5 · PROVED · A single directional event for both Fourier axes

In micro-TV units form $R_E,R_T,R_X$ exactly as in FCW2, with the new d. Clipping charges are unchanged. In the coefficient transfer, $.04\cdot3\cdot2d\cdot3\cdot10^{-10}<10^{-11}$ still holds. Write $H_E,H_T,H_X$ for the respective rounded label Grams. The verifier supplies a real symmetric $H_*$ and physical Hermitian $R_*$ and checks
$$
 H_*>H_T,H_X,\qquad 35I<R_*<R_T,R_X,\qquad \max_j(H_*)_{jj}<.25.
$$
These are simultaneous inequalities checked by positive pivots and Hermitian principal minors. For finding candidates one may take half the sum plus half the operator absolute difference for the Grams and half the sum minus half the operator absolute difference for the residuals, then round outward. Only the integer witnesses in the program are needed.

The probe errors for the two axes are the same nine-label frequency differences. Thus the prediction vector $\xi$ in FCU1 is common. Its seminorm $\sqrt{\xi^tH_*\xi}$ bounds both Fourier seminorms, and the state-dependent allowance from $R_*$ is less than either required allowance. Therefore apply FCW3 once for $(H_E,R_E)$ and once for $(H_*,R_*)$ at half-order 10. On the common good event the strict inequalities hold uniformly over the states and the three full laws. This argument does not discard any outputs, times, positions or subsets, and no independence between error tests is needed.

## FCE6 · NUMERICAL · Result and controls

From this phase run `python3 -I -S -B -W error checks/envelope.py`. See the [program](checks/envelope.py), [C helper](checks/gridcheck.c), [receipt](experiments/envelope.txt) and [input list](checks/). The four failure ceilings in units of $10^{-9}$ are 695071, 2534652, 12232489 and 31251776, summing to .046713988 in probability.

**CONDITIONAL FCE7.** Thus **3,555,000,000** known incident launches suffice for uniform strict TV error below .00005 with confidence above .953286, conditional on the frozen assumptions. They cost as many reference attempts and fit the existing 81 unsigned 32-bit counters. A rate of ten million independent pairs per second would take 355.5 seconds before overhead. No achieved rate or count optimality is asserted.

Tests after the prior decision kept the SIC fixed and varied the prediction bounds. Pilot diagonal scalings of the energy covariance used .911/.86/.851 and .919/.847/.841 by pair. Both passed the floating-input shell trial. The second, with a fixed rounded B, was replayed on the rigorous rows. A preliminary Fourier test at 768 midpoints per block motivated a finer test. With 1536, at m of 390 million a pilot with the smoothed guards and new energy bound gave about .01389 on E, .02289 on T and .03550 on the proposed common Fourier test. Even dropping the separate T charge still gave about .0532 total. This failed upper estimate excludes no learner. The final run takes m of 395 million, keeps the same layouts, verifies the rounded matrix orders directly and charges only the combined Fourier event.
