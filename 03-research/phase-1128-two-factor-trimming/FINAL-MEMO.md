# CLOSED · Two independent one-particle filters

## Record check

Reopen [1127-2](../phase-1127-exact-sector-filter/FINAL-MEMO.md) for adversarial alignment. Combine its exact conditional densities with the noninjective exterior map of [1119B](../phase-1119-full-register-wedge/FINAL-MEMO.md). [Checks](checks/) test exterior columns. [Priority](bibliography/) pending.

## TFT1128A · PROVED · Exact factorization on a restricted domain

Use 1127A with every [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) orientation and the same truncated dephased mean W and signed moments D_i. Write J(x tensor y)=x wedge y on the full port tensor square, ||J||≤√2. For x orthogonal to (I+F)(H+B) and y orthogonal to (I+F)H, the exact conditional column before the vacuum factor is

    Fx wedge (F + p b'b'*/t_b)y.

Indeed both updates kill x and the head update kills y. The vacuum weights depend only on b and head presence. Averaging gives

    W J = J(F tensor L),    D_i J = 0

on this product domain, where L=Σ_b w_b(F+p b'b'*/t_b) with w_b the total retained probability of b times its conditional mean vacuum factor. The uniform register and uniform positive vacuum bounds give w_b between absolute positive multiples of 1/D. The same coefficients occur for every label. Consequently ||L||=O(1) and L≥c (I+F)P_B(I+F)/D for an absolute c>0.

## TFT1128B · PROVED · Deterministic retention

Assume the number m of occupied dyadic scales of F satisfies m l=o(D), l=log(2+D). No scale count on W or exchange norm budget is needed. Set n=m+ceil(10l), e=√(n/(Dl)). On the first factor subdivide each occupied dyadic interval into ceil(1/e) equal pieces. In each piece intersect its spectral space with the first orthogonality constraint in A. The sum projection P loses at most (D+3)m ceil(1/e) dimensions.

On the second factor discard the spectrum of L below D⁻² with projection E onto discarded levels. From the lower bound in A,

    ||E(I+F)P_B||² ≤ 1/(cD),    ||E P_B|| ≤ 1/√(cD)+||F||=o(1).

The remaining spectrum occupies O(l) dyadic intervals. Subdivide as above, splitting at the cutoff, and intersect each piece with the second constraint. The sum projection R₂ loses at most O(l/e) additional dimensions.

Let V₁=(P tensor R₂)V. The two partial densities of VV* are P_T/D and P_B. The union bound for commuting factor projections therefore gives

    ||V−V₁||_HS²/D ≤ (D+3)m ceil(1/e)/D² + ||E P_B||² + O(l/(De)) = o(1).

This bound is independent of all source phases. The first constraint costs order D directions per piece on the broad marginal. The narrower register marginal pays only three directions per piece.

## TFT1128C · PROVED · Physical decision

Round each retained factor to the left endpoint of its piece, obtaining product K₀ on ran(P tensor R₂). Then a=min spec K₀≥g/(2D²) for g=min spec G. On this domain F tensor L equals (I+Δ)K₀ with ||Δ||≤2e+e² by the separate relative spectral errors, allowing outputs outside the domain. Put

    Z=2a ∫₀^∞ exp(−sK₀)V₁V₁*exp(−sK₀) ds,    Z'=JZJ*/2.

Both are positive contractions. By [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md), ||K₀ Z||₁=O(aDl) in polynomial dimension. Hence A and el=o(1) yield

    D_i Z'=0,    ||{W,Z'}−a JV₁V₁*J*||₁=o(aD).

Only the column and its adjoint are used, so a kernel of J causes no inversion. With q=Tr(JV₁V₁*J*Q)/D the attenuation argument of 1127B gives dephased deficit ≥c₁aDq²−o(aD). Indeed the linear coefficient is aDq+o(aD), and Tr W Z'²≤Tr W Z'=O(aD) controls the quadratic cost. The coherent increment stays O(δ√q)+o(δ) by 1119D since ||J(V−V₁)||_HS=o(√D). Thus linear positive optimal contrast forces aD=O(δ), hence g=O(Dδ).

By [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md), g≥exp(−C max(1,R)). By [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md), R≥S=Ω(D²). Absorbing log D gives R=Ω(log(1/δ)). In particular the strong exchange example 1127C has m=O(l), so every orientation there is covered.

## Limits and next decision · OPEN

A geometric ladder with D² distinct dyadic levels violates the first scale hypothesis. Rank accounting can then exhaust the first marginal even though most levels carry tiny occupations. Test a weighted first-factor inverse filter that retains this mass. General head-register mixing, hardware, and priority remain open. This is a matched-source decision result.

## Verification note · NUMERICAL

The first wedge helper used the wrong coordinate in the subtraction and failed antisymmetry. The corrected helper retains that regression test and checks four rational examples only.
