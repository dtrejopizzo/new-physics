# A strict launch difference for an ordinary binary decision

## Record check

13 December 2026. See the [design](DESIGN.md), [context](../../01-context/), [register through 039-182](../../05-meta-and-planning/ROUTES-INDEX.md), [search](bibliography/), [FCX1](WORDS.md), [FEP1](FRONTIER.md), [FCO1](OVERLAP.md), [FDF3–4](FINITE.md), [FFB1](ALTERNATIVE.md) and the [input and moment certificates](REGION.md). This extends the earlier fixed-probe pilot to every adaptive bare probe. It uses the midpoint on the entire original edge 0, no shrinkage of the tested fault. The pilot used a mixture revealing some raw measurements to reach a common second moment. That method need not work for a low-information probe. The symmetric split below works without a lower bound on any raw information. Applying the FDF3 uniform third derivative directly was too costly. We estimate its average by applying the same recursion to a Gaussian density. The free bound uses Fourier inversion in place of the terminal smoothing. All constants and budgets were selected after inspection. No priority or hardware claim.

## FGD1 · PROVED · Decision and one-call control

The two known endpoint devices are fixed for the block. Use a = .000393 and x = 0 or 2a, with the same FCX1 raw edge and matched references as before. Every launch includes rejection. Keep independent resets, eight bright labels and one rejection, classical history and no retained quantum system. On the constrained side require the same assignment to support the one preselected nominal spectral response of FEP1. This necessary condition applies to either requested pair. We allow every adaptive bare probe, even allowing the assignment to change at each history if each one satisfies that response. Score a wrong endpoint as one and a correct endpoint as zero. The free arm has no signal constraint.

For one call at any fixed probe, with a fair prior, send the sign of the raw slope paired with the randomized signal event bit in FFB1. Keep rejection separate. This uses at most four bright values. The slope sign selects the more likely endpoint, so the event and the best raw binary decision coexist, even after optimization over the probe. More generally three predeclared binary prior and loss choices need at most three likelihood thresholds. Pair the index of the resulting at most four intervals with the event bit. Ties can use either adjacent decision. This preserves all three optimal raw one-call risks even if the choice comes late. These are controls for a single nominal event. They do not supply all nominal marginals.

## FGD2 · PROVED · Refinement and the overlap

At any history the word laws have form q(1 ± aX), with midpoint q and score X per unit x. The score is the conditional mean of the raw score. Use the certified bounds
$$
 E X=0,\quad u=E X^2\le U=.95665,\quad |E X^3|\le2.4,\quad E X^4\le105,\quad |X|\le73 .
$$
For the signed third moment use Jensen separately on the cubes of the positive and negative parts and bound the absolute difference by their maximum. Include independent policy seeds in the history. A mixed input can be resolved into pure preparations for these upper bounds by convexity.

For the converse, split each outcome equally at the midpoint with scores
$$
 Y=X\pm\sqrt{U-u}.
$$
The two endpoint laws of the split results are the split midpoint weights times one plus or minus aY according to the device. They are positive. Forgetting the split recovers the original law, so the original policy can ignore it. This mathematical enlargement is used only for a bound. At every history
$$
 E Y=0,\quad E Y^2=U,\quad E Y^3=E X^3,\quad
 E Y^4=E X^4+6u(U-u)+(U-u)^2<107 .
$$
Indeed the extra term is at most 1.8 U². Put z=aY, so |z|<.03 and E z²=D=a²U. Write m₃=2.4, m₄=107.

Use the FCO1 auxiliary process at successive conditional midpoints, starting at (y,1) with half log prior odds y and updating
$$
 (y_j,w_j)\longmapsto(y_j+\operatorname{atanh}z,\ w_j\sqrt{1-z^2}).
$$
The likelihoods relative to that process are $w_N e^{\pm(y_N-y)}$. Twice Bayes error is $E[w_N e^{-|y_N|}]/\cosh y$. The same identity applies to the separate free experiment using its actual scores. Also $E w_j\le e^{-jD/2}$ by the quadratic upper bound on the square root in the refined experiment.

## FGD3 · PROVED · A normalized heat estimate under the certified moment bounds

For the constrained side take y=0. Let $\phi_v$ be the centered Gaussian density of variance v. Define $F(v,t)=e^{-v/2}E e^{-|t+\sqrt v G|}$ for a standard normal G, and $K(v,t)=e^{-v/2}\phi_v(t)$. Then $F_v=(F_{tt}-F)/2=-K$ by FCO1. Put
$$
 c=.0002,\quad N=18\,298\,000,\quad V=c+ND,\quad v=c+(N-j-1)D
$$
at step j. Write $I_p=D\sum_{j=0}^{N-1}v^{-p/2}$. By the first summand plus an integral,
$$
 I_1<3.3,\quad I_2<9.52,\quad I_3<142,\quad I_4<5004.
$$

