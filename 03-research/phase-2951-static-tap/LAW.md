# Monitoring a coherent side port without route commitment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ISO2](../phase-298-isolation-monitor/FINAL-MEMO.md), [cell capture](../phase-2950-cell-capture/LAW.md), [diversion](../phase-2947-diverted-spill/LAW.md). Reopen 2950-1. Replace whole-shot switching by coherent splitting without dephasing. Parameters chosen analytically before data.

## ST2951A · CONDITIONAL · Timing
Apply the constant real rotation with first column (√q,√r), q=.04, r=.96, pointwise after the unit-gain CS2949 Volterra filter. Reader and monitor respectively receive the two outputs. Its exterior lift is passive and causal. In the comparison the other input is vacuum. Budget a further independent CS2949 thermal ladder per trial in the actual device. There is no secret branch, no route-dependent delay and no need to commit the complete waveform before switching. Require one-way emission with no within-trial feedback from downstream to the source. Keep the pre-axis classical reader deadline and hide all monitor information until answer lock. Only the auxiliary rail is split. Retain CC2950 capture on every trial and DS2947 marginal and estimation assumptions. The timing of the remaining control and readout chain is unchanged.

## ST2951B · PROVED · Arbitrary-input factorial bound
Let N count all particles after V before splitting. For every m≥1,

    E binom(N,m) ≤ Tr exterior^m(V*V) = 1/(2m)!.

Indeed in a singular basis each output occupation subset of size m has expectation equal to the input joint occupation times the product of the corresponding squared singular values. This follows by expanding the passive dilation with vacuum drains in normal order. Input joint occupations are projections bounded by one even in non-Gaussian states. Sum over subsets by monotone convergence. Filling the first j singular inputs approaches equality as j increases. For the trace, restrict antisymmetric functions to ordered simplices with normalization √(m!). There the exterior operator has kernel det[1_{s_j<t_i}] by partitioning the input cube into permutations. The rows are nested prefixes, so the determinant vanishes except when their lengths are 1 through m, where it equals one. The squared kernel integrates over the single interlacing simplex s₁<t₁<⋯<s_m<t_m of volume 1/(2m)!. This is the Hilbert–Schmidt norm squared. In particular E(N−4)₊≤1/10! since (n−4)₊≤binom(n,5).

## ST2951C · PROVED · Saturating alarm
At each history average over fresh private labels. Write a for click probability, p for reader-side nonvacuum probability and U for the pre-split number in CC2950's monitored subspace. Then a≥rη Pr(U≥1), η=.665, since splitting sends at least one of u occupied monitored modes to the monitor with probability 1−q^u and CC2950E applies. The event pulls back diagonally by independent phase covariance. Reader presence is bounded by its expected number q E N. Since E(N−U)≤τ by the trace bound of FS2948 (sum expected occupations with each input occupation ≤1), U≤4·1_{U≥1}+(N−4)₊ gives

    p ≤ αa+β,   α=4q/(rη),   β=q(τ+1/10!).

The two outputs may be entangled. No conditional independence is used.

## ST2951D · PROVED · Validation
Use QS2946B on the reduced reader port with the original marginal, since the hidden monitor is trace preserving when ignored. With DS2947B constants take b=bf+kβ. Then E Z≤b+kαa and tkα≤h. The same positive product controls size. DS2947C handles correlated alarms for power assuming conditional honest capture probability ≤7·10⁻⁶ plus 256 empty-pattern dark probabilities ≤10⁻⁸ each, every trial. Unlike a route flag, a publicly revealed monitor pattern before the measurement would invalidate the common-POVM argument. For instance two different occupied monitored modes can encode opposite signs in their clicked positions, even on branches with a vacuum reader. This observation alone does not disprove a modified penalized test.

## ST2951E · PROVED · Conditional steering
Keep DS2947D label-only product spill on the estimation task. Given history and label the monitor record law is independent of the estimated parameter and of signal survival. Its measurement commutes with the reader's local effects, so evaluate it first mathematically. Conditional on record and label the signal is unchanged and the side state may be steered. The reader's pre-disclosure POVM is still common. Apply QS2946D's derivative comparison at each label and record, averaging the vacuum reference over records before invoking the common vacuum bound. By Jensen the mean square-root allowance is at most √p because the steered nonvacuum weights average to p. Thus even retaining the record after lock, summing over n targets costs at most n√β+√(nαA) in square-root allowances for expected total alarms A. In DS2947D increase D by ns(4B+2B²)√β and use K=s(4B+2B²)√(nα). The same tangent and TV transfer apply. This step does not cover parameter-bearing side states.

## ST2951F · NUMERICAL · Budget
[Rational replay](checks/control.py), [output](experiments/control.txt). At 72500 trials and 256 cells, β<.000039543, total TV <.000008286, size <.010009 and miss <.006223. Under the inherited alarm price immediate risk >.000694 versus stored <.000665. This modifies the auxiliary interface, so these bounds do not rank the two designs on identical channels. Installation, isolation and honest dark probabilities remain unverified.

## ST2951G · NO-GO · Unfiltered banks
Without the transmission constraint fill n distinct monitored input modes. Reader presence tends to one as 1−r^n while a≤1, contradicting C with the stated α and β (allow the monitored rank to grow, or use 256 modes with r^256≤1/(1+256q)). Thus small per-particle transmission does not by itself control the effect of a saturated binary alarm.
