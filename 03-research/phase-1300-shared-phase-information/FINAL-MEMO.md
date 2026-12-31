# CLOSED · Shared phase information and the cost of an unresolved label

## Record check

[Coverage](bibliography/). FM1299C concerned each two-dimensional promise separately. Here all phases vary on the same mixed input. The matching construction, label circuit and finite-radius bounds were added during analysis. All claims DERIVED. No priority claim.

## SI1300A · PROVED · Exact unrestricted benchmark

On the L-electron sector of 2L modes let m=binom(2L,L)/2 and pair complementary occupation words A_j,B_j. Use the direct sum with weights 1/m of balanced qubits with off-diagonal ρ_BA=r exp(iφ_j)/2 within each normalized block. Fix 0<r<1. All m phases are unknown. Optimize the worst over the phase torus of the smallest eigenvalue of the classical Fisher matrix of one fixed single-copy POVM, including recorded random settings. Coordinates are angles in radians. Write f(r)=1−√(1−r²).

The optimum is f(r)/m. Indeed each effect can be pinched to the blocks without changing any probability. Refining by the block label increases Fisher information in positive semidefinite order: the coarse score is the conditional expectation of the refined score and the difference is the expected conditional covariance. The refined matrix is diagonal, with each entry 1/m times a single-qubit information. Its circular average is bounded by f(r)/m by FM1299C. Conversely read the label without resolving the two alternatives and use a uniformly rotated equatorial measurement inside each block. This realizes the constant matrix f(r)I/m. The information discarded by forgetting the label is exactly the covariance above. This is a single-copy minimax result with fixed common radius and weights.

## SI1300B · PROVED · Universal ceiling for Slater effects

Consider POVMs resolving into positive multiples of normalized Slater projectors on this sector. Refinement can only help. This includes any randomized passive unitary and complete number counting, also with additional vacuum modes since projecting a decomposable exterior product onto a one-particle subspace gives another exterior product or zero. The phase mask can be absorbed into each unitary. No assertion is made for entangled ancillas or collective measurements.

Normalize the effect trace by 2m to obtain a probability measure μ. For a Slater vector with coefficients a_j,b_j in each pair put v_j=2|a_j b_j|. Then Σv_j≤1 and v_j≤c=2^(1−L) by AC1298B or the complementary determinant bound SC1289D. The density relative to μ is 1+x, where x=rΣv_j cos(φ_j+α_j) with known offsets from the effect.

For this effect the torus average of the Fisher trace contribution is E[|∇x|²/(1+x)]=E[x log(1+x)] by periodic integration by parts and Δx=−x. Put R=|Σv_j exp(i(φ_j+α_j))|. Averaging a common angular translation and integrating by parts in that one angle gives E[f(rR)] by the same integral as FM1299C. Since R≤1 and t↦f(r√t) is convex and zero at zero,

E[f(rR)] ≤ f(r) E[R²] = f(r) Σv_j² ≤ c f(r).

Integrate over μ and divide by m to bound the worst smallest eigenvalue by c f(r)/m. For L≥2 the last combined bound is strict for each POVM at r>0: equality requires Σv_j²=c, hence 1/c nonzero entries all c. Their random phasor sum has positive probability of magnitude strictly between zero and one, where the chord inequality is strict. Compactness of the finite vector constraint set and continuity give a strict bound even on the supremum for fixed L,r.

At six modes this yields a greater than fourfold information ratio for the unrestricted optimum over the best Slater-effect worst-direction guarantee. At eight modes the ratio exceeds eight. This compares minimax Fisher values for the specified family and resource classes, without a claim about a calibrated device or all marginal benchmarks.

## SI1300C · PROVED · Sharp weak-contrast limit and fixed mixer loss

For each perfect matching of the modes, take the subspace of one occupation per edge. Measure equatorial ± superpositions on each edge with independent uniform local phases. Its product basis consists of Slaters and sums to that subspace projector. Combine all matchings with effect weight 1/L! per matching. Every occupation word belongs to exactly L! such subspaces by bijections between occupied and empty sites. Thus this is a normalized POVM on the sector. It is not a claim that uniformly picking a matching and dropping invalid outcomes implements the POVM.

Every such vector has complementary v_j=c on 1/c pairs and zero elsewhere. Permutation symmetry makes ∫v_j² dμ=c/m. More generally with independent random input phases each complementary character is orthogonal to all others and their conjugates for distinct unordered pairs. Each character is uniform. At every phase vector the μ average of ∇x ∇xᵀ is therefore diagonal with entries r²∫v_j² dμ/2. The denominator 1+x costs no lower-bound factor: shifting any one input mode phase by π negates every complementary term, so the paired reciprocal average is 1/(1−x²)≥1. The matching construction admits these phase shifts by its uniform edge phases. Thus its minimum information is ≥c r²/(2m), proving the ratio to the unrestricted optimum tends to c as r decreases to zero. The relative limit concerns r>0 since the angles are unidentifiable at zero.

