# CLOSED · A triangular coherence loop arbitrarily close to the high frontier

## Record check

[966](../phase-966-irreducible-spin-memory/) obstructed compression but admitted reflection. [967](../phase-967-reflection-recovery/) broke reflection using visible flags. We remove those flags on the input and test actual recovery by independent lower and upper arguments. [Design](DESIGN.md), [metadata](bibliography/). No priority claim.

## CAM1 · PROVED · A continuous asymmetric triple

Take three equally weighted directions (s cos θ,s sin θ,c) at θ=0,2π/3,4π/3 with 0<s≤1/3 and c=√(1−s²). Write H for the high root curve of [961](../phase-961-paired-cone-frontier/). Let 0<k<1, p=(1+k)/2, q=1−p, t₀=√(c²+s²k²). Use a visible qutrit. Write X_ij,Y_ij,Z_ij for Pauli matrices in the ordered pair i,j extended by zero. Let Φ± denote projections onto (|0,1〉±|1,2〉)/√2. Define

    τ = I₆/6 + [−Z tensor Z_23
        + (X tensor X_23 − Y tensor Y_23 − X tensor X_31 + Y tensor Y_31)/2]/200,
    γ = (1−ε)(p Φ+ + q Φ−) + ε τ,
    0<ε<min(1/20,(t₀−c)/2).

The perturbation norm in τ is at most 3/200, so τ and γ are faithful. Both trusted marginals are tracial. Set a=(1−ε)/2, h=ε/100, b=aks, d=hs/2. The signed visible matrix has diagonal (ac,−(a+h)c,hc) and oriented entries 12,23,31 respectively b,d,−d times exp(iθ), with reverse entries conjugate. Its unperturbed 12 block before the h terms has eigenvalues ±a t₀. The shift on level 2 lowers the negative eigenvalue by at most hc. Coupling level 3 has norm √2 d. Consequently the two positive eigenvalues are at least min(a t₀−hc,hc)−√2 d>0. The negative eigenvalue −l obeys |l−a t₀|≤hc+√2 d. The bias g(θ)=2l satisfies

    (1−ε)t₀−3h ≤ g(θ) ≤ (1−ε)t₀+3h.

In particular every direction exceeds c and falls below t₀.

The matrix has zero trace and fixed half squared trace K. Its determinant is a constant minus 2bd² cos(3θ) by the oriented cycle. Thus l³−Kl equals minus the determinant. The derivative 3l²−K is the product of the two spectral gaps from the negative eigenvalue and is positive. Hence g increases strictly with cos(3θ). All three queried directions have bias t=g(0), the maximum. The reflected direction flips the cosine. Compactness and strict monotonicity give max_θ [g(θ)+g(θ+π)]/2 < t. Therefore no opposite pair attains the score.

## CAM2 · PROVED · No lossless flagged qubit readout

At zero azimuth, changing the sign of the middle coordinate makes every off-diagonal entry strictly negative. The lowest eigenvector has no zero components: replacing real components by their absolute values cannot raise the quadratic form, and the eigenvalue equation excludes a zero component in a nonnegative minimizing vector. Its middle squared amplitude exceeds one half. Indeed the 13 principal block has smallest eigenvalue at least hc−d>0. The ratio of the norm on 13 to the middle modulus is at most √(b²+d²)/l<1 by the bounds above (b≤1/6, d≤1/12000 and l>2/5).

At the trine angles the negative vectors are its rotations by diag(exp(iθ),1,exp(−iθ)). The Fourier determinant is nonzero and their pairwise overlaps have modulus at least twice the middle squared amplitude minus one. Thus the unique optimal signs are irreducible. For any exact compression, equality in the sign test forces each pulled-back contraction to equal its optimal symmetry by the spectral gap. Completeness then forces every Kraus matrix K of a flagged readout to intertwine all three symmetries with the optimal output signs, by the squared residual identity of ISM2. Hence K* K commutes with the three signs, so is scalar, impossible at rank at most two for a nonzero matrix.

Even approximate compression has a strictly positive minimum loss for each fixed k,ε. On the compact set of Hilbert–Schmidt unit 2 by 3 matrices and three output symmetries, the sum of squared residuals has positive minimum by the preceding rank argument. Rescale and sum as in ISM2. No uniform gap as ε tends to zero is asserted.

## CAM3 · PROVED · Recovery clears the proposed curve

For any extension with this accessible state satisfying [953](../phase-953-general-modular-recovery/) measure Φ+,Φ− and the remaining subspace. Each Bell outcome has reference probability at most 1/4 and signal probability at least (1−ε) times p or q. Hence the common root guarantee is at least

    (1−ε)^(3/2) H(t₀) > H(t).

For the strict inequality, PCF3 gives H′≥3c/(4√2 s²)≥9/2. Since t₀−t≥(c−3/100)ε, the improvement over H(t) exceeds the loss from multiplying H(t₀)≤1 by (1−ε)^(3/2), which is at most 3ε/2. Thus neither obstruction implies a violation. The test uses both Bell outcomes and need not have one dominant outcome near unity.

## CAM4 · PROVED · Sharp limiting adversaries

For rational p use a hidden uniform slot with proportions p,q of the two labels and every permutation. Conditioned on a slot assigned sign i, take (1−ε)Φ_i+ετ. The full memory marginal is faithful and identical for every permutation, and every accessible input is γ. For any common recovery replace its input by the old Bell mixture embedded into the qutrit and compare against the old pure-slot target. The root affinity for any finite test changes by at most 2√(2−2√(1−ε)) in total: each input and target changes by an ε mixture, so each pair of square-root probability vectors has chord at most √(2−2√(1−ε)), also after a channel. Taking the infimum preserves this bound. The original game cannot improve by allowing qutrit output, since a channel back to the first two levels fixes the targets and cannot decrease fidelity. The CRF3 converse therefore gives the worst best root upper bound

    H(t₀)+2√(2−2√(1−ε)).

For any desired threshold u strictly between c and one, choose rational p with t₀ approaching u from above and ε tending to zero with 2ε<t₀−u. All instances qualify. CAM3 and this converse show that the sharp infimum within this family is H(u), despite both failures at every positive ε. This is not a proof of the lower frontier over unrestricted asymmetric memories. No fixed lower bound on the asymmetry or compression gap is imposed.

Next test direct lower bounds away from this perturbative neighborhood, especially states with no distinguished pair of Bell outcomes. All program gates remain open.
