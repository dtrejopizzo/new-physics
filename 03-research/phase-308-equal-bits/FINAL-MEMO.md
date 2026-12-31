# CLOSED · One private carry bit changes the finite risk

## Record check

[307-1](../phase-307-joint-slope/FINAL-MEMO.md) reopens with a one-bit-per-slot link. [Search](bibliography/). Priority OPEN. Use the continuous slope family, r=.97, nuisance model and two bright ports of JSL3. The simultaneous sign pair is observed inside the receiver. Only classical reports cross the link. Internal controller state is distinct from public transcript memory.

## EBT1 · PROVED · Exact blocks and an immediate stream

Every within-slot difference X of the reported bits is in {−1,0,1}. A block of three differences has seven possible sums, so a fixed three-bit word conveys its sum exactly. Four differences have nine sums and fit in four bits. Partition the 4000 calibration slots as 1000 fours and the 96000 signal slots as 32000 triples. With block latency this preserves the JSL3 estimator and its .001514 MSE bound exactly at 100000 sent bits. This does not preserve the raw likelihood.

For a synchronous link with no flush, start each stage with R=0. Given X send Y=+1 if R+X≥1 and −1 otherwise, and replace R by R+X−Y. The four possible intermediate integers −1,0,1,2 give residuals 0,1,0,1. Hence a single persistent binary register suffices, and every prefix sum differs by at most one. Exact terminal sum recovery for all inputs is impossible with immediate binary emission and no flush, even with arbitrary internal memory: given a fixed past, the three possible last differences require distinct final messages.

## EBT2 · CONDITIONAL · Equal transmitted bit separation

Apply the JSL3 estimator to the two sums of Y. Projection of the calibration estimate onto [.8,.82] is nonexpansive, so its change is at most 1/4000. For fixed numerator x the map G ↦ clip(x/G,−.5,.5) is Lipschitz with constant .5/.8 on this gain interval by its derivative on unsaturated pieces and continuity. Also √r c>.028. Thus the absolute change of the final estimate is bounded pathwise by

    1/(2·.8·.028·96000) + .5/(.8·4000).

The sharper 4000-pair gain variance from JSL3 gives uncompressed root MSE below .0387 by the [rational check](checks/bit.py). Earlier trial roundings .0385 and .0386 failed and are not used. The L² triangle inequality gives streaming worst MSE below .001529, including predictable common offset drift and the stated covariance floor. The proof uses raw differences from the same realized process, so the offset may depend on past messages. The adaptive single-mode bound of JSL2 is above .001662 even with all 100000 slots for signals and the response known. Hence the guaranteed reduction exceeds 7.9 percent at equal slots and transmitted bits. Two detector channels and the trusted simultaneous reference inputs remain extra resources.

## EBT3 · PROVED · Converse without private carry

Give the same two bright ports known fixed d=.1, G=.8 with independent flips conditional on the true bits, and all N=100000 slots for signals. Consider any immediate one-bit function of the current pair, selected using the entire public history and independent randomness. No unreported information about previous pairs may influence this selection. We allow arbitrary estimation on the full transmitted sequence.

Write S=a+rb, D=ab−c²θ² as in JSL1. Denote reported bit probabilities by p_ij. Then

    p_11 = d² + dGS + G² rD,
    p_10,p_01 = d(1−d) + G(.5−d)S − G²rD ± G√r cθ.

This follows by conditional multiplication and the reported marginals. The derivative of p_00 equals that of p_11. Use c²≤M from the even-odd operator bound in JSL2, and S≥A(1−.04/3)/(2π) from DMO1 since r≥.5. Also D≤AB/(12π²). Both discordant cells have probability at least pmin in the certificate, using √M<.03. All four cells have probability ≥.01 by conditional independence and the flip probabilities.

Up to complementation a deterministic event either separates 10 from 01 or it does not. In the first case both event and complement contain a discordant cell. The absolute derivative is at most G·.03+G²M: adding neither or both concordant cells leaves a determinant derivative with one sign or the other, adding one cancels it. In the second case the derivative is at most 2G²M. Constant events have zero information. Otherwise lower-bound the Bernoulli variance by pmin(1−pmin) or .01·.99 respectively. Conditioning on strategy randomness suffices for randomized encoders. The same integrated score argument as JSL2 with prior 2 cos²(πθ) gives MSE above .001714 by the [receipt](experiments/bit.txt).

Thus the private carry achieves a guaranteed reduction exceeding 10.7 percent relative to the best immediate public-history encoder of this pair, at equal detector ports, slots and communicated bits. This is a classical memory resource in the electronics. It is not quantum storage. The converse does not cover arbitrary new two-port geometries, coherent pre-detection processing or an arbitrary binary POVM.

## OPEN

Does this memory separation persist after optimizing the memoryless measurement itself, rather than only its encoding? Examine binary effects on the whole accessible algebra and account for the placement of readout noise. The present scalar result does not settle general multiparameter recovery.