For a smooth function f set $H(z)=\sqrt{1-z^2}\,f(t+\operatorname{atanh}z)$ and $A=f''-f$. Differentiating with A evaluated at the shifted argument gives
$$
 H''=(1-z^2)^{-3/2}A,\quad H'''=(1-z^2)^{-5/2}(3zA+A'),\quad
 H''''=(1-z^2)^{-7/2}[(3+12z^2)A+8zA'+A''] .
$$
Gaussian derivative bounds of orders zero through four are $b_k v^{-(k+1)/2}$ with $b=(.399,.242,.399,.64,1.197)$. For order one maximize directly. The other orders follow by integrating the absolute Fourier multiplier $|t|^k e^{-vt^2/2}/(2\pi)$.

First bound the accumulated density at each step. Set $u_0=2v$ and $J_p=D\sum_{l=0}^{j-1}(u_0+lD)^{-p/2}$. Applying the preceding derivative formulas with $f(t)=K(u,t)$ gives
$$
 e^{(u_0+jD)/2} E[w_j K(u_0,y_j)]
 \le \phi_{u_0+jD}(0)+R(v),
$$
$$
 R(v)=\frac{1.003a}{6}\sqrt{m_4/U}
 [.036(J_1+J_3)+.242J_2+.64J_4]
 +\frac{1.00001D}{8}[.399J_1+.798J_3+1.197J_5].
$$
Indeed the mean linear term vanishes and $D A/2=D K_u$. Taylor through the quadratic costs at most the third derivative bound times $E|z|^3/6\le Da\sqrt{m_4/U}/6$. The variance remainder costs $D^2/8$ times the supremum of $|K_{tttt}-2K_{tt}+K|$ for variances between u and u+D. Sum the errors at $u=u_0+(j-l-1)D$ after multiplying by $w_l$ and taking expectations. The exponential factor left is at most $e^{D/2}$, absorbed with $(1-.03^2)^{-5/2}$ by 1.003. This uses only conditional moment bounds.

Since $u_0+jD\le2V$, the same integral comparison gives
$$
 J_1<4.7,\ J_2<9.6,\ J_3\le1.415/\sqrt v,\ J_4\le.5002/v,\ J_5\le.236/v^{3/2}.
$$
In particular
$$
 R(v)\le .000696(2.5+.051/\sqrt v+.321/v)
 +.0000000185(1.9+1.13/\sqrt v+.283/v^{3/2}).
$$
Thus $D\sum_j R(v)/\sqrt v<.039$. The Gaussian comparison
$|\phi'_v(t)|\le1.214\phi_{2v}(t)/\sqrt v$
follows by maximizing the ratio, with constant $2/\sqrt e$. Also
$$
 D\sum_j[v(V+v-D)]^{-1/2}<1.764
$$
by bounding $V+v-D\ge(1-D/V)(V+v)$ and integrating from zero to V, with first summand allowance $D/\sqrt{c V}$. The integral is $2\log(1+\sqrt2)$. It follows that
$$
 \frac{D}{3}\sum_j e^{(v+jD)/2} E[w_j |K_t(v,y_j)|]
 \le\frac{1.214}{3}(.399\cdot1.764+.039)<.302 .
$$

Now apply the derivative identities with $f(t)=F(v,t)$. Here $A=-2K$, so the quadratic term is $-DK$, and the cubic term after taking the conditional expectation is $-E[z^3\mid\text{past}] K_t/3$. The fourth derivative divided by 24 is at most
$$
 e^{-v/2}(.102/\sqrt v+.0049/v+.034/v^{3/2})
$$
in magnitude. The variance remainder in $F(v+D,t)$ is at most $.1D^2 e^{-v/2}(v^{-1/2}+v^{-3/2})$ by $F_v=-K$. Multiply by $w_j$, take expectations and telescope as above. For the cubic term use the averaged derivative bound just proved. This gives
$$
 |E[w_N F(c,y_N)]-F(V,0)|\le e^{-V/2}\epsilon,
$$
$$
 \epsilon=1.00001\left[
 .302 m_3 a/U+\frac{a^2m_4}{U}(.102 I_1+.0049 I_2+.034 I_3)
 +.1D(I_1+I_3)\right].
$$
Since $F(c,t)\le e^{-|t|}$, twice fair-prior error is at least $F(V,0)-e^{-V/2}\epsilon>.100005$. This applies to the entire enlarged adaptive class at the stated count and, by padding, to smaller counts.

## FGD4 · PROVED · Fourier upper bound for one free strategy under the certified word estimates

On the free side fix the certified midpoint assignment and probe, with raw tilt coordinate x as above. Write z for a times the actual word score. Its midpoint second moment satisfies $E z^2\ge d=a^2(.958041)$ and $|z|\le .001179$. At zero-based words 2 and 5 the two midpoint probabilities exceed .17 and the scores are in $[-.74,-.72]$ and $[.71,.73]$, respectively. Use $N=18\,286\,500$ independent calls. Fourier inversion of $e^{-|y|}$ and the product structure give the following upper bound for twice Bayes error at every prior,
$$
 \frac1\pi\int_{\mathbb R}\frac{|\psi(t)|^N}{1+t^2}\,dt,\qquad
 \psi(t)=E[\sqrt{1-z^2}\,e^{it\operatorname{atanh}z}].
