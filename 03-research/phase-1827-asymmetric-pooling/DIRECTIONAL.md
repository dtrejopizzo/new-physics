# Directional comparison at 100000 inputs

## Record check
[Design](DESIGN.md), [screen](bibliography/), [ET–EU](PORT-DUAL.md), [EF](DISK-RISK.md), [EI](FINITE-FRONTIER.md). Reopen route 151 by retaining the orientation discarded by scalar trace. Priority OPEN. The first squared prior radius .5 with 1024 cells gave only 6.535953 (rounded down). After inspecting bounds and scanning radii and slopes we kept .28 and chose .35 with 2048 cells. These are proof parameters independent of experimental data. [Integer replay](checks/directional.py) and [output](experiments/directional.txt).

## AP1827EV · PROVED · A finite directional separation

At nominal p=.4 use 5000 independent 20-input blocks. In each Fourier A block require adjacent references and ET center-optimal opposite arms for each flag, allowing either adjacent direction after the first bit, arbitrary adaptive splitter phase, classical history and arbitrary estimators. Also allow the explicit EU arms. Worst full-disk squared Euclidean error times 5000 exceeds 6.566. EF's feasible B has scaled risk below 6.555. EI even gives below 6.387 with its loss interval, where A's worst risk includes nominal loss provided the nominal design obeys this restriction. This leaves arbitrary arms and general planes open.

### Weighted information
Write x=||θ||² and M=I+b(xI−θθᵀ), b=7/25. Its radial and transverse multipliers are 1 and w=1+bx. In EU notation the exclusive probabilities are u±√s e·θ with u=c+lx and e any unit vector. The other words contribute

    H=4l²x[1/(t−lx)+1/(z−lx)]

to tr(M F M) for conditional Fisher matrix F. Put V=4l²x and a=(e·θ)²/x. Adding the squared M-weighted gradients divided by their probabilities gives the exclusive contribution

    2{u[V+s(a+w²(1−a))]−4lsx a}/(u²−sx a).

Use continuity at zero. This ratio of affine functions attains its maximum at an endpoint. The replay bounds H plus that maximum cellwise, checking positive denominators including u²−sx. It repeats ET's certificate and pads d, squared amplitude and local sum by 10⁻⁴ as justified there. Reflection and translation preserve these scalars. The parameter-independent flags have weights 4,9,12 divided by 25 for the three EU rows. Their conditional average applies at every history. Conditional scores have mean zero, hence cross-block terms vanish even with randomized feedback (include independent random seeds).

### Integration bound
Use disk density proportional to (1−x/R)^4 inside x<R=7/20 and zero outside. Its x survival is (1−x/R)^5. For record likelihood L and prior π let Z=M∇log(Lπ)+div M with row divergence. Integrating each row against estimation error gives E[(estimate−θ)·Z]=E tr M by the zero boundary term. Projection into the disk permits bounded estimators without increasing error. All differentiations are on fixed histories with positive word probabilities on this support. The conditional likelihood score is centered, and div M=−bθ. Thus the prior contribution to E||Z||² is

    E x(b+8/(R−x))² = 80/(3R)+4b+b²R/6

by polynomial integration. For m blocks Cauchy gives scaled risk at least

    (2+bR/6)² / (U + [80/(3R)+4b+b²R/6]/m),

where U bounds the prior average weighted information per block. Summing the endpoint bounds with exact cell masses gives U<.603649. The replay evaluates the ratio before rounding. The gain in proof strength comes from charging radial alignment for lost transverse sensitivity. This is a comparison within a specified statistical experiment and supplies no universal physical ceiling.

## AP1827EW · PROVED · All separate arms and arbitrary readout

At 5000 blocks the A lower bound becomes **6.474** (strict, scaled as above) when permitting any unit retained v arm and any unit retained g arm, selected after any two adaptive reference counts as in [EC](ALL-SEPARATIONS.md), and **any POVM** on their Fock space. This separates the entire class from EI below 6.387 over the loss interval. The nominal lower bound uses known loss. It does not beat EF's unshrunk guarantee. A generic two-plane need not be spanned by separate arms. Classical feedback between blocks remains free.

### Record check
Reopen EV via a uniform relaxation using [DW and DV](TWO-OUTPUTS.md), [ET](PORT-DUAL.md) and the [screen](bibliography/). After exploratory scalar tests we selected squared radius 1/4. The first implementation missed the fixed-point scale in two caps and returned an impossible lower bound above 77. Restoring the scale and adding sanity assertions gives the [certificate](experiments/all_arms.txt) from [replay](checks/all_arms.py). Priority OPEN.

