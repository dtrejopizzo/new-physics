# The binary advantage reverses at the coherence midpoint

## Record check
[Screen](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [2771](../phase-2771-linear-capture/LAW.md), [2772](../phase-2772-thermal-retention/LAW.md). Reopen 2772-7. This is a comparison of a specified count record to ideal subspace access. It is not a maximization over all receivers under cap 866.

## CO2773A · CONDITIONAL · Continuous experiment
Use TR2772, with independent attempts. In the orthonormal incident cosine basis the source density is (I+xY)/2 for Pauli Y and −1<x<1. This is a continuous imaginary coherence with fixed time and energy densities. Equivalently it mixes the two endpoint rays with weights (1±x)/2. Their equal success probabilities preserve these weights after heralding. Average output states, not covariance determinants. Estimate a small displacement x about zero. Compare the full 2771 word law with access to the thermal contrast plane after the same η=.8 attenuation. The latter is an ideal benchmark. All local axes are set at the nominal model point.

## CO2773B · PROVED · Signal plane optimum
Let dθ be the positive eigenvalue of the unattenuated aperture contrast. In its eigenbasis the two covariances after loss differ by ηdθ diag(1,−1). Conjugate time reflection exchanges the eigenlines and states, so both determinants agree and the midpoint diagonal entries agree. The full two-mode state derivative has only the one-particle block ηdθ Z/2 by the Paper 02 word formula. Write p₁ for the one-particle probability, common to both endpoints. At the midpoint this block of the state has equal diagonals p₁/2 with possible off-diagonal coherence. The symmetric logarithmic derivative is ηdθ Z/p₁ there and zero elsewhere by anticommutation with the off-diagonal part. Therefore

    I_S=(ηdθ)²/p₁.

Counting in the eigenbasis attains it. For any effect E the probability derivative is Re tr(ρ E L) with L the symmetric logarithmic derivative. Cauchy–Schwarz bounds its squared value by tr(ρ E) tr(ρ L E L). Summing proves the optimum including general measurements. On independent products the logarithmic derivatives add with zero cross means, covering collective readout.

## CO2773C · PROVED · Paid comparison
Fix 100000 attempts, 45000 target at x+z, 45000 reference at z, and 10000 off-source for common bath monitoring. Here z is an unknown common additive preparation bias near zero. Off trials contain no x or z. Allow additional smooth common bath nuisance with identical signal and reference derivatives at the nominal midpoint. For either record write I for its accepted-copy Fisher information and d for the common herald success. The per-attempt information on each active cell is dI since failure probability is independent of coherence. Subtracting half the z score from the x score gives opposite half scores on the equal active cells, orthogonal to every common nuisance and zero on off trials. This is the efficient score, with total information 22500 dI. For the ideal plane the same upper bound follows along the submodel dz/dx=−1/2 by B, and counts attain it locally. No estimated bath is assumed known to improve the bound. This is pointwise information at a specified design, not a finite-sample risk guarantee or a protocol for arbitrary unknown orientation.

## CO2773D · NUMERICAL · Sharp benchmark
[Replay](checks/control.py) uses the 2771 rational vertices and polarization moments. For the sharp signal plane use raw columns b₁,b₃, Gram G and sea form A. The attenuated covariance averaged over labels in these raw coordinates is M=η(A+G²/2). **Correction to the midpoint shortcut:** p₁ must use the average of the endpoint determinants. In orthonormal coordinates det M_mid exceeds each endpoint determinant by (ηd₀/2)², since the diagonal midpoint is scalar and the perturbation is along Z. Thus

    p₁ = tr(G⁻¹M) − 2 det(M)/det(G) + (ηd₀)²/2.

The polynomial monomials give moments m_i=1/(i+1) for even i and zero otherwise. For i>j the real part of the sea correction for (−iy)^i,(−iy)^j is Re(i^(i−j+1)) times Σ_{k=0}^{i−j−1} m_{i−1−k}m_{j+k}/(2π), by antisymmetrizing the Cauchy kernel. For i<j reverse the quotient sign with exchanged indices before applying the phase. All these forms are real. The polygon probabilities use both, first minus both, total minus first minus both, and the complement. For endpoint probabilities P,Q its midpoint information is Σ(P−Q)²/[2(P+Q)].

RETRACTED calculation (2027-01-01, DERIVED). The preliminary .467662 one-sector value and .195533 information used the determinant of the mean covariance. The input is a mixture, so that substitution drops the term shown above. Corrected center values are .513384 and .178119 to six decimals truncated. The conclusion below uses only the corrected formula.

For outward bounds the 2771 signal polynomial error is <10⁻¹⁹ in norm. Both Gram and sea entry errors are below 10⁻¹⁷ by contraction, including the π substitution (the principal-value part has norm ≤1/2 with its true prefactor). Entries of G,A,M are below 2 in modulus, giving M errors below 10⁻¹⁵ by the two-product formula. Expanding the displayed numerator and determinant gives errors below 10⁻¹², and det G>.14 gives p₁ and information errors below 10⁻⁹ by quotient subtraction. Thus p₁<.51341 and .17810<I_S<.17813. For polygon words the 2771 raw covariance errors below 10⁻¹⁰ and Gram floor .979 imply word errors below 10⁻⁸ by the trace and determinant formulas. The summand in D has partial derivatives bounded by 3/2 (write it as (P+Q)/2−2PQ/(P+Q)), extending the Lipschitz bound to the origin. Hence .16266<I_polygon<.16269.

## CO2773E · PROVED · Warm reversal
Use r,a,c of TR2772 with θ≤1/75. For each label the polygon output law moves by at most c in total variation. Thus information increases by at most 6c by D. In the signal plane align both thermal eigenlines to their sharp partners with phases chosen as in TR2772D. The two-column isometry changes by ≤√2 a, so each compressed covariance changes by ≤η(b+2s+2√2 a) by telescoping and TR2772B. TR2772C gives p₁≤.51341+c+4a. Also dθ≥.37799−r. The rational control therefore gives

    I_S > .17731,     I_polygon < .16729,     I_S/I_polygon > 1.059.

The common factor in C preserves the ratio. These are conservative bounds at the midpoint and not estimates of observed performance.

## CO2773F · NO-GO · Restricted inference
The binary improvement does not imply continuous midpoint Fisher dominance. The full polygon count record loses even before reducing it to a signed decision. This does not exclude another basis on its plane or a different optimized capture. It also does not compare two realizable controls under identical switch constraints. Energy and time marginal laws separately are constant along this diameter by the Pauli pair symmetry for the incident mixture.

## CO2773G · OPEN · Next test
Optimize specifically for information. First vary the plane away from the thermal signal span, allowing a new readout basis. Seek a strict derivative of attainable information, then certify a finite switched design under the same calibration law. A merely positive local gain would still not settle Pillar IV.
