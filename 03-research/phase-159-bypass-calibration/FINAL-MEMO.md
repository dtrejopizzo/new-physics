# CLOSED · Exact correction by occasional bypass

## Record check

[Shared pilot](../phase-158-common-phase-tags/FINAL-MEMO.md), [benchmark](../phase-154-destructive-certificate/FINAL-MEMO.md), [literature](bibliography/), [check](checks/). Route 158-2 reopens under a mean floor. Priority OPEN.

## BPC1 · PROVED · Removing the residual bias

Use SPT1. On a pilot privately bypass the final exchange mixers with probability 1/8 and measure all eight occupations directly. On either branch compute F from the two combined path totals as in SPT2. On bypass let k count the path pairs with exactly one electron in the second packet. Put J=F(4/2^k−1).

Conditional on both packets' path totals and the first string, the unsigned second string is uniform among the 2^k possibilities by independent within-pair swaps. Thus the conditional probability of opposite strings equals F/2^k. This computation averages over source signs and uses independence of the packets' diagonal laws given the partition and channel schedule. Consequently E J=4 E Z²−E F, where expectations of bypass and exchange quantities refer to their respective settings. J is nonnegative, at most three, and is positive only if both packets are bad in the sense of SPT2.

Define pilot deficit H by

    H = 1−F + (64/7)·1{exchange and Z=−1} − 8·1{bypass} J.

The two corrections are exclusive and occur only when F=1. Therefore E H=1−η by SPT1. The negative sign of the bypass term matters. Clipping negative samples would bias the estimate.

## BPC2 · PROVED · Predictable second moment

Assume the second-packet amplitude transmission G_B≥0.98 per trial, with arbitrary first transmission and arbitrary common phases. Fix current pre-choice parameters and write δ=1−η. By SPT3, E J≤3(1−u)(1−v)≤0.06δ for each partition after the private wrapper, since u≥|η| and v≥0.98. The mean positive part of H equals δ+E J, the mean negative magnitude equals E J, and their respective maxima are 64/7 and 24. Hence

    E H² ≤ (64/7)δ+(64/7+24) E J ≤12δ.

The data sign second moment remains at most 1/6 by TPT2 using only G_B for that bound. A rare bad first capture can be included in the deficit budget.

## BPC3 · CONDITIONAL · Always-answer risk and a separate test

Use n=50000 source pairs and private pilot probability p=1/8. Assume the DSC1 timing with the shared SPT controls and no assignment or partition leakage. Define U_i as H on pilots and zero otherwise. Use DSC2 data vector V_i, zero on pilots. The predictable means of U_i and V_i are pδ_i and η_i h. Normalize by G=1−Σ U_i/(np). For G≥0.90 return the disk projection of average V_i divided by G, otherwise report zero. Allow G above one. This costs 100000 source preparations and eight final counts per pair, with 6250 expected pilot pairs and 781.25 expected bypass pairs. There are no extra trials for the test.

Suppose the pathwise mean η_i is at least 0.96. The martingale differences V_i+h U_i/p−h have mean squared norm averaged over the n steps bounded by 24/(1−p)+12·0.04/p by disjoint support. The sum of conditional variances of U_i is at most np·12·0.04. Apply the one-sided exponential bound to U_i−pδ_i≤10. For any centered X≤b and 0<t<3/b,

    E exp(tX) ≤ exp(t² E X²/[2(1−bt/3)]).

For nonpositive X bound the exponential by its quadratic Taylor polynomial, and for positive X use j!≥2·3^(j−2) for j≥2. The conditional version iterates. Taking t=0.06/(12·0.04+10·0.06/3) bounds Pr(G<0.90) by exp(−1125/68)<10^(−7). Thus unconditional worst squared risk is below

    [24/(1−p)+12·0.04/p]/(n·0.90²)+10^(−7) < 0.00078.

This beats [FMG1](../phase-138-finite-memory-gap/FINAL-MEMO.md) on the same two-source task including its fixed ideal submodel. Only paired target-independent substitutions are permitted. The bound does not certify that the gain floor holds in a device.

Separately, under measure-and-prepare storage each δ_i≥1/2. Apply the conditional bound to pδ_i−U_i≤26 at t=1/32, with variance ≤12pδ_i. On G≥0.90 the resulting exponential supermartingale is at least exp(np[(t−6t²/(1−26t/3))/2−0.10t]). Thus the false positive probability for this event is at most exp(−11875/224). No high-transfer premise is used for the null.

## Boundary

Shared phase cancellation does not protect unknown differential phases between the two packets. The next step is to characterize the exact observable when phase sharing is partial and determine which independent phase checks are indispensable.
