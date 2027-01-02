# Streaming readout with a surviving electron

## Record check
[Design](DESIGN.md), [screen](bibliography/), [1457 gate family](../phase-1457-charge-decoder/FINAL-MEMO.md), [3010C–D](../phase-3010-distributed-reference/LAW.md), [3011E](../phase-3011-reference-drift/LAW.md). Reopen 3011-7 with a particular interaction set and error model.

## RC3012A · CONDITIONAL · Interface
Keep the distributed input, flagged erasures, common drift before decoding and independent graph of 3010–11. Assume nondestructive flags, ordered access to survivors, empty auxiliary rails, lossless passive multiports, pair phases exp(iα n_a n_b) between distinct rails and ideal counting. The two-mode interaction Hamiltonian ℏg(t)n_a n_b generates this phase when the integral of g is −α modulo 2π. Each group has fixed occupation one. Even within-group hopping and intergroup densities act as ordinary local matrices and diagonal products in fixed group order. No particle exchange between groups is required. This assumes exact mode selectivity.

## RC3012B · PROVED · Fold
For M≥1 survivors expand the first electron's rails 0,1 to a 512-path register initially supported on those paths. At step t=2,…,M add the incoming bit b modulo 512 to the register, preserving b. At resulting count j rotate the bit by the real matrix with rows (cos θ,sin θ), (−sin θ,cos θ), where sin θ=√(j/t), θ in [0,π/2] for j=0,…,t. Count the bit. On any one report a uniform random phase and stop, retaining that trial. For zero survivors report uniform too.

A normalized symmetric weight-j state splits on its last bit with coefficients √((t−j)/t), √(j/t), by counting strings. Induction therefore gives register j and outgoing zero with certainty at exact settings. The total never wraps. A final negative-exponent Fourier multiport and path count give 3010C (report the positive grid angle). Thus this circuit attains the parallel optimum, including arbitrary mixtures from tracing lost slots.

## RC3012C · PROVED · Resources
Diagonalize the cyclic shift in a passive Fourier basis. Its nontrivial eigenphases conditioned on bit one cost 511 density phases per step. Diagonalize all real rotations in the same circular bit basis. Their two eigenphases ±θ_j are a passive register phase plus a relative 2θ_j up to sign, requiring at most t pair phases for j=1,…,t. Set unused blocks to identity. The worst direct count is 499×511+sum(t=2,…,500)t=380239 per station. This uses 998 register transforms plus one final transform, two bit basis changes per step and passive diagonal phases. No extra probe electron enters. For serial isolated pair pulses with |g| bounded by G, each shortest angle α costs at least |α|/G time. Shift phases alone thus require 499×256π/G at full survival since the sum of distances of the 512 roots from zero in angle is 256π. Parallel coupling changes this time bound.

RETRACTED · 2027-01-02. The original 128π sum counted only half of the angular distances. The corrected 256π sum above is checked in [3013B](../phase-3013-timed-register/LAW.md). Gate count unchanged.

## RC3012D · PROVED · Quadratic score protection
Let each effective real rotation angle differ by at most e<1/√500 radians. Errors can vary with step, count and flags but are independent of unknown phase and drift. All other operations remain exact. On the all-zero branch a symmetric input of weight j still maps to register j with real amplitude A(t,j). Initially both amplitudes equal one. With θ as above and actual angle u,

    A(t,j)=cos θ cos u A(t−1,j)+sin θ sin u A(t−1,j−1).

Omit absent terms. Both coefficients are nonnegative since interior angles are at least 1/√500 from either endpoint by sin x≤x, and at endpoints only the matching term contributes. They sum to cos(u−θ). Induction and contraction give cos(e)^(t−1) ≤ A(t,j) ≤ 1.

For each erased string the unnormalized survivor Dicke amplitudes before phase encoding are nonnegative by 3010C. The Fourier first moment retains only adjacent products because 512≥M+2. Each such term is multiplied by A(M,j)A(M,j+1). Failure contributes zero to the moment, without conditioning the risk on success. Hence the real score before drift averaging is at least cos(e)^998 times the ideal one for every phase and flag pattern after summing erased strings. For M=0 both scores vanish. Independent centered Gaussian drift of deviation s multiplies the score by exp(−s²/2). This controls the graph rotation cost by the same real-moment argument as 3010E.

## RC3012E · NUMERICAL · Joint budgets
At five percent independent loss, [exact arithmetic](checks/control.py) uses 1−x²/2 for each cosine and 1−s²/2 for the Gaussian factor. The [output](experiments/control.txt) certifies the nominal upper bound below .001604 at (s,e) in microradians (0,195), (5000,110), (6160,13). These illustrative post-design choices are sufficient. The 100000-pair comparison counts probes, not operations.

## RC3012F · NO-GO · Unrestricted phase errors
Insert a passive register phase exp(i j β) just before the Fourier transform. Even at e=0 this changes the apparent phase by β on every component, leaving all intermediate counts unchanged. At β=π it reverses the ideal score. Real mixing tolerances alone cannot guarantee robustness to arbitrary coherent phases.

## RC3012G · OPEN · Physical bottleneck
The serial time bound and the coherent register requirement must be confronted with storage diffusion, gate timing and phase errors. No device feasibility, passive-only implementation or optimal gate count follows.
