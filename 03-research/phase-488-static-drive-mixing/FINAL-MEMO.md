# CLOSED · Static mixing and fixed port sensitivity

## Record check

[487-1](../phase-487-permuted-drives/FINAL-MEMO.md) reopens by removing switching. [Search](bibliography/). Priority OPEN. The terminal two-coordinate argument was found after checking the specific 80-stage onset. The comparison changes where the uncertainty enters the apparatus. The signals combined below are classical control amplitudes, never unknown quantum states.

## SDM1 · PROVED · Exact inherited frontier with static combining

In the [CGF1](../phase-486-common-gain-frontier/FINAL-MEMO.md) proportional model suppose n synchronized copies of one real control enter a fixed linear network with unknown individual amplitude factors x_i in [1−d,1+d]. Gains are constant within a shot. Allow real contractions, no independent bias drive, no observation of x and a fixed preparation. Let e be the unit vector with entries 1/√n. Set the network to eeᵀ. Every output then has the common multiplier mean(x). The uncertainty interval is exactly [1−d,1+d], since constant vectors occur. With the Euclidean squared drive norm as cost, this projection is contractive and loses exactly the squared deviation from the mean summed over lines at each instant.

Implementation uses an orthogonal rotation sending e to the first coordinate, removal of the other components into matched unused ports, and the inverse rotation after supplying zeros in those ports. At most 2(n−1) two-coordinate rotations suffice by eliminating entries sequentially. This is a static control network requiring coherent signed addition, common timing and calibrated output paths. A lossless square orthogonal transformation alone cannot collapse an open box into a line. Among contractions preserving e with range in its span, the projection is unique: writing the map as e vᵀ forces ‖v‖≤1 and vᵀe=1.

Conversely a common input perturbation scales every output of any fixed homogeneous linear network by the same factor. Thus the CGF1 upper bound applies to all such networks followed by any ordered proportional cascade. Taking arbitrarily many lines and stages, CGF2 after projection attains the same supremum r^α for r=((1−d)/(1+d))²≥.8, α=.996[−log(1−b)]/b. This includes the strict critical drift of CGF3. The construction uses the equal-stage approximants, so the converse and achievability cover the same class.

For n=80 the [CGF4](../phase-486-common-gain-frontier/FINAL-MEMO.md) preparation needs no change. At d=.01 even an additional common amplitude transmission in [.996,1] after projection keeps the effective factor within [.986,1.014]. Thus ≤158 static rotations replace the fast grid of PDP2. Summed delivered action remains ≤6400, excluding costs of line generation and termination. Conditional combined failure is below .098331 at 100000 attempts under the CGF4 availability and loss assumptions. Static mixing does not require instantaneous time switches. It does require more than a permutation.

## SDM2 · NO-GO · Fixed downstream errors for the 80-stage design

Suppose instead that every physical port independently multiplies its nominal coupling by 1+δ_i after all mixing, |δ_i|≤d. These are arbitrary bounded parameters without a stochastic independence assumption. Write v for the fixed real normalized preparation, l_i for nominal positive coupling amplitudes in action time, S=Σ l_i v_i and T=Σ |l_i v_i|. The attainable onset amplitudes form exactly [S−dT,S+dT] by linearity. The release and density contract P≥8/9 and .996w≤conditional density≤1.013w requires

    .94 < |onset| < 1.007

by continuity and .9999≤w(0)≤1. This necessary test applies even if the physical-time envelope vanishes at its endpoint, by transforming the tag law to normalized action time.

The [check](checks/static.py) repeats the CGF4 integers. By the [CRT1](../phase-485-cascade-retuning/FINAL-MEMO.md) polynomial expansion, the unnormalized onset summands at maximum gain are

    v⁰_k = (−1)^k Σ_{i≥k} binomial(i,k)c[i] 2^(−i)/10^100.

Divide by 1.014√B for nominal normalized summands, with B=Σ(v⁰_k)²/80 by isometry. Choosing δ_i opposite the summand signs at d=.0004 gives squared onset below .881004, already infeasible. At d=.01 the upper bound is .228279. Exact cancellation first becomes possible at |S|/T between .019953 and .019954. These statements refute the uniform tag contract, not all thermal estimators.

## SDM3 · NO-GO · Preparation-independent obstruction from the last two ports

Consider any number of ordered stages ≥2 with equal nominal final two rates λ=l²/2≥10. Earlier positive rates are unrestricted. No fixed real pure preparation meets the same contract over the downstream box d=.01.

Indeed choose global sign so the nominal half-line emission f in action time is positive throughout [0,1], possible by continuity, reality and the strictly positive density floor. In fact f>.94 there. The emission functions of unit excitations in the last and penultimate stages are

    l exp(−λs),     l exp(−λs)(1−2λs),

by solving the last two triangular equations with zero upstream excitation. All stage responses are orthonormal on the half-line by flux and decay. Thus the corresponding initial coordinates satisfy

    l(v_last−v_prev) = ∫₀^∞ 4λ²s exp(−λs) f(s) ds.

The kernel is nonnegative. Integration through one and Cauchy–Schwarz on the remainder using ‖f‖₂=1 give

    T ≥ 4·.94 [1−(1+λ) exp(−λ)] − √(8λ(λ²+λ+1/2)) exp(−λ) > 3.75.

An earlier draft used 4λ in place of 8λ under the root. Integrating 16λ⁴s² exp(−2λs) from one to infinity gives the corrected factor. Both subtracted terms decrease beyond ten by logarithmic differentiation (the polynomial under the root has logarithmic derivative at most 3/λ). The [receipt](experiments/static.txt) checks the endpoint using exp(10)>20000. The onset interval is connected and must stay inside the positive admissible band, of width .067. Its width 2dT exceeds .075. This contradiction even holds if only the last two ports are uncertain, since their absolute sum alone satisfies the displayed lower bound.

## OPEN

The downstream obstruction uses real phase rigidity and equal final rates. Complex superpositions may retain a positive modulus while changing phase. Can a phase-varying emission or unequal terminal rates evade the obstruction? Neither static mixing nor the two-port argument establishes hardware performance or an unrestricted information ceiling.
