# From local sensitivity to attainable record risk

## Record check

[FBR27](FIELD.md) optimizes a first-score bound. [FBR12](EDGES.md) computes a posterior recursion for a discrete prior. This memo compares local derivative information of every order with a single implementable estimator. Searches covered likelihood span, posterior predictive, likelihood derivatives and Bhattacharyya bounds in the available record and [cached metadata](bibliography/README.md). The policy tree, correlated prior and pulse counts were chosen after exploration. [Check](checks/record.py), [receipt](experiments/record.txt). Priority OPEN.

## FBR30 · PROVED · Exact risk and its local relaxation

Fix a deterministic finite N-trial protocol, including any dependence of the next pulse on the past. The input θ varies in an open connected subset of the affine calibration and signal domain. Let L(θ) be the column of strictly positive transcript probabilities, D=diag L. Assume L is polynomial of degree at most N as it is for products of FBR1 affine probabilities. All claims below concern this classical record. A fixed seed can be included by conditioning. The prior π can be continuous and correlated. Require square integrability of the target z.

For a matrix of reported vectors M (one row per transcript), write f=MᵀL. The feasible mean space consists exactly of such f. Let K be a full column basis of the constant nullspace {k: kᵀL vanishes identically}. For each feasible f choose one coefficient matrix M₀. Every other choice is M₀+KC for a **constant** matrix C. Empty matrices contribute zero. We allow estimates in the plane, since the unconstrained Bayes estimator of a disk target already belongs to the disk.

At θ define the score vectors s_α=D⁻¹∂^α L for 1≤|α|≤N. These are normalized likelihood derivatives, not derivatives of log likelihood at higher orders. Let S collect their columns and let J have rows ∂^α fᵀ. The conditional variance trace of M is at least

    V_loc(f,θ) = tr[Jᵀ(SᵀDS)⁺J].

Indeed the scores have zero mean, and SᵀD(M−1 fᵀ)=J. Weighted orthogonal projection proves the formula, including singular Gram matrices. The D-orthogonal complement of the scores and constants equals ran K: vanishing of all derivatives and the value of kᵀL at θ implies polynomial identity by finite Taylor expansion. Consequently the residual of M after projection is exactly its D-projection onto ran K. Define

    Q=KᵀDK,     C_θ=−Q⁻¹KᵀDM₀,     C_*=(E Q)⁻¹ E[Q C_θ].

Pointwise Q is positive definite when K is nonempty. Completing the square gives the exact optimal Bayes risk for this policy:

    min_f E[ ||f−z||² + V_loc(f,θ) + ||Q^(1/2)(C_*−C_θ)||_F² ].        (1)

Expectations exist even near zero probabilities because the pointwise projection energy is bounded by tr(M₀ᵀDM₀). Changing M₀ translates both C's equally. The last term is the price of using a single coefficient matrix across all inputs. It vanishes for a given f exactly when the pointwise minimum-norm choices agree almost surely. This is an identity on the entire feasible mean space. Replacing that space with unrestricted smooth functions would be a further relaxation.

Writing M_B for the posterior mean by transcript, one gets a useful strictness test. If KᵀD M_B is nonzero on a set of positive prior measure, the minimum without the last term is strictly smaller than operational risk. Evaluate the relaxation at f=M_BᵀL. Conversely, if this product vanishes almost surely then the relaxed minimum equals the exact minimum: the dropped energy is a nonnegative quadratic in f, zero with zero derivative at this Bayes mean, and the remaining objective is convex quadratic. This gives a necessary and sufficient condition for equality.

For the fixed-frequency lottery game with a specified prior, take the infimum of (1) over frequencies and deterministic pulse trees. Random seeds are independent and cannot lower the best Bayes risk. For worst-case comparison one must still optimize a common prior or supply a worst-case estimator. Formula (1) is not an efficient algorithm for 100000 arbitrary adaptive trials.

## FBR31 · PROVED · Fixed counts at detuning 8.5

Use the four FBR4 pulses at 8.5. Their exact row matrix is invertible by [FBR28](FIELD.md). For preassigned counts n_j summing to N, the four Bernoulli parameters therefore vary on an open set. Given counts of successes in the four blocks, order is conditionally uniform independently of the input. The count likelihoods are products of Bernstein polynomials of degrees n_j. Dividing a putative dependence by the product of failure probabilities raised to n_j gives a polynomial in the four odds vanishing on an open set. All coefficients vanish. Thus K is empty after count compression, and the full local derivative formula gives exact optimal Bayes risk. The same conclusion holds on raw ordered records by sufficiency or the equality test. No statement that first derivatives alone suffice follows.

