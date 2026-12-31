# Individual reads versus a binary history statistic
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1951 B–D](../phase-1951-angular-threshold/LAW.md), [1950](../phase-1950-reference-transition/LAW.md), [1948](../phase-1948-calibration-price/LAW.md). Reopen 1951-2,4 by restricting the feedback channel. The noisy bit extension is post-design.

Keep the ten-label receiver, fresh signals or trusted mixed references, identity or physical reversal, l=1/15, h=1/12 and no leakage of current choices. Angle errors act only on reversal. M_N is the infimum over allowed preparation policies and estimators of worst expected squared trace distance on the real disk. The apparatus has no stateful access to a private setting via an unrecorded physical channel. At each trial its gain table and error angle are fixed before the current choices using only its permitted history and independent randomness. The active raw label probabilities for axis i, sign j have the group form b_{ij}(1+jx_i) or b_{ij}(1−j(Rθ x)_i), with the same coefficients between branches. Individual duplicates obey the same multiplicative form by the rank-one readout of 1947. Only the group lower bound l is needed. All preparations and misses count.

## HB1952A · PROVED · Raw record with sparse queries
The apparatus sees all previous uncorrected labels including misses. It can adaptively query at most k_N=o(N) distinct individual past settings and preparation types, selecting indices from what it already knows. No selection by an encoder looking at undisclosed choices. If limsup √N Θ_N≤1, then N M_N→15/4.

For the upper bound always use signals with iid fair private signs. Write r=‖x‖ and s=sin(Θ_N/2). For each trial put m=(x+Rθ x)/2 and z=(x−Rθ x)/2. On an active raw label (i,j), the conditional mean of the corrected sign given that raw label and the chosen table and angle equals

    a=m_i/(1+j z_i).

This follows by Bayes' rule since the raw label coefficient cancels. Hence |a−x_i|≤(r+r²)s/(1−rs)≤2rs/(1−s). The formula is used only for positive-probability arrivals. Conditional on apparatus random seeds, one may generate the raw label first from its marginal and postpone sampling the private bit from its posterior until it is queried or needed at the end. This is the same joint law by the chain rule: no future transition before a query uses that bit, and the policy does not adapt its signs. For each newly queried index the conditional centered corrected sign therefore has mean zero and variance at most one, even under adaptive selection. After all queries the remaining private bits are conditionally independent with their original posteriors. This argument does not condition on an arbitrary hidden history of a device that can read the controls.

Use the first L=floor(2lN−N^(2/3)) arrivals per axis and continue hypothetically on shortage as in 1948 C with no further queries. On the extended streams split the averaged estimation error into centered unqueried signs U, centered queried signs Q, and the mean offsets V from a−x_i. Selection among the first L arrivals is known when a past index is queried. By martingale orthogonality E‖Q‖²≤k_N/L². Conditional on the extended public history and query transcript, U has mean zero, so its cross terms with Q,V vanish. Summing conditional variances gives E‖U‖²≤(2−r²+O(s))/L uniformly. Also ‖V‖≤2√2 rs/(1−s). On deadline failure return the origin; the squared-risk surcharge is exponentially small in N^(1/3) by the same conditional count bound as in 1948 C.

Projection to the disk cannot increase error. Since trace distance is half Euclidean distance, four times N times the achieved risk is at most

    (2−r²)/(2l) + 2r² + o(1) ≤ 15+o(1).

The ideal uniform submodel gives the reverse bound by 1948 D even for adaptive policies. No query budget is charged to the receiver.

## HB1952B · PROVED · A deterministic one-bit encoder
Instead permit a single summary of all first-block choices and recorded labels. No individual queries are needed. Send exactly one bit at n=floor(N/2), with no timing information. The encoder can be public, fixed independently of the unknown state and the policy. For any 0<t≤1 with Θ_N≥t/√N, this suffices to force liminf N M_N>15/4. The proof also works if that bit is independently flipped with fixed probability (1−η)/2 for any 0<η≤1. The encoder has access to all past private labels, unlike the query mechanism of A.

Let C=128, ω=√N/C, r=ηt/(32C), γ=rt/(2C), and use the 1951 product prior of widths N^(−1/4) about (r,0). During the first block use the perfect uniform active response l and untouched inactive labels. With m₀ signal trials, form ŷ exactly as in 1951 B, dividing the sum of corrected y signs on signals (zero on other outcomes) by 2l m₀ when m₀≥N/4. Send

    H=sign(cos(ω ŷ)) if m₀≥N/4, otherwise H=+1,

