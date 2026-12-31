# Paired capture from a fixed sea on a positive energy half-line
## Record check
[Design](DESIGN.md), [source limits](bibliography/), [2019](../phase-2019-coincident-memory/LAW.md), [2018](../phase-2018-bandwidth-threshold/LAW.md), [2017](../phase-2017-calibrated-rate/LAW.md). The narrow carrier range and finite constants in D and G are post-analysis choices.

## EC2020A · PROVED · Semibounded experiment
In the reciprocal units of BT2018 choose D>c>1. On each rail use L²([−D,∞),dx) with detuning x from the carrier. Physical energy is 2ℏ(D+x)/T for aperture duration T. Multiplication on its maximal square-integrable product domain is self-adjoint by the real multiplication spectral theorem. Before injection the gauge invariant quasifree sea fills exactly [−D,−c], the spectral projector below chemical potential 2ℏ(D−c)/T. The band [−1,1] and its reflected partner have positive excitation energy at least 2ℏ(c−1)/T. Use PF2016 conversion only on these bands. Pair production at opposite detunings takes total energy 4ℏD/T from a drive. Only the initial sea is in equilibrium. No global vacuum implementer, drive construction or finite energy of the whole sea is assumed.

A gate in H¹₀[−1,1] with norm one and squared derivative cap π²/4+s is Fourier transformed on the full line. Couple its physical half-line projection to the corresponding rail and its complementary projection to independent vacuum modes. The two smearings' squared norms sum to one and inner products are preserved. This specifies a CAR dilation of a lossy gate, without renormalizing by physical mass. The complement is a vacuum port, not a negative-energy electronic input. Temporal support and bandwidth refer to the applied control, not to its half-line projection. An energy-selective detector implementing a different normalization is outside this claim.

Keep CM2019A, with the same two captured modes, independent preparations, off and pilot schedules, unknown calibrated masks, efficiency floors, packet duration and overlap bounds. Fix c,D in advance. For s≥0 the minimax expected half trace loss is of order log log n / log n when n=N min(s,1)² diverges, and bounded away from zero on bounded n. The upper strategy of BT2018B–C uses only signal and pilot increments relative to off. Their likelihoods are identical to PF2016B because the added orbital lies entirely in the physical band and exterior terms cancel. The converse follows below.

## EC2020B · PROVED · Particle-hole reduction
Take the balanced real converter with unit efficiencies and odd packet alternatives of CM2019. Write β_j for the jth gate's band mass and l_j for its mass in the filled interval, evaluated on the original Fourier gate before any reflection. In CM2019B notation
    p=l₁+β₁/2+x₁,   q=l₂+β₂/2−y₂,   z=−〈a,(I−P)b〉/2.
Here x₁=〈a,Pa〉/2, y₂=〈b,Pb〉/2, P is the packet projector, a,b are the pulled back band gates (second conjugated as in PF2016). Thus |z|≤√(β₁β₂)/2. The normal cross term vanishes. The finite-mode Wick derivation still applies by splitting the exterior gate components into occupied and empty parts.

Replace the second annihilator by its adjoint. This CAR change is a common unitary change of basis on the two-mode matrix algebra (interchange the second occupation labels in the ordered basis). The transformed state has no anomalous covariance. With covariance entries 〈d_j† d_i〉 in row i, column j its matrix Q has diagonal p,1−q and off-diagonal −z and its conjugate. The density by particle-number blocks is
    det(I−Q),   Q−det(Q)I,   det Q.
Indeed the double occupation becomes p−(pq+|z|²), equal to det Q, and subtraction gives the single sector. This change of coordinates is used to bound distinguishability and does not require physical particle-hole readout.

## EC2020C · PROVED · Uniform interior near the minimum
Let 0≤s≤1/25. For e(t)=cos(πt/2) the orthogonal gate component has norm at most √(s/7)<0.076 by BT2018A. The probability of any spectral set differs from that of e by at most this norm by the pure-state trace distance formula. The band mass β_e satisfies
    (16/π³)(5/6)² ≤ β_e ≤ 16/π³.
For the upper bound use ∫e=4/π. For the lower bound use cos(xt)≥1−t²/2 on the square and ∫t² e/∫e≤1/3 by opposite monotonicity on [0,1] (integrate the product of differences over the square). Thus 0.28<β_j<0.60 and the mass strictly above the band exceeds (1−16/π³)/2−0.076>0.16. In particular 1−l_j−β_j>0.16 regardless of D,c. For odd packets x₁,y₂≤s/(63π)<1/4000 by CM2019C.

Now p≥0.14, q>0.139. Since 1−q≥β₂/2+0.16 and p≥β₁/2,
    det Q ≥ 0.16 p > 0.02.
