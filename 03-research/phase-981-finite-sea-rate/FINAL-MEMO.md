# CLOSED · Finite sea depth changes the recovery exponent

## Record check

[980](../phase-980-one-line-sea-reference/) uses a sharp half-line. Here the band edge limits the occupied covariance only. [977](../phase-977-shrinking-phase-budget/) supplies the polynomial evaluation construction, [975](../phase-975-concentrated-slew-tomography/) the tapered Gram estimator. [Design](DESIGN.md), [sources](bibliography/). The Gaussian smoothing step and extension to slowly growing depth were selected during analysis.

## FSR1 · PROVED · Statistical experiment

Retain the full line CAR, aperture I=[−1/2,1/2], Fourier phase exp(iωt), ordered pulses a,b of SPB3 and target z=Im〈a,Hb〉 for the excess kernel H. Fill [−W,0] for fixed 0≤W<∞ and independently populate [1,3] with any gauge-invariant state, leaving the other modes empty. This is a specified stationary occupation, not a thermodynamic ground state of an unbounded linear dispersion. The only source constraint is band support. Use fresh independent copies, at most two simultaneous real aperture occupation rows per trial, vacuum completions and classical adaptation across trials. Allow signed real control with fixed positive amplitude and slew caps and fixed first-order response as in OSR3. Efficiency is fixed positive and known. Stable source-off trials count in N. No independent probability drift.

For minimax expected absolute error R_N(W), with m_N=log N/log log N and sufficiently large N,

    exp(−C_W m_N) ≤ R_N(W) ≤ exp(−c m_N)

for finite positive constants. The lower bound allows unrestricted real row pairs of contraction norm at most one and known background. It uses only vacuum through two added particles. The upper bound uses one real count per copy. Thus no fixed positive polynomial error exponent survives, even though the target is consistently estimable. This does not follow just from attenuation of a particular probe.

## FSR2 · PROVED · Continue only far enough to separate signs

Let G=Re H. The one-body band covariance is a positive contraction C by CAR. With R the band-to-time Fourier integral, H=R C R* in kernel notation. This formula is pointwise evaluation on band plane waves of norm 1/√π. In particular H and its first time derivative are uniformly bounded. No trace bound on C is needed.

Use the real tapered moments of CST3 on I for G, including matched blank subtraction. The total-degree m Taylor error on radius A is ≤(6A)^(m+1)/(π(m+1)!) even for arbitrary C: differentiate along the real line from (0,0) to (t,r), use the product rule and the band multiplier norm ≤3 on each side, then apply the real Taylor remainder. The proof of CST3 therefore gives an estimated polynomial G_m with expected supremum error on radius R₀=m/1000 bounded by a fixed polynomial in m times

    (6R₀)^(m+1)/(m+1)! + (5R₀)^m [3^(m+1)/(m+1)! + N^(−1/2)].

Indeed the coefficient errors have polynomial amplification from weighted Gram inversion, then each normalized product polynomial grows by at most a polynomial times (5R₀)^m. Take m=floor(m_N/4). The bound is exponentially small in m by the factorial lower bound and m log m ≤ (log N)/4 eventually.

For T=R₀−1 large use the operator on the first coordinate

    D_T G(t,r) = ∫₀^∞ exp(−x²/(2T)) [G(t+x,r)−G(t−x,r)] dx/(πx).

Its multiplier is i erf(ω√(T/2)), by differentiating the sine integral in ω and evaluating the Gaussian cosine integral. Interchange with the band representation is justified by the uniform derivative bound at zero and Gaussian tails. On [1,3] and its reflection this differs from i sign(ω) by at most O(exp(−T/2)), by integrating the Gaussian tail. Since G=(H+conj H)/2 and H has positive first-coordinate band, −D_T G approximates Im H uniformly with this error by the same band vector norm bound.

Use G_m only for exp(−T)≤x≤T. On the target square both shifted arguments are in the extrapolation box. The omitted small interval costs O(exp(−T)) by differentiability and the large tail O(exp(−T/2)) by boundedness and Gaussian decay. The integrated amplification of the polynomial error is O(T+log T). Integrating against a(t)b(r) on I² gives FSR1's upper bound. This is a bound for a local matrix element, not the global orbital loss of APM1.

## FSR3 · PROVED · Simulating the occupied band by signed changes of source moments

