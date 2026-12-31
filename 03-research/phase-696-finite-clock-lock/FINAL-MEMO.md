# CLOSED · A fixed menu obstruction and a two-bin adaptive remedy

## Record check

[695-1](../phase-695-band-phase-slope/FINAL-MEMO.md) permits finite bins and drift. [Search](bibliography/README.md). The edge bins, constants and two-stream allocation were chosen during analysis. [Exact arithmetic](checks/lock.py) and [receipt](experiments/lock.txt) verify constants only.

## FCL1 · NO-GO · Exact local fibres for fixed finite ramps

Keep the positive-band model of BPS1. Write u=Af for the Fourier transform restricted to I, w=|u|², and take perfect contrast on each active time bin. Resolve only a finite partition of I into positive-measure cells, including any unused region if desired. An analyzer may subtract any ramp λt from a fixed finite list and any constant angle, even adaptively. No within-cell time output survives. We allow the full complex fringe in each cell, which dominates every equatorial sign measurement of this form. With effective phase θ and frequency ω the data depend only on

    ∫_cell w,    ∫_cell w exp(i[θ+(ω−λ)t])    for each λ.

Other than misses, there is no additional readout. Take distinct λ and exclude the finitely many ω equal to a ramp or a midpoint of two ramps. At any normalized f vanishing on a nonempty open subband of B, every sufficiently small simultaneous change of θ and ω can be exactly hidden by another normalized envelope in B.

Indeed take the real mass, cosine and sine weight functions g_j in this display. They are linearly independent on I: on each cell a vanishing exponential polynomial vanishes identically by analyticity, and differentiation at zero gives the invertible Vandermonde system for the distinct frequencies including zero. The moment derivative along h is 2 Re⟨h,A* g_j Af⟩. A real dependence on the unit-sphere tangent would give A* g Af = c f for a real combination g and real c. The left side is entire in frequency because of finite I. It vanishes on the omitted subband and hence everywhere. Fourier injectivity gives g Af=0, forcing g=0 almost everywhere by analyticity of Af and nonzero f. Thus the derivative is onto. Pick finitely many tangent directions mapping to the coordinate vectors, normalize their affine perturbation of f, and use the real finite-dimensional implicit function theorem with θ and ω as free parameters. The resulting path stays in the original band. The omitted subband is needed only at the base point.

The two laws agree at every history by induction, including an independent unchanged reference. The efficient scores vanish along these compensating paths at regular points. Taking two distinct frequencies on the fibre gives maximum squared risk at least one quarter their squared separation for every sample size by averaging the two losses. The separation depends on the menu. This gives no uniform lower bound as menus grow. In particular finer but fixed binning does not restore the fivefold guarantee of 695 for the unrestricted envelope class. No claim covers arbitrary analog processing before binning.

## FCL2 · PROVED · Two recorded bins with feedback

Assume fresh copies, the same band and ideal sign analyzer. Use the two bins s=±1 with s t/L in [1/2,1]. Record everything else as a miss. Require each bin to have unconditional probability at least .30. This is additional source information. It is feasible for sufficiently large finite WL even with a spectral gap inside B: choose a normalized time function supported in the two bins with equal masses, truncate its Fourier transform to a growing symmetric interval, renormalize and translate that interval into the interior of a sufficiently wide positive band. Plancherel convergence gives the required strict inequalities before modulation, which preserves density. Small shifts of the second rail stay positive as in BPS1. Thus FCL1 also applies inside this high-capture class at generic parameters.

Let β=(θ,Lω) lie in the known box [−1/4,1/4]² after a known coarse reference. Use x=(1,t/L), y_s=(1,3s/4). For current estimate z in the box set the analyzer angle to z·x+π/2 during the aperture. This needs a physical phase ramp within a bin even though the recorded time is coarse. The sign Y has conditional mean sin((β−z)·x). Define G=Y y_s on a click and zero on a miss. With e=β−z, |e·x|≤1, so sin(e·x)=k(e·x) with multiplier k between 5/6 and one by the alternating series. Put a=e·y_s and b=e·(x−y_s). Then

    k a(a+b) ≥ (3/4)(5/6) a² − b²,      |b|≤||e||/4.

This follows from (a/2+b)²≥0. Integrating, the two bin masses contribute at least .30 times the sum of the two a² values, which is 2(e₁²+9e₂²/16) before multiplication by .30. Hence e·E G≥(19/128)||e||²≥μ||e||² with μ=1/8, and ||G||²≤25/16. No envelope estimation enters the update.

Start z₀=0. At shot n≥1 project z_{n−1}+G/[μ(n+1)] onto the box by coordinate clipping. Projection cannot increase distance to β. The mean squared error R_n satisfies

    R_n ≤ (1−2/(n+1)) R_{n−1} + 100/(n+1)² ≤ 100/(n+1).

The last inequality follows by induction from R₀≤1/8 and (n−1)/n+1/(n+1)≤1. The menu at any finite horizon is finite because the observation alphabet is finite, but its allowed slopes grow with the horizon. This reconciles the risk bound with FCL1.

## FCL3 · PROVED · Calibration cost and rate converse

Suppose a common unknown affine phase drift adds vector d to the signal parameter β_sig. With signal alone only β_sig+d enters, so shifting these two terms oppositely preserves every adaptive law. Use a trusted zero-parameter reference with the same drift. Require β_sig+d and d each in the lock box and both inputs to meet the bin floors. Their envelopes may differ. Alternate independent fresh copies and maintain separate recursions. Subtract estimates after 50000 shots per stream. By ||a−b||²≤2||a||²+2||b||² the joint squared error in normalized coordinates is at most 400/50001 in expectation. Thus the root mean square energy-shift error is below .09 ℏ/L with 100000 emissions including misses and reference. This is a local range guarantee. The prior localization, reference preparation, stable drift and analog ramp accuracy are assumed.

The inverse-shot rate cannot be improved uniformly for this time-first sign experiment. Fix the same admissible f, zero drift and two slopes in normalized units separated by h=1/(2 sqrt(N)) symmetrically about zero. For a common history, analyzer choices have the same conditional rule. At fixed time the two rail states have overlap modulus at least cos(h/2)≥1−h²/8. For every POVM the sum of square roots of paired probabilities dominates this overlap by Cauchy–Schwarz on each effect and the triangle inequality. Integrating time and discarding fine labels cannot decrease this affinity. Misses and reference shots obey the same lower bound. Iteration over histories gives affinity at least (1−h²/8)^N≥31/32. Total variation is at most sqrt(1−(31/32)²)<1/4 by factoring density differences through square roots and applying Cauchy–Schwarz. A nearest-parameter decoder errs with average probability at least (1−TV)/2 and each error costs at least h²/4. Thus worst normalized slope risk is at least 3/(128N). This matches the rate, not the constants.

## OPEN

Bound the menu size, phase precision, rise time and slope slew needed for this recursion. Test the sparse-capture regime of BPS3 separately. The high-capture design does not establish a fivefold gain after binning. Time-dependent drift beyond a common stable affine phase, filled-sea noise and many-body readout remain unresolved.
