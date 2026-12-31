# Sharp cost from preparation to a shared classical record

## Record check

[Design](DESIGN.md), [domain](DOMAIN.md), [hybrid identity](HYBRID.md), [1768](../phase-1768-canonical-envelope/FINAL-MEMO.md), [1769](../phase-1769-gaussian-access/FINAL-MEMO.md), [1073](../phase-1073-modular-stability/FINAL-MEMO.md), [screen](bibliography/). Reopen the preparation comparison with entropy curvature as the initial budget. Phase 1768 optimizes pointer error alone. The signed spectral reduction, two-mode attainment and numerical example arose during analysis. Priority OPEN.

## EC1828N · PROVED · Signed modular spectrum

Fix two centered symmetric score columns x,y of finite curvature in the real space H₀ of [H](HYBRID.md) at a faithful normal state. Conversely any such centered vectors define normal velocities by real pairing on self-adjoints and complex linear extension (limits in predual norm of symmetrized bounded columns). Put

    W=||x||²+||y||²>0,   c=2 Im⟨x,y⟩/W ≥ 0,

reversing y if needed. K is the sum of their least entropy curvatures and F the supremal shared classical Fisher trace. These definitions concern fixed tangent units. Rescaling an axis changes the objective.

Set D=Δ, B=−i(1−D)/(1+D) by bounded functional calculus. B maps H₀ to itself by Tomita reflection and is real skew-adjoint. On H₀,

    (x,By)_real = Im⟨x,y⟩.

Indeed the real pairing equals half the real form pairing with 1+D by E. The imaginary part of ⟨√D x,√D y⟩ is the negative of that of ⟨x,y⟩. Hence on the doubled real space T(x,y)=(By,−Bx) is a self-adjoint contraction. Its spectral probability ν in the normalized vector (x,y)/√W has no mass at ±1 since I−T² has trivial kernel. It satisfies

    ∫ z dν=c,   K/W=∫ g(z)dν,   g(z)=atanh(z)/z,   g(0)=1.

The latter follows from J's form since g is even and T² is diagonal with entries [(1−D)/(1+D)]². Thus c<1 and K/W≥g(c) by strict convexity from the positive even series. Equality means T(x,y)=c(x,y).

For any −1<t<1,

    F/W ≤ ∫ 1/(1+tz) dν.

Indeed for finite real pointer reports the two first-moment columns p,q lie in H₀. In a POVM dilation the commuting report vectors have real mutual inner product. Their residuals perpendicular to the embedded Hilbert space have total squared norm at least 2|Im⟨p,q⟩| by positivity of their Gram matrix. The summed report second moment is therefore at least the quadratic form of I+tT on (p,q). Complete the square against twice the real pairing with (x,y) and optimize. Finite partitions suffice by M. The bound survives any prior channel because its adjoint pulls the final POVM back to the input.

## EC1828O · PROVED · Exact universal lower frontier

For 0<c<1 set h_t(z)=g(z)−1/(1+tz). The sharp infimum of (K−F)/W at fixed W,c over these preparations with full measurement access is

    L(c)=max_{−1<t<1} conv_lower(h_t)(c),

where conv_lower is the greatest convex minorant on (−1,1). At c=0 the sharp value is zero by two centered classical directions. The inequality applies to every faithful algebra including type III. Attainment below uses a continuum Schrödinger system, and tensoring an unchanged type III spectator preserves all terms by adjoining and forgetting it.

### Two contacts suffice

N proves the lower bound. For each interior t the convex envelope value is the minimum expectation of h_t under probability laws with mean c. Extend g by positive infinity at the endpoints. Compactness of probabilities on the closed interval and lower semicontinuity give a minimizer. Mixing laws gives convexity and Jensen gives maximality. A supporting line at c exists by interior finiteness and every minimizer is supported on its contact set.

The envelope as a function of t is continuous locally by uniform bounds on the t derivative of the rational term. It tends to minus infinity at either endpoint: mix a fixed interior point on one side of c with a point on the other side tending to the singular endpoint z=−sign(t), taking 1−|z|=1−|t|. The latter has weight bounded away from zero and negative reciprocal divergence dominates the logarithm. At zero the envelope equals g(c)−1. Negative t cannot improve on it by evaluating the point mass at c. For small positive t, h_t≥g−1+tz−t²/(1−t) gives strict improvement. Hence a maximizing t₀ is interior and positive.

There is a minimizing law at t₀ with ∫z/(1+t₀z)² dν=0. Indeed take minimizers at neighboring parameters approaching from above and below. Subsequential limits minimize at t₀ by uniform continuity of differences and lower semicontinuity. The right-side minimizers have limiting derivative ≤0 by comparing their values at t₀ with the minimum there, and the left-side ones have derivative ≥0. Mix the limits.

