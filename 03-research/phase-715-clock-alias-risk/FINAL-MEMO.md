# CLOSED · Phase loss on a fixed update grid

## Record check

[714-1](../phase-714-filtered-dot-risk/FINAL-MEMO.md) allowed continuously timed commands. Searches for clock alias, sampled drive and piecewise linear control found the timing limitation there. [Search limits](bibliography/README.md). The uniform transition, interpolation of jets and three-pulse design were selected during analysis. No priority claim.

## CLK1 · PROVED · All-policy obstruction

Keep the full [FDR1](../phase-714-filtered-dot-risk/FINAL-MEMO.md) filled-channel phase disk, exact reset, bounded command amplitude and slope, and predictable readout drift. Fix m strictly positive known time constants (m=0 allowed), T=JΔ and positive grid interval Δ. Restrict the signed continuous command to linear interpolation on this grid with zero extension. No shifting the source, grid, templates or dot resonance between shots. The final coupling remains nonnegative. Define in fixed units

    p=m+2,    θ=LΔ,    h_L=|sin θ|+1/L.

For every fixed admissible pair of real PLM2 templates and all sufficiently large L, the worst-case squared complex reconstruction error satisfies

    R_N ≥ c min(1,L^(4p)/(N h_L²)).

This includes adaptive policies. Below we exhibit one fixed pair attaining the rate for all large L, with all shots charged. No uniformity over grid refinements or vanishing pole constants is asserted.

### Terminal expansion with a relative remainder

