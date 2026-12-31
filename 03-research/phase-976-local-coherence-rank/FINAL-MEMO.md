# CLOSED · A purity boundary for local electron coherence

## Record check

[975](../phase-975-concentrated-slew-tomography/) recovers the whole orbital slowly. [605](../phase-605-live-sea-minimax/) studies the live sea. Conjugation ambiguity for real frames is prior context in [sources](bibliography/). [Design](DESIGN.md). All arguments below are internal derivations. Priority open.

## LCR1 · PROVED · Experiment and result

Use CST1 with strict feasible point, positive band [1,3], independent fresh copies, sea, efficiency, probability drift ε and fixed real loader limits. Fix any two nonnegative real smooth unit test pulses a,b compactly supported on disjoint subintervals of the aperture. Estimate either component of z=〈a,K b〉 for the excess one-body kernel K under expected absolute error. Let d=max(N^(−1/2),ε) tend to zero.

* Pure class: both minimax risks are Θ(d).
* Convex mixtures of admissible pure packets: the real risk remains Θ(d). The imaginary risk divided by d tends to infinity, already on rank at most two within any fixed positive trace-distance tolerance of a pure packet.
* Allowing calibrated complex coupling with the same magnitude and derivative caps restores Θ(d) for both on mixtures.

The lower obstruction concerns one terminal binary count per fresh copy with adaptive settings, not coherent storage or joint multiport readout. These claims are about uniform rates. No usable size for the finite pure design is asserted.

For any fixed finite list of nonnegative smooth pulses and their sums, scale each by a known sufficiently small constant and apply CST3. Blank subtraction, efficiency correction and real polarization give all entries of the real Gram matrix of overlaps to expected error O(d), by equal allocation, bounded conditional bias and martingale variance. This works unchanged for mixtures. With a complex row a+i b, polarization gives the other component too. Here the complex extension has decay |c|²/2 and the row phase of c (or its conjugate according to annihilation convention). The inverse uses |w|² and scaling meets the same caps on v=c+τc' and its derivative.

## LCR2 · PROVED · A finite orientation certificate

The pure class is compact in spectral L²: the sine expansion tail squared is bounded by 100 divided by the next Dirichlet eigenvalue, and the derivative bound is closed by partial sums. Take a countable nonnegative smooth pulse list with dense real span in the window, starting with a,b (for instance smooth interior approximations of rational interval indicators). Write x_j in R² for real and imaginary parts of the overlap with the packet. Their dot products give the measured Gram entries. The imaginary target equals minus det(x_a,x_b) with the convention K=u u*.

Every packet has two independent vectors. Otherwise the aperture wave is real up to phase, and equality to its phased conjugate continues to all times by the entire compact-band Fourier integral and reflection. Positive and negative spectral supports are disjoint. This would force the zero packet. Similarly equal infinite Grams imply equal packets up to phase: the full-rank Gram defines an orthogonal map by matching bases and all coordinates, and reflection would conjugate one positive-band wave to another, impossible.

For clarity, compactness gives a finite uniform rule as follows. Finitely many anchor pairs cover the class with some determinant magnitude ≥h>0 at every packet, by continuity and finite subcover. For each pair compare compact sets with determinant ≥h/2 and ≤−h/2. Their infinite Gram images are disjoint. On the product of these sets each point differs in some entry by a strictly positive amount. A finite subcover gives a common positive separation in finitely many entries (ignore empty sets). Pool all entries and Gram blocks involving the targets and anchors.

Choose the anchor maximizing estimated squared determinant (the two by two Gram determinant), clipping entries to [−1,1]. For sufficiently small fixed maximum entry error the selected true determinant magnitude exceeds h/2 and the nearer compact Gram image gives its correct sign. Recover det(x_a,x_b) by dividing the determinant of the anchor-to-target dot product matrix by the signed anchor determinant, obtained by signed square root. On this event the formula is uniformly Lipschitz by the denominator bound. Guard small denominators and clip the answer to [−1,1]. The exceptional probability is O(d) by Markov's inequality on finitely many errors. This proves the pure upper bound.

## LCR3 · PROVED · Common lower scale

