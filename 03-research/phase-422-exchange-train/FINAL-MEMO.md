# CLOSED · Finite repetition, exchange and a broken comparator

## Record check

[421-1](../phase-421-timing-order/FINAL-MEMO.md) reopens for overlapping packets. [Search](bibliography/). Priority OPEN. The energy coincidence counterexample and the count overflow rule followed model selection.

## EXT1 · PROVED · Continuum train and counting law

Use N=100000 translates at times jpT for positive even integer p, j=0,...,N−1. In each translate use the three CRV2 rectangular bands, with independent density matrices σ_j given by one unknown ρ under a predetermined ramp sequence with at most eight changes. This is an input ensemble specified before the entire experiment. Feedback preparation during a train is outside this construction. Within any one band the translated orbitals are orthogonal by integrating exp(2πi(j−k)pE/Δ) over width Δ/2. Different bands are disjoint. Thus the ordered wedge of one vector from each three-dimensional space extends isometrically from the tensor product by the Gram determinant inner product. Prepare its image of the product density. This includes mixed, fixed-occupation states without assuming a quasifree mixed density.

Use the same static SPD3 network with its dump port, a fixed clock displacement ≤T/27000, JTO guarded capture g=1/25, independent centered per-hit timestamp RMS ≤T/1000 and TIK3 thinning. Require a number-resolving excitation-selective time measurement, independent loss and marking, no dead time or saturation. Define the many-body measurement by restricting the tensor power of the one-particle POVM to the wedge and forgetting order. It is positive and normalized and permits multiple retained hits in a window. The orthogonal input labels are not observed.

Condition on independent pure preparations f_j from the spectral mixtures. For bounded real score h on the output alphabet including misses put B(h)=∫h dM for the one-particle POVM M, and H(h) its matrix on the f_j. Expanding the normalized antisymmetrization on both sides and grouping by relative permutation gives

    E exp(t Σ h) = det H(exp(th)).

At zero H(1)=I. Expanding the determinant through second order gives conditional mean tr H(h) and variance tr H(h²)−Σ_ij |H(h)_ij|². On removing the conditioning the variance of the conditional mean equals the sum of individual diagonal variances by independence. These are bounded by the expected sum of diagonal squares. Thus unconditional variance is at most E tr H(h²), including signed scores. Summing this bound over real orthonormal Hermitian coordinates gives the corresponding matrix mean-square estimate. No independence of output blocks is needed.

For indicator counts the positive definite determinant is bounded by the product of diagonal entries (Gram orthogonalization shortens each vector). Averaging independent rows' diagonal factors gives the product of Bernoulli moment generating functions with the unconditional individual probabilities. This implies the same N-term gain lower tail as CLD3 by its tilted variance calculation. At block count mean ≤.41b, Markov at tilt one gives probability of exceeding b at most exp(−b/4) since e<2.8.

## EXT2 · PROVED · Foreign mass per window

Remove the common network delay. A nominal normalized pure packet has monitored density ≤3q(u)≤6/(π²u²) per unit u by Cauchy on its three band amplitudes, also after the ideal constant splitter. In the guard around j, a packet k away has |u|≥|k|(p−1) in its own coordinates including clock shift. Summing both sides with Σ_{k≥1}1/k²≤2 by integral comparison gives nominal foreign probability ≤4·6·1.08/[9(p−1)²].

For the difference between actual monitored amplitude and nominal, each of three basis responses has squared integral ≤ε_f² by CBR1 and Plancherel. For any coefficients the pointwise squared error is bounded by the sum of the three basis errors squared. Static translation covariance makes the foreign integrals for each basis integrals over disjoint shifted guards in a single reference waveform. Hence their sum costs ≤3ε_f² regardless of N. Minkowski on the direct sum of these spaces gives

    L = [√(4·6·1.08/[9(p−1)²])+√3 ε_f]².

