# How much reference data removes the damping threshold?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RC2280Z](../phase-2280-replicated-correction/INTERPOLATION.md), [DE2278C](../phase-2278-damped-exchange/LAW.md). Budget exponents and switching estimates chosen during analysis. No novelty claim.

## VB2281A · CONDITIONAL · Matched standard
Keep the experiment of DE2278A with coordinate Hölder damping exponent t in (0,1] as in RC2280V. At most M of N total attempts (0≤M≤N) may replace the medium by a trusted maximal exchange without attenuation as in FS2276C. Thus under an arbitrary chosen mask |b|≤1 and recorded fresh fair sign S the click density at observed time u is
    (1/2) ∫ [η(u,v)+S b(v) F(u,v)] dv,
with the remaining mass a miss. For medium length l in [0,2], F=w exp(−ld) sin(lx). For a standard, F=w. The same measurable 1/2≤w≤η≤1 applies to both. x is the signed doubled angle, Lipschitz constant ≤1 and |x|≤1/4. Only u is resolved. Adaptive assignments precede each fresh preparation. Write R for minimax expected integrated squared error in x. The reference is an extra trusted operation with a shot cost. It is not produced by the unknown medium.

## VB2281B · PROVED · Recover the slope with finitely many lengths
On a dyadic square of side h let G(l) be the cell average of medium F. Its derivative at zero is the average of wx. Put p=ceil(1/t). For the complex exponent z=−d+i x choose its cell-center value z₀. Its deviation is O(h^t). Replace exp(lz) by exp(lz₀) times the Taylor polynomial in l(z−z₀) of degree p−1. Multiplication by w, averaging and taking imaginary parts gives a function g of form
    Im(exp(lz₀) sum_{j=0}^{p−1} a_j l^j).
Both the uniform error for l in [0,2] and the derivative error at zero are O_t(h) by the exponential series (for p≥2 the derivative is exact). No regularity of w is needed.

For any two such functions, the derivative of their difference at zero is bounded by C_p times its maximum magnitude at lengths j/(4p), j=0,...,4p−1. Indeed the difference solves the constant-coefficient monic ODE of order n=4p with roots the two centers and their conjugates each repeated p times. The set of coefficient vectors is compact. The matrix from initial derivatives of orders 0 through n−1 to these n samples depends continuously on coefficients by the power series of the companion matrix exponential. It is invertible even at coincident roots. To see this, for each distinct root ζ with combined multiplicity m use solutions l^k exp(lζ), 0≤k<m. Their samples are proportional to j^k y^j with y=exp(ζ/n), distinct across distinct roots by the imaginary range. A left null vector defines a polynomial of degree <n whose first m Euler derivatives (orders 0 to m−1) vanish at each nonzero y. Since the leading coefficient of the kth Euler derivative as an ordinary differential operator is y^k, each such root has multiplicity at least m, forcing the polynomial to vanish. Thus these n solutions span by uniqueness of the initial-value system and the sampling inverse is uniformly bounded by compactness. This argument controls a slope without requiring stable estimation of individual frequencies.

Fit g by minimizing maximum sample discrepancy within h using a countable dense parameter list, selecting its first qualifying entry. The true approximation is a competitor. With maximum absolute input noise E, the fitted slope differs from the mean of wx by O_t(E+h) by the preceding bound. The zero sample is known without measurement.

## VB2281C · PROVED · Sufficiency
If M≥cN for some fixed c>0, reserve floor(min(c,1/2)N) reference trials and split the remainder over the 4p−1 positive lengths of B. Use J dyadic bins per axis with J comparable to N^(1/5), h=1/J. Balanced Walsh masks in v and signed scores 2S on clicks in each u bin give unbiased cell estimates with variance O_(t,c)(J³/N) by [MD2279B](../phase-2279-multiscale-damping/LAW.md). This bounds E squared in expectation up to the fixed number of lengths. Clip the reference estimate to [1/2,1] and divide the fitted slope by it. The population ratio is a weighted cell mean of x within √2h of any point in the cell. Denominator error enters multiplied by the absolute population ratio. The result clipped to the angle range has risk O_(t,c)(N^(−2/5)). The constants and required number of lengths need not remain bounded as t tends to zero.

