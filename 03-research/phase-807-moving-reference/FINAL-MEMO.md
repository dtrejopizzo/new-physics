# CLOSED · Random ordering removes drift bias up to a quarter turn

## Record check

[806 BPD1–3](../phase-806-block-phase-drift/FINAL-MEMO.md) assumes constant offsets within blocks. [805 CPF3](../phase-805-collective-phase-frontier/FINAL-MEMO.md) supplies single-shot scores. [779 LPM2–4](../phase-779-local-pair-minimax/FINAL-MEMO.md) supplies the continuous field loss. [Search limits](bibliography/README.md), [check](checks/moving.py), [receipt](experiments/moving.txt). The fixed-length converse was developed during analysis. Priority OPEN.

## MVR1 · PROVED · Threshold and rates

Keep BPD1 but allow **predetermined** offset paths with circular distance between successive offsets at most d radians within each known block of m≥2 shots. Boundaries admit arbitrary resets. Detector settings and assignments use private randomness independent of the path. All queries, including paid zero pilots, share the same additive phase law. Assume N≥m, T>0. For effective budget B write

    scalar risk scale = min(1,1/B),
    field risk scale = min(1,B^(−2β/(2β+1))+1/(Bh²)).

Use BPD1 losses and conventions. The following are minimax orders over fields or angles and all such paths.

* For d≥π/2 both risks remain of constant order even for m=N.
* For d<π/2 and any fixed m both scales hold with B=NT² cos²d. Constants may depend on m and β, uniformly in T,d,N,h.
* For d≤d₀<π/2 and (m−1)d≤C₀, both scales hold with B=NT min(1,mT), uniformly in m with constants depending on d₀,C₀ and β.

For general m and d<π/2 the paired upper bound at NT² cos²d is uniform. Thus a fixed cap strictly below a quarter turn allows consistent recovery for fixed T,h as N grows. This is a worst-case design boundary, not a discontinuity in any specified laboratory noise law.

## MVR2 · PROVED · A positive unknown multiplier

In 2k consecutive shots of phase diameter at most a<π/2 randomly choose a uniform k-subset for the same target edge and use the complement for pilots. Average CPF3 complex Z separately, multiply the target mean by the conjugate pilot mean and for analysis divide by (κV)². For ratio z the mean is z times

    r = Σ_{i≠j} cos(δ_i−δ_j) / [2k(2k−1)] ≥ cos a.

Indeed every ordered distinct pair has assignment probability k²/[2k(2k−1)]. The imaginary parts cancel. Conditional on assignment the two shot sets are independent and each normalized average has second moment ≤1+4/(kT) by bounding its mean modulus by one. The product second moment is at most (1+4/(kT))².

Average independent groups per edge. The theoretical division by the average r and (κV)² makes the estimate unbiased with variance ≤(1+4/(kT))² divided by the group count and cos²a. Neither positive factor is needed when multiplying edge averages and normalizing the product as in BPD2. Continuous random axes ensure arbitrary orientations are available. For k=1 the sharper second moment is 16/T² directly. There are at least N/6 pairs using complete blocks, proving the uniform paired upper scales by the BPD2 allocation. For m=2 and even N the scalar risk is at most min(4,128/(NT²cos²d)) by normalization. At T=560/4369, cos d=4/5 and N=100000 this bound is below 0.122 including pilots.

For bounded motion choose a strictly between d₀ and π/2. Set k to the minimum of floor(m/2), ceil(1/T) and floor((1+a/d)/2), omitting the last term at zero drift. Then (2k−1)d≤a. Since floor(x)≥x/2 for x≥1 and d≤C₀/(m−1), k is comparable to min(m,1/T) with constants as stated. There are at least N/(8k) groups. Thus the BPD2 construction gives the asserted rates. Constant offsets are allowed, so BPD3 matches them. In general this choice also gives the upper budget NT min(1,mT,T/d) up to constants for d≤d₀. Optimality in the unbounded total motion regime is open.

## MVR3 · PROVED · Cancellation against adaptive schedules

In each block independently start at uniform phase and take independent increments ±b with equal probability, b=min(d,π/2). This is a distribution on allowed predetermined paths. Use the adaptive midpoint transcript law as in BPD3. At a fixed transcript the likelihood factors have form 1+a_i cos(δ_i+θ_i−φ_i) with conditional midpoint E a_i²≤T. In expanding the product, only frequencies f_i in {−1,0,1} with sum zero survive the initial uniform average. Every nonconstant surviving term uses at least two shots. The increment immediately before the last nonzero frequency enters with coefficient ±1, multiplying that term by cos b after averaging. Other increment factors have modulus at most one. Consequently at the threshold the complete likelihood is one for any field and any adaptive policy. Uniform offsets here are a lower-bound prior. This does not claim every individual drift erases the phase.

For smaller b compare the base with alternatives j whose per-query phase differences satisfy Σ_j Δ_{ij}²≤D² at every history. Denote integrated conditional likelihoods of a block of length l≤m by L_j, base L_0. The Euclidean norm over j of a term's change in exponential phase is ≤lD by the triangle inequality. For each support the absolute Fourier coefficients before averaging sum to at most the product of its a_i. Bounding that product by any pair within the support gives

    ||(L_j−L_0)_j||₂ ≤ cos b · lD · 2^l Σ_{i<k} a_i a_k.

Conditional midpoint expectation of each a_i²a_k² is ≤T² by iterating at the later shot. Squaring with Cauchy–Schwarz gives a bound cos²b l²D² 4^l binom(l,2)² T² on the expected squared norm. Each L_j≥2^(−l) by the constant-coefficient argument of BPD3 conditional on the increments. Thus summed squared Hellinger distances are ≤C_m D² T² cos²b. The bound is uniform in the prefix entering the block. Apply the stopped likelihood comparison of BPD3 across blocks to obtain ≤5C_m N D² T² cos²b. Its scalar alternatives, sinusoid and signed tents now apply verbatim with the fixed-length budget. This argument permits adaptive choice of pilot positions, queries and passive readout. The exponential dependence of this proof on m is not an optimality claim.

## MVR4 · NO-GO · Removing assignment privacy

If drift can see the actual current query before choosing the offset, compare a zero signal and zero offsets to a scalar angle ε with offset −ε on targets and zero on pilots. For 0<ε≤min(d,1) all increments obey the cap and every conditional law agrees. For a field use a nonconstant small real phase function of range ≤ε/2 satisfying LPM1 regularity and cancel the chosen difference at every query. This also defeats predetermined public schedules even with an oblivious path. Hence the upper result relies on the assignment model. The receipt enumerates balanced allocations and terminal harmonics through length eight and evaluates rational risk bounds. Next seek a uniform converse when cumulative motion grows, without exposing the private labels.