$$
The omitted prior factor $1/\cosh y$ is at most one. Write b for $\sqrt{1-z^2}$ and A for $\operatorname{atanh}z$, with independent copies denoted by primes. Then
$$
 |\psi|^2=(E b)^2-E[bb'(1-\cos(t(A-A')))],\qquad (E b)^2\le1-d.
$$
For $|t|\le12$, $|A-A'|\le.00236$ and $|A-A'|\ge|z-z'|$. The quadratic minus quartic lower bound on one minus cosine gives $|\psi|^2\le1-d-.99992dt^2$. Hence the integral over this part is at most $F(.99992Nd,0)$ by extending the Gaussian integral to the whole line.

For the tail keep only the ordered pairs of words 2 and 5 in the nonnegative subtraction above. Their difference in A has magnitude $.00054<\Delta<.00060$ by the score bounds. Thus
$$
 |\psi|^N\le e^{-Nd/2}\exp[-.028N(1-\cos(\Delta t))].
$$
On $12\le t\le300$, the second factor is bounded by $e^{-.073t^2}$ using $1-\cos s\ge.49s^2$ for $|s|\le.18$. The integral of that bound divided by $1+t^2$ is below $e^{-.073(12)^2}/[145(2)(.073)(12)]$. On the remainder put $P=2\pi/\Delta>10000$. The same factor is bounded by $\exp[-.03\operatorname{dist}(t,P\mathbb Z)^2]$ from $1-\cos s\ge2s^2/\pi^2$ on $[-\pi,\pi]$. Up to P/2 starting at 300 the integral is below $e^{-2700}/18$. On the successive periods centered at kP, $k\ge1$, bound the denominator below by $(k-1/2)^2P^2$ and the Gaussian integral above by 10.3. The reciprocal-square sum over k is at most six by the first term and integral. Including both tails and $e^{-Nd/2}/\pi$, the added error is below .0000002. Thus twice Bayes error is below .099997 for every prior. As in FDF4, compact convex separation of randomized error pairs gives a single likelihood test with both errors below .05. In detail, if the closed lower rectangle with corner (.099997/2,.099997/2) missed the achievable compact convex set, a strict separating normal would be nonnegative, hence proportional to a prior contradicting the Bayes upper bound.

## FGD5 · CONDITIONAL · Launch difference

Given the stated input certificates and independent resets, 18,286,500 free launches suffice for both errors below .05 while even 18,298,000 launches with the signal requirement fail at equal prior. Every launch requires a matched reference attempt. The decision concerns two known endpoint devices. A free code need not support the signal and this result does not replace any lower or upper count for the unknown-reader calibration problem. No apparatus performance or microscopic origin is asserted.

The [rational checker](checks/endpoint.py) takes the bounds in FGR2–5 as hypotheses. It encloses each square root between adjacent multiples of $10^{-16}$, bounds positive exponentials from below by degree 50 Taylor sums and uses the integral for $F(v,0)=2\Phi(-\sqrt v)$ with the standard normal CDF $\Phi$. After scaling to $[0,1]$, the exponential in the integrand has 17-term upper and 18-term lower Taylor bounds by the signed remainder. Subtraction from one reverses these directions. The checker verifies the auxiliary inequalities including $|z|<.03$ and the contribution from both tails. It operates on inequalities without simulating a block.

The [receipt](experiments/endpoint.txt) gives twice the constrained fair risk at least .100008645 and twice the free minimax risk below .099996138 at the respective budgets. The constrained worst-case risk dominates its fair risk. By padding and integrality this proves a difference of **at least 11,501 launches** between minimum budgets for 95 percent accuracy, for either the fair or the minimax criterion. These are bounds on the minima. This result does not identify either optimal budget. See [FGD7](TRIAL.md) for the tolerance a physical comparison would have to address.

## FGD6 · PROVED · A narrowing control

Keep the same midpoint and the same nominal response class. For any integer $k\ge1$ take the devices at $.000393\pm a/k$ and multiply **both** budgets by $k^2$. The same two risk bounds hold. Indeed all midpoint scores per unit x are unchanged. The likelihood perturbations are divided by k and $D,d$ by $k^2$, leaving $V,ND,Nd$ fixed. The first-summand allowances in the integral bounds for I and J can only decrease, as do the coefficients in the Taylor remainders. The score intervals give $.00054/k<\Delta<.00060/k$ by the same derivative bound on atanh. The lower estimate for $N\Delta^2$ is unchanged and the period bound increases, so both Fourier tail controls still apply.

For $k=2$, 73,192,000 constrained launches remain insufficient while 73,146,000 free launches suffice. No assertion of exact quadratic scaling of the optimum follows. This control changes only the two hypotheses within the same path.
