# All translates of the binary response
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DR1885B](../phase-1885-direct-response/LAW.md), [SM1884B](../phase-1884-single-model/LAW.md), [Fourier calculation](../phase-1864-modular-escape/FILTER.md). Revisit the sharpness question after 1885-2 by imposing all translates and retaining the raw contrast cap. No change to its finite-error estimate.

## OD1886A · PROVED · Necessary orbit constraint
Keep the strict binary regime of SM1884A at fixed parameters and let ε tend to zero. Put A=m−L>U>0, K(t)=sech(πt), G the centered Gaussian density of variance 2w, w>0. Define

    V = max { ∫G f : f real, ||f||∞ ≤ A, ||K*f||∞ ≤ U }.

Then limsup m(w) ≤ (M+V)/2. Along a subsequence realizing the limsup take asymptotically optimal raw decision differences X before smoothing. Write f_i(t)=(ω₊−ω₋)(α_t X) and g_i(t)=−U(ψ₊−ψ₋)(α_t X). The first is bounded by A since the raw best mass is m and labels can be exchanged. The second is bounded by U. Take simultaneous weak star subsequential limits f,g in bounded balls of L∞(R) using separability of L¹. Optimality passes against G.

Apply the binary identity and (2) to each translate of the Gaussian average of X. As in DR1885B the error is at most 2(D₂+U D₃ R)ε uniformly in translation. Thus G*f=H*g where H(t)=G(t) exp(1/(16w)) cos(t/(4w)). Its Fourier multiplier is exp(−wξ²) cosh(ξ/2), so K*H=G. Convolving by K gives G*(K*f−g)=0. Fourier division on compactly supported smooth tests gives g=K*f almost everywhere, without unbounded global inversion. This argument uses only normal orbit evaluations and applies also with type III input whenever the star hypotheses hold.

## OD1886B · PROVED · Exact scalar dual
For finite real signed Borel measures μ on the line,

    V = min { U ||μ||TV + A ||G−K*μ||₁ }.

The primal maximum exists by weak star compactness since each translated constraint is weak star closed. Integration against μ gives weak duality. To see equality, fix c>V. On the compact raw ball no f satisfies ∫G f≥c and all the signed point constraints. Already finitely many constraints fail jointly by compactness. Separate the compact convex image (∫G f, signed samples of K*f) from the closed orthant [c,∞) × (−∞,U]^N strictly in Euclidean space. The separating functional maximizing on the image has nonnegative first coefficient and nonpositive sample coefficients by unboundedness of the orthant. Its first coefficient is positive by testing zero. Normalize it to one. The negated sample coefficients on the corresponding signed atoms give dual cost below c by maximizing over the raw ball. Let c decrease to V. A minimizing sequence is TV bounded since U>0. Take a weak star limit against C₀. The TV term is lower semicontinuous and so is the residual norm by Fatou since K vanishes at infinity and each convolution value converges. This proves attainment.

## OD1886C · PROVED · Strict separation and extremal structure
One has

    U < V < min(A, U ||H||₁) ≤ min(A, U J).

The constant U is feasible. Equality at A forces f=A almost everywhere by strict positivity of G, impossible. Testing μ=H dt costs U||H||₁. Equality would require the continuous function K*f to equal U sign H almost everywhere, impossible across a cosine sign change. Schwarz gives the J bound as in 1885.

For any dual minimizer the residual G−K*μ cannot vanish identically since Fourier uniqueness would force μ=H dt. The residual is analytic in |Im t|<1/2 by uniform boundedness of the translated sech kernel on smaller strips and finiteness of μ. Thus it vanishes only on a discrete real set. Equality in the dual forces every optimizer f to equal A times its sign almost everywhere. This proves uniqueness, evenness by reflection and strict improvement over the constant U.

Furthermore μ is supported where |K*f|=U by equality in the other dual term. This contact set is discrete since K*f is analytic in the same strip (integrable exponential tails locally uniformly) and cannot be constant ±U by Fourier injectivity of K and the sign property. Thus μ is atomic. It cannot have finite support. For a nonzero finite sum of translates, K*μ has an eventually fixed nonzero sign at positive infinity by the convergent expansion in exp(−πt), whose coefficients cannot all vanish by injectivity. It dominates G there. For μ=0 the residual is positive everywhere. Either case makes f eventually constant ±A, forcing K*f to tend to that value by dominated convergence. This violates U<A. The same tail argument forces infinitely many sign changes of f in each direction.

## Scope
The relaxed value is strictly below even the absolute-kernel bound at every fixed width. At the 1885 control the limiting normalized loss is therefore strictly greater than (3−√(17/8))/10. No numerical size for the extra strict gap is claimed. Scalar attainment does not construct faithful normal stars. Whether the unique sign profile can occur as a weak limit of actual near-optimal classifier orbits remains OPEN.
