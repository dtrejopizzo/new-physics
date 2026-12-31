# CLOSED · Calibrating continuous logical phase with Slater probes

## Record check

[Coverage](bibliography/). DC1288D prescribed a unitary tolerance. Here distinguish certification of that specification from inference on one known code. All results DERIVED. Sample allocations selected during analysis.

## SC1289A · PROVED · Independent-use obstruction

Compare identity with a phase θ=1/2000 on one mode. Even up to common phase their one-particle operator distance exceeds 1/6000 since half the chord is sin(θ/2)≥θ/2−(θ/2)³/6. Each use acts on Fock space by exp(iθ n) with n a projection. Any common input including an ancilla has purified overlap modulus ≥cos(θ/2) by convexity of the segment joining 1 and exp(iθ). For any measurement the classical affinity Σ√(p q) is at least this by inserting the effects in the overlap and applying Cauchy–Schwarz. With fresh inputs chosen from classical histories, transcript affinity is at least cos(θ/2)^N by conditioning successively on the same prefix. Thus TV≤√(1−cos(θ/2)^(2N))≤√N θ/2 by factoring p−q into square-root sums and differences and using Bernoulli's inequality. At 100000 uses TV<.08. The sum of false acceptance and rejection exceeds .92. This excludes uniform certification at the previous tolerance with small errors under independent uses. Coherent repeated passes are outside the bound.

## SC1289B · PROVED · Exact response from simple probes

Fix L≥2 disjoint rail pairs, one electron per pair in a common known positive-frequency temporal profile such as FC1287C. Use pair-ordered occupation conventions. The unknown repeated state is supported on A=all lower and B=all upper, with Bloch vector r=(x,y,z) in their ordered basis (ρ_AB=(x−iy)/2). This is a continuous many-body promise. A trusted common relative rail phase is needed for transverse coordinates. No known logical superposition is required as a calibration input.

Each setting returns one ±1 score including all invalid events. Assume stationary response, identical independent background and no information about trial type beyond the prepared quantum state. The mean observable O is an arbitrary Hermitian contraction. Compress to the code as bI+uX+vY+wZ. A and B probe means are b±w. To find u,v use the Slater product of single-pair vectors (|0⟩+exp(iφ_j)|1⟩)/√2. Draw the first L−1 angles independently as uniform cube roots of unity in phase, choose a fair sign s, and set the last angle so exp(iΣφ_j)=s exp(iα).

In the mean expansion each matrix element O_pq carries 2^(−L) exp(i(q−p)·φ). Averaging first angles retains only constant difference vectors because their component differences lie in [−2,2]. Weighting by s removes the diagonal. Only AB and BA remain. Thus 2^(L−1) s times the score estimates u cos α+v sin α without bias. Choose α=0,π/2. This works even when the analyzer mixes code and leakage states.

Stack three settings into b and a real matrix M with rows (u,v,w). Observable equivalence on the Bloch ball is precisely equality modulo ker M for these binary records, by the affine means b+Mr. Full rank is necessary and sufficient for injectivity on the ball. Ideal settings measure products of pair X operators, the same with one Y, and one Z. They compress to the logical Pauli triple. In the identical capture model of AT1284B using count differences with invalid score randomized fairly, M=diag(s₀^L,s₀^L,s₀) for squared transfer s₀, by independent conditional flips and cancellation of offsets. The finite aperture in FC1287C therefore admits a well-conditioned nominal response. Actual inference uses the fitted response.

## SC1289C · PROVED · Finite calibrated reconstruction

Take L=3. Per setting spend 12000 trials on each transverse probe ensemble, 2000 each on A,B, and 5000 on the unknown. Total 99000 independent three-electron runs, including all calibration. Estimate b,w by half sum and difference. Write hats for the sample estimates and y_obs for the three science means. For fixed true r the residual y_obs−b_hat−M_hat r has each component a centered sum of independent variables. The sum of squared half ranges is at most

V=1/5000+16/12000+1/2000

because x²+y²≤1 and the two diagonal weights (1±z)/2 have squared sum ≤1. Hoeffding and a union bound give probability ≤6 exp(−.165²/(2V))<.01 that any component exceeds .165 in magnitude. This is uniform in the true state as a coverage statement. It does not require conditioning on the fitted matrix.

Report the intersection of the Bloch ball with the three fitted residual slabs of half width .165. If M_hat is invertible, project M_hat inverse applied to y_obs−b_hat onto the ball. Its Euclidean error is ≤√3·.165/σ_min(M_hat) on the same event by nonexpansiveness. Report inconclusive for empty sets or poor conditioning. At observed σ_min≥.75 the bound is below .382. Transverse phase is undefined at zero radius. At radius R exceeding the error bound e the angular error is ≤arcsin(e/R) by tangency. These are prospective guarantees, without observed data or a guarantee of passing the conditioning screen. The result does not certify CHSH isolation, the full Gaussian witness or reconstruction outside the code.

## SC1289D · PROVED · Sharp probe penalty for black-box readout

For a Slater determinant of L orthonormal orbitals let C,D be their coefficient matrices on the A,B rails. Then C* C+D* D≤I. The magnitude of the coherence is |det C det D|≤2^(−L) since det(D*D)≤det(I−C*C) by eigenvalue monotonicity and each eigenvalue λ of C*C satisfies λ(1−λ)≤1/4. Other fixed particle numbers give zero, and convex mixing preserves the bound. Equal rail products attain it.

Consider binary devices O=±ε X_code extended by zero, 0<ε≤1. With any Slater probe the absolute mean is ≤ε 2^(1−L). Opposite devices therefore have one-step affinity ≥√(1−ε² 4^(1−L)). By A the adaptive transcript TV is ≤√N ε 2^(1−L). Achieving both errors ≤.1 requires N≥.64·4^(L−1)/ε². The transverse estimator in B matches this scaling at fixed confidence by Hoeffding. This lower bound concerns arbitrary binary devices with Slater probes only. A structured passive analyzer, richer output records or calibrated entangled standards can change the cost.

## OPEN

Remove trusted probe phases or quantify their drift. Account for unknown population outside the code and compare the full count experiment with the binary reduction. No device feasibility or priority claim.
