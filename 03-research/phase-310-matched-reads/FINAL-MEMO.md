# CLOSED · Matching reads reverses the fixed-pair comparison

## Record check

[309-1](../phase-309-binary-aperture/FINAL-MEMO.md) reopens with two physical reads before encoding. Use [JSL1–2](../phase-307-joint-slope/FINAL-MEMO.md) for the slope family, packet plane and integrated score inequality. [Search](bibliography/). Priority OPEN. This is an explicit narrower noise experiment than JSL3.

## MPR1 · PROVED · Exact immediate experiment at known flip .1

Allow any four-outcome POVM on one aperture copy with outputs labelled by two bits. Each label bit independently flips with probability .1 before an immediate one-bit classical encoder. There is no intermediate feedback between flips. Conditional on public history, any deterministic encoder is a truth table. For each ideal word let q be its probability of transmitting one. The effective event operator is the sum of the four effects weighted by q. Hence it is lI+(u−l)E for some effect E and the minimum and maximum weights l,u. Conversely every such E is realizable by assigning its two outcomes to minimizing and maximizing words.

[Enumeration](checks/matched.py) gives nonconstant ranges [.01,.81], [.19,.99], [.10,.90], [.18,.82]. The first is realized by duplicating a binary outcome into 00 or 11 and taking AND. The second follows by complementing input and output. The third is the equal mixture of the first two with the same E. The fourth is a contraction toward 1/2 of the third. Thus with independent randomization, arbitrary immediate one-bit experiments in this model reduce exactly to duplicated binary effects, AND and classical processing. This simulation uses a known channel and does not assert optimality of a particular effect. It also works sequentially when choices use past public reports only.

## MPR2 · PROVED · Lower bound even with both raw outputs retained

Use the balanced bright pair of JSL1, ignoring the third port, with any split r in [0,1] chosen adaptively per copy. Grant the estimator the entire raw pair on every copy and known symmetric independent flips .1. This includes internal memory, joint classical processing and the EBT2 encoder. It does not include unbalanced mixing or arbitrary new packet planes.

Write S=a+rb, w=.64 r c², k=√w, d=.09+.32 S−.64 r ab. The two discordant probabilities are d+wθ²±kθ by EBT3. Put x=d+wθ². Their summed Fisher contribution is

    [2x(w+4w²θ²)−8w²θ²]/(x²−wθ²)
    ≤ 2(w+w²)/[d(1−w/(4d²))].

The two concordant derivatives each have magnitude at most w. The 11 probability is at least .01 and the 00 probability is at least 1−.2−.8S>.5, so their combined contribution is ≤102w². For an upper bound insert c²≤M from JSL2 and r≤1. The lower bound on d uses a≥A(1−.08/3)/(2π) from C≥1−.04u² in DMO1, and the JSL1 upper bounds on ab. Conditional scores add in second moment even for adaptive splits. The cos² prior on [−.5,.5] therefore yields worst MSE above .001164 at 100000 slots. Independent calibration data cannot increase information when the channel is given.

## MPR3 · CONDITIONAL · A two-read rival without inter-copy memory

Assume a common fixed unknown symmetric flip probability ε in [.09,.10], independent across reads and slots. Take the normalized modes

    e/2 ± i√3 o/2

on alternating independent copies. Their probabilities are P±sθ, where P=(a+3b)/4 and s=√3 c/2. Duplicate the true occupation bit before noise and transmit the AND of the two noisy reads. The exact report probabilities are ε²+(1−2ε)(P±sθ). Use 50000 slots per sign, no calibration slots. Divide the difference of empirical means by 2·.81s and clip to the allowed interval. Before clipping the absolute bias is ≤1/162. The mean of the two probabilities is at most .01+.8P because ε>P throughout. By concavity of Bernoulli variance the estimator variance is bounded by q(1−q)/(100000·.81²s²) with q=.01+.8P. The [rational receipt](experiments/matched.txt) uses an upper P and the JSL1 lower c to give MSE below .001083 including squared bias.

This is a reduction exceeding 6.9 percent relative to the MPR2 lower bound, with two noisy reads per slot and at most one transmitted bit per slot. Even the full raw balanced pair cannot meet this bound on its worst-case risk. The comparison is of worst risks on the fixed symmetric channel family, since .1 is a member. It does not cover offset drift or general correlated readout errors. The choice of tilt and nominal gain was made for this comparison, without a global optimality claim.

## MPR4 · NO-GO · Duplication is not a free passive operation

The duplicated labels are classical alternatives, not copies of an unknown quantum state. One number-preserving dilation uses an ancillary electron in a reference rail and an empty target rail. Conditional on the chosen mode being occupied, swap the ancillary rails. Reading the mode and target gives the desired true bits. This controlled operation requires a resource beyond a passive one-body rotation. A detector could alternatively fan out an ideal pointer before independent electronics noise, if such a pointer exists.

Indeed compare test inputs differing only in the chosen occupation, with fixed independent ancillary occupations. Their one-body covariance difference is a rank-one projection. A passive unitary and compression to any two counted rails increase their summed mean count by at most one, whereas exact 00 versus 11 requires two. This rules out the stated dilation using passive mixing alone, not all alternative passive receivers.

## OPEN

Optimize two arbitrary orthogonal passive modes with vacuum extension and immediate binary encoding. Can the private carry still win at matched passive resources? A front-end error shared by both copies of the pointer would also change MPR3.
