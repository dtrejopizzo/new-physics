# CLOSED · Many-electron aperture tomography with an unknown sector mixture

## Record check

[601 MMR1](../phase-601-moment-minimax/) already gives the one-electron order. [916 PCGX1](../phase-916-passive-count-criterion/) supplies passive polarization. [918](../phase-918-aperture-state-resolution/) leaves a source floor under arrival constraints. Here the loss acts on the full many-body density, including sectors of unknown weights. [Search](bibliography/). Priority pending.

## MEAR1 · PROVED · Resource threshold

Fix integer m≥1, a,M>0. Use the scaled envelope space L²[−1,1] of 601 (a positive carrier can be restored), with Fourier restriction R to [−a,a], kernel exp(−itω)/√(2π). Allow every gauge invariant Fock density supported on particle numbers 0 through m with expectation of dΓ(D) at most M². D is the Dirichlet Laplacian with operator domain H²∩H¹₀ and form domain H¹₀. By coordinatewise Plancherel the cost is the expected sum of squared arrival coordinates about the known origin. Vacuum loss outside the aperture, independent copies, all misses charged. No Wick assumption. Each fresh trial permits arbitrary passive mixing inside the window and at most k output occupations. Settings can change. No coherent storage across trials in this counter class.

For expected half trace distance on the source, minimax risk as N grows is

* Θ(1) for k<m, even for adaptive settings,
* Θ(log log N / log N) for k≥m.

Constants may depend on m,a,M. The second lower bound holds even with collective quantum access to all aperture copies. This does not bound the cost of physically synthesizing arbitrary output modes.

## MEAR2 · PROVED · Stable enough synthesis

Write s_j(ω)=sin(jπ(ω+1)/2), normalized. For d large and every j≤d construct an aperture test g_j with

    ||R* g_j − s_j||₂ ≤ exp(−c d),     ||g_j||₂ ≤ exp(C_a d log d).

Indeed take the Taylor polynomial of s_j at zero through L=ceil(20d), with coefficients b_l. The real remainder is ≤(πd/2)^(L+1)/(L+1)! and |b_l|≤(πd/2)^l/l!. Put J=3L. Require moments ∫t^l g_j(t)dt=√(2π) l! b_l i^(−l) through J, with b_l=0 above L. Define a linear functional on polynomials by these values on monomials. Sum its values on real orthonormal Legendre polynomials times those same polynomials to obtain g_j (complex bilinear integration). On [−a,a] the coefficient sums of these basis elements through J are ≤exp(C_a(J+1)): on [−1,1] use Rodrigues' derivative of (x²−1)^r divided by 2^r r!, whose coefficient sum is ≤(2r)^r/r! for r≥1. Integration by parts r times gives orthogonality and squared norm 2/(2r+1) using ∫(1−x²)^r dx on [−1,1] equal to 2^(2r+1)(r!)²/(2r+1)! by elementary recursion. Rescale by a. Thus ||g_j||≤exp(C'_a(J+1)) (2d)^L. The omitted exponential terms cost at most √(a/π)||g_j|| a^(J+1)/(J+1)! pointwise. This is exp(−2L log d+O_a(d)), proving the estimates.

## MEAR3 · PROVED · From coincidences to the full density

Keep the first d sine modes at the source. The probability of an occupied discarded mode is ≤M²/(π(d+1)/2)², so replacing the tail by vacuum after reduction costs O(1/d) by [917](../phase-917-energy-counter-resolution/). Work directly with the reduction, avoiding any assumption that the unknown input was truncated before loss.

For each r≤m and pair of ordered r-subsets I,J of these d modes estimate the normally ordered correlation with creators indexed by I and annihilators in reverse J order. Replacing each s by R*g costs O_m(exp(−cd)) by telescoping and the CAR field norm bound. The substituted value equals the aperture correlation on the g vectors: expand fields into incident and empty complementary components, whose normally ordered terms vanish. This identity includes sectors where some particles were missed.

For clarity the correlation is a sesquilinear form on wedges (conjugate convention immaterial if consistently transposed). Take its diagonal on wedges of vectors g_(I_l)+z_l g_(J_l), with each z_l among the three cube roots of unity. Fourier selection of exponent +1 in every variable extracts the mixed entry with J on the linear side, since exponents are −1,0,1. For each diagonal, multiply the all-click indicator in an orthonormal basis of that span by the determinant of the vector Gram matrix. Use zero for dependent vectors. This implements the wedge diagonal by multilinearity and costs at most m compatible counters. The determinant is bounded by the product of squared norms, ≤exp(C_(a,m) d log d). These are different settings on independent copies, not a joint readout of all correlations.

There are O_m(d^(2m)) settings. Equal allocation and the Bernoulli variance bound give per-entry expected absolute error at most

    O_m(exp(−cd)) + exp(C_(a,m) d log d)/√N

for large N compared to the setting count, absorbing polynomial factors. To see explicitly why this suffices, the matrix unit |I⟩⟨J| in the retained Fock space is ordered creation on I times the vacuum projector times reverse annihilation on J. Expand the projector as ∏(1−n_l). Terms with more than m−r inserted occupations vanish on the supported sectors. All other terms are normal ordered up to signs or zero. Hence only O_m(d^m) entries are needed per unit, also for vacuum (the order-zero correlation is one). Gauge invariance removes unequal sectors. Summing expected entry errors bounds expected trace norm error since matrix units have unit trace norm. Fit a nearest allowed finite density in trace norm at cost at most twice the error, or use a finite 1/d-net with fixed tie rule. Here allowed means gauge invariant with cap m. Extend by vacuum. Choosing d=floor(c₀ log N/log log N) for sufficiently small fixed c₀>0 makes the polynomial times both error terms o(1/d). This proves the upper rate.

## MEAR4 · PROVED · Two independent obstructions

For k<m take normalized Slaters U,V on the first and second disjoint groups of m sine modes. Mix either (U±V)/√2 with vacuum using a common positive signal weight w small enough for both costs (w times the sum of the first 2m Dirichlet eigenvalues ≤M² suffices). Their distance is w. Every occupation pattern of k counters expands into normal moments through order k. Even after restriction each has zero cross element between U and V because fewer than m annihilations leave an occupied U orbital orthogonal to all V orbitals. Thus every conditional fresh-copy law agrees, hence every adaptive transcript agrees. Risk is at least w/2. This control works without a finite aperture as well.

For the rate converse embed the MMR1 pure alternatives of [601](../phase-601-moment-minimax/FINAL-MEMO.md) with any fixed moment parameter M₀>π/2 at weight min(1,M²/M₀²), mixing the remainder with vacuum. Both source distances and single-copy aperture distances scale by this constant, so the same tensor telescoping and two-point bound apply. The converse uses a pair only to bound risk on the unrestricted model. For m>1 it does not establish a sector-specific rate on exactly m particles.

Next remove the hard cap. The constants in the inversion depend on m, and rare high sectors enter lower-order correlations. A simple hard truncation before inversion is unjustified. No interacting transport dynamics or calibration cost is inferred.
