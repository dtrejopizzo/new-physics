# What the coincidence inverse cannot learn at the center
## Record check
[Design](DESIGN.md), [screen](bibliography/), [four cells](../phase-2174-coincidence-inverse/LAW.md), [skew cancellation](../phase-2172-exchange-symmetry/LAW.md), [local scores](../phase-2165-additive-flags/LAW.md). Internal derivation. No priority claim.

## PC2175A · CONDITIONAL · Local comparison
Use CI2174A, including arbitrary fixed physical tensors with singlet fraction ≥.7375, unknown independent detector efficiencies in [.95,1], occupancy in [.47,.53], |δ|≤.2, common known survival q=.9702 and a trusted physical assignment switch. Independent pairs have common marginal vector s. The target is the local constant N times mean squared error at s=0 and along s=h/√N for bounded h, N twice the number of pairs. The converse requires local unbiasedness at zero (or asymptotically vanishing derivative error) under both signs. It is not a pointwise bound on biased procedures or a finite whole-ball comparison.

## PC2175B · PROVED · Four-cell linear model
Index physical detector flags by j=(i₁,i₂) and write P_j for their probabilities. Given j the vacancy probabilities are r_i=(1−i_i)g_i with g_i from CI2174B. Put x_j=(r₁+r₂)/2 and t_j=r₁+r₂−2r₁r₂. On double survival the conditional raw cube mean has transverse complex multiplier

    a_j=x_j−(1−x_j) exp(iδ)

and unit axial multiplier by ES2167E. Its coordinate second moments are V_j=4(1−S_j)/3 where S_j is the conditional singlet probability, since every parallel component squares to 4/3. By CI2174B, V_j=1−h₀+4D t_j/3 with h₀=−tr(T)/3 and D=k(1+cos δ)/2. Thus .30≤V_j≤.35+(14/15)t_j. The marginal means are linear for any allowed tensor. At zero the vertex laws are even under antipodes, so any differentiable nuisance score changing only the probabilities of cells and their even parts is orthogonal to the odd source scores. This alone cannot remove a discrete ambiguity.

## PC2175C · PROVED · Exact cost of missing the sign
Take isotropic T=−κI. After averaging assignments the planar block under mixed occupation is scalar and the axial component is unchanged. Every cube vertex has equal squared components. Therefore at zero each conditional vertex probability is 3V_j/32 and the first-order change is 3/32 times W dotted with the transformed source. The center law is identical for ±δ. Even keeping assignment labels does not reveal the sign since the skew part of the rotated tensor vanishes in a parallel quadratic form.

Define A,B,C as the sums of P_j/V_j times 1,x_j,x_j² respectively. Set L=A−2B+C and F=C−(B−C)²/L=(AC−B²)/L. For δ nonzero, subtracting the two signs' transverse score matrices isolates the occupied term (1−x_j)W_perp/V_j up to an invertible rotation and scalar. Any estimator with identity derivative under both signs must have zero covariance with this summed term and identity covariance with the summed vacancy term x_j W_perp/V_j. Here W is zero on loss or singlet. Projecting the latter term away from the former subtracts (B−C)/L times the occupied term. The residual information per pair is q²F in each transverse coordinate. The independent axial score in this inner product is W_z/V_j with information q²A. Positivity follows from distinct x_j on cells of positive probability. Cauchy–Schwarz on each summed residual score yields

    N E|error|² ≥ 2(2/F + 1/A)/q².

This is finite for exact derivative constraints and a liminf for derivative errors tending to zero at both fixed signs. The residual scores divided by their informations and averaged attain equality with the cell moments supplied. They require no sign. At δ=0 alone the subtraction is invalid. The displayed limit as δ approaches zero is not a single-sign lower bound.

## PC2175D · PROVED · An exchange sample recovers the missing sign
On separate exchange pairs record click sums by physical detector and restore site order for the signed H multiplier only. Conditional on physical flags 01 and double survival, the vacancy probability at the missed detector is g₁. If vacant, the signed reading averages k sin δ by averaging the fair switch. If occupied, both sites rotate identically and opposite sign assignments cancel the skew. Consequently

    E[(C_site2−C_site1) H | 01, survival] / [2(S11−S01)] = tan(δ/2).

Here the denominator comes from separate tetrahedral pairs. It exceeds one by the bounds in CI2174. This recovers the phase even with unknown tensor shape and unequal detector efficiencies. Without the exchange reading, at the isotropic center the two signs remain exactly aliased whatever the coincidence sample size.

