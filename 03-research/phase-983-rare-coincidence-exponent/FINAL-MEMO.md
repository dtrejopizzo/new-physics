# CLOSED · The spectral exponent for two real counts

## Record check

[982, STT4](../phase-982-spectral-tail-transition/FINAL-MEMO.md) bounded adaptive variation by summing absolute probability changes. That loses a factor two in the exponent. The proof here uses the same total-degree source synthesis, but the target perturbation has twice the approximation order. [981](../phase-981-finite-sea-rate/) gives the source lifting and [980](../phase-980-one-line-sea-reference/) the pair identity. [Design](DESIGN.md), [search limits](bibliography/). No novelty or experimental claim.

## RCEG1 · PROVED · Law and scope

Use exactly STT1: one line, full CAR, known gauge-invariant quasifree background of occupation h_N(x) at frequency −x, arbitrary independent gauge-invariant injection on [1,3], no particle-number promise, and a fixed unit time window. Estimate Im H_ab for the ordered SPB3 pulse pair in expected absolute error. At most two simultaneous real passive occupation rows per fresh copy, with vacuum completion, known efficiency, fixed first-order response and slew limits as in STT3. Classical adaptation and blank shots are allowed. Write R_N for minimax risk and E_N=−log R_N/log N.

For a sharp occupied interval of depth W_N, put γ_N=log(2+W_N)/log log N. Then

    E_N = min(γ_N,1)/2 + o(1).

For fixed h(x)=exp(−c x^p), c,p>0,

    R_N = N^(−min(1,1/p)/2 + o(1)).

Thus Gaussian occupation gives exponent 1/4. This is a logarithmic asymptotic, not a constant-factor risk formula. The unknown class includes mixtures of zero, one and two electrons. The converse uses no higher sectors. No conclusion is drawn for exactly one excitation, extra counters, independent reference lines or complex controls.

## RCEG2 · PROVED · Why a rare pair also hides the target direction

Take any real measurement rows x,y of norms at most one in I. Include efficiency in the rows. Let A be the aperture sea covariance, and d the determinant of its two by two Gram matrix on x,y. Assume h_N≥h₀>0 on [0,1] with h₀ fixed. For the Hermitian kernel K(t,r)=2i(t−r) one has uniformly for integers n≥1

    |K_xy| ≤ exp(O(n)) [√d + 1/n!].

Indeed define X(s)=∫_I x(t) exp(ist) dt /√(2π) and Y analogously. On the unit frequency square form F(s,t)=X(s)Y(t)−Y(s)X(t). Expanding the Gram determinant gives half the squared integral norm of this wedge on the full positive quadrant with product weight h_N(s)h_N(t). Hence the unweighted norm on the unit square is ≤√(2d)/h₀. Also K_xy=4π ∂₁F(0,0), since the rows are real.

Taylor truncate each factor at degree n about zero. The resulting tensor polynomial has the exact same first derivative there, and uniform error ≤C/n! by unit row norms, |time|≤1/2 and the real-axis exponential remainder. On polynomials of bidegree at most n the corner derivative is bounded by exp(O(n)) times the square L² norm: expand in products of √(2j+1)P_j(2s−1); endpoint values are bounded by √(2j+1) and derivative magnitudes by √(2j+1)j(j+1) by Rodrigues. Cauchy–Schwarz gives even polynomial growth. This proves the estimate without dividing by d.

## RCEG3 · PROVED · Signed perturbations with two different orders

Consider a subsequence with a depth cutoff W≥1 such that log(2+W)/log log N tends to γ<1, h_N≥h₀ on [0,1], and the omitted background on I has trace norm O(N^(−2)). Write m=log N/log log N and n=ceil(m/2). Then W=o(n). Put B=(2+W)^n. Constants in exp(O(n)) below are uniform along this subsequence for sufficiently large N.

