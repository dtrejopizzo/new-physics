# CLOSED · Background correlations versus a correlated source

## Record check

[1012](../phase-1012-coherent-remix-gap/FINAL-MEMO.md) routes 1012-1 and 1012-2 reopen for connected background excess and the entire parameter range. Retain [1011](../phase-1011-blind-family-ceiling/FINAL-MEMO.md) BFC1 and [1010](../phase-1010-blind-plane-separation/FINAL-MEMO.md) BPS1 notation. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/sectors.py), [receipt](experiments/sectors.txt). The global argument and coherent source example replace a proposed search for a threshold on the background fourth cumulant. Numerical constants selected during analysis. Independent priority review pending.

## IRL1 · PROVED · The slope survives arbitrary independent background cumulants

Keep the single injected electron on two orthogonal wave packets, with the signed mixture t∈[−1,1] of [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md). Take any fixed gauge-invariant CAR background independent in the graded product sense on the orthogonal complement. It may be non-Gaussian and need not have finite total particle number. Take any two passive capture ports completed with vacuum and equal independent loss η=4/5. Assume individually blind counts, known apparatus and background law and fresh trials. Rephase as in BPS1. Write C=B+S, C₁₂=z(t)=z₀−it d, b=Im z₀, c_i=C_ii and p(t) for the pre-loss double probability. Here d is half the real overlap determinant.

In the normal ordered double product expand each mode into signal and background. Gauge invariance eliminates unequal numbers of signal creators and annihilators. Two signal annihilators give zero. With one of each the two direct terms are B₁₁S₂₂+B₂₂S₁₁, and exchanging a creator or annihilator gives the two negative terms −2 Re(conj(B₁₂) S₁₂). The all-background term is its actual four-point expectation, independent of t. Thus p'=2bd and the detected slope g=2η²bd exactly as before. No determinant bound on p is required.

## IRL2 · PROVED · Full-interval sector bound

Suppose g≠0. At t write x=c₁−p, y=c₂−p, e=1−c₁−c₂+p and L=min(e,p). These are nonnegative sector probabilities, x+y+e+p=1. Positivity of the pre-loss single block implies |z(t)|≤√(xy). At zero, positivity of both the particle and hole one-body matrices implies

    b² ≤ min(c₁c₂,(1−c₁)(1−c₂)) = (x+L)(y+L).

This uses constant diagonals across t. After loss m₁=η(x+(1−η)p), m₂=η(y+(1−η)p) are strictly positive since c_i>0. In the one-particle variational test CRG1 the correction to the imaginary derivative divided by η|d| is bounded by

    T=η² |b z(t)| (1/m₁+1/m₂)
     ≤ η [F(x)√(y(y+L)) + F(y)√(x(x+L))],
    F(x)=√(x(x+L))/(x+L/5).

If a denominator vanishes use the original expression, which is zero for xy=0. For x≥0, F≤5/4 because the squared inequality has slack (3x−L)²/16 before division. For x≥L and x>0, F≤√2/1.2<1.2 by differentiation. Also √(x(x+L))≤x+L/2. Hence T≤x+y+L≤1−L. If L≥b²/2 this gives slack at least b²/2. Otherwise x+L,y+L≥b² since each factor is at most one. Then x,y>L, giving T≤0.96. Since b²≤1/4 the two cases give 1−T≥b²/10.

By CRG1 the available increase in Fisher information at every interior design point is at least 4g²(b²/10)²/η². As |d|≤1/2 by the contraction of the signal overlap matrix, |b|≥|g|/η². Thus the improvement is at least 4|g|⁶/(100η¹⁰). A nonzero independent background cumulant cannot close this gap. No endpoint regularity is needed below.

## IRL3 · PROVED · Global minimax consequence

Consider the same classes as CRG3 on the full signed interval. Assume the blind menu has at least one setting with absolute slope ≥g₀>0 for the given background. This is a hypothesis for a general background and holds with g₀=0.0009 for the filled sea by BPS3. Put F₀=16g₀². At the last decision let t and V be the conditional mean and variance for an arbitrary prior. If V>0 then |t|<1 and V≤1−t². A blind action with |g|≤F₀ V/8 has information ≤F₀/2 by BFC1 and can be replaced by the informative example with information ≥F₀. Otherwise IRL2 applies. Thus a gain ≥K V⁶ is available with

    K=min(F₀/2, 4(F₀/8)⁶/(100η¹⁰), 1/16).

The last posterior risk reduction is therefore at least K V⁸ by the affine posterior identity in CRG3. This is trivial at V=0. Jensen, the same finite-net minimax exchange and monotonicity of r−K r⁸ on [0,1] now give

    R_coherent ≤ R_blind − K R_blind⁸ < R_blind

