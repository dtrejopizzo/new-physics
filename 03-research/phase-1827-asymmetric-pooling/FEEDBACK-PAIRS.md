# Feedback can join independent pairs in the reference predictor

## Record check

[Design](DESIGN.md), routes 255–256, [IT–IU](LOCAL-SCORE.md), [IS](SCORE-TRANSFER.md), [IN](SEA-PAIR.md), [causal ports](CAUSAL-DRAIN.md), [screen](bibliography/). Reopen IT at fourth order. The prefix likelihood approach was selected after finding the failure. Priority OPEN.

## AP1827IV · NO-GO · Disconnected terms need not vanish in the fixed reward

Use four slots, two four-rail sources A,B per slot, and the first disk direction at the center. At slot 1 use A for signal and one B rail for a spectator count. At 2 use only the same B rail. At 3 use only an A rail. At 4 use B for signal and that A rail for a spectator count. Slots without signal can ignore their source dots. Each plane is fixed in advance. No slot uses more than five rows.

Collect the four matched rows of the signal source. On those modes measure the logical X operator between determinant words 01 and 23, zero elsewhere. Its mean is τ² x for matched transmission τ=.8(1−10⁻⁷): the matrix element is a normally ordered exchange with four distinct rails, so every term involving independent gauge-invariant rail noise vanishes. For each spectator use IN's dot-free row Hu. Additionally impose orthogonality of Pu to the negative-frequency part of the incident bath row of the signal collector on the same line in the other slot. This removes signal-bath correlations with the spectators, since the compressed bath is quasifree. These are finitely many linear constraints per window. IN's density argument still applies with finite codimension, so one can choose nonzero projected overlaps on each spectator pair. The two pairs use distinct lines. The signal measurements and spectator counts therefore factor before feedback. This construction uses arbitrary aperture shapes as allowed in the independent class.

Let N_i be the attenuated spectator bit and p_i its mean. The recorded bit Y_i is ±1 with conditional mean b(N_i−p_i) plus half the signal result where present, b=1/4. At slot 4 multiply only the spectator term by σY₂Y₃ with σ=±1. These are valid binary effects by convex postprocessing. Retain only the binary outputs, equivalently implement the coarsened POVMs directly. The apparatus can use fixed centering constants for this specified sea. With a=τ²/2, k=b² Cov(N₁,N₂), l=σb² Cov(N₃,N₄), both covariances are strictly negative by the two-mode determinant. Scale cross-slot covariance by s as in IT. For separately perturbed x₁,x₄ the exact record law is

    [1+a x₁Y₁+s² k Y₁Y₂] [1+a x₄Y₄+s² l Y₂Y₄] /16.

Indeed Y₃²=1 in the feedback term after averaging. The product-reference score for a common perturbation is G=a(Y₁+Y₄). At the center the unnormalized fixed reward 2 E[score·G]−E[G²] equals 2a²(1−s⁴kl). Its fourth-order term comes from two disjoint pairs and changes sign with σ. In IT's notation the cross reward accounts for this term because both diagonal rewards are constant. The true mixed Fisher entry vanishes by conditioning on Y₂. The common Fisher information is exactly

    a²/(1−s⁴ k²) + a²/(1−s⁴ l²).

The squared posterior correction cancels the disconnected term. Thus a bound term by term on the fixed reward can charge a spurious feedback effect. The [rational test](checks/feedback_pairs.py) and [receipt](experiments/feedback_pairs.txt) exercise both signs in the binary formula, without claiming the sampled coefficients as hardware parameters.

## AP1827IW · PROVED · Connected prefix derivatives and a uniform leading bound

Use IT's label model and a finite tree of local even outcomes, with one separate directional parameter x_i at each slot. For fixed settings along a path let p_j denote its prefix probability and

    D_ij = ∂_{x_i} log(p_j/p_{j−1}),  i≤j.

Scores for different arrival times j are orthogonal martingale increments. The common directional information is Σ_j E(Σ_{i≤j} D_ij)². For i=j the coordinate trace is bounded by HH after conditioning on history as in IT. For i<j these increments measure information learned later about earlier labels.

Give each unordered pair of slots its own real factor on its cross covariance. For any positive reference path, every Taylor monomial of D_ij for i<j has a connected edge graph containing i and j. To prove this, restrict the variables to the edges in the proposed monomial. On a fixed record path all settings are constants, so the prefix probability factors over connected components by quasifree product structure, independent sources and even local effects. Its logarithm is additive. Components missing j cancel between the two prefixes, and the derivative kills components missing i. A monomial using edges in two components cannot arise from the remaining sum. Local sign invariance further requires even degree at every vertex. This is an algebraic statement at zero cross covariance: finite trees access finitely many field rows per path, where the reference compression has spectrum strictly inside (0,1), so the local expansion exists. It asserts neither convergence at physical coupling nor connectedness of expectations after averaging the path.

For common factor s, let d_ij be the coefficient of s² in D_ij for i<j. The only graph is a doubled ij edge. At reference law ν the coefficient is the signed density relative to ν of T_ij weighted by X_i−g_i on the prefix. Indeed differentiate the second-order prefix probability divided by the reference probability. The numerator inserts the IS label X_i, the denominator subtracts its local posterior g_i, and the shorter prefix lacks edge ij. Each of X_i and g_i is bounded by 5/2. IT's dual estimate tested against any unit L² prefix function gives

    ||d_ij||₂ ≤ 5√2 H_ij ≤ 10√2 / [(P−1)²(j−i)²].

Consequently the coefficient of s⁴ in the late information alone satisfies

    [s⁴] (1/n) Σ_j E_s (Σ_{i<j} D_ij)² ≤ 3200/(P−1)^4.

Indeed square the sum of norms at each j using Σ k⁻²≤2. The expectation at this order uses ν because the square starts at fourth order. Reference-null leaves can be dropped: the faithful finite bath and fixed logical support in the interior give zero probability there under every sufficiently small perturbation. The bound is uniform over finite trees and train lengths. It is not a bound at s=1.

OPEN. Control the physical late information by a summable bound on conditional score increments, including rare prefixes with small likelihood. The mixed term with the current score must also be bounded. The certified period 500 remains unchanged.
