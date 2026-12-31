# What survives passive pooling? · 2026-12-30

## Record check

[Design](DESIGN.md), [FY](EXTERIOR-WEDGE.md), [DN](SPECTRAL-LIFTS.md), [DO](FLAG-COUNTER.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). Earlier flag comparisons concerned selected readouts. Here equality means equality on the entire collected CAR algebra. Lyu and Bu already give convolution duality. We derive the normal ordered version below to track arbitrary collection maps. Priority OPEN. The radius rate was added after seeing the cancellation.

## AP1827GA · PROVED · Exact equivalence classes

Use N independent copies on orthogonal four-rail spaces as in 1819, with
A=a∧b, B=c∧e and density [(1,x−iy),(x+iy,1)]/2 in that ordered determinant basis, θ=(x,y) in the closed unit disk. Let L_i map the ith input into the collected one-particle space by restriction of one passive unitary followed by projection, incorporating vacuum loss. Allow a fixed independent even environment in the remaining input ports, internally correlated. No feedback, source-bath correlation or θ-dependent hardware. Set

    A_i = (∧²L_i)A, B_i = (∧²L_i)B
    Tθ = Σ [(x−iy) A_i B_i* + (x+iy) B_i A_i*]/2
    V = Σ (A_i ∧ B_i)(A_i ∧ B_i)*.

Two points give identical states exactly when

    T(θ−θ') = 0 and (V = 0 or |θ| = |θ'|).

Here V vanishes exactly when every L_i has rank below four, by positivity. Real rank two of T gives singletons. Rank one gives chords for zero V and reflection pairs (possibly singletons) otherwise. Rank zero gives the entire disk for zero V and circles otherwise.

### Proof

On finite output test spaces form the series M with coefficient at increasing tuples I,J equal to the expectation of creators in J order followed by annihilators in reverse I order. Include the empty coefficient 1. Use wedges separately in the two legs, with determinant basis normalized and no factorials. Even total degrees commute since pr+qs is even for p+q and r+s even. Expanding the output operators gives multiplication of the pushed series of independent even inputs. Indeed the shuffle signs are exactly the two wedge signs. Regrouping the reversed annihilators of the first input across the second input adds sign (−1) raised to p(r+s), equal to one on surviving terms. Minors of the collection map act on the annihilation leg and conjugate minors on the creation leg. This also handles anomalous bath terms. Logarithm and exponential are inverse finite polynomials on the augmented series since positive degrees are nilpotent.

Before collection a source has M₀ with one-body coefficient I₄/2, pair coefficient (AA*+BB*)/2 and no higher terms. Its change R is Tθ with one identity map. Every diagonal nonconstant term of M₀ overlaps R in at least one leg. Hence Mθ=M₀(1+R). With Ω=A∧B the two cross products give R²=|θ|²ΩΩ*/2 and R³=0. Taking logs, pushing forward and summing cancels the fixed environment and yields exactly

    log Mout(θ) − log Mout(0) = Tθ − |θ|²V/4.

The two terms occupy distinct bidegrees (2,2) and (4,4). Normal ordering spans every finite CAR algebra. Directed finite tests determine a state by norm density, also on a common von Neumann closure for normal extensions by ultraweak density. Conversely a nonzero tensor here is detected already in the finite span of all source images. This permits continuum one-particle spaces including the [1814 rails](../phase-1814-loss-flags/FINAL-MEMO.md). No interacting propagation theorem follows.

For unequal pair tensors the raw pair moment difference is exactly their difference. If equal, the raw fourth difference is the displayed volume term. A nonzero Hermitian k-body difference has a nonzero diagonal on some decomposable vector. Indeed evaluate on the wedge of k arbitrary complex columns. In the polynomial in entries and conjugates each product of minors with different row sets has a distinct diagonal monomial, and entries and conjugates are formally independent by invertible change from real and imaginary parts. Orthogonalization rescales a nonzero value. Thus passive rotations and k-fold coincidences separate every distinct state here, allowing different settings across trials.

## AP1827GB · PROVED · Equal local blocks, three experiments

