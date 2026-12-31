# Trace coupling and conditional phase calibration
## Record check
[Design](DESIGN.md), [screen](bibliography/), [matrix converse](../phase-2170-matrix-converse/LAW.md), [prefix constraints and axial weights](../phase-2169-free-tensors/LAW.md), [exchange standard](../phase-2167-exchange-standard/LAW.md). Tuning exploratory. Independent priority open.

## CG2171A · CONDITIONAL · Scope
Keep MC2170A with N=40000 signal electrons, independent pairs, q=.99e, e=.98, radius R=.15 and the same two instruments with incomplete pairs erased. Restore the ES2167 range .65≤κ≤.68, p in [.47,.53] and |δ|≤.2. The tensor is fixed across the marginal ball. The separable reader may know its tensor, use every pair for tetrahedral readout and even see the occupations at the lower-bound submodel p=.5, δ=0. The paired reader pays for its calibration. Both require trusted measurements and the assumed loading and source resources. Risk is N times expected squared Bloch error.

## CG2171B · PROVED · One tensor constrains both sectors
Write τ=tr T. For matched occupations the four denominators sum to 4+4τ/3. For mixed occupations each denominator has form 1+uᵀTv where the unit directions satisfy u·v=−1/3. Since a separable tensor is a convex combination of unit-ball outer products, for any x≥0

    1+uᵀTv ≥ 1−‖uvᵀ+xI‖op−xτ
             = 1/2−√(1−4x/3+4x²)/2−xτ.

Indeed in the span of u,v the squared singular values have sum 1−2x/3+2x² and product x²(x−1/3)². Their larger square root is (1+√(1−4x/3+4x²))/2, which dominates the orthogonal value x. At every x this is a valid lower bound. No optimizer is required.

## CG2171C · PROVED · Continuous cover
Partition [−1,1] into ten closed slabs of width .05 starting at −1 and a last slab [−.5,1], allowing endpoint overlap. The trace range follows from separability. On slab i starting at −1+i/20, i=0,...,10, raise the fourth matched prefix bound in MC2170E to (8000+200i)/3000. For the first ten slabs use the upper endpoint in CG2171B and maximize the certified lower values at x=k/50, k=1,...,150, also keeping .173. On the last use .173 alone. Call the resulting floor h. For mixed denominators use the ordered list

    h, max(h,2/3−h), 5/3 minus the first two, 8/3 minus the first three.

The replay checks that the successive remainders are nondecreasing. The second prefix follows from both the common floor and FT2169B. The other two follow directly from FT2169B. Thus the convex decreasing reciprocal argument of FT2169C applies on each slab. Substitute its mixed upper average in the MC2170 matrix certificate without changing the prior radius .12 or the full physical radius .15. No assumption of diagonal alignment is made.

## CG2171D · PROVED · Conditional calibration
Use m=2200 exchange pairs. Let K count opposite click flags, with probability d=2ep(1−ep) per pair. Conditional on all flags, each discordant ordered outcome Z=B(C₂−C₁)H has mean

    q² κ (1−p)/(1−ep) sin δ

and second moment q²(1+κ)/2. Indeed the clicked site is occupied, the unclicked one vacant with probability (1−p)/(1−ep). The sign convention of ES2167C makes both orders agree. Conditional independence follows from independent pairs.

Estimate p by total clicks divided by 2me and clip to [.47,.53]. Let c=.665e. Set the imaginary part of the transfer estimate to p̂² times the mean of the K ordered outcomes divided by q²c, using zero for K=0. Set the real part to G=.498. The true transfer γ=(1−p)²+p² exp(iδ) has real part in [G−.0038,G+.0038] by cos δ≥.98. The fixed real approximation is a deliberate finite bias.

## CG2171E · PROVED · Cost of random sample size
Write l=.47, u=.53, d₀=min over the two endpoints of 2ep(1−ep). By concavity d≥d₀. Put D=max |κ(1−p)/[(1−ep)c]−1| over the rectangle. Monotonicity puts its extreme ratios at opposite corners. On K>0 the conditional imaginary bias is bounded by .2(2u|p̂−p|+u²D). Its root mean square multiplied by √m is at most

    B₀=.2[2u/√(8e²)+u²D√m].

The pilot noise is centered conditional on all flags, hence orthogonal to that bias even though p̂ uses those flags. For integers k≥1,

    1/k ≤ 1/(k+1)+3/[(k+1)(k+2)].

For binomial K the expectations of the two reciprocal factors are at most 1/[(m+1)d] and 1/[(m+1)(m+2)d²], by shifting the binomial coefficients one and two places. Thus m times mean squared transfer error is at most

    V=u⁴(1+.68)(1+3/(md₀))/(2q²c²d₀)
      + B₀² + m(.0038)² + m(1−d₀)^50.

The final term covers K=0 by m≥50 and imaginary error ≤1. This estimate needs no independence between the click count and phase estimate.

## CG2171F · PROVED · Paid reconstruction
Retain the ES2167 transverse and FT2169E axial estimators on the other 17800 pairs, using the new transfer estimate. Its modulus is at least G. With A from FT2169E and T₀ from ES2167E at the original endpoints, independent calibration and data imply the uniform bound

    2N(A+2T₀/G²)/[(N−2m)q²] + NR² V/(mG²) + NR²(.0018)².

The first term prices conditional variance and the other terms bound squared transverse and axial bias before projection. The schedule uses at most 80000 electrons with spectators and 189000 terminal and exchange gates. Loading and preparation are assumed. Neither fixed-bias approximation is an asymptotic consistency claim.

## CG2171G · NUMERICAL · Decision
[Exact replay](checks/control.py), [output](experiments/control.txt). Each slab uses the MC2170D three pairings, rounded-up positive coefficients and continuous closed-box subdivision. The first eleven rows count visited boxes in increasing trace order. Integer cross-products certify the strict lower bound 5.78 throughout. Roots rounded upward at 10⁻¹⁵ give V below .386789 and paired risk below 5.714439. The guaranteed relative reduction exceeds 1.1342 percent under free allocation inside the menu. The two bounds are not exact optima.

## CG2171H · OPEN · Boundary
The strength interval is restored. Unknown tensor shape on the constructive side, state-dependent separable correlations, loss of the ordered flags, extra axes and hardware mismatch can change the experiment. Next test whether anisotropy of the paired source can imitate the signed phase and destroy the gap. The result does not exclude unrestricted classical simulators or establish a universal uncertainty principle.
