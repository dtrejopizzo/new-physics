# CLOSED · A target-by-target criterion for finite report channels

## Record check

[996](../phase-996-report-ideal-criterion/) gave a criterion for all tests together and an existential obstruction. The present question fixes a test before choosing alternatives. [Design](DESIGN.md), [sources](bibliography/). The finite moment fitting argument was added to address unknown report probabilities. Independent review and priority checks pending.

## IJC1 · PROVED · Statement and conventions

Use RIC1 unchanged: finitely many fixed known distinct positive all-pass poles, fixed independent finite reporting with positive latent priors, arbitrary allowed initial mode and fresh incoming states, known stretched occupation exp(−c x^p) on the negative half-line, arbitrary gauge-invariant excitation on [1,3], real two-row counts with fixed response and slew caps, and charged band pilots. Let B be a supplied nonzero smooth complex kernel compactly supported in the interior aperture square, B(t,u)=conj B(u,t). Write the real target as ∫ B(t,u) H(t,u) dt du using the source excess kernel H. This uses the transpose of the usual trace test. Put

    b(X,Y)=∫ B(t,u) exp(−Xt−Yu) dt du.

Let I be the complexified support-restricted ideal of RIC1. At each point in C² and each nonnegative integer k take the Taylor polynomials through total order k with multiplication truncated to that order. Ask whether the Taylor polynomial of b belongs to the ideal of the truncated generator polynomials in this finite algebra.

* If every such test passes, the expected absolute minimax error exponent is 1/2 for real B and min(1,1/p)/2 otherwise.
* If even one fails, the exponent is zero. In fact there is a lower bound exp(−O(log N/log log N)) for the prescribed target.

Equivalently in the positive case B is a finite sum of F(∂_t,∂_u) applied to smooth kernels compactly supported in the aperture interior, for generators F of I. This is an analytic characterization, not a finite decision algorithm for arbitrary functions given as oracles. It does not assert that every individual example needs higher derivatives.

## IJC2 · PROVED · Clearing the transfer denominators locally

Let Q(X)=∏(r_i−X), D=Q(X)Q(Y), and J the ideal using only the full index set in RIC1. In the formal series ring at each point,

    J : D = I.

The colon means all series f with D f in J. For one inclusion multiply each restricted generator by its missing factors to get the corresponding full generator. For the reverse inclusion work locally; factors not vanishing at the point are units. Choose a basis of the report row span V adapted to the potentially exceptional coordinates. All coordinate functionals are nonzero by positive priors.

If no factor vanishes there is nothing to prove. If only X=r_i is exceptional, choose one basis row with nonzero i coordinate, all others with zero there. The first full generator is not divisible by x=X−r_i: on x=0 only its i term survives as a nonzero polynomial in Y, even if its value at the center vanishes. The other generators contain x and after its removal are restricted generators up to units. Reducing a representation of x f modulo x shows that the first coefficient must contain x. Cancel x. The Y-only case is identical.

If X=r_i and Y=r_i, the first generator is a unit. If X=r_i and Y=r_j with i≠j put y=Y−r_j. When the two coordinates on V are proportional, one generator is divisible by neither x nor y and all others contain xy. Reducing modulo each variable forces the first coefficient to contain both. Otherwise choose basis rows with coordinate pairs (1,0),(0,1) and the rest (0,0). Their generators have the form yP, xR, xyS_l, with P not divisible by x and R not divisible by y by the same surviving-term calculation. In a representation of xy f the first coefficient is divisible by x, the second by y. Cancellation gives the desired restricted generators up to units. These arguments use only that the single-variable series quotient is an integral domain.

Passing every truncated test is equivalent to formal membership: the unknown multiplier coefficients satisfy linear equations each involving finitely many unknowns. Finite solvability makes the right sides a consistent linear functional on the span of the equation rows. Extend to a basis of the space of finitely supported coordinate rows and read off a solution. Thus a failure for b implies a finite Taylor failure for D b in J, possibly at a higher order.

## IJC3 · PROVED · Necessity for the actual test

At a failure point (X₀,Y₀) choose a complex linear functional on the finite Taylor algebra annihilating J and nonzero on D b. Substitute X=−s,Y=−v. In transfer variables set q(s)=∏(r_i+s). The functional acts on jets at (−X₀,−Y₀). For any setting i apply it to

    [q(s)T_i(s)] [q(v)T_i(v)] exp(st+vu).

