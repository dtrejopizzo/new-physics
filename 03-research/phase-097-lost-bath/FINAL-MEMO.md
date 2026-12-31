# CLOSED · A loss floor independent of counter count

## Record check

[Design](DESIGN.md), [sources](bibliography/), [DSE1–3](../phase-095-resolved-sea/FINAL-MEMO.md), [BWF1–3](../phase-096-bath-bandwidth/FINAL-MEMO.md). Keep the disk and the same controlled spectator. The following results concern bath access followed by phase correction on the stored disk. They do not bound arbitrary encodings before loss.

## LBF1 · PROVED · A uniform obstruction

Let C be the aperture compression of F from DSE1 on L²(I), including the tracial control. Each of C and 1−C is injective as in DSE2. Let f be a normalized B eigenvector of eigenvalue b>0. Every bath mode undergoes the same vacuum attenuation η in [0,1] after G and before readout. The measurement may use any finite even POVM on the surviving bath, including collective adaptive processing there. For the best phase-corrected radius factor R,

    1−R ≥ 2(1−η) sin²(g b/2) ||sqrt(C(1−C)) f||².

This is strictly positive at every fixed η<1 and 0<g<π. Uniform attenuation commutes with passive mode rotations by rotating the vacuum ports too, so the result includes finite counters with independent identical inefficiency.

Proof. Purify the local bath with a second copy using the gauge-invariant quasifree projection

    [ C       H   ]
    [ H      1−C  ],     H=sqrt(C(1−C)).

Squaring verifies the projection. Such a state exists by restricting the positive contraction to finite subspaces, diagonalizing the compression and taking independent occupations in its eigenbasis. The Wick minors agree on overlaps and define a consistent state on the norm closure. Its vector representation can be obtained by completing the algebra modulo null vectors with inner product ω(X*Y). Only an extension is needed. Add vacuum ports and mix system and vacuum by the same two-by-two rotation at every mode, defining the output fields by linear combination. Write ξ_0,ξ_1 for the original and G-transformed unit vectors.

Select the lost output mode corresponding to f and the reference mode Hf/||Hf||. Their off-diagonal contraction changes in modulus of the difference by

    δ = sqrt(1−η) |1−exp(−ig b)| ||Hf||,

since the conditional unitary acts by the eigenphase on f. The Hermitian hopping between these modes with phase aligned to the difference has norm one (a reflection on single occupancy and zero elsewhere). Its expectations differ by 2δ. This is a mathematical test on inaccessible systems, requiring no physical access to the purification.

For survivor effects E_j, isometrically map each branch to the direct sum of sqrt(E_j) ξ_a. Multiply the second branch in each summand by a phase aligning its inner product with the first. The overlap is now R by the same block argument as DSE2. The hopping commutes with every effect by disjoint even CAR locality, so its expectations are unchanged. Their difference is at most twice the distance of the corrected unit vectors, giving δ ≤ sqrt(2−2R). This proves the claim. Bounds persist for suprema of finite records. For the disk center and directional parity with the labels kept, the Fisher information is at most R since each conditional visibility lies in [0,1] and its square is at most itself. Thus retaining the labels cannot restore unit information in this protocol.

## LBF2 · PROVED · A constructive bound for arbitrary bath occupation

In the rescaled BWF3 sine plane P of dimension k diagonalize B_k=PBP there. Use those modes as counters and add g times the sum of the detected eigenvalues as feedback phase. The aggregate budget required is exactly L²=π² sum_{j≤k} j². Define

    r_k = min(TW, 2 TW (2+πTW)²/(π² k)).

For every bath state, including non-Gaussian ones initially independent of the disk, the achievable radius obeys

    1−R ≤ min(1, 2 g² TW r_k + (1−η) g TW).

Indeed write G_k=exp(−ig dΓ(B_k)). The trace norm of B−PBP is at most 2 sqrt(TW r_k) by splitting into (1−P)B and PB(1−P), factoring through sqrt(B), using Hilbert–Schmidt Cauchy–Schwarz and BWF3. Second quantization of the self-adjoint difference has norm at most its trace norm by the spectral occupation expansion. Integrating between the two exponentials gives ||G−G_k|| ≤ 2g sqrt(TW r_k). Perfect counters implement the multiplier ω(G_k*G), whose real deficit is half the expected squared difference of the unitaries.

At efficiency η the averaged feedback operator is diagonal in the same occupation basis. For each occupied subset the independently thinned phase differs in mean from the perfect phase by at most g(1−η) times the sum of occupied eigenvalues, using the unit Lipschitz bound on the complex exponential. The diagonal assertion follows because independent vacuum splitters give single-mode click effect η n and disjoint even effects multiply. Taking operator norm and using tr B_k ≤ TW gives the stated estimate even for off-diagonal input correlations.

## Consequence and limits

For fixed DSE1 parameters the optimal deficit with unrestricted count and bandwidth is bounded above and below by positive multiples of 1−η as η approaches one. For example the lower coefficient at C=I/2 is sin²(g b/2)/2 despite unchanged bath marginals. At perfect efficiency the finite RMS sequence restores the radius in the limit for the sharp sea as well. At g=0 no correction is needed. A pure empty bath has H=0 and no loss, excluding a state-independent positive constant.

These are bounds on recovery of the initial CD1 information. They establish neither an advantage over the unperturbed disk nor a universal ceiling for other interactions. Next convert the spectral coefficient to calibrated finite-aperture certificates and distinguish readout cost from physical storage and source coupling.

## LBF3 · PROVED · Explicit sharp-sea coefficient (post-design refinement)

For a centered sharp edge at zero and a=TW in (0,1), set m=sin(πa)/π. On the unit interval the B kernel lies between m and a by monotonicity of sinc up to π (differentiate sin z−z cos z). Its leading normalized f is positive by BWF2 and m≤b≤a by the constant trial and trace. Moreover b≤a (∫f)², so (∫f)²≥m/a.

On zero-extending f, projection of the full negative-frequency sea outside the interval has squared norm exactly ||Hf||² by P²=P. On x>1 its amplitude in modulus is ∫ f(y)/(x−y) dy divided by 2π. Indeed regularize the negative-frequency multiplier by exp(ε ν) for ν<0. The convolution kernel is 1/(ε+2πi(x−y)). Dominated convergence away from the aperture and strong L² convergence by Plancherel identify the exterior limit. Thus the exterior squared norm on x>1 alone is at least (∫f)²/(4π²) by integrating x^(-2). The other side gives the same lower bound using (1−x)^(-2). Consequently

    1−R ≥ (1−η) sin²(g m/2) m/(π² a).

This analytic coefficient uses the stipulated sharp background and known pulse parameters. A certified mismatch interval for the actual occupation remains open.
