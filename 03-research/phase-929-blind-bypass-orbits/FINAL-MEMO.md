# CLOSED · What calibration can learn without a noise law

## Record check

[928 BHTX1–3](../phase-928-bypass-harmonic-identifiability/) handles a known law, [427](../phase-427-drift-identification/) another latent drift experiment. Here even a family consisting entirely of individually successful laws can fail. [Search](bibliography/), [finite controls](checks/orbits.py), [receipt](experiments/orbits.txt). No priority clearance.

## BBOR1 · PROVED · Criterion

Keep [927](../phase-927-paid-transfer-tomography/)'s transfer promise, source risk, independent data and calibrated operations, and 928's fixed b slots with exactly one total electron per pilot. Only bypass phase laws change. For each possible law retain its finite table x_e=E exp(−i e·φ), e in {−1,0,1}^b. The nonempty known table family K is compact. Two experiments:

* Fixed: an unknown table is used for all independent blocks. Put F=K.
* Varying: each independent block has an unlabelled table in K, sequence fixed before private settings are drawn. Put F=conv K.

The convex hull is compact: in real dimension n a combination of more than n+1 points can be shortened by varying weights along an affine dependence until one vanishes, hence the hull is a continuous image of a compact set. Grant offline fits over F, equivalently arbitrarily fine public finite nets. No access to a realized phase. Write (D_θ x)_e=exp(i h_e θ)x_e with h_e=Σ e_j. Define

    W_F(t)=max { |1−exp(2iθ)| : x,y in F, ||x−D_θ y||∞ ≤ t }.

For the design sequence d of 927 the following hold.

1. Uniform source consistency is possible iff W_F(0)=0.
2. Uniform O(1/d) risk with exp(O(d log(d+1))) pilot calls holds iff for some C>0,

       W_F(exp(−C d log(d+1))) = O(1/d).

The universal quantifier on d is for all sufficiently large integers. The model size stays linear in d and the total sample requirement is exp(O(d² log(d+1))) as in 927. The criterion permits the constants in the pilot exponent to change. It does not identify a sharp leading constant. A singleton reduces qualitatively to 928 since the stabilizer must act trivially on pairs.

## BBOR2 · PROVED · Upper direction

Fix 0<t<1. Learn the transfer up to exp(iβ) by BHTX2. The output-only pilot statistics used there ignore the bypass so remain valid even for varying laws. Ask for projective accuracy sufficient both for PTTX2 and for relative error O_b(t) at a selected bright coordinate z. The public lower bound l on |z| is exp(−O(d log(d+1))) by BHTX2. Specifically fit the weighted vector to accuracy ≤c_b t l with c_b sufficiently small, in addition to the original requirement, by fitting products to quadratic precision. This costs exp(O_b(d log(d+1))) times a fixed power of 1/t with failure ≤1/d.

Using disjoint fresh blocks, draw one uniform index e among all 3^b possibilities privately per block. Compute the product score of BHTX3 at z and multiply by 3^b for that coordinate, recording zero for all others. Conditional on the preliminary record, its expected value in block j is

    x_(j,e) z^(Σ positive e_i) conjugate(z)^(Σ negative |e_i|),

where the last sum is over negative entries only. Average over blocks. All coordinates refer to the same average table x in F because of random assignment. Divide by the same monomial at fitted z'≈exp(iβ)z. The resulting mean differs from D_(−β)x by at most t/4 for small enough c_b: each inverse factor after extracting phase differs from one by at most 2c_b t, so products cost at most (1+2c_b t)^b−1. The normalized scores are bounded by poly_b(d)(2/l)^b. By independence, variance and a union bound, exp(O_b(d log(d+1))) times poly_b(1/t) calls give sup error ≤t/2 from D_(−β)x with failure at most 1/d. All unused slots count.

Fit D_γ y with y in F by minimum sup distance. The true table is feasible, hence ||x−D_(β+γ)y||∞≤t. Multiply the fitted transfer by exp(iγ). Its remaining unknown phase is β+γ, costing at most M W_F(t)/2 by SPRX1. All nonscalar fitting errors were controlled by PTTX2 before this correction. The risk is O(1/d+W_F(t)). Compactness gives W_F(t)→W_F(0) as t decreases to zero by subsequence extraction. Taking t=exp(−C d log(d+1)) proves both upper directions. Approximate fits use smaller preliminary errors to reserve slack.

