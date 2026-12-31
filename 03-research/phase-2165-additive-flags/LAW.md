# Additive rather than complete occupation cancellation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FB2164](../phase-2164-forced-bypass/LAW.md), [TT2155](../phase-2155-terminal-tetrahedron/LAW.md). No priority claim.

## AF2165A · CONDITIONAL · Interface
Use FB2164 with the ideal terminal and storage, independent identical bath occupations of unknown p in [.47,.53], known e=.98 and signal survival q=.99e. Assume independent flags also observed on signal loss. The occupied phase is a common unknown π+δ with |δ|≤.2. The incident qubit s has norm ≤R=.15. Keep the ten gates and randomize between the TT2155C terminal and its complex conjugate with equal probabilities. All preceding gates there are real. Only the signs of the two final orbital phases change. This requires trusted terminal phase settings, no gain-sensitive frame pulses. Retain flags, coin and count results. For the center converse discard incomplete-pair counts except for the erasure indication. No information on partial survivors enters the estimator.

## AF2165B · PROVED · Pair mean
For input vectors x,y the conjugate terminal reflects the tetrahedron in the y coordinate. Report W=2u using the corresponding actual direction, zero for singlet or loss. Each cube vertex has unconditional probability q² 3(1+u·x)(1+u·y)/32. Independent sign averaging gives

    E W=q²(x+y)/2,    E W_j²=q²(1+x·y/3).

This cancels the quadratic mean without changing the occupation. The coin must be chosen independently of the source and flags.

## AF2165C · PROVED · Additive inversion
For click C_i write B_i=1−C_i/e, b=1−p, μ=E x for the single output after collision. Then E B_i=b and E B_i x_i=b s. Put Y=W/q², X=(B₁+B₂)Y. Independence and the preceding identity give E Y=μ and E X=b(s+μ). Use transverse components of X/b−Y and the axial component of Y because the collision preserves z. In particular the transverse weight is H=(B₁+B₂)/b−1. It does not cancel the doubly occupied contribution separately. With k=E B_i²/b²=1+p(1−ep)/(e b²), E H²=2k−1. Thus for known b, N times mean squared error of the pair average is at most U=(1+R²/3)2(4k−1)/q², by summing component second moments conditional on occupations and flags. This estimator only needs the common phase assumption for the converse below.

## AF2165D · PROVED · Same-sample calibration
Set b̂ equal to the average of all N single weights clipped to [.47,.53]. Use it in the preceding estimator and project onto the radius R ball. Write ℓ=.47, n=N/2. Compared with the oracle average, before projection the additional transverse term is bounded in norm by

    |b̂−b| [2R/ℓ + |mean X−E X|/ℓ²].

The first contribution to root risk scaled by √N is ≤R/(eℓ) by the Bernoulli variance. For independent centered vectors bounded by K in norm, the fourth moment of their mean is ≤3K⁴/n²: expand two inner products, discard singleton indices and bound the three pairings. Apply this to centered B with bound 1/e and centered X with bound 4/q²+2R, using clipping contraction for b̂. Cauchy–Schwarz and n=N/2 bound the second contribution by 2√3(4/q²+2R)/(eℓ²√N), conservatively replacing √2 by 2. No sample splitting or independence between the two means is assumed. Hence

    N E|error|² ≤ [√U + R/(eℓ) + 2√3(4/q²+2R)/(eℓ²√N)]².

The worst bound is at p=.53 because the derivative of p(1−ep)/(1−p)² has numerator 1+p(1−2e)>0 over (1−p)³. The FB2164E commuting lower bound still applies.

## AF2165E · PROVED · Center limit
At s=0 the extra first term vanishes since E X=0. The fourth-moment argument gives O(1/N²) squared difference from the oracle mean. The latter has fourth moment O(1/N²) by boundedness and centering, so its projection changes it by squared expectation O(1/N²) using the fixed radius. Projection contraction transfers this to the plug-in estimate. At zero the raw component second moments are exactly q² and all means vanish conditionally. Thus

    lim N E|error|² = 2(4k−1)/q².

FB2164F gave 6k²/q². Their difference is 2(3k−1)(k−1)/q²>0. Both procedures are compared at the same ideal storage and gate quality, with the additional choice of conjugate final phases here. The comparison is not a finite-sample ordering.

## AF2165F · PROVED · Local optimality for this record
Consider one-pair zero-mean influence vectors at the common center law whose covariances with the three source scores equal the identity for every δ in the interval. This is a local unbiasedness requirement, excluding pointwise superefficiency. Let d_i be the conditional probability of vacancy given C_i and D=(d₁+d₂)/2. Differentiating the vertex probabilities at zero gives transverse score in direction h

    W · [D h + (1−D) Rot_z(π+δ) h],

and axial score W_z. Singlet and erasure derivatives vanish. The coin contributes no score. These formulas hold for the retained coin as well, since each vertex identifies its coin. At zero the conditional second matrix of W is q² I by tetrahedral symmetry. Since 1, cos δ and sin δ are linearly independent on this interval, a transverse influence must have unit response to the D term and zero response to the occupied term. B_i is affine in d_i because each takes just two values determined by the same binary flag. Hence H belongs to the span of D and 1−D. Also E H=1 and E HD=1 by conditioning the vacancy indicators on flags and using E[B_i 1_vacant]=b.

Consequently the oracle influence (H W_x,H W_y,W_z)/q² satisfies the constraints and belongs componentwise to the score span. It is orthogonal to flag-only p scores. Every other feasible influence differs by a vector orthogonal componentwise to this span. Squared norms therefore add, giving minimal trace and the same scaled constant as AF2165E. The plug-in estimate has this influence at the center by the squared remainder bound. This result applies to the specified record and simultaneous phase robustness. It gives no universal optimum over receivers. A known phase would remove constraints.

## AF2165G · NUMERICAL · Comparison
[Code](checks/control.py), [output](experiments/control.txt). Exact fractions and upward root rounding. At p=.5 the center scaled limit falls from above 26.548 to below 15.221, a reduction exceeding 42.67 percent. At 40000 signals the uniform scaled upper bound is below 22.576. At most 80000 electrons including spectators and 200000 terminal primitives are used. No terminal calibration, switching overhead or device validation is priced. No advantage over the tracked receiver is inferred.

## AF2165H · OPEN · Next
The local floor comes from unknown occupied phase at the unpolarized state. Test whether a paid independent phase reference can remove this constraint, including the loss of signals used for calibration. Independent priority and hardware audits remain open.
