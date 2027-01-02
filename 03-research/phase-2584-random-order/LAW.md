# Random order cancels the imaginary drift moment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PD2583](../phase-2583-parity-drift/LAW.md), [SR2581](../phase-2581-signed-risk/LAW.md). Replace a single common offset with a different origin at every adjacent pair. The slot feedback remains uncalibrated.

## RO2584A · CONDITIONAL · Timing
Keep PD2583 with independent blocks and preset arbitrary odd feedback. Make n=12500 groups of two adjacent blocks, one signal and one standard in fresh fair random order. There are four two-electron slots per group. Let the two chronological baseline phases be θ_j and θ_j+Δ_j. They are preset independently of the order, with no constraint between groups. The signal adds β. Both slots within a block share the baseline before parity feedback. Keep independent survival, a constant delay and the same contrast throughout. Each block chooses cosine or sine independently fairly, using the selected axis on both slots. Source and instrument controls must not imprint the order on the baseline. The estimator knows the assignments.

## RO2584B · PROVED · Direction
Let W be PD2583B's parity-weighted score with |W|≤1+b, E W²≤V and ungated mean Q times the selected quadrature, Q=p q(1+A). Set Z=2W for cosine and Z=2iW for sine. Form D_j=Z_signal conjugate(Z_standard). Conditional on order, the two blocks are independent and E D_j=Q² exp(i(β±Δ_j)). Therefore after order averaging the mean of the sample average is R exp(iβ), R=Q² average_j cos Δ_j. Estimate β by its argument with a fixed convention at zero.

For any unit real projection of D_j the second moment is at most v=8V²: equal axes yield a real product and unequal axes an imaginary one, each with probability half, with conditional second moment at most 16V². The centered projection has absolute value ≤L=4(1+b)²+1. No angular distribution for the drift is required.

## RO2584C · PROVED · Finite angular bound
In coordinates rotated by −β write the sample average as R+X+iY with centered X,Y. For R>0 on X≥−R/2 squared chord loss is at most Y²/(R+X)². For t≥−1/2,

    (1+t)^(−2) ≤ 1−2t+8t²,

by multiplication (the difference numerator is t²(2t+1)(4t+5)). The polynomial is nonnegative on the whole line, so its expectation weighted by Y² can be taken unconditionally. Independence across groups gives E Y²≤v/n, |E XY²|≤Lv/n² and E X²Y²≤L²v/n³+3v²/n². Indeed singleton indices vanish, leaving only one repeated index or two pairs, and cross moments are bounded by Cauchy. The one-sided tail at −R/2 is bounded by exp(−nR²/[8(v+LR/6)]) by Bernstein: for each centered radial summand the exponential series beyond first order is bounded by λ²v/[2(1−λL/3)] using k!≥2·3^(k−2) for k≥2. Multiply the moment bounds using 1+x≤exp x and take λ=(R/2)/(v+LR/6) on the negative tail.

Hence the ungated risk is at most

    v/(nR²)+2Lv/(n²R³)+8(L²v/n³+3v²/n²)/R⁴+4 exp(−nR²/[8(v+LR/6)]).

All terms decrease with R. Add the PD2583D gate allowance over 50000 slots. For any fixed positive lower cosine mean the bound vanishes with growing n if the gate allowance also vanishes.

## RO2584D · NUMERICAL · Same incident budget
At PD2583D parameters the [certificate](experiments/control.txt) gives worst chord risk below .00889 if the mean cosine is at least .68. A sufficient condition is root mean square wrapped increment ≤.8 rad by cos x≥1−x²/2. This permits arbitrarily large cumulative drift. The local PPT minimax risk remains above .01 by restriction to constant baseline and SR2581's fixed interaction. Random schedules independent of that prior preserve the lower bound by conditioning. The ratio bound concerns the whole class, not every fixed phase trajectory.

## RO2584E · NO-GO · Zero cosine and order leakage
For this adjacent design even full quantum access cannot uniformly identify β over the class allowing mean cosine zero. Choose independent uniform first origins and independent increments ±π/2 fairly before the order coins. Changing β by π, reversing every increment and shifting the first origin by π exactly when the first block is signal keeps both encoded phases fixed modulo 2π for either order. Conditional on each order the transformed prior on baselines is unchanged, so the averaged input laws agree including the order log. Feedback may be fixed identically. Opposite squared chord losses sum to four, giving minimax risk two by averaging and uniform guessing. This establishes a consistency boundary for classes specified only by a nonnegative lower mean cosine, not a finite threshold at .68. If the baseline can depend on the assignment, even a small positive increment allowance ε<π/2 permits offsets ±ε on signal blocks alone hiding two β values separated by 2ε. Averaging these two chord losses gives a lower bound 2−2cos ε.

## RO2584F · NUMERICAL · Replay
[Checks](checks/control.py) verify rational risk bounds and both discrete order symmetries. No measured switching error or priority clearance.
