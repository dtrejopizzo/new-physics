# Passive information budget under uniform capture
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SP2492](../phase-2492-shared-phase/LAW.md), [BG2493](../phase-2493-bundle-gap/LAW.md). Resolve the latter's passive question by retaining the full thinning law.

## CB2494A · CONDITIONAL · Scope
Fix Q,d≥2, R=2Q−1, l=2Q+2, k=2Q² and the positive jitter magnitudes of SP2492. Set z=B₀² and w=1/(2d+2). Apply uniform independent vacuum loss of survival η to that continuum aperture model. A setting counts at most k orthonormal modes after arbitrary passive mixing with vacuum. Allow local tuning, randomized designs and classical adaptation between independent bundles. No within-bundle feedback or extra particles. Let h be a unit real contrast (sum zero), I[h] the directional classical information, J[h] the full SLD information. Hold reference fixed, giving an upper bound when calibration is required.

## CB2494B · PROVED · Lower clicks cannot evade the cost
Write q_T for the ideal probability of the exact output subset T at η=1. For any setting, |∂_h q_T|≤C q_T uniformly. Indeed the ideal state is uniformly positive on its fixed finite support by the diagonal comparison in SP2492D, and the derivative is supported there with bounded norm. Counted probabilities satisfy
    p_S = η^s Σ_{T⊇S} (1−η)^(|T|−s) q_T,  s=|S|.
This follows from multiplying each normal coincidence by η to its degree and inclusion-exclusion, equivalently thinning after mixing. Every coincidence of fewer than l modes is phase blind. A phase-dependent input entry needs opposite B,C transitions on two rails or the full critical exchange, so changing those strings requires at least l creations and l annihilations (k>l for critical).

For s<l expand the power of 1−η. At order j the coefficient apart from sign sums ideal coincidences on supersets of S of size s+j. Its derivative vanishes for s+j<l. Hence |∂p_S|≤C η^l Σ_{T⊇S}q_T, whereas p_S≥2^(−k)η^s Σ_{T⊇S}q_T for η≤1/2. The Fisher contribution is O(η^(2l−s)), even for nearly dark settings. For s>l the relative derivative bound alone gives O(η^s). Constants here and below may depend on fixed source parameters. Zero probabilities contribute zero.

## CB2494C · PROVED · Leading experiment
For s=l set a_S=Σ_{T⊇S}q_T. The same bounds give
    I[h]=η^l Σ_{|S|=l} (∂a_S)²/a_S + O(η^(l+1))
uniformly, since p_S/η^l differs from a_S by O(η a_S) and likewise for its derivative with that same absolute error bound. Let D be the l-particle block of the lossy state divided by η^l in the limit. Then a_S=tr D E_S for the output wedge projection E_S, since larger particle blocks have trace O(η^(l+1)). All matrices can be compressed to the finite input orbital span.

The only informative blocks of D are pairs
    X=C_i on rail r and B_j on rail s, Y=B_i on r and C_j on s,
for r<s, i≠j, all other rails empty. Each block has diagonal w² and off-diagonal w² z times the phase difference exponential up to orientation. Indeed no additional transition or spectator particle fits, and spectator vacuum probabilities tend to one. The SLD L on that block squares to z²(h_i−h_j)² Id by differentiating the off-diagonal and using anticommutation with its phase quadrature. Elsewhere take L=0. Thus
    J[h]=η^l tr D L² + O(η^(l+1)).
For detail, the exact l blocks have the same score and extra spectator vacuum factor 1+O(η), lower blocks are blind and higher blocks contribute O(η^(l+1)) by SP2492D's diagonal comparison. Here tr D L²=2w²z² binom(R,2) Σ_{i≠j}(h_i−h_j)²>0.

## CB2494D · PROVED · Counter bound
Trace Cauchy gives (∂a_S)²/a_S ≤ tr E_S L D L. Summing E_S gives the lth exterior power of the one-body measured projection P. On each pair L D L ≤ (1+z) w²z²(h_i−h_j)² Id. For X its collected weight is the determinant of the compression of P to X. By Gram volume this is at most the product of the diagonal entries on its C_i orbitals, hence at most their mean u_ri. Likewise Y uses u_sj. Orthogonality gives Σ_ri u_ri≤k/(2Q).

Counting both endpoints assigns each rail and species weight (R−1) Σ_{j≠i}(h_i−h_j)²=(R−1)(d h_i²+1). The sum over species per rail is 2d. Since h_i²≤(d−1)/d by Cauchy on the other components, each species carries at most half. Consequently
    I[h]/J[h] ≤ (1+z) k/(4QR) + O(η).
Summing over an orthonormal contrast basis instead gives equal species weights by symmetry. With P_t the contrast projection,
    tr(P_t I)/tr(P_t J) ≤ (1+z) k/(2Q R d) + O(η).
These are upper bounds, with no claim of optimal coefficients.

## CB2494E · PROVED · Comparison at equal source budget
For k=2Q² and z≤1/16 the limiting upper fraction in every contrast is at most 17/48 (largest at Q=2). Uniformity gives the same bound for average conditional Fisher information by the martingale difference property of conditional scores. Pilot-only records have zero contrast response at fixed nuisance. SP2492C provides a positive order-matching passive design, while BG2493D–E gives an arbitrary bundle measurement with fractional contrast loss O(η²). Thus the passive deficit is already of leading order even when d=2. No statement at a specified nonzero efficiency follows without controlling the remainder.

## CB2494F · NO-GO · Identifiability does not guarantee efficient readout
The sharp capped identification budget of CR2490 suffices for phase identification here but cannot retain the leading contrast coefficient. Even allowing a different fixed counter budget K, the same proof (replace k by K in the thinning and projection bounds only) requires K≥2QRd/(1+z) for leading trace equality. For K<l the record is blind directly. This necessary condition leaves open whether counting all orbitals removes the gap.

## CB2494G · NUMERICAL · Controls
[Controls](checks/control.py) check endpoint multiplicities, the universal fraction and exact subset thinning cancellation on finite grids. The proof covers arbitrary settings. Neither priority nor interacting backgrounds are settled.
