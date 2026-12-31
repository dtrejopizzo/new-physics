# CLOSED · A fixed delay turns exchange into a phase measurement

## Record check

[423-1](../phase-423-train-blindness/FINAL-MEMO.md) reopens with different occupied bandwidth and slot period. [Search](bibliography/). Priority OPEN. The finite-bin construction, rational-function criterion and three-band rate followed the initial coincidence identity. All claims below concern the ideal specified source and observation law.

## EXI1 · PROVED · Orthogonal slots without integer timing

Use dimensionless energy e=E/Δ, time u=t/T and T=2πℏ/Δ. Take n disjoint positive-energy rectangular bands [e₀+k,e₀+k+β] of width 0<β<1, unit spacing, normalized flat amplitude. A delay dT multiplies the amplitude by exp(2πide). For the two translated n-dimensional spaces to be orthogonal it is necessary and sufficient that βd be a nonzero integer, by integrating this multiplier separately on each band. Thus changing spacing alone at β=1/2 forces d even and preserves TBL1. This obstruction also applies pairwise to arbitrary sets of such orthogonal translates.

Instead take d>1 and β=1/d. Prepare the EXT1 wedge image of ρ⊗ρ in slots 0,d, with ρ any band density. A fixed common ramp can be absorbed in ρ. Use fresh independent pairs with a stable phase reference. The one-particle scattering before detection is an energy-independent balanced split with vacuum auxiliary input. Measure energy on one arm and time on the other. Keep only cross-arm coincidences and a null otherwise. No particle labels are needed. This costs two prepared electrons per attempt. Calibration of widths, relative delay, clock, splitter and detection efficiencies is assumed. Orthogonality holds in the full continuum despite temporal overlap.

## EXI2 · PROVED · What a coincidence measures

Write F(u)=√β sinc(πβu) exp(−2πi(e₀+β/2)u), z=exp(2πiu), ω=exp(2πid), p_k=ρ_kk,

    P(u)=Σ_lm ρ_lm z^(m−l),     R_k(z)=Σ_l ρ_kl z^l,
    D(u)=|F(u)|²P(u)+|F(u−d)|²P(u−d),
    H_k(z)=R_k(z) conjugate(R_k(z/ω))     on the unit circle.

For e in band k the cross-arm joint density per attempted pair is

    [ p_k D(u) − 2 Re{exp(−2πide) conjugate(F(u)) F(u−d) H_k(z)} ] / (4β).

Indeed for independent pure components a,b the amplitude before the split factors is the determinant with rows energy and time, columns a and delayed b. Squaring gives the two diagonal terms above after averaging. In the cross term averaging a_k conjugate(a_l) gives ρ_kl, and averaging b_m conjugate(b_k) gives ρ_mk, with the delayed time factor ω^m. The balanced split gives probability factor 1/4 per assignment in the determinant formula, since the two orderings cancel wedge normalization. Integrating over energy removes the cross term by βd=1. Total split probability is 1/2 since both slot densities integrate to one. Fixed independent efficiencies simply multiply coincidence density by their product.

Divide each energy band into three equal cells. The cell integrals of the exponential have the same nonzero modulus and phases spaced by 2π/3. Their sum and complex first discrete harmonic recover the constant term and both quadratures of the interference term for each time bin. In particular the sum over bands recovers the D integrals. Time bins can lie entirely in (0,1), where conjugate(F(u))F(u−d) has fixed phase and strictly positive modulus.

**Finite-bin lemma.** There exist 2n−1 disjoint positive-width time intervals in (0,1) that suffice. First the linear map from real trigonometric polynomials P of degree ≤n−1 to D on that interval is injective. If D vanishes there then

    (u−d)² P(u) + u² P(u−d) = 0

after canceling the common sine square. This real analytic identity extends to all u. Replace u by u+j for every integer j and use periodicity. The resulting polynomial in u+j vanishes identically, so its constant coefficient d²P(u) vanishes. Therefore evaluations span the dual of this real space. Pick a basis of evaluations and small disjoint intervals around those points. By continuity the normalized integrals retain full rank. This is an existence construction, with no lower bound on conditioning or timing resolution.

