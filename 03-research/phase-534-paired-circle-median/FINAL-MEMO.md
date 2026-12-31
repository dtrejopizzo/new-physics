# CLOSED · A circular median below 100000 elementary phase layers

## Record check

[533-2](../phase-533-causal-phase-bank/FINAL-MEMO.md) reopens by changing the statistical experiment and scale. The uniform bank depth of 255 is unchanged. [Search limits](bibliography/). Priority OPEN. Resolution, delay, source class and estimator selected after design. The earlier harmonic bounds alone would not justify this estimator.

## PCM1 · PROVED · Resources and conditional experiment

Use [MPR1](../phase-532-multipass-reference/FINAL-MEMO.md) with d=256 and the same fresh random order of one and two uses. Take 130 pairs. Keep the conditional differential rms bound 14 given the past and R, the absolute offset bound 10⁸, reference and residual rms bounds 1 and 1/2, and order-independent nuisances. Require for **all** k=1,...,255

    |H_k(R)| ≥ 0.98(1−k/d).

This strengthens the seven-harmonic hypothesis. The previous equal-amplitude example with arbitrary linear phase plus cell errors ≤0.1 radians satisfies it by the same cosine bound. Bare density cancellation for the ideal target remains exact.

Change δ to 1/4096 and w to δ/(8d). The [MAR](../phase-530-masked-arrival/FINAL-MEMO.md) sorter uses D=2·10⁹. The CPB2 grid now uses z=exp(i 2πx/(dδ)), so all bank delay steps are four times longer. The cell centers still map to n/N turns, with the same fractional width and taper estimate. Keep CPB4 aggregate tolerances after rescaling, stripping the compensated bank delays. Each matched bank error is <25·10⁻⁶. There is no reason to assume longer physical paths automatically meet these tolerances. Round each corrected angle directly to 65536 equally spaced symbols instead of using the previous eight-bit index and seed. The paired rounding error is at most h=2π/65536. This requires a different clock resolution.

Separate independent external survival from intrinsic bank dumping. Require a slot survival flag independent of transmission through the bank, with the marginal probabilities of MPR1. Pair survival has probability s=(16/25)²(9/10). Give no vote to external erasures. On surviving pairs assign a default angle on intrinsic dump or timeout. Thus even a missing matched output is scored. If only a combined failure flag exists one can mark any dump as an erasure instead: replacing a possible ideal +1 by a zero is no worse than replacing it by −1 in the domination argument below, provided external failures never generate votes.

## PCM2 · PROVED · Whole-distribution bounds

First use ideal banks and unrounded, unwindowed angles on external survival. Denote their difference (two uses minus one) less θ by X on the circle. Conditional on the past, its density relative to uniform measure is

    1 + 2 Σ_{k=1}^{d−1} c_k cos(kX).

Indeed MAR folding gives a polynomial of degree at most d−1 for each slot. Conditional independence and random order as in MPR1 remove the imaginary parts of the difference coefficients. There is no rounding sinc or survival factor here. With m_b the MAR port displacement probabilities,

    c_k = |Σ_b m_b exp(−ikβ_b)|² E[ |H_k(R)|² cos(kδ(η₂−η₁)) | past ].

Sharpen MAR2 by integrating its arm variance against the cosine cell. The second moment is w²(1/12−1/(2π²))<w²/30, so 1−m₀≤ρ=π²/(3·64·30). Therefore

    c_k ≥ C_k=(1−2ρ)²·0.98²·(1−k/d)²·(1−(14kδ)²/2)>0.

This uses the conditional-on-R bound and the narrower comb. At the original spacing the last factor can be negative. Simply discarding negative harmonics would be invalid.

Put a=7/640−h, and let L=1−C₁. Integration gives

    Pr(|X|<a) ≥ P=(a/π)[1+2 Σ C_k sinc(ka/π)].

All sines are positive since (d−1)a<π. The [rational check](checks/median.py) takes π≤22/7 in h to shrink the interval first, then integrates over that smaller interval with the degree-six alternating lower bound for sin(y)/y. It certifies P>0.48218 and L<0.05362. Also Pr(|X|≥b)≤L/(1−cos b) for 0<b≤π by the first cosine moment.

Charge an additive probability error

    E = 2[(π/w+πd/δ+3/2)/(D−10⁸)]² + 6·25·10⁻⁶ < 0.000638

for each pair event. The first term is the union of the MAR3 window bounds. The second follows by telescoping the two matched amplitudes on the joint input as in CPB4. For a default dump angle, test either the event or its complement excluding the dump, with the other case obtained by subtraction. More generally one can mark every intrinsic dump as a bad vote and apply the bound directly to the event of a good matched vote. Thus these lower bounds also hold when good votes require no dump.

For observed difference Y in absolute coordinates define errors relative to θ by principal wrapping. Three good events are needed:

* Coarse: |Y−θ|<π/4. Probability at least 1−L/(1−0.708−h)−E > 0.815, since cos(π/4−h)≤0.708+h.
* Left: −π/2<Y−θ<7/640.
* Right: −7/640<Y−θ<π/2.

Each side probability is at least (1+P−L/(1−h))/2−E > 0.713. Indeed shrink both endpoints by h, use the even continuous ideal density and cos(π/2−h)≤h. These are separate lower bounds. A majority in the narrow central arc itself is not assumed.

## PCM3 · PROVED · Wrap-safe voting under adaptive drift

Among retained differences choose a center maximizing the count in a closed arc of radius π/4, resolving ties deterministically. If none survive, return a fixed angle. Unwrap about that center into a half-open interval of length 2π and take an ordinary median modulo 2π. If a strict coarse majority holds, the maximizing arc intersects the true open coarse arc on a sample, so its center is strictly within π/2 of θ. All points strictly within π/2 of θ now lie on the same unwrapped branch as θ. A strict majority in each side interval forces every median strictly within 7/640 of θ.

For each event count +1 for a good vote, −1 for any other surviving vote and zero for external erasure. The conditional distribution given all past pairs stochastically dominates the fixed law with probabilities sp, s(1−p), 1−s respectively, for p=0.815 or 0.713. This follows at both upper-tail cuts from the conditional good probability and fixed external survival. A uniform quantile coupling at each step (or induction on increasing terminal functions) bounds failure by the independent comparison sum being nonpositive. No independence across the three events is required.

The [receipt](experiments/median.txt) evaluates that tail by exact integer convolution of 130 copies of the polynomial s(1−p)+(1−s)z+sp z², summing degrees through 130. One coarse and two side tails sum to less than 0.002911. Thus worst success exceeds 99.7 percent within 7/640 radians under the stated conditions, at 260 two-rail attempts, 390 banks and 99450 elementary phase layers including all requested traversals on failed shots. This is an unconditional guarantee in the specified source class. It does not implement MPR2 abstention for arbitrary preparations.

## OPEN · Remaining physical costs

This is a reduction in repetitions, not in the millions of delay stages per bank. It counts coherent conditional query layers, not every spatial copy of the potential, optical component or preparation gate. Long coherence, accurate compensation, 16-bit angle records, a trusted lower bound on all source harmonics and independent flagged losses remain demanding. No experimentally realistic macroscopic verdict follows. Next test how the contrast condition can be relaxed or independently checked without spending the saved interaction budget.