with ties assigned +1. Let J be the received bit. Even if the receiver sees the received bit as well, the link adds no conditional score given the history. The second block ignores all earlier data other than J.

Let b be the prior probability of too few signals. On the good-count event the pilot martingale bound gives E[1_good N(ŷ−y)²]≤4/l=60, using second moment ≤2·l·n and denominator ≥lN/2. Since sign(v)u≥|u|−2|u−v|, Lipschitz continuity of cosine yields

    E[J cos(ω y)] ≥ η(E|cos(ω y)| − 2√60/C − 2b)
                  ≥ η(3/8−2b−o(1)).

Indeed |cos|≥cos² and the prior expectation of cos² tends to 1/2: after rescaling to fixed support the oscillating term has frequency 2N^(1/4)/C, and integration by parts bounds it by the integral of the absolute prior-density derivative divided by that frequency. The pilot estimate need not be independent of the signal count.

## HB1952C · PROVED · Strict information penalty
In the second block use the 1951 response with feedback variable z=J sin(ω y), angle −tz/√N and raw y gains

    l(1−j rt z/(2√N))/(1−rt/(2√N)).

The x gains stay at l. Each point in the lower-bound prior fixes two numerical table entries for z before the run, one per received bit. This is a prior on pairs of unknown state and nuisance table, not an encoder given the true y. For every pair, the same table applies to all policy choices; it can be implemented by the scalar group deletions of 1951. No current setting or preparation is disclosed.

At fixed observed history and J the derivative of z in y is ωD with D=J cos(ω y). The encoder uses no unknown parameters. In 1951 C's differentiation replace the derivative multiplier one by D. For clarity the y-label derivatives tend uniformly to j l(1−γD) and −j l(1−γD) on identity and reversal signals respectively, up to o(1), since rt/C=2γ. On a reference their magnitudes are lγ|D|+o(1). The x-axis contribution on signals is 2l/(1−r²)+o(1), cross-coordinate derivatives vanish in the limit and the miss contributes o(1). Thus, with F=1/(1−r²)+1, every second-block action has conditional Fisher trace at most

    2l(F−2γD+γ²)+o(1).

This holds even for negative D. The first-block signal and reference traces are 2lF+o(1) and zero. Summing in expectation and dividing by 2lN bounds the normalized information by

    F−bF/4−γη(3/8−2b)+γ²/2+o(1) ≤ 2−3r²+o(1).

Indeed F/4≥2γη, F≤2+2r², γη=16r² and γ²/2≤r². The prior adds only 2π²√N. The integration-by-parts inequality of 1948 B gives

    liminf N M_N ≥ 1/[2l(2−3r²)] > 15/4.

For Θ_N=1/√N the same angular allowance therefore preserves the leading constant under sparse queries but permits a strict cost with one aggregate bit. This is a lower bound on the penalty, not its exact magnitude. There is no paradox in the bit count: the two information channels are not ordered by the number of returned symbols.

## HB1952D · PROVED · Vanishing link quality
For the one-bit model with limsup √N Θ_N≤1, suppose the independent binary symmetric link has η_N→0. Then N M_N→15/4 even for an arbitrary encoder at the scheduled time. Use A's nonadaptive policy without queries. Compare to replacing J by an independent fair coin. On the entire joint history the likelihood ratio is bounded above by 1+η_N since only the one channel kernel changes. With a fair coin the apparatus has only the raw history and independent randomness, covered by A. Multiplying its risk by 1+η_N gives the result. Conversely, along a subsequence with η_N bounded below and Θ_N=1/√N, the encoder of B and the attack of C can use any common positive lower quality by further random flipping at the apparatus. Thus vanishing quality is necessary and sufficient for retaining the ideal leading constant at this angular scale in this one-link model.

## HB1952E · NUMERICAL · Scope
[Code](checks/control.py), [output](experiments/control.txt). Rational checks cover constants and score inequalities. No physical device is asserted to possess a history encoder. The angular scale, setting privacy, full-trial accounting, classical message and restricted receiver matter. Neither a general bit-capacity formula nor a universal uncertainty relation follows.