### Readout reduction away from the center
Grant the DV seed. In the separate arm basis the two marginal occupations are p and the coherence is a rotated or reflected copy of √s θ by DW. Gauge invariance allows refining the measurement by particle number. Removing the double sector leaves the one-particle block with equal diagonal u and unchanged coherence. Each nonzero qubit effect is its trace times a normalized Bloch matrix. Half-traces form a probability distribution with mean Bloch vector zero. Denote its equatorial radial and transverse components by h,k in coordinates aligned with the coherence. The exclusive weighted information is twice the average of

    [(2lr+√s h)² + w²s k²] / (u+√s r h).

Replace k² by 1−h² for an upper bound. The resulting quadratic over positive affine function has second derivative of constant sign (multiply by the denominator cubed and differentiate the product to get zero). For concavity use Jensen at zero, for convexity the chord between ±1. Either bound gives one of EV's two endpoints, both achievable pointwise. This proof also applies to continuous POVMs using the trace measure. At zero use any radial axis. The pointwise optimizing axis is never supplied to the estimator.

### All-arm enclosure
Write d=Σ|f_i g_i|² over all sites. Then d≤5/8 by the retained v projection diagonal. In each flag row use parameters (F,M,H,W,A) below, all decimals exact.

    11    4/25    .68505  .88932  2    4/25
    00    16/225  .68505  .88932  2    16/225
    mixed 4/9     .16196  .20954  .52  4/25

For normalized weights z as in ET (common equal-bit weight absorbed in F), s=F|Σ z_i conjugate(f_i)g_i|². We have

    s ≤ F min(M(1+2d/3), H, Wd),     s−Ad ≤ l ≤ min(s/2,A(1−d)).

Indeed W is the squared weight norm and A the largest F|z_i|². Subtracting the weighted local squares gives the lower l bound and Cauchy gives l≤s/2. Twice the absolute cross product is at most the sum of the two off-site squared products by AM–GM. H bounds the squared projected singular norm by the two-site Gram trace and determinant in ET's replay. M follows for neighbors from ET. Elsewhere squared singular norms are below .688 and .20439 respectively. For squared amplitude y=s/F, d≥y/W implies y/(1+2d/3)≤y/(1+2y/(3W)), giving the displayed M bounds.

Partition d into 160 intervals of width 1/256. Compute the s cap at the right endpoint and split that range into 16 equal parts with outward rounding. Enclose l on each rectangle using the preceding inequalities. At fixed l both endpoint information functions increase weakly in √s by even convexity (sums of quadratics over positive affine probabilities). At fixed √s they are convex in l by the same quadratic-over-linear argument. Thus use the upper s and both extreme l values, even when physically unattainable. Replay checks positivity throughout these extensions using t>lx, u>0 and u²>sx. For 64 equal x cells use lower denominators and upper numerators with directed integer rounding. The three bounds are uniform in reference distance, so branch choices do not change flag averaging. The EV prior now has E x=1/24. The weighted information upper bound is .603446 rounded upward. Substitution before rounding proves the claim.

## AP1827EX · PROVED · A strict local obstruction to separate-arm reduction

### Record check
[DY and DZ](PLANE-READOUT.md) already eliminate general POVMs and show failure for fixed remote flags at the center. [EW](DIRECTIONAL.md) and [ET](PORT-DUAL.md) allow unrestricted locations. Here both competing designs optimize locations and arms afresh at each point. [Screen](bibliography/), [replay](checks/tilt.py), [output](experiments/tilt.txt). The tilt and conservative constants were selected after inspecting the adjacent equal-bit certificate. Priority OPEN.

Let A_mix and A_sep be the pointwise suprema of physical tr(M F M) in EC and EW respectively for the same original Fourier network at nominal loss, with EV weight M. For some δ>0 and all 0<r<δ,

    A_mix(θ) ≥ A_sep(θ) + 10⁻⁷ r².

This is an oracle comparison. It neither implements unknown-state adaptation nor reverses EW's comparison with B. The proof also works with M=I. No quantitative lower bound on δ is claimed.

### A transverse direction exists
DV and EW reduce the separated maximum to deterministic site trees, arm pairs and radial or transverse balanced splitters. By compactness and continuity any sequence of maximizers approaching zero has subsequential limits maximizing center trace. All branch probabilities are positive. By ET the sites must be adjacent on each branch and the 11 arms must approach the unique adjacent optimum modulo symmetries. The denominators stay uniformly positive near zero by the center bounds. Use only this 11 branch of probability 4/25.

