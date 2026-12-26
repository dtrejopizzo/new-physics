# What an unrestricted joint measurement can do

## Record check

13 December 2026. The [design](DESIGN.md) and [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) specify the unrestricted control for 032-27. Checked [routes through 032-27](../../05-meta-and-planning/ROUTES-INDEX.md), especially 012-5–9 and 032-23–27, [brief](../../01-context/RESEARCH-BRIEF.md), status, ledger, project and context for joint measurability, cloning, depolarization, robustness, fixed parents and marginal recovery. [JR1](../phase-012-joint-register/DECODER.md) fixes four qubit reports. [QM1–2](../phase-032-three-packets/MARGINALS.md) specify two qutrit tasks and identify each state from two laws on separate preparations. Here each incident input yields one pair, either energy and temporal profile or momentum and position. The parent may depend on which pair is requested. See [precedents](bibliography/FREE.md). No priority claim.

## SF1 · PROVED · A positive joint density

Use the entire span in QM1 and the inner product linear in the second slot. All effects on this three-dimensional space are bounded. Write the two POVMs as $A=3P\,d\mu$, $B=3Q\,d\nu$, where $\mu=\operatorname{tr} A/3$ and $\nu=\operatorname{tr} B/3$ are probability measures. Evaluating one spectral amplitude or one Fourier amplitude gives a rank-one density almost everywhere with respect to the corresponding trace measure, so P and Q are orthogonal projections of rank one, each of mean $I/3$. They need not commute. Put $A_\lambda=\lambda A+(1-\lambda)I\,d\mu$ and likewise for B. Let L denote the largest common visibility over all joint POVMs on the Borel product. Attainment follows below.

For real a take the joint measure
$$
 \frac{9(P+Q-aI)^2}{8-12a+9a^2}\,d\mu\,d\nu .
$$
It is positive even for coincident directions. Integrating the square against $\nu$ gives $(5/3-2a)P+(1/3-2a/3+a^2)I$, with the symmetric identity for Q. The measure is normalized with
$$
 \lambda=\frac{5-6a}{8-12a+9a^2}.
$$
At zero this gives the cloning value $5/8$. At $a=(5-\sqrt{17})/6$ it gives $L\ge(1+\sqrt{17})/8=0.640388\ldots$ for **each** pair. This is the [Designolle–Farkas–Kaniewski construction](../../00-references/free-joint/1906.00448v5.pdf), (17), (26)–(28), (C3)–(C9), with $x=1-2a$, $y=a^2$ in (C3), integrated directly for continuous outcomes. The result optimizes no detector parameters. The limit of the ansatz is visible already for identical observables, where reporting one sample twice achieves one.

At $\lambda=1$ the spectral marginal would force every conjugate event to be a smearing by [Pellonpää, Theorem 1](../../00-references/decision-count/1308.3154v3.pdf). Indeed the joint submeasure at that event is dominated by A, so its density lies between zero and $3P$ and is a scalar multiple of P. Thus the three templates would have equal conjugate laws because they have equal spectral laws. QM2 excludes this. The next bound quantifies the obstruction.

## SF2 · PROVED · A three-label witness

Let S have as columns the normalized physical templates in order $0,T,X$, and $G=S^\dagger S$. Use u for the spectral output in both tasks, undoing the bijective momentum relabeling. Define $z=(1,e^{-i\theta_T},e^{-i\theta_X})^t/\sqrt3$, $Z=zz^\dagger$. The spectral measure in template coordinates satisfies
$$
 S^\dagger A S=3 f^2 Z\,du,\qquad d\mu=f^2(z^\dagger G^{-1} z)\,du.
$$
If H is any candidate joint measure, $D=S^\dagger H S/3$ is positive with total trace one. For an arbitrary measurable guess $j(s)$ of the input label from the conjugate output s, put $J_j=e_je_j^\dagger$ in label space. Since $|z^\dagger e_j|=1/\sqrt3$, the largest eigenvalue of $Z+J_j$ is $1+1/\sqrt3$ by the two-vector Gram matrix. Integrate against D, allowing singular couplings.

- The integral of $\operatorname{tr}(Z\,dD)$ is at least $\lambda+(1-\lambda)/3$. The replacement contribution uses $(z^\dagger G z)(z^\dagger G^{-1}z)\ge1$ by Cauchy–Schwarz. No orthogonality approximation is made.
- The integral of $\operatorname{tr}(J_j\,dD)$ is $\lambda p+(1-\lambda)/3$, with p the ideal Fourier success probability for equal prior probabilities. The replacement law guesses independently of the input.

Thus
$$
 L\le \frac{1+\sqrt3}{1+3p}.
