# A random number of local reflections

## Record check

13 December 2026. Read [design](DESIGN.md), [LD1–3](MODEL.md), [NP4–5](../phase-029-finite-collection/PASSIVE.md), [routes through 029-24](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md) and [source register](../../00-references/local-readout/). Searches inside the project and in arXiv, journals and web indices included quantum walks, two projections, alternating reflections, Chebyshev acceleration, Dolph windows, randomized order, nonnegative Laurent coefficients, verification gaps and mode sorting. See [the comparison](bibliography/) for locators. The block scan, walk, rational radius, degree and certificate weights were selected after inspecting the packet. They are design choices, not previously registered predictions.

**CITED.** Meeting a target on overlapping bond tests is closely related to [matching verification](../../00-references/local-readout/2206.15292v3.pdf) and [weighted paths](../../00-references/local-readout/1609.08571v3.pdf). [Szegedy](../../00-references/local-readout/quant-ph-0401053v1.pdf) treats products of reflections. [Koh et al.](../../00-references/local-readout/2006.09349v2.pdf) give an odd Chebyshev likelihood without an ancilla, and [Tosta et al.](../../00-references/local-readout/2307.11824v3.pdf) sample polynomial degrees. The response polynomial is the [Dolph filter](../../00-references/local-readout/lynch-1997.pdf), also used in [fixed-point search](../../00-references/local-readout/1409.3305v2.pdf). [Rivin, Theorem 2.1](../../00-references/local-readout/math-0301241v1.pdf) proves the needed coefficient positivity. The issue here is the actual verification **effect on all inputs**, its local cost and its spectrum on the finite electron signal. We derive the relevant identities explicitly.

## LF1 · PROVED · Fold once and verify every direction

Let t be a nonzero, fixed numerical design vector on the 688 stored modes. The [program](checks/filter.py) uses the integer output of NP5 divided by $10^{32}$ for the aligned packet. One rung layer rotates its two entries in each column i into $(\sqrt{p_i},0)$, where $p_i$ is the sum of their squared moduli. All $p_i$ are positive for this table. On a pair $(a,b)$ the rows $(\bar a,\bar b)/\sqrt{p_i}$ and $(-b,a)/\sqrt{p_i}$ suffice. Reject any signal on the unused row. The remaining target has entries proportional to $\sqrt{p_i}$ on a chain of length 344. Column zero is $|x|=41$. Row phases are defined by this rotation and matter for the held-out tests.

On the chain let $P_0$ be the direct sum of projections onto the restrictions of the target to pairs $(0,1),(2,3),\ldots$. Shift the matching by one for $P_1$, keeping singletons at the two ends as identity. Define
$$
 R_i=2P_i-I,\qquad S=(R_0+R_1)/2=P_0+P_1-I.
$$
Each reflection costs one parallel nearest-neighbor layer. So does a test of $P_i$, by rotating each pair to its target direction and counting, with singleton acceptance. Their common plus space is the target line since every neighboring ratio is fixed. The common minus space vanishes by the first singleton and successive pair constraints. Hence S is self-adjoint, with a simple eigenvalue one and no eigenvalue minus one. The other nonzero eigenvalues come in opposite pairs since $D=(R_0-R_1)/2$ anticommutes with S and $D^2=I-S^2$.

Choose a starting matching uniformly. Apply k reflections alternating from this start, then test the **next** matching by counting the bright outputs. Any rejected site or missing carrier gives the rejection report. With $n=2k+1$ the acceptance effect on the occupied row, averaged over starts, is
$$
                         A_n=(I+T_n(S))/2.
$$
Indeed each signed test pulled back through its prefix is an alternating word of length n beginning and ending in the same reflection. Let $W_n$ average the two alternating words of length n, with $W_0=I$. Left multiplication by $2S$ gives $W_{n+1}+W_{n-1}$ after cancellations, and $W_1=S$. This is exactly the first-kind Chebyshev recurrence. There is only one count stage. No controlled version of the chain evolution, auxiliary photon, repeated postselection or extra electron is implicit.

## LF2 · PROVED · Minimax polynomial for a spectral interval

