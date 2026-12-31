# CLOSED · What survives all-record optimization?

## Record check

[Design](DESIGN.md), [screen](bibliography/), [exchange protocol and Gaussian bound](../phase-1207-exchange-phase-transfer/FINAL-MEMO.md). Use its uniform continuous phase w, independent input, fair independent analyzer setting j, fixed background prepared before j, and common identical channels. For any classical report r(j,string) of Euclidean norm at most one maximize E[w·r]. There is no access to a hidden mixture label. This is a one-copy directional reward. The full count vector is retained, including losses.

## OD1208A · PROVED · Exact optimum at fixed charge

Require exactly two particles on the four incident AB packet modes and one-body matrix I/2. Put τ=pη with packet capture p and independent click efficiency η as in EP1207B. For T_ji=⟨A_i B_j⟩ on the incident packets (rows indexed by j), the optimum is

    H* = τ³ ( ||T_X,:||₂ + ||T_Y,:||₂ ) / 8.

To prove sufficiency of the relevant statistics, first commute equal vacuum attenuation through the passive mixers. This is valid by rotating the independent vacuum ports with the same unitary, which preserves their vacuum. The preceding capture combines each packet with an independent identical gauge-invariant residual. Together each rail has annihilator √τ c plus independent centered noise of common occupation contribution b. In particular the pullback of an occupation is b+τ n and of a rail difference is τ times that difference. Products in disjoint rail groups factor at the level of these even observable maps. Equivalently these rules follow by expanding the products and contracting independent residuals.

In splitter group i let N_i=n_Si+n_Ai and D_i be the ideal incident output difference. Its four outcome projectors before attenuation are empty, double, and

    (N_i−2 n_Si n_Ai ± D_i)/2.

The first two are (1−n_Si)(1−n_Ai) and n_Si n_Ai. After pulling back, only the ± terms are off diagonal in the input occupations, with coefficient ±τ/2 on D_i. Indeed the double probability pulls back to b²+bτ N_i+τ² n_Si n_Ai by determinant invariance of double occupancy, and the empty probability follows by subtraction. The B analyzer has the same decomposition with sign term ±τ B_j/2 and its diagonal part depending only on local B number (including its degree-two factorial moment).

To contain a first harmonic, both splitter groups must supply their off-diagonal term since the input coherence connects different occupations in both S rails. The contraction is −w·A/2 as in EP1207A. In its product with any function of B number only the value at number one contributes, since A_X,A_Y vanish outside A singles and total charge is two. That term vanishes by the one-body matrix assumption. Hence the only informative strings are three signed singles a,c,h in {−1,1}, one per group. Conditional on j each has probability of the form

    constant − ach τ³ (T_j,: · w)/16.

Uniform averaging gives first vector moment −ach τ³ T_j,: /32 since E wwᵀ=I/2. A unit-ball report maximizes the contribution of each string by pointing along this moment, including an arbitrary direction for zero. Sum eight norms and average settings to obtain the formula. This accounts for all records without treating missed events as discarded trials.

## OD1208B · PROVED · Sharp matched comparison

By EP1207A the sum of singular values of T is at most one for convex Gaussian mixtures. The sum of row lengths is at most √2 times the Frobenius norm, hence at most √2. The mixture of equally likely products of aligned eigenstates of X on A and (X+Y)/√2 on B, common sign ±, gives T with both rows (1/√2,0). It has exactly two particles and one-body matrix I/2. Therefore

    best matched convex Gaussian = τ³/(4√2),
    best matched arbitrary      = τ³/4.

The latter follows from unit row lengths at most one by the norm of any equatorial Pauli product and is attained by Ψ+. The ratio for τ>0 is √2. The earlier factor two holds for a prescribed report. The optimized Gaussian example only estimates one quadrature.

