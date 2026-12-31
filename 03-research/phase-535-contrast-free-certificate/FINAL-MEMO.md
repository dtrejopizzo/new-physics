# CLOSED · A report rule without a contrast promise

## Record check

[534-1](../phase-534-paired-circle-median/FINAL-MEMO.md) reopens for preparation uncertainty. [Search limits](bibliography/). Priority OPEN. Arc lengths, allocations and truncation selected after design. Two different decision rules are analyzed. Do not transfer availability between them.

## CFC1 · PROVED · A uniform bound on wrong reports

Keep PCM1 except that R may be any density matrix shared within a pair. Keep conditional differential rms control given R and random order. Require separately observed independent external survival flags, independent also of current nuisance and fresh emissions, with no anticipation of future flags. Condition on their whole schedule. Past-dependent preparations remain allowed since future flags are exogenous. Let n be the number of externally surviving pairs among 130. Count intrinsic dumps as a fixed default observation. The proof below uses only the paired angular records and n.

For each surviving pair the ideal unrounded difference minus θ has an even continuous circular density conditional on history, by PCM2. Its first cosine moment is nonnegative by the conditional drift bound even if H₁ vanishes. Write h=2π/65536, E=0.000638. For any event in the observed difference, enlarge by h in the ideal model for rounding and add E for the PCM2 timeout and matched bank errors. For a lower bound shrink by h and subtract E. The transmitted-block estimate applies also to default dumps by testing the complement if the event contains the default. A fixed default for the whole pair on any dump suffices.

Put a=7/640, L=1/2 in radians. Let K(n,p,α) be the smallest integer threshold for which the upper binomial tail at p is ≤α, allowing n+1. Set K=K(n,0.501,0.0024) and J=K(n,0.651,0.0002), where K on the right denotes the threshold function. For each possible center y count observed differences in the open arcs

    (y−a+h,y+L),    (y−L,y+a−h),    (y−L,y+L).

Require respectively at least K, K and J. Report any passing center or abstain if none passes. This scan is finite in effect. Counts are constant between endpoints as y varies. Test interval midpoints and break ties deterministically, since any passing endpoint also passes in a neighborhood by openness of the counted memberships.

To see why a scan needs no extra multiplicity penalty, use coordinates with θ=0. For any y in [a,π−L−h], the first arc is contained in (h,π−h). Its observed probability is bounded using the **fixed** latter arc, at most 1/2+E by symmetry after enlargement. For y in the reflected range use the second arc and negative semicircle. For all remaining false centers the third arc lies within distance 2L+h of the antipode. After enlargement the ideal probability is at most

    1/(1+cos(2L+2h))

by applying Markov to 1−cos X. Including E gives less than 0.651. Thus a false report requires one of three fixed counts to exceed or meet its threshold. Their conditional success probabilities are bounded at every retained pair, so induction on the remaining trials bounds each tail by its binomial counterpart. The union bound gives probability ≤0.005 of reporting with error at least a, uniformly in R. This does not bound the chance of error conditional on a report.

## CFC2 · PROVED · Availability on a reference family

For a concrete power test take the uniform-amplitude pure ladder with arbitrary linear phase varying by pair. Retain the full drift, routing and attenuation bounds. PCM2 with |H_k|=1−k/d, central radius a−2h and the degree-six sinc lower bound gives ideal central probability above 0.498435 (see [check](checks/arcs.py)). To bound the ideal tail beyond L−h, drop wrong routing with cost 2ρ and pay (14/(4096·0.05))² for drift larger than 0.05 radians. Conditional on correct ports the two phase errors about their common translated peak have Fejér laws. Their peaks differ by the target phase after correcting known offsets. For one such error the probability outside ±b is bounded by 2/(πdb), by integrating 1/(2πd sin²(x/2)) on the two tails and using cot(b/2)≤2/b. Take b=0.22 since 2b+0.05<L−h. The resulting ideal tail is below 0.031777.

At the true center the observed two side probabilities are therefore each above 0.732 by symmetry, shrinking the arcs for rounding and charging E. The third probability exceeds 0.967. Write T(n,k,p) for the binomial upper tail. Conditional on n, a union bound below gives availability at least

    max(0, 2 T(n,K,0.732) + T(n,J,0.967) − 2).

Averaging over n with external pair survival (16/25)²(9/10) gives availability above 0.248 and hence correct reporting above 0.243. At n=48 the required counts are 35,35,43. The [receipt](experiments/arcs.txt) is exact integer and rational arithmetic. This is a conservative lower guarantee, not an observed acceptance fraction. With diagonal R all phases induce the same records. Averaging over θ then bounds availability of any uniformly safe rule by 0.005/(1−a/π), so uniform high availability is impossible.

## CFC3 · PROVED · Weaker assumptions for the original always-report median

Separately keep the PCM3 median, and require only |H₁|≥0.98(1−1/d) plus the following single weighted inequality per pair. With b=a−h, v=14/4096 and ρ from PCM2, require

    (b/π)[1 + 2(1−2ρ)² Σ_{k=1}^{255} sinc(kb/π)(1−k²v²/2)|H_k|²] ≥ 0.48119.

All weights are positive. PCM2 bounds the ideal central mass below by this expression after conditional averaging. The first harmonic alone controls the far tails. The same coarse and side probabilities exceed 0.815 and 0.713, so PCM3 still gives failure below 0.002911 at 99450 requested elementary layers. A sufficient test is to retain the old contrast inequalities only through k=204 and drop the remaining 51 terms. This is a strict enlargement: equal amplitudes on the first 255 cells and zero on the last give |H_k|=(255−k)/255, passing the truncated test while H₂₅₅=0. The aggregate test remains an input assumption, not an estimate extracted from the observed record.

## OPEN · Limits

The selective rule removes the harmonic promise for safety only. Both rules still depend on matched preparation within pairs, independent external flags, and the modeled clock and path tolerances. Next test systematic differences between slots and whether order randomization protects against them.
