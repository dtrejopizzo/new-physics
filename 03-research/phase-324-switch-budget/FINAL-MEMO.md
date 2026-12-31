# CLOSED · Paying for a finite switch

## Record check

[323-1](../phase-323-port-randomization/FINAL-MEMO.md) reopens with guard slots and imperfect routing. [Search](bibliography/). Priority OPEN. Block lengths and calibration counts were selected by a deterministic grid after choosing the risk bound. The response example and failure radius are model tests, not device specifications.

## SWB1 · PROVED · Simultaneous delay and contamination bound

Keep PRS1's continuous signal family, known plane and oblivious baseline drift. Use B blocks, each with d empty guard slots followed by L active slots. Independently toss one fair assignment sign per block before the guard, even if the preceding sign agrees. Insert m uniformly sampled control positions among N=BL active positions independently of signs. Use the same single-port controls, sign-corrected difference, one-bit carry and clipped estimator as PRS1. Guard and padding messages are fixed. One final slot flushes the carry. Require B(d+L)+1≤100000. Thus active times are deterministic, which matters against time-dependent baseline errors.

First consider ideal settling. Conditional on control positions, after averaging over the block sign each signal has the same mean as in PRS1. For distinct signals in one block the covariance is the product of the two unsigned differential offsets by conditional independence. Each offset has magnitude at most R=.02(1−.9S) with S=a+b. Different blocks have zero covariance. Single-port controls are independent of signs. With n=N−m, G=.78, D and v as in PRS1 using the active counts, the unprojected risk is bounded by

    U = [D+(L−1)R²]/(4nG²c²) + .64v/G².

Indeed at most n(L−1) ordered pairs share a sign. The same proof works with the upper bounds on D and R used in the check.

Allow any actual conditional report law within total variation ε of its nominal law at each active slot, given the public design and full past. This includes setting dependence and temporal memory within that envelope. Couple each actual report to a fresh ideal report sequentially, matching the common mass (sum of pointwise minima) and drawing residuals separately. Thus each mismatch probability given the coupled past is at most ε. In any designated group of k slots the mismatch fraction has second moment at most ε²+ε/k by conditioning each ordered pair on the earlier mismatch. The carry transmits the exact sum on either path, even if the bit strings differ widely.

Write q(k)=√(ε²+ε/k). The signal average changes in RMS by at most 2q(n), the clipped calibration by at most q(m). To avoid assuming independence of the perturbed denominator, write the unprojected error as the signal average minus 2cθ times the estimated gain, divided by twice c times that gain. Bound the denominator below by 2cG. For the ideal numerator divided by 2cG the PRS1 variance and bias calculation gives the same U. The triangle inequality and final clipping therefore give

    MSE ≤ [√U + q(n)/(cG) + .8q(m)/G]².

The [integer and rational check](checks/guard.py) rounds square roots upward. The [receipt](experiments/guard.txt) lists guard d, blocks B, length L, controls m, padding and upper MSE in millionths at ε in {0,50,100,150,200} parts per million. Each row minimizes the bound at 100 ppm over the tested grid, not all policies.

At d=10, B=909, L=100, m=2000 there are 88900 signals, 9090 guards, nine padding slots and one flush. At ε=.0001 the risk is below .002470 versus the fixed-wiring floor above .002562 in PRS2. Even if the fixed class is enlarged by contamination, its minimax floor holds by inclusion of nominal laws. At zero contamination d=60 also suffices with the indicated longer blocks. These are sufficient points, not maximum tolerable delays. The comparison is for slope alone and charges no switching energy.

## SWB2 · CONDITIONAL · First-order response

Suppose a lossless two-mode mixer acts on each signal by exp(−iα σ_x) with target angle 0 or π/2. Assume the real covariance in the balanced bright basis of JSL1, no mixing across copies and stationary targets during each active block. The off-diagonal is real, so the imaginary cross term drops out of the output occupations. The means become tS±cθ cos(2α). The double probability is unchanged by determinant invariance, and only the two discordant cells change oppositely. At angular error δ the ideal-label total variation is |cθ|(1−cos(2δ))≤.024δ² by JSL2. Independent classical flips contract this by the triangle inequality. Assume controls bypass the mixer.

If the angle obeys τ dα/dt=target−α, starts within the target interval and is sampled after d guard periods of length Δ, then |δ|≤(π/2)exp(−dΔ/τ). At d=10 and τ≤3Δ the induced distance is below 76 ppm by a positive Taylor lower bound on exp(20/3). This leaves at least 24 ppm for additional conditional report error. No measured Δ or device response has been supplied. Quadratic attenuation relies on the real coherence and the specified rotation axis.

## SWB3 · NO-GO · Arbitrary contamination can erase the sign

Fix t=.5, both nominal flips .1 and θ=±.051. In either setting take the actual signal law to be the midpoint of the two nominal laws. Controls remain unchanged. The discordant probabilities shift by opposite amounts of magnitude .8c·.051, and the concordant cells agree. Thus ε=.001224 suffices since c<.03. The transcript distributions coincide for every choice of assignment and control timing in this measurement family. Averaging the two squared errors gives at least .051²=.002601, excluding a uniform .002562 guarantee. This is an adversarial conditional-law example, not a claim that first-order lag realizes it.

## OPEN

Price time-dependent mixing inside a finite electron capture aperture. A sampled two-mode rotation need not describe a varying scattering matrix acting on the full continuum. Bound leakage into unobserved temporal modes and check whether the quadratic response survives.
