# CLOSED · A four-bit approximation with a paid terminal flush

## Record check

[320-1](../phase-320-return-pruning/FINAL-MEMO.md) reopens at N=100000. [Search](bibliography/). Priority OPEN. All design choices below were exploratory. An alternating rectangular carry underestimated the range before reduction on both coordinates. Its proposed 12-state guarantee is withdrawn. Greedy cuts at weights 2 and 3 reached 22 states. Switching to weights 3 and 4 and paying for four flush slots gave the verified design below.

## FPR1 · PROVED · Exact streaming of surrogate scores

Keep ESC1's fixed iid measurement, design point and split range. Rescale the two raw scores by fixed positive constants and subtract deterministic offsets so the letters 00,10,01,11 contribute (0,0),(1,r),(-1,r),(0,1), where here r denotes the score ratio in ESC1, not the optical split. Centering restores zero means. Replace second coordinates by 0,3,3,4 for integer routing.

The [check](checks/price.py) starts at the singleton origin. Expand each public set by all four increments. Sort by dot product with each primitive integer direction in [0,4] × [−5,5], breaking ties by the point. Try every nonempty two-part cut within two ranks of either rounded midpoint. Minimize in order the maximum child shadow size, their sum and the larger cardinality, retaining the first tie in ascending direction and rank order. Shadow adds all four increments. Emit the branch bit and subtract the child coordinate minima, reflecting the first coordinate about the midpoint of its range if that makes the sorted tuple lexicographically smaller. All transformations are public. A reflected chart flips incoming first coordinates, preserving the increment alphabet. As in ACT1 the private row index therefore tracks the exact surrogate sum in public coordinates.

Exhaustion gives 496 public sets and at most 15 private indices. After N−4 reports send the zero-based index in four bits, most significant first, ignoring the final four raw reports. This obeys one bit per slot. Public history and computation are free. No extra terminal read is assumed.

## FPR2 · PROVED · Uniform local guarantee

Write D,H,L for probabilities of discordance, 11 and 00. With S,T of ESC1 these are (18+64S−128T)/100, (1+8S+64T)/100 and (81−72S+64T)/100. The raw centered covariance is diagonal by exchange symmetry, with entries D and V=DLr²+HL+DH(1−r)². The transcript determines the first sum exactly through N−4. For the second use r/3 times the integer sum and center it at the design law. The centered error is (1−4r/3) times the centered 11 count. The four omitted draws are independent.

By SCM1 conditional expectation minimizes the error matrix in positive order. Relative to N times the raw Fisher matrix in whitened coordinates, the missing matrix is therefore bounded above by the diagonal with entries

    4/N,  4/N + (1−4/N)(1−4r/3)² H(1−H)/V.

The [receipt](experiments/price.txt) uses ESC1's population rectangle, ratio interval, H upper bound below one half and V lower bound dropping the last nonnegative term. Loss is at most 40 parts per million for slope and below 1390 parts per million in every direction. The guarantee concerns local Fisher information, not a measured precision or global risk.

## FPR3 · PROVED · Terminal converse

For any encoder under FME1 with only the public transcript delivered, disclose the first N−1 raw reports as well. Given them and the earlier transcript the memory state is parameter independent, including for quantum instruments, since the input is classical and all protocols are fixed. The last bit is a channel of the last independent letter. Its whitened Fisher matrix has rank at most one and is bounded by identity. Even after averaging over histories its trace is at most one. The augmented experiment thus loses at least one unit of trace from 2N. The original normalized missing matrix has trace at least 1/N and largest eigenvalue at least 1/(2N), or five parts per million. This floor applies equally to larger memories. It disappears as an argument if the final register is delivered separately.

## FPR4 · PROVED · Five-bit comparator

Run ACT1 on the original four counts through N−5, then transmit its index in five bits while ignoring five reports. The first N−5 scores are exactly recoverable and the remaining reports are unused. The normalized missing matrix is exactly 50 parts per million times identity. This compares guarantees and does not prove the four-bit optimum is worse.

## OPEN

The optimum worst-direction loss lies between 5 and 1390 parts per million. The lower bound does not isolate the four-bit penalty. Propagate the approximate score through an estimator with nuisance calibration before claiming experimental separation.
