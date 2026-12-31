# CLOSED · Calibrated two-setting readout on a positive band

## Record check

[833](../phase-833-aperture-phase-risk/FINAL-MEMO.md) APR2 bounds arbitrary classical adaptive schedules. APR3 gives one contrast. Here the two settings share one preparation and both quadratures are estimated from one combined classical transcript. [Priority limits](bibliography/). All bounds below are analytic. No fitted or simulated inputs.

## CPP1 · PROVED · A conditioned two-row response

Use the [832](../phase-832-local-aperture/FINAL-MEMO.md) compression model with centered interval, D=lΔ/(2πℏv)≤1/32 positive. Prepare the two normalized constant half-band envelopes with common phase exp(iEt₀/ℏ), t₀=2ℏ/Δ. The unknown coherent superposition has coefficients (1,exp(iθ))/sqrt(2). Set x=(cos θ,sin θ). Use a fresh +Z pointer per shot and record −Y. In each shot use just one of two pulses centered at t₀±πℏ/(2Δ) with duration τ=ℏ/(8Δ), all within [0,4ℏ/Δ]. The aperture angular generator is B_t=b(t) I tensor X with b(t)=2g sin²(πu/τ)/τ for elapsed pulse time u in [0,τ], zero elsewhere. Thus peak and peak absolute derivative are 2g/τ and 2πg/τ². Put s=gD in (0,π/4] and h=sin(2s).

Write P(z) for the projection onto the normalized constant band vector with phase exp(iEz/ℏ). Direct kernel integration gives R_t*R_t=D times the uniform spatial average of P(t−y/v) over y in I. For center t_c,

    ||P(z)−P(t_c)|| ≤ Δ |z−t_c|/(sqrt(12)ℏ).

Indeed projection distance is the sine of the vector angle (diagonalize on the two-vector span), bounded by vector distance after removing the midpoint carrier phase. Integrate the squared phase difference bound using the uniform band variance Δ²/12. Hence throughout a pulse the average differs from P(t_c) by at most

    e=(1/16+π/32)/sqrt(12) < 47/1000.

Replacing R_t*R_t by D P(t_c) changes the joint unitary by at most se by integrating the generator difference between unitary propagators. Thus each sign expectation changes by at most 2se, without a weak-pulse truncation.

The ideal unitary rotates the pointer by exp(−isX) on the bright mode and is identity on its complement. Its sign mean is h times the bright probability. Integrating each half-band gives that probability as

    sinc²(π/8) [1+cos(θ∓π/4)]/2,     sinc(z)=sin(z)/z.

The half-band centers differ by Δ/2 and each squared overlap is sinc²(π/8)/2. Thus the ideal two-row response has orthogonal rows of length h sinc²(π/8)/2. The exact means are b₀+M x for a two-vector offset and a real matrix by linearity in the density. A scalar affine perturbation bounded by 2se on the circle has linear coefficient norm at most 2se by antipodal subtraction. The matrix perturbation norm is therefore at most 2 sqrt(2) se. Consequently

    σ_min(M) ≥ h [sinc²(π/8)/2 − π sqrt(2) e/2] > 0.36 h.

Here h≥4s/π by concavity. For a rational check use π<22/7, sqrt(2)<10/7, sqrt(12)>69/20 and sinc(π/8)≥1−(22/56)²/6. This proves identifiability with unchanged signal preparation across settings. The time density may itself encode θ.

## CPP2 · PROVED · All-shot calibration and minimax order

Require independent trials, stable response and trusted preparations at x=±e₁,±e₂ (unit coordinate vectors). These are phase references. Their production accuracy and timing are assumptions. Only the response coefficients are unknown. For integer m≥1 spend 3m shots per reference per row and 4m unknown shots per row, N=32m. Estimate the offset in each row by the average of its four reference means and each matrix entry by half the corresponding antipodal difference. Write y for the two unknown sample means. If the fitted matrix has smallest singular value below h/4, report zero. Otherwise project its inverse applied to y minus the fitted offset onto the closed unit disk. The threshold uses the designed action h, not fitted contrast.

On the inversion branch the squared error is at most 16/h² times the squared residual ||y−estimated offset−estimated matrix times x||² by contraction of Euclidean projection. For each row the reference weights are 1/4±x_i/2, with summed squares 3/4. Independence and sign variance at most one bound the unconditional expected squared residual per row by 1/(4m)+(3/4)/(3m)=1/(2m). No conditioning on passing is used.

Each entry error has two-sided tail at threshold h/20 at most 2 exp(−3m h²/400). Indeed for a centered sign the log moment generating function has second derivative equal to the tilted variance ≤1 and vanishing value and slope at zero. Sum this bound for independent weighted signs with squared weight sum 1/(6m) and optimize the exponential Markov inequality. If all four errors are within threshold, the operator error is at most h/10, so inversion occurs. Fallback loss is one. Thus worst-case expected disk loss is bounded by

    16/(m h²) + 8 exp(−3m h²/400).

One may preselect zero reporting when this bound exceeds one. Since h≥4s/π and exp(−z)≤1/z for z>0, this gives order at most min(1,constant/(Ns²)). APR2 gives the matching lower order 1/(1+4Ns²) even if all N shots were unknown signals with oracle calibration. Reference shots independent of the unknown angle add zero conditional score. This comparison concerns single-electron trials and classical adaptation only.

## CPP3 · PROVED · Budget example and its price

Take m=3125, D=1/32 and g=8π. Then s=π/4, h=1. The 100000 shots include 75000 calibration and 25000 unknown shots. Risk is below 0.0053 since 16/3125=0.00512 and 8 exp(−9375/400)<0.00016 (e¹¹>50000 by the Taylor sum through order 15). This is expected squared error for the vector in the disk, not angular error or a high-probability certificate. At this point peak precompression coupling energy is 128πΔ, much larger than the admitted band width. Exact band projection is assumed even at that strength.

## OPEN

Finite calibrated order is established only in the projected ideal model. Test leakage to excluded bands and the attainable risk at peak coupling comparable with Δ. The four reference phases require a trusted source. No detector loss, sea, drift, control preparation cost beyond the stated pulse and electron budgets, or superiority over marginal time measurements is certified.
