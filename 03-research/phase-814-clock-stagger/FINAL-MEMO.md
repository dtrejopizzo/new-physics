# CLOSED · A shared clock makes the cross-frame gap decisive

## Record check

[812 DSK1](../phase-812-differential-skew/FINAL-MEMO.md) allows arbitrary differential errors. Here both channels sample one hidden phase trajectory. [811 HDR2](../phase-811-harmonic-drift/FINAL-MEMO.md) gives the synchronized control. [805 CPF3](../phase-805-collective-phase-frontier/FINAL-MEMO.md) supplies single-copy scores. [Source limits](bibliography/README.md), [checks](checks/clock.py), [receipt](experiments/clock.txt). The finite-aperture interpolation and budget example were developed during analysis. Priority OPEN.

## CST1 · PROVED · Timed experiment

Use n pairs of frames. Each frame spends two independent four-electron preparations of the same requested phase, one per channel, staggered by a time a>0. The centers in a pair are

    0, a, a+g, 2a+g.

Thus the frame-start spacing is D=a+g, and g>0 separates the two inner readings. The next pair starts G after the last center. No free samples in the guard interval. Queries are classical and fixed for the two copies in a frame. The two frames may request different phases. An unobserved real clock phase φ is Ω-Lipschitz in time, in radians per unit time, and predetermined independently of private assignments. Each copy sees its requested phase plus an average of φ over a window of width w<min(a,g), using the same nonnegative unit-integral symmetric kernel. Inputs otherwise have the HDR1 form. No clock tap, joint source entanglement or change of query between copies. Allow general quantum processing of the received states. For attainability assume a fixed positive CPF3 readout trace T. The lower bounds do not need that restriction.

Assume

    Ω(G−w) ≥ π,       Ω(a−w) ≥ π/4 + Ωw/2.

Then the exact consistency threshold for both the isolated phase and the continuous field is

    Ωg < π/2.

With r=Ωg below threshold their minimax orders for fixed T,β are the LRF1 scalar and spatial expressions with budget n cos²r. At or above threshold the risks stay bounded away from zero. The second timing condition is sufficient for the converse. It is not imposed on the upper construction.

### Attainment

Use only the last reading of frame one and first of frame two. Their phase error difference is bounded by Ωg by translating the kernel. Randomly assign the two whole frames to target and zero pilot in either order. Normalize CPF3 scores to unit mean amplitude, multiply target by conjugate pilot. Mean is the desired unit phasor times the cosine of the error difference, bounded below in amplitude by cos r. Second moment is 16/T². The scalar squared chord risk of the normalized average is at most min(4,64/(nT²cos²r)). The [807 MVR2](../phase-807-moving-reference/FINAL-MEMO.md) independent edge construction applies directly to the field. Assignment need only be private against the clock. Readout may be delayed.

### Converse with all four readings and finite windows

In each pair choose the four averaged clock values to be

    Φ, Φ+A, Φ+A+B, Φ+2A+B,

with Φ uniform modulo 2π, A a fair ±π/4 and B independently fair ±min(r,π/2). Make these choices independently per pair. Hold the two outer windows flat and run a line of slope B/g from the beginning of the second window to the end of the third, matching the displayed centers. Symmetry gives the exact prescribed averages. Each remaining interpolation spans at most π/4+Ωw/2 over a−w. Across the guard choose a lift of the next Φ within π of the last outer value and join linearly. This is one continuous admissible path, not independent physical clocks.

In a Fourier word with four indices i,j,k,l in {−1,0,1}, averaging Φ keeps i+j+k+l=0. Write q=k+l. Only terms of nonzero q can see the requested difference. When |q|=2 the coefficient of A is j+k+2l=±2, so those terms vanish. For |q|=1 averaging B gives cos(min(r,π/2)). Hence at and above the cap all averaged output operators are independent of the field, even in adaptive histories by HDR2. In particular, worst scalar risk for unit estimates is exactly two there by a uniform target prior and uniform guessing.

Below threshold write c=cos r. For c≤1/4 replace the B law in the averaged experiment by density 1+2c cos B relative to uniform measure. It matches every relevant Fourier coefficient since the order-two terms already vanished. This simulation is not a claim about physical paths. One may reveal A, the first requested phase plus Φ, then the second requested phase plus Φ+B. The simulator can prepare both pairs of copies and run the receiver, including adaptive selection of the second query. The first revelation is uniform. The conditional law of the last revelation is the displayed density translated by the requested difference. Its trace Fisher is at most 32c²L² for a vector parameter if each query gradient has norm ≤L, by the density floor 1/2 and the difference gradient bound 2L. Classical adaptive accumulation and [808 LRF4](../phase-808-long-reference/FINAL-MEMO.md) give the lower rates. For c>1/4 the ordinary four-copy purification argument in HDR5 suffices.

## CST2 · CONDITIONAL · Finite phase encoding

A commuting phase gate realizes the assumed average if a rail number projection P in the code has Hamiltonian ℏ f(t) φ(t) P during a window, where f is its normalized kernel. Choose the sign convention to rotate the requested coherence positively. The time propagator is the exponential of the integral since P is fixed. For a symmetric triangular f and a bound |φ|≤F on the chosen lift the angular generator norm is at most 2F/w and its almost-everywhere slew at most 4F/w²+2Ω/w. A bounded lift of the erasing prior is possible if Ω(G−w)≥4π: choose each outer start in [−π,π], the net displacement has magnitude at most π, so F=2π suffices. The guard inequality then permits the connecting segment. With only the shorter guard CST1 assumes an ideal phase average and need not provide a uniformly bounded generator. The model excludes uncontrolled loss during encoding unless already absorbed into the specified state and trace. A real gate requires a device response relating clock fluctuations to this scalar Hamiltonian. No carrier frequency or physical time in seconds has been inferred.

## CST3 · NUMERICAL · A finite comparison with the synchronized schedule

In units of g take a=2, w=1/4, Ω=π/3 and G=13. Thus D=3, pair period 18 and the stronger bounded-lift guard holds. Assume T=2/5 (for instance a code of weight 1/2 and unit contrast with ideal balanced analysis and independent all-four survival 4/5). For n=6250, including every unused copy, the input is 100000 electrons in 25000 four-electron preparations. The staggered scalar risk is at most 32/125. The circular reward (1+cos estimation error)/2 is therefore at least 117/125.

Compare two simultaneous copies at each of the same two frame starts, with the same pair period and no extra access. A uniform initial phase and independent increment uniform on {0,±2π/3} between the flat windows are feasible because Ω(D−w)≥2π/3 and the remaining guard suffices. HDR2 erases both harmonics even with coherent storage. The synchronized minimax reward is 1/2. This comparison prices the same number of electrons and elapsed time but changes sampling times. It is not a gain over an unrestricted scheduler: a single channel allowed to sample at the two inner times could implement the same estimator. The result identifies timing, rather than multi-particle entanglement, as the useful resource in this example. The exact arithmetic checks the assumed dimensionless regime, not feasibility of a hardware platform or a comparison against all signal-subspace receivers.

Next remove the long guard or optimize the sampling schedule subject to actual reset and readout times. No macroscopic hardware gate is closed.
