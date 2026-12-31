# An all-record weak-radius envelope
## Record check
[Design](DESIGN.md), [screen](bibliography/), [lifted record](../phase-2142-lifted-record/LAW.md), [central score](../phase-2136-shared-saturation/LAW.md). The fixed-corner projection and complex-radius bound were chosen during analysis. Priority open.

## WE2143A · CONDITIONAL · Comparison
Keep LR2142A, balanced fixed loaders, stationary bath rectangle, either specified capture, h=√n s, |h|≤H≤1/2. Let V_n(H) minimize worst squared error in h over all joint POVMs and rules. Let a be the central information per direction per site at the minimum-product corner. With C independent of n,H,

    H²/(1+a H²/3) − C H⁸ ≤ liminf V_n(H)
       ≤ limsup V_n(H) ≤ H²/(1+a H²/3).

The upper limit holds already using the nine-output record, with radius-dependent classical processing. Thus the unrestricted and restricted limits superior and inferior have common expansion H²−a H⁴/3+a² H⁶/9+O(H⁸). The order of limits matters.

## WE2143B · PROVED · Fixed test directions
Take the three central scores at the minimum corner, rotated as in SS2136A. Under any bath the cycle-averaged response matrix is r I and the averaged uncentered real second moment at zero is v I by rotation balance. Both scalars are bilinear including affine terms in γ,β by the block formula. At the minimum corner r=v=a. Section G and bilinear interpolation give

    a≤r≤1/4,   v≤r.

For product z define the three-by-nine matrix R(z) by pairing each fixed score with each lifted tangent of LR2142B and averaging loaders. For F as in LR2142E, R(z)F(γ,z)=r I. Also R(z)V(z)R(z)ᵀ≤v I: in the direct sum over loaders with averaged real central state inner product, orthogonally project the fixed scores onto the span of the nine symmetric scores. Their Gram is W, their cross Gram is R and projection cannot increase the second moment. No individual centering is needed.

## WE2143C · PROVED · Attaining the upper comparison
Use LR2142C with upper radius H/√n. Given fitted product p and lifted output x=√n Y report λ R(p)x where λ=H²/(3+a H²). Its limiting risk is bounded by

    H²(1−λr)² + 3λ²v.

This follows along convergent parameter subsequences from LR2142D, continuity, bounded coefficients and uniform integrability, hence uniformly by compactness. Subtract the value at r=v=a. The difference is at most λ(r−a)[−H²(2−λ(r+a))+3λ]≤0. At the corner the projection is exact since the three scores are in the lifted span. A boundary signal there gives equality with H²/(1+a H²/3) for this rule.

The earlier LR2142E rule itself is suboptimal on sufficiently small balls. Its central limiting risk is strictly positive: its continuous output near x=F(γ,z)u for any unit u and interior γ is near u, and the central Gaussian has full support. The zero rule already costs at most H². This separates a processing issue from a measurement limitation.

## WE2143D · PROVED · Quantum quadratic bound
Fix the minimum corner and a uniform prior on the six points ±H e_j, used solely for a lower bound on the continuous ball. Write ρ for the central product, ρ_h for its displaced version, B=E ρ_h and M_j=E h_j ρ_h. Let S_B(X)=(BX+XB)/2. A measurement with first moment operators X_j has second moments dominating X_j² by dilation (one may clip to the ball first). Thus its Bayes risk is at least the unconstrained minimum over Hermitian X_j of

    H² + Σ_j (tr B X_j² − 2 tr M_j X_j).

For any trial X_j the improvement from minimizing is exactly Σ tr D_j S_B⁻¹(D_j), D_j=M_j−S_B(X_j), by completing squares. We will use X_j=λ A_j where A_j is the sum of the rotated central scores divided by √n. No simultaneous measurability of these trial operators is assumed.

The prior satisfies B≥ρ/2. Indeed whiten each antipodal pair by ρ. Its two matrices are tensor products of I±H E_i/√n with Hermitian contractions E_i by positivity at opposite unit signals. In their common eigenbasis arithmetic-geometric mean gives at least (1−H²/n)^(n/2)≥√(1−H²). Consequently the improvement is at most 2 Σ ‖D_j‖_*², where ‖X‖_*²=tr X* X ρ⁻¹. Use inverse ordering of Jordan maps then 2/(p+q)≤(1/p+1/q)/2 in the eigenbasis for Hermitian residuals.

## WE2143E · PROVED · Uniform analytic remainder
For a coordinate axis let P(w) be the affine product evaluated at complex h=w e_k. On |w|≤1 each local factor U_i=σ+w T_i/√n has squared local * norm 1+|w|² tr T_i² σ⁻¹/n≤1+1/n by whitening and tracelessness. Hence ‖P(w)‖_*²≤exp(1). Both A_j P(w) and P(w) A_j have bounded * norm uniformly. Indeed expand their squared norm as n⁻¹ times a double sum over the insertion sites. Equal-site terms are bounded by a constant each by fixed local faithfulness, bounded scores and the product bound. Distinct sites carry two local inner products of U_i with a score times U_i on the relevant side. These vanish at w=0 by centering and are O(1/√n) on the disk by expansion. Thus the n(n−1) terms also cost O(1) after normalization.

Fourier coefficient extraction on the unit circle now bounds each Taylor coefficient in this norm by a common constant. The odd difference defining M_j has first term H² S_ρ(A_j)/3 since the axis derivative of the product is S_ρ(A_j). Its tail costs O(H⁴) by geometric summation. The even average defining S_B(A_j) differs from S_ρ(A_j) by O(H²) by the two insertion bounds. Since λ=H²/3+O(H⁴), each residual has norm O(H⁴). Thus the possible improvement over the trial is O(H⁸), with no dependence on a smallest product eigenvalue.

## WE2143F · PROVED · Trial value
The expectation of the vector A is exactly a h by affinity and balance. The sum of its second moments averaged over the prior is 3a+a² H²+O(H²/n). Indeed each raw local second moment is affine and its perturbation averages to zero. Independence adds the squared total means minus the sum of squared local mean contributions, each O(H²/n²). Hence the trial risk is

    H²−2λaH²+λ²(3a+a²H²)+O(λ²H²/n)
      = H²/(1+aH²/3)+O(λ²H²/n).

Together D–F prove the lower comparison, including biased and fully collective strategies. It concerns the retained outputs for this design only.

## WE2143G · NUMERICAL · Corner certificates
[Code](checks/control.py), [output](experiments/control.txt). The central scores and root truncations satisfy SS2136G's bounds. Each other corner uses the same downward mesh, with tangent error below 10⁻¹⁰⁷ and exact central density. Score errors below 10⁻⁹⁹ and entry magnitudes below two give errors below 10⁻⁶⁵ in both traces by telescoping. The imaginary score uses its real multiplier and transpose for the positive square. Away from the base vertex the three vertex tests give r−a and r−v above .01. At the base equality follows analytically. The certified a intervals are [.157565084,.157565085] and [.181738248,.181738249] for .90 and unit capture respectively.

## WE2143H · OPEN · Next decision
Determine the eighth-order term. A classical nonlinear posterior correction and the quantum residual in D may differ. A distributional Gaussian limit alone does not control every sequence of decision rules. Independent priority and useful finite-shot constants remain open.