## BBOR3 · PROVED · Converse for adaptive experiments

Compare (T,x) with (exp(iθ)T,y) and rotate the second source oppositely as in BHTX1. Data calls are identical. For a complete block with any fixed incoming memory and intervening adaptive operations, the conditional final density including all records is a trigonometric polynomial in the phases supported on the ternary cube, by the one-electron rule of 928. Its operator Fourier coefficients have trace norm ≤1: integrate a density times a unit complex scalar against uniform phases. This argument uses a normalized channel retaining all outcomes, never normalization by selected branch probabilities. The second experiment is the same polynomial with phases shifted by −θ. Therefore the output half trace distance of the averaged blocks is at most 3^b t/2 for a feasible triple in BBOR1, uniformly over ancillas. With P pilot calls there are at most P used blocks. Here slots are used in chronological blocks as in 928, padding a partial final block. Telescoping and contraction bound the final distance by P 3^b t/2. Independent mixtures realizing any x,y in conv K are legitimate lower-bound priors on fixed sequences in the varying model. Averaging over those priors gives the corresponding block processes, so the bound applies to worst sequence risk as well.

Using the vacuum/pair witnesses of 928 with weight p gives minimax risk at least

    √(p(1−p)) W_F(t) (1−P 3^b t/2)₊ / 2.

At zero this proves the obstruction. For a pilot budget bounded by exp(C₀ d log(d+1)), choose C>C₀ in the criterion. The parenthesis tends to one. Thus adaptive measurements cannot evade the claimed necessity.

## BBOR4 · PROVED · Two failures of pointwise reasoning

For b=1 write x for the first moment, since the other coordinates are 1 and its conjugate. Every disk point is realizable by mixing opposite phases. Take K={1,i/2}. Fixed-law orientation is uniformly stable: for t<1/2 only equal radii can match and W_K(t)≤4t. Both known laws have gcd one. With unlabelled variation the convex hull contains x=2/5+3i/10 and y=i/2. They have the same modulus and x/y=3/5−4i/5. Hence W_F(0)≥8/5. A nonzero risk floor follows without any single-block law having a vanishing first moment.

For a fixed unknown law let K be the curve x(s)=(1/2+exp(−1/s²))exp(is), 0≤s≤1/2, continuously extended at zero. Radius is strictly increasing so W_K(0)=0. At tolerance t=exp(−1/s²), comparing x(s) with the rotation of x(0) gives W_K(t)≥2 sin s. Thus even uniform consistency and first-moment magnitude at least one half do not ensure the 927 budget. In fact the logarithm of the pilot count for risk O(1/d) has order d². For necessity take s=A/d with A a sufficiently large constant for the target risk in BBOR3. For sufficiency let f(s)=exp(−1/s²), f(0)=0. Its derivative is increasing on the given interval by differentiation. Hence |f(s)−f(r)|≥f(|s−r|). Feasibility implies |s−r|≤1/√log(1/t) for small t. Removing the radii leaves angular chord error at most 4t by normalization, so W_K(t)≤2|s−r|+8t. Apply BBOR2 with t=exp(−d²). This larger cost still fits exp(O(d² log(d+1))) total trials. The curve is a mathematical stress test, not a measured detector law.

Next ask which minimal independent physical calibration observations remove the convex-hull ambiguity without presupposing the bypass phase.

## BBOR5 · PROVED · Single-slot geometry (post-analysis refinement)

For b=1 in the varying model, consistency holds exactly when the compact convex set F of first moments excludes zero and is either a point or a segment on which modulus is injective. Indeed zero allows every rotation. Two different equal-modulus points permit a nontrivial pair rotation unless antipodal, in which case their midpoint is zero. Any convex set with three noncollinear points contains an open disk and hence distinct points at the same radius. The surviving alternatives satisfy the zero-modulus test directly.

Moreover these alternatives always preserve the 927 calibration order. For a segment the closest point on its supporting line to zero lies outside the relative interior by injectivity. Measure coordinates along the line from this closest point, choosing the sign to make them nonnegative. For feasible x,y their squared radii differ by at most 2t, so their separation is ≤√(2t) by the difference of squares. Then |1−exp(iθ)|≤(t+√(2t))/min_F |x|. Doubling the angle costs at most a factor two. The point case is immediate. Thus in this case there is no intermediate regime of consistency with worse logarithmic pilot order.
