# CLOSED · A limit on useful redundancy under a common clock

## Record check

[1092](../phase-1092-clock-energy-separation/FINAL-MEMO.md) separates mean and peak energy for one clock. [1089](../phase-1089-feedback-energy-price/FINAL-MEMO.md) treats isolated pinching. The joint problem needs a stronger converse and a tunable code. [Search](bibliography/) incomplete. [Checks](checks/) are finite controls. Priority OPEN.

## MCL1 · PROVED · Threshold and price

Keep the one-wait model of [1088 FDT1](../phase-1088-feedback-dephasing-threshold/FINAL-MEMO.md), δ→0, M=ceil(nδ²)→∞. Write L=log(1/δ), X centered Gaussian of standard deviation σ=b L^(−3/2) for a fixed sufficiently small b>0. The waiting phase on j is −j²X plus an independent centered Gaussian of variance λ, independent across levels and of X. Exactly the same channel is obtained with clock noise followed by unflagged rank-one pinching with probability p=1−exp(−λ), by evaluating the off-diagonal characteristic functions. No other coherent memory or clock sample is available.

Gain at least a fixed positive fraction of δ is possible iff

    p = O(δ L^(3/4)).

Within this regime the necessary and sufficient order of mean energy in ground units is max(1,(p/δ)²). Simultaneously one may use a peak cutoff O(L²) in the same units, optimal by CES2. Constants in sufficiency may depend on the bounded ratio in the criterion. Mean energy means the pre-wait prior average, unchanged by the noise.

## MCL2 · PROVED · Converse even at unlimited energy

Removing either commuting channel cannot reduce optimal performance: simulate the removed one by private random phases, preserving level populations. Therefore FEP3 and CES2 still give mean and peak necessities. For the joint obstruction let K_ij=exp(−σ²(i²−j²)²/2). Its row sums are at most C(1+σ^(−1/2)), by |i²−j²|≥|i−j|² and integral comparison with exp(−σ²x⁴/2). The mixed kernel K'=(1−p)K+pI has the same bound, also on squared row sums since its entries lie in [0,1].

In [1091 CCT3](../phase-1091-common-clock-threshold/FINAL-MEMO.md) the squared row sum bounds the squared action of the moment error on the head columns divided by the pointer mismatch l and squared Lipschitz constant. Use the row sum directly instead of squaring an operator norm. Explicitly, sum the bound

    ||Σ_i K'_ji Y_ji||² ≤ (Σ_i |K'_ji|²) Σ_i ||Y_ji||²

over rows and branches, with Y_ji the unattenuated moment deviation block applied to row i of the head map. The sum of the last squared norms is at most Lip(f)² l by FDT1. The pinching component charges p l/4. Pair with the tail maps and optimize over l to bound gain for p>0 by

    C [δ² + δ/√M + δ²(1+σ^(−1/2))/p].

This proves the condition. Although arbitrary high modes are allowed, large absolute gaps suppress their usefulness.

## MCL3 · PROVED · Broadening while retaining the clock overlaps

Choose N=ceil(C₀ L) and integer 1≤W≤L^(3/4). On the signed integers convolve the centered normalized binomial of CES3 (order 2N) with the uniform probability on −W,...,W, obtaining a_j. Set w_j=a_j sinc(π j/(72W))^4. Use the same four disjoint positive classes j≡±l mod 9, l=1,...,4. In each class use square-root amplitudes with probabilities π_lj=w_j/Z_l normalized on that class.

Here are uniform estimates, with absolute constants for N sufficiently large:

    max_j π_lj ≤ C/W,    Σ_j j² π_lj ≤ C W².

Indeed a_j≤min(1/(2W+1),C/√N) by the central binomial estimate (also obtained by integrating cos(x/2)^(2N) and bounding by a Gaussian). For |j|≤W the convolution interval contains at least the first min(W,floor √N) nonnegative indices or their reflections. On these indices the centered binomial probabilities are ≥c/√N: the central mass has this lower bound by Chebyshev and unimodality, and the ratio to it is a product of (N−i+1)/(N+i) bounded below by a constant through √N by summing logarithms. Thus a_j≥c/max(W,√N). For W<9 the fixed representatives 1 through 4 satisfy the same estimate by the same product bound. The sinc factor is bounded below on these representatives and on |j|≤W. Counting representatives gives Z_l≥cW/max(W,√N). The two estimates follow by summing the envelope C min(1,(W/j)^4)/W.

For |x|≤a/N with a sufficiently small absolute constant the overlaps f_l(x)=Σ_j π_lj exp(−ij²x) agree up to exp(−c₁ N). To check uniformity in W, the unfiltered generating function in CES3 is now multiplied by the uniform characteristic polynomial, of modulus at most exp(ρ W) on the radius-ρ disks there. Since W=o(N), exponential decay persists on all disks. The extra sinc shifts are no larger than before. The Taylor remainder uses j≤N+W≤2N and is at most (4ea)^N. The same fourth-power sinc averaging and ninth-root filter then apply, with only polynomial normalization cost. Consequently the mean absolute differences between the f_l(X) are o(δ²), first choosing C₀ large, then b small enough that the Gaussian probability outside this interval is o(δ²).

## MCL4 · PROVED · Deterministic return

Encode the four tetrahedral pointer states of FEP2 into those four classes. Project at return onto the original four code vectors. On success decode and perform the sign rotation with angle β of FDT2. On failure report the class without rotation. For the clock branch the successful logical amplitude at offset X is diagonal with entries f_l(X). Replacing all by f_1(X) changes the averaged successful output in trace norm by o(δ²), even with a reference, by expanding the two products and using contractivity of the diagonal matrices. Failure effects are diagonal in the same logical basis with weights 1−|f_l(X)|² by disjoint supports, so the replacement error has the same order there.

The resulting scalar success probability s=E|f_1(X)|² stays bounded below: |1−f_1(x)|≤C W² |x| and σ W²≤b. Take b sufficiently small. Failure is the ordinary tetrahedral report. Its head attains baseline; its cross payoff is zero by the initial phase choice of FEP2 (no correction on failure and identity phase π/2). Successful readout supplies at least c₂ s δ β for 0<β≤1 apart from O(δ²) terms.

For the independently pinched component the class is preserved. Its pass probability conditional on class l is Σ_j π_lj²≤C/W. Upon passing it is a definite pointer, so the extra head loss is at most 12β² times that probability by FDT2. Any cross effect of the pinched component costs at most O(pδ)=o(δ) by trace norm. Tail costs remain O(δ²). Thus

    gain ≥ c₃ δ β − C p β²/W − o(δ).

Take W=max(1,min(ceil(p/δ),floor(L^(3/4)))). In the claimed regime p/W=O(δ), so a sufficiently small fixed β works. The code states have disjoint supports, hence the MCL3 mean bound applies to every encoded superposition. Every branch gives a report.

## Limits and next decision

The tolerance ceiling and energy price are for independent equal-variance faults on top of a shared Gaussian time shift. They do not establish the same frontier for an interaction with an electron bath or a finite-bandwidth encoder. Next test how time-local bounded controls can prepare the required residue populations and phases. No experimental or priority claim follows.