Collect four modes from two copies with row map √(η/2)[I,U], η=4/5, vacuum elsewhere. Before loss each local retained and missed block is I/2. Use identity, flip a alone, or swap a with c and b with e. These preserve, negate or conjugate the second logical coherence. Thus T equals η²/2 times the single identity response evaluated at (u,v) respectively (x,y), (0,0), (x,0). V=η⁴ΩΩ*/8 in all cases. In particular FY local data cannot determine even injectivity.

For output pairs (a+c)/√2 with either (b+e)/√2 or (b+i e)/√2 the probabilities are η²/4+η²s/8 for s=u or v. Indeed the null pair moment is (η/2)² times AA*+BB*+I on exterior degree two (two local diagonal terms together and the cross product of the half identities). Projecting T adds the indicated slope. Fourfold probability is

    c₀(1+q),  c₀=η⁴/32,  q= x²+y², −x²−y², x²−y² respectively.

Only opposite words survive the fourfold projection, both with positive wedge sign after absorbing U into the second density. Their diagonal weights sum to 1/2 and cross weights to q/2 before the factor (η/2)⁴. At the center the full differential ranks are 2,0,1 by GA. None of this improves the balanced Fisher ceiling.

## AP1827GC · PROVED · Repeated fixed designs

For squared Euclidean disk loss, noninjective designs have minimax risk exactly one at every repetition count even under collective decoding. Opposite unit points in ker T give identical records and their mean squared loss is one plus squared estimate norm. Return zero for equality.

For injective T select two independent coincidence rows by GA. For m fixed rows spanning both responses write probabilities b+Hθ with smallest singular value σ>0. A finite predetermined spanning list of pair projectors on a known finite output space also suffices by the polynomial argument and finite dimension. Use n independent pools per row per setting for target and calibrated inputs 0,(1,0),(0,1), hence 4mnN source copies. Unknown stationary bath and maps are allowed with trusted pilots. Estimate b and H by sample frequencies and pilot differences. Minimize fitted residual on the disk. With D the target frequency error minus the zero pilot error and E the matrix of slope errors, optimality and the triangle inequality give

    σ |θhat−θ| ≤ 2 (|D| + ||E||_F).

Each difference has variance at most 1/(2n), including when intercept errors are shared across columns. Expected loss is at most min(4,12m/(nσ²)). This needs stable settings and gives no uniform constant near cancellation.

### Flip receiver, known channel, squared radius-estimation error

For estimating r=|θ| under loss (rhat−r)² the minimax rate is n^(−1/2) for n independent pools. Clip 1 minus the fourfold frequency divided by c₀ to [0,1] and take its square root. The squared root difference is bounded by the absolute argument difference, giving risk ≤1/(2c₀√n).

Conversely only the top moment changes by −c₀r². The null density is diagonal by independent output coordinate phase symmetry of the diagonal inputs and signed splitter. Off-diagonal matrix units have no top contribution (expand the vacuum projector between creators and annihilators). Inclusion-exclusion for exact occupations gives density change −c₀r² times total parity. Every null word has mass ≥1/10000. Commute uniform loss before the splitter, require the first source to supply the requested subset of A and the second the requested subset of B. Each exact lossy word has probability at least 1/25 (empty, single and specified double probabilities are 1, 2 and 8 divided by 25). Retain these disjoint words with probability ≥1/16. These commuting states permit only postprocessing of the occupation strings even for collective measurements. Single-pool chi-square divergence against zero is at most 160000 c₀² r⁴ < 27 r⁴ for r>0. At r=n^(−1/4)/4 product likelihood second moments multiply, so total variation by Cauchy-Schwarz is ≤√(exp(1/8)−1)/2 < 1/4. Nearest-point testing at zero and r forces maximum risk ≥r²(1−TV)/8 ≥3/(512√n).

[Exact check](checks/pooled_fibres.py) · [Output](experiments/pooled_fibres.txt). Direct annihilation on eight input modes checks every balanced moment at four nonzero points and the origin for each receiver. An initial integer zero divided by two introduced a float in the expected coincidence, corrected to rational division. The polynomial proof controls the disk. OPEN whether cross-copy cancellations bound simultaneous Fisher magnitude for asymmetric pooling.
