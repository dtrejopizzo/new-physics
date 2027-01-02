# Charging corrupted records by observable erasures
## Record check
[Design](DESIGN.md), [screen](bibliography/), [readout](../phase-2928-robust-readout/LAW.md), [loading](../phase-2927-charge-loader/LAW.md). Reopen 2928-7 by relocating the arbitrary fault to a specified stage. All budgets are design choices before data.

## FR2929A · CONDITIONAL · Interface
Keep RR2928B independent assignment errors and its private settings. After the four-bit latch use a fresh uniformly random injection of 16 labels into 2^24 words, shared privately by ideal encoder and decoder. For example sample 16 distinct words sequentially without replacement in label order. Allow a causal line to output any word or drop it based on prior history and the transmitted word alone. No access to current setting, unencoded label, physical system, private table or future randomness. Invert on the image, flag everything else. Keep the same online protocol under vacuum comparison. A new table per trial costs up to 384 bits of table storage per endpoint plus trusted synchronization and randomness, not supplied by the line.

## FR2929B · PROVED · Flag law
Conditional on history the transmitted word is uniform for every setting and label. Hence the event of an unchanged word is independent of the current measurement. On changing to any different word, the 15 other images are still a uniform subset of the remaining alphabet. Thus the conditional probability of an unflagged change is α=15/(2^24−1) given a substitution. Drops always flag. In particular acceptance is independent of the underlying current mark, even if past records influence line behavior. A four-bit permutation alone would have α=1.

## FR2929C · PROVED · Unconditional size
Collect 2500 accepted references first, then n accepted targets, stopping at total cap N. Report inconclusive if incomplete. Use the eight RR2928C products with the clean numerator R on decoded targets and factor r=1−α/(1−α) on flagged targets. Unchanged words give conditional expected factor ≤1 under the null. Substitution gives at most α·2+(1−α)r=1 since R≤2. Drops also obey the bound. Multiply by one outside target acquisition. At the cap the chance of a completed rejection at threshold 160 is at most .05 by Markov and union bound. No fault-rate promise enters.

## FR2929D · PROVED · Joint miss bound
In the ideal supply comparison at radius .12 choose the nearest of eight directions as in RR2928D. Let G be its clean inverse-root gain lower bound from that section before replacement costs. Form an auxiliary product multiplying each accepted inverse root by exp(G) and each flag inverse root by exp(−5α). For unchanged words the mean factor is at most (1−G)exp(G)≤1. For substitutions it is bounded by

    α·3.163 exp(G) + (1−α)(1+α)/(1+5α) ≤ 1,

using r^(−1/2)≤1+α and the maximum inverse root √10. Drops cost at most one. Thus the auxiliary product has mean at most one, also with adaptive line faults. On completion without rejection it exceeds exp(nG−5α(N−n−2500))/√160. Markov gives the joint miss bound with prefactor 13. Add ε=8N exp(−20)+10^−8 once for the entire actual experiment. This does not bound the miss probability conditional on completion. A line dropping every word forces inconclusive.

## FR2929E · PROVED · Reconstruction with random throughput
For completed records use the same projected complex ratio as RR2928E. Write m for the relevant accepted quota and K=2/.92 for targets or 2 for references. In the ideal comparison the sum of clean centered marks over accepted slots has orthogonal martingale increments by B. Its second moment is at most m K·1.01·.4096 by the conditional clean bound and the quota. This controls squared mean error times the completion indicator after division by m². The count of accepted substitutions over all slots has second moment at most Nα+N(N−1)α² by the conditional probability bound. Thus replace each root mean error in RR2928E by

    sqrt(K·1.01·.4096/m) + 2K sqrt(Nα+N(N−1)α²)/m.

The same ratio inequality and ε correction control expected squared loss times completion. Returning zero on incomplete adds at most .12² times the actual incomplete probability. This allows bias from accepted substitutions.

## FR2929F · NUMERICAL · Two budgets
[Exact calculation](checks/control.py) and [output](experiments/control.txt) certify joint misses below .044566 at (N,n)=(72500,66000) and .035709 at (100000,70000). These use at most 290000 or 400000 physical port readings and 1740000 or 2400000 transmitted bits respectively. Only the first fits the earlier readout cap. If conditional flag probabilities are at most .04 or .20 respectively on the actual run, the probability of incompletion is below 10^−8. Indeed the expected 1.1 power of the flag count is at most exp(.1Np) by iteration for ceiling p, while incompletion requires more than N−n−2500 flags. Use log(1.1)≥.095. Hence even counting inconclusive as failure gives below five percent under these additional throughput promises.

## FR2929G · NO-GO · Upstream indistinguishability
If an arbitrary fault replaces the latched label before encoding by a fixed string, the transmitted record with a perfect line is identical to a truthful latch on that string. In particular constant replacement erases all state dependence with no flags. Thus the encoding cannot certify the correctness of the latch. The upstream detector problem of 2928 remains open. Test independent physical probes or an explicit bound on common latch failures.
