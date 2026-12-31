# CLOSED · One ledger for testing and reconstruction

## Record check

[Transfer identity](../phase-149-complement-witness/FINAL-MEMO.md), [martingale method](../phase-142-predictable-memory/FINAL-MEMO.md), [classical risk](../phase-138-finite-memory-gap/FINAL-MEMO.md), [literature](bibliography/), [exact bounds](checks/). Route 149-1 reopens at finite sample size. Priority OPEN.

## JTT1 · CONDITIONAL · Joint experiment

Use n=50000 fresh fixed-order pairs, hence 100000 source preparations, with RDI2 matched inputs λ≥0.99 and SQM1 twirls. Each trial has an arbitrary trace-preserving four-mode channel E_i chosen from the past, with no current side information, extra quantum environment carried between trials or access to the second input. Allow charge changes. Record each incoming total charge nondestructively before any channel. This leaves the block-diagonal paired state unchanged. The operation on the second input occurs when it arrives. If storage preserves charge, the sum of final counts suffices for total-charge moments, but the first charge frequency below still needs a flag or another estimator.

Choose a CWT2 pilot privately with probability p=0.08. Otherwise choose either RDI1 data quadrature uniformly and implement CWT1. Keep all private controls inaccessible to the channel. On eligible pilots turn score S into a negative indicator with probability (1−S)/2 by an independent coin. Set I_i to that indicator and zero elsewhere. With w the incoming charge-two probability and q=2p/3,

    E_i I_i = q w (1−C_i)/2.

The null comprises every measure-and-prepare channel on each trial, possibly history dependent. The power and risk alternative assumes the pathwise average C_i≥0.95. This transfer premise differs from a promise on a physical orbital's dephasing. The uniform spreading model with mean real coherence 0.90 is an example by PRC2.

## JTT2 · PROVED · Fixed-horizon errors within JTT1

Reject the classical null when K=Σ I_i≤111. Under the null the sum of predictable probabilities is at least n q·0.98/4=1960/3 by CWT3. Under the alternative it is at most n q/40=200/3. For any b>0 the process b^K exp((1−b)Σ E_i I_i) has expectation at most one by conditional iteration. Use b=1/2 under the null and b=8/5 under the alternative. Since log 2<0.7 and log(8/5)≥6/13, false rejection is below exp(−248), and nonrejection under the alternative is below exp(−11)<1/50000. A pass does not establish the 0.95 premise. Intermediate transfers can also pass.

## JTT3 · CONDITIONAL · Unconditional squared risk on the alternative

On data use V_i=12 Z e_j/(1−p) with signed exchange product Z and requested axis j. On pilots V_i=0. Then E_i V_i=D² C_i h. The second moment of Z on data is ≤1/6. Indeed Z² projects onto opposite strings, so the diagonal of the untouched second copy kills all signal-dependent input coherences. The remaining joint diagonal is a product of the first output populations and the second input populations. Every second string has probability at most 1/6 since the non-two mass is ≤0.02 and the charge-two block has uniform diagonal. This holds even if E_i changes charge.

For analysis set L_i=2 I_i/(q w). The centered average of V_i+D²h L_i around D²h has mean squared norm at most

    [24/(1−p)+0.1/(q·0.98)]/n < 0.0237²

by disjoint supports, martingale orthogonality and the alternative. On nonrejection return zero. On rejection use the clipped first charge-two frequency W in [0.98,1] and G=1−2K/(nqW)>0.915. The difference from 1−average L_i is bounded by 0.085|W−w|/w, with root mean square on rejection below 0.00006 by the Bernoulli variance. The paired incoming charge kernel from PDM2 gives B with root mean square error below 0.0016 for B². Project average V_i divided by GB² onto the unit disk. Combining the three numerator bounds on rejection and charging nonrejection unit loss gives total squared risk below

    (0.02536/(0.915·0.99⁴))²+1/50000 < 0.00086.

This is below the FMG1 classical floor of 0.00087 in the same fixed input schedule. The two conclusions use the same records. No conditional risk after selection is claimed.

## Boundary

The source, private randomization, nondemolition tags, isolation and readout are trusted. The result excludes measure-and-prepare storage under those assumptions. It neither rules out classical models of unrestricted detector behavior nor certifies non-Gaussian dynamics. Next test whether an observed lower confidence bound on transfer can replace the unverified high-transfer promise.
