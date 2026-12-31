# CLOSED · Relative entropy loss from quadratic decisions with a qubit tag

## Record check

[400-1](../phase-400-finite-rotation/FINAL-MEMO.md) reopens with a family of quadratic targets. [Source comparison](bibliography/). Priority OPEN. Use [LAD1](../phase-064-local-decisions/FINAL-MEMO.md) for domains and [RR1](../phase-071-recovery-risk/FINAL-MEMO.md) for the recovery theorem. The finite grid was added after the integral derivation. The observer must be offered the tag. These experiments are not postprocessings of one unknown state.

## TAG1 · PROVED · A positive experiment for the relative resolvent

Let N be a unital von Neumann subalgebra of M. Let r,s be faithful normal states with finite D(r||s), in nats. On either algebra A use their restrictions and set

    R_A(t) = sup_x [2 Re r(x) − s(xx*) − t r(x*x)],   x in A, t>0.

In standard form this equals ⟨ξ_r,(Δ_{s,r}+t)⁻¹ ξ_r⟩. Indeed xξ_r is a form core by the closure definition in LAD1. Its relative form is s(xx*) and its norm squared r(x*x). Completing the square in the shifted form norm gives the unrestricted optimizer (Δ+t)⁻¹ξ_r in the operator domain. Core approximation preserves the objective. No bounded inverse at zero is assumed.

For ε>0 give either sign with equal probability as the following matrix of normal functionals on the two-level extension (pair matrices by trace):

    1/(1+ε+t) [ s+εr       ±sqrt(εt) r ]
                [ ±sqrt(εt) r     t r     ].

This is a mixture of s tagged by the first basis vector and r tagged by the normalized vector (sqrt ε, ±sqrt t), with weights 1 and ε+t before normalization. In particular no coherent control of unknown density matrices is required. Let B_A be optimal mean squared error for estimating the sign by a real report. Then

    1−B_A = 4εt/(1+ε+t) R_A^ε(t),

where the superscript adds −εr(xx*) inside the supremum. To prove this, clip reports to [−1,1]. For a POVM with first moment H its second moment dominates H² by integrating (y−H) E(dy) (y−H), first for finite reports then by uniform approximation. Spectral measurement of H attains equality. Equivalently optimize over all bounded self-adjoint H since clipping never worsens loss. The signed linear term sees only off-diagonal blocks and diagonal blocks add nonnegative mean square cost. For H with upper-right block x and diagonal zero the gain numerator is

    4 sqrt(εt) Re r(x) − (s+εr)(xx*) − t r(x*x).

Rescale x by 2 sqrt(εt). This proves the identity including noncommuting hypotheses.

## TAG2 · PROVED · Exact entropy drop and recovery

For each t, R_A^ε increases to R_A as ε decreases to zero by testing every fixed bounded x. Consequently

    D_M(r||s)−D_N(r||s)
      = ∫₀^∞ lim_{ε↓0} (1+ε+t)/(4εt) [B_N−B_M] dt.

For the proof the spectral measure of Δ at ξ_r is a probability with first moment one by the form at x=1. Integrate (λ+t)⁻¹−(1+t)⁻¹ first in t to get −log λ. Its sign is fixed for each λ. The negative part has integral bounded by the first moment since log λ≤λ for λ≥1. Thus spectral integration gives Araki entropy. Each expected integrand is nonnegative by convexity and bounded above on N by the M integrand by inclusion. Finite full entropy permits subtraction. No interchange of the regularization limit and the integral is used.

The integral equals zero exactly when one normal channel recovers both states after restriction. Indeed RR1's reference-preserving channel has half-distance error on r bounded by sqrt(1−exp(−integral)). Conversely any such recovery simulates every full tagged measurement via its unital completely positive adjoint tensored with the identity, hence every gap is zero. For many r with the same s the RR1 channel is common. This works also for type III. A single small unscaled gap cannot bound the integral: at fixed t the gain is at most 4ε/(1+ε+t) by R_A≤1/t. The regularization price is essential.

## TAG3 · PROVED · No limiting tag for dominated models

If r≤K s as functionals, replace the top diagonal by s, off-diagonal by ±sqrt(t/K) r and normalization by 1+t. This is positive by splitting off s−r/K on the first port and using the unnormalized tag (1/sqrt K, ±sqrt t) on r. With these revised risks put

    G(t)= K(1+t)/(4t) [B_N−B_M] = R_M(t)−R_N(t).

Its integral is the same entropy drop. A finite family of faithful states can use its average for s with K the family size. Operationally the residual positive functional then uses the other preparations. In particular for any faithful pair take the midpoint as reference and K=2 for either direction toward that midpoint. This measures the respective midpoint divergences, not the original directed divergence. The common recovery map preserves the midpoint. For two states its errors on the two endpoints have equal norm by linearity.

Each R is decreasing and bounded by K since |r(x)|²≤r(xx*)≤K s(xx*). This also ensures entropy finiteness using the tail bound below. For B=mh, the right sum S=h Σ_{j=1}^m G(jh) obeys

    S−Kh ≤ entropy drop ≤ S+Kh+1/B.

Indeed each individual quadrature error lies in [0,Kh] by monotonicity. The omitted nonnegative tail is bounded by integrating 1/t−1/(1+t) from B onward. If the two risk values at each node have certified absolute errors, add h times the sum of their combined errors weighted by K(1+t)/(4t). This prices the number of settings and required risk precision, not the sample cost of certifying optimality. For the classical erased pair in the [check](checks/tag.py) diagonal completion gives R_M=Σ r_i²/(s_i+t r_i), R_N=1/(1+t). The [receipt](experiments/tag.txt) uses downward rounding per term with total correction at most 10⁻⁸.

## OPEN

The identity permits separate optimal readouts at different t. Determine the penalty for a shared readout chosen before t is revealed. Separate the penalty present already on the full algebra from the extra loss under restriction. Neither the tag nor the recovery theorem implies a physical single-electron detector.
