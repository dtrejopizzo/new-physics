# Extensive loss away from the balanced center
## Record check
[Design](DESIGN.md), [screen](bibliography/), [central notation](../phase-2136-shared-saturation/LAW.md), [affine domination](../phase-2135-curvature-floor/LAW.md). The centered dual flag extension was added during analysis. Independent priority pending.

## RC2137A · CONDITIONAL · Model
Use SS2136A with any positive multiple n of 24 sites and the same fixed bath and loaders. Keep the one-site design fixed when changing n. Write t=|s|≤R=.057 (covering the specified local ball), u=v×w for any orthonormal pair. The deficit E is the sum in directions v,w of symmetric quantum information minus classical Fisher information for a single arbitrary joint POVM. Everything is pointwise, with known nuisance. Let ρ be the product state and K the commutator of its two symmetric scores divided by i.

## RC2137B · PROVED · Convergent expansion
For local input x=Os let S be the central Jordan multiplication by σ and T Jordan multiplication by D(x). On Hermitian matrices with inner product tr X S(Y), S⁻¹T is self-adjoint of norm ≤t because −tσ≤D(x)≤tσ and the quadratic forms test X². Thus the score for direction Ov has series Σ_{j≥0}(−S⁻¹T)^j L(Ov), with term norms ≤t^j times the central norm. Inverse ordering and balance bound each total directional information by F=na/(1−R). SS2136B uses only this upper bound, so E≥‖√ρ K √ρ‖₁²/(8F).

Write h(x)·Ou for the local expectation of the score commutator divided by i, possible by alternation. In the site average its degree k contribution has magnitude ≤2a(2k+1)t^k. Indeed the central state gives k+1 score products, the perturbation gives k more. Each trace product against σ is bounded by the product of central norms by Hilbert–Schmidt Cauchy. Against D(x) insert its whitened contraction of norm ≤t between the weighted factors. Average the two starting norms by Cauchy and signed balance.

## RC2137C · PROVED · Transverse response
The averaged vector mean of Oᵀh(Os) has zero constant, linear term βs with β=tr h′(0)/3, and zero quadratic. Invariance under even sign flips kills the constant and off-diagonal linear terms. Permutations equalize diagonal terms. For a third-rank invariant only three different indices survive the flips and signed swaps force antisymmetry, killed by the repeated s. Thus with

    b=2a((1+R)/(1−R)²−1−3R−5R²)/R

the mean trace test gives E≥n(1−R) max(0,|β| |u·s|−bt)²/(8a). For transverse v,w this scales as n t² from below. At fixed positive t the order in n is sharp since E≤2F. For a longitudinal pair the linear test vanishes. At t=0 the mean cancels exactly.

## RC2137D · PROVED · Uniform fallback
At each site use a dual binary test with effects (I±B)/2 where

    B=(1−R) σ_x^(−1/2) σ(P−pI) σ_x^(−1/2),  σ_x=σ+D(x).

This is contractive by domination and central commutation. Under σ_x the signs are fair. Applying the product test to √ρ K √ρ gives a trace norm lower bound E_sign |tr ρK + Σ ε_i d_i|, where d_i=(1−R) tr σ(P−pI) K_i and K_i is the local commutator divided by i. This follows by expanding the sum of local commutators and factoring the other traces. Symmetry removes the constant for a lower bound and the fourth moment argument of SS2136C gives ≥‖d‖₂/√3.

Project d onto c_i=(Ou)_z. The average of c_i d_i divided by 1−R has constant g/3 by SS2136C. Its linear term vanishes by the same alternating third tensor, now contracted with u,u,s. Higher terms cost at most 2a Σ_{k≥2}(k+1)R^k by B's central trace estimate with the commuting contraction P−pI and |c_i|≤1. Set q=|g|/3−2a((1−R)^(−2)−1−2R). As ‖c‖₂²=n/3 this proves E≥(1−R)³q²/(8a) when q>0. Combine with C by maximum only.

## RC2137E · NUMERICAL · Outward bounds
[Code](checks/control.py) and [output](experiments/control.txt) reuse SS2136G. For cyclic k,i,j compute the derivative of tr σ_x [L_i(x),L_j(x)]/i in coordinate k by the three product terms. Score derivatives solve S L′=−(D_k L+L D_k)/2. Each term has exactly one imaginary factor from y, stored without i. Root errors below 10⁻¹⁰⁷ in tangent norm and central inverse norm ≤10⁸ give score errors ≤10⁻⁹⁹. The central state is exact. Score norms in Hilbert–Schmidt distance from zero are below 17, tangent norms ≤2 by domination, derivative norms below 4·10⁹ and derivative errors below 10⁻⁸⁹ by the same solve. Telescoping each triple trace with these bounds costs less than 10⁻⁶⁵ overall. Rational lower endpoints give

| Capture | All pairs | Transverse additional test |
|---|---:|---:|
| .90 | .000242 | .007674 n t² |
| 1 | .000302 | .009636 n t² |

Units are absolute Fisher information. These lower bounds concern a continuous three-parameter experiment, without estimating unknown nuisance or establishing a device advantage.

## RC2137F · OPEN · Boundary of conclusion
For t proportional to n^(−1/4) the transverse lower bound grows as √n. Its relative size can still shrink. Determine whether a collective construction matches the crossover order 1+n t², especially at the center, and translate the penalty into a calibrated risk bound.
