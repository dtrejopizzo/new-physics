# CLOSED · A calibrated alternative with switchable masks

## Record check

[293-1](../phase-293-probe-risk/FINAL-MEMO.md) reopens by eliminating nuisance dependence for size. [Design amendment](DESIGN.md), [PRK1](../phase-290-probe-rank/FINAL-MEMO.md), [search](bibliography/). Priority OPEN. This changes the experiment. The fixed rank-one calibration cost remains OPEN.

## SHC1 · PROVED · Extract two coherences by subtraction

Use four bounded orthogonal packets e,1,2,3 as in PRS1. Bypass the incident splitter. Let σ be the fixed state after common losses. Passive mixing with vacuum and restriction preserve convex Gaussianity since each Wick expansion restricts to the linearly transformed fields with the transformed contractions. Thus the null needs no numerical common throughput assumption.

Use three settings, open or attenuating only orbital r=1 or 2 with independent vacuum loss and residual transmission probability p_r. Define K₁ on (e,2) and K₂ on (3,1), each zero on the complement, by

    [ 0    −1   ]
    [−1   −5/4  ].

Score its eigenvalue on exactly one survivor in the corresponding masked setting, zero otherwise. In the open setting use −K₁−K₂. A common eigenbasis works throughout. Sum the three setting means.

For a perfect mask the one-charge contribution outside r is unchanged and cancels. The only extra contribution comes from exactly two particles including r, via annihilation of r. Indeed the environment records whether that orbital was occupied, and a single removed orbital cannot reduce higher charge to one. Annihilating 1 on e1 and 12 gives −e and 2. Annihilating 2 on 12 and 23 gives −1 and 3 (here −1 denotes minus orbital one). Hence for a pure input with amplitudes a,b,c on e1,12,23 the sum is

    H = 2 Re[conj(b)(a+c)] − (5/2)|b|².

For pure even Gaussian inputs the [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md) Pfaffian relation implies 2|ac| ≤ 1−|a|²−|c|² by bounding the three other complementary products by their squared norms. Thus |a+c|²≤1 and completing the square gives H≤2/5. Odd parity gives zero. Mixing preserves the bound. It is sharp even on Slaters: choose a=c=1/2, b=2/5, e3 amplitude −2/5 and amplitudes on e2,13 both 3/10. The norm is one and the Pfaffian vanishes. A two-form with a nonzero e1 coefficient and zero Pfaffian factors by eliminating its e and 1 cross terms, leaving the residual 23 coefficient equal to the Pfaffian divided by a.

## SHC2 · PROVED · Leakage and power

Finite leakage multiplies each added two-charge contribution by 1−p_r and leaves the cancelled term unchanged since K_r vanishes on r. Each contribution has norm below 1.81 by the two eigenvalues. For the upper bound use completion of the square directly. Writing u=1−p₁,v=1−p₂, the maximum over b is |ua+vc|²/[1.25(u+v)]. Since |a|+|c|≤1 on the Gaussian null this is at most 1/[1.25(u+v)]. Thus if both leaks ≤.0012 the mean is below .403.

For the PRS1 incoming target and common amplitude box on the four modes, the only surviving pair has unnormalized amplitudes (6 A_e A_1,5 A_1 A_2,6 A_2 A_3)/√97. Lost singletons cancel. With positive real amplitudes use lower endpoints in positive terms and upper endpoints in the negative term. The [exact check](checks/shutter.py) gives H>.464 and mean >.4639 at p_r≤.00001 by the two norm bounds.

## SHC3 · CONDITIONAL · Joint pilot and signal risk

Assume stationary independent trials, trusted orbital selection, preparation of a single pilot directly at each mask input, ideal downstream count and rotation, and no mask cross-talk. Require at most one transmission among 7500 pilots per mask. Otherwise report no rejection. If either leak exceeds .0012 the probability of passing is below .002 by the binomial tail at that boundary and monotonicity. At the power point the probability of failing either is below .0057 by a union bound on pilot pairs.

Take 28333 independent samples per setting. Reject only on pilot pass and summed sample means above .4335. Each score range has length √89/4 including zero, as the open blocks have identical spectra. A centered variable of range R has log moment generating function bounded by t²R²/8 by integrating the tilted variance bound R²/4 twice. Exponential Markov optimized over t gives either signal tail at most exp(−2·84999·.0304²/(9·89/16)) < .044. Hence size ≤.044 globally over the stated loss model and miss probability <.0497 at the power point. [Receipt](experiments/shutter.txt). Total 99999 trials.

## OPEN

The masking protocol pays for extinction verification only. The power point requires high throughput and low leakage. Neither is demonstrated in hardware. No bound on cross-talk, analyzer drift, source fidelity or setting-dependent bath preparation is implied. Next test whether mask cross-talk can be priced without assuming diagonal action.
