# CLOSED · A test with a delayed trusted axis

## Record check

[Design](DESIGN.md), [background](bibliography/), [TBB1–3](../phase-104-two-bath-bases/FINAL-MEMO.md), [SCI1](../phase-103-stored-interaction/FINAL-MEMO.md). This tests the unit standard with a separate 100000-shot budget. It does not simultaneously estimate an unknown disk point.

## STR1 · PROVED · Test against memory in the common-disk model

Before sampling, fix the four requested word axes and one midpoint axis as in TBB1. Use nonnegative design angles within SCI1 tolerances. Choose rational b with c+0.030 ≤ b ≤ c+0.031 for the design c=cos h, e.g. by rounding c upward to a thousandth then adding 0.030. A conservative interval of width below 0.001 also suffices by using its upper endpoint. The test requires no estimate from the test outcomes.

On each trial choose A or B by an independent fair coin after preparing the output state. Require the hidden disk to be independent of that coin conditional on history. The bath response may depend on the setting, history and hidden variable. Route the reported label to a trusted parity-axis selector only. In A request the word axis and set S=−1/t for negative parity and zero otherwise, with t=0.030. In B measure the balanced basis of TBB1, request the midpoint axis and set S=Y−b for the chosen one-particle outcome, zero otherwise. A missing bath label is assigned a fixed word in A or the complement event in B. A missing signal result is assigned a fixed sign. All such assignments are included in the device error model and no trials are removed.

Assume for the null that after any history, hidden state and response the trusted binary law is within total variation ε=0.00001 of the requested disk law. This is a trust assumption on the signal apparatus, including any feedforward disturbance. Thus the conditional mean of S is at most ε(1/t+2)/2 by TBB2 and the two score ranges. With λ=0.015, set

    F=(1+λ S)/(1+λ ε(1/t+2)/2).

Each factor is positive since λ/t=1/2 and b<1. Its conditional mean is at most one. For fixed N=100000 reject when the product of all F is at least 100. Iterating conditional expectations and applying Markov gives false rejection probability at most 0.01 without any independent-trial assumption on the hidden model. This does not cover a classical channel that changes the signal arbitrarily upon receiving the bath label.

## STR2 · CONDITIONAL · Power including the cold edge

Take exact design angles for the nominal model, TBB3 initialization and τ≤1/200 including zero. Assume that conditional on each history and setting, the full reported joint law is within total variation ν=0.0001 of this nominal experiment. This separate power assumption includes drift, misalignment, preparation, timing and readout errors together. The larger noise budgets of SCI2 do not imply it.

Use r₀=0.111264 as a lower bound on |r| by TBB3, sqrt(2)>1.414, π²<10, sqrt(2δ/3)<0.037 and log 2<0.7. SCI1 gives (3(2b_*−a)−0.01)/2 ≤ |h| ≤ 1.13. The [rational check](checks/) uses alternating Taylor bounds to verify sin² h>0.46 and 0.42<c<0.74. From TBB1, q≤1/2+c|r|≤0.87 because |r|≤1/2. Put p=0.031. Conditional on B,

    E S ≥ r₀(0.46−p)−p/2−2ν = μ,
    E S² ≤ (1−0.42²+p²)0.87+4ν = V.

Indeed in the ideal model the second moment is (1−c²+(b−c)²)q−2b|r|sin² h. The additive errors use the full score ranges. In A the probability of negative parity is at most ν since the aligned standard succeeds deterministically.

Let d=λ ε(1/t+2)/2. In A the inverse numerator has mean at most 1+ν. In B use 1/(1+x)=1−x+x²/(1+x) with x≥−2λ. Averaging gives

    E[1/F | history] ≤ (1+d)[1+(ν−λ μ+λ²V/(1−2λ))/2] = u.

The probability of failing to reject is at most 100 u^N ≤ 100 exp(−N(1−u)) < 0.01. The check verifies the last inequality with positive Taylor terms. This is an analytic power guarantee, not an observed rejection. The test score uses a rational threshold, and the calculation checks margins without simulating a data set.

## STR3 · CONDITIONAL · Control costs specific to the test

Keep SCI1 capture and interaction for 2T. Allocate a further T on both settings for the bath mixer. In B an off-diagonal Hermitian one-particle hopping with unit-modulus matrix element and adjustable phase generates a balanced rotation at area π/4 by squaring to identity on that sector. Choose its phase for the specified effect. A sin² pulse with peak π/(2T) and derivative bounded by π²/(2T²) suffices. Read both occupations. Reserve a further latency D≥0 for counting and axis selection followed by two slots T for the SC2 signal rotations. The first rotation now needs an arbitrary signed angle at most π rather than a quarter turn. A sin² pulse with peak 2π/T and slope 2π²/T² suffices. The signal must remain available through 5T+D. Neither an upper bound on D nor an electronics implementation is inferred.

A sufficient control check for the trust budget with otherwise perfect measurements is an axis error at most 2ε radians, since binary total variation is half the mean difference. For other faults their contributions must share that budget. Calibration of the trusted device is external to this conditional test. Consequently this result cannot close the realistic resource gate. Next determine how far down the disk radius any common-model exclusion can reach without relying on near-deterministic calibration outcomes.