## VB2281D · PROVED · Adaptive lower bound for every budget
Define δ=max(N^(−1/9),(M/N)^(1/6)) and H=(Nδ⁴)^(−1/5). Thus H≤δ≤1 and M≤Nδ⁶. Use J=ceil(C/H) equal bins per axis, h=1/J, and independent fair bits on the squares. In each square x is either q=δ/8 or q plus 1/64 times distance to its boundary. Set d=0, η=1, w=(3/4)q/x. The glued angle is Lipschitz, x≤1/4 and 1/2≤w≤3/4. Neighboring worlds have identical wx. Their reference contrast differs by O(h/δ), whereas their medium contrast differs by O(h δ²) uniformly in length. Indeed w sin(lx)=(3/4)q ∫₀ˡ cos(sx) ds and differentiating costs O(q x). This includes l=0.
A contrast difference bounded by D on one square changes the density by ≤hD/2 over width h and the miss by ≤h²D/2. Densities and misses are bounded below by 1/8. KL is bounded by chi-square via log y≤y−1, so the adaptive chain rule costs at most
    const h⁵ (N δ⁴ + M/δ²) ≤ const 2/C⁵.
This holds even when the reference assignments depend on past observations, using the pathwise cap. Choose C so neighboring total variation is ≤1/4 by the binary KL argument in LC2277D. Nearest local angle errors then have average probability ≥3/8 under the fair bits. The central half-square gives squared loss at least h⁴/(256·64²) per error. Summing gives R≥const H².

Consequently **R has order N^(−2/5) if and only if M is at least a fixed positive fraction of N eventually**, for each fixed t>0. Indeed H²/N^(−2/5)=δ^(−8/5) diverges on any subsequence M/N→0. This is a statement about a cap permitting enough trials. It does not prescribe a universal optimal fraction.

## VB2281E · PROVED · Full tradeoff for Lipschitz damping
For t=1 the lower bound is attained at every cap:
    R ≍ H² = N^(−2/9)                         if M≤N^(1/3),
    R ≍ H² = (N M²)^(−2/15)                   if M≥N^(1/3).
For δ≤100 H use DE2278C without calibration. Its root error O(N^(−1/9)) is O(H) since N=H^(−5)δ^(−4). Otherwise M=Nδ⁶. Choose dyadic J with h=1/J in [H,2H]. Allocate floor(M/2) trials to the reference and divide the rest in constant fractions between B and the triple of DE2278B. Medium root noise per cell is O(Hδ²), reference root noise O(H/δ). Let A,B₁,C₁ denote the population cell means of wq₁, wq₁p₁ and wq₁(3p₁²−q₁²), where q₁=exp(−d/2) sin(x/2), p₁=exp(−d/2) cos(x/2). Use hats for measurements. Let E be the sum of absolute medium errors. Thus E has second moment O(H²δ⁴).

When |Â|≤δ use the calibrated slope ratio of C. If E≤δ/2, the angle magnitude throughout the cell is O(δ): if x changes sign use its Lipschitz bound, otherwise |wq₁|≥|x|/16 gives the claim from the minimum magnitude. Reference noise is therefore multiplied by O(δ). This branch contributes O(H²) squared loss.
When |Â|>δ and E≤δ/2 the cell has a single sign and min |x|≥δ/2−√2h because |wq₁|≤|x|. Use P=clip(B̂₁/Â,[1/2,1]), Q=sign(Â)√max(0,3P²−Ĉ₁/Â), returning 2 arctan(Q/P) clipped to the angle range. With brackets denoting averaging weighted by |wq₁|, P differs from [p₁] by O(E/δ). The radicand before clipping differs from [q₁²] by O(h²+E/δ) because the variance of p₁ is O(h²). Since √[q₁²] is bounded below by a constant times δ, taking the positive-part root costs O(h²/δ+E/δ²) by division by the sum of roots. Both p₁ and q₁ vary by O(h). The angle error is O(h+E/δ²), again sufficient. Finally E>δ/2 has probability O(H²δ²) by Markov and the output is bounded. This proves the assertion without a prespecified lower bound on the exchange.

## VB2281F · NUMERICAL · Controls
[Exact checks](checks/control.py) test the power balances, a repeated-root sample determinant and the cost of reference mismatch. No finite-shot accuracy inferred.

## VB2281G · NO-GO · Unmatched reference
If the reference may have a separate unknown visibility, set it to 3/4 throughout the alternatives of D. It carries no distinguishing information. Taking δ=N^(−1/9) in the same construction yields the slower lower bound even with a linear number of such trials. Shot count alone cannot certify transfer.

## VB2281H · OPEN · Next dependency
The extra trusted swap supplies precisely the visibility missing from the original experiment. Determine whether a physically separate control can report the same field despite drift, and price imperfect matching. Sublinear calibration rates under general t<1 are not settled here. The target is the signed exchange field, not general state tomography or a universal uncertainty relation.
