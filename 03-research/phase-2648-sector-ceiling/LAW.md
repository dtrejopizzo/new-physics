# A common orbital basis misses information in every direction
## Record check
[Screen](bibliography/), [PT2644](../phase-2644-peak-tomography/LAW.md), [SD2647](../phase-2647-sector-design/LAW.md). Change 2647-6 by granting a third reported occupation to the passive rival. Priority open.

## SC2648A · CONDITIONAL · Experiment
Take the centered incident two-packet qubit and the same three captured orbitals x,y,z with common loss 4/5 as PT2644. Work locally in a real unit Bloch direction u. The passive class chooses any unitary basis of these three orbitals before simultaneous counting. No extra modes, within-shot adaptation or coherent use of multiple copies. Grant all three bits and arbitrary classical processing. Compare to unrestricted charge-conserving processing of the same modes. The directional optimizer may depend on u. Do not assume a joint optimizer.

## SC2648B · PROVED · Reconstruction
Let M be a pure-probe three-orbital one-body covariance after loss. Write adj for the adjugate. The zero and three particle masses are p₀=det(I−M), p₃=det M. The one-particle density and the complex conjugate of the two-particle density in the signed missing-orbital basis are

    R₁=adj(I−M)−p₀ I,     R₂=adj M−p₃ I.

Indeed in an eigenbasis these are the three probabilities with a single occupied or a single empty mode by quasifree factorization. Under a basis change U the second exterior power acts in signed complementary coordinates by det(U) times conjugate U, so conjugating that block puts both matrices in the same orbital coordinates. This also proves the formulas with repeated eigenvalues. Average these blocks and scalar masses for opposite probes and take half differences for derivatives. Do not apply the adjugate to the mixed-state mean covariance. All blocks are faithful by SD2647A.

For each block solve (R L+L R)/2=∂_u R for the Hermitian symmetric logarithmic derivative (SLD). Positive eigenvalue sums give uniqueness. Use scalar scores for the exterior masses. The matrix Q of directional quantum information has quadratic form Σ tr(R L²) including the scalars, equivalently Σ tr((∂_u R)L). For a rank-one measurement basis with diagonal score matrix D, its deficit relative to Q in this block equals tr(R(L−D)²): expand the square and use the SLD equation for each diagonal entry. Consequently an eigenbasis of L reaches Q for one direction. The two matrices L₁,L₂ can be diagonalized separately by a total-number-preserving unitary acting independently on each sector. Reading all occupations distinguishes all resulting basis vectors. This proves attainability for each direction with general neutral control. The ordinary directional upper bound for any POVM follows from Cauchy–Schwarz applied to the real trace pairing of E^(1/2)√R and E^(1/2)L√R for each effect E on the whole state, then summing.

## SC2648C · PROVED · Passive obstruction
Passive counting uses one and the same basis for L₁ and the conjugated L₂. It reaches the directional bound exactly when [L₁,L₂]=0 by faithfulness and simultaneous diagonalization. Let E_j be the off-diagonal part of L_j in a candidate basis. If both R_j≥μI the total deficit is at least μ Σ||E_j||²_HS by B. Moreover

    ||[L₁,L₂]||_HS ≤ 2(||E₁||_HS ||L₂||_HS + ||L₁||_HS ||E₂||_HS).

Expand using [E₁,L₂]+[diag L₁,E₂] and apply the triangle inequality. D proves μ=0.001 suffices, Σ||L_j||²_HS<8 and the squared commutator exceeds 0.000001 uniformly. Hence every passive Fisher matrix obeys

    F_pass ≤ Q − (1/32000000000) I.

This conservative lower bound on the loss is in absolute Fisher units. Randomized and cross-shot adaptive passive schedules inherit it by conditional score orthogonality. Discarding one bit cannot increase information because it replaces a score by its conditional mean.

## SC2648D · NUMERICAL · Uniform certificate
[Replay](checks/), [results](experiments/control.txt). The PT2644 graph interval propagates through six pure covariances. Check both shifted block matrices by positive leading minors. Solve the real nine-coordinate Hermitian linear systems by interval elimination with positive pivots. Summing squared Hilbert–Schmidt norms on the three coordinate axes gives less than four per block, hence the stated unit-direction bounds by Cauchy–Schwarz.

Form six matrix coefficients for the quadratic commutator on monomials x²,y²,z²,xy,xz,yz in direction coordinates. The exploratory unconstrained Gram test was inconclusive. Instead divide by a coordinate of largest magnitude and fix that coordinate to one. For each of three charts recursively bisect the other two coordinates in [−1,1], alternating axes. For every real and imaginary matrix entry bound its absolute value below by interval distance from zero; sum the squares. Accept only if this exceeds 0.001 times the upper bound on squared Euclidean length **squared again** for the unnormalized chart vector. Homogeneity certifies the entire sphere in 6,6,19 accepted boxes. Failed depth checks abort. The threshold is a post-inspection bound, not a computed minimum.

The diagonal entries of Q are approximately 0.18534, 0.17874 and 0.62851. Leading minors certify Q<0.65 I. With the fixed normalization of PE2645 the smallest generalized eigenvalue of Q−F₀ relative to G₀ lies between 1.1044 and 1.1045 by positivity at the lower endpoint and negative determinant at the upper. This is an upper benchmark, not a simultaneously attained design.

## SC2648E · PROVED · Two different losses
At the incident Bloch center each unit tangent has SLD u·σ and quantum information one. Thus capture into these three specific modes including loss discards over 35 percent of directional quantum information even before counting. C proves an additional strictly positive loss for passive counting on the retained state alone. With PE2645's common shift reference, the bound per paid trial is divided by four by restricting to the nuisance path of minus half the target change. A balanced reference split and independently diagonalized sectors attain Q(u)/4 for scalar displacement in that direction. Neither statement estimates a hardware cost.

## SC2648F · NO-GO · Equal bit distinction
No passive simultaneous basis on this support attains the directional quantum optimum, even with all three bits. The construction attaining it uses independent sector bases and reports all three bits. Its outputs cannot simply be declared attainable by the unreported-spectator design of SD2647. A two-bit controlled advantage still requires a lower design crossing a passive upper bound under that report restriction.