Here T_i(s)=(r_i−s)/(r_i+s). The resulting time kernel averages to zero with each unnormalized report row, since the expression before the exponential averages to a generator of J. For the identity source use q(s)q(v) instead. Its pairing with B is nonzero by construction. This also handles evaluations at poles without assigning singular values to individual transfer functions.

To realize these kernels, split the finite functional into products of coefficient extractions. For each first-coordinate extraction prescribe a band amplitude integrating against P(iω)/q(iω) to give √(2π) times the corresponding Taylor coefficient of P at −X₀, for all numerators through degree m+deg q. Use the conjugate point in the second coordinate since the second time wave is conjugated in the outer product. The rational symbols have real coefficients. Such representatives cost exp(O(m)) by polynomial Riesz representation on [1,3] and fixed-order Legendre evaluation as in RIC7. Multiplication of the polynomial representative by q(iω) clears the denominator. Taylor expansion of the exponential gives the desired kernels on the aperture up to trace norm exp(O(m))/m! by finite separability and the same factorial bound for fixed derivatives. The same input works at every setting. Multiply by a phase and take the Hermitian part to retain the nonzero real target and report cancellation.

Use m=ceil(6 log N/log log N). Correct the trace in vacuum and split the signed one-body block into physical alternatives as in RIC7 after scaling by exp(−C m). Grant stationary initial extensions. Their local single and coincidence variations are linear in the excitation covariance, since no pair of excitations is present. The background is common. The leading report kernel cancels conditional on any positive-mass report, so even adaptive transcript variation vanishes by summing factorial errors. The common-part loss bound proves the second branch of IJC1.

## IJC4 · PROVED · Division within the aperture

Here are details of the analytic step so that a formal certificate is not mistaken for a realizable row. Use the class of entire transforms of smooth tests supported in a fixed smaller closed square [−a,a]², a<1/2. Such transforms satisfy for every integer n≥0

    |f(Z)| ≤ C_n (1+||Z||)^(−n) exp(a (|Re X|+|Re Y|)).

This follows by integration by parts in the larger coordinate. Conversely the bounds give a smooth inverse by Fourier inversion on the imaginary axes. Moving either contour to a real offset by Cauchy's theorem gives zero outside the corresponding interval by sending the offset to infinity with sign opposite to the time coordinate. Polynomial decay of arbitrary order justifies the shifts. If f/P is entire for a nonzero polynomial P, it satisfies the same estimates. Indeed choose a fixed real direction e where the top homogeneous part does not vanish. On a circle Z+λe with radius between 1 and 2, the one-variable polynomial P(Z+λe) has fixed nonzero leading coefficient. Choose a radius avoiding all root moduli by at least 1/(4 deg P+4). This gives a uniform lower bound on the circle. The maximum principle on the quotient gives the estimates at Z. Constants are harmless for fixed P.

Write the finite generators as G_i=g H_i with common polynomial gcd g and coprime family H_i. Formal membership implies entire divisibility by g. For detail, change coordinates along a direction where g has constant nonzero leading coefficient in the first variable. For each fixed second variable, formal divisibility at each root gives ordinary one-variable divisibility with multiplicity by restriction. The resulting slice quotients are jointly holomorphic: around any point choose a first-variable circle enclosing it with no zeros on the circumference at the chosen second coordinate. The same holds in a neighborhood; the Cauchy integral of the quotient on the circle supplies a joint extension there. Thus f=b/g retains the bounds above. Cancelling g in each formal ring gives membership of f in the ideal H generated by the H_i.

There are nonzero univariate polynomials A(X), C(Y) in H. Indeed the H_i have gcd one in C(X)[Y] by clearing primitive factors, so the Euclidean algorithm and clearing denominators give A, and the reverse gives C. A nonzero constant already yields a unit certificate. Otherwise use the finite rectangular grid of roots of A and C with their multiplicities. By formal membership, one can choose polynomial multipliers h_i so f−Σ h_i H_i has zero rectangular jets at the grid (orders strictly below each corresponding multiplicity in each coordinate). To retain rapid decay choose a sufficiently narrow normalized bump whose transform is nonzero on this finite grid, and fit the h_i to the formal multipliers divided by ψ. Independent rectangular jets are attainable by tensor products of ordinary Hermite interpolation polynomials. The remainder R belongs to the same transform class and has zero rectangular jets.