Use the signed total-degree n background matrix S of STT4. In its construction insert h_N under the integral. With R the band-to-aperture contraction it obeys

    ||S||₁ ≤ B exp(O(n)),
    ||A−RSR*||₁ ≤ B exp(O(n))/n! + O(N^(−2)).

Indeed the omitted double series is bounded by W D² times the tail of the exponential series with argument 2D, D=C(2+W)=o(n), so its tail costs at most twice the first omitted term. No inverse power of occupation is needed.

Independently take the signed source covariance C of FSR3 at order 2n, not n. Matching the two waves 1±it by evaluation and first derivative at frequency zero gives

    ||C||₁ ≤ exp(O(n)),     H=RCR*=K+J,     ||J||₁ ≤ exp(O(n))/(2n)!.

Indeed the two unnormalized waves have aperture errors bounded by exp(O(n))/(2n)! and bounded aperture norms. If the Fourier sign is reversed interchange the waves. Crucially this higher order costs no extra power of W because the evaluation frequency stays fixed.

Use the signed two-particle block −L_S(C) of FSR4, with compensating one-particle and vacuum blocks. Its total traceless source perturbation has trace norm ≤M=B exp(C₁ n) for fixed C₁ sufficiently large, by the tensor trace norm and the factor-two reduction bound. Divide positive and negative parts by M and fill both states to unit mass by vacuum. Each has vacuum probability at least 1/2. Their target gap is at least c₀/M because the two pulses have different mean times and nonzero integrals. Differences of local covariance and pair matrix are H/M and L_E(H), respectively, where

    E=(A−RSR*)/M,     ||E|| ≤ exp(O(n))/n!.

Here and below N^(−2) is negligible since log(n!)=(1/2+o(1))log N. These are physical, finite-rank band sources for every N. The intermediate signed matrices need not be positive.

## RCEG4 · PROVED · Four outcome control without a probability floor

For real rows, K_xx=K_yy=0. Thus the differences of single probabilities are bounded by exp(O(n))/(2n)!. The coincidence difference is the diagonal of the polarized exterior square on x wedge y,

    E_xx H_yy + E_yy H_xx − 2 Re(E_xy conjugate(H_xy)).

By RCEG2–3 its absolute value is at most

    exp(O(n)) [√d/n! + 1/(n!)²].

This is the point at which a raw norm bound on the pair matrix would lose information. The same estimate holds for the other three outcomes by linearity of the binary table and (2n)!≥(n!)².

For the vacuum injection, let a₀=A_xx, b₀=A_yy. Since the rows are real and the sea occupies only negative frequencies, both are at most 1/2 by Fourier symmetry. The four blank probabilities are d, a₀−d, b₀−d and 1−a₀−b₀+d. Each is at least d: use d≤a₀b₀ and a₀+b₀≤1. These formulas hold for nonorthogonal input rows because the completed detector modes are canonical and the blank is quasifree. Thus both alternatives give every cell probability at least d/2 from vacuum padding.

If d≥1/(n!)², divide the squared probability difference by the squared sum of square roots to bound the squared root difference by exp(O(n))/(n!)². For smaller d use the absolute probability difference itself, with the same result, including d=0. Summing gives squared Hellinger distance (sum convention) at most exp(O(n))/(n!)² uniformly per trial. This bound alone with n=ceil(m/2) is N^(−1+o(1)); one must increase n slightly before tensorization.

## RCEG5 · PROVED · Adaptive tensorization and matching

Replace n throughout by

    ceil((1+3 log log log N/log log N) m/2).

All preceding estimates persist, W=o(n), and 2 log(n!)−log N grows faster than any constant times n by log(n!)≥n(log n−1). Thus the uniform per-trial squared Hellinger bound is o(1/N). For a common history the conditional setting law is identical, so the next affinity is at least one minus half this bound, including randomized controls. Integrating against the square root of the two history densities inductively gives transcript affinity at least the Nth power of that lower bound. Hence total variation tends to zero by Cauchy–Schwarz. The two-point absolute loss lower bound yields

    R_N ≥ const/M = N^(−γ/2+o(1)).

