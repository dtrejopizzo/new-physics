# Neutral deflation through the area of two contractions
## Record check
[Design](DESIGN.md), [search](bibliography/). Use [RF2473B](../phase-2473-reference-frames/LAW.md) on the whole clique and [NP2469C](../phase-2469-neutral-pairs/LAW.md) on both fitted axes. Replace population sampling by retaining the two orthogonal row directions, including the direction left after removing the leading one.

## CA2475A · CONDITIONAL · Class
Use [RL2464A](../phase-2464-regularized-lift/LAW.md) rates and resources with the PA2420A combined shell, fixed informative FD2460 flag, known positive visibility bounded below and unit efficiency. Thus D comparable to N^(1/max(4s+3/2,2s+2)), 0<s<1/2, m comparable to √D, ε=D^(−2s), δ=ε+1/m and D²/N≤C ε²/δ. Write T for the neutral clique pair density, x for its pairing column, and M for the one-body marginal of T alone, defined by u*Mu=tr(J_u* T J_u) for the isometry J_u v=u∧v on u perpendicular partners. Thus tr M=2 tr T≤2.
Assume T=S+E positive summands, rank S≤2, tr E≤C ε and ‖M‖≤C δ. No ratio, eigenbasis, or decomposition is supplied. Other single-particle occupations can be arbitrary under the cap. In particular all T with trace O(δ) and rank ≤2 qualify, as do delocalized stronger pairs with small marginal. We prove minimax squared orbit order ε for two batches.

## CA2475B · PROVED · Area identity
Extend ran S to an orthonormal pair F,G of bivectors (large m). Represent each by its skew coefficient matrix with squared Frobenius norm 2. For a Haar unit center u their contractions agree up to a common sign with Fz,Gz for z=conjugate(u), in ambient coordinates. Let W be their two-column Gram matrix multiplied by m. Then
    E det W = 4m/(m+1).
Indeed E(z*Az)(z*Bz)=(tr A tr B+tr AB)/(m(m+1)) by the coordinate moments in RF2473C and independent phases. The cross trace tr F*G vanishes. The two remaining mixed traces tr(F*F G*G) and tr(F*G G*F) coincide since FF*=(F*F)^T and likewise for G, using cyclicity. This proves the formula.
For U=tr W, EU=4 and EU⁴≤4⁴·24 by Jensen on the eigenvalue weights of F*F+G*G and E(m|z₁|²)⁴≤24 by simplex integration. Thus E(det W)²≤384 since det W≤U²/4. Cauchy gives Pr(det W≥1)≥1/384 for m≥2. By Markov choose fixed large constants so simultaneously U≤C₁, m tr(J_u*T J_u)≤C₁ and m tr(J_u*E J_u)≤C₂ ε with probability at least 1/768 together with det W≥1. On this event B=√m J_u satisfies BB* compressed to ran S ≥ c I there by the determinant and trace bounds.

## CA2475C · PROVED · Training without an eigenvalue gap
For j=1 through J=ceil(log²(2D)) take independent centers and disjoint first-batch fractions proportional to 1/j². Use RF2473B to estimate H=B*T B from neutral coincidences, multiplying the row score by m. On B's good event its quadratic second moment is O(m²) since the unscaled row trace is O(1/m). Median nets with 32m blocks give operator error O(j√(m³/N))≤C j ε. Fit a positive rank ≤2 matrix Hhat by minimum maximum net discrepancy. Although H may have larger rank, B*S B is feasible within C₂ ε of H, so net approximation still gives ‖Hhat−H‖≤C j ε with exponentially small conditional failure. No test of the good event is required. Keep two leading orthonormal eigenvectors, completing zero eigenvalues arbitrarily, with projector P. Then ‖(I−P)H(I−P)‖≤C j ε.

## CA2475D · PROVED · Stable synthesis
The vacuum minor gives xx*≤T. Consequently x=√S a+√E b with ‖a‖²+‖b‖²≤1. Indeed set y=T^+ x using the support inverse. Then x* T^+ x≤1 by the minor and take a=√S y, b=√E y. Let L=√S B. Then LL*≥c S and ‖L(I−P)‖²≤C j ε. Hence
    L P L* ≥ c S−C j ε I.
Let Q project onto eigenvalues of S above 2C j ε/c. Compressing gives Q L P L* Q≥(c/2) Q S Q. Thus choose v=Pv solving Q L v=Q a with ‖v‖²≤C'/(j ε) by the least-norm inverse, using zero for empty Q. Also
    ‖(I−Q)L v‖²≤‖(I−Q)S‖ ‖projection onto ran S of B‖² ‖v‖²≤C''
by the upper trace bound on W. Consequently v*H v=‖Lv‖²+v*B*E Bv≤C and ‖E Bv‖²≤‖E‖ v*B*E Bv≤C ε. Since √S(a−Lv) is supported on the low spectrum, its squared norm is O(j ε). Therefore ‖x−T Bv‖²≤C j ε. These coefficients certify a span and are never estimated.

## CA2475E · PROVED · Lift, validation and converse
In batch two allocate fixed multiples of N/j² trials per fitted axis e_i to NP2469C for h=J_u e_i, multiplying the measured column by √m. The two mixed populations in that polarization are at most ‖M‖/m each after averaging the random orbital because only clique pairs contribute. The random pair term is ≤1/L_clique with L_clique=m(m−1)/2. Thus conditional squared error for T B e_i is bounded by
    C j² D²/N (e_i*H e_i+δ).
Weighting by the analytical coefficients from D and summing the two terms costs at most
    C j² D²/N (v*H v+ C j ε ‖v‖²+δ ‖v‖²) ≤ C' j² ε.
Here the diagonal weighted sum for H equals that for Hhat up to operator error times ‖v‖² because the fitted axes diagonalize Hhat. The factor two from squared triangle is absorbed. The projection onto all measured columns therefore misses O(j² ε) in conditional expectation on a good training repetition. Independent repetitions have success bounded below by a positive constant for large D. Charge the first good index by geometric summation, and unit mass if none succeeds, probability exp(−Ω(J)). The analysis never selects a repetition using the unknown state.

Use independent preassigned PA2420C validation in batch two on the resulting span of dimension ≤2J. Expected product Frobenius error is O(J√(D/N))≤O(ε) by polarization. Rayleigh comparison retains one line at this cost. Concurrent RL2464 star estimation and separate RR2465E validation give joint risk O(ε) with the ordered tail and clipping. The FD2460F star family has zero clique pair density, so its two-batch lower order matches. For s≤1/4 it matches even with arbitrary sequential feedback. This result trades RF2473's rank and marginal scope for arbitrary spectral ratios and two batches.

## CA2475F · NO-GO · Three directions
Take all three pair determinants on the first three orbitals with equal population 1/(8m), remaining vacuum, x=0. The marginal bound holds. For every center the contractions lie in the three-orbital space perpendicular to its projected center, dimension two when that projection is nonzero, and all vanish otherwise. Hence a single contracted row cannot have the lower frame bound on this rank-three space. This concerns the proof mechanism only.

## CA2475G · NUMERICAL · Checks
[Exact controls](checks/control.py) compare the fourth-moment determinant contraction and trace cancellation on skew matrices and check rate powers. Independent priority is open.