Use R now restricted in output to I. Let A be the sea compression, the integral of |e_ξ〉〈e_ξ| for −W≤ξ≤0 with e_ξ(t)=exp(iξt)/√(2π). For every n choose real band amplitudes g_ξ with

    ∫ g_ξ(ω) P(ω) dω = P(ξ)    for degree P≤n.

The weighted Riesz construction in SPB2 gives a common subspace of dimension n+1, smooth in ξ, with ||g_ξ||≤[C(2+W)]^(n+1) for an absolute constant C. Indeed use weight (ω−1)(3−ω), expand test polynomials on [1.5,2.5] in normalized Legendre polynomials and bound each value at 2(ξ−2) by its coefficient sum ≤3^j times [2(W+2)]^j before normalization. Multiply the weighted representative by the weight, which is ≤1. Taylor expansion in t now yields

    ||R g_ξ−e_ξ|| ≤ [C'(2+W)]^(n+1)/(n+1)!

by matching moments and using the real-axis remainders. Consequently S_n=∫ |g_ξ〉〈g_ξ| dξ over that same negative interval has trace ≤exp(O_W(n)), and

    ||R S_n R*−A||₁ ≤ exp(O_W(n))/n!

by the rank-one difference bound. S_n is an auxiliary matrix in a signed perturbation, not a physical fermion covariance.

In parallel take the two unnormalized real band amplitudes f_± of SPB2 matching 1±it to order n. Their norms are ≤exp(O(n)). Let C_n be the difference of their projectors in the sense of outer products without normalization. Then H_n=R C_n R* differs in trace norm by ≤exp(O(n))/n! from the kernel 2i(t−r). Thus every real quadratic form on the unit ball is factorially small while |Im〈a,H_n b〉| stays bounded below, since a,b have distinct weighted means and nonzero integrals.

## FSR4 · PROVED · Physical sources and adaptive lower bound

On the finite band span in FSR3 prescribe the signed two-particle block

    B_n = −L_(S_n)(C_n),

where L is the cross term of the exterior square in OSR1. The one-particle block is C_n minus the one-body reduction of B_n, and the vacuum scalar cancels the total trace. Call the resulting traceless Hermitian operator X_n. Its trace norm is ≤exp(O_W(n)): the cross term is the antisymmetric compression of S_n tensor C_n plus C_n tensor S_n, and reduction on the two-particle sector costs at most two by duality with the sum of two one-body operators. All these blocks are finite rank in the physical band.

The full local pair variation is exactly

    L_A(H_n) + (∧²R) B_n (∧²R)* = L_(A−R S_n R*)(H_n),

by functoriality and polarization. Its trace norm is ≤exp(O_W(n))/n! since H_n has bounded trace norm for large n. This cancellation uses the fourth moment of genuine variable-number alternatives; it need not hold under an independent single-particle promise.

Put M=max(1,||X_n||₁). Use the positive and negative parts divided by M and add the same vacuum probability 1−||X_n||₁/(2M) to both. These are normalized physical states differing by X_n/M. Their target gap is ≥c₀/M. All real single-count differences and all two-count coincidence differences are ≤exp(O_W(n))/(M n!), uniformly in the settings, by FSR3 and the pair bound. The four probabilities are linear combinations of these moments, so their total variation obeys the same order. Blank laws coincide. Conditioning on shared histories and coupling the next outcomes bounds total transcript variation by N times the one-step bound for arbitrary randomized adaptive menus. No variance or support regularity assumption is needed.

Take n=ceil(2m_N). Since log(n!)≥n log n−n, transcript variation tends to zero. Integrating the two absolute losses over the common part gives at least half the gap times one minus total variation for the larger risk. This proves the claimed lower bound.

## FSR5 · PROVED · Scope of the cutoff effect

All exp(O_W(n)) factors above can be taken as exp(O(n log(2+W))) by the displayed construction. If log(2+W_N)=o(log log N) the same choices still give a lower bound exp(−o(log N)), precluding every positive polynomial exponent. By contrast the ideal half-line has exponent 1/2 by OSR3–4. In particular the fixed-depth asymptotic exponent stays zero however large the finite depth. This is not a statement about changing the field anticommutator or an estimate of the crossover sample size.

Next determine the depth growth sufficient to restore the exponent and whether a smooth occupation tail changes the classification. Hardware transfer, multiple simultaneous counters beyond two, drift, independent proof review and priority remain open.
