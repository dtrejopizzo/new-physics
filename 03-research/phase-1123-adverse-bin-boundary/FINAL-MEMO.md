# CLOSED · Nearly total rejection by the spectral test is possible

## Record check

Reopen [1122-2](../phase-1122-broken-level-orientations/FINAL-MEMO.md). The first test below uses its prescribed half-open spectral bins. The second uses the exact physical columns without rounding. [Checks](checks/) cover finite identities. [Search](bibliography/) incomplete. Priority open.

## ABB1123A · PROVED · Construction

Keep the notation of [1121](../phase-1121-exchange-multiplicity/FINAL-MEMO.md) with M=D². For j=0,...,D−1 take λ=2^(−2D), a_j=λ 2^(−j), A=diag(a_j) ⊗ I and ε=2^(−4D). Set y₀=1/2 and y_j=ε for j>0. On level j let Y_H be the functional e_j*/2 into one fixed unit head vector h. Then YAY*≤λI by summing the bounds a_j/2. All singular values of A Y_B* are at least λ/2. The minimum level exceeds 4D³λ² eventually. Trace dilution, the band realization and the physical generator K follow from 1121. For a fixed orientation use

    V f_i = D^(−1/2) Σ_j e_j ⊗ e_i ⊗ e_j

in level, first register and second register coordinates. The row operators are all matrix units divided by √D. This is a valid all-positive design in a fixed Weyl basis rotated relative to the noise: the normalized matrix units and normalized Weyl operators are two orthogonal operator bases of equal lengths, related by a tail unitary. Fix that relation before varying signs. The full tail and register partial densities are unchanged. The statement concerns an adversarial choice of relative orientation, not every preassigned Weyl-to-noise basis.

## ABB1123B · NO-GO · Failure of uniform retention

In the symmetric sector of 1121B the scalar eigenvalues are a_j. In the antisymmetric sector the arrow matrix has diagonal a_j and final entry 8λ, with couplings √2 a_j y_j. For j>0 its nearby eigenvalue d_j lies strictly below a_j and satisfies

    0 < a_j−d_j ≤ C ε λ,     ||z_j−e_j|| ≤ C ε λ/a_j,

for a suitable choice of unit eigenvector z_j (append a zero last coordinate to e_j).

Indeed at ε=0 the two exceptional eigenvalues are those of the level-zero and final block. The smaller is above 3λ/4 by the positive determinant test after subtraction, the larger above 8λ. The other scalar levels have gaps at least a_j/2. The perturbation has norm at most 2ελ by summing squared couplings. The variational eigenvalue bound gives proximity. Projecting the perturbed eigenvector equation onto the unperturbed orthogonal complement gives the vector estimate by inversion at distance at least a_j/4. For strict direction, eliminate every coordinate except the last in the arrow equation. The function

    8λ−x−Σ_k 2a_k² y_k²/(a_k−x)

is strictly decreasing between poles and ranges from positive infinity to negative infinity there, with one root also below the smallest pole and one above the largest. Counting from below matches the nearby roots to the intervals immediately below a_j.

Thus each symmetric level j>0 and its antisymmetric partner are in different bins of 1122B. In fact each is isolated from all other scalar levels within its own bin for large D: the subdivision width is at most a_j/4 near these levels since b=O(D), and the relative shifts tend uniformly to zero. The symmetric value sits at the left dyadic endpoint. Its partner is in the preceding interval. For a bound valid for later perturbations, even the coarser rule of four equal pieces per occupied dyadic interval isolates these two families.

In either isolated eigenspace the head map is contraction on the first register by a vector proportional to u=Σ_k a_k conjugate(z_k) e_k, where z denotes the scalar eigenvector and for the symmetric level z=e_j. Its kernel among swap pairs consists of pairs supported on u-perpendicular in both factors, by swap symmetry. In the antisymmetric case the normalized direction, up to phase, differs from e_j by at most C ε(λ/a_j)²=o(1) uniformly. Here all scalar eigenvectors may be real.

