# CLOSED · Sparse tilt and a resolved register record

## Record check

Reopen [1131-2](../phase-1131-tilted-record-penalty/FINAL-MEMO.md) at one fixed nontrivial angle. Use the partial densities of [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) and the two-component sector of [1130](../phase-1130-affine-posterior-sector/FINAL-MEMO.md). [Checks](checks/) test dimensions and budgets. [Search](bibliography/) incomplete.

## STO1132A · NO-GO · Uniform limit of the aggregated estimate

In 1131E every admissible Y satisfies ρ=O(η/(MD)), M=D². Thus the sufficient condition (1+η l)² η τ=o(D²ρ) necessarily requires τ=o(1/D). Even one angle bounded away from both endpoints fails this test. This is a limit of the estimate, not a receiver counterexample.

Indeed, on the exterior R let F be the collected sea odds, Tr F≤2η eventually. The mean W on ∧²R is bounded above by a constant times

    J (F tensor F + F tensor I/D + I/D tensor F) J*,

where J is exterior multiplication. Conditional on an exterior register vector the rank-one odds update is a bounded multiple of (I+F) times its projector times (I+F), and its repeated wedge vanishes. Averaging the unnormalized exterior register components gives R P_B R/D≤I/D. Vacuum factors and the component with only exterior sea cost bounded constants. This proves the bound also for tilted C.

Take exterior spectral projections L and N for F≤64η/M and F≤64η/D respectively. Their exterior complement ranks are at most M/32 and D/32. Let Π project onto L wedge N (ranges understood). Then ||Π W Π||=O(η/(MD)) by the displayed bound, since each pair has one low and one at most intermediate eigenvalue. Moreover ||ΠV||_HS≥c√D. To see this, before exterior multiplication project the ordered tail and register factors by L and N. Squared HS loss divided by D is at most 1/16+o(1) by the two marginals and 1130B cluster fractions. Exterior multiplication costs at most √2 in norm and the original embedded V is isometric. Hence ||ΠY||_HS≥c'√D. Since Y has D columns, ||ΠY||≥c'. Compressing ρYY*≤W proves the assertion.

## STO1132B · PROVED · Resolve one invariant register count

Suppose B₀⊂B∩R of dimension D−o(D) reduces the residual covariance. Put E=R minus B₀ (orthogonal difference), u the least collected sea occupation on E and ξ the trace of residual occupations on B₀. No invariance within E is required. The same aperture conclusion holds if

    (1+η l)² ξ τ = o(D u).

Indeed take P₀=B₀ wedge E inside the old P. Rotation of B₀ by a common phase preserves the uniform input register mixture and the sea, hence all truncated dephased moments reduce its number sectors. There are no cross columns from P₀ to P minus P₀. Compression preserves the affine two-component representation, with scores O(η). The new mean dominates c u I/D. For the unselected sector alone take each incident register basis vector in B₀ with weight at least c/D. In the exactly-one B₀ output the odds dominate p times its input projector, and in the exactly-one E output they dominate uI. The cluster vacuum and all determinants have uniform positive floors by dilution. Summing these positive contributions proves the claim.

Choose the principal basis in 1131B to include B₀. Mixed register vectors have no B₀ component. For the flagged cross matrix the cluster bra must now produce exactly one B₀ detection by number symmetry. The probability is at most ξ by residual dilution on that block alone. Thus 1131A–B give d≤2h+O((1+η l)² ξ τ/D) for this compression. The informative mass outside P₀ is o(D) in squared HS norm by the two cluster fractions and the lost register dimension (tails are orthogonal to B₀). The deviation estimate of 1130C now gives

    √q ≤ o(1)+O(√(h/u)).

Optimizing against −h forces u=O(δ) for positive linear contrast. The interpolation floor of [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) applies on E and [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) gives S=Ω(M). This uses a symmetry of the dephased comparison only. No prior measurement is imposed on the coherent receiver.

## STO1132C · PROVED · Fixed angle without a small split enlargement

Take one tail t and register b, and put c=(t+b)/√2, v=(t−b)/√2. Let C span H and c, B₀ the other D−1 register directions, and E the remaining M-dimensional exterior. Then τ=1/2. Specify collected G on E with distinct eigenvalues D⁻³(1+j/M), j=1,...,M, and v flat in this eigenbasis. On B₀ use D⁻⁵ I. On C use D⁻³ times identity with an additional off-diagonal pair of size D⁻³/2 between c and one head. The residual is G/(1−p). Thus η=Θ(D⁻¹), ξ=Θ(D⁻⁴), u≥D⁻³ and B applies. A reducing cluster containing H must contain c by applying G. If also split relative to the register it contains b and therefore v. Distinct eigenvalues and nonzero coordinates make v cyclic on E by polynomial interpolation. Such a cluster consumes all tails. This excludes the small split argument of 1130C. All eigenvalues exceed the initial leakage of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) eventually and the maximum vanishes, permitting the same equalized interval realization.

The scale in A is attainable here. Take Y=P₀V. The old W reduces P₀ by count symmetry and W on P₀ dominates c u/D. Thus ρ≥c u/D=Ω(η/(MD)). The gain in B comes from the smaller cross penalty even at sharp directional order.

## Next decision · OPEN

Does count resolution still work when register and tail occupations have comparable sizes? The estimate in B then need not vanish relative to D u. General mixing without invariant counts, non-dilute temperatures, hardware and priority remain open.