## FBR32 · PROVED · A strictly positive loss for a feedback tree in the same electron model

Let p,q denote click probabilities on pulses 0,1 at 8.5. Use p twice. After 01 choose q, after 10 choose p, and after either other prefix choose p. Use q for the remaining N−3 trials for any N≥3. The following prior has full dimension. With c the actual two intercept coefficients and B the actual two signal rows, write

    (p,q)ᵀ=d1+ηc+ηBz.

Take p and q independent uniform about .0005+.95c_i with half-widths .002 and .001. Independently take x,y on [−1,1]² with density (1+.9xy)/4 and put d=.0005+.0004x, η=.95+.039y. Thus E xy=.1 and calibration is positively correlated. Recover z by the displayed equation. The check certifies ||B⁻¹||∞<222 and ||z||<.966 everywhere, including coefficient enclosures. Positivity and d+η<1 are immediate. This is a law on admissible inputs, without any change to the detector.

For each particular suffix of q outcomes of length N−3 let R(q) be its probability. A null vector k on the four transcripts with the two mixed prefixes has entries +1 on both 01 children and −1 on both 10 children, zero elsewhere. Their sums on each side are p(1−p)R(q). Distinct suffix vectors have disjoint support.

Let b be the first row of B and a=E(1/η)≥1. All likelihoods factor into a p part and a q part. The posterior mean of b·z is a times the posterior mean of p plus the same constant for every record, since calibration is independent of (p,q). After either mixed prefix the tilted law of p has density proportional to p(1−p) times its initial density. Write its mean and variance as μ and v. A q click or miss leaves μ unchanged. A p click changes μ to μ+v/μ and a miss to μ−v/(1−μ). Hence

    kᵀD M_B bᵀ = p(1−p) R(q) a v (μ−p)/[μ(1−μ)].

This is nonzero almost surely. Moreover projecting onto these mutually orthogonal null directions gives a lower bound on the gap between true Bayes risk and the relaxed minimum:

    E[ p(1−p) a² v² (μ−p)² / (2 ||b||² μ²(1−μ)²) ].

Here kᵀDk=2p(1−p)R(q) and summing over suffixes cancels R. In particular the effect survives padding to 100000 trials. With l=.0083 and h=.0124 the check gives l<p<h and ||b||<.0076. By minimizing weighted squared error over constants, v≥l(1−h) Var(p)/h. Also E(μ−p)²≥Var(p)=.002²/3. The gap exceeds 4.7·10⁻¹³. This small certificate proves strictness only. It is neither a measured effect nor a gain of feedback over a fixed design. Keeping all likelihood derivatives at a single input still permits an unrealizable input-dependent choice in the nullspace.

## FBR33 · NO-GO · Strong anticorrelation is not a full-band witness

This is a separate family from FBR32. Retain FBR29's x=(d−.0005)/.0005, y=(η−.95)/.049, zero means and E[z|d,η]=0. Assume E x²,E y²≤1 and E xy≤−.8. At detuning 8.5 use the first two pulses with counts 48500 and 51500. Apply the inverse of the nominal two-row signal matrix divided by .95 to the fractions centered at .0005·1+.95c with nominal c, then project. Apply the FBR29 moment proof with these weights. The cross coefficient is positive, so the worst allowed moment substitution gives risk below .01692. For perfectly opposed signs with unit second moments the bound is below .01411. This rejects such priors for the .017022 target even when marginal calibration variation is maximal. It does not address uncentered signals or arbitrary positive dependence.

## Verification and next decision

The check reuses [FBR7](MIXTURE.md) with ε=.0000004. The inverse residual plus 2ε times the nominal inverse infinity norm is below one. A Neumann bound gives the true inverse norm. The support bound uses each half-width plus .0004+.039|c_i|+ε before division by .911. The nominal inverse residual is below 10⁻³⁵. The 48-digit bounded moment sums have arithmetic error below 10⁻³⁰ and the tiny gap calculation is a product of positive constants, with relative error below 10⁻³⁰. No large likelihood tree was enumerated.

FBR6 remains OPEN. A full-band bound must be uniform over pulse trees. The identity suggests looking for policy-independent lower bounds on the last term, but FBR31 prevents any strictly positive constant across all trees. The physical obstruction at 8.5 still calls for priors outside the centered low-cost regions.
