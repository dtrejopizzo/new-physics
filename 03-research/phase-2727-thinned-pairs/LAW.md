# Finite noisy four-port risk
## Record check
[Screen](bibliography/), [passive circuit](../phase-2726-passive-pairs/LAW.md), [adjacent risk](../phase-2725-adjacent-pairs/LAW.md). Reopen 2726-5 for imperfect clicks and planar attenuation.

## TP2727A · CONDITIONAL · Channels
Keep the broad SC2724 model, N=100000, and independent accepted preparations. Each single sector undergoes independent dephasing in the internal Z basis retaining known fraction g of both transverse means (random Z with probability (1−g)/2). Number sectors are unchanged. Independently each occupied output fails to click with known probability p, no false positives. No extra mode mismatch. These are instrument specifications, not inferred from the electron trials. Compare against the noiseless separate lower bound. Values below selected after inspecting bounds.

## TP2727B · PROVED · Unbiased thinning inverse
For a true click set T let w be the AP2725 weight by total count, and u the weighted two-vector output of PP2726 (zero when weight zero). For either score f use its multilinear extension of the Boolean table, evaluated at observed indicators divided by 1−p. This is implementable from the observed pattern alone. Given T, expand at the true vertex. Each nonempty S⊆T contributes

    Δ_S f(T) ∏_{j∈S}(observed_j/(1−p)−1),
    Δ_S f(T)=Σ_{J⊆S} (−1)^|J| f(T minus J).

These terms are centered and mutually orthogonal by independence. Squared norm contributions are ||Δ_S f||² times (p/(1−p))^|S|. At the observed vertex before rescaling, the correction in absolute weight is at most the sum of absolute differences times those same powers, evaluated with T replaced by the observed set.

## TP2727C · NUMERICAL · Exhaustive local bounds
For p≤1/1000 the [exact enumeration](checks/) over all 16 vertices gives conditional added weight variance ≤0.015, absolute correction ≤0.006 and added trace variance ≤0.038 for u−v w where v is the dephased conditional planar mean. Each |v_j|≤0.151 by SC2724C. The program bounds each difference coordinate by triangle inequality before squaring. All polynomial majorants increase in the odds.

## TP2727D · PROVED · Safe denominator
Let W be the latent true weight and W' its corrected sum. Divide the corrected numerator by gW' for W'≥41000, otherwise return zero. Project to the target square. Couple as PP2726E to ideal labels, charging the entire event of any empty input separately. By AP2725D with cutoff 0.42N, W<42000 has probability below 2⁻⁵⁰ in the comparison experiment. Conditional on true clicks without empties, independent weight errors are centered, bounded by 3 and have total variance ≤750. The lower tail beyond 210 has probability ≤exp(−210²/[2(750+210)])<2⁻³⁰. Indeed for centered X bounded by 3, expand the exponential and use k!≥2·3^(k−2) for k≥2 to bound log E exp(tX) by t²E X²/[2(1−t)] for 0<t<1. Apply to negative errors with t=210/(750+210). On the retained event W'≥0.995W.

## TP2727E · PROVED · Joint certificate
Condition on the input sector pattern without empties. The corrected sum of u−vw has mean zero and trace variance ≤(4+4r²/3)W+50000·0.038 by total variance, AP2725B and C above, r=1/15000. On the good event replace the denominator by its lower bound and integrate the squared numerator over all clicks, avoiding any independence assumption between the two sums. Applying AP2725D's reciprocal estimate with m=0.399+0.399²/3 bounds the scaled mean square around the conditional undephased vector on this event before projection by

    V=(1/m+8/(9·0.42·N m²))(4+4r²/3+1900/42000)/(0.995g)².

The reciprocal bound uses the full comparison sector distribution, dropping empty patterns only from a nonnegative integral. Add the conditional bias via squared Young inequality with parameter 0.007, then projection and the exceptional-event diameter. Total scaled risk is at most

    1.007V + (1007/7)Nr² + 0.18N(2⁻³⁰+2⁻⁵⁰+N·10⁻¹⁴).

For g≥0.994 this is below 9.28 by rational arithmetic, versus the broad separate lower bound 9.35.

## TP2727F · PROVED · Scope
At g=0.99 the same majorant exceeds 9.35. This does not determine a physical threshold. Neither comparison certifies the noisy thermal-only gap against 8.88. Uniform pre-interferometer loss is covered only when equivalent to independent output thinning. Uncalibrated g is not handled by dividing by a nominal value.

## TP2727G · NUMERICAL · Replay
[Control](checks/) evaluates variance bounds, tail inequalities and both endpoints as fractions. B and D–F DERIVED, priority open.
