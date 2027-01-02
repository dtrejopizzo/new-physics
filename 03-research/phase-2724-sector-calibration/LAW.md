# Calibration by single-sector selection on a fixed incident band
## Record check
[Screen](bibliography/), [BE2723](../phase-2723-blind-edge/LAW.md), [EE2722](../phase-2722-edge-erasure/LAW.md). Reopen 2723-6 with frequency-dependent occupation, delayed signals and a number flag that preserves internal coherence. Post-design strengthening: cap pointer size at 1000 successes.

## SC2724A · CONDITIONAL · Contract
Keep the BE2723 square, scaled worst squared Euclidean error and N=100000 independent accepted additions without herald counts. Fix a positive bounded band and any unit smooth compactly supported spectrum f therein. Unknown stationary quasifree occupation F has a known finite Lipschitz ceiling K on the band and weighted mean b=∫F|f|² in [0.3,0.6]. No other level information, crossing, training states or external pilots. Outside the band F is unrestricted. Compare full-field separate access to two-mode aperture capture with nondestructive total-number readout and collective operations inside the one-particle sector. The same F is used throughout.

## SC2724B · PROVED · Uniform physical compression
Set e=10⁻⁷, l=1−b, L=1−F. Take columns G=(f,exp(iDν)f) with D>(K+∫|(|f|²)'|)/e. Integration by parts bounds the off-diagonal entries of G*G and G*LG by e. Put U equal to the polar isometry of G. Its distance from G is ≤e by singular values. Thus ||U*LU−lI||≤4e by expanding the two factors. Inject UρU* with ρ=(I+θ₁X+θ₂Y)/2. Truncate U in time to a bounded interval with omitted operator norm ≤e/2 and polar normalize to an isometry P. Such an interval exists by square integrability, or use the sum of squared spectral derivative norms divided by squared half-width for a tail bound. Then ||P−U||≤e. All choices are independent of F. The time separation and aperture may be very large.

## SC2724C · PROVED · Single-sector conditioning
Write C=P*FP, A=P*LU, d=tr(U*LUρ), R=AρA*/d. We have ||C−bI||≤6e, ||A−lI||≤5e and |d−l|≤4e. In trace norm

    ||R−lρ||₁ ≤ (10le+25e²+4le)/(l−4e) ≤26e.

The single-occupation block is S=C+R−pI where p=det C+tr(adj(C)R) by [MP2718C](../phase-2718-matched-packets/LAW.md), applied before averaging with acceptance weights. At ideal scalar compression p=b²+bl=b, S=lρ. The determinant changes by ≤12e by expanding its two columns between contractions. The adjugate changes in operator norm by ≤6e (in dimension two it swaps the eigenvalues of a Hermitian difference). Since tr R≤l+26e<1, |p−b|≤44e. Hence ||S−lρ||₁≤126e and success probability q=tr S≥0.4−126e>0.399. The conditional qubit satisfies

    ||S/q−ρ||₁ ≤252e/q < r=1/15000.

In particular the planar bias norm and the longitudinal mean magnitude are each ≤r by Pauli duality. The flag is total occupation, not a measurement of which orbital is filled.

## SC2724D · PROVED · Paid yield
Use the first 38000 successful flags or report zero if insufficient. The count is binomial, and conditional on any flag pattern the retained copies have the same product law. The failure probability is at most exp(−2N(0.399−0.38)²)<2⁻⁷². Indeed the centered Bernoulli log moment generating function has second derivative a tilted variance ≤1/4, hence is ≤t²/8. Apply exponential Markov to the lower tail with t=4(0.399−0.38). Unused and failed flags are charged.

## SC2724E · PROVED · Bounded collective blocks
Split successes into 38 independent blocks of n=1000. Apply the [Gaussian pointer](../phase-2721-thermal-carrier/LAW.md) to summed X with variance αn, α=1/10, then read summed Y and correct by exp(1/(2αn)). Average both sample means over blocks and project to the square. Before projection the means equal the conditional planar coordinates. First block variance scaled by n is ≤1+α. For the second readout the common rotation gives conditional mean y cos(2u) ± z sin(2u) before correction, u normal with variance 1/(4αn). Here |y|≤0.15+r and |z|≤r. The conditional single-copy variance is ≤1. Sine and cosine have zero covariance and the bounds sin²(2u)≤4u² and (1−cos(2u))²≤4u⁴ give scaled variance ≤

    V=[1+r²/α+3(0.15+r)²/(4α²n)]/(1−1/(αn)).

Thus the unconditional scaled risk is at most

    N(1+α+V)/38000 + Nr² + N·2(0.15)²·2⁻⁷² < 5.56.

## SC2724F · PROVED · Separate minimax benchmark
Restrict the nuisance to F=0.6 on the band and disclose it. The comparison flag in EE2722B has informative weight 0.4 with scalar blocking. By BE2723D–E with zero barycenter, the scaled separate minimax risk is at least

    4/[0.4/(1−2a²)+20/(Na²)] > 9.35,   a=0.15.

This allows arbitrary adaptive measurements and biased estimation. The comparison is between worst risks, not pointwise dominance for every F. If restricting to a thermal-only class one must check the least favorable member separately. The result removes precision level calibration at this finite budget, not the coarse mean and smoothness assumptions. Flag readout, long delays and memory are ideal resources. The effect need not be caused by the sea.

## SC2724G · NUMERICAL · Control
[Rational certificate](checks/) tests scalar margins. B–F DERIVED. Priority open.

### SC2724F supplement · PROVED · Thermal subfamily check
For any restricted class containing a thermal member with 0.59≤F≤0.60 on the band, the same comparison uses informative weight 0.41 and barycenter norm ≤0.005/0.4=1/80 (subtract scalar 0.405 from compressed blocking). BE2723D gives the lower bound with 0.4 replaced by 0.41·81/79, still above 8.88. Such members exist for a sufficiently permissive K: center the logistic curve at occupation 0.595 at the band midpoint and choose T with 1/(4T)≤K and band width divided by 8T ≤0.005. The receiver does not need that member identified.