Write B for ET's projected equal-weight operator from g to v, and f,g for the two arms phased so a=f*Bg≥0. At the limiting optimum one of

    ||Bg−af||,  ||B*f−ag||

exceeds .004. Indeed the Hermitian dilation with off-diagonal B has expectation a on (f,g)/√2. Its two largest eigenvalues σ₁,σ₂ bracket a strictly by the replay. The polynomial (X−σ₁)(X−σ₂) is nonnegative on its spectrum. Consequently the mean squared residual is at least (σ₁−a)(a−σ₂)>.004². The replay uses the ET error pads for squared amplitude, local term and d and the exact two-site Fourier Gram eigenvalues.

### Variation of the measurement
For the second residual rotate f to f cos ε + h sin ε, with h its normalized residual direction in the g family, orthogonal to g. For the first rotate g analogously. Choose the complex phase of h so the derivative of the total occupation gradient is −G times the radial unit vector, with G=2p times the selected residual norm, hence G>.0032 near the optimum. This uses the circular off-diagonal coherence on the equal occupied flags. Retain the original balanced splitter. The cross-arm coherence scales by cos ε since the within-family marginal operator is pI. Each local minor scales by cos ε because the added component is in the unchanged arm's family. In the DW determinant only the changed diagonal has a first variation, multiplied by the unchanged diagonal p. Thus, writing θ₁ for the radial coordinate in the fixed local axes, the probability derivatives at ε=0 in double, empty and exclusive order are exactly

    −G θ₁ (p, −q, 1/10, 1/10).

The axes and receiver are held fixed when differentiating probabilities in the state.

For completeness divide the Fisher variation by −G r. Its limit as r decreases to zero at fixed arms is

    −4l(p/t−q/z) + (8l/c−j s/c²)/10,

where j=6 for the radial splitter and 2 for the transverse one. Indeed a word with probability P and derivative −G b θ₁ contributes b(2∂₁P/P−r||M∇P||²/P²)/r after division. Insert the EW probabilities. In the radial exclusive sum the opposite linear terms cancel, leaving an extra −4s/c² from expanding the reciprocal denominators. Both limits are below −.65 by the padded replay. All remainders are uniform near the limiting arms by smoothness and positive denominators.

At r=0 the quadratic coefficient in ε is bounded below by −2s pq/c²>−1. In fact the opposite slopes give 2s cos² ε/(pq+p²d cos² ε), while the common slopes contribute nonnegative squares with zero constant and linear terms. Smoothness therefore gives, for ε=k r with k=1/1250, a gain on this branch at least

    (.65 · .0032 k − k² + o(1)) r².

Multiplication by 4/25 proves the strict margin by the replay. The compact subsequence argument makes the conclusion uniform in the direction and the choice of maximizing tree. Only one branch needs modification. A bound for general planes must allow a genuine off-center advantage over the exact separated envelope.

## AP1827EY · PROVED · Local two-sided order and the remote-plane alternative

### Record check
Reopen EX with [DY](PLANE-READOUT.md), [ET](PORT-DUAL.md) and the [screen](bibliography/). The first independent residual bound gave cost above one on mixed flags. A trial interpolation using the singular ratio was replaced by the explicit angle inequality below. [Integer replay](checks/transverse.py), [output](experiments/transverse.txt). Priority OPEN.

Take a sufficiently small fixed closed neighborhood of the ET maximizing trees within the EC plane choices, allowing arbitrary decoders. For EV weight (also identity), its optimized pointwise trace exceeds A_sep by between 10⁻⁷r² and 4r² for sufficiently small positive r. At zero every genuinely mixed plane in that neighborhood loses strictly on its branch relative to its separated projection described below. Thus any global center improvement, or failure of this local upper bound arbitrarily close to zero, requires a competing center maximizer or better design away from ET. No numerical neighborhood size is asserted.

### Normal coordinates
Work branchwise on adjacent sites, absorbing the common flag factor into F as in EW. Diagonalize the projection onto the v family compressed to the chosen plane. Near a separate plane its eigenvalues are near one and zero. Thus an orthonormal basis has columns

    f cos α + h sin α,   g cos β + k sin β,

where f,k are orthonormal retained v arms and g,h orthonormal retained g arms. Set τ²=α²+β². Zero-angle complements may be arbitrary. The comparison plane uses f,g. Let a=|f*Bg|², d=Σ|f_i g_i|², c=pq+p²d, t=p²(1−d), z=t+1/5 and

    A=p²/t+q²/z+.02/c,    R=||Bg||²+||B*f||²−2a.

