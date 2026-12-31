# CLOSED · A surviving classical record changes the reset threshold

## Record check

[857](../phase-857-silent-record-loss/FINAL-MEMO.md) SRL2 assumes no surviving statistic. Here protect the two K sums of [854](../phase-854-balanced-reference-pooling/FINAL-MEMO.md) outside the failing secondary path. See [search limits](bibliography/), [rational check](checks/guard.py) and [output](experiments/guard.txt). The radius and net were selected analytically after design to fit the existing margin. No sample data were inspected.

## PRG1 · PROVED · Conditional survival

Take the prior and squared loss of SRL1 with finite classical label H and normal secondary state on each branch of a direct sum. Write R_H for risk using H alone and R for optimal joint risk. Conditional on h replace the secondary state with its posterior average with probability p independent of parameter and record. Zero-probability branches can be ignored. This channel fixes every classical label. Apply SRL1 on each branch with its conditional prior (the proof needs only integrability), then sum. Branchwise POVMs combine by direct sum, and finite simultaneous epsilon approximations attain the infimum in the limit. Thus

    R_silent = R_H − (1−p)² (R_H−R).

Flagging changes the square to first power. At p=1 only R_H survives. A constant H recovers SRL1. The identity does not cover arbitrary adversarial replacements. The following uniform estimate does.

## PRG2 · PROVED · Primary concentration on the continuous disk

Work in the certified phase class of [856](../phase-856-weight-syndrome/FINAL-MEMO.md), before classical interface errors. Let a be the true disk point. Each coordinate of H is sqrt(2) times the sum of m=5770 final primary pointer readings divided by 8m in its respective axis order. The two groups use disjoint independent inputs. By [848](../phase-848-collective-disk-limit/FINAL-MEMO.md) CDL2 each reading has the distribution of eight independent spin values in [−1,1] plus an independent centered hypergeometric pointer (ten draws from twenty with ten marked). Indeed tracing in the control basis kills distinct histories and diagonal phase kicks only change their phases. Subsequent trace-preserving secondary processing leaves this law intact. Thus E H=a. The bound is uniform in classical kick paths, including the private schedule with independent data inputs.

Pair twenty objects uniformly at random and select one per pair by independent fair coins. Permutation symmetry gives a uniform ten-subset. Conditional on the pairing the marked count has mean five and is a sum of ten independent variables of range at most one. For a centered variable of range length l the log moment generating function has second derivative equal to tilted variance at most l²/4 by bounding squared distance from the interval midpoint. Integrating twice gives an upper bound t²l²/8. Hence one reading has variance proxy 8+10/4=10.5, unchanged by mixing pairings. Any unit projection of H−a has proxy 21/(64m) by independence and scaling, so E‖H−a‖² ≤42/(64m)<0.011².

Take radius s=0.054. Among sixteen equally spaced unit directions some projection of any vector is at least cos(π/16) times its length. Its squared factor exceeds 0.96 by sin x≤x and π<3.2. Optimizing the exponential Markov bound at threshold divided by proxy and summing gives

    P(‖H−a‖>s) ≤ 16 exp(−0.96 s² 64m/42) < 16 / 2.7^24,

using e>2.7 from its first six series terms.

## PRG3 · CONDITIONAL · Adversarial secondary outputs

Project the usual disk report first onto the closed ball of radius s centered at H, then onto the disk. Use H itself as fallback for a missing report before disk projection. Neither operation increases error on the good primary event by the Euclidean nearest-point inequality (the residual has nonpositive inner product with every feasible displacement from the projection). On the complement charge loss four. The ideal no-extra-fault contribution scaled by N=100000 is thus below 3.929 + 64N/2.7^24, retaining all 856 allowances. More explicitly couple to the pre-interface experiment, charge any interface error and uncorrectable walk once at loss four as in 856, and use the ideal H elsewhere. No conditioning of the concentration bound on label success is required.

Allow an extra terminal corruption with arbitrary secondary report and intact primary path, audit and decoder. Couple to the original run until corruption. Even on a corrupted run the final distance is at most s+‖H−a‖ before charging interface errors. For occurrence independent of ideal H at fixed parameter with probability at most 1/40000 the extra scaled cost is at most N(s+0.011)²/40000 by Cauchy–Schwarz. The total is below 3.94. If corruption selects records adversarially with probability at most 9/1000000, charge N(2s)² times this probability on the good event and the same single tail charge elsewhere. Again the total is below 3.94. Selection may concentrate on extreme primary records, so the independent averaging argument cannot be used there.

No extra electrons or secondary measurements are required. Protecting two signed sums in [−75010,75010] takes 18 bits each plus trusted arithmetic and routing. The probability budgets are assumptions, not estimates. Total record replacement bypasses this protection exactly as in SRL2. The comparison is to the individual lower bound in 856 on the same disk, not a macroscopic advantage or an experimental guarantee.

## OPEN

Can the retained sums themselves certify a useful fault envelope by cross-checking independent blocks without an oracle flag? Price common-mode drift and finite-precision decoding. Priority and all four gates remain open.
