# A few-level clock and gain separation in a filled sea

## Record check
[2303](../phase-2303-amplitude-threshold/LAW.md) allows a growing output alphabet. [2302](../phase-2302-clock-threshold/LAW.md) gives a grid converse. [Screen](bibliography/) is preliminary. The alias converse and unitary mixed family were developed after the design. All rates are asymptotic at fixed source budget and detector efficiency.

## SG2304A · CONDITIONAL · Contract
Keep 2302A with one common L-interval uniform grid and fixed slew S. Real and imaginary command nodes belong to Δ times the integers from −K to K, K a fixed positive integer independent of n. Zero endpoints, linear interpolation, one global Δ per experiment, one terminal occupation per rail, n matched blocks. The common scale and L may depend on n. The lower bound uses the filled negative half-line. The upper bound allows all 2296A backgrounds. A second experiment permits a finite menu of paired gains and clock divisors, set before each block, with exact gain calibration. Hardware switching time is not included.

## SG2304B · PROVED · Separation
With one scale the optimal expected gated half trace risk over clocks and steps has order n^(−1/11) for sufficiently large fixed K. For any fixed K the lower bound holds. With O(1+log log n) selectable scale/clock pairs and fixed K per pair the sharp n^(−1/10) order is attainable. No necessity for this number of gains is claimed.

## SG2304C · PROVED · One-scale upper bound
Set J=n^(1/11), L=ceil J, Δ=c/L. Use the grid dual A* of 2302C directly on ordinary cosines through index 2J, without edge correction. Amplitude is bounded and slope O(L) by the hat formula even at the endpoints. Use the 2303 signed replicas with R=J. Each command has at most a fixed number of levels since the pre-rounded amplitude is O(1/J) and Δ is comparable. Choose the common amplitude constant γ and c small for slew, then K large enough for all signed sums and integer multipliers. Random thresholds still use O(log n) classical bits.

For clarity replace the target in this argument by the unnormalized gated density transformed by A⊗A on both sides. The trace change is O(1/L) by 2302C and the source derivative bound, telescoping on pure vectors then averaging. This transformed density has bounded mean squared derivatives: successive interior nodal averages differ by the average of f(t+h)−f(t), h=1/L. Jensen and Cauchy-Schwarz bound their squared differences divided by h by the integral of |f'|² over the two hats' combined support. Summing uses bounded overlap, and copied endpoints have zero difference. Tensor with the bounded other map. Consequently shell masses p_i satisfy Σ i²p_i≤C by cosine Parseval.

Keep dyadic i≤j with ij≤J. For omitted pairs at fixed product P=ij the sum of trace bounds √(p_i p_j) is ≤C/P by Cauchy-Schwarz on i√p_i and j√p_j. Summing dyadic P>J costs O(1/J). Allocate floor(c₀ n t r^(1/2)) blocks per retained block with t=ij/J, r=i/j. The weights sum to a constant by geometric series in dyadic product and ratio, which determine the pair. Counts dominate the O(i²j²) settings since t,r≥1/J. By 2303E–F and 2301D the statistical cost per block is at most

    C i³ j² J² / √(n t √r) = C J^−1 t² r^(1/4).

This sums to O(1/J). Bias is ≤C i²j J^−6 per block by 2303E, negligible even summed over O(log² J) blocks. Normalize as in 2296D against the original target. This proves the upper rate without identifying clicks.

## SG2304D · PROVED · A finite lattice forces negative spectral mass
For any nonzero piecewise linear zero-extended waveform z on the uniform grid with nodes in the complex integer box of A,

    ||P₋ z||₂ ≥ c_K ||z||₂,

where P₋ selects negative angular frequencies. This concerns fixed finite K. Dilate time to unit mesh. Write u_j for its finitely supported nodes and Z(θ)=Σ u_j exp(−ijθ). The Fourier transform is proportional to Z times sinc²(θ/2) by triangular interpolation. Integrating over [−3π,−π] and using periodicity therefore bounds Σ|u_{j+1}−2u_j+u_{j−1}|² by C||P₋z||² via discrete Parseval, since the fourth power sine factor matches the second difference. Also Σ|u_j|²≤3||z||² by exact integration on each interval. Summation by parts gives Σ|u_{j+1}−u_j|²≤C||z|| ||P₋z||. Every nonconstant interval contributes at least one to this sum.

Interpolate a complex polynomial F on the finite box with F(u)=conj(u), including F(0)=0. Thus ∫z F(z) differs from ||z||² by at most C_K ||z|| ||P₋z||, since only nonconstant intervals contribute and z is bounded. For every integer k≥2 we also have

    |∫ z^k| ≤ C_{K,k} ||P₋z|| ||z||.