## PC2175E · PROVED · Learning without leading local cost
Set aside b_N pairs of each kind, with b_N tending to infinity and b_N/N tending to zero (for example floor √N). Estimate P_j from physical flags, S_j from surviving tetrahedral cells and the numerator in D from surviving exchange pairs. All are bounded empirical averages or ratios with population denominators uniformly separated from zero. CI2174C gives both g_i and efficiencies. Use twice the arctangent in D. For stability one may fit the vector of empirical joint event frequencies by nearest Euclidean point on the compact set of allowed population moments, breaking ties by successive coordinate minima. These moments need only flags, charge, singlet and signed exchange, independent of s. The fitted moments are at most twice the empirical error from truth. Bounded variances and the positive denominator bounds give uniform mean-square consistency by continuity on this compact set. No external calibration is used for the two spectator efficiencies.

On the remaining pairs use complex transverse reports conjugate(a_j) W_perp/(q² V_j J) and axial W_z/(q² V_j A), where J=Σ P_j |a_j|²/V_j. Insert fitted parameters and average. For the coincidence-only version use the residual from C divided by q²F and the same axial estimator, fitted from tetrahedral pilots only. A,J,F are uniformly positive by the two extreme cells and compactness. With true coefficients the means equal s. With fitted coefficients the conditional mean error is a matrix tending to zero in mean square times s. Thus on bounded local alternatives the scaled squared bias tends to zero. Independence and bounded coefficients give convergence of the scaled variance to its true-coefficient value by the second moments in B. The same conditional mean argument gives derivative convergence at zero since the pilot laws are independent of s. Projection onto the ball does not affect the local limit by bounded fourth moments of centered sample averages as in AF2165E.

The exchange-assisted scaled limit is

    2(2/J + 1/A)/q².

For isotropic sources it equals the known-phase information bound for this tetrahedral record by direct score covariance. For arbitrary anisotropy this is an attainable trace, not an optimality claim. The sign-free estimator attains C asymptotically on the isotropic pair of alternatives. At fixed nonzero s the scaled pilot bias argument fails: a vanishing pilot fraction need not preserve the whole-ball rate constant.

## PC2175F · PROVED · Bounded exchange control
For a fixed number of exchange pairs with overlapping laws under the two signs, the oracle limit cannot be attained simultaneously at both signs on the isotropic submodel with sin δ nonzero. Indeed equality of the limiting trace forces the scaled estimator to approach the normalized summed oracle influences in mean square under each sign, by orthogonal projection on the source scores. The exchange law carries no source derivative. The two center experiments differ only on the fixed exchange block. Restricting to the common subprobability measure given by the minimum of the two block laws times the common tetrahedral law would force the two scaled influence sums to coincide in mean square there. Their transverse coefficients differ by a nonzero multiple of (1−x_j) sin δ, giving a strictly positive constant limiting second moment times the overlap, a contradiction. This applies to a predetermined split with common identical tetrahedral measurement, not arbitrary adaptive hardware.

## PC2175G · NUMERICAL · Uniform local control
[Code](checks/control.py), [output](experiments/control.txt). At p=.53, e₁=e₂=.95, κ=.65 and cos δ=.99 (inside the allowed range), the sign-robust center floor exceeds 8.568279 while the oracle limit is below 4.844292. The row at cosine one is the two-sign limiting formula only.

For all allowed tensors and p in [L,U], the 11 cell contributes at least (.95L)²/.35 to both A,J. On 00 let b_i=1−pη_i and g=(1−U)/(1−.95U). Then t00≤2g(1−g), and √(b₁b₂)(g₁+g₂−1)≥2(1−p)−√(b₁b₂)≥1−1.05U by arithmetic-geometric mean. Since |a00|≥g₁+g₂−1 this gives the transverse control in the replay. Axially the 00 probability is at least (1−U)² and mixed cells together contribute at least 2(.95L)(1−U)/(.35+14/15). Sixty rational intervals give a uniform attainable local limit below 5.000426. This cannot be compared directly with the finite whole-ball floor 5.78 of CG2171.

## PC2175H · OPEN · Boundary
Next determine the paid exchange fraction needed away from the center, including pilot covariance with estimated vacancy. Local efficiency does not certify the 40000-electron reconstruction gap. Independent priority, hardware and the remaining global gates stay open.
