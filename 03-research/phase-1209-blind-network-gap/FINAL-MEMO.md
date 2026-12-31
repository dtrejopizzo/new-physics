# CLOSED · Uniform separation over six-port passive networks

## Record check

[Design](DESIGN.md), [screen](bibliography/), [packet and score conventions](../phase-1207-exchange-phase-transfer/FINAL-MEMO.md), [decoder comparison](../phase-1208-optimal-exchange-decoder/FINAL-MEMO.md). The receiver class now includes every passive U(6) followed by all six occupations with arbitrary unit-ball vector reports. Settings may randomize independently of input and background with the setting disclosed to the decoder. Blindness is required separately at each setting before losses. No extra ports, sequential coherent feedback or side label correlated with the preparation. The same four ancillary packet modes carry exactly two electrons, independent of the equatorial signal, with one-particle matrix I/2. Uniform phase and the reward E[w·r] are retained.

## BN1209A · PROVED · Network-independent ideal bounds

For signal basis states 0,1 let the ideal output amplitudes for record y act as linear functionals u_y,v_y on the two-particle background space. Write z_y=u_y ρ v_y* for background density ρ. Then the probability has constant term plus Re(exp(−iθ) z_y). Hence optimized reward is Σ_y |z_y|/2 by the circular second moment. Each family individually resolves the identity by isometry.

Each output row has at most one nonzero signal coefficient since its mean has only the signal product as possible harmonic. Partition rows into L,R supporting the two signal columns respectively, assigning empty rows arbitrarily. Back-propagating the partition gives orthogonal ancillary spaces of dimensions l and 4−l, with one signal orbital on each side. Decompose ρ by ancillary left particle count n. In a record with n+1 left particles the only contributing block is ρ_{n,n+1}, since the signal contributes one on the left for u and zero for v. Therefore

    2H* ≤ Σ_n ||ρ_{n,n+1}||₁

by singular decomposition and Cauchy–Schwarz on the two lists of output amplitudes for each pair of unit singular vectors. Each term is at most √(p_n p_{n+1}) for sector masses p by factoring through √ρ and Hilbert–Schmidt Cauchy–Schwarz. If l differs from two there are at most two sectors, giving H*≤1/4. For l=2 the sum is bounded by √(2p₁(1−p₁))≤1/√2. Thus every background obeys H*≤1/(2√2).

For a convex Gaussian state of exact charge two each pure Gaussian component has that same charge by positivity (use the occupation decomposition in [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md)). Such a component is a Slater determinant. Indeed fixed charge kills anomalous means and Wick gives number variance Tr γ(1−γ)=0, so γ is a rank-two projection and both its orbitals are occupied with certainty. For any such projection P the corresponding determinant projector on the two-particle sector is at most dΓ(P)/2 by counting occupied P orbitals. Averaging gives ρ≤dΓ(I/2)/2=I/2. Hence ||ρ−I/4||≤1/4. For l=2 both adjacent blocks have rank at most one because the outside sectors are lines. Their trace norms equal operator norms and each is at most 1/4 by compression of the centered operator. Consequently **H*≤1/4 for every matched convex Gaussian network**.

Equality is attainable. In the exchange splitter of 1208 use a single B setting X and the equally weighted common-sign X products on A,B. Report the signed X vector of 1207. The X correlation is one so the uniform phase reward is 1/4. A fixed analyzer is permitted here. The bound holds setting by setting for random networks.

## BN1209B · PROVED · Two tritters beat the optimized Gaussian class

Order the input triples as (S₀,a,b) and (S₁,c,d), letters denoting distinct ancillary orbitals. Take the normalized ordered wedge state

    ψ=(ab+cd+ac−bd)/2.

Its one-particle matrix is I/2 since the four rows of the antisymmetric coefficient matrix have squared norm 1/2 and are orthogonal. It can be made by a passive rotation of the exchange preparation in 1207. Explicitly ψ=[a(b+c)/√2 + (c−b)d/√2]/√2, a sum of two disjoint orthonormal determinants. Apply the same three-point Fourier matrix F_{rs}=ω^{rs}/√3, ω=exp(2πi/3), r,s=0,1,2, independently to the two triples. Every row is blind.

