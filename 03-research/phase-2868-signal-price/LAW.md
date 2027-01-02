# Contrast charges information even when no common particle can be removed
## Record check
[Design](DESIGN.md), [GS source](bibliography/), [spectral budget](../phase-2867-spectral-budget/LAW.md), [contrast](../phase-2824-ray-counts/LAW.md), [common-state example](../phase-2373-unshifted-counts/LAW.md). Reopen 2867-7 by separating literal common states from a local information comparison. Trial budgets selected after algebraic estimation. No priority asserted.

## SP2868A · CONDITIONAL · Scope
Keep SB2867A, the same nuisance path and the SG2777 pair at any fixed allowed temperature. Each accepted command is a classical mixture of the two gauge-invariant quasifree endpoint states ρ₊,ρ₋, weights (1±y)/2. The herald probability is label independent. We never apply a Gaussian formula to the mixture. The unobserved environment and failure outputs remain inaccessible.

## SP2868B · NO-GO · Common-mass limitation
Set w=1−max tr S with 0≤S≤ρ₊,ρ₋. This is precisely the minimum probability of requesting the latent sign in a simulation that otherwise emits a fixed common state, by subtracting the common branch and normalizing both residuals. Pinching by number preserves feasibility and trace. Hence the two scalar sectors contribute their smaller weights and the one-particle sector contributes the same optimization on two positive two-by-two matrices. At least the smaller of their two least eigenvalues times identity is shared. For faithful one-particle blocks this strictly improves a vacuum-only simulation.

But for endpoints (1−p)|vac><vac| + p|u±><u±| with distinct nonorthogonal unit rays in the one-particle sector, w=p because their ranges there have zero intersection. These are gauge-invariant quasifree states with rank-one covariances. Their half trace distance is p√(1−|⟨u₊,u₋⟩|²) by diagonalizing the traceless two-by-two difference. This tends to zero at fixed w. This example tests the method, not the actual source. Generally D=||ρ₊−ρ₋||₁/2≤w by the residual triangle inequality.

## SP2868C · PROVED · Local information price
For any POVM let a,b be endpoint probabilities (or densities under their sum). Its Fisher information in y is

    Σ (a−b)² / [2((1+y)a+(1−y)b)] ≤ TV(a,b)/(1−y²) ≤ D/(1−y²).

Indeed on a>b divide by at least (1+y)(a−b), and reverse on b>a. The positive and negative sums of differences both equal TV. The final inequality follows by testing the positive part of the operator difference. For |y|<1 the support is fixed. In the eigenbasis of the mixture with eigenvalues λ_i take L_ij=2ρ'_ij/(λ_i+λ_j) on positive denominators and zero otherwise. Then ρ'=(ρL+Lρ)/2. Measuring L locally gives Fisher information tr ρL², so the same bound holds for the symmetric logarithmic derivative information. This uses no flag with probability D.

For clarity on adaptivity, this information equals the supremum over Hermitian H of 2 tr ρ'H − tr ρH² by completing the square. Parameter-independent channels cannot increase it since their unital adjoints satisfy Φ*(H²)≥Φ*(H)² by isometric dilation. On products the two logarithmic derivatives add with zero cross term. On a classical history register the information is classical score variance plus mean conditional information, by the block derivative (or integration against the history law). Thus retaining all histories and appending a fresh preparation conditional on each history increases information by at most the mean conditional bound. Instruments and final measurements contract it. Independent heralding can only reduce the bound. This justifies collective adaptive use without simulating the devices by classical flags.

## SP2868D · PROVED · Fermionic transfer
For accepted endpoint covariances C₊, C₋ we use D≤||C₊−C₋||₁. This is the number-conserving specialization of the [known mixed-state bound](bibliography/) (Majorana differences have duplicated singular values scaled by two in a diagonal difference basis). Here is a direct verification. Along the straight covariance segment, the density entries are polynomials by Wick's rule. Diagonalize the tangent at each point. In a basis with one chosen mode first, differentiating in its diagonal occupation gives (|1><1|−|0><0|) tensored with the reduced state on the remaining modes. Indeed normal-ordered words without both first-mode factors have zero derivative, while paired factors give the complementary minor by determinant expansion. These words span the matrix algebra. The derivative has trace norm two. Sum with the absolute tangent eigenvalues and integrate. The argument uses polynomial derivatives even at boundary covariances.

Write K=K_c+K_e on central and exterior inputs, r=||K_c||HS and ||K_e||HS≤g=.000365 after loss. The full incident covariance difference Δ has norm ≤1 as a difference of positive contractions. Its central compression has norm ≤χ=2(.056+2s) with s=(12θ²+576θ³)·.01 by RC2824C, including the conversion from half contrast. The sea cancels in the difference. By trace ideal multiplication,

    D ≤ ||KΔK*||₁ ≤ χ r² + 2gr + g².

Thus even a completely unrestricted number-conserving measurement cannot turn all common background counts into sign information. The comparison also permits general POVMs on these outputs.

## SP2868E · PROVED · Spectral risk
Use r≤r(J)=√.8 b√J/c+10⁻⁸ by SB2867D before charging the exterior term. The function d(J)=min(1,χ r(J)²+2gr(J)+g²) is increasing and concave by expansion. For J_D(E) of SB2867C or its energy-only upper bound, Jensen over all histories and attempts and C give

    worst risk ≥ 1/[π²/.35² + n I d(J_D(E))],

with I the maximum revealed-label path information of SB2867E. The same cosine prior proof applies because all parameter dependence is through interior mixture weights. In particular, noncommuting states can be compared without assuming simultaneous attainability of their pointwise optimal measurements.

## SP2868F · NUMERICAL · Cost exclusion
The [check](checks/control.py) evaluates the energy-only bound J≤1.000001² E using the worst thermal pad and outward square roots. At average pre-gate price E≤.57 the [output](experiments/control.txt) bounds mean contrast by .016990566 and worst squared risk from below by .002068401 for 100000 attempts. This exceeds the .002021337 target. At .065 the lower bound exceeds .007808. No sufficiency follows above .57. No physical energy in joules or measured saving is implied.

## SP2868G · OPEN · Residual slack
The first inequality in C is strict on unequal overlapping probabilities. Determine a quadratic local price using the one-particle block and the background noise floor, and test it under vanishing eigenvalues. Keep the spectral and adaptive budgets. The trace comparison alone does not resolve the macroscopic gain or universal ceiling gate.
