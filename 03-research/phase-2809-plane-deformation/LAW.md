# A strict separation at fixed input coupling
## Record check
[Screen](bibliography/), [sine minimax obstruction](../phase-2808-sine-allocation/LAW.md), [storage](../phase-2804-lorentzian-bank/LAW.md), [profile bounds](../phase-2792-clamped-plane/LAW.md), [thermal law](../phase-2772-thermal-retention/LAW.md), [paid calibration](../phase-2778-paid-visibility/LAW.md). Reopen 2808-7. Columns, carrier, allocation and raised denominator floor selected after exploration. An early variance allowance used one thermal cost, replaced here by twice the refined cost. Trial ceilings .06934 for single mass and .002016 for risk did not certify.

## PD2809A · CONDITIONAL · Resources
Use PV2778A's static affine family for 0≤θ≤.01 with SG2777B source, exact independent trials, 43000 targets, 23500 standards per sign at L=.8 and 10000 monitors. Take LB2804's blank bank, b_port=3.5, η=.8, angular carrier 11.5, γ=3b_port²/2, 65-unit clock and ideal terminal contraction. Compare to the larger adaptive sine class SA2808A, using the same port cap, aperture, informative budget and monitor reserve. This comparison prices neither the terminal unitary nor switching outside the clock.

## PD2809B · NUMERICAL · Plane
The [replay](checks/control.py) defines the two raw columns exactly by the integer rows raw divided by 10¹⁰ in the CL2792B basis e_j+e_{j+2}. Use their positive Gram inverse square root for normalization. Exploration used graphs over two carrier-shifted sines into harmonics 3–12, projecting gradient updates onto contractions after scaling graph entries by the square root of (46.89−π²i²)/(π²j²−46.89) for base i and higher j. This scaling directly compares the excess derivative form on the graph. Rounded Legendre conversion defines a separate polynomial witness. Only this final witness enters the proof.

The replay checks positive definiteness of the LB2804E slack by principal minors. These Dirichlet columns need no derivative endpoint condition for LB2804C. The CL2792F Gram and coefficient bounds hold, so the same degree-70 integration error below 10⁻⁹ on squared contrast and single mass applies. In particular .0633<d<.0634 for sharp unattenuated contrast. Midpoint plane information is approximately .037386. No optimization claim is needed.

## PD2809C · PROVED · Uniform ternary law
Use the PV2778B signed circular count, assigning zero on failure. Reflection swaps the endpoints, hence for command u the probability of nonzero output is common p and mean is a(z+vu). Here a includes acceptance, transmission and compressed contrast. By [SG2777E](../phase-2777-source-geometry/LAW.md) with its w,s,r, acceptance is at least 1−w and the contrast moves by at most r. For the TR2772B sea term improve the exponential integral by using f(t)≤exp(−t)−exp(−2t)+exp(−3t) for t≥0. Its first moment is bounded by 31/36. Thus the compressed covariance changes in operator norm by at most cost=.8((31/36)4πθ²/√6+2s). TR2772C bounds the single-event probability change by twice cost. Include w<.00001 on the lower side for rejection. The [checks](experiments/control.txt) give

    .067<p<P=.06937,   a<.051,    β=av≥b=.04048.

## PD2809D · PROVED · Clipping covariance
Pair the positive pilot count X with the negated negative pilot count Y. They are independent ternaries with means μ,ν, common nonzero mass p. Thus |μ−ν|≤2·.051·.16 and 0≤μ+ν≤2·.051L. For m=47000 set A=Σ(X−Y)/m and S=Σ(X+Y)/(mL) over m/2 pairs. Use B=max(b+δ,S), δ=.00067.

Let H be the sum of the other m−2 signed pilot variables. Its maximal atom is below ε=.013. Indeed each characteristic function has squared modulus at most 1−2p(1−p)(1−cos t) by expanding independent differences. Fourier inversion, 1−cos t≥2t²/π² on [−π,π] and Gaussian integration give the bound √π/(2√(.12(m−2))) since 2p(1−p)>.12. Consequently f(j)=E max(mL(b+δ),H+j) has increments in [0,1] and second differences at most ε: the discrete second difference of a hinge is triangular with weights summing to one on integer shifts.

Expanding the nine outcomes gives

    E[(X−Y)f(X+Y)] = (μ−ν)[p f(0)+(1−p)(f(1)+f(−1))/2].

Subtract (μ−ν)E f(X+Y). Relative to the affine interpolant through 0 and 1 the two bracket expectations have nonnegative remainders at most ε(1−p)/2 and ε E[(X+Y)(X+Y−1)]/2 respectively by summing second differences. The latter moment is 2p+2μν−μ−ν<2. Thus the difference of remainders costs at most ε. The affine part costs at most μ+ν. Summing over pairs yields

    |Cov(A,B)| ≤ |μ−ν|(μ+ν+ε)/(2mL).

## PD2809E · PROVED · Estimator
Clip (T−A)/B to [−R,R], R=.35, with T the target mean. Since β≥b, (B−β)²≤(S−β)²+δ² pointwise. A is unbiased for az and T independent of both pilot summaries. Var A=L² Var S=(p−(μ²+ν²)/2)/m≤(P−b²L²)/m. Expand the squared residual before division and use B≥b+δ. This gives uniform risk at most

    [P/n+(1+R²/L²)(P−b²L²)/m+2R|Cov(A,B)|+R²δ²]/(b+δ)².

The [rational calculation](experiments/control.txt) bounds this by .002016449. Both the denominator floor and conditional smoothing across pilots matter for this certificate.

## PD2809F · NUMERICAL · Finite transfer
LB2804F with N=10⁴² bounds the combined row error by 10⁻¹⁵ using a_bank=γ/2<10. The finite receiver uses 2N+1 slots, normalized peak 11.5+πN/65 and no internal slew. For each accepted endpoint the output covariance changes in norm by at most twice the row error by contraction. TR2772C therefore gives trace distance at most four times that error. Mixtures, rejection and classical readout preserve the bound. Coupling independent trials costs at most 100000 times this distance in total variation. Loss is bounded by .7², so adding 10⁻⁹ suffices. This cutoff is only a sufficient price.

## PD2809G · PROVED · Decision
Within A the finite witness guarantees risk below .002017 at all stated temperatures, whereas SA2808F excludes .0020281 even for adaptive collective analysis of exact common-carrier sine pairs on the sharp member. Thus changing the plane strictly improves the minimax comparison at fixed input coupling. This also clears the numerical target .002028031. The separation is small. Neither realistic bandwidth nor the macroscopic Pillar IV criterion follows. OPEN — replace the crude cutoff by a certified reduced storage realization, preserving the finite-risk margin.
