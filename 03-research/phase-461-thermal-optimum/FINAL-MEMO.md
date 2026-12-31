# CLOSED · The finite-temperature variational law

## Record check

[460-1](../phase-460-thermal-deficit/FINAL-MEMO.md) reopens for fixed action and duration. [Search](bibliography/). Priority OPEN. The polynomial approximation and hot-limit compactness argument were added after the inversion strategy.

## TOP1 · PROVED · An interval inverse with explicit remainder

Use [THD2](../phase-460-thermal-deficit/FINAL-MEMO.md) in the ordered limit with fixed envelope and then high carrier. Write I=(−R,R), D=2R. For real functions extended by zero put

    E_θ(a,a)=∫_ℝ w_θ(h)|â(h)|² dh = 8π² C_θ(a),
    w_θ(h)=2θ log cosh(h/(2θ)),   w₀(h)=|h|.

Use polarization for the bilinear form. The real Hilbert space is the set of L² functions supported on the closed interval with finite E₀. Indeed |â|≤√D‖a‖₂, so the mass at |h|<1/(4D) is at most half the squared L² norm. This gives ‖a‖₂²≤8D E₀ and completeness by weighted Fourier L² convergence. Smooth interior functions are dense: contract the support about zero by a factor tending to one, then mollify within the remaining margin. Dilation is strongly continuous in the weighted norm by approximation on the Fourier side with continuous compactly supported functions and change of variables. Mollification follows by dominated convergence.

At least half the E₀ mass is above the same frequency cutoff, by weighting low and high L² mass. The ratio w_θ(h)/|h| is the average of tanh over [0,|h|/(2θ)], hence increasing. Since tanh x≥x/(1+x) for x≥0 by exp(2x)≥1+2x, that average at z is ≥z/[2(1+z)]. Thus

    (1−q) E₀ ≤ E_θ ≤ E₀,     q=1−1/[4(1+8Dθ)] < 1.

Define the bounded positive contraction T by E₀(Ta,b)=E₀(a,b)−E_θ(a,b) using Hilbert space representation. Its norm is ≤q. From [SEP1](../phase-455-sharp-edge-price/FINAL-MEMO.md) the mass functional has E₀ representer r₀=2π√(R²−t²) on I. Therefore

    r_θ=Σ_{j≥0} T^j r₀,     m_θ=∫r_θ=E₀(r₀,r_θ).

This is a norm convergent representation of the unique solution E_θ(r_θ,b)=∫b for all b. If m_n retains terms 0 through n−1 then 0≤m_θ−m_n≤π²R² q^n/(1−q), by positivity of the powers and m₀ at zero temperature equal to π²R². The [check](checks/) and [receipt](experiments/thermal_series.txt) give sufficient dyadic truncation lengths for residual ≤10⁻⁶ times the cold mass at several Dθ. These are truncation guarantees only. They do not evaluate the operator integrals or discretization errors.

## TOP2 · PROVED · Positivity and sharpness

The inequality E_θ(|a|,|a|)≤E_θ(a,a) is essential. For even m approximate cosh z by [(1+z/m)^m+(1−z/m)^m]/2. Its constant is one and solving for the ratio of the two factors gives conjugate roots ±i m tan((2j+1)π/(2m)), 0≤j<m/2. Thus its logarithm for real z is a sum of terms log(1+z²/b²). Each term after scaling has the representation

    log(1+h²/c²)=2∫₀^∞ exp(−cs)(1−cos(hs)) ds/s

by differentiation in h and the value at zero. The corresponding Fourier energy is a positive mixture of squared translation differences by Plancherel, so absolute value contracts it. Polynomial coefficients are nonnegative and bounded by those of cosh, and the polynomials converge pointwise. Dominated convergence using w₀ proves the inequality, since absolute value also contracts E₀ by ESC4.

The unique minimizer of E_θ(v,v)−2∫v is r_θ by completing the square. Taking absolute values proves r_θ≥0. Consequently the unique relaxed minimizing intensity at mass A>0 is a*=A r_θ/m_θ. The exact formula is

    C_θ(a)=A²/(8π² m_θ) + C_θ(a−a*).

The infimum is unchanged for Lipschitz coupling amplitudes. Contract and mollify a* with nonnegative mollifiers, obtaining nonnegative smooth interior profiles. For each such profile v use v²/(v+δ) with δ decreasing to zero. Its square root v/√(v+δ) is Lipschitz. Convergence in E₀ follows from the divided difference identity, since the scalar maps on [0,∞) have derivative between zero and one and converge to the identity. Restore mass by scaling.

For any nonzero finite prescribed transfer spectrum of [TSP1](../phase-456-transfer-spectrum/FINAL-MEMO.md), set A=A₀=−2Σ log(1−s_j). The lower bound follows by monotonicity in mass. The same infimum holds with the matched cascade: add a vanishing positive multiple of (R²−t²)² inside the interval before normalizing mass so the approximating clocks are strictly increasing. Each square root remains Lipschitz by the Euclidean norm inequality. TSP2's common time change realizes each profile exactly. This proves sharpness for freely shaped modes, not the fixed electronic code.

## TOP3 · PROVED · The cold profile fails at every positive temperature

If the semicircle u were optimal, E_θ(u,·) and E₀(u,·) would both be constant multiples of the mass functional on interior tests. But

    |h|−w_θ(h)=2θ log 2−2θ log(1+exp(−|h|/θ)).

The second multiplier applied to u is smooth with bounded first derivative on the whole line, since û is bounded and the multiplier decays exponentially. Therefore the difference can be constant inside only if u has bounded derivative there, contradicted near the endpoints. Strict convexity gives strict suboptimality. Moreover the optimal coefficient is strictly decreasing with temperature by testing the previous minimizer in the hotter form.

## TOP4 · PROVED · Hot limit of the optimized value

At fixed A,D, θ times the optimal coefficient tends to 12A²/(128π⁴D³). The upper limit follows by testing the parabolic intensity from THD3. For the lower limit, θw_θ(h) increases to h²/4 since tanh z/z decreases for z>0 (differentiate, using sinh(2z)≥2z). Thus along any sequence θ→∞ the minimizers are bounded in E₀ by comparison to one fixed positive temperature and TOP1. Take a weakly convergent subsequence realizing the lower limit. Mass passes by continuity. For every fixed positive temperature the corresponding scaled quadratic energy is weakly lower semicontinuous, hence at the weak limit is bounded by the lower limit of the increasing-temperature energies. Monotone convergence gives finite H¹ energy for the zero extension and the claimed lower bound by THD3. Equality forces the parabolic weak limit. This argument concerns the optimized coefficient after taking the carrier limit, not simultaneous optimization of the finite-carrier response.

## OPEN

The operator series does not yet give certified numerical values of m_θ at intermediate temperature. Determine how much of the optimized price applies to the occupied code with fixed pulse geometry and changing controls.