For outputs with two left particles and one right, denote the missing left row by i and the occupied right row by j. The S₁ branch uses ab and has modulus 1/6 by the complementary minor formula for a unitary (cofactor at row i and column s equals det(F) times the conjugate of F_{is}). The S₀ branch uses ac and −bd. The minors on columns (0,1) and (0,2) have opposite cofactor signs, so up to a common unit phase its amplitude is

    (ω^(−2i+j)+ω^(−i+2j))/6.

The two terms agree when i+j=0 modulo three, giving modulus 2/6 on three records and 1/6 on six. Thus the sum of the absolute cross products is 12/36=1/3 on this sector. Interchanging triples sends ac and bd to their negatives and swaps ab,cd, preserving both absolute cross products after relabeling (the entire mixed-sector amplitude changes sign). The other sector contributes another 1/3. Extreme counts have no interference. Therefore H*=1/3, a factor 4/3 over the optimized matched convex Gaussian class. The exact coherent supremum is between 1/3 and 1/(2√2).

## BN1209C · PROVED · Uniform channel scaling and directional guarantee

Use the six independent copies of the finite band and gate construction of 1207 with common τ=pη. At each output, occupation pulls back to b+τ n, with b the common offset. The full observed law is the ideal law passed through independent bit channels with click probabilities b and b+τ on empty and occupied ports. Indeed identical residuals are independent gauge-invariant Gaussian modes with scalar covariance, unchanged by the network. Expanding products of output occupations then gives the product pullback on distinct modes and inclusion-exclusion gives the law.

Ideal harmonics of every moment of degree below three vanish. Expand a normal-ordered pair. Its phase term needs a signal creation and annihilation at different rows since each row is blind. The residual background contraction between those rows is zero since their ancillary components are orthogonal by unitarity and disjoint signal support and γ=I/2. This argument covers all pairs. Higher than third moments vanish by exact total number. Thus the polynomial

    Σ_y z_y ∏_{i in y} x_i

is homogeneous of degree three both in x and in x−1 (expand about the all-ones vector). In particular Σ_{y⊇D} z_y=0 for every proper lower degree subset D. To see the channel action, its output polynomial is

    Σ_y z_y ∏_{i in y}[1+(b+τ)(x_i−1)] ∏_{i outside y}[1+b(x_i−1)].

Expand occupied factors as the common factor plus τ(x_i−1). Every term selecting fewer than three τ factors cancels by the subset sums. The remaining expression is τ³ Σ_y z_y ∏_{i in y}(x_i−1) ∏_{i outside y}[1+b(x_i−1)]. Terms containing additional b factors also cancel: for any set E of size above three their coefficient is proportional to Σ_{y⊆E} z_y, zero by inclusion-exclusion on the complement of size at most two. Hence the entire harmonic vector scales exactly by τ³. All score ratios persist for τ>0, with absolute scores attenuated. The required RMS and band cost are those of 1207 since the mixers act only on rail labels.

For arbitrary reports write E[r|w]=r₀+Gw. The smallest singular value is at most half the sum of singular values, which equals the maximum reward after an orthogonal report rotation (the reward is Tr G/2). Conversely choose a score-optimal report aligned with each first moment, giving a symmetric positive response by summing positive rank-one matrices. Randomize between the network and its quarter-turn signal phase shift, undoing the rotation on reports. The two responses average to half the trace times identity. This keeps the setting independent and every row blind. Thus the same optimized gap holds for the worst directional response with randomized settings.

## OPEN

The theorem concerns a matched fixed-charge six-mode input, identical channels and this directional score. Extra vacuum ports, independently engineered reference particles, receiver drift and full resource calibration remain open. Direct nonblind signal readout still reaches τ/2. This does not establish superiority over unrestricted signal measurements or a universal uncertainty principle.
