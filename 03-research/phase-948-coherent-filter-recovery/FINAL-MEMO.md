# CLOSED · Exact recovery of a coherent filtered phase orbit

## Record check

[947](../phase-947-modular-lift-angle/FINAL-MEMO.md) separated the GNS and transpose lifts. Here the signal crosses the distinct rows. [Design](DESIGN.md), [search](bibliography/). Analytic results only, with no claim of priority.

## CFR1 · PROVED · Fixed marginal continuous orbit

Take a finite probability law w_l>0 on strengths 0<s_l≤1. Write u_l=√(1−s_l²), a_l=√((1+u_l)/2), b_l=√((1−u_l)/2). For each l use two hidden classical slots ±, with (a,b)=(a_l,b_l) and (b_l,a_l) respectively. Each slot has weight w_l/2 and normalized trusted-visible state

    ψ_ab(θ) = a |00〉 + exp(iθ) b |11〉,    0≤θ<2π.

This is the output of a diagonal instrument with Kraus operators √w_l diag(a,b) on the memory half of a phase Bell pair. Summing squared Kraus operators gives identity. The full memory marginal has blocks (w_l/2) diag(a²,b²), faithful and independent of θ. The trusted marginal is tracial. Restrict to the visible qubit by forgetting slots. In the displayed two-vector basis the restricted state is

    ρ_θ = (1/2) [[1, t exp(−iθ)], [t exp(iθ), 1]],   t=Σ w_l s_l.

For the 945 balanced queries choose X,Y instead of X,Z by a fixed trusted rotation. Each signed memory functional is a rotated equatorial Pauli times t/2, hence both norms equal t. As throughout 944 the optimal delayed score is evaluated for each state individually. No unknown-phase oracle is allowed in the common recovery.

The conditional slot laws given the two memory basis values have entries w_l a² and w_l b² with affinity t. In √ρ_θ the off-diagonal entries have modulus (√((1+t)/2)−√((1−t)/2))/2. Thus [MLA2](../phase-947-modular-lift-angle/FINAL-MEMO.md) gives

    δ²=(1−t)(1−√(1−t²)).

This is positive for every interior t. There is no reference expectation then.

## CFR2 · PROVED · Optimum over every common channel

The best worst-case squared fidelity on the full orbit is

    F = Σ w_l L_t(s_l),    L_t(s)=(1+√(1−(1−t²)s²))/2.

Any channel to the direct sum is an instrument. For a slot j write x_j,y_j for the Euclidean norms of the 00 and 11 diagonal Kraus entries of that branch across its Kraus list. Trace preservation gives Σ x_j²≤1 and Σ y_j²≤1. Only those entries contribute to overlap with the target vector, because the trusted indices fix the input and output memory indices. Cauchy–Schwarz bounds the unnormalized overlap by

    (a² x_j²+b² y_j²+2tab x_j y_j)/2 ≤ L_t(s_l)(x_j²+y_j²)/2.

Indeed the quadratic matrix has trace one and determinant (1−t²)s_l²/4. For a target pure in each classical block, root fidelity is the sum of square roots of block weight times overlap. This follows by taking the square root of the target-sandwiched output blockwise. Therefore root fidelity is bounded by

    Σ_j √(w_l L_t(s_l)) √(x_j²+y_j²)/2 ≤ √F

by Cauchy–Schwarz and the paired slots. This holds even for channels tailored to one phase.

For equality choose the nonnegative unit top eigenvector of each quadratic matrix, swapped for the opposite slot. Scale it by √(w_l L_t(s_l)/F) to obtain (x_j,y_j). Each pair contributes w_l L_t(s_l)/F to each sum of squares. A single diagonal Kraus operator diag(x_j,y_j) per slot is therefore trace preserving in aggregate, attains both inequalities and is independent of θ. Appending a fixed faithful type III spectator preserves optimality by simulation and discarding.

## CFR3 · NO-GO · Bias and modular angle do not fix recovery

For fixed 0<t<1, L_t is strictly concave in s by differentiation. Hence

    1−t(1−t)/2 < F ≤ L_t(t) < 1.

The lower limit is the endpoint chord, approached by laws on ε and 1 with mean t as ε decreases to zero. The upper endpoint is attained by constant strength. In particular at t=1/2 compare constant 1/2 with equal weights at 1/4 and 3/4. Both can use the same number of slots by splitting the constant law. Their scores and δ agree exactly but their optimal fidelities differ strictly. Their full reference states differ, so this does not disprove a formula using richer reference data.

For constant strength the transpose channel from 947 has Kraus entries (a,b) in each slot by the row formula for W. Its squared fidelity is 1−(1−t)t²/2 by the same overlap calculation. It falls strictly below L_t(t) since the two component ratios of the quadratic matrix applied to (a,b) are a²+t b² and b²+t a², unequal in the interior. Thus both an unavoidable loss and an avoidable channel penalty occur.

## CFR4 · PROVED · Relation to the universal question

These families cannot violate the 945 floor. Indeed L_t(s)≥(1+t)/2 for s≤1. The probability vector t(1,0,0,0)+(1−t)(1,1,1,1)/4 is feasible in [CRF1](../phase-945-centralizer-fidelity/FINAL-MEMO.md), so B(t)²≤(1+3t)/4 by bounding each square root by the largest. This is strictly below (1+t)/2 in the interior. Loss relative to perfect recovery does not imply loss relative to the minimax guarantee.

Next combine the filter with hidden Bell assignments that already saturate the 945 floor at zero defect. Test whether an arbitrarily weak filter drives the optimal fidelity below the floor after matching the delayed bias. The sharp unrestricted frontier remains open.
