# CLOSED · Probe scheduling without a fair-sign assumption

## Record check

[448-1](../phase-448-timed-blocks/FINAL-MEMO.md) reopens with arbitrary preassigned pure qutrit probes, including sorting, repetition and randomization disclosed to the estimator. [Search](bibliography/). Priority OPEN. The mixture subtraction and Laplace parameter 14 were chosen after an initial weaker second-moment estimate.

## SCI1 · PROVED · Anonymous phases and arbitrary preparations

Use [TBC1](../phase-448-timed-blocks/FINAL-MEMO.md) with B≤90 consecutive time bins, each containing at least 555 of the 49995 attempted pairs at period 630T. Keep ideal number-resolved total port counts per bin and the same stationary passive path class with integer delays 0 through 6 in units d. No band labels, timestamps within a bin or detector side channels. Choose any pure reference in the three bands in every delayed slot, independently of the unknown common signal ray ψ, in advance. The entire classical schedule and apparatus may be known. No coherent superposition across probe slots. Work first in the independent whole-line block comparison.

For one block of n pairs write f_j=|⟨ψ,b_j⟩|². The output counts are obtained from the unordered union of independent folded phase pairs with density

    1−f_j cos(θ−φ)

relative to uniform circles, followed by the same port kernel p_l(θ) on every coordinate. Indeed UPC1 applies by degree six, and in each isolated pair the two direct terms of the wedge give the uniform law after summing bands. The exchanged amplitude is the product of the coefficient inner product and its conjugate. Folding is uniform by NYX1. Randomly permute all 2n positions before marking. Ordering these shuffled marks at random carries no extra information.

Relative to iid uniform phases the symmetrized likelihood has degree-l component (l active pairs) with Fourier support on characters having l positive and l negative unit frequencies at distinct positions. Each coefficient is (−1)^l e_l(f)/M_l where e_l is the elementary symmetric polynomial and M_l=(2n)!/((l!)²(2n−2l)!). Indeed each chosen subset contributes 2^l orientations with coefficient 2^(−l) times the signed product, then uniform permutation shares the sum equally. Squared norm is e_l(f)²/M_l. Passing to ports takes conditional expectations under the null. It contracts norms and preserves orthogonality between different support sizes because every active factor remains centered, with independent null coordinates.

## SCI2 · PROVED · Information per block

Put the uniform complex unit-sphere prior on ψ. For any b_j the overlap f_j has density 2(1−f) on [0,1] by normalizing three independent standard complex Gaussian coordinates (squared radii are exponential, dividing by their sum gives constant density on the simplex by the sum-squared Jacobian). Thus E f_j=1/3, E f_j²=1/6 and E f_j⁴=1/15. For l≥2, Jensen over subsets followed by arithmetic-geometric mean on their squared factors gives E e_l² ≤ binom(n,l)²/15. The combinatorial ratio binom(n,l)²/M_l equals the product of k/[2(2k−1)] for k=n−l+1,...,n. Each factor is ≤1/2 and for l≤20 it is ≤a=.251 since k≥536. Hence the expected squared norm of all orders ≥2 is at most a²/(15(1−a))+2^(−20).

For the first component write v_l=E[(cos θ,sin θ)|port l] under uniform phase, and C=E vvᵀ. The first likelihood component on ports is f̄ R, where

    R=−Σ_{i<j} v_i·v_j/(2n−1)

with v_i now evaluated at the ith observed port. Under the null its mean is zero and W=E R²=n tr(C²)/(2n−1) by centering. Conditional variance gives C≤I/2. Each output amplitude is a polynomial of degree ≤6, so [FER2](../phase-429-finite-exchange-router/FINAL-MEMO.md) gives |v_l|≤cos(π/8) by normalizing its polynomial coefficients. Thus tr C≤g=.854, and convexity on the two eigenvalues gives W≤a[g²+(1−g)²]. Zero-probability ports are omitted.

Let Q be the iid port null, P_ψ the block law and P its prior mixture. The mutual information in nats is E D(P_ψ‖Q)−D(P‖Q) by expanding logarithms. The first term is bounded by the expected chi-square divergence by log x≤x−1, with first component at most W/6. For the second, E_P R=W/3 by orthogonality. Since R≤n/(2n−1) by completing the vector square, R/3≤.2. For x≤.2, exp x≤1+x+.6x² by the alternating-side Taylor bound for x≤0 and a geometric bound on the positive tail from order two with ratio ≤.2/3. Nonnegativity of divergence to the normalized exponential tilt of Q by R/3 now gives

    D(P‖Q) ≥ W/9−log E_Q exp(R/3) ≥ 2W/45.

Consequently block information is at most

    J=a[g²+(1−g)²] · (1/6−2/45)+a²/(15(1−a))+2^(−20).

Conditional independence given ψ makes total information at most BJ by entropy subadditivity. For an independent randomized design condition first on the entire design and average. The proof does not cover adaptive designs.

## SCI3 · PROVED · Continuum risk floor

For any density estimate A with ordered eigenvalues 1−b−c,b,c and top eigenvector v let u=1−|⟨v,ψ⟩|². Write h=b+c. Squared Hilbert–Schmidt loss against the true projector is at least

    h²+b²+c²+2(1−h−b)u ≥ 2w−2w²,   w=min(u,1/2),

by replacing u by w using eigenvalue ordering and completing squares in h and b. Projection onto densities cannot increase risk. Under the prior u has density 2u. Thus for every A the prior Laplace expectation of exp(−14 loss) is at most

    ∫₀¹ 2u exp(−28w(1−w)) du < exp(−5.4).

The [rational check](checks/) uses exact cell masses, monotone left endpoint values, Taylor lower bounds for positive exponentials and a geometric upper remainder for exp(5.4). Tilting the prior by exp(−14 loss) separately at each observation and using nonnegative posterior divergence gives I ≥ 5.4−14 E loss. This applies to all estimators, including randomized ones by adjoining independent randomness.

Finally the TBC1 TV bound √E+E with E=3B·tail(299) holds uniformly for these pure schedules. Since squared loss is ≤2, actual minimax risk is at least

    (5.4−BJ)/14 − 2(√E+E).

The [receipt](experiments/schedule.txt) gives the Laplace ceiling and then bins, information ceiling in nats, TV ceiling and risk floor, all except bins scaled by a million. At 90 bins risk is at least .191913. Thus even optimizing all preassigned probes leaves a gap of at least .067147 relative to the .124766 upper bound of [HFO3](../phase-444-heterogeneous-fanout/FINAL-MEMO.md). The lower bound uses a continuous prior over pure signals and therefore also lower-bounds worst-case mixed-state risk. This extends the comparison at a weaker numerical floor. It does not require a fair random sign or the qutrit comparison menu on the coarse side.

## OPEN

The physical timing resource differs. No advantage over unrestricted marginal or signal-subspace strategies follows. Investigate whether adaptive probes chosen from past counts invalidate the prior moment step, and whether frequency-resolved outputs bypass the port-only information bound.
