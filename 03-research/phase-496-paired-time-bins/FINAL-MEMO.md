# CLOSED · Shared phase cancellation by paired time bins

## Record check

[495-1](../phase-495-continuous-drift-rate/FINAL-MEMO.md) reopens with a second delay setting. [Search](bibliography/). Priority OPEN. The variation bound, bin count and use of the actual mean to sharpen variance are post-design. The first separate worst-case variance bounds gave an inconclusive risk ceiling above .11.

## PTB1 · PROVED · A shared time profile and two signed measures

Keep CDR1 including exact common timestamps, fixed translated envelope and fresh attempts. Use [CPR1](../phase-492-conjugate-phase-readout/FINAL-MEMO.md) delays zero and d in [.03,.0301]. Assume the *same* unknown repeated phase multiplier q(x)=exp(−iδ(x)) in both readouts at output time x, with matched quadratures within each setting. This is a different nuisance model from independent offsets at the two delays. The reference channel has zero geometric delay but retains the phase element.

For N=5n use n direct attempts, then m=2n per delay. Let ŷ be the earliest registered direct time, declaring failure if none. Except with probability ≤exp(−np), 0≤ŷ−y≤.0005 for true start y, where

    p=.8·.996·.96 A²·.0003,    A²=1/.0592.

Indeed integrate the squared ramp through .0003 and the next .0002 of plateau, using the CTS supply floor. Select I from ŷ+.031 to ŷ+.059 of length W=.028. On success, both delayed endpoints lie in the two different nominal plateaus throughout I and both zero-delay endpoints lie in the second plateau. No estimate of the phase profile enters localization.

Per shot choose a fresh fair quadrature (real or imaginary), preparation sign and π flip as in CPR1. Multiply the signed score by 2 for the real quadrature or 2i for the imaginary one. Retain it in the bin of the recorded time, assigning zero for absence or outside I. The complex mean densities for delayed and reference records respectively are

    exp(iφ) a(x) q(x),       b(x) q(x),     10.5 ≤ a,b ≤ 17.

The bounds follow from the CPR1 derotation by 7.3 radians and no derotation at zero delay. The delayed phase step lies between 6.9 and 7.7, giving a rotated factor at least .918 after STW1 approximation error. Both endpoints have squared envelope in action coordinates at least .96 A²·.9999. The port sum density is ≤17 for either setting. The amplitudes a,b are uniformly Lipschitz on I independent of q: they are products of bounded Lipschitz envelope factors and fixed polynomials times exponentials composed with cumulative action of bounded derivative, with gain in a compact interval. At population level the argument of the product of the first density and conjugated second identifies φ almost everywhere, even for measurable q.

## PTB2 · PROVED · Finite-bin cancellation and variance

Partition I into K equal bins of width h=W/K. Let X,Y be the complex vectors of bin-wise sample means from independent settings. Use

    T = Σ X_j conj(Y_j)/(Wh),      estimate = arg T.

Count a zero statistic as failure. Condition on successful localization and its value. Write R+iJ=exp(−iφ) E T and P for the same real expression with q replaced by one. In each bin the integral kernel is a(x)b(y)q(x)conj(q(y)). If q has total variation at most V in complex chord distance on I, then

    R ≥ P−289 V/K ≥ 10.5²−289 V/K,       |J| ≤ 90 V/K.

Indeed |q(x)conj(q(y))−1| is at most the bin variation. For the imaginary part antisymmetrize the weight to (a(x)b(y)−a(y)b(x))/2, of modulus ≤(289−10.5²)/2<90. Sum bin variations. In particular a real phase lift of variation ≤V suffices, including jumps.

Each one-shot vector has at most one nonzero entry and its second-moment matrix is diagonal bounded by 68h times identity. Hence each sample covariance is bounded by 68h/m times identity. Expanding the statistic about the two means leaves two linear terms and a product of centered errors, pairwise uncorrelated by independence. The product term before division has second moment at most K(68h/m)² by taking a trace. For the linear terms bound the squared norms of the means by those with q=1. In each bin the two positive integrals have ratio between 21/34 and 34/21, so the sum of their squares is at most c=34/21+21/34 times their product. Consequently

    E|T−ET|² ≤ 68c (R+289 V/K)/(mW) + 68² K/(m² W²).

This bound allows arbitrary dependence among bins of the same shot. The cross products do not create m² independent samples.

## PTB3 · PROVED · Paid finite example and sharp sample order

Take N=100000, K=1024, V=10. Let R₀=10.5²−289V/K and β=90V/(K R₀). The angular bias is ≤β. For θ=.18−β, leaving the θ sector of the mean requires complex error at least R sin θ. Divide the PTB2 variance by R² sin² θ and apply Markov. The ratio decreases with R, so substitute R₀ after dividing. The [check](checks/bins.py) and [receipt](experiments/bins.txt) bound the bias by .008182 radians and total failure including localization below .055570. On success the circular radius is .18 and the [CPR3](../phase-492-conjugate-phase-readout/FINAL-MEMO.md) one-sided thermal rule remains within .04. These are phase and cost guarantees, without a separate real-mixture witness. Relative timing registration and equality of the phase profiles are design promises. The direct trials locate the pulse and do not calibrate a differential clock error.

For fixed V choose K of order √N. The bias is O(N^(−1/2)), R stays bounded below and variance is O(1/N). At any fixed failure level below 1/4 the matching lower order follows by restricting to constant offsets and using the CPR2 overlap bound. This includes the Lipschitz model whose single-delay rate in CDR4 was N^(−1/5). The new comparison gives information about the nuisance where the other channel carries phase contrast, away from the zero.

More generally the same order holds for any fixed uniformly equicontinuous class of unit phase multipliers. If bin oscillations are ≤ω(h) tending uniformly to zero, then R≥P−289ω(h). The antisymmetric weight is at most 17h times the common Lipschitz bound of a,b by adding and subtracting a(y)b(y). Thus |J|=O(hω(h)) even for a very slow modulus. The variance argument uses P≤289. This order statement does not require knowing the modulus to choose the bin count, but a uniform finite threshold requires quantitative class bounds.

## PTB4 · NO-GO · Shared continuity alone is insufficient

Even with known start, fix the nominal shape and compare φ=0 and π. The two settings are used on distinct fresh electrons with time and port detection only. Give the device ideal detectors for the converse. A lossless output time, or no emission, can be drawn before the port label because the port sum cancels interference. Its density is bounded by 17 independently of φ and q. Direct tags also have phase-independent law. Detector losses can be applied afterward.

Partition the unit time interval into K cells and choose independent uniform instrumental phases per cell, held fixed across both settings and all trials. Smoothly interpolate their real angles in transition strips of total length ε using flat-ended smooth steps. The profile is shared and smooth for every draw. Until a time enters a transition strip or revisits a cell, the fresh phase averages the port interference to zero. Thus the two prior mixtures can be coupled identically up to this event by deferred independent phase sampling. Even for adaptive setting choices the bad probability is at most 17Nε+17N(N−1)/(2K) by the conditional time density bound. The pulse and delayed support may be chosen strictly inside the unit interval. No-emission outcomes require no cell. Send ε to zero and K to infinity at fixed N. The mixture TV tends to zero, forcing worst failure at least half for radii below π/2. This argument would not cover two simultaneous phase measurements on the same time coordinate or unrestricted coherent processing of stored fields.

## OPEN

How does a bounded relative registration error change this rate? A separate unknown constant offset between the settings already creates the CPR4 ambiguity. A common phase profile with a relative time shift instead creates a structured nuisance that might be estimable.
