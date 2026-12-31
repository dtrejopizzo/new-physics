# CLOSED · Counter-matched information and paid background estimation

## Record check

[367-1](../phase-367-correlation-budget/FINAL-MEMO.md) bounds reward relative to a simulator. Here neither receiver receives ancillary modes. [Prior work](bibliography/) includes quadratic fermionic scores. The comparison and finite-shot stress test are DERIVED, priority OPEN. The latter was added after deriving the local law.

## PSC1 · PROVED · Passive rank formula

Use a differentiable gauge-invariant quasifree covariance C on the one-particle space S⊕E of an aperture, at an interior parameter point. Use the convention E dΓ(H)=Tr CH, with dΓ(H) the occupation-weighted sum in an eigenbasis of finite-rank Hermitian H. Assume every nonzero vector has strictly positive particle and hole occupation. No uniform spectral gap is needed. Allow at most k orthogonal modes per independent copy, with arbitrary passive basis and ideal counting. For a scalar tangent T the supremum of classical Fisher information is

    F_k(C,T) = sup_{0<rank H≤k} (Tr TH)² / Tr C H (1−C) H.

Indeed on any selected subspace compress C,T there. In a basis diagonalizing the compression with occupations p_i choose

    L_ij = 2 T_ij / [p_i(1−p_j)+p_j(1−p_i)].

The centered observable Z=dΓ(L)−Tr CL is the symmetric score. To verify, change the finite density ρ to normalized exp(t dΓ(L)/2) ρ exp(t dΓ(L)/2). It stays Gaussian because ρ is proportional to the direct sum of exterior powers of C(1−C)⁻¹ by the independent occupation law, and exterior powers preserve multiplication. Differentiation at zero gives the anticommutator with Z divided by two. Wick expansion gives covariance of dΓ(H),dΓ(L) in that order equal to Tr C H(1−C)L after centering (contract the middle annihilator and creator and subtract the disconnected product). Symmetrizing shows the derivative of C is exactly T by the displayed entries. All matrix elements are determined differentiably by Wick polynomials since occupation matrix units are CAR polynomials. Thus this is the required state derivative.

For each measurement effect M, the probability derivative is Re Tr ρ M Z. Hilbert–Schmidt Cauchy bounds its square by Tr ρ M times Tr ρ Z M Z. Summing after division bounds Fisher information by Tr ρ Z². Counting in the eigenbasis of L attains it since each count string fixes Z. The same number is the squared dual norm of H↦Tr TH in the displayed variance metric by the symmetrized identity, attained by L for nonzero T. Zero tangent gives zero. Taking all selected subspaces proves the formula, since each H is supported on its range.

## PSC2 · PROVED · A two-sided correlation ceiling without an ancillary standard

Write C=[A B; B* D]. Suppose T is supported on S. For all s∈S,e∈E require

    |〈s,B e〉|² ≤ r² 〈s,A s〉〈e,D e〉,
    |〈s,B e〉|² ≤ q² 〈s,(1−A)s〉〈e,(1−D)e〉,

with r,q<1. These are normalized particle and hole correlations. Then

    F_k(A,T_S) ≤ F_k(C,T) ≤ F_k(A,T_S) / [(1−r²)(1−q²)].

Completing the scalar square gives C≥(1−r²)(A⊕0) and 1−C≥(1−q²)((1−A)⊕0). The variance trace is monotone separately in its two positive factors because H X H≥0 for X≥0. Substitution gives the indicated fraction of the signal variance for H_SS. The numerator is unchanged and compression cannot raise rank. The other inequality uses signal modes directly. At B=0 even an arbitrary independent Gaussian background cannot improve the optimized directional information. If either normalized coefficient reaches one the upper estimate is vacuous. A count restriction on admissible waveforms beyond orthonormality can invalidate the compression step as a receiver construction.