For sharp depth and 0<γ<1 the assumptions hold eventually. For γ=0 use STT4, which requires no occupation floor. For γ≥1 use the source-label lower bound of OSR4. The STT3 construction matches in every case. Applying the result on each convergent subsequence of the depth ratio in the extended half-line proves the stated varying-depth formula.

For p>1 use W=(4 log N/c)^(1/p), whose tail trace is O(N^(−2)) by STT4 and whose depth ratio tends to 1/p. The fixed interval floor is exp(−c). For p≤1 the source-label bound suffices. Again STT3 matches. No finite-budget prefactor follows.

## Limits and next dependency

The sea need not be inferred from noisy calibration in this theorem. Known occupation enters the upper bound through coefficients of a real polarization identity. Next test if the same exponent survives when only blanks identify those coefficients, including the sign and scale of the dark probe response. Hardware precision, interactions with the injected sector, independent proof audit and novelty remain open.

## RCEG6 · PROVED · Post-design extension to unknown occupation

The spectral profile itself need not be supplied to the estimator under a known lower bound h₀>0 on [0,1], known negative orientation, a stable quasifree blank and known row transfer. Here is a single sequence of designs independent of the tail and its exponent. This extends the upper bound, so the same exponents apply pointwise to the risk supremum over injections, with the converse even granting the profile. It does not claim a uniform nonzero exponent over arbitrarily different tails.

For real rows x,y of bounded norm in STT2–3 write J(x,y)=Im A_xy. Blanks give A_xx,A_yy,Re A_xy by singles and sums, and hence

    J(x,y)² = A_xx A_yy − (Re A_xy)² − blank coincidence,

in input units by quasifree factorization. Fix a real nonnegative smooth nonzero interior pulse c and d=c' with sign chosen so J(c,d)>0. The magnitude is ∫ x h_N(x)|ĉ(−x)|² dx over x>0. Restricting to [0,1] gives a known strictly positive lower bound l by continuity at zero. Reverse d if necessary using the Fourier convention. For a sufficiently small fixed t>0, all pairs (c±t x,d±t y) have J≥l/2 by contraction and the common norm bounds. Thus clipping the squared estimate below at l²/4 and taking its positive square root is Lipschitz. Signed averaging with the product of the two signs and dividing by t² recovers J(x,y). No imaginary reference pulse is used.

For fixed x,y choices (possibly n-dependent) this costs a bounded number of settings. The same κ/n² scaling as STT3 works for all sums and anchor rows since c,d are fixed. Estimate real moments with sample means and clip to their known norm bounds before multiplying. All input-unit coefficients, including the signed responses L(b),L(v) in STT2 and the Q evaluations, have expected errors at most O(n^8/√N) with fixed fractions of the total budget for each signal or blank setting. Only bounded products and Lipschitz operations have been used.

Choose the larger estimated absolute response between b,v. If b wins, use the direct quotient; if v wins use the STT2 polarization quotient. Return zero on a zero denominator and clip the result to the physical interval [−1,1]. Put H₀=max(|L(b)|,|L(v)|). When both response errors are ≤H₀/4, the selected denominator has estimated magnitude ≥3H₀/4 and the estimated ratio in the second branch has modulus ≤1. Inserting Q(y)=L(y)Z(y)+O(δ) and replacing L by its estimates changes the residual by at most a constant times the coefficient errors since the Z values are bounded. The complementary event costs O(n^8/(√N H₀)) by Markov and clipping. Thus total risk is O((δ+n^8/√N)/H₀), which matches the STT3 exponent. If H₀ vanishes the trivial bounded estimate suffices for zero-exponent regimes. This resolves the calibration dependency above under these explicit assumptions. Next remove or price uncertainty in the row transfer itself.