For those same intervals, integration of H against the fixed-phase weight is injective on complex Laurent polynomials of degree ≤n−1 in both directions. After removing the phase, each real and imaginary part with zero weighted integrals must vanish somewhere in each interval. A nonzero trigonometric polynomial of this degree has at most 2n−2 zeros in a period by multiplication by z^(n−1). Thus every H is determined. Summing the recovered DC values per band and dividing by the corresponding total recovers p_k, since D is nonnegative and cannot vanish on an interval for trace one. The denominator is uniformly positive by compactness. This uses only 3n(2n−1) coincidence letters and one null.

## EXI3 · PROVED · A sufficient condition in every finite dimension

If the multiplicative order of ω² is at least n (including infinite order), the record determines ρ. For two nonzero row polynomials yielding the same H, let L be their rational ratio and set L*(z)=conjugate(L(1/conjugate(z))). Equality implies L(z)L*(z/ω)=1 as a rational identity by continuation from the circle away from zeros. Applying the star involution gives L*(z)L(z/ω)=1. Hence L(z)=L(z/ω²). For a generic nonzero point where L is finite, at least n distinct points have that value. A nonconstant ratio of polynomials of degrees ≤n−1 cannot do so. The constant has modulus one. The known diagonal coefficient p_k>0 fixes its phase. When p_k=0 the whole row vanishes by positivity. Thus no nonzero-coherence assumption is needed. For instance d=2+1/(2n) works. Necessity of this order condition is not claimed.

## EXI4 · PROVED · Explicit three-band inversion and rate

For n=3 choose d=9/4, β=4/9, ω=i. This example uses a stronger low-dimensional argument since ω² has order two. For row r of ρ write A=r₁ conjugate(r₀), B=r₂ conjugate(r₁). The Laurent coefficients of H obey

    H₁=A+iB,    i conjugate(H₋₁)=A−iB,    H₂=r₂ conjugate(r₀).

Thus every off-diagonal row product is available. Choose a row with p_k≥1/3. Divide the products involving k by p_k and conjugate as needed to recover that row. Hermiticity supplies its column. The missing outer coherence is available from harmonic two of P if k=1. Otherwise subtract the known nearest-neighbor coherence from harmonic one. All populations are already known. The [exact fixtures](checks/) give scaled H₁ values 0 and 2+2i for row zero of the formerly blind pair with rows multiplied by four, so even this pair separates. The fixtures do not evaluate the finite-bin integrals.

For each fixed full-rank interval choice and fixed positive efficiencies the inverse on the probability image is globally Lipschitz. Indeed the preceding integral inversions are bounded linear maps in finite dimension and the population denominator has a positive minimum. For nearby images with population differences <1/6 use the same maximal row of the first state in both inversions, with denominators ≥1/6. All numerators are bounded on the compact image. For larger population differences use the density diameter and the Lipschitz population estimate. Denote any resulting inverse constant by L₀ in Euclidean to Hilbert–Schmidt norms.

With M independent pairs project empirical frequencies onto the compact probability image by nearest Euclidean distance and invert. The fitted image is within twice the empirical error of truth. Summed empirical variances are ≤1/M, giving squared risk ≤4L₀²/M including for orbit loss. Conversely take diagonal populations (1/2,1/2,0) and (1/2+h,1/2−h,0), h=1/(8√M). Even revealing all 2M independent band labels dominates the experiment by classical simulation of the conditional wedge records. The likelihood ratio second moment under the first law is (1+4h²)^(2M)≤exp(1/8), hence TV≤√(exp(1/8)−1)/2 by Cauchy. The orbit distance squared is 2h². Testing by the nearer estimate costs at least one quarter that distance squared on a mistake, with average mistake probability ≥(1−TV)/2. This proves the matching order 1/M. No useful numerical value of L₀ or practical shot budget follows yet.

## OPEN

Can explicit intervals and a calibrated nuisance model yield a useful bound at 50000 pairs? Repeated isolated pairs and unmodified mixed-arm detection are different resources from a continuous train with unknown slot drifts. No superiority over SPD3 or claim of priority follows.
