# CLOSED · Finite interaction and unbounded incident spectrum

## Record check

[560-1](../phase-560-calibrated-sector-witness/FINAL-MEMO.md) reopens with a controlled interaction replacing the ideal spectral flag. [Search limits](bibliography/README.md). Window, duration and error allocation chosen after design. No priority claim.

## FSP1 · PROVED · A continuum pointer with uniform tails

Use the one-electron energy representation with u=E−16 on the half-line E≥0, allowing arbitrary spectator multiplicity. Couple a pointer in L²([0,T],ds) with T=6·10¹¹ in graph time units. Over duration T use the joint generator u s/T, a real multiplication operator self-adjoint on the maximal domain of square integrability after multiplication. This is an interaction-picture model requiring a controllable coupling to energy, including the known carrier correction. The unitary multiplies by exp(−ius). Prepare h(s) proportional to sin⁸(πs/T), normalized in L². Measure the orthonormal Fourier basis T^(−1/2) exp(−2πins/T) with integer n, reporting u_n=2πn/T. Equivalently use the binary projection onto the accepted modes and its complement. Parseval normalizes the distribution. Tracing the electron gives an effect diagonal in u with conditional probabilities

    p_n(u)= |∫ h(s) exp(−i(u−u_n)s) ds|²/T.

This holds even for coherent leakage because the readout acts only on the pointer after a decomposable interaction. No point-spectrum eigenstate is required.

The first eight endpoint traces of h (orders zero through seven) vanish. Integration by parts eight times and Parseval give

    Σ_n |u−u_n|¹⁶ p_n(u) = ‖h⁽⁸⁾‖² ≤ (8π/T)¹⁶.

The inequality follows from the finite Fourier expansion with harmonics −4 through 4. For g=w/800, w=2⁻²³, probability of an error at least g is below 2·10⁻⁹ by the [check](checks/pointer.py), uniformly in u. This estimate includes inputs between bins and arbitrarily far from the nominal band.

## FSP2 · CONDITIONAL · Transfer to 100000 trials

Keep [CSW2](../phase-560-calibrated-sector-witness/FINAL-MEMO.md) except for its spectral flag. Accept modes within cells of full width 1.0025w, and flag all other outcomes including missing. The inner ideal width w and outer compression width 1.005w each leave a margin g to this decision boundary. Allow absolute binary probability error ≤4·10⁻⁷ for every input relative to FSP1, including losses. Write τ for the ideal tail bound and ξ for this implementation error. If the outside population is e, the actual flag probability is at least (1−τ)e−ξ. In particular one must subtract ξ even for coherent superpositions. For e≥0.000201 this exceeds 8/40000. On the ideal coherent alternative the flag probability is at most τ+ξ<5·10⁻⁷.

Otherwise √e<0.01418, so under the compressed null the direct click probability is at most (0.243+0.01418)²+0.0008 when the pilot rate is within allowance. The direct threshold stays 3550/50000. The [receipt](experiments/pointer.txt) uses the CSW3 exponential bound and the same spectral and pilot audit rule. Hence both errors stay below 0.005 under the remaining CSW assumptions. The pilot transfer hypothesis remains. No laboratory performance is inferred.

The full acceptance projection has rank at most 783220736 by counting bins in each interval using 2π>6. After inspecting the benchmark, a smaller alternative is to accept only the j=0 cells and use their enlarged projection P₀ in the proof. Any null compression on the full cells stays of coherence number at most 120 after this further projection whenever nonzero: it preserves each sector, so it cannot enlarge the occupied sector set of any pure component, and normalization commutes with taking limits at positive mass. Zero mass is covered by the outside audit. The specific alternative is fully in j=0, and the reduced acceptance rank is at most 3059456. This sacrifices power for other ladders. Each shot still requires a continuum pointer. The duration prices interaction only, excluding pointer synthesis and readout.

## FSP3 · NO-GO · Fixed finite delays

Suppose instead the complete binary response depends continuously only on finitely many phases exp(−iu t_j), with fixed real delays t_j. This includes finite coherent networks made of those delays and energy-independent mixers. Any response at an interior accepted energy recurs arbitrarily closely at unbounded energies. Indeed partition the unit m-cube into Q^m equal boxes and place the fractional vectors n(t₁,…,t_m)/(2π) for n=0,...,Q^m. A positive difference of two indices gives a simultaneous return to within 1/Q of integers. If such differences remain bounded along a subsequence, a fixed positive difference is an exact period and its multiples suffice. Otherwise take an unbounded subsequence. Continuity transfers recurrence to the response. The same holds for a translated narrow packet by uniform continuity on the compact phase torus.

Consequently high acceptance on a clean packet precludes uniform rejection of all packets outside the bounded cells. This includes incommensurate fixed delays. A finite rank projection on the continuous pointer does not contradict this obstruction because the interaction uses a continuum of delays. Random continuously distributed settings and physical prefilters require separate analysis.

## OPEN

Can a fresh random delay scale per audit shot suppress remote aliases uniformly in probability with a finite-dimensional pointer? Count classical setting precision and the effect of revealing the setting before source commitment.
