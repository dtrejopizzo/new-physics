# CLOSED · The empty reader protects a thermal floor

## Record check

[461-1](../phase-461-thermal-optimum/FINAL-MEMO.md) and [459-1](../phase-459-spectral-tightness/FINAL-MEMO.md) reopen for occupied inputs and variable controls. [Search](bibliography/). Priority OPEN. The unequal-amplitude extension and fully occupied control were added after the matched calculation.

## OCR1 · PROVED · A bound on residual occupation

Use a two-stage minimum-action matched cascade of [TSP1](../phase-456-transfer-spectrum/FINAL-MEMO.md) with active singular amplitudes s_j≥s₀>0 below one. The source covariance S_w is any positive contraction, the reader is empty and the incoming sea is independent. Denote the combined covariance by S=S_w⊕0. Use U for the initial-register to final-field map, excluding the subsequent empty-rail release. Then

    U S U* ≤ ρ U U*,      ρ=(1−s₀)/(2−s₀)<1/2.

Indeed align bases as in TSP1. The initial-to-final register matrix is triangular, with source survival having input Gram I−diag(s_j) by matched emission and reader survival having output Gram I−diag(s_j) by matched capture. Rotate the discarded source output and the initial empty reader basis to replace both survival blocks by diag(√(1−s_j)). These rotations leave S unchanged. For mode j write e=1−s_j. Its register matrix and complementary Gram are

    M_j = [[√e,0],[s_j,√e]],    I−M_j* M_j = s_j [[e,−√e],[−√e,1]].

Thus in the field the source column equals −√e times the corresponding initial reader column. Different active indices have orthogonal column ranges. Bounding S_w by identity gives the claim, sharp for full source occupation at a smallest amplitude. Unused matched modes have zero emitted columns. The same inequality holds pointwise for rows of the Fourier transform of U′ since the column relations are constant. This is stronger than a bound on total emitted number.

## OCR2 · PROVED · Uniform occupied thermal law

Use a family with common duration, uniform UEF2 bounds and θ in [0,Θ] for any fixed finite Θ. Keep the actual complex envelope in the rotating frame and the notation of [THD1](../phase-460-thermal-deficit/FINAL-MEMO.md) and STG1. Let R be the regular output derivative of the triangular defect. For ν increasing,

    (1/2) d_ν(R) + (1/2−ρ) d_ν(U′) − o(1)
        ≤ 4π² [ν² Δ − C_θ(a)]
        ≤ d_ν(R) + d_ν(U′) + o(1).

The little-oh terms are uniform. Here the two d terms are the weighted negative-frequency tails defined in STG1, with the register columns summed in squared norm.

Proof. Use the THD2 scaled Fourier derivative formula at x<0, with input frequency y unrestricted. On |x−y|>√ν the squared diagonal contribution with absolute thermal weight is bounded by X²/√ν by monotonicity and Plancherel as in THD2. On the remaining strip the part x<−2√ν has weight at most exp(−√ν/Θ), and the integral in x at fixed shift is bounded by the shift magnitude times this exponential by telescoping. At Θ=0 that contribution vanishes. On −2√ν≤x<0 the weight factor ν²/(ν−x)² differs from one by at most 4/√ν. These estimates give uniform convergence of the pure diagonal part to 4π² C_θ(a).

The regular derivative square on y<ν/2 is O(1/ν) in absolute weighted integral, by STG1's mixed derivative estimate at cutoff ν/2 in the input variable y−ν. On y≥ν/2 its thermal multiplier f(x)−f(y) lies between 1/2−exp(−ν/(2Θ)) and one. The mixed term tends uniformly to zero by Cauchy–Schwarz on these two regions separately: on the first the regular square is small, on the second the diagonal square is small because the separation exceeds √ν for large ν. All remaining squared norms are uniformly bounded by UEF2 and the finite interval. This proves the bounds on the field term. Fourier differentiation of the register term produces the same weighted square for U′ with matrix f(x)I−S. OCR1 puts its scalar quadratic form between (1/2−ρ) and one times the unweighted row square. This proves the result without a positivity assumption on the original signed observable.

Consequently the [free-frame thermal infimum](../phase-461-thermal-optimum/FINAL-MEMO.md) is also a uniform asymptotic lower bound in this constrained matched family. The lower bound is not asserted attainable at a common slew cap. Uniform equality to the individual C_θ(a) holds exactly when the negative octaves of R and U′ both vanish uniformly, by STG2. In the pure LSC cascade this is equivalent to vanishing positive octaves of B′, even for a fully occupied source. The result concerns one freshly initialized thermal block and a field observable. The earlier reconstruction risk was a register statistic.

## OCR3 · NO-GO · Occupying both registers can reverse the correction

Take one matched smooth compact scalar transfer with s=1/10 and fill both initial registers, S=I. Modulate the envelope by exp(−iα sin(2πνt)/ν) as in [UEF3](../phase-458-uniform-edge-floor/FINAL-MEMO.md), with fixed real α. Matching and the amplitude are unchanged. For any fixed positive θ the limit of ν² Δ minus C_θ(a) is

    (α²/4) ∫_{x<0} [f(x) ∫ |K(x,y)|² dy − (1−f(x)) ‖U(x)‖²] dx,

where K,U are unshifted energy maps. Indeed the original scaled field kernel on x<0 converges strongly to the diagonal limit in the norm with weight |f(x)−f(y)| by the output derivative argument. The modulated correction surviving on that half-plane is −(α/2)K(x,y−ν), by the UEF3 expansion. Its cross term vanishes by weak translation against the fixed weighted limit (the weight is bounded and the limit is square integrable with absolute weight). Its square gives the first integral by dominated convergence after shifting y. The scaled unmodulated register restriction vanishes by the H¹ tail, and its modulated correction converges strongly there to −(α/2)U(x). This gives the second integral.

Choose real controls, so the negative output half contains half of each unshifted squared norm by conjugation symmetry. As θ tends to infinity after the carrier limit, the displayed expression tends to α²(‖K‖²_HS−‖U‖²_HS)/16. LSC4 gives the norm difference −2 log(1−s)−2(2s−s²), strictly negative by −log(1−s)≤s/(1−s). The [check](checks/) and [receipt](experiments/occupied.txt) verify the sign and complementary Gram identities. Since C_θ tends to zero, for fixed nonzero α and sufficiently large but finite θ the full limiting signed coefficient is negative. This means an increase of occupation below the threshold, not a negative count of physical holes. The reader is now populated, so the counterexample does not preserve the readout model.

## OPEN

Determine how much initial reader occupation the control tolerates and how source purity or an asymmetric unmatched transfer affects the margin. Hardware calibration, finite-temperature memory across multiple blocks and priority remain open.