Here are details to avoid a boundedness assumption on the positive projection in sup norm. For real smooth compact f let y=2P₊f=f+iv. Its Fourier transform is integrable and square integrable, supported on the positive half-line. For l≥2, ∫y^l=0 by pairing y with y^(l−1) without conjugation, since products retain positive support by convolution. Expanding the real part for l=2s and isolating v^(2s) gives ||v||_{2s}^{2s} bounded by a finite sum of binomial multiples of ||f||_{2s}^(2s−j)||v||_{2s}^j with j<2s by Hölder. Hence ||P₊f||_{2s}≤C_s||f||_{2s}. Apply to real and imaginary parts and pass by smooth approximation in L² and L^(2s), identifying the L² limit. The zero integral of (P₊z)^k passes likewise using interpolation between L² and L^(2k). Subtract this power from z^k and factor out P₋z. Hölder bounds the remaining product in L² by C_k ||z||_{2(k−1)}^(k−1)≤C_{K,k}||z||₂. This proves the display. Apply it termwise to zF(z) and combine with the interpolation error to obtain D.

## SG2304E · PROVED · Noise floor on the capture row
If any nonzero code is reached then Δ≤S/L. Thus the drive has sup norm O_K(1/L). Apply D to its conjugate divided by Δ. The exponential survival factor in 2301A differs uniformly from one by O_K(L^−2). For all sufficiently large L, every nonzero capture row v therefore has ||P₋v||≥c'_K||v||, using zero extension. For a filled sea the positive-sector bit effect is η(||P₋v||² I + |P₊v><P₊v|). It dominates c||v||² I and is bounded above by I/4 by the action cap. Constants here and below may depend on fixed K,S,η. This step would fail for a vacuum.

## SG2304F · PROVED · Mixed-unitary lower bound
For m≥1 use 16m positive bands as in 2302F. Choose 2m line-orthonormal packets in the concentrated subspace, diagonalizing the aperture Gram on their span, with restricted norms ≥1/√2. Split them into two orthogonal m-planes. On the two tensor squares of these respective planes, each dimension D=m², use the trace-one density

    σ_U = [ I  U ; U*  I ]/(2D),     U in U(D).

It is positive by the norm square of x+Uy. Both marginals are independent of U because cross terms join orthogonal factors. Mix with baseline |g⊗g><g⊗g| using weight α=1/(10^6 m²) for σ_U. The energy is ≤100+2α(1600m)²<200 and pair aperture probability exceeds one half. Transmission is common because restricted cross planes remain orthogonal. The normalized gated half trace separation is ≥c α ||U−V||_F²/D: the incident off-diagonal difference gives α||U−V||₁/(2D), restriction has minimum singular value at least 1/2 on the tensor span, and ||U−V||op≤2.

For fixed capture rows v,w only the joint probability p varies. Its derivative along XU is αη²/D times a real matrix element of XU between projected row product vectors, each of norm at most ||v|| ||w||. Bessel on the real tangent basis gives summed squared derivatives ≤C α² ||v||⁴ ||w||⁴/D². By E, p≥c||v||²||w||² and each other probability is at least p as in 2301G. Zero rows carry no information. Thus Fisher trace per block is at most C α²/(D² L⁴). The Haar integration of 2301H in dimension D gives for any unitary decoder V

    D E⟨V,U⟩ ≤ √(C n α²/(D L⁴)).

Take m=ceil(C₁ max(1,(n/L⁴)^(1/14))) with C₁ sufficiently large. Then nα²/L⁴≤c D⁵, expected squared Frobenius error is at least D and nearest decoding forces risk ≥c min(1,(L⁴/n)^(1/7)). For L≥n^(1/11) this is ≥c n^(−1/11). For smaller L use the common-clock lower bound 2302G, since n^(1/14)≤n^(1/11). If only zero commands are legal the constant obstruction of 2303B applies. This proves the one-scale converse including adaptive settings.

## SG2304G · PROVED · Few switchable gains
Now J=n^(1/10). Use the corrected 2301E strips t=j i^(15/16)/J≤1 and the same allocations. For i=2^a choose an integer b with 2a/3−1≤b≤5a/6. Only O(1+log log n) distinct b are needed: group positive integers a from a₀ through floor(5a₀/4), choose b=floor(5a₀/6), then start at the next integer. Use b=0 at a=0. Put R=L_i=2^(ceil(log₂ J)−b) and Δ_i=c/R. Thus J i^(−5/6)≤R≤4J i^(−2/3) and R≥j. Use the entire strip with that grid and scale. Every pulse fits the finest common dyadic mesh by linear subdivision, but only its coarse knots are commanded. Intermediate ramp voltages are not digital codes. The number of physical gain settings is counted explicitly.

By 2302C and the strip argument the bias per strip is O(1/(iR))≤C J^−1 i^−1/6. Use 2303 signed replicas with a fixed code box as in C. The statistical sum per block is bounded by C J^−1 t^(15/8) i^(3−30/16−4/3+1/16), with i exponent −7/48. Choose random thresholds with ceil(8 log₂ J) bits for all scales. The entry bias is O(R^−6+J^−8). Since i≤J^(16/31), R≥J^(53/93) and i²j≤J^(48/31), the total of these terms times i²j over O(log² J) blocks is o(1/J). All dyadic series converge. This proves the upper power. The general 2301 converse applies to all these slopes. A gain is selected before each block, never changed within a pulse.

## SG2304H · OPEN · Scope
[Checks](checks/control.py) concern finite identities and exponents only. The necessity of a growing number of calibrated ranges is unresolved. The comparison is asymptotic, with no useful experimental constants yet. The cost of changing a physical gain and the effect of gain errors remain open.