Finally interpolate R in X at all roots of A with their multiplicities using rapidly decreasing cardinal functions: multiply the polynomial Hermite basis by a fixed one-variable bump transform nonzero there and invert the finite triangular jet map. The resulting interpolant is a sum of these cardinal functions times corresponding X derivatives of R at the roots. Each coefficient is a transform in Y, by integration against a fixed exponential times a monomial, divisible by C from the zero rectangular jets. Hence the interpolant is C times a transform of a compact smooth test. The remaining difference is divisible by A with entire quotient by the slice argument and retains the bounds. Since A,C are in H, this expresses f using H_i with compact smooth transform multipliers. Multiplying through by g proves the claimed representation of b. All auxiliary bumps can be supported in the same smaller intervals. The inverse transform converts X,Y into time derivatives by integration by parts.

## IJC5 · PROVED · Paid implementation without supplied posterior weights

For known channel the representation and RIC2 suffice. For unknown fixed channels use the following finite moment fit. This avoids assuming that the analytic multipliers themselves are known. Use a fixed fraction of trials for the all-pole pilot bank of RIC3, obtaining entrywise joint-mass error O(√(log N/N)) except with probability O(N^(−4)). Treat real and imaginary tests separately since generators are real. For a real target use only real measurements.

Let k=ceil(2 log N/log log N). Use a tensor basis of tapered Legendre rows up to k in each coordinate with taper (1−4t²)^(m+4), m the number of poles. Introduce a real kernel U_(S,y) in this basis for each subset and report. For the estimated mass matrix form V_(S,i)=Σ_y M_yi U_(S,y). Require coefficients of V_(S,i) for i outside S to be small, and match the untapered tensor Legendre moments through k in each variable of

    Σ_S Σ_(i in S) P_i^S(∂_t) P_i^S(∂_u) V_(S,i)

to those of the target. Minimize the maximum absolute residual of these two lists plus N^(−1/2) times the largest absolute unknown coefficient. This finite linear program uses the given target moments; arbitrarily accurate moment approximations at error ≤1/N suffice. It has a minimizer by coercivity.

On a passing target the optimum is at most poly(k)/√N on the good pilot event. Indeed IJC4 supplies fixed smooth report multipliers by expressing each generator row as a signed report combination. Project these kernels to match their tensor moments through k using the weighted Gram inverse of RIC2, of polynomial norm for the fixed taper. Projection preserves the zero off-support combinations by linearity. Integration by parts passes every required derivative to the test polynomials without boundary terms, leaving degrees ≤k. Thus true-mass residuals vanish for this candidate and the pilot errors cost only polynomial factors by fixed-order derivative bounds. It follows that the fitted coefficients are polynomially bounded and both residual lists remain ≤poly(k)/√N with the true matrix.

For each subset and basis pair use the common transformed row experiments of RIC2 and combine raw scores with the fitted report coefficients. Off-support leakage after rescaling costs at most poly(k)/√N before the reference division: conditional on the true pole the physical law is independent of the report. The same holds for sampling fluctuations by a fixed data split and martingale variance, including the polynomial number of terms. The remaining moment residual costs poly(k)/√N against the smooth band covariance by projecting its factorially accurate Taylor polynomial onto the orthonormal test basis; the Taylor remainder times any polynomial coefficient growth is negligible. For imaginary targets the reference division and leakage have the exact STT3 scaling since all extra losses are polynomial in k. Clip the final result to the known bounded range. This proves the claimed achievable exponents. The converse for passing nonzero targets is OTC5 with DPF6's finite common menu and disclosure of the true pole, or the ordinary label bound for a real target.

## Consequences and limits

With just one known pole r the ideal is generated by (r+X)(r+Y). The occupation test on (r+∂)u for a smooth interior bump passes; the occupation on u itself fails when u is nonnegative and nonzero, by evaluation at X=−r. The two questions therefore differ even under the same proper ideal. Individual targets near the boundary, uncertain pole locations, growing menus and nonstationary channel errors are not priced here. Priority and independent review remain open.
