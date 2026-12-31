# CLOSED · A two-body disk becomes visible in a single surviving count

## Record check

[770](../phase-770-resonant-orbital-exchange/FINAL-MEMO.md) bounds a short contact with no storage. Here add a coherent interval of inverse exchange strength. The input differs from the one-electron disk of [758](../phase-758-unmasked-disk-risk/FINAL-MEMO.md). [Search limits](bibliography/README.md), [exact constants](checks/storage.py), [receipt](experiments/storage.txt). Geometry, phase control and numerical margins are post-design. Neither priority nor coherence in an actual device is established.

## EXS1 · PROVED · Exact passive erasure experiment

Use A=g⊗e and B=e⊗g of ROE1, with one electron on each of two disjoint rails. In this ordered basis take ρ=(I+xX+yY)/2 on x²+y²≤1. All these states have the same one-body matrix: each of the four rail orbitals has occupation 1/2 and the determinants differ in both occupied orbitals. This claim concerns one-body data, not joint position distributions throughout the disk.

Allow any passive one-particle isometry mixing all M independent pairs and arbitrary parameter-free ancillary modes, followed by common independent vacuum loss q on every output and arbitrary collective measurement. No protected output or measurement before loss. Uniform loss commutes to the inputs by rotating vacuum ports. In each pair the two-survivor sector has weight q² and state ρ, while the one-survivor sector has weight 2q(1−q) and normalized one-body density, independent of x,y. Indeed the one-loss Kraus terms sum to the partial trace over the missing particle, equivalently the sum of a_j ρ a_j† over the four modes divided by two for normalization. The vacuum branch is also constant. Number sectors are orthogonal and ordered disjoint input blocks are independent. Thus an oracle delivering one flagged qubit with probability q² per pair simulates even the global passive experiment. Conversely direct routing followed by unrestricted readout can read these flags and keep the surviving pairs. On a diameter the exact best central Fisher information per pair is q². Even passive local equal-superposition orbital bases and parity of two outcomes attain it by measuring X⊗X or X⊗Y on the physical doublets, with sign convention adjusted for B.

Use M=100000 and q in [.09,.11]. Grant q to the passive side. The collective score and cosine-prior proof of [UDR3](../phase-758-unmasked-disk-risk/FINAL-MEMO.md) applies on the surviving logical qubits with expected count Mq². Explicitly on the prior square of half-width a=.2 each surviving copy has score trace at most 2/(1−2a²), and the prior trace is 2π²/a². Integration by parts against the joint score and Cauchy–Schwarz give worst-case total squared risk at least

    4 / (2 M .11²/(1−2a²) + 2π²/a²) > .00128.

This comparator excludes nonlinear pre-loss operations, including Coulomb coupling during readout. It grants an ideal efficient passive interface up to the same terminal loss.

## EXS2 · PROVED · Uniform continuum dynamics over the long wait

Use pitch units and time ℏ/E of ROE1, E₁/E=125, 0<z=w/D≤.004. During storage dots are disconnected. The box kinetic sum H₀ on the sine-series domain of CCG1 is self-adjoint, and the bounded real potential V_z−I has norm at most v=z²/2. Drop the scalar identity. The isolated energy 625 has eigenspace span(A,B) and free gap at least γ=375 by the sums of two positive squares. Coordinate swap in the ordered rail representation commutes with the two-box Hamiltonian. This is a symmetry of the orbital coordinates, independent of fermionic antisymmetry already encoded by the ordered wedge. Each swap sector has a simple level with vector φ±=(A±B)/√2.

By the min-max characterization for compact-resolvent operators each ordered eigenvalue moves by at most v (every Rayleigh quotient changes by at most v). Thus each sector has one perturbed level near 625. All other levels are at distance at least γ−v from 625. The norm of the projection of φ± onto those other levels is at most v/(γ−v), by applying H−625 to φ±. Its evolution differs from multiplication by the near-level phase by at most twice that norm at every time. To bound the eigenvalue, decompose along φ± and its orthogonal complement in the sector. The compressed complement at the perturbed eigenvalue has inverse norm at most 1/(γ−2v) by the free gap and a Neumann series. Solving its eigenvector equation and substituting in the scalar equation bounds the difference from the diagonal Rayleigh value by v²/(γ−2v).