For one estimand and finitely many nuisance directions also supported on S, the same factor bounds optimal efficient information with randomized recorded settings. Assume bounded information matrices. Write v=(1,z) and use sup_design inf_z vᵀ F_design v, including singular designs. This equals inf_z F_k(C,T_v), with T_v the linear combination of tangents. Here is a direct justification. Fix any number below the latter infimum. The open sets where individual quadratics exceed that number cover nuisance space. Remove common null nuisance directions (positive semidefiniteness kills cross terms there). A finite mixture is coercive on the remainder since finitely many nuisance kernels already intersect in zero by dimension descent. Include that mixture and cover the remaining compact ball by finitely many settings. Their maximum has a minimum strictly above the number. At a minimizer the active gradients contain zero in their convex hull, else a separating direction decreases the finite maximum. Those convex weights give a mixture minimized there. This proves the reverse inequality to weak duality. Apply the directional comparison before taking infima. Conditional score increments of fresh-copy adaptive designs are orthogonal by zero conditional mean, so at the local point their average Fisher matrix is a mixture as well. This argument does not promise knowledge of the local point.

## PSC3 · PROVED · A continuous finite-budget separation

On L²(0,T₀) choose the normalized Dirichlet sine modes of orders 1,2,3. Let S span 1 and 3, and use 2 as the environmental port. Other modes are independent vacuum. On 1,2 set the detected covariance to

    [1/2+θ    b ]
    [ b      1/2],     |θ|≤1/25,    9/20≤b≤451/1000.

Mode 3 has independent occupation 1/2. This is a prepared finite-mode family embedded on a continuum aperture. It can include uniform transmission η=19/20 into these three modes with independent half-filled replacement ports: divide the input deviations from half filling by η. Positivity of particles and holes follows from η²/4−η/(2·25)−(.451)²>0 by the two determinants. The replacement is a specified noise model, not a claim about the temperature of a particular chip.

Count 1,2 with X,Y equal to their occupations minus 1/2. Then E X=θ, E Y=0, Var Y=1/4 and E XY=−b² by Wick. At θ=0 the four probabilities in order 00,01,10,11 are (u,v,v,u), u=1/4−b², v=1/4+b². Their θ derivatives are (−1,−1,1,1)/2, orthogonal in Fisher metric to the symmetric b derivatives. The information is 4/(1−16b⁴), against 4 for all of S. This count is optimal there: in the bonding and antibonding basis the occupations are 1/2±b and the tangent entries all 1/2. PSC1 gives equal diagonal entries and equal real off-diagonals for L, hence L is diagonal in the original ports. Vacuum spectators outside the support cannot improve the full quantum bound since taking their vacuum expectation reduces any effect to an effect on the support.

Now use 1000 pilot copies to estimate c=4b² by the average of −4XY, then 99000 fresh copies to average X+ĉY. No parameter-dependent settings are required. The pilot is unbiased with variance (1−c²)/1000 since its summands are signs. Independent conditioning gives exact mean squared error

    [(1−c²)(1+1/1000)/4 − θ²]/99000 < 0.88 × 10⁻⁶.

For any signal-only procedure on all 100000 copies, even collective, the state is diagonal and all observations are postprocessings of the occupation strings. The only informative draws are Bernoulli(1/2+θ). Use prior density cos²(πθ/(2a))/a for |θ|≤a=1/25. Its score has mean square π²/a² by direct integration. The joint prior and data score has second moment at most π²/a²+100000/(1/4−a²) by conditional centering. Its product with estimation error has expectation one by integration by parts since the density vanishes at the endpoints (clip estimates to the interval first). Cauchy gives Bayes and hence worst-case risk at least the reciprocal, greater than 2.4 × 10⁻⁶ using π²<10. Thus even the worst-case assisted risk is less than 37% of the optimal signal-only worst-case risk. These inequalities use the post-transmission parameter and include all pilot costs.

## Limits

PSC3 permits an unknown correlation because Y has known mean. It is a mean-occupation estimation experiment, not phase reconstruction or an advantage over all time and energy marginals. It does not establish fabrication of the source or bandwidth-limited capture. The fractional improvement must be retested when the reference mean is unknown and calibration has a physical cost. PSC2 does not cover a nuisance that changes D. All four gates remain subject to audit.