Each target component is a nonconstant quadratic form on the unit sphere of smooth band amplitudes with zero boundary values. Indeed restriction of these amplitudes to the aperture has dense complex range: an orthogonal window function extended by zero has entire Fourier transform vanishing on the band. Thus the two overlap functionals are independent, and their product forms have both signs. A constant on any strict feasible open patch would make the quadratic form minus that constant times the norm squared vanish on an open cone, hence everywhere by polynomial expansion along lines. There is therefore a smooth normalized one-parameter path inside the strict set with nonzero target derivative (use normalized lines in an H¹ neighborhood of a smooth strict point).

At separation c/√N along this path single-copy absolute overlap is ≥1−O(c²/N) by norm differentiability. The sea embedding preserves orbital inner products. The N-copy trace distance is bounded away from one for small c by the pure-state formula, even before measurement. At separation cε all ideal count probabilities differ by ≤2ε for small c by trace distance, allowing identical conditional midpoint laws. The two-point absolute risk bound (half target gap times one minus total variation) gives Ω(d).

## LCR4 · PROVED · Arbitrarily weak mixing breaks uniform imaginary precision

Fix a strict point g. Given arbitrarily small r>0 use the dense restriction above to select two smooth band amplitudes whose restrictions approximate a+i b and a−i b in L²(I) within r. Equalize their global norms at a common M≥1 larger than both by adding to each a suitable multiple of a smooth unit vector orthogonal to that amplitude and with arbitrarily small window norm. Such vectors exist by taking an orthonormal sequence in the smooth orthogonal subspace and using compactness of the square-integrable Fourier restriction kernel. Take the added local errors ≤r. Divide both by M to get unit h_±. For their local projectors the imaginary target gap is ≥1/M² for small r, while the real quadratic difference on every real w is at most C r ||w||²/M² with absolute C. Indeed the ideal restricted waves are conjugates and rank-one perturbation norms are bounded by error times sum of norms.

Use mixtures (1−λ)P_g+λP_h±. For each fixed construction these are mixtures of admissible packets for all sufficiently small λ even if h_± individually violate the moment cap. Decompose into the two unnormalized vectors (√(1−λ)g ± √λ h)/√2, summing their projectors. Their normalized versions tend to g in H¹ and satisfy both strict constraints. The weights are their squared norms. Each mixture is within λ of P_g in half trace norm.

For any real terminal row let q=||w||²≤1−exp(−A²), since the coupling is the first-order response from zero. The filled negative half-line contributes exactly q/2 by Fourier symmetry. Thus ideal probabilities lie between ηq/2 and ηq, with difference ≤Cλr q/M². Zero rows carry no information. Conditional Bernoulli relative entropy is bounded by squared difference divided by the second variance (log x≤x−1), hence by C' (λr/M²)² uniformly. Blanks coincide. Summing conditional divergences covers adaptive randomized designs. With λ=c d M²/r, for fixed r and sufficiently small d all mixture requirements hold. When sampling dominates, total divergence is ≤C'c², so total variation is ≤1/2 for small c by Pinsker. When drift dominates midpoint probabilities coincide for the same small c. The target gap is ≥c d/r. Since c is independent of r and r can be arbitrarily small, the stated divergence follows.

## Limits

The construction gives no sharp mixed rate. CST3 still gives consistency for mixtures by doubling the compressed real estimate and reading its matrix element directly (the same Taylor and tail bounds average by convexity). A real count can therefore identify the imaginary component asymptotically. The unresolved question is how much calibrated phase control suffices at a finite budget. Classical shot-to-shot mixing already causes this obstruction. It does not diagnose interactions or contextuality.

## LCR5 · PROVED · Post-design phase budget test

Permit rows w=x+i y up to global phase with ||y||≤β||w|| for real x,y, 0≤β≤1. In this model allow all such rows feasible under the complex drive caps. Uniform O(d) imaginary risk for the mixture class along a sequence d→0 holds exactly when liminf β>0.

Indeed a fixed positive lower budget permits a scaled a+iγ b for fixed small γ>0 and the same polarization, with noise amplification proportional to 1/γ. Conversely along a subsequence β→0 the LCR4 real quadratic bound changes only by replacing r by r+β up to a constant: both restricted projectors have norm O(1/M²), and the cross terms cost O(βq/M²). Negative-frequency sea mass is at least q(√(1−β²)/√2−β)² for β≤1/4 by the reverse triangle inequality. For each fixed r eventually β≤r, so the divergence proof is unchanged. This prices the relative imaginary row norm, not an absolute voltage or a local oscillator power.