For the six-mode cyclic Fourier record the corresponding ratios d_j=m∫v_j²dμ equal 2Σ_Y |det U[Y,A_j]|⁴ by FM1299B. The [exact enumeration](checks/local.py) gives six values 1/9, three 5/36 and one 1/4. With a recorded uniform permutation of inputs they all become 2/15. At every phase the matrix is bounded below by diag(d_j) r²/(2m) and above by that same matrix divided by 1−r² by the paired reciprocal identity. Hence the fixed mixer's worst-direction ratio tends to 1/9, improved to 2/15 by relabeling. Full unbiased contrast for every coordinate does not preserve the simultaneous Fisher information.

## SI1300D · PROVED · Number-conserving realization and error boundary

For six stored modes holding exactly three electrons, measure four commuting parities n_1 XOR n_j, j=2,...,5. These determine the first five bits up to global complement. The sixth is fixed by total weight three and flips under this complement. Thus a valid syndrome identifies exactly one unordered pair. A single auxiliary electron in sixteen paths indexed by four bits b can implement the readout. Prepare uniform amplitudes, apply the diagonal phase exp(iπΣ_{j=2}^5 b_j(n_1+n_j)), then a four-bit Walsh transform. Character orthogonality gives the syndrome deterministically on each word with identical amplitudes on complements, preserving intra-pair coherence. The diagonal generator is a sum of density products with pointer path occupations, conserves particle number and has norm ≤8π. A unit-area sine-squared pulse of duration τ as in FM1299D bounds peak angular norm by 16π/τ and slew by 16π²/τ², excluding auxiliary optics.

Conditioned on the syndrome, pair the occupied sites of A with those of B. Balanced hopping followed by count differences implements equatorial Pauli measurements on each edge. The product of outcomes interchanges the two words with an adjustable phase (absorb the fixed fermion permutation sign into one axis). Restricted to the block its binary effects are exactly the equatorial projections. One uniform angle suffices. This attains A. It requires a coherent parity measurement, storage through feedback and an auxiliary control resource excluded from B.

The family embeds in the FC1287C positive-frequency packets of six distinct chiral lines. The stated Fisher equality is on the stored ideal sector. Under identical attenuation s, the probability of any count-bit corruption on a basis word is ≤6(1−s) by AT1284B. For a stronger controlled example take pure loss into empty residuals. No loss has probability s³ independent of the phases and gives the exact original state. Every lost-electron branch kills the complementary coherences since no annihilated mode is occupied in both alternatives. Record total number and retain all flags. The resulting Fisher matrix is exactly s³ f(r)I/10. At s>69999/70000 the fraction exceeds .99995. This empty-residual assumption requires isolation from filled background modes and is not implied by positive incident energy. The comparison with ideal passive readout does not price calibration, phase drift or time spent on feedback.

## SI1300E · PROVED · Exact thermal transfer

Post-design extension. Allow identical independent gauge-invariant residuals as in AT1284B with flip probabilities a for empty to filled and b for filled to empty, a+b=1−s. The total weight retained in the three-particle sector is

w=Σ_{k=0}^3 binom(3,k)² a^k b^k (1−a)^(3−k) (1−b)^(3−k).

Indeed equal numbers of gains and losses are required. The input diagonal is uniform on that sector. Output occupation diagonals stay uniform within each particle number by permutation symmetry. Diagonal input cannot generate off-diagonals by covariance under independent rail phases. Conversely each complementary matrix unit is the unique operator with its full signed occupation character, so the channel maps it to a scalar multiple of itself. The scalar is s³ by expanding the six-field transition monomial in the dilation as in UA1297C. Thus other sectors carry no phase information, and conditional on three particles the original family returns with radius r s³/w. Here w≥(1−a)³(1−b)³≥s³. For s>0, recording all sectors and using D gives the exact unrestricted optimum on the attenuated state,

w f(r s³/w)/10.

For the upper bound pinch and refine the total number as in A, since no coherence connects the sectors. For the lower bound total count after the number-preserving circuit supplies this same flag. Relative to even the ideal Slater ceiling, the ratio is greater than 4 s⁶ (1+√(1−r²))/2 by f(t)≥t²/2 and w≤1. At r=1/2 and s>69999/70000 the ratio exceeds 3.73. This comparison assumes known stable channel parameters, identical residuals independent of the input, and an otherwise perfect receiver. The capture lower bound is a matched-source design from FC1287C, not a laboratory efficiency.

## OPEN

Find the optimum for implementable passive mixers at finite contrast. Determine whether the label advantage survives correlated backgrounds, imperfect coherent parity gates and nuisance calibration at fixed elapsed time. No claim about universal uncertainty follows from this family.