By ROE1 and the Taylor remainder of ROE2, up to a common diagonal the leading logical Hamiltonian is J X with

    J=z² [16/(9π²)]²,     T=π/(4J).

At T the two-rail evolution on the entire input plane differs in operator norm, modulo common phase, from exp(−iπX/4) by at most

    h=2v/(γ−2v)+T [3z⁴/8+v²/(γ−2v)].

The two sector errors have orthogonal ranges, hence the maximum suffices. This estimates the actual infinite tower on an O(z⁻²) interval, with h=O(z²). No numerical truncation is used. At z=.004 the duration lies between 1500000 and 1520000 in ℏ/E. Smaller z requires a longer wait.

## EXS3 · CONDITIONAL · Two settings, uncalibrated common terminal efficiency

Measure Z (which rail contains g) after the wait. The ideal pulled-back observable is Y. For the second setting first double the kinetic coefficient of the first box for π/750 time units, then restore it. Without the interaction this gives B a phase −i relative to A since the excitation gap is 375. The pulled-back Y then measures −X, so reverse the reported sign. The additional norm error from keeping the interaction on in this setting is at most vπ/750 by Duhamel. This assumes a switchable local kinetic generator with unchanged eigenbasis. It is a control assumption, not a material claim.

After the wait apply the two identical symmetric [SMC](../phase-767-smooth-contact/FINAL-MEMO.md) pulses of duration τ in [10,12], zero unknown shift, with the microscopic cross-port potential of ROE2 retained. Its difference from a scalar costs at most 12v in unitary norm. In the uncoupled reference the e orbital is odd and dark. On the logical plane the two dot probabilities are the two ground-label probabilities multiplied by a common capture probability at least 1−.000702². Coherence between A and B does not change those probabilities because the opposite rail carries an orthogonal dark state. In the full model total spatial parity stays odd: simultaneous reflection commutes with every stage and both dot levels are even. A double dot click is therefore impossible before loss.

The pre-loss sign-or-empty law differs in total variation from the ideal two-sign law by at most

    ε=h+v(π/750+12)+.000702² < .00025.

This follows from vector distance on purifications and the reference failure probability. Thus nonempty probability is at least 1−ε and conditioned sign bias is at most 2ε/(1−ε) by conditioning the two laws. Independent common transmission q thins either sign identically. There are no false clicks or mislabels. The central information on either matching diameter is at least q(1−2ε)²: encode empties as zero, use affinity of the raw mean in the coordinate and its two endpoint errors at most 2qε, and bound the second moment by q. This is linear rather than quadratic loss for this changed preparation and measurement class.

Use N=50000 fresh pairs per coordinate, averaging nonempty signs, zero on empty samples and projecting onto the disk. No estimate of q is used. With m=N·.09(1−ε), inverse-count integration as in UDR2 gives total squared risk at most

    2 [1/m + 3/m² + 10^(−10) + (2ε/(1−ε))²] < .000447.

The passive floor and interacting upper bound use 100000 preparations of two-electron states, hence 200000 signal electrons. This is a distinct resource convention from the single-electron plus ancilla disk. At fixed geometry the passive arm can wait equally long with the interaction off. An ideal early joint measurement can simulate the active record. No violation of preparation uncertainty follows.

## EXS4 · PROVED · Time cost cannot be ignored

For the two opposite imaginary endpoints the reflection argument of ROE3 continues through the unmodulated storage and readout. The optional kinetic control also commutes with reflection. Over a total time t the reflected and original evolutions differ by at most t z²/2 because the reflected potential difference is bounded by z²/2. Hence any fixed nonzero single-shot endpoint variation with those controls requires time Ω(z⁻²). The wait attains that order at fixed q. The earlier short-contact ceiling is consistent with this result. The proposed wait exceeds 125000 times even the longest read pulse at z=.004. It relies on matched spectra, isolation, coherence and a known exchange phase. Neither this clock cost nor the change of source supports a hardware gate verdict.

Next determine which spectral mismatch and dephasing scales preserve the disk advantage, and whether apparent non-Gaussianity can be certified without a trusted two-determinant support promise.
