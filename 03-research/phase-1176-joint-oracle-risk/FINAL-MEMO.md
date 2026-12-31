# CLOSED · Same-budget oracle and unknown-visibility risks

## Record check

Reopen [1175-2](../phase-1175-finite-shot-curvature/FINAL-MEMO.md) using attenuation rather than the perfect-memory converse. [1174](../phase-1174-sharp-visibility-coefficient/FINAL-MEMO.md) took the sample limit first. [Checks](checks/) and [screen](bibliography/).

## JOR1176A · PROVED · Simultaneous limit

Use the full single-copy one-way vacuum class of 1175, fixed known P=p²s>0 and k=4t²=3/4. Write R for minimax squared disk risk with unknown stationary v in [1−ε,1], and O for worst over the same interval of the minimax risk with v disclosed before design. Both have N shots. For sequences with

    limsup ε √(NP) < 3√2,

both risks obey

    NPt² O, NPt² R = 1 + 4ε/3 − √(8/(NP)) + O_P(1/N).

Here O_P denotes a deterministic bound for fixed P and fixed strict margin, not stochastic order. In particular 0≤R/O−1=O_P(1/N). Along ε=c/√(NP), 0<c<3√2, the relative penalty divided by ε tends to zero. The sequential value 1/6 is therefore not uniform in interval width. This does not imply equality of the two finite risks.

## JOR1176B · PROVED · Attenuated curvature

Grant the receiver v=1−ε≥0.9. Put D=1−v², r=||x||≤1/√2, B=I−k xxᵀ/2. We claim

    Tr(B I_x B)/(Pk) ≤ 1−2D/3+(41/24)r⁴+5Dr²+5D².

Use paired rows from [1171B](../phase-1171-disk-design-constant/FINAL-MEMO.md) and mass notation of [1173B](../phase-1173-unit-visibility-rate/FINAL-MEMO.md). Write Q for transverse projection, C=I−εQ, n for Bob's axis, H=||Cn||, n'=Cn/H, y for the unit complex tail and q for tail mass share. Thus E q=1/4 and E q||Qy||²=1/6. The bit mean is H times the ideal mean m along n'. Write z=|n'·y|, k_q=4q(1−q), and ξ the signal coordinate in the corresponding real direction as in 1175C. When z=0 choose any such direction.

Retain the remainder from the proof there. The offset has modulus ≤q(1−z²), so

    1−m² ≥ z²(1−k_q ξ²) + (1−q)²(1−z²)

by q²(1−z²)+2q√k_q z r≤q²+k_q r²≤2q−q². Hence the normalized weighted contribution is at most

    L H² [1−(1−q)²(1−z²)],
    L=(k_q/k)(1−k ξ²+k²r²ξ²/4)/(1−k_q ξ²).

Indeed 1−H²m²≥1−m², and dividing the retained remainder by 1−m² only increases it. Zero derivatives contribute zero. The lost fraction relative to L is at least

    D ||Qn'||² + v²(1−q)²(1−z²)

since ||Qn'||≤||Qn||. For q≤1/2 the difference between ||Qn'||² and ||Qy||² is at most √(1−z²) by the two nonzero eigenvalues of the difference of unit projectors. Completing the square gives loss fraction ≥ D||Qy||²−D²/v².

Use L≥(k_q/k)(1−kr²) and nonnegative loss. For q≤1/2 the absolute loss is therefore at least

    4q D||Qy||² − 8|q−1/4|D − Dr² − 2D².

Indeed |4q−k_q/k|=(16/3)q|q−1/4|, k_q≤1 and 1/(kv²)≤2. For q>1/2 the displayed bound is nonpositive and remains valid. Subtract it from the [1175C](../phase-1175-finite-shot-curvature/FINAL-MEMO.md) bound on L. With h=|q−1/4| the averaged curvature slack is bounded using

    −(16/3)h² + [(16/3)r²+8D]h ≤ (4/3)r⁴+4Dr²+3D².

This proves the claim. The transverse frame moment fixes the first-order attenuation even for complex rows selected from previous observations.

## JOR1176C · PROVED · Matching terms

Use the integrated prior in 1175D with m≥2, R₂=1/[2(m+2)], R₄=R₂/(m+3). The lower bound for O becomes

    (2−kR₂/2)² / [NPk(1−2D/3+41R₄/24+5DR₂+5D²)
                    +8m(m+1)/(m−1)+6k+(9k²/4)R₂].

Take m nearest to k√(NP/32) for large N. Then R₄, DR₂ and D² are O(1/N), and the expansion in A follows from 1175D since 2D/3=4ε/3+O(1/N).

For the matching upper bound use the count estimator in 1175B with n=floor(N/2) and g₀=1−2ε/3. Its conditional variance-plus-bias bound only requires ε≤3/(√K+1) at a realized positive coincidence count K. By the strict margin choose fixed η>0 so this holds eventually for K≤(1+η)nP. The exceptional probability is exponentially small by applying Markov's inequality to exp(λK), whose mean is (1−P+P exp λ)^n (the log bound has negative derivative at λ=0). Projected loss there is ≤4. Elsewhere the same unconditional upper bound of 1175B applies after summing the nonnegative conditional constant over all counts. Expand g₀⁻² and the binomial terms, with the exception absorbed in O(1/N) after normalization. Since O≤R the sandwich proves A. The sufficient width condition is not claimed sharp.

## JOR1176D · NUMERICAL · Matched 100000-shot budget

At P=1/4, N=100000 and v∈[0.999,1], m=23 gives

    0.00020940 < O ≤ R < 0.00021001,     0 ≤ R/O−1 < 0.00288.

The ratio uses unrounded rational bounds. At this width the count condition holds for every K. See the [receipt](experiments/oracle.txt). The upper bound is not a measurement of the penalty or a proof that it is positive. It assumes trusted phase, flags and independent vacuum attenuation.

## Next decision · OPEN

Determine the crossover for wider intervals and whether a finite positive lower penalty can be certified. Independent priority, thermal effects and device implementation remain unresolved.
