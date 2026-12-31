# CLOSED · A timing-resource separation for the same incident train

## Record check

[446-1](../phase-446-pooled-energy/FINAL-MEMO.md) reopens for the entire count experiment. [Search](bibliography/). Priority OPEN. The general harmonic degree range and small binary check were added after the initial twelve-label design.

## UPC1 · PROVED · Exact reduction of the count law

Use ideal HFO inputs with N=49995 pairs, recorded independent fair commands in each of nine blocks of 5555, d=9/2 and period 630T. Give the comparator arbitrary finite labels with probabilities per electron that on each band are nonnegative trigonometric polynomials in θ=2πde of degree ≤138, summing to one. They may depend on the entire commanded schedule, but act identically on all particles in a band. Retain just total counts by label, with arbitrary classical processing. This includes ideal whole-line output counts from the seven-path integer-delay router (degree six), band-resolved versions and the PEN2 twelve-label experiment. No time bins, gate assignments or adaptive intra-train changes. Auxiliary vacuum output paths and independent loss labels are allowed.

For count indeterminates z_l multiply each energy row by F=Σ z_l p_l(e) in the probability integral. The generating polynomial equals the determinant of the matrix of F between occupied orbitals by expansion of the two Slater determinants. The closest distinct-pair slot distance is 630/d−1=139, so all off-pair entries vanish by NYX folding. Consequently the full count law is the convolution of the isolated two-electron laws. In particular it can be simulated by sampling independent isolated pairs, pooling their band and folded energy coordinates, then drawing labels. This does not factor the exact continuous energy measurement on the physical train. At degree 139 a nonzero linking harmonic is possible, so this proof stops there.

## UPC2 · PROVED · A stronger experiment with hidden pair assignments

Restrict signals to the orthogonal (1,±1,0)/√2 with sign s. Reveal the unordered band multiset of each simulated pair, indexed by preparation. Its law does not depend on s or the coin signs, since a single delay harmonic integrates to zero on every band. For same-band outcomes the relative coefficient phase cancels. For different bands the exchange term requires both bands to be populated by both orbitals. Thus the only informative pairs have a probe on bands 0 and 1 (two settings, real and imaginary), and one output in each of those bands. Their number M is binomial(11110,1/2), independent of the coins. Reveal all other simulated coordinates with their assignments.

For each informative pair j let X,Y be the folded phases in band order. Relative to independent uniform circles the conditional density is

    1 + s ε_j K_j(X,Y),

where ε_j is the recorded fair sign, and K_j is minus a cosine of the phase difference shifted by the known real or imaginary comparison angle. Indeed the two direct squared amplitudes are both 1/4 and the exchange term is twice their geometric mean times the relative cosine with negative sign. Each kernel integrates to zero in either variable and has squared norm 1/2. For these pairs give the comparator the X list and the Y list independently shuffled, with neither list linked to the preparation indices. This still suffices for UPC1 by pooling. Revealing either correspondence would be a different experiment.

## UPC3 · PROVED · All-estimator lower bound

Condition on the informative set of size m, retaining the random observed signs as part of the record. Let Q keep all disclosed ancillary data at their common law but use independent uniform lists. Under sign s the density relative to Q is the independent permutation average of the product of the m factors in UPC2. For a nonempty subset A of l indices write H_A for the permutation average of the product of its kernels alone. Sign monomials are orthogonal under Q even though signs are observed. Therefore

    χ²(P_s,Q) = Σ_{A nonempty} ‖H_A‖².

To square H_A draw two independent pairs of permutations. Unless the selected X positions agree as sets in the two terms, a singleton coordinate integrates to zero. The same holds for Y. The two agreements have joint probability binom(m,l)^(−2). On agreement the inner product is at most 2^(−l) by Cauchy–Schwarz, since each product uses disjoint variables. Thus for m≥1

    χ²(P_s,Q) ≤ Σ_{l=1}^m 2^(−l)/binom(m,l) ≤ 1/m + 2^(−m).

At m=0 the divergence vanishes. Averaging over sets, using 1/m≤2/(m+1) and integrating the binomial generating function over [0,1], gives χ² ≤4/11111+(3/4)^11110. Total variation between the two hypotheses is at most the square root of this quantity by the triangle inequality through Q and Cauchy–Schwarz. The [check](checks/) certifies TV <.019 and tests the shuffle normalization on binary kernels in the [receipt](experiments/shuffle.txt).

The two laws share mass 1−TV. On that common part the mean of the two squared losses is at least half by orthogonality of the target projectors. Thus every estimator has worst-case risk >.4905 over the full qutrit family. The binary restriction is only a minimax lower bound. The competing [HFO3](../phase-444-heterogeneous-fanout/FINAL-MEMO.md) estimator handles the entire continuous mixed-state family with risk ≤.124766, including these ideal preparations and the allowed apparatus errors. The gap exceeds .3657 squared Hilbert–Schmidt units on this comparison, with the same incident schedule, particle count and period. The lower bound even grants lossless pooled counting. This is not a probability difference.

## Scope and OPEN

PEN2 injectivity is consistent with almost indistinguishable single-train laws. The bound uses random fair commands and loss of associations. It does not cover deterministic probe redesign, records separated by public block, arbitrary continuous energy resolution, time-resolved marginal protocols or alternative signal-subspace receivers. In particular the lower bound excludes the very timing resource used by HFO. A hardware-matched macroscopic advantage and the four-pillar goal remain OPEN. Test how partial timing labels change the bound.