Also 1−p≥β₁/2+0.159 and q≥β₂/2−y₂, hence
    det(I−Q) ≥ 0.159 q−β₁ y₂/2 > 0.02.
Both matrices are positive contractions by CAR. Each least eigenvalue is at least its determinant. This proves μI≤Q≤(1−μ)I with μ=0.02 for every depth and every permitted carrier.

## EC2020D · PROVED · Near-edge improvement
For 1<c≤1.01 and D≥20, on e the difference of l+β/2 from 1/2 is bounded by (c−1)/π+π²/(4D²). The missing strip has Fourier density at most 1/π by Cauchy–Schwarz, and the lower tail is bounded by the second moment. Replacing e by any permitted gate adds at most 0.076 because the corresponding spectral multiplier is an effect. Including the odd increment puts both diagonal entries within 0.09 of one half. The off-diagonal modulus is below 0.30. Hence μ=0.11 works. The carrier restriction and the lower spectral edge are separate physical assumptions.

## EC2020E · PROVED · Purification at the covariance scale
Suppose |Δx₁|, |Δy₂|, |Δz|≤b₀ at common gates. Then ||Q−Q′||_HS²≤4b₀². Use the two isometries
    U=(√Q, √(I−Q))ᵀ,    V=(√Q′, √(I−Q′))ᵀ
where the notation means vertical block stacking. Their two-column normalized wedges purify the respective states. To check this diagonalize Q, rotate the columns (changing only a global phase), and rotate both pairs of modes into that eigenbasis. Each occupied orbital then has physical weight its eigenvalue and complementary weight one minus that eigenvalue. Tracing out the complementary modes leaves independent diagonal occupations, giving exactly B after rotation back.

The overlap of the wedges is det(U*V) by antisymmetrization. For singular values σ_j of U*V,
    1−|det(U*V)| ≤ Σ(1−σ_j) ≤ 2−Re Tr(U*V) = ||U−V||_HS²/2.
Apply the Sylvester square-root estimate of CM2019D to both blocks to bound the last term by b₀²/μ. Align purification phases independently at each classical choice (use phase one at zero). Applying the history overlap argument of CM2019D therefore gives final TV ≤ min(1,√(2N/μ)b₀). This step uses the one-body spectral floor, not a presumed equal floor for the many-body density.

## EC2020F · PROVED · Adaptive minimax converse
Use CM2019E's normalized odd mixtures of mode 2 and a moment-cancelling combination of modes 4 through 2k+4 at even indices with coefficient ε=1/(2k+4). These have band derivative norm below 4 and overlap norm 1/2. For s≤1/25, b₀=8εs/k! suffices by the odd projection bound there, so TV≤C√n ε/k!. At s=0 all odd packets have equal output states.

For larger s do not assume a spectral floor. Without projecting away the lowest gate the same cancellation gives b₀=8ε/k!. In B each determinant changes by at most 4b₀ by expanding the products of bounded entries. Thus half trace distance is at most 10b₀ by summing the two scalar differences and bounding the central block by ||ΔQ||₁+2|Δdet Q|≤(2√2+8)b₀. Replacing one capture at a time costs at most this per use: in two adjacent hybrid protocols the preceding classical history and memory are identical in law, the changed fresh state is a conditional tensor factor, and subsequent common channels contract trace distance by effect pullback. Hence TV≤10Nb₀. Here N≤625n.

In both regimes k=ceil(2 log n/log log n) gives vanishing TV by the factorial bound. On bounded n a fixed sufficiently large k gives TV below one half. The ray separation 2ε√(1−ε²) and the common-outcome triangle inequality yield A. This proves the order even when c,D are known and the equilibrium sea is fixed rather than adversarially chosen.

## EC2020G · NO-GO · Finite-shot guarantees
For s≤1/25 and N≤100000 use CM2019F's sin(πx), sin(2πx) mixtures with coefficients √21/5 and ±2/5. Their ray distance is 4√21/25 and squared duration is 37π²/25. That calculation of the two odd Fourier norms is independent of the sea, giving
    b₀ ≤ 2(2/5)√(21/25) (s/7) (0.72·0.33)/(3π).
By E the two transcript variations are below 0.34 and 0.15 for C and D respectively. Thus maximum expected loss exceeds 0.24 for any D>c>1 and exceeds 0.31 under D's near-edge conditions. These are conservative lower bounds on worst-case error. Their difference does not establish a performance difference between backgrounds. No conclusion follows for arbitrary higher-rank capture, nonclassical gate choice or an unpumped equilibrium output.

## EC2020H · NUMERICAL · Controls
[Exact arithmetic](checks/control.py) checks C, D and G using the π brackets proved in [2018](../phase-2018-bandwidth-threshold/checks/control.py). [Output](experiments/control.txt). It does not independently verify the infinite-dimensional argument.
