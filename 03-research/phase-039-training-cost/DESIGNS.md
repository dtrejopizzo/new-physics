# Reference dimension and finite tests for noisy measurement designs

## Record check

13 December 2026. See the [decision](DESIGN.md), [register through 039-75](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [context](../../01-context/), [Hesse frame](LEARNING.md), [adaptive overlap](OVERLAP.md), [memory control](MEMORY.md) and [literature comparison](bibliography/). The finite test reopens 039-24 with an explicit measurement family and a retained quantum reference as a separate experimental arm. It also changes the use of the nine vectors in 039-13. Searches included depolarized designs, detector Fisher information, Hermite bounds, Hesse and dual tetrahedral states, measurement discrimination, environment seizure and ancillary rank. The fixed visibility pair near .5 and the count followed a pilot. The smaller examples and thresholds were selected after inspecting the model. No priority or optimal-count assertion.

[Brandsen, Dall’Arno and Szymusiak, v2](https://arxiv.org/pdf/1603.06320v2#page=5), pp. 5–7, Theorem 2 and Appendix A, use the same depolarized designs, extremal configurations and Hermite method for **communication capacity**. See also [Szymusiak, v2](https://arxiv.org/pdf/1405.0052v2#page=6), pp. 6–7, Theorem 1 and p. 9, for qutrit entropy. Optimizing entropy at every noise strength alone would not establish optimality for its second derivative. We prove the inequalities for the actual Fisher and affinity functions below. The assisted reduction is an instance of [Wilde et al., v2](https://arxiv.org/pdf/1808.01498v2#page=41), pp. 41–42, Definition 36 and Theorem 37, and [Katariya and Wilde, v2](https://arxiv.org/pdf/2004.10708v2#page=30), pp. 30–31, Definition 21 and Proposition 22. For the connection between ancillary dimension and optimizing rank compare [Naikoo, v1](https://arxiv.org/pdf/2608.11042v1#page=3), pp. 3–5, Theorems 1–2. The calculations use finite matrices and ordinary classical probabilities.

## FCY1 · PROVED · The best bare slope and affinity

Let $d\ge2$ and let $P_i$ be rank-one projectors on $\mathbb C^d$ with positive weights $w_i$ summing to one. Use a finite weighted complex projective 2-design, meaning
$$
 \sum_i w_i P_i=I/d,\qquad
 \sum_i w_i (\mathrm{tr}(P_i H))^2
 =\frac{(\mathrm{tr}H)^2+\mathrm{tr}(H^2)}{d(d+1)}
$$
for Hermitian H. The detector returns i, with effects
$$
 E_i(\theta)=w_i[I+\theta(dP_i-I)],\quad
 u=1+(d-1)\theta,\quad v=1-\theta .
$$
These sum to identity and have eigenvalues $w_i u,w_i v$, the second on the complementary subspace. For $0\le\theta<1$ they are strictly positive. This detector can be realized by replacing the incident state by $I/d$ with probability $1-\theta$ before the fixed measurement $d w_iP_i$. Only the outcome is observed. The replacement flag is inaccessible. All parameter derivatives keep the chosen input and conditional tests fixed at the local design point.

With a bare input state $\rho$ write $x_i=d\,\mathrm{tr}(P_i\rho)-1$. The label probabilities are $w_i(1+\theta x_i)$. Under the weights w, $-1\le x_i\le d-1$, $\mathbb E x=0$ and
$$
 \mathbb E x^2=(d\,\mathrm{tr}\rho^2-1)/(d+1)\le c=(d-1)/(d+1).
$$
For any smooth function g on this interval with $g''\ge0$ and $g'''\le0$, interpolate at $-1,c$ with derivative at c. The quadratic Q has nonnegative leading coefficient by convexity, and
$g(x)-Q(x)=g'''(\xi)(x+1)(x-c)^2/6\le0$
by repeated Rolle, with equality at the nodes. Therefore
$$
 \mathbb E g(x)\le \frac{c\,g(-1)+g(c)}{1+c}.
$$
Indeed the two-point distribution on the right has mean zero and second moment c. This argument reverses for concave g with nonnegative third derivative.

For $g=x^2/(1+\theta x)$ the derivatives are $g''=2/(1+\theta x)^3$ and $g'''=-6\theta/(1+\theta x)^4$. The single-shot classical Fisher information satisfies
$$
 F_{\rm bare}\le \frac{c}{(1-\theta)(1+c\theta)}.
$$
For testing $0\le\theta<\eta<1$ take $g=\sqrt{(1+\theta x)(1+\eta x)}$. Here $g''=-(\eta-\theta)^2/(4g^3)$ and $g'\ge0$, so $g'''\ge0$. The one-shot affinity, the sum of square roots of paired probabilities, is at least
$$
 A=\frac{c\sqrt{(1-\theta)(1-\eta)}
       +\sqrt{(1+c\theta)(1+c\eta)}}{1+c}.
$$

Both bounds are attained for the following equal-weight designs.

* For the four qubit projectors with tetrahedral unit Bloch vectors $n_i$, the vectors sum to zero and their mean outer product is $I_3/3$, giving the design identities by the Pauli expansion. A pure state antipodal to one vertex gives one $-1$ and three $1/3$ values.
* For the nine [FCL1 projectors](LEARNING.md), the frame expansion there implies $\sum_i(\mathrm{tr}(P_iH))^2=3[(\mathrm{tr}H)^2+\mathrm{tr}(H^2)]/4$. Each coordinate basis vector gives three $-1$ and six $1/2$ values. Here those projectors specify the **detector**, and the calibration probes may vary.

For bare independent launches with classical feedback these bounds hold at every common history. The likelihood scores have conditional mean zero so the total Fisher information is at most N times the bound, attained by repetition in the two examples. The affinity is at least $A^N$ by successively summing the final conditional observation. A common random seed may be included in the transcript. Shorter policies can be padded. These statements exclude entanglement across bare launches and any retained correlated quantum system.

## FCY2 · PROVED · A binary record with a retained reference

The effects remain positive semidefinite throughout $[-1/(d-1),1]$. Setting $p=u/d$, the detector is exactly a mixture with probability p of the effects $dw_iP_i$ and otherwise of $dw_i(I-P_i)/(d-1)$. These are both normalized POVMs. The negative endpoint is only used as an effect model. Its realization by a depolarizing quantum channel is unnecessary.

Send one half of $d^{-1/2}\sum_j |j\rangle|j\rangle$ into the detector and keep the other half. Given i, measure the reference with $P_i^t,I-P_i^t$, with transpose in that basis. The unnormalized conditional state is $E_i^t/d$. The reference measurement reveals the endpoint bit exactly, since the conditional supports at the two endpoints are orthogonal for each i. The flag for this particular representation is thus recoverable by using a correlated quantum system.

For N independent detector uses even a strategy with feedback and quantum storage can be simulated from N independent Bernoulli bits of parameter p by applying the indicated fixed detector each time. Conversely the assisted experiment above extracts those bits. Their sum is sufficient since conditional on the sum the string is uniform. This proves an exact comparison for every N and any classical final decision. It assumes destructive access to the measurement channel with only i returned, and no access to a detector environment or postmeasurement signal. The one-use optimum is
$$
 F_{\rm ref} = \frac{(p')^2}{p(1-p)}
             = \frac{d-1}{uv}.
$$
The ratio to the bare upper bound is $(d+1+\theta(d-1))/u$. At $\theta=.5$, the bare and assisted optima are respectively $4/7,4/3$ for the tetrahedron and $4/5,2$ for Hesse. At zero visibility the bare slope remains informative even though every input gives the same nominal probabilities, and the ratio for these designs is $d+1$. The singular endpoints of the mixture are outside the regular Fisher comparison. As a control, an orthonormal basis of projectors with weights $1/d$ is a first-moment design. A basis probe there already identifies the endpoint bit by whether its label recurs. No memory gain follows from the mixing formula alone.

## FCY3 · PROVED · How much memory is necessary

Use a pure bipartite input of marginal $\rho$ on the detector. Up to transpose and a fixed reference isometry the unnormalized endpoint contributions given i are
$$
 U_i=w_i u\sqrt\rho P_i\sqrt\rho,\qquad
 V_i=w_i v\sqrt\rho(I-P_i)\sqrt\rho .
$$
This follows by Schmidt expansion. Any conditional test has effects $K_{ij}$, with transpose and isometry absorbed. Write $A_{ij}=\mathrm{tr}(K_{ij} U_i)$, $B_{ij}=\mathrm{tr}(K_{ij} V_i)$. The two possible endpoint scores are $(d-1)/u,-1/v$, with difference $d/(uv)$. The observed score is their conditional mean. The lost Fisher information is the mean conditional variance,
$$
 F_{\rm ref}-F_{\rm obs}=\left(\frac d{uv}\right)^2
 \sum_{ij}\frac{A_{ij} B_{ij}}{A_{ij}+B_{ij}},
$$
with zero contribution for a zero denominator. For each i the inner sum is at least
$$
 \frac{(\sum_j\sqrt{A_{ij}B_{ij}})^2}{\mathrm{tr}(U_i+V_i)}
 \ge\frac{\mathrm{tr}(U_iV_i)}{\mathrm{tr}(U_i+V_i)} .
$$
The first step is Cauchy–Schwarz. The second applies the Hilbert–Schmidt triangle inequality to $\sqrt{U_i}K_{ij}\sqrt{V_i}$, whose norm is at most $\sqrt{A_{ij}B_{ij}}$ by factoring $K_{ij}$ into square roots. The same proof integrates against the trace measure of an arbitrary conditional POVM.

Since $\mathrm{tr}(U_i+V_i)\le w_i u$ and
$\mathrm{tr}(U_i V_i)=w_i^2uv[\mathrm{tr}(P_i\rho^2)-(\mathrm{tr}(P_i\rho))^2]$,
the first two design moments give
$$
 \frac{F_{\rm ref}-F_{\rm obs}}{F_{\rm ref}}
 \ge \frac{d(d\,\mathrm{tr}\rho^2-1)}{u(d^2-1)} .
$$
Thus a pure state attaining the optimum must be maximally entangled. With reference dimension $k\le d$, replace $\mathrm{tr}\rho^2$ by $1/k$ in this bound. This last statement also holds for mixed bipartite inputs by revealing a fixed pure-state decomposition, since each component has Schmidt rank at most k. Reference dimension d is necessary and sufficient for exact one-shot attainment under these assumptions. This counts the quantum system correlated with the signal at interrogation. It allows further ordinary classical storage and arbitrary trusted readout of that reference.

## FCY4 · PROVED · Exact qubit interpolation

For $d=2$, $U_i,V_i$ each have rank at most one. The second bound on the inner sum in FCY3 is attainable. Suppress i, put $a=\mathrm{tr}U$, $b=\mathrm{tr}V$ and diagonalize
$$
 L=(U-V+bI)/(a+b).
$$
Then $[(U+V)L+L(U+V)]/2=U$ since $U^2=aU$ and $V^2=bV$. On a spectral outcome of L with positive probability its eigenvalue equals $A/(A+B)$. Hence the inner sum equals $\mathrm{tr}(U(I-L))=\mathrm{tr}(UV)/(a+b)$. The basis may be chosen at the local design parameter and held fixed when differentiating.

Let the detector marginal have Bloch radius $r\in[0,1]$ and direction m, arbitrary at zero. Put $z_i=n_i\cdot m$. Direct substitution gives the smallest relative loss for that orientation,
$$
 r^2\sum_i w_i\frac{1-z_i^2}{1+\theta r z_i}.
$$
Indeed $\mathrm{tr}(P_i\rho^2)-(\mathrm{tr}(P_i\rho))^2=r^2(1-z_i^2)/4$. For $t=\theta r$ the function $(1-z^2)/(1+tz)$ has second derivative $-2(1-t^2)/(1+tz)^3$ and nonnegative third derivative. Applying FCY1 at $-1,1/3,1/3$ and choosing an antipodal orientation proves the exact tetrahedral optimum among pure bipartite inputs with that Schmidt spectrum,
$$
 F_{\rm tet}(r)=\frac{1-2r^2/(3+\theta r)}{1-\theta^2}.
$$
The reduced eigenvalues are $(1\pm r)/2$. The two endpoints recover the assisted and bare values. This formula concerns the best conditional measurement for each specified radius and local design point.

## FCY5 · CONDITIONAL · Equal budgets and two errors below five percent

Use the Hesse detector at either $\theta=.5-.0005$ or $\eta=.5+.0005$ for $N=12,300,000$ launches. Each device resets between uses. Require each probability of a wrong decision to be at most .05. The bare arm may choose a different trusted state after each observed history. The assisted arm uses one maximally entangled qutrit pair per launch and one trusted conditional binary reference measurement. The following comparison uses finite inequalities throughout.

For the assisted arm the count K of positive reference outcomes has parameter $p=2/3\pm1/3000$. Choose high if $K\ge2N/3$. With $q=2/3$ both errors are bounded by $\exp[-N D(q\Vert p)]$, where $D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p))$. This follows by the exponential Markov inequality at $\log(q(1-p)/(p(1-q)))$, of the appropriate sign. Integrate $(x-q)/(x(1-x))$ from q to p. Since $x(1-x)<.223$ throughout, $ND(q\Vert p)\ge N/(2\cdot.223\cdot3000^2)>3.06$. Each error is below .047 by summing the exponential series through degree 24.

For the bare arm use [FCO1](OVERLAP.md). The one-step midpoint probabilities are $w_i(1+x_i/2)$ and the half contrasts up to sign are $.0005 x_i/(1+x_i/2)$. Their absolute values are at most .001 since $-1\le x_i\le2$. Their second moment is at most $(.0005)^2(4/5)=2\cdot10^{-7}$ by FCY1. Use these bounds for r and d in FCO1, with smoothing .02 and final variance parameter 2.48. The sums satisfy $I_1<4$, $I_2<7$, $I_3<15$ by substitution, using $\log 124<6$. Use $\sqrt{2.48}<1.58$ and upper-bound the Gaussian integral to that argument by the even Taylor polynomial of degree 16 for the exponential, multiplied after scaling by $.797886>\sqrt{2/\pi}$. With $(1-r^2)^{-5/2}<1.00001$ the resulting overlap is above .11353. This lower-bounds the sum of the two error probabilities, which cannot both be at most .05.

**Small-count controls.** Use instead $\theta=1/4$, $\eta=3/4$. For the bare arm Cauchy–Schwarz on the difference and sum of the square roots of two densities gives total variation at most $\sqrt{1-A^{2N}}$. If both errors were at most .05, total variation would have to be at least .9. For the assisted arm declare high at $K\ge k$. The two entries in the last column are upper bounds on the respective errors, computed from $1-L(p_\theta)$ and $L(p_\eta)$ for $L(p)=\sum_{j=0}^{k-1}\binom Nj p^j(1-p)^{N-j}$.

| Design | N | k | $p_\theta,p_\eta$ | Lower bound on A | Lower bound on $A^{2N}$ | Assisted errors below |
|---|---:|---:|---|---:|---:|---|
| Tetrahedral | 32 | 25 | $5/8,7/8$ | .98101 | .293 | .04646, .03951 |
| Hesse | 21 | 15 | $1/2,5/6$ | .97349 | .323 | .03918, .04792 |

The A bounds follow by squaring in FCY1. For the powers, round both inner square roots down at 18 places. Both powers exceed .19, precluding the bare confidence target. These are sufficient separations, with no optimality claim for N.

This control changes both the measurement and the task. In particular the retained quantum system is an extra resource, separate from the independent reference attempts in [the trial account](TRIAL.md). The counts do not establish a calibration threshold for the LF4 detector, a hardware implementation of the Hesse channel, or a confidence advantage for a different parameter family.

**NUMERICAL FCY6.** Run `python3 -I -S -B -W error checks/auxiliary.py` from this phase. The [exact arithmetic](checks/auxiliary.py) and [receipt](experiments/auxiliary.txt) check both binomial tails, affinity powers and the close-pair bounds. The close-pair worst assisted error is below .04669. The 21-use prediction is falsifiable on a trusted nine-port detector. A port isometry has rows $\sqrt{dw_i}\langle p_i|$ for $P_i=|p_i\rangle\langle p_i|$, since its columns are orthonormal. Follow it with independent classical label replacement from w with probability $1-\theta$. Blind the visibility and erase the replacement flag. Score all launches including every port. Verify the calibrated setting and conditional reference measurements independently. Missing ports, accessible side channels or memory losses require rederiving the comparison.