$$
This uses two different tests on a single candidate parent. It is a spectral witness of the type in (18) of the cited framework. No detector has to measure the nonorthogonal template label. As a control, an uninformative guess gives no restriction. The same proof tolerates a finite spectral partition by replacing Z with a representative in each bin. If the uniform operator error is b, add $3b$ to the numerator. The cross overlap with each basis vector stays fixed, and the spectral score changes by at most b. Such bins exist by continuity on the support.

### SF2a · NUMERICAL · Definite gap at 100 ps

For the [cosine templates](../phase-031-code-union/SEVEN.md) use disjoint half-open windows in the dimensionless s of QM1, assigning the remaining tails to any one label. Count only correct guesses inside their windows. The [code](checks/free.py) and [receipt](experiments/free.txt) give

| Law | 0 | T | X | p above | L at most |
|---|---|---|---|---:|---:|
| Time | $[-7,3)$ | $[3,17)$ | $[-72,-7)$ | .988599 | .688904 |
| Position | $[-6,16)$ | $[-26,-6)$ | $[16,48)$ | .982220 | .692244 |

The ceilings use unrounded floors from the code. Window selection on 13 December followed inspection of the template phases. The initial position split at $-8$ gave ceiling .701653. Scanning $-5,-6,-7$ gave .694199, .692244 and .694667 with all other ends unchanged. Substitute those boundaries for both occurrences of $-6$ in the window list to repeat. This is a deterministic inequality for each choice, with no fit to observed counts. Optimal bins have not been established.

**Error certificate.** Run `python3 -I -S -B checks/free.py` from this phase with Python 3.9.6. The inner integral uses $k=\sqrt u$ (dimensionless), endpoints $\sqrt{.05},\sqrt{2.05}$, phase $\theta_j(k^2)$ plus $-k^2s$ or $+ks$, and amplitude $2k f(k^2)$ or $\sqrt{2k} f(k^2)$ respectively. Square the modulus and divide by $2\pi$. The code sums Fourier nodes by phase recurrence. For interpolation degree n on a panel of length h, the nodal product is bounded by $n!(h/n)^{n+1}$ by splitting around the containing subinterval and bounding distances on each side by successive mesh multiples. Multiply by the derivative bound divided by $(n+1)!$ and total integration length. For complex values project onto the phase of the pointwise error first.

1. Use 128 inner panels of degree 14. On each radius .04 disk centered on the real interval the square root uses the positive branch, $|\Im k^2|<.115$, the cosine modulus is below 1.02, and the phase imaginary part is bounded by $.115(72+2\pi)+32(.04)<10.4$. Thus a $10^6$ majorant suffices. By Cauchy the unnormalized amplitude error is below $2\cdot10^6(14!/14^{15})(1/4)^{15}<10^{-8}$.
2. Each exact amplitude has modulus at most $\sqrt2$ by normalization in its native spectral variable and support width at most two. Its probability density therefore has node error below $10^{-8}$ including the roundoff below. For the exact density the order 11 derivative is bounded by $2^{11}/\pi$ by the double integral, since the frequency is a difference on that support. Degree ten on unit outer panels gives integrated remainder below $100\cdot2^{11}/(3\cdot11\cdot10^{11})<10^{-7}$. The absolute weight sum is below $100$ per panel as checked rationally. Even 100 panels therefore cost less than .0002 in probability with all errors.
3. Fixed-point scale $10^{32}$, integer square roots, rational cardinal weights and Machin bounds as in [QM3](../phase-032-three-packets/checks/marginals.py). In last-place units each inner node errs by at most three, its square by eleven and each initial angle by less than 2000, with $|s|\le72$. Phase reduction uses fewer than 40 turns. At reduced modulus below 3.15 the Taylor tail after order 56 is below one unit, and each floor error propagates by at most $\exp(3.15)$ in the term recurrence. Even $10^5$ units per complex phase or prefactor suffices. The 1000 or fewer phase steps multiply by factors of modulus at most $1+10^{-27}$ with each complex product floored within two units, giving error below $10^{-22}$ per phasor. Inner total absolute weights below 200, factors below four and fewer than 2000 weight floors give amplitude roundoff below $10^{-17}$. Outer weight floors and division by the fixed-point $2\pi$ contribute below $10^{-20}$ to a window mass. All other sums and the reported outward rounding use integers or fractions.

## SF3 · PROVED · A convergent enclosure with a positive repair

Use finite Borel partitions on the two axes. Compute the maximum t in $[0,1]$ admitting positive semidefinite blocks $H_{ij}$ with row and column sums $A_t(i), B_t(j)$. This finite semidefinite program is (23) of the cited framework. Compactness gives an optimum. Coarsening any joint measurement gives $L\le t$. Lifting the blocks by independent sampling inside each bin generally gives only **averaged** marginal directions. This error matters even for low probability outcomes.

