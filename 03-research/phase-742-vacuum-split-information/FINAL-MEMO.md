# CLOSED · Two simultaneous vacuum-split counters retain the local ceiling

## Record check

[741-1](../phase-741-adaptive-information/FINAL-MEMO.md) leaves additional counters open. The splitter here acts before the filters, with a vacuum second input and constant mixing during an aperture. Both records are retained. [Search limits](bibliography/README.md), [rational check](checks/split.py), [receipt](experiments/split.txt). The partition and slack thresholds were chosen after inspecting scalar envelopes. No novelty claim.

## VSI1 · PROVED · Joint law with one excess electron

Keep the pure filled negative-frequency line and one independent excess electron with the [LCD1](../phase-720-low-carrier-disk/FINAL-MEMO.md) disk density on positive frequencies. Restrict the whole-line fields to the same aperture. A constant lossless splitter sends fractions a₁,a₂ of this input to two arms, a₁+a₂=1. The unused input is empty. Each branch uses its own rested [740](../phase-740-trine-response/FINAL-MEMO.md) filter and arbitrary phase. Charge one preparation, two filters and two independent noisy bit reads per trial. Grant free reconfiguration between trials and all previous outcomes. There is no coherent memory, second injection, within-shot feedback or recombination.

Use the two unsplit capture kernels as test vectors in the same input field. Let S and R be the two positive matrices of the compressed sea and excess covariance on these vectors, absorbing constant port phases. Kernels need not be orthogonal on the input. The output modes are canonical on the two separate arms with their vacuum dilations. Write s_i=S_ii, p_i=s_i+R_ii and b_i=∂_y p_i. Before splitting factors and loss, the joint coefficient is

    D = det(S+R) − det R.

Indeed for each pure orbital in a spectral decomposition of the excess density the occupied sea plus orbital is a Slater state. Its two-count moment is the two-by-two determinant: expanding the two annihilations in an occupied orthonormal basis sums squared antisymmetric two-column minors, equal to the Gram determinant by expansion and convergence in squared norm. Equivalently use the filled quasifree determinant rule on this finite restriction. The pure excess block has rank at most one, leaving det S plus the mixed term tr(adj(S)R), linear in the excess density. Averaging gives the stated subtraction even when R has rank two. Vacuum components do not enter the normally ordered moment.

For w_i=s_i/p_i one has

    0 ≤ D ≤ p₁p₂ min(1,(√w₁+√w₂)²).

The first upper bound drops det R and the squared off-diagonal. For the second expand D and bound the mixed off-diagonal by 2√(s₁s₂R₁₁R₂₂). Use s₁s₂+s₁R₂₂+s₂R₁₁≤s₁p₂+s₂p₁. If a marginal is zero its count vanishes and the other arm alone suffices.

## VSI2 · PROVED · Coincidence score paid by marginal slack

At the AIF2 operating point x=0,y=−t take its common tangent dy=1, dx=dd=0, dη=−αη with α=.044. Simulate each readout by independent thinning with retention λ=η/(1−d)≤1 followed by an independent forced click with probability d. Drop the latter processing for an upper bound along this tangent. Put m_i=λa_i p_i and J=λ²a₁a₂D. The four probabilities are J, m₁−J, m₂−J, 1−m₁−m₂+J. Let

    g_i=b_i/p_i−α,    k=(∂_y D)/D−2α.

These are the logarithmic derivatives of m_i and J. When J vanishes its affine nonnegative coefficient is locally zero along y and we omit it. In the following P=.105, U=.016874 and B=.01577. By 740 and affine positivity on the diameter,

    |g_i|≤G(p_i)=min(1.063,U/p_i+α),     |k|≤K=1.02.

In detail, a nonnegative affine function on [−1,1] has log derivative between −1/(1+t) and 1/(1−t) at −t. The same argument applies to D by VSI1.

Define F_i=p_i g_i²/(1−p_i), L_i=B−F_i. The [AIF1](../phase-741-adaptive-information/FINAL-MEMO.md) normalized bound applies to any p between tr C/2−tb and P, including the excess probability p_i−s_i alone (C here is the real overlap Gram of AIF1). Use the exact identity

    F_i = (b_i²/p_i − 2αb_i + α²p_i)/(1−p_i).

For p₀=p_i−s_i, writing F₀ for the excess value, this implies

    (1−p_i)F_i = (1−w_i)(1−p₀)F₀ − 2αb_i w_i + α² p_i (2w_i−w_i²).

Consequently (1−p_i)L_i≥w_i[B(1−2P)−2αU−2α²P]>.0105 w_i for w_i positive, with nonnegative slack at zero. This uses (1−p_i)−(1−w_i)(1−p₀)=w_i(1−p_i−p₀). If p₀=0 take F₀=0 since then b_i=0. The exact subtraction avoids a spurious stronger slack from treating the failure denominator as fixed when adding sea mass.

### Four-outcome information

Start with Σm_i g_i². Replacing each term by its exclusive single-click contribution and including coincidence information changes this sum by exactly

    J [ Σ (g_i−k)²/(1−J/m_i) − k² ].

This follows by expanding (m_i g_i−Jk)²/(m_i−J). The bracket is convex in k, so use the worse of ±K and J/m_i≤P. For the empty outcome put A=Σm_i g_i and m=Σm_i. Its contribution is at most

    A²/(1−m) + J(2|A|K+JK²)/(1−P).

Here |A|≤U+αP and J≤P²/4. The last coefficient is below .06. By Cauchy–Schwarz with weights λa_i and an extra zero component of weight 1−λ, A²/(1−m)≤Σ λa_i (p_i g_i)²/(1−p_i). Together the joint information is at most

    λ Σ a_i F_i + J C,
    C = [(G(p₁)+K)²+(G(p₂)+K)²]/(1−P) − K² + .06.

### Uniform scalar certificate

For every pair of marginals the rational check proves at least one of

    p₁p₂ C ≤ .0105,      p₁p₂ C ≤ (√L₁+√L₂)².

It covers (0,P] by 210 bins of width .0005, testing all 22155 unordered pairs including diagonals. Use the left endpoint for decreasing G with finite cap at zero, right endpoints for probabilities and L_i≥max(0,B−p_i G(p_i)²/(1−p_i)) with the same outward choices. For the second test first subtract the two lower slacks and square only if positive. The first test alone covers 13985 pairs. No numerical integration enters beyond the imported bounds of 740 and 741.

In the first case VSI1 gives JC≤λ²a₁a₂·.0105(√w₁+√w₂)². In the second case use JC≤λ²a₁a₂(√L₁+√L₂)². Both are at most λΣa_i L_i because a₁a₂(√x₁+√x₂)²≤a₁x₁+a₂x₂ by the square (a₁√x₁−a₂√x₂)². This proves the bound λB for the joint record. A zero splitter weight reduces to the one-arm bound.

## VSI3 · NO-GO · Static vacuum splitting cannot close the local gap

The above direction is shared across histories. By conditional score orthogonality the efficient information for 100000 preparations is bounded by 100000ηB/.999<1579η even with both records, private randomization, both filters freely reprogrammed and a different constant splitter on every trial. Use the same ambient score convention as AIF1. The [paid ideal comparison](../phase-741-adaptive-information/FINAL-MEMO.md) exceeds 1610η. The conclusion concerns local information at the specified disk point. It neither rules out improvement over a particular one-counter circuit nor treats global minimax risk.

A constant vacuum splitter with no return path is crucial. A time-dependent router has no common scalar weights a_i: each filter can receive a different temporal portion without that scalar penalty. Next test causal routing at fixed input count with explicit switching speed. No hardware, universal ceiling or novelty claim.
