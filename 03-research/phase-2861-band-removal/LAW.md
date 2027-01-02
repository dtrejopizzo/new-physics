# Deleting an upper band and pricing the whole experiment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [finite support ambiguity](../phase-2860-count-fibres/LAW.md), [harmonic bank](../phase-2856-autonomous-bank/LAW.md), [table](../phase-2854-uniform-clock/LAW.md), [filter](../phase-2851-filtered-drive/LAW.md). Reopen 2860-7 by deleting an entire prescribed band of the existing implementation. Distinguish testing its significance from exhibiting a significant band. The distance threshold is a local audit criterion.

## BR2861A · CONDITIONAL · Comparison
Use the AB2856 ideal rotations, gate, static uncertainties and 48 fractional bits. Compare N=120000 to N=65000 in its sine construction and separately to bare deletion of indices 65000 through 119999. Retain the same rounded cubic reference, independent .8 output transmission and the full CS2848 thermal and calibration range. Assume the specified linear dynamics even for the diagnostic bare deletion. No saturation is modeled. All comparisons use identical preparation and actuator parameters.

## BR2861B · PROVED · Sharper kernel moment
Write x=2πs/4 on the principal period, y=1−cos x, a=π/(N+1). Under the normalized kernel of AB2856C the mean of y is 1−cos a. By Parseval the second moment of y is the squared sequence norm after applying identity minus the average of the two shifts to the zero-padded sine weights. On the N interior indices this multiplies by 1−cos a. The two exterior coefficients each have magnitude half the first weight. Hence

    E y² = (1−cos a)² + sin²(a)/(N+1).

Taylor's bound x²≤2y+x⁴/12 and the sine chord x²≤π²y/2 give E s² ≤ (2/π)²[a²+(π⁴/48)(a⁴/4+a²/(N+1))]. Apply this moment to both the support tail and integrated approximation tests of AB2856. Positivity still preserves peak and slew before gating and rounding.

## BR2861C · PROVED · Bare deletion
For period four let P be the mean-zero primitive of the unrounded removed harmonics. Two integrations by parts in the sense of measures bound each complex vector coefficient of the cubic by V/(4ω_j²) with ω_j=πj/2 and V the total variation of its derivative. The kernel multipliers have modulus at most one. Parseval in ordinary period measure and the integral test give

    ||P||₂² ≤ (V²/10)(2/π)^6 (65000−1)^−5.

For gate g, gP'=(gP)'−g'P. The exponential impulse response at rate p has derivative measure norm 2p including its initial atom. Thus the delivered L¹ cost before gain is at most (4p+2)||P||₂ by Cauchy–Schwarz, since ||g||₂≤2 and ||g'||₂=2. Add four times the original uniform rounding bound for discarded coefficients and apply the same gain and 1.265 transfer as AB2856. This test does not bound the slew of a sharp spectral truncation.

## BR2861D · PROVED · Experiment distance
Let δ bound the post-loss Hilbert–Schmidt row difference. At a common accepted endpoint or off trial the covariance C=AA* has A=K√R for the incident positive contraction R. Then ||A−B||HS≤δ for the two devices and ||A||,||B||≤√.8. We have

    ||√(AA*)−√(BB*)||HS ≤ √2 δ.

Indeed apply absolute value to the Hermitian off-diagonal dilations of A,B. In the two eigenbases the squared HS difference is the sum of squared eigenvalue differences weighted by squared basis overlaps. Absolute value contracts each difference. The dilation costs twice the squared HS norm and one diagonal block suffices. Restrict to the finite combined row span. For C'=BB*, the difference of the vacancy roots solves a Sylvester equation with RHS C'−C and left and right multipliers bounded below by √.2 I. Diagonalizing separately gives HS difference ≤2√.8 δ/(2√.2)=2δ.

Stack √C above √(I−C). The two orthonormal columns define a normalized exterior product purifying the observed gauge-invariant state: tracing out the lower modes gives covariance C and double probability det C by the two-row minor, which fixes the two-mode state. Telescoping the wedge gives vector distance ≤√12 δ. This bound extends to common mixtures and herald-only failures by orthogonal flags. For independent uses multiply the overlaps, aligning phases so each is real and at least 1−6δ². For adaptive classical commands purify each common instrument, retaining an inaccessible history copy. On each history branch the two fresh preparation vectors have the same overlap bound. The change of global overlap per step is at most 6δ² by summing products of branch norms and applying Cauchy–Schwarz. Thus even with retained quantum outputs the trace distance (half trace norm) is bounded by √(12n)δ, using the pure-state formula and contraction under discard. This argument assumes fresh preparations and no coherent queries across commands.

## BR2861E · NUMERICAL · Two different tests
The [check](checks/control.py) regenerates the cubic table, derivative variation and both kernel budgets. It uses 4·317 as a conservative upper bound on √(12·100000). [Results](experiments/control.txt) give total response errors below 351.167 ppm for the original and 364.107 ppm for the replacement. In comparing them add only the two extra errors against the same filtered table. The entire experiment distance is below .030048 for the replacement and .007445 for bare deletion. Both fall below .05. The latter upper bound rules out a .05 effect from this band under A even before compensation. No exact equality is asserted.

## BR2861F · CONDITIONAL · Resources
The replacement passes both command caps and the 365 ppm contract, retaining [CS2848](../phase-2848-coupled-slopes/LAW.md)'s risk below .002021337. It uses 64999 rotation pairs and 29119776 coefficient bits. Its highest scheduled frequency is 64999/(4T), below 346 THz for 47 ps. This is a sufficient design. The actual rounded coefficient image, experimental realization and sharp-cutoff slew are unverified.

## BR2861G · OPEN · Next test
No operationally significant band was replaced at the chosen threshold. Seek the first deletion that provably changes a calibrated observable using a lower witness, rather than treating a failed upper estimate as evidence of significance. Reoptimization remains open there.
