# A change of Shannon rate under polarization
## Record check
[Design](DESIGN.md), [1963](../phase-1963-two-thermal-scores/LAW.md), [1966](../phase-1966-shannon-price/LAW.md), [screen](bibliography/). The storage dimension d counts the erasure flag as well. Both transverse questions use the same pre-disclosure encoding. No prior knowledge of the sign or selected question is used.

## TC1967A · PROVED · An excitation cutoff with a controlled boundary
Use the same product experiment, p=(1−b)/2 in (0,1/2), λ=uc>0, R=(1−p)/p, 2√R λ≤1/6. Write Δ_d(b) for the loss in nats to the unrestricted accessible oracle of that same source, at fixed amplitude. On the first n sites the baseline density ρ is diagonal with excitation count W distributed as Binomial(n,p). The two sign densities are ρ±D with

    D = λ {ρ,S_{P,n}}/2,     −aρ ≤ D ≤ aρ,    a=λ/√(1−b²)≤1/12.

The order bound follows from the weighted single-site bound in 1963. Each nonzero matrix entry of D in the energy basis changes exactly one bit, for either P=X or Y.

Choose p<q<1/2 and retain the subspace W≤l=ceil(nq). Write Q for its projection. The instrument stores QρQ on success and a single orthogonal erasure flag otherwise (apply this linear channel to the actual input). On failure the decoder may prepare the fixed conditional baseline outside Q, since its probability is independent of sign. If there is no failure, omit preparation. The simulated prefix has unchanged baseline and signed part QDQ. Let B project onto W≥l. All deleted entries have both indices in B, including crossings at l. Thus

    ||D−QDQ||₁ ≤ ||BDB||₁+||QBDBQ||₁ ≤ 2a Pr(W≥l).

Indeed for a Hermitian matrix bounded on both sides by ±a times a positive matrix the trace norm is bounded by a times that matrix's trace, by testing its positive and negative spectral projections. This avoids a square-root tail error. Only the baseline tail is re-prepared. No conditional signal is available to the decoder.

## TC1967B · PROVED · Information bound for arbitrary prefix decoders
At a given prefix POVM the mean output law is unchanged. The two posterior sign means before and after simulated compression belong to [−a,a], by the order bounds, and their integrated absolute difference is at most the trace norm in A by measurement contraction. Since j'(x)=atanh(x), the loss of sign mutual information is at most 2a atanh(a) Pr(W≥l). In particular use the prefix readout from 1966B, whose loss relative to the full oracle is at most 13λ²4^(−n). This yields

    Δ_d(b) ≤ 13λ²4^(−n) + 2a atanh(a) Pr(W≥l)
    whenever d ≥ 1 + Σ_{j=0}^l binom(n,j).

The first estimate of B needs no inversion radius apart from a<1. The quadratic prefix comparison does use the radius. Divide by λ² if desired: at fixed b the coefficient 2a atanh(a)/λ² is bounded uniformly in the permitted amplitudes by 2/((1−b²)(1−a²)).

## TC1967C · PROVED · Rate separation
Use bits for the source exponents. Write h=h₂(q) and K=q log₂(q/p)+(1−q) log₂((1−q)/(1−p)). Then

    Δ_d(b) = O(d^(−min(2,K)/h)).

Indeed the exponential Markov bound with tilt log₂(q(1−p)/(p(1−q))) gives Pr(W≥l)≤2^(−nK) by the binomial generating function. Each retained string has probability at least 2^(−nh) q/(1−q) under the auxiliary Bernoulli law of parameter q, since l≤nq+1. Thus the required dimension is at most 2^(nh)/q including the flag. Use n=floor(log₂(qd)/h) for sufficiently large d. This is an attainable upper estimate on loss, with constants depending on the fixed parameters.

Consequently whenever K>2h, the deficit is little-o of d^(−2). In particular if p(1−p)<1/64 then K at q=1/2 exceeds 2 and continuity allows some q strictly below 1/2. At b=0 the two-sided bounds of 1966 yield Θ(d^(−2)). This proves a rate change with the same c,u for both experiments, not just a smaller leading coefficient. In inverse temperature notation b=tanh(βE) the sufficient condition is cosh(βE)>4. Neither necessity nor a phase transition at that point is claimed.

For any prescribed power M>0 choose q so small that 2/h>M, then p sufficiently small that K≥2, then a common positive c satisfying the radius at both polarizations and strict domination, and fix u=1. Thus arbitrarily large polynomial decay powers are achievable across the family. The signal cannot be held fixed all the way to p=0 in this last statement. For each fixed p the positive lower bound of 1966 still applies.

## TC1967D · PROVED · Explicit equal-resource comparison
Set p=1/4096, b=2047/2048, q=1/4, c=1/1024, u=1. Then R=4095 and 2√R λ<1/8. Here h=2−(3/4)log₂3<5/6 (3^9>2^14), and K≥12q−h>2. Hence the achievable exponent 2/h exceeds 12/5.

For a finite illustration take n=400 and d=2^334. The [integer certificate](checks/control.py) checks that the rank plus flag fits. Since K>2, the upper bound is at most

    λ² [13+2/((1−b²)(1−a²))] 2^(−800).

At the same d,c,u the trace lower bound from 1966 is λ² 2^(−708). The ratio of the polarized deficit to the trace deficit is therefore below 2^(−80), verified rationally. This is a comparison of tiny losses at enormous ideal storage. It is not a macroscopic gain in information. The two source oracles need not have the same absolute value. The change in polarization also changes the physical preparation, so this does not show that cooling improves absolute accessible information.

## TC1967E · NUMERICAL · Controls
[Output](experiments/control.txt) checks binomial rank and tail, the finite comparison, and boundary support by bit enumeration. Open questions include the optimal polarized exponent, moderate polarizations and a converse using more than the least prefix density.
