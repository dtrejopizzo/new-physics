# A filled-port comparison near a thermal Fermi edge
## Record check
[Screen](bibliography/), [TC2721](../phase-2721-thermal-carrier/LAW.md), [SR2720](../phase-2720-stationary-replicas/LAW.md). Reopen 2721-3 and 2721-6 by factoring the whole incident-band experiment before restricting access.

## EE2722A · CONDITIONAL · Experiment
Keep TC2721 including the mixed incident disk, known blocking on B, unknown stationary drift outside B, unchanged source on all accepted trials and full-field separate oracle. Fix μ>0 and T>0. Choose B just above μ with 1/2−e≤F≤1/2, e=1/100000. It may be arbitrarily narrow. Allow a sufficiently long finite aperture and ideal collective readout. Units and local trace cost as in TC2721.

## EE2722B · PROVED · Full-field erasure comparison
More generally let F≥b on B, l=1−b>0, L=1−F and d=tr(U*LU)/2>0, with U*LU diagonal as before. For a pure incident f=Uψ, accepted addition gives a quasifree update L|f〉〈f|L/〈f,Lf〉 by the bordered Wick determinant. First form instead the normalized blocked vector g=√L f/√〈f,Lf〉 (omit zero weight components). On the band with constant background bI add l|g〉〈g| to its covariance. Mix each field mode with a filled ancillary field via the one-particle isometry x↦(√(L/l)x,√(I−L/l)x). The induced CAR embedding preserves anticommutators. Product quasifree expectations give output covariance F plus the required update by direct multiplication. Outside B append the unchanged independent bath. Thus every full-field POVM pulls back through a parameter-independent channel.

Before this channel only span(√L U) matters. In that plane g is occupied with certainty, its orthogonal companion with probability b. Therefore the state is a flagged single particle of weight l and a fixed double of weight b, times a common spectator. Averaging with accepted weights gives single-sector density √L UρU*√L/d. Its planar Fisher trace is at most one by the positive-effect argument of TC2721C (normalization constant on the disk). Revealing the flag only helps, hence separate Fisher trace ≤l per accepted copy even with feedback. Local cost ≥4/l. Here l=1/2+e is allowed, so cost exceeds 7.99. This flag belongs to the comparison experiment, not necessarily the physical detector.

## EE2722C · PROVED · Finite near-edge design
Take four translated pairs of smooth disjoint orthonormal time bumps, modulated at an interior carrier of B. Let P denote these eight columns and J include the first pair. By dilating the envelopes and their spacings together, the total spectral mass outside a smaller interior interval around the carrier can be made ≤e²: derivative norms of normalized unmodulated envelopes scale inversely with dilation, so use the Plancherel tail estimate of TC2721B. Filter PJ smoothly inside B, identically on the smaller interval, and polar normalize. Rotate U and each pair as in TC2721B. Then ||U−PJ||≤2e and ||P*FP−I/2||≤e+e² by splitting inside and outside B.

Put A=P*LU/√d. Since 1/2≤d≤1/2+e and the derivative magnitude of x^(-1/2) there is ≤2, ||A−J/√2||≤5e (numerator error ≤2e). For any pure ψ its selected covariance K differs from K₀=I/2+Jψψ*J*/2 by at most δ=1/1000 in operator norm: replace d by the pure acceptance in the same bounds and expand the outer product. At θ=0 the averaged covariance differs by ≤δ from I/2+JJ*/4 using A directly.

## EE2722D · PROVED · Readout and fluctuations
Use D_X,D_Y equal to first pair Pauli minus the average on the three other pairs. These are second quantizations of block matrices with weights (1,−1/3,−1/3,−1/3). Stationarity cancels background means exactly. Subtract the known signal intercept. The response has smallest singular value ≥1/2−δ by expanding A around J/√2 against unit Pauli combinations as in TC2721D (error ≤5e(√2+5e)).

Allow independent rotations of the Pauli axes in the four blocks. For the resulting one-body matrix H, ||H||≤1, trace norm 4. In each pure component Wick gives second moment

    tr(H²K)−tr(HKHK)+(tr HK)².

At K₀ it is 2/3: every pair has single probability one half, controls have zero means and factor. The first two terms change by at most 4δ and 8δ respectively. The squared mean changes by ≤4δ(1+4δ), since the ideal magnitude is at most one half. Thus all such moments are ≤V=2/3+17δ including after mixing. At center the means for all axes have magnitude ≤4δ. This avoids assuming independence of actual translated ports.

## EE2722E · PROVED · Finite joint measurement
Use the TC2721E Gaussian pointer with the actual weighted D_X sum as pointer generator with variance αN, α=1/25. Read the four summed Y blocks sharply afterward. Correct each block of weight w by exp(w²/(2αN)) before combining with weight w. This exactly restores every mean under the common Gaussian rotation u of variance 1/(4αN). The first scaled variance is ≤V+α.

For the second readout put R=exp(1/(2αN)). Conditional on u the corrected weighted observable divided by R has block magnitudes at most the original ones, so the D bound applies (or mix opposite axes by convexity of the squared norm). Its corrected conditional mean has derivative bounded by 8δR: differentiate each axis at angular speed 2w and use the center covariance error with trace norm ≤8R. Thus the second scaled variance is ≤R²(V+16δ²/α), using variance about the value at u=0. After response inversion total cost is at most

    [V+α+(V+16δ²/α)/(1−1/(αN))]/(1/2−δ)² < 6

for N≥1000 by the exponential series and [exact endpoint](experiments/control.txt). This beats every separate receiver on the same accepted copies.

## EE2722F · PROVED · Scope
The comparison is possible arbitrarily near half filling at fixed positive temperature. The aperture may grow without bound along the narrowing-band sequence. Blocking reduces the separate information ceiling relative to vacuum. This is not evidence that adding the sea improves absolute precision. Persistence under imperfect storage or unknown in-band response remains open.

## EE2722G · NUMERICAL · Control
[Checks](checks/) verify scalar margins only. B–F DERIVED, priority open.
