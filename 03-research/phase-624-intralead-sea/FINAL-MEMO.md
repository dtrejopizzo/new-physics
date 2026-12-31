# CLOSED · A dynamical sea in the collision lead

## Record check

[623-1](../phase-623-occupied-bell-capture/FINAL-MEMO.md) reopens without downstream loading. [095](../phase-095-resolved-sea/FINAL-MEMO.md) and [100](../phase-100-single-bath-counter/FINAL-MEMO.md) already use conditional sea motion. Here the kernel acts in the occupied signal lead and we compare optimal collision information to Bell recovery. [Search limits](bibliography/README.md). Even gates, cancellation pulse and guard were chosen after design. An initial conservative power check with twice the tail angles and a pessimistic sign penalty gave insufficient margin for the chosen confidence. The [final check](checks/sea.py) uses the exact ideal bit channel and the smaller tail [receipt](experiments/sea.txt).

## ILS1 · PROVED · In-lead conditional scattering

Use four continuum leads as in [623](../phase-623-occupied-bell-capture/FINAL-MEMO.md) with independent filled negative-frequency seas. Inject a positive-frequency one-electron plus state in each party's rail pair using the same normalized pulse f of CRV3. Let N_A,N_B be occupations of f on the respective rail 1. Include arbitrary one-body phases on these signal modes before interaction. In B1 choose orthonormal real even smooth gates g_j supported in a symmetric finite time interval, orthogonal to f and to the normalized tapered pulse w used below. These are only finitely many real linear constraints on an infinite-dimensional smooth space. They can be obtained by Gram-Schmidt on independent solutions. By evenness the overlaps after negative-frequency projection P are δ_jk/2. Therefore h_j=√2 P g_j and e_j=√2(1−P)g_j are orthonormal hole and particle modes respectively, all orthogonal to f. Each h is occupied and each e empty.

In the chiral interaction picture apply

    U=exp(i N_A [θ N_B + Σ_j γ_j n(g_j)]),   Σ |γ_j| < ∞.

This is an effective two-body mode-selective interaction. A real rate of unit integral multiplying the negative bracket times N_A and ℏ generates it. The bounded generator converges in CAR norm. It acts on electrons in an already occupied lead. The signal and bath blocks are deliberately orthogonal and commute. It is not the translation-invariant microscopic potential of CCT1, nor a derivation for generic Coulomb scattering. The finite-gate version below requires coherent access over its entire aperture.

When A1 is occupied the jth occupied orbital transforms to

    exp(iγ_j/2)[cos(γ_j/2)h_j+i sin(γ_j/2)e_j].

Thus the number of particle-hole pairs conditional on A1 is a sum of independent Bernoulli variables of means sin²(γ_j/2), summable by assumption. The formula follows first for finite products by disjoint occupied pairs and extends by norm convergence and summable excitation probabilities. The two-electron off-diagonal block (A row 1, column 0) acquires the factor

    z=Π_j exp(iγ_j/2) cos(γ_j/2).

Equivalently the occupations of g_j are independent fair bits before interaction, unchanged in distribution and conditioning the signal phase by Σ γ_j x_j. This equivalence concerns the commuting gate record, not a classical description of all observables on the sea.

## ILS2 · PROVED · Complete dephasing need not cost efficient phase information

For γ₁=π the sea branches are orthogonal. Tracing the bath leaves a classical A tag and a conditional pure B qubit at phase β+iθ for A bit i. The reduced state is separable and cannot violate CHSH: condition on the tag and use the product-response bound. Its optimal CHSH over traceless projective axes at θ=π is two, attained by reading the tag and the opposite B phases.

Nevertheless measuring the A bit and an independent uniform B equatorial axis attains efficient Fisher information 1/4 on θ for every θ after eliminating β, by the conditional variance calculation of [618](../phase-618-collision-contrast/FINAL-MEMO.md). The A phase is irrelevant. The same measurement works for every sequence γ because the diagonal A blocks do not change. With fixed θ-independent bath couplings even granting the whole sea cannot improve the bound: U factors into the ideal controlled phase followed by a parameter-independent unitary, preserving the CCT2 residual tangent norm. At full dephasing the reverse orientation measuring B rail and A equator is blind. This conclusion assumes that θ is the coefficient of N_A N_B alone.

## ILS3 · PROVED · One noisy bit restores Bell contrast

At θ=π and calibrated zero local phases, take γ₁=π and γ_j=π/2^(j+1) for j≥2. Measure n(g₁) with independent efficiency η and no dark counts. Commit this bit before the random settings, including zero on loss. Apply its parity correction to the A transverse result and absorb the known tail phase in the A frame. This leaves the A diagonal unchanged and restores transverse coherence

    C=η Π_{j≥2} cos(γ_j/2) ≥ η(1−π²/384).

Indeed the true bit is fair and the mean corrected parity is (1+2η−1)/2. The remaining factor follows by the product bound with Σ_{j≥2}γ_j²=π²/48. No trials are selected. In the graph state frame the ideal ZX and XZ correlations are one. After correction they are 1 and C. Taking A settings Z,X and B settings (X±Z)/√2 yields CHSH √2(1+C) before signal loss. The optimized value is 2√(1+C²) by the two largest singular values argument of SSS1 since the remaining YY correlation is C. This score refers to an assisted protocol with a preshared bit, not to a violation by the discarded-bath state.

## ILS4 · CONDITIONAL · Finite aperture transfer

Use [608](../phase-608-dispersive-train/FINAL-MEMO.md) guard 4096 and the smooth common taper of ICD4. For ε=1/8192 its normalized w obeys ‖w−f‖≤2ε. Replace both occupations in the generator by their w versions, keeping the same gates, and use w readouts on all four rails. Initially the f pulses are loaded above the sea as before. This defines a separate finite-aperture Hamiltonian directly, without projecting an interacting output onto positive energy. The initial local phases are part of preparation. At θ=π, the generator difference has norm ≤4ε(2π+Σ|γ_j|)≤14πε by telescoping and CAR. The unitary difference is no larger by the bounded Duhamel integral. Thus any norm-one score mean changes by at most 28πε. Replacing both analyzed differences adds at most 16ε, since each rotated orbital changes by at most 2ε. The bit gate is unchanged and orthogonal to both readouts. The same estimates hold with sign correction and independent loss, by contractivity or pulling back the bit by its noisy effect.

Assume η=0.95 for each of the four signal counters and the bit detector, perfect storage, trusted calibration, fresh independent preparations and independent private settings after the bit. Each signal difference then scales by η. The unfiltered score has population mean at least

    √2 η² [1+η(1−π²/384)] − 4(28π+16)ε > 2.39.

The [receipt](experiments/sea.txt) uses √2>1.41. For 50000 trials at threshold 2.10 the local false-positive probability is at most exp(−15.625) by the SSS3 bounded score argument, with conditional local responses given the prior bit. The alternative miss probability is smaller. No postselection or background subtraction enters. The Fisher equality in ILS2 is an ideal-mode statement. The finite-window score bound does not certify finite-device Fisher equality, microscopic realizability, or the cost of implementing the infinite-rank kernel.

## OPEN

Remove the engineered invariant signal block. Test how exchange between signal and occupied modes changes the apparent Fisher immunity, and whether a finite number of resolved holes suffices to recover lost information.
