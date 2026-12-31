# CLOSED · Finite risk with a sign standard
## Record check
[Screen](bibliography/). Reopen [1603 D](../phase-1603-coherent-loading/FINAL-MEMO.md) with a stronger terminal measurement available to both designs. Gain box, pilot length, prior radius and weights were selected after calculation. A raw nominal likelihood ratio had a zero factor for double occupation on both sides. The regularized factors below avoid that singularity. Priority OPEN.

## FB1604A · PROVED · Readout law
Use 1603 A and C, including one incident electron and one independent dot electron per side, fresh copies, the same two complex disks θ and total squared Euclidean error. Grant separable dots arbitrary revealed mixtures and unrestricted adaptive single-copy output POVMs. No cross-copy quantum storage. Efficiency η=.999 is a common loss before an ideal terminal measurement. Fix unknown stationary t in [.1095,.1105], x=t(1/λ−1) in [0,.0001], d=η−t−x and 0≤h≤x. The physical subclass uses the [1586 B](../phase-1586-filled-parity/FINAL-MEMO.md) taper with plateau half-length 1600/B_band, transition 1/B_band. Its tail bound gives λ≥1−4/(1600π), sufficient for this box. The same normalization and derivative bounds hold since the retained norm lower bound increases, α=t/(ηλ)<.112 and duration is 3202/B_band. The lower comparison uses t=.110 with any such physical overlap and spectator. Assume an unknown fixed phase flip σ=±1 on one incident rail of the first side (relative π phase), affecting both coherences and the standard identically. All other axes are fixed. In particular this does not cover unknown continuous phase rotation.

Load a Bell state for coordinate j with sign ε as in 1603 B. Resolve both side charges. In the (1,1) sector measure a full Bell basis, the loaded vector and its opposite sign plus both signs for a coordinate l of the other disk. These four vectors are orthonormal since the two parity supports are disjoint. The terminal measurement is a direct sum of commuting projectors, including two selectable two-word rotations as in 1602 B. No nondestructive intermediate flag is required. The physical availability of those rotations is assumed.

Write m=(b,c,p), v=(−k/2,−k/2,k) ordered by charges 2,0,1 as in 1603 A, k=td. For each outcome the probability is q+σ(ε C θ_j + δ E θ_l), with δ the companion outcome sign when present. The rows (q,C,E) are

    outside (1,1)       (m_i m_r, v_i v_r, 0)
    matched Bell         (p²+3d², k²+t², 0)/4
    opposite Bell        (p²−d², k²−t², 0)/4
    companion ±          (p²−d², k², t²)/4.

Indeed the unnormalized surviving two-qubit sector has scalar coefficient p²+σk²εθ_j and correlation tensor d²L+σt²R in the Pauli expansion with overall factor 1/4. This follows by multiplying the two one-side rules of 1603 A, since the individual Bloch means vanish and input and load are independent. Bell projectors have no local terms. Their tensor inner product with L is 3 for the matched state and −1 otherwise by orthogonality. Their contraction with R selects the signed coordinate.

## FB1604B · PROVED · Paid phase standard
Use 1400 independent shots of z₀=z₁=1, j and l the real coordinates, ε a fresh fair sign. Order the companion outcomes by δ=ε then δ=−ε. The rows now have probabilities q+σε D with D=C+E except D=C−E on the last row. Denote nominal coefficients at t=.110, x=h=0 by Q,A,B and the nominal D by D₀. For each row define z=.999 D₀/Q and w the square root of (1−z)/(1+z) rounded down to ten decimal places. Multiply w for ε positive and its reciprocal otherwise. Decide σ positive for product below one, negative otherwise.

Under positive sign the per-shot mean factor is

    H = Σ [(q+D)w+(q−D)/w]/2.

Under negative sign the reciprocal has the same mean. Independence and Markov's inequality bound either error by H^1400. The [certificate](checks/local.py) proves H<.989 uniformly. Without a standard (σ,θ) and (−σ,−θ) give identical data even with adaptive measurement on the transmitted state. This pilot resolves a genuine ambiguity. The gain range is a supplied specification, not inferred by the pilot.

## FB1604C · PROVED · Uniform reconstruction
On each of 98600 fresh shots choose j uniformly, l uniformly from the other disk, ε independently fair. Use fixed nominal weights and define

    G=Σ(A²+B²)/Q,   L=Σ(AC+BE)/Q,   V=Σ q(A²+B²)/Q².

Before sign correction average the vectors 4(ε A e_j+δ B e_l)/(G Q), setting the second term to zero outside companion rows. Multiply by the estimated sign and project to the product of unit disks. With correct sign the mean before projection is (L/G)θ by sign cancellation and uniform coordinate frequencies. Its per-shot second moment is 16V/G², since the vectors lie on orthogonal axes and the odd terms cancel. The independent correct-sign event leaves the signal sample unchanged. Projection contracts distances and the squared diameter is eight. Thus worst total risk is bounded by

    16V/(98600 G²)+2(L/G−1)²+8(.989)^1400 < .00987.

## FB1604D · PROVED · Arbitrary biased adaptive separable strategies
Give the competitor the true nuisance and all 100000 signal shots. At t=.110 use 1603 C's uniform trace ceiling S. On each disk use independent priors proportional to (1−||z||²/R²)² on radius R=.45. Joint prior trace information is 48/R² as in 1603 D. At fixed θ put r=max(|z₀|,|z₁|). The input density dominates (1−r) times the central density. Conditional on any fixed history the measurement is a fixed affine probability experiment, so dividing squared derivatives by probabilities bounds its trace by S/(1−r). Feedback scores add in conditional mean square, with zero prior cross term. This bound precedes prior averaging, so a history-dependent choice of axes creates no independence assumption.

For y=r/R the CDF is [1−(1−y²)³]² by radial integration. Its density is 12y[(1−y²)²−(1−y²)⁵]. Integrate the geometric series through degree 23 with remainder at most R²⁴/(1−R) to bound M=E[1/(1−r)] from above. Integration by parts on both disks gives error dotted with joint score of expectation four for every estimator (project first to bound it). Cauchy–Schwarz yields worst total risk at least

    16/(100000 S M+48/R²) > .01006.

This separates minimax risks without local unbiasedness. Only an achievable upper and a universal lower within the specified classes are claimed.

## FB1604E · NUMERICAL · Scope
[Output](experiments/local.txt) uses 40 gain bins and ten x bins, enclosing h by zero and the upper x endpoint. All operations use exact fractions with outward boxes, including the t=.110 lower comparison via the bin starting there. The gain uncertainty and sign are covered simultaneously. This small separation depends on near-unit efficiency, exact Bell gates and a stable standard. It does not certify a realistic macroscopic gain, arbitrary marginal comparators, or a universal uncertainty relation. Next determine whether errors of the coherent analyzer and continuous phase calibration can be priced without losing the finite gap. All gates OPEN.