Use B normalized as in ET. Write m,n for its two leading squared singular values and T=m+n.

### Center penalty
The mixed minor cost is at least d−(3/4)τ²+O(τ⁴). Indeed the local minors are f_i g_i cos α cos β−k_i h_i sin α sin β. The absolute cross inner product is bounded by

    Σ |f_i g_i| (|k_i|²+|h_i|²)/2
    ≤ Σ |f_i g_i| [3/4−(|f_i|²+|g_i|²)/2] ≤ 3/4−d

by the two retention diagonals and Cauchy. This cancellation is important for mixed flags.

For DY, the squared trace slope is at most 4F R τ² by Cauchy on the two diagonal changes. The half-difference of diagonal slopes has squared norm at most F R τ². In any unit parameter direction the off-diagonal response has modulus at most

    √F (√a cos α cos β + √(T−a) sin α sin β),

since the complementary matrix entry is bounded by the remaining squared Hilbert–Schmidt mass. Adding its square to the half-difference square bounds the squared Bloch response operator norm. The minor cost changes by O(τ²). Substitution in DY bounds the mixed center optimum divided by the separated value 2Fa/c by

    1 + (C−1)τ² + O(τ⁴),
    C=√((T−a)/a) + .12/c + (1+2Ac)R/a.

All estimates are uniform near ET. To certify C let x,y be the sines of the arm angles to the first singular lines. Both squares are ≤δ=(m−a)/(m−n) by the one-sided norm bounds. Consequently

    √m−√a ≤ [√m/(2−δ)+√n/2] (x²+y²).

Indeed the leading overlap product is at least 1−δ and its deficit from one is at most (x²+y²)/(2−δ) by rationalization. The other amplitude costs at most √n xy. Now use R≤2(m−a)−(m−n)(x²+y²). The replay with ET pads gives C<.996, R<.0035 and 2a/c>1 at all limiting arms.

### Uniform off-center comparison
Fix the azimuth of the count basis on the Bloch sphere of these columns and optimize its polar coordinate (vertical component). At zero radius and zero tilt its trace is (2Fa/c) times one minus the squared vertical component. Thus the optimum is uniquely equatorial at fixed azimuth with strictly negative second derivative. Smooth positive word probabilities, compactness and the implicit function theorem give a smooth maximizing polar coordinate locally, uniformly over azimuth. At zero tilt it stays equatorial for small r since the single-sector Bloch vector and derivatives are equatorial, so the objective is even in the vertical component. DY allows this optimization for every POVM.

Compare this polar-optimized trace to its value at zero tilt at the same azimuth and state. Along any unit tilt direction the first derivative at zero tilt is therefore the equatorial partial derivative. As in EX only the common gradient changes, with derivative vector G of norm ≤2√(FR). For radial unit vector e and splitter direction u, the coefficient of r in that derivative is

    [−4l(p/t−q/z)+.1(8l/c−2s/c²)] G·e
        − .4 s/c² (G·u)(u·e),

where s=Fa and l uses the physical factor F. This follows by summing the two exclusive reciprocal derivatives as in EX, keeping the projection onto u. The weight differs from identity only at second order. Replay bounds its magnitude by 2||G|| using absolute values. The second tilt coefficient at r=0 is bounded by the center penalty since polar optimization at fixed azimuth can only lower the unrestricted maximum and both agree at zero tilt.

By continuity, shrinking the neighborhood and radius if needed, the gain is at most

    4√(.0035 F) r τ − .004 F τ² ≤ 3.5 r².

Strict slack at the limiting arms absorbs the Taylor remainders. The projected separate tree with these same azimuths is admissible, hence averaging preserves the bound. EX supplies the lower comparison since its maximizing separated trees approach ET and its tilts vanish. Finally any sequence violating the upper bound outside the neighborhood as r tends to zero has a convergent subsequence by finite site choices and compact planes, with center value at least ET by continuity. This identifies the remaining global obstruction.

## AP1827EZ · PROVED · Global localization to a single graph chart per branch

### Record check
Reopen EY using the [EL distance replay](experiments/score_envelope.txt), [EC](ALL-SEPARATIONS.md) and [EP](CURVATURE.md). [Screen](bibliography/), [integer check](checks/remote.py), [output](experiments/remote.txt). A first relaxation ignoring kernel cost left all overlaps possible. Splitting second-pair mass into bins improved it. The direct residual bound below replaced that split. Resolution was increased after mixed flags straddled one half. Priority OPEN.

