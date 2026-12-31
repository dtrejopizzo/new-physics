# CLOSED · Early class bits and an oracle reversal

## Record check

Reopen [1192-2](../phase-1192-late-basis-bandwidth/FINAL-MEMO.md). Fix a previously unspecified serialization. The stored arm keeps its measurement time, using the entire word by the original deadline. The comparison changes only what the classical arm can see before commitment. See [search](bibliography/) and [check](checks/prefix.py).

## EPR1193A · PROVED · Prefix trace budget

Use the 17 classes indexed 0 through 16 of 1192, transmitting the five data bits least significant first, followed by parity. Suppose k of the first four bits arrive early, 0≤k≤4, each flipped independently with probability 0.01. The true label is granted after classical commitment. Initially omit other hints. At the disk center the optimal local Alice-first trace and an unrestricted joint upper bound are respectively

    H_k = (2·0.99)^k/17,     G_k = 16 H_k/15.

Indeed each of the 2^k outputs has maximum channel likelihood 0.99^k, since every prefix occurs. Weight the per-setting sum caps 15 and 16 in 1192A by that likelihood, sum and divide by 255. To attain the local cap choose for each observed prefix the class indexed by its binary value, then use the corresponding common eigenbasis. The event that the guess is correct has probability H_k by uniformity of classes. Its occurrence is known after disclosure. On hits the product bit has unit score length. These bounds are for the noisy prefix channel, rather than an arbitrary k-bit leak.

## EPR1193B · PROVED · Further side information

Write Z for the early output including any timing flag, and allow a further source-only hint Y with I(U;Y|Z)≤0.01 bits at each classical history. Include correlated seeds in the side information. Compare the true law with the law retaining (U,Z) but resampling Y independently given Z. Under this latter law the optimal trace cannot exceed the Z-only bound, since extra randomization conditional on Z cannot improve a supremum. The relative entropy between the laws is precisely the conditional information. Applying the Bernoulli score kernel of [1186A](../phase-1186-advance-information-law/FINAL-MEMO.md) gives d(q||G_k)≤0.01 whenever actual trace q exceeds G_k. The [receipt](experiments/prefix.txt) checks strict upper cutoffs 0.10, 0.17 and 0.30 respectively for k=0,1,2. Hints and labels are fresh and independent of the disk parameter. A bound on unconditional information alone need not control conditional leakage.

With N=100000 and all risks multiplied by N/4, the complete-source classical lower bound N/(Nq·8/7+1536) from [1191A](../phase-1191-full-source-memory-gap/FINAL-MEMO.md) therefore exceeds 2.791602 even at k=2. The stored upper 2.467214 is unchanged under 1192B assumptions, including 50000 pilots and a correct deadline for the noisy word. Thus the comparison survives two early bits. At serial rate 9/T this applies whenever at most two bit decisions are accessible, with no analog preview of the third.

A separate burst model allows a label-independent flag at each history. With probability at most 0.03 the complete label is exposed, otherwise at most two error-free bits are exposed by any four-symbol channel. The flag itself carries no label information. The reference trace is at most 0.03+0.97·64/255. With the same residual conditional hint the trace is below 0.33 and normalized risk exceeds 2.547752. A first test at 0.05 with cutoff 0.35 did not separate risks. This was a failure of that certificate only. The 0.03 design is sufficient, not an estimated jitter rate.

## EPR1193C · PROVED · Four-bit reversal under asymmetric calibration

Give the classical comparator precisely the full-input oracle privileges of 1191, including true phases and true offline labels. Four early noisy bits suffice without extra hints. Use the class guess in A. Pick a fair quadrature e on each trial and correct the known phase. Report the vector 2e times the signed product bit divided by H₄ on a hit, zero otherwise. Conditional on the hit and quadrature the bit mean is e·x, so the unconditional mean vector is x and its second moment is 4/H₄. Average independent trials and project to the disk. The normalized worst risk is at most 1/H₄ <1.106085.

In contrast, any protocol allocating 50000 of the slots to prescribed x-independent pilots and retaining only classical records between slots has normalized worst risk >1.704191. Grant it even early true labels, known drift and the full input. Signal trace at zero is at most one by 1185A, pilot trace is zero, and conditional information adds. The same prior as B yields N/[(N/2)·8/7+1536]. This reverses the ordering against the specified calibrated protocol. It does not prove that classical storage dominates quantum storage under equal privileges. A quantum receiver can always discard memory and emulate a classical one when both receive the same resources.

## Next decision · OPEN

Three early bits remain unresolved by these bounds. More fundamentally, compare both arms when each must learn a shared reference from its own records, allowing adaptive pilot allocation. Timing, device and priority audits remain open.