Suppose all nontrivial eigenvalues lie in $[-\sigma,\sigma]$, $0<\sigma<1$. For an odd degree cap N let
$$
 p_N(x)=T_N(x/\sigma)/T_N(1/\sigma)
       =\sum_{n=1,3,\ldots,N}\pi_n T_n(x).
$$
All $\pi_n$ are nonnegative and sum to one. For a direct proof expand $T_N((1+h)x)$ in powers of $h=1/\sigma-1>0$ at h zero. Differentiating $T_j$ gives $j U_{j-1}$, and $U_{j-1}(\cos t)=\sin(jt)/\sin t$ is a sum of cosines with nonnegative coefficients by the geometric sum. Multiplication by x preserves the nonnegative cone by the product formula. Hence every derivative term times its power of x has nonnegative coefficients. Parity removes even degrees, and evaluation at one normalizes the sum.

Sample n by these probabilities before reading the signal. Every target is bright in every setting. On the complement the greatest eigenvalue of acceptance is bounded by
$$
 \frac12\left(1+\frac1{T_N(1/\sigma)}\right),\qquad
             T_N(1/\sigma)=\cosh(N\operatorname{arcosh}(1/\sigma)).
$$
This bound is optimal for the uniform polynomial problem. Any polynomial of degree at most N with value one at one and strictly smaller supremum norm on the interval would differ from $p_N$ with alternating signs at its $N+1$ extrema. This gives N roots in the interval and a further root at one, impossible. Equality forces the same polynomial by interpolation at the extrema, since the weights at the exterior point one have strictly alternating signs. For odd responses on a symmetric interval the largest positive excursion equals the supremum of the modulus. Thus for uniform quarter rejection take the least odd N at least $\operatorname{arcosh}(2)/\operatorname{arcosh}(1/\sigma)$. The maximum depth is $(N+3)/2$ **including** the rung rotation. This minimax result requires interval robustness. The finite spectral certificate below is separate.

## LF3 · NUMERICAL · Finite spectrum and a lower bound inside the family

The [exact rational check](checks/filter.py) and [output](experiments/filter.txt) give
$$
 .999636<\sigma_2<.999637,\qquad
 1/T_{49}(1/.999637)<.49848 .
$$
Here $\sigma_2$ is the largest absolute eigenvalue away from the target. Use $\sigma=.999637$ exactly. Degrees 1 through 49 odd give maximum depth **26** and average depth about 19.65. The final, longest setting has probability about .50743. The worst complementary acceptance on the folded chain is below .74924. The unused row is rejected exactly.

**Spectral certificate.** Write $P=\operatorname{diag}(p_i)$. By expanding each local projection,
$$
 P^{1/2}(xI-S)P^{1/2}=(x-1)P+\mathcal L,\qquad
 \mathcal L=\sum_i\frac{p_i p_{i+1}}{p_i+p_{i+1}}(e_i-e_{i+1})(e_i-e_{i+1})^* .
$$
The negative inertia equals the number of eigenvalues strictly above x, away from equality. In the program p is scaled by $10^{64}$, changing no inertia. The successive scalar pivots are the diagonal entries minus the square of the preceding edge weight divided by the preceding pivot. The update is monotone on each sign interval. Round pivot bounds outwards and check they stay strictly on one side of zero. The counts are 2 at .999636, 1 at .999637 and 344 at −.999637. All tests use integers and fractions.

**Discrete obstruction.** An exploratory finite linear program selected 24 signed spectral points. For positive centers $x_i$ recorded in DUAL, each interval $x_i\pm2\cdot10^{-11}$ contains one nontrivial eigenvalue by the same pivot test. Give the eigenvalue the sign of its table weight, using the spectral symmetry, and weight it by the normalized absolute weight. For **each** odd degree $n\le47$ the mean $T_n$ over these points exceeds .51948. The program evaluates the rational centers and subtracts $47^2(2\cdot10^{-11})$ using $|T'_n|\le n^2$ from the cosine sum. Therefore any convex mix of these lengths has maximum residual above .51948 at some nontrivial eigenvalue. Unequal starting probabilities cannot rescue the bound. On an eigenvector of S the signed expectations for the two words of a given odd length coincide. To see this on a nonzero spectral pair, conjugate by $\operatorname{sign}(S)$ on its invariant two-eigenvalue subspace. It fixes S, exchanges the reflections since D anticommutes, and acts by a scalar on the chosen eigenspace. The selected points are all nonzero.

