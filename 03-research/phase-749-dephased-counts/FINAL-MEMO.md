# CLOSED · Exchange readout after complete memory dephasing

## Record check

[748](../phase-748-complex-sea-reference/FINAL-MEMO.md) loses a complex ratio under unrelated phases. [742](../phase-742-vacuum-split-information/FINAL-MEMO.md) expands coincidences for a sea. Replace the rotated mean by a joint occupation table, generalize the background and price the weakest coordinate. [Search](bibliography/README.md) is incomplete. Numerical margins and the test pair were chosen after inspection.

## DPC1 · PROVED · Background subtraction without Wick factorization

Take an orthogonal sum of a two-orbital signal space and background space. Use independent gauge-invariant factors with exactly one signal electron of density [[1,z],[conj z,1]]/2, z=x+iy in the closed unit disk, or vacuum in blank trials. Let L be the real overlap matrix of two capture rows with those orbitals, U the signal density compressed by L and its transpose, S the background one-body matrix on the rows, S₁₂=R+iH. Use covariance convention Kᵢⱼ=⟨aⱼ†aᵢ⟩. Vacuum completion and scalar attenuation are accounted for separately.

The input normal ordered pair moment is

    J = J_blank + S₁₁ U₂₂ + S₂₂ U₁₁ − 2 Re(conj(S₁₂) U₁₂).

Indeed expand ⟨a₁†a₂†a₂a₁⟩ into signal and background parts. Separate number conservation eliminates unbalanced terms. Two signal annihilators kill the state. Of the four mixed terms the two direct contractions have positive sign and each exchange needs one odd swap. Independence then factors the two expectations. This uses bounded smeared CAR operators, including on the continuum. No four-point assumption on the blank is needed. For a Slater sea J_blank=det S by antisymmetrizing two occupied columns, hence J=det(S+U)−det U.

After writing, arbitrary trial-specific diagonal phase unitaries in the two-mode occupation basis preserve all four probability projectors, even for a joint occupation phase or complete phase averaging. Release into separate vacuum rails without rotation and detect independently. With common total power transfer q, stationary independent bit readout d+η times the bit (meaning d+ηb for bit b), λ=qη, the means and coincidence are

    pᵢ=d+λ(Sᵢᵢ+Uᵢᵢ),   p₁₁=d²+dλ tr(S+U)+λ²J.

Vacuum terms vanish in normal order, leaving one power per detected particle. Thus this robustness concerns phase after coherent capture only. Mixing, drift inside the aperture and correlated readout are excluded.

For known S with unequal diagonal entries the blank mean difference identifies λ, then either mean gives d. Assume λ>0. Subtract blank means and divide by λ. Their slopes in x are Lᵢ₁ Lᵢ₂ with zero y slope. Subtract the blank coincidence and d times the sum of mean differences, then divide by λ². The result has y slope −H det L since Im U₁₂=y det L/2. Therefore global identification is equivalent to at least one nonzero mean slope and H det L nonzero. Sufficiency follows by triangular inversion. Otherwise the three affine rows have rank at most one and a small diameter in their kernel gives identical full tables. In particular an empty background or independent draws matching the two means lose y even with known gain. A classical correlated table can reproduce these bits. This is no contextuality witness. Unknown H cannot in general be inferred from the blank means.

## DPC2 · PROVED · Continuum realization and cost

Use the full-line filled negative sea and positive orbitals of [744](../phase-744-coherent-mode-buffer/FINAL-MEMO.md), the smooth taper and known poles of 748, no storage mixing and independent unrotated releases. Trim the common power to .092 by vacuum loss using the calibrated lower bound of 748 before any additional common loss ℓ in [.98,1]. Take η in [.9,1], d in [0,.001], d+η≤1. The carrier cancels in the overlaps. From [746](../phase-746-sea-calibrated-buffer/FINAL-MEMO.md) at δ=.0002, L differs entrywise from [[f,g],[0,v]] by at most .00032 and the sea real and imaginary errors are bounded by .00137 and .00064. The [interval check](checks/dephase.py) and [receipt](experiments/dephase.txt) give S₂₂−S₁₁>.196, first mean slope before loss below −.088 and .0115<H det L<.0122.

Using half the trials for blanks and half for signal gives uniform O(1/N) squared risk for known compression matrices. Clip estimated λ and d to their allowed intervals before inversion and project onto the disk. This map is Lipschitz on the compact frequency cube by bounded denominators and bounded polynomial derivatives, followed by nonexpansive projection. Each of six empirical frequencies has variance at most 1/(4 floor(N/2)) for independent reset trials. This does not bound systematic model errors.

Even grant known λ=.092, d=0 and all 100000 trials for signal. Compare x=0, y=±1/2. Each cell changes in absolute value by at most g₀=.092²·.0122 because means agree. Cell lower bounds for 11,10,01,00 are .0008,.035,.035,.92 by interval evaluation. Thus single-trial affinity is at least 1−ε with ε=g₀² sum(1/lower bound)/8 by rationalizing square roots in half the squared Hellinger distance (sum of squared root differences divided by two). Product affinity squares to at least 1−200000ε. For product masses P,Q the equiprior Bayes squared error in y is (1/4) sum 2PQ/(P+Q) by posterior averaging, at least one quarter squared affinity by Cauchy–Schwarz. Hence worst-case squared error exceeds .16 for this fixed receiver even with perfect calibration. Blank substitutions are simulable by ignoring signal trials. This is neither an optimized receiver bound nor a universal ceiling.

Next optimize the exchange slope jointly with count noise over physically admissible capture planes.