Let r=||c||₂. The reset outputs c belong to a fixed finite dimensional real space, the linear image of the reset command space before imposing inequalities. On each closed cell every one-sided derivative through any fixed order is bounded by a constant times r by norm equivalence (the cascaded linear ODE gives smooth cellwise extensions). The zero extension is C^m since u is continuous and each positive pole gains a derivative. Write w=c exp(−∫_t^T c²/2), extended by zero. All cellwise derivatives of w through order p+2 are likewise O(r) by the product rule, bounded r and the presence of at least one c factor or derivative. The attenuation is C^(m+1). At each knot t_n=nΔ, including the edges, write brackets for right minus left limits and set

    A_n=[w^(p−1)]_n=exp(−∫_{t_n}^T c²/2) [u']_n / ∏ τ_i,
    B_n=[w^p]_n.

The first identity follows by differentiating the cascade equation once on each cell. Lower derivatives are continuous. Empty products are one. For j=f,g, let b_j=∫ w(t)j(t)exp(iLt)dt. Integration by parts on each cell gives

    (−iL)^p b_j =
       Σ_n exp(inθ) { A_n j(t_n)
       + i [B_n j(t_n)+p A_n j'(t_n)]/L } + O(r/L²).

Indeed the first jumps occur at derivative p−1. After the next jump, integrating the remaining cell integrals one further time bounds both boundary and integral errors by the claimed order. All coefficients are real. Thus |b_j|≤C r L^(−p) and

    |Im(b_f conjugate(b_g))| ≤ C r² L^(−2p) h_L,

since |sin((n−k)θ)|≤|n−k| |sin θ|. No choice of tiny commands escapes this relative estimate.

Fix any allowed constant slope η and zero intercept. With q=||w||²≥exp(−TA²)r², click probabilities are at least ηq/2 and complements at least 1−η. The on probability difference for z=±it is bounded by 2ηt times the last imaginary bound. Identical deterministic blanks or zero commands contribute nothing. Hence the Bernoulli KL bound of FDR1 and bounded r give total divergence ≤C N t² L^(−4p) h_L², including feedback. Choosing t a small constant times min(1,L^(2p)/(√N h_L)) and applying Pinsker and nearest testing as in SNT2 proves the claim. The hard alternatives have identical time and energy marginals.

## CLK2 · PROVED · Sharp crossover for one fixed continuum source

Assume J≥3(m+3)+1. Construct a positive triangular hat H on [0,2Δ] peaking at Δ. Convolve it with each kernel

    k_i(t)=exp(−t/τ_i) 1_(0,Δ)(t)/τ_i.

Take the resulting c times a fixed small positive scale. Its exact command is the same scaled H acted on by the product of (identity − exp(−Δ/τ_i) delay_Δ), since (1+τ_i ∂)k_i equals the corresponding difference of point masses. Intermediate stages replace the appropriate difference operators by the truncated convolutions. They all reset, have support in [0,(m+2)Δ], and scaling enforces A,S. The first two slope jumps of the command are proportional to 1 and −2−Σ exp(−Δ/τ_i), both nonzero. Consequently the first two A coefficients are nonzero. Use three separate settings translating this pulse to grid indices 1, 1+(m+3), 1+2(m+3). Supports including boundary knots are disjoint.

Specify real template values and derivatives at the knots of these supports before normalization. All unspecified jets vanish.

- Pulse one has f=g=1 at its first knot.
- Pulse two has f=1 and g'=1 at its first knot, with g=0 there.
- Pulse three has f=1 at its first knot and g=1 at its second.

These are exact constraints on fixed positive times. In each of two disjoint open positive frequency intervals inside (0,W), use real smooth compact spectral functions extended evenly to negative frequencies. The evaluation and derivative functionals on each such space are independent. Otherwise a linear combination of cos(ωt_n) and ω sin(ωt_n) vanishes throughout the interval, hence everywhere by analyticity. At imaginary ω of increasing modulus the largest positive time dominates, forcing both its linear and constant exponential coefficients to vanish. Induction exhausts all times. Finite-dimensional surjectivity follows by duality. Normalize f,g separately. Their spectra are disjoint, and all cross rows below acquire the same positive factor. Modulation by L>W gives the required positive energy family without changing the envelopes. The construction is existential and may have poor constants.

Write each exact scaled real response row as

    L^(2p) (Re(b_f conjugate(b_g)), −Im(b_f conjugate(b_g))).

Up to the common normalization factor, the expansion gives the following rows, with A₀,A₁ now denoting the first two pulse coefficients relative to its start.

    (A₀²,0) + O(L⁻²)
    (0,p A₀²/L) + O(L⁻²)
    A₀ A₁ (cos θ,sin θ) + O(L⁻¹).

In the first row the equal first jets cancel the imaginary correction. The first two rows give a determinant bounded below in magnitude by a constant times 1/L. Rows one and three give a determinant of magnitude at least c'|sin θ|−C'/L. Taking the larger yields ≥c'' h_L by splitting at |sin θ|=2C'/(c'L) with C'>0. Row norms are bounded, so the full matrix has least singular value at least a constant times h_L.

Use eight equiprobable private arms, the three on/off pairs and two blank references as in FDR1, using pulse one as the nonzero blank reference (duplicate labels allowed). Score each pair by eight times signed clicks, with the additional factor 2/q_ref for the reference. Conditional expectations are the current slope times each excess and the slope itself. Bounded scores give mean squared deviations O(1/N) from the realized average slope times those excesses and from the average slope respectively by martingale orthogonality. Divide by the clipped slope estimate as in FDR1. Multiply by L^(2p), subtract the exact scaled diagonal, apply the exact matrix pseudoinverse and project onto the disk. The squared risk is O(L^(4p)/(N h_L²)) and at most four. This matches CLK1 including drift. The arm choice precedes preparation but follows the nuisance choice. No unknown timing or pulse calibration is included.

## Consequences and limits

At fixed accuracy a single positive pole costs order L^12 away from locking and L^14 at LΔ in π times the integers for this family. The extra two powers reflect loss of the imaginary cross component. They remain with a perfect intercept because the fixed finite command space keeps the sea noise comparable to squared drive norm. These results do not price arbitrary waveform generators or prove a universal ceiling. Test whether preprogrammed alternative clock origins or spacings remove the locking penalty using identical templates and a shared time reference.