For each such t the function (1+tz)³ h_t''(z) first decreases then increases, allowing either portion to be empty. To see this write g as the uniform average of 1/(1−sz) over −1≤s≤1. The derivative of (1+tz)³g'' has sign equal to the sign of the weighted mean of s+t with weights s²/(1−sz)^4. This mean strictly increases in z since its derivative is the covariance of s with the strictly increasing 4s/(1−sz). The reciprocal subtraction contributes only a constant −2t² before differentiation. Thus h_t'' has at most two zeros. Three distinct lower contacts would give three zeros of the derivative of the difference from the line and two more by Rolle between them, impossible. The zero derivative condition and c>0 require both signs. Therefore the law has exactly two atoms a<0<b with weights p,1−p and pa+(1−p)b=c.

### Physical attainment of the frontier

For each atom z_j with weight p_j take an independent oscillator with thermal number probabilities (1−r_j)r_j^n, r_j=(1−|z_j|)/(1+|z_j|). Write α_j=√(Wp_j|z_j|). Choose the centered score observables

    X=Σ α_j Q_j,   Y=Σ sign(z_j) α_j P_j.

Use [1769 A](../phase-1769-gaussian-access/FINAL-MEMO.md) domains: self-adjoint closures on Schwartz space with maximal distributional domains for the linear generators, Q multiplication and P=−i∂. All second moments are finite. Their thermal columns are in H₀ by spectral truncation. In Hilbert–Schmidt coordinates Δ acts on matrix units by the ratio of row and column probabilities. On raising and lowering entries of mode j the ratios are r_j and its inverse. Thus B P_j Ω=|z_j| Q_j Ω and B Q_j Ω=−|z_j| P_j Ω by the ladder identities. Each pair contributes Wp_j to squared norm since each variance is 1/(2|z_j|). The doubled spectral law is precisely the required one.

The velocities are physical displacements. For the X direction translate each position mean by u α_j/(2|z_j|), and for Y translate momentum by the analogous signed amount. Differentiating the displaced density gives the prescribed symmetric scores: on adjacent levels the ratio of probability difference to sum is |z_j|. Differentiation in trace norm follows by summing the rank-one derivatives, bounded in norm by twice the generator norm on each number vector with summable thermal weights. The entropy relative to the initial product is exactly half the sum of minus log r_j times squared displacement lengths, by unitary invariance of entropy and the number expectation shift. Its Hessian trace is K.

For the two reports divide each mode's coefficients in X,Y by 1+t₀z_j. The resulting linear generators commute strongly by the Weyl relation since their symplectic pairing is W∫ z/(1+t₀z)² dν=0. Their joint spectral readout has finite second moments and attains the completed square in N. Simple report approximations converge in second moment and hence in the linear scores. This proves equality, with no claim that a finite alphabet attains the optimum.

For an arbitrary preparation at these invariants, equality requires and suffices that its ν be supported on the two contacts of the supporting line at t₀ and that a sequence of pointers approach the completed-square optimizer with vanishing dilation residual. Indeed the gap is the sum of the integrated contact excess, the squared I+t₀T distance to that optimizer and the residual second moment minus 2t₀ Im⟨p,q⟩. The last term dominates (1−|t₀|) times the residual and is bounded above by (1+|t₀|) times it. Thus this criterion also covers nonattainment.

## EC1828P · PROVED · Canonical reduction and control

For a canonical pair in dimensionless units Wc=1 by the weak pairing of [1768 A](../phase-1768-canonical-envelope/FINAL-MEMO.md). Positivity of the original complex Gram gives Var Q Var P−Cov(Q,P)²≥1/4, hence the ordinary product bound after restoring ℏ. Conversely for W>1 choose c=1/W in O. The two constructed targets have exactly this canonical commutator on Schwartz space and isotropic variance W/2. They form one canonical pair with access to another mode. The optimal commuting reports are different observables. The construction neither extracts sharp canonical values nor asserts the same optimum without access to the second mode. At the pure minimum W=1 the faithful finite-curvature hypotheses fail, and g(1/W) diverges as W decreases to one.

At fixed c the single thermal pair gives K/W=g(c), but (K−F)/W=g(c)−1/(1+c). Indeed N gives the Fisher upper bound as t increases to one, and the coherent measurement in 1768 C scaled to these targets has error Wc/(1+c), hence achieves that bound by the report variational law. Since t₀<1, evaluating h at the point mass c shows L(c) strictly below this single thermal cost. Minimizing entropy curvature alone therefore fails to minimize the total classical-record loss.

At W=2,c=1/2 the [certificate](checks/envelope.py) gives [0.3505<L(c)<0.3507](experiments/envelope.txt) versus a single thermal value above 0.4319. For the lower bound take t=.687 and supporting trial slope .9543. The first 64 terms of g's even series give a convex lower polynomial. On each interval replace it by its midpoint tangent. After subtracting the reciprocal and trial line the result is concave, so endpoints suffice. For the upper bound use a=−.889,b=.57 and p=(b−c)/(b−a). Commuting reports with mode multipliers proportional to √((1−p)b) and √(−pa) achieve normalized gain (√(pb)+√(−(1−p)a))²/(b−a) by optimizing the common scale. The certificate rounds roots down and bounds the series tail geometrically. Trial parameters were selected by exploratory search.

OPEN. This is a frontier for state-dependent score units and a local information difference. It does not fix a common displacement generator across different preparations. Test that additional constraint before interpreting this comparison as a sensing advantage. Priority and laboratory feasibility are unresolved.