In original Fourier A at the nominal center, optimize over the entire EC class. Work with the equivalent optimum over site trees by DV. Every maximizing site tree uses adjacent sites on both branches. For each leaf let v be the squared overlap of its unit plane wedge with the leading singular-pair wedge for those weights. Then

| Flags | v at least | local minor mass d |
|---|---:|---|
| equal | 301/400 | [156,275] times 5/3072 |
| mixed | 201/400 | [62,275] times 5/3072 |

These closed restrictions also hold for pointwise maximizing site trees sufficiently close to zero, by the strict exclusion margins below and continuity. They concern optimizers, not arbitrary trees meeting an aggregate threshold. The physical center trace is below .5883 and at least the ET value .578815254761119689.

### Distance and normalization
At the center either first-bit branch orders distances by the same combined score by EC, since equal flags only rescale the conditional objective and mixed orders are reflections. EL's replay gives at most .545077 in physical units for any fixed nonadjacent distance, strictly below ET. Each positive-probability leaf must optimize separately. In EC notation its normalized objective is m times the relative trace, with physical aggregation factors 32/75 and 16/9. ET supplies strict lower thresholds .685049 and .161171 for those two leaf optima.

### A continuous charge for the second pair
Use EL's d₀,ρ,F and EP's second-pair mass v₂. Projection onto the leading local-minor image gives

    ρ v₂ ≥ max(0, √(d₀v) − √d − √((F−d₀−ρ)(1−v)))².

Indeed decompose the input wedge into the two pair coordinates and the orthogonal remainder as in EL, bounding the latter norm by √(1−v). Both adjacent ρ are strictly positive. Denote the resulting lower bound by L. It charges the amount of second-pair mass necessary to reduce d at fixed overlap.

On each closed d cell compute EC's positive-pair cap U and EL's leading cap V. Subdivide v at multiples of 1/400 and intersect with v≤V. Use the lower v endpoint for L and remaining mass R=1−v, the upper for the increasing uncharged mean-square bound J=1−h+h²/2 with h=(1−k)(1−v). Reject L>R. Otherwise for positive-pair mass u and kernel mass z use

    2C ≤ (1+k)u + z + (1−k)(R−L−u−z),
    S ≤ J − (1−k²)L/2 − k²z/2.

The first removes the zero-sum second pair explicitly, the second is EP. In EC's upper objective m[B S+(A−B)C²], A≥B. Increasing u at the expense of residual mass or z never hurts the bound, so set u=min(U,R−L), then take both endpoints for z by convexity. This argument uses the true coefficients before interval enclosure. The replay uses 384 d cells and evaluates upper endpoints with outward rounding. The resulting leaf caps .688677 and .165611 give the claimed combined cap. All cells outside the displayed restrictions fall strictly below their respective achievable thresholds. Compactness and DY regularity make these exclusions persist near zero.

### Consequence for the remaining optimization
Write E for the leading pair plane. Nonzero v makes projection onto E invertible, so every competitor still needed for a global maximum is the graph of a unique map Z from E into its orthogonal complement. Orthonormalizing the graph columns gives

    1/v = det(I+Z*Z) = 1+||Z||²_HS+det(Z*Z).

Hence ||Z||²_HS ≤ 99/301 for equal flags and ≤199/201 for mixed flags. Both are strictly below one. EY controls only a neighborhood of ET inside these charts. The unresolved part is to bound the objective on the rest of these two closed balls or construct a higher-scoring graph.

Previous SHA-256 of transverse.py before the EY scaling correction was d8964b4624f69165def39f730aec70f07bfe68fba8737205cf9011685121ba80.

Previous SHA-256 of charge_gap.py before the EY scaling correction was 181ef595b53759d4ffd46399f9cf1bc9617241455b08298ff2c5f1b33afa9888.

Previous SHA-256 of anchor_equal.py before the EY scaling correction was fb353e33f700dc75f425f4f7a61dcf8869d9769698fdd96e3b54f5f4e681d98e.

Previous SHA-256 of joint_charge.py before the EY scaling correction was 7d007ae090f4f16251906bda91fb70065c897f68fb47c400232d176434854078.

### 2026-12-30 · EY replay correction
The original auxiliary slope check multiplied the unscaled local difference by 4/25 before applying the physical factor again. This understated the upper estimate. The four listed scripts now apply each weight once. EX used its single physical weight correctly. The corrected EY absolute bounds are below 1.754 and .916 respectively, both below the required 2. The independent [curvature replay](checks/near_curvature.py) prints both bounds. The determinant, center and coverage calculations do not use this auxiliary slope variable. The earlier numerical check is withdrawn. The mathematical conclusion stands.
