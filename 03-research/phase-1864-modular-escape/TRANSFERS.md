# Count the transfers, not the reference levels
## Record check
[Design](DESIGN.md), [screen](bibliography/) and [ME1864N–Q](BANDS.md). Reopen 1864-17. Work on the arbitrary faithful normal stars of [MD1863A](../phase-1863-modular-defect/DEFECT.md), at the same three budgets. Use α for the common modular action. No trace or discrete reference spectrum is required.

## ME1864R · PROVED · A local multiplier bound
For an observable b define its transfer support as the closed union, over normal functionals f, of distributional Fourier supports of t↦f(α_t(b)), with exp(itλ) assigned frequency λ. In a faithful finite matrix model this is the set of log eigenvalue differences with nonzero blocks of b. Suppose the support lies in m unit bins [k,k+1] with distinct integer k. For empty support b=0. For m≥1 put K_m=5√m. With U,J the multipliers from N,

    ||U(b)|| ≤ K_m ||b||,      α_{i/2}(U(b))=J(b).

Here are details of the calculus. A smooth compact frequency cutoff equal to one on a neighborhood of the support reproduces b by averaging the orbit with its inverse kernel, first against every normal functional and then by separation. The averaged orbit is norm continuous and entire by translation of that kernel, which is integrable on each horizontal line by integration by parts. Its complex translates on compact imaginary strips are bounded uniformly in real time. All smooth symbols used on this support can therefore be localized with cutoffs. Multiplication of symbols follows by convolution. In particular the imaginary shift has symbol exp(−λ/2). The symbol sech(λ/2) is globally realized by the probability average in [D](FILTER.md), also on these elements by convolution. Thus J is positive unital and AU=UA=J for A=α_{i/2} on compact-spectrum elements. Adjoints reverse the support and U(x)*=(2 id−U)(x*).

For the norm estimate take a Lipschitz cutoff equal to one within distance 1/4 of the union of bins, decreasing linearly to zero at distance 5/4. Smooth by a probability bump supported in (−1/8,1/8). The result equals one near the support, has derivative bounded by one and is supported on a set of length at most 4m. Its product g with 1+tanh(λ/2) satisfies |g|≤2 and |g'|≤5/2. By Schwarz with weight 1+t² and Plancherel the inverse kernel has L¹ norm at most

    [(||g||₂²+||g'||₂²)/2]^(1/2) ≤ √(20.5m) ≤ K_m.

We also need product support. For compact supports F₁,F₂ the orbit of b₁ b₂ has support in their Minkowski sum. To verify this, localize both orbits by smooth cutoffs in arbitrarily small neighborhoods of those sets. Integrate their pointwise product against a Schwartz kernel whose multiplier has compact support disjoint from the sum of the neighborhoods. Substitution of the two translated kernels gives a double kernel in the original two orbit times whose two-variable multiplier is the product of the cutoffs times the test multiplier at the sum of frequencies. This vanishes identically by construction. Fubini holds by the three L¹ bounds and norm continuity of the localized orbits. This proves the support claim without assuming a joint spectral measure. In particular products of two elements supported on the same m bins need at most 2m² bins.

## ME1864S · PROVED · A spectator-invariant obstruction
Set e=√(12/5−C). Let R be any self-adjoint contraction supported on m unit transfer bins, m≥1. Define d=√w((S−R)²) where w=W/(7/2) as in [G](WEIGHTS.md). Then

    5/7 ≤ 9000 e m^(3/2) + 80 √m d.                         (1)

It suffices to prove this for e≤1/100. Use μ=ν∘J, X=U(R), Z=X−R and K=5√m. For any Hermitian b on at most 2m² bins, testing H on U(b) and taking the real part as in N gives

    |(H−μ)(b)| ≤ 68 e K' ||b||,   K'=5√2 m.

This estimate is needed on only two Hermitian observables, R² and the real part of (15 X R+6 R X)/7. They have the required support because R is Hermitian and its actual support is symmetric. Their norms are at most 1 and 3K. Since AX=J(R) is Hermitian and A is multiplicative on these entire elements,

    Re μ(X²)=Re ν(U(A(X²)))=ν(J(R)²)≥0.

Hence μ(Z*Z)≤μ(R²), so the absolute real part of μ((15 X R+6 R X)/7) is at least (12/7) μ(R²) by Schwarz and skew-adjointness of Z. Meanwhile |G(X)|≤1+68 e K since AX is a contraction. Replacing S by R in G(X) costs at most (21/2)K d by weighted Schwarz on the two positive summands of W. The same reasoning gives H(R²)≥1−7d from S²−R²=(S−R)S+R(S−R). Combining,

    5/7 ≤ 68 e [K+3KK'+(12/7)K'] + [(21/2)K+12] d.

For m≥1 the coefficients are bounded by those of (1). Nothing requires R to be a symmetry or to commute with the reference.

For R=S this proves

    12/5−C ≥ 1/(12600² m³).

The number of transfer bins of S is unchanged by an independent faithful spectator. Indeed its orbit lifts to α_t(S)⊗1, all normal tests restrict to normal tests, and slicing realizes the converse. Even the infimum of d over self-adjoint contractions supported on at most m bins is unchanged. Lift to get one inequality. For the reverse direction the normal state slice preserves transfer inclusion by intertwining real orbits and decreases the squared error by the unital completely positive Schwarz inequality and the product form of w. This also applies to type III factors.

## ME1864T · PROVED · Consequences for widely distributed mass
If C tends to 12/5, then for every fixed m the lower limit of the best m-bin displacement is at least 1/(112√m) by (1). With exact finite transfer count m and deficit at most ε one needs m≥(12600² ε)^(−1/3). Unlike the reference count, the obstruction applies to arbitrarily diffuse reference weights and widely separated transfer centers. For example, even an unbounded number of equally spaced log levels with a classifier coupling only equal and adjacent levels has at most three transfer frequencies and is covered by m=3.

The filter estimate of F does not preclude this result, since it prices the full response on two localized products rather than imposing a uniform norm on unrestricted classifiers. A sequence may still use arbitrarily many transfer bins. This law does not give a single short-time displacement floor independent of m. The anchor-free question remains OPEN.