for every finite positive trial count. Strict positivity follows by restricting to the two interior values ±1/2 and even disclosing all sampled labels, whose laws overlap. The comparator can choose the mixer at the posterior design point for the Bayes proof. No true-parameter oracle is required. This removes the local-interval restriction but still assumes a free phase-stable mixer and known nuisance. The small guaranteed improvement is not a macroscopic prediction.

## IRL4 · PROVED · A coherent pair source where mixing cannot help

Change the source, not just the background. Work on the full time line with vacuum outside four positive-band modes. Take normalized spectral modes 1,2 proportional to 1−x² and x(1−x²) on x=ω−2∈[−1,1], zero elsewhere. They have time second moments 5/2 and 21/2 by integrating squared weak derivatives. Let χ be one for |time|≤5, zero for |time|≥6, and 1−10s³+15s⁴−6s⁵ for s=|time|−5 between. Its derivative is −30s²(1−s)². In each of two equal split arms capture the corresponding normalized tapered time wave χψ_i/‖χψ_i‖ at loading 0.98. Thus the incoming row has squared norm 0.49. These are finite-response captures by the inverse in [1003](../phase-1003-physical-transfer-envelope/FINAL-MEMO.md), since the denominator squared is ≥0.02 and the profiles have two bounded derivatives. Evenness and oddness after carrier removal kill cross-overlaps. Choose modes 3,4 orthonormal in the same positive band orthogonal to modes 1,2 and both rows. Such smooth compact-interior spectra exist by imposing four linear constraints on six disjoint smooth bumps and orthonormalizing the kernel. This gives a continuum embedding with finite time moments.

Write |ij〉 for ordered Slater pairs. For α∈[0,π/2] put t=cos(2α) and prepare

    [cos α (|12〉+|34〉) + sin α (|13〉−|24〉)]/√2.

A number-conserving pair transfer i(|34〉〈12|−|12〉〈34|) for angle π/4 on the two-particle sector prepares the initial superposition from |12〉. Then rotate modes 2,3 by α, sending 2 to cos α·2+sin α·3 and 3 to −sin α·2+cos α·3. This is a specified mode Hamiltonian, not a derivation from local Coulomb dynamics. The antisymmetric coefficient matrix has mutually orthogonal rows of squared length 1/2, so the entire one-body covariance is half the four-mode projector for all t. The state is non-Gaussian: a gauge-invariant quasifree state with these occupations would have number variance one, whereas the pair has variance zero.

The two detected rows see only modes 1,2. With equal η=0.8 let P,Q be their single probabilities. They equal 0.49η times the respective squared normalized tapered overlaps divided by two. Each squared overlap is at least the probability inside |time|≤5 since χ²≤χ. Markov's second-moment bound gives P≥0.1764 and Q≥0.11368. Only |12〉 contributes to the double cell, so

    p₁₁=(1+t)PQ,     p₁₁−PQ=t PQ.

The connected slope exceeds 0.020. The single-particle block is diagonal in this basis, with entries P−p₁₁,Q−p₁₁. Any passive output mixer leaves the empty and double cells fixed and applies a parameter-independent doubly stochastic map to the two single cells. Thus direct counts dominate every output rotation on these ports, even in adaptive schedules with known controls. The IRL1 slope identity fails here because the source itself changes its connected correlations.

## IRL5 · PROVED · Finite-shot scale and classical control

With N=100000 independent pairs of bits, use their empirical means P̂,Q̂ and double frequency D̂. Clip D̂/(P̂Q̂)−1 to [−1,1], returning zero for a zero denominator. No known overlap or efficiency enters this rule. The probability that either empirical mean falls below 90 percent of its truth is ≤2 exp(−25) by Hoeffding and the floors above. Else the absolute error is bounded by

    [|D̂−p₁₁|/(PQ) + 2(|u|+|v|+|uv|)]/0.81,

where u,v are relative single errors. Their RMS values are below 0.0076 and 0.0094. The expected first term in the numerator is below 0.0316 by p₁₁≤2PQ. Cauchy–Schwarz bounds the product without assuming independent counters. Adding twice the failure probability yields worst mean absolute error below 0.082. Any strategy taking just one passive occupation per fresh copy is blind in every basis and has minimax absolute error one.

However deleting all coherences in the displayed Slater expansion reproduces the complete two-port record including rotations. Thus this is a classical mixture control, not a strict quantum witness. The parameter is a pair rotation, not the original injected one-electron phase. No superiority to a matched two-counter signal-plane strategy follows. Unknown state preparation errors, control cost of pair transfer and priority remain open. Next test multiple incompatible settings against the dephased and more general positive mixture rivals.