This bounds incoming foreign mass even before thinning and efficiency. An electron need not be assigned to its source in the data.

## EXT3 · PROVED · Eight fixed resets at finite separation

For each window sum all retained CLD1 matrices. Its mean differs from ησ_j by at most η√S(2ε*+L) by JTO4 and EXT2, with trace error ≤η(2ε*+L)/c. Here ε* is JTO4's allowance without foreign mass. Score variance for a b-window block mean is at most η S(c+2ε*+L)/b by EXT1, as each marked detection belongs to at most one block. For gain apply the scalar indicator version to all N windows. Thus in DTR2 use ε*+L/2. Specifically, on every clean block the target rotation is fixed, so bias and centered noise add in mean square. Sum over clean blocks using the bound for all m blocks. DTR1 is pathwise and imposes no independence.

Use b=2222 and m=45. On overflow of any used block return I/3. Otherwise pad each block to b with nulls, retaining all multiplicities, and count hits from all N windows for gain. This keeps DTR3 row norms valid. On the no-overflow event bound the selected error by the unrestricted total clean energy in DTR1, then take unconditional expectations without conditioning the variance estimates. The discarded event adds ≤90 exp(−2222/4)<10⁻⁸ to risk. All CLD3 gain and positivity steps now apply. The [check](checks/train.py) gives squared orbit risk ≤.124651 at p=120 and ≤.123860 at p=200. See [receipt](experiments/train.txt). The first is a duration of 99999·120T between first and last centers plus capture margins and common latency. Neither a compact launch nor a minimum laboratory repetition time follows from the ideal band-limited train.

For train_state supply one list of retained letters per guard and the namespace of the reviewed [decoder](../phase-419-click-decoder/checks/decode.py) as returned by runpy.run_path. The default draw is private. A separate integration smoke test with repeated double hits followed by four empty windows returned a positive trace-one matrix. The receipt tests packing and overflow.

## EXT4 · NO-GO · The old marginal witness does not transfer

Already for unmodified, number-resolving energy measurements, MAT4's segment loses transcript blindness. Take no ramps. At energy E interior to band zero and E'=E+Δ in band one, the two-hit factorial density for a pure configuration is

    Σ_{j<k} |f_j(E) f_k(E')−f_k(E) f_j(E')|².

This follows by expanding the two-coordinate antisymmetric marginal and integrating out orthonormal spectators. Translation phases at the two energies agree for each j. At the pure plus endpoint every minor vanishes. At the equal mixture, opposite sign preparations in a pair occur with probability 1/2 and have nonzero minor by MAT4's opposite first coefficients and common second coefficient. Continuity inside the two bands gives disjoint positive-width bins where the expected coincidence counts differ. Independent nonzero efficiency multiplies these expectations by its square.

Even the segment minimax value can strictly improve for this fixed no-ramp, known-efficiency experiment. Write x=|1−2t| for the segment orbit coordinate. Coincidence expectation interpolates between the pure and midpoint means with weight 1−x² on the midpoint because equal-sign pairs have the same squared minor for either sign and opposite-sign pairs have the same squared minor in either order. Affinely rescale the bounded count to H with expectation x²−1/2. Report coordinate 1/2+δH clipped to [0,1]. Before clipping the squared coordinate risk is

    (1/2−x)² + 2δ(1/2−x)(x²−1/2) + δ² E H².

The linear coefficient is strictly negative near both endpoints. Elsewhere the first term is uniformly below 1/4 by compactness, and H is bounded for fixed bins and N. Thus a sufficiently small positive δ gives uniform risk below 1/4, or below 1/8 in squared orbit loss by phase 414. The improvement need not be large. This refutes direct transfer of the segment argument. The full-class train comparator remains OPEN. No train advantage is claimed.

## OPEN

Determine what unmodified time or energy coincidences identify about the full orbit with unknown ramp changes. A valid train comparison must grant the benchmark the same exchange information.