Split each signal column into its swap parts before the level change. Each pair on level j is the swap projection of e_i tensor e_j. Its projection onto the two-factor kernel for u=e_j is zero, even when i=j. For the antisymmetric portion replace e_j in the level slot by z_j. This costs o(1) in norm per normalized signal column: the level vectors differ uniformly by O(ε 2^D), so even the triangle bound costs O(√D ε 2^D). The j=0 signal part has norm 1/√D and can be discarded in this estimate. On the replaced orthogonal levels the two-factor kernel projections differ from the ideal ones by o(1) in operator norm uniformly, by the normalized direction estimate. Squaring and summing over orthogonal levels shows

    ||P V||_HS² / D → 0

for the retention projection P of 1122. This is failure of that test at fixed orientation, not disappearance of signal under the physical measurement.

## ABB1123C · PROVED · Independent decision on the same source

Remove from the first tail factor only the D level-zero coordinates and the single coordinate i=j on each other level. Denote the remaining projection by Q₀. It commutes with A. The squared signal loss divided by D is (2D−1)/M by the partial trace. On this retained space Y_H=0 and ||Y_B Q₀||≤√D ε. We use the original tail times register inclusion J, without the two-register enlargement. On these columns the 1122B equations reduce to

    D O J = (a_O J + E_O)(A_ret ⊗ I) + O_op(Dλ²),

with ||E_O||=O(√D ε), because the off-sector wedge is bounded by √2 times the product norm. No smallness of the omitted columns is needed. Put a=min spec A_ret and form the 1122D Lyapunov contraction using A_ret ⊗ I and V₁=(Q₀ ⊗ I)V. The transverse trace cost after division by D is O(a √D ε log(2+D)) by [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md), and the absolute error is O(Dλ²)=o(a). Consequently the same attenuation gives dephased deficit at least c a q²−o(a), with q the retained normalized second moment. The coherent increment remains O(t√q)+o(t) by the vanishing loss. Linear contrast forces a=O(δ). The interpolation and Fourier bounds of 1109 and 1107 therefore retain R=Ω(log(1/δ)) and S=Ω(M). This argument is independent of the orientation of V.

## ABB1123D · PROVED · Distinct tail levels

For each sufficiently large fixed D move the levels j>0 slightly upwards together, holding level zero fixed. By strict separation and finite-dimensional continuity, choose the change positive and small enough that the partners remain below their original dyadic endpoints and all the relevant spectral groups stay within the same coarse quarter-intervals of B. Now split the individual diagonal entries by still smaller distinct changes within each group, keeping the maximum λ and the minimum at least half the original minimum. The level-zero entries can split downwards with one unchanged. Keep Y fixed. Require all relative changes below 1/D. All strict positivity and order estimates used in C persist, and the 1121 band realization still works with the same slack.

To justify retention loss under this step, follow the isolated spectral group projections continuously by enclosing each group with a disjoint contour in its original gap. Within each such group the discarded space is the range of the group projection applied to the adjoint head map. A finite independent spanning list from the original range remains independent under sufficiently small changes, and its span projection varies continuously by the inverse Gram formula. Thus the lost squared mass on these groups can decrease by at most 1/D in normalized sum by choosing both perturbations sufficiently small. Additional independent directions only increase loss. No continuity across an exact rank drop is presumed. The actual fine bins eventually separate these groups since they lie near opposite sides of dyadic boundaries with a gap to every other group except the partner across the boundary. Further subdivision can only shrink the retained space: the sum of separate kernels lies in the kernel on the union. Hence the failure persists for some simple tail spectra. This is an existence argument with no uniform tolerance to perturbations claimed.

## Next decision · OPEN

Can the physical floor be proved for arbitrary fixed orientations with strong relative mixing on a nonvanishing fraction of tail coordinates? The construction uses very weak off-level coupling beyond the leading group. Hardware, priority and the general adverse case remain open.
