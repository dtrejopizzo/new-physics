# A reciprocal thermal contraction before the commutator
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1977 A–E](../phase-1977-local-comparison/LAW.md), [1976 A–E](../phase-1976-schmidt-energy/LAW.md), [1966](../phase-1966-shannon-price/LAW.md). Work on finite doubled chains with constants independent of their lengths. The contractions are proof operations and need not be implementable by the encoder.

## DV1978A · PROVED · Rate
In the small-signal regime of 1975A (p in (0,1/2), R=(1−p)/p, λ>0, λ/p≤1/8 and 12Rλ≤1), put

    κ=1/(2√(p(1−p))),   a=2+2 log₂ κ=−log₂(p(1−p)).

If p(1−p)>1/16, unrestricted delayed sign Shannon regret satisfies

    2 ≤ liminf_{d→∞} −log₂ Δ_d/log₂ d
      ≤ limsup_{d→∞} −log₂ Δ_d/log₂ d ≤ a < 4.

The cap improves both 1977 and the 1966 least-density cap throughout this interval. For b=1−2p the excess above two is −log₂(1−b²), quadratic near zero. No equality at positive b follows.

## DV1978B · PROVED · Local right and left zeros
Use 1976 notation. In single-site matrix coordinates set s=√R, v=diag(s,1)/√(1+s²), u=diag(1,s)/√(1+s²). Write D₀ M=M e01−s e01 M and G₀ M=e10 M−s M e10. Then

    D₀ v=G₀ v=0,    D₀* u=G₀* u=0,    〈u,v〉=1/κ.

Indeed the two maps send diag(x,y) to (x−sy)e01 and (x−sy)e10 respectively. D₀ sends e10 and G₀ sends e01 to e11−s e00, with the other off-diagonal inputs killed. The joint right and left null spaces are therefore the indicated lines. Write ℓ=κ〈u,·〉 and T=vℓ. This idempotent fixes v and annihilates both output ranges. Its norm is κ. The orthogonal projection onto v fails the latter property for s≠1 because 〈v,e11−s e00〉=(1−s²)/√(1+s²).

## DV1978C · PROVED · Suffix control
For an arbitrary vector M on m pairs set M_j=(ℓ^{⊗(j−1)}⊗I)M. Write D^{[j]},G^{[j]} for the suffix maps with weights restarted at 1/2. For either map, say D,

    D^{[j]} M_j = 2^(j−1) (ℓ^{⊗(j−1)}⊗I) D M.

This follows term by term since earlier outputs vanish under ℓ. Hence the suffix energy is ≤(2κ)^(2(j−1)) E(M). Apply 1977A only to the first site of that suffix. With Q=I−|v〉〈v| there and the lower constant c_s from 1977,

    ||Q M_j|| ≤ 4 c_s^(−1/2) (2κ)^(j−1) √E(M).

The argument pays for each contracted pair once. Squaring the collective frequencies first on the original chain would instead charge 4^(j−1) in this norm bound.

## DV1978D · PROVED · Undoing the contraction
Let N_j=v^{⊗(j−1)}⊗M_j and N_{m+1}=v^{⊗m} ℓ^{⊗m}M. Then N₁=M and

    ||N_i−N_{i+1}||=||(I−T)M_i||≤(1+κ)||Q M_i||,

since I−T kills v. The local Q_j kills N_{j+1}. Telescope from 1 to j and sum the geometric series to obtain

    ||Q_j M|| ≤ C (2κ)^(j−1) √E(M),
    C=4(1+κ)c_s^(−1/2) · 2κ/(2κ−1).

No tensor power of inverse projections is needed. For any fixed ε>0 this proves the quadratic form bound

    L_{a+ε} ≤ C² 2^(−a)/(2^ε−1) H

by summing the squares with weights 2^(−(a+ε)j). The bound is uniform in m and applies to all vectors before imposing rank or marginal constraints.

## DV1978E · PROVED · Transfer and scope
Minimizing over the 1976 feasible densities and taking the lower limit in m gives liminf J_m(d) ≥ (2^ε−1)2^a l_{a+ε}(d)/C² by 1977A. By 1976E the Shannon loss dominates this lower limit times a fixed positive constant. Since K(1/2)=a/2−1≤a+ε, the exact local exponent is a+ε. First take the upper exponent in d, then let ε decrease to zero. The lower exponent two in A follows from the 1977 construction since K(1/2)<1 in the stated interval.

There 1977 gives cap four and 1966 gives 2−log₂(2p), exceeding a by log₂(2(1−p))>0. At p=1/5, λ=1/128 the bounds are 2 and log₂(25/4) versus the preceding least-density cap log₂ 10. At p=1/4096, a>12 and the 1973 bound remains stronger. For 0≤b≤1/2, writing x=b² and integrating t/(1−t) from 0 to x bounds the remainder after b²/ln 2 in a−2 by b⁴/(2(1−b²)ln 2).

The cost κ^k of a normalized exact k-site prefix functional annihilating each earlier local map is unavoidable within that prescription. Its representing vector must lie in the intersection of the k local joint left kernels, hence on the line u^{⊗k}. Requiring value one on v^{⊗k} fixes its norm. This is a constraint on the method, not a lower bound on coding performance. The next issue is whether approximate contractions exploiting the actual residual range avoid that conditioning.

## DV1978F · NUMERICAL · Controls
[Integer checks](checks/control.py) test local null equations, prefix contraction on matrix units, and rational comparisons. [Output](experiments/control.txt). The limits follow analytically.