Mark some cells on each axis bad. Require on every remaining cell an oscillation in operator norm at most $\delta$ of $3P$ or $3Q$ respectively, ignoring trace-null sets. Let m be the sum of the two bad trace probabilities under $\mu,\nu$. Then
$$
 \boxed{\quad t/(1+3m+2\delta)\le L\le t.\quad}
$$

**Construction.** Keep only blocks with two good indices and spread each by the conditional $\mu,\nu$ independently inside its bins, giving a positive submeasure C. Omitted blocks sum to $R=I-C(\text{all})$, with $0\le R\le3mI$ by the marginal traces. Write the missing first marginal as $A_t-C_1=U+\Delta$.

- On bad rows U is $A_t$. On good rows U spreads the omitted blocks' row sums by the conditional $\mu$. This gives $U\ge0$ with total R.
- On good rows $\Delta$ is the difference of $A_t$ from its own conditional average. It has zero total and density relative to $\mu$ bounded in norm by $\delta$. On bad rows it vanishes.

Likewise $B_t-C_2=V+\Gamma$ with V positive of total R and $\Gamma$ of total zero. Set $\eta=3m+2\delta$. Add to C the measure
$$
 U\otimes\nu+\mu\otimes V+\Delta\otimes\nu+\mu\otimes\Gamma+
 (\eta I-R)\,(\mu\otimes\nu).
$$
Here products attach classical coordinates, with only one operator space. The last three terms together are positive by the density bounds. The new marginals are $A_t+\eta I\,d\mu$ and $B_t+\eta I\,d\nu$. Division by $1+\eta$ proves the claim. All bad cells, including overflow, are represented.

**Effective refinement for the physical packets.** Choose positive rational tolerances tending to zero for m and $\delta$. Use the full u interval and an increasing conjugate window, marking both exterior intervals bad. On compact interiors the physical unnormalized evaluation vectors are analytic in the real argument, with Fourier components entire by compact support. A common zero must be a zero of the unphased component, which is nontrivial, so only finitely many occur on a compact interval. Outside arbitrarily small neighborhoods of these and endpoints, the trace density has a positive minimum and the normalized directions have uniformly bounded derivatives. Consequently finite rational meshes with strict oscillation and bad-mass bounds exist. To find them enumerate window sizes, meshes, markings and precision in parallel. Certify good bins by interval enclosures of evaluation vectors and their derivatives, using a positive lower bound for the squared norm before dividing. For example for an evaluation column v in orthonormal coordinates, $3vv^\dagger/\|v\|^2$ has derivative norm at most $12\|v'\|/\|v\|$. Orthonormalization is computable by the positive Gram bound in US1. On bounded windows uniform quadrature with derivative bounds suffices for v and its derivatives by inserting powers of the spectral variable. Compute the bad mass by subtracting the good masses from one on each axis. No rate of convergence of pointwise directions at infinity or detection of exact zeros is needed.

**Finite precision.** Every interval of positive length inside these supports and each exterior Fourier cell has strictly positive trace probability by analyticity. All block marginals are computable, with tail cells obtainable by increasing compact integration and bounding the remaining trace by normalization. Lower certificates for a rational visibility below t exist by mixing the optimal joint array with the strictly positive independent replacement array at zero. Approximate the upper left subarray by rational Hermitian matrices, then complete the last column and row by exact marginal subtraction. Strict positivity is certifiable by converging enclosures. Upper exclusion at rational visibility above t can even use exhaustive interval subdivision on a compact box of Hermitian entries in $[-1,1]$, testing marginal equalities and all principal minors. Every infeasible point violates a closed constraint strictly, so finitely many certified exclusions cover the box. Parallel searches with trivial endpoints zero and one thus bracket t arbitrarily closely. This is a convergence guarantee without a practical runtime bound.

Finally, for a sequence of feasible continuous visibilities tending to the supremum, the scalar trace measures divided by three have fixed marginals $\mu,\nu$, hence are uniformly tight. Apply weak subsequence compactness to the finitely many positive scalar measures on basis vectors and their real and imaginary superpositions, all dominated by the trace. Polarize the limits. Positivity against nonnegative bounded continuous functions gives a positive matrix measure, and testing the constant and single-coordinate functions preserves normalization and the limiting marginals. Thus the supremum is attained. Compare [Kuramochi, Proposition 25](../../00-references/measurement-equivalence/2002.03504v2.pdf) for the abstract compactness result.

**Scope.** Unitary changes on the span and invertible measurable relabelings with measurable inverse preserve the optimum by transporting the joint POVM both ways. The comparison keeps one incident state, the same coordinate conventions and all outcomes. It allows arbitrary apparatus, including coherent ancillary operations and arbitrarily many output labels. It does not impose the charge reader, its ancillary electron, finite setting budget, losses, calibration uncertainty or restrictions on implementation energy. Neither a second signal copy nor Gaussian statistics are assumed. The two intervals overlap. No ordering of the exact optima or universal physical tradeoff follows.