There is also a sharp isotropic distinction. Define G by E[r|w]=r₀+Gw (affine by linearity on the input qubit). Subtract the constant for evaluating response only. The string formula gives G=τ³ U T/4 where each column of U is the average of the eight sign-corrected reports for one setting, of norm at most one. Conversely take those signed reports to realize any such U and set other reports to zero. Thus |det U|≤1, and |det T|≤1/4 for Gaussian mixtures by the singular sum. The smaller singular value of G is at most √|det G|≤τ³/8. Equality holds for T=I/2 from the equal X and Y aligned mixtures and U=I. For arbitrary backgrounds |det T|≤1 by row lengths, giving the attained τ³/4 with Ψ+. The factor two therefore survives optimized decoding for worst directional response within these assumptions.

## OD1208C · NO-GO · Mean charge and receiver changes

At ideal capture replace the fixed-charge condition by mean charge two. Mix equal probabilities of an A electron in the +X state with B empty, and an A electron in the −X state with B full. Both components are Slaters. The one-body matrix is still I/2, and B number reveals the sign s irrespective of analyzer. Report −s D_0 D_1 e_X. Its conditional mean is w_X e_X/2 by the exchange contraction, giving reward 1/4. This saturates the ideal fixed-splitter bound even for arbitrary independent AB states. Indeed condition on j and the B outcome before the splitters. Its probability is phase independent. The resulting normalized A state has equatorial mean vector v of length at most one. Only the four signed splitter singles have a harmonic, each with coefficient −ac v/8, giving total reward at most ||v||/4. Thus a mean constraint alone loses the optimized average separation.

If the receiver itself is free, measuring X or Y directly on S with equal probability and reporting the signed setting vector yields E[r|w]=w/2 and reward 1/2 ideally. This saturates the arbitrary independent-ancilla ceiling. Any measurement induces a qubit POVM by averaging over that ancilla. Each effect αI+v·σ has ||v||≤α and contributes at most α/2 by uniform averaging, with Σα=1 (integrate against the scalar trace measure for continuous outputs). Under the common channel, reporting the output difference times the setting vector gives τ/2. This receiver reads phase in single means, outside the blind class. Even within blind readout, allowing j to be known at preparation permits aligning both Slater rails along j with common random sign, attaining T_j,:=e_j separately and erasing the advantage. Independence of the late setting is essential.

## OPEN

Can the charge correction below be made sharp under uncertain calibration? Compare optimization across blind passive networks under the same delayed setting and fixed source controls. This does not deliver a universal advantage over the signal subspace.

## OD1208D · PROVED · Charge leakage from the same records

Retain the one-body matrix and calibrated b,τ>0 (also allow b=0), with arbitrary total charge. Write L=E[(N_AB−2)²]. For convex Gaussian mixtures

    H* ≤ τ³/(4√2) + τ² L/2.

Indeed for each B outcome o at setting j let f_o(n) be its diagonal probability term on number n. In the contribution from A_X,A_Y replace f_o(N_B) by f_o(N_B)−f_o(1) since the unconditional equatorial mean vanishes. The resulting vector has norm at most Σ_{n=0,2} |f_o(n)−f_o(1)| Pr(N_A=1,N_B=n), by the unit operator norm on A singles. Summing over o costs at most twice the probability of these sectors since f_o(n) forms a probability distribution. This probability is at most L. Each vector contributes at most τ²/4 times its norm after the four splitter sign outcomes as in OD1208C. The off-diagonal B contribution uses the singular sum without conditioning the Gaussian state on charge.

Let K count all six detected outputs and n=1+N_AB. The total is invariant under the passive rotations in the ideal measurement. Using the same single and double pullbacks gives

    E K(K−1) = 30 b² + 10 bτ E n + τ² E n(n−1)
             = 30 b² + 30 bτ + τ²(6+L).

Thus a measured moment determines the necessary correction given the calibrated parameters. For M independent shots the empirical mean of K(K−1) deviates by more than u>0 with probability at most 225/(Mu²) by its range [0,30] and Chebyshev. Use an upper confidence limit before division and budget calibration errors separately. No conditioning on a successful total count is required.
