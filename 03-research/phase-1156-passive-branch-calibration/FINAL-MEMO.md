# CLOSED · Move calibration behind the exchange

## Record check

Reopen [1155-2](../phase-1155-internal-reference-cost/FINAL-MEMO.md). Calibrate the actual terminal measurement after [1153B](../phase-1153-calibrated-disk-aperture/FINAL-MEMO.md), not an arbitrary upstream channel. [Checks](checks/) and [search](bibliography/).

## PBC1156A · PROVED · Branchwise identity

Use M=D² selected tails, q=1/(4n₀) for n₀ total tails, a=3/4, p=1/4, known source populations and t. In the unsigned source the diagonal block at any one selected tail on rail two is qI/(3D) since the diagonal block of VV* is I/M. Work first with vacuum residuals. Keep the passive exchange with one auxiliary, resolving Bob in the eigenbasis of U_j. Keep zero scores on failures and require the same particle totals as 1153. For each monitored sign, j and Bob outcome λ, the unnormalized surviving head 3 and w block after sign correction is

    F [ a          t conjugate(xλ) ]      F=p²/(12DM).
      [ t xλ       Mq              ]

Indeed the two branch amplitudes are 1/(2√M) and 1/2, the incident cross entry is txλ/(3D√M) and both particles must survive. The other heads have no cross entries and are untouched. Using unnormalized branches avoids estimating any rare conditional probability.

Allow either terminal setting to be an unknown fixed bounded score measurement depending arbitrarily on the complete branch, with |score|≤1. It must be the same on signal and calibration shots given that branch and setting. Let b+tAx denote the two vacuum means. Assume σ_min(A)≥s>0, for instance s=1/96 if the operator error from the ideal I/48 is ≤1/96. The ideal slope follows by summing 2F over 2MD branches. No individual branch lower bound is required.

For b randomize the sign of w. On independent calibration shots do the same dephasing then choose a fair sign σ. Mix head 3 and w with columns (1,σξλ) and (−σ conjugate(ξλ),1) divided by √2 for ξ=1,i. Subtracting the minus output state from the plus gives precisely the off-diagonal direction with lower entry F(a−Mq)ξλ. Thus report 2σ times the observed score divided by a−Mq to estimate Aξ. Its magnitude is ≤4 since M≤n₀. This is an identity for each branch before the unknown terminal measurement. No register reset, upstream pilot state or two-bank gate is used. The trusted rotation, Bob measurement and feedforward remain resources. The extra mixer is a passive two-mode unitary, with mixing angle π/4 and branch-dependent phase.

## PBC1156B · PROVED · Counted risk at a fixed positive band

For N≥16 put K=M+3+D and k=8K+ceil(log₄ √N). In [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md) take C=128K+8k. The same central interval and transform bounds apply since C≥8k. The narrower design band C±32K fits inside [3C/4,5C/4] in ET/(2πℏ), so a fixed physical band with center twice its width W suffices with TW/(2πℏ)=C/2. The chance of nonvacuum residuals is at most 4K 4^(−k)/3 ≤ 1/√N. This suffices even for arbitrary bounded responses on those residuals. The design and encoded input modes may depend on N.

Allocate n=floor(N/8) independent trials each to the two signal means y, two dephased means b and four signed pilot entries. For a scalar bounded by B its sample mean squared error relative to the vacuum target is at most B²/n+4B²/N≤2B²/n by mixture bias. Therefore

    E||Â−A||² ≤128/n,    E||ŷ−b̂−tAx||² ≤16/n.

Fit v in the unit disk minimizing ||ŷ−b̂−tÂv||. Comparing to x and using the triangle inequality gives ts||v−x|| ≤2(||ŷ−b̂−tAx||+t||Â−A||). Risk is at most 8(16+128t²)/(nt²s²). Use zero when this exceeds one or N<16. The [1152](../phase-1152-continuous-coherence-budget/FINAL-MEMO.md) lower bound applies since every calibration shot uses a copy through a parameter-independent instrument. This gives the capped inverse-square rate uniformly in D for fixed s. The explicit upper bound remains vacuous at 100000 trials for the ideal slope.

## PBC1156C · NO-GO · Location of the phase reference

An unknown common tail rotation before exchange maps x to vx. Replacing x by ux and v by v conjugate(u) gives identical input states for every unit u and hence identical data for every branch calibration. At x=1 and u=−1 the absolute squared minimax risk is one by averaging the two risks and using zero. This excludes extending A to arbitrary upstream drift. It also explains why the product synthesis price in 1155 survives. The present pilots depend on an already executed instrument.

## Next decision · OPEN

Is the logarithmic aperture overhead avoidable at fixed collector by estimating the actual residual response? The present argument pays for suppression, not a necessity theorem. Memory lifetime, switching bandwidth and a useful finite-shot advantage remain unverified.