Hence **26 is exact for the unattenuated alternating-test family requiring acceptance at most .75 on every orthogonal stored direction**, with the stated rung layer and terminal bright decision. It need not be the least depth for incident verification, arbitrary classical processing, nonalternating gates, or a different fold. In particular the incident lower bound is [LN3](NECESSITY.md), not 26.

## LF4 · CONDITIONAL · Continuum guarantee and time budget

Use [NP5](../phase-029-finite-collection/PASSIVE.md) with the identical launch quadrature, open-chain sine transform, integer grid and error bounds. Each stored column of the actual packet is included, with total vector error $e<3\cdot10^{-8}$ for $Cf$ against t. The same norm bound holds for the two alternatives. The squared mass $s$ lies between .9999858 and .9999861 by the check with a $3e$ allowance. The projector onto $t/\|t\|$ differs from the exact target projector by at most $e/\sqrt s< 2e$, by orthogonal projection. Substituting in [LD3](MODEL.md) gives the incident guarantee $Q\succeq(I-F)/4$ even for arbitrary inputs outside both codes. The ideal aligned rate lies between $1-s^2$ and $1-s^2+e^2$ since the extra rejection is bounded by s times the squared norm off the design line. Thus
$$
           \alpha<.000029
$$
with the central computation about .00002813. The ideal design almost attains the absolute missed-pair floor. No assumption that a single qubit describes the full incident orbital enters the bound.

Each layer is synthesized by the Hermitian logarithms of its disjoint unitaries with eigenvalues chosen in $[0,200]$ in $h/T$ units for duration $2\pi/200$ in $\hbar/(h/T)$ units. At $T=100$ ps this costs .5 ps per slot and a maximum scale about 8.27 meV. Thus every sampled sequence fits **13 ps** after the free flight. Reserve another .5 ps for common-path recombination if needed and at least 286.5 ps of the previous 300 ps allowance remains for storage, counting, synchronization and routing. The 1.783 ns free flight is additional. This is a sufficient schedule under full control of the folded links, not a fabricated latency or a circuit bandwidth. For variable-duration pulses use the [separate action lower bound](NECESSITY.md).

Allow .000228 reference timing probability cost, .000072 coherent transfer, .0001 free dynamics, .00004 storage, routing and counts, .000002 operator error per complete parallel layer, and $10^{-9}$ TV for setting probabilities. Their sum is below .0005. The [ND3 argument](../phase-029-finite-collection/DECISION.md) uses trace distance, telescoping gate errors and an integrated Hamiltonian error. The 25 rational probabilities can be rounded down on a 40-bit denominator with leftover assigned to one setting, costing at most $25/2^{40}$ in variation. This allowance also covers the binary marginal. The uniform lower test then loses at most .0005 in probability, and the previous [monitored trial](../phase-028-orbital-readout/TRIAL.md) still requires all other memory controls. Neither a spin-dependent path phase nor unmonitored motion is licensed.

**Discarded shorter designs.** The unmodified free count fails by NP3. An exploratory scan tested interlaced partitions into consecutive column blocks. Within each block accept only its local target, choosing one partition fairly. For width 88 use cuts at 41 and 86 modulo 88, for width 92 at 33 and 80 modulo 92, counting columns from the left and clipping at the ends. The overlap matrix of the two sets of normalized block targets has entries equal to intersection mass divided by the square root of the two block masses. For its singular values u, the two-partition acceptance has eigenvalues $(1\pm u)/2$ on principal pairs by taking sums and differences of their left and right target combinations. Orthogonal directions outside the spans are rejected. To compute u, form the symmetric off-diagonal dilation of the overlap matrix. The blocks alternate along a path. Congruence of x minus this dilation by square roots of block masses gives diagonal x times each block mass and off-diagonals minus consecutive intersection masses. The program counts negative pivots as in LF3. The second singular value is in (.519,.520) for width 88 and (.491,.492) for width 92. The latter passes and takes at most 46 layers after folding by compression from both ends, one final central gate included. The former misses the sufficient stored-space criterion. This comparison motivated the local reflections. It cannot exclude other block schedules.
