# Both orientations of the exchange correction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1985 B–E](../phase-1985-graded-correction/LAW.md), [1984 B–D](../phase-1984-residual-memory/LAW.md), [1978](../phase-1978-dual-vacuum/LAW.md). The optimization below is for a specified generator and its squared spin error. It supplies a one-sided guarantee on information.

## PT1986A · PROVED · Scope and result
In the infinite thermal experiment of 1985A take the memory limit at fixed 0<b<1, p=(1−b)/2, λ>0, λ/p≤1/8 and 12λ(1−p)/p≤1, then b↓0. For the lower and upper unrestricted Shannon powers of that phase,

    liminf [ln(2)(β₋−2)−b²]/b⁴ ≥ 1/2 − Σ_{j≥1} m(2^(−j)) > 1/16,
    m(v)=3v²/(2+v²+2v⁴).

The upper limit for β₊ remains bounded by 1/2. We prove optimality of the series for the proxy within the union of the following fixed finite correction classes, not among arbitrary encoders.

Use 1985B notation at depth t: fresh lowering a of weight w, retained suffix lowering L, transformed suffix W, error J=W−L, r=||J*||_ρ, z=||J||/w. On the h most recent sites write a_j,Z_j and v_j=2^(−j). Let B be J at depth t−h, extended by identities. Use time b with generator

    K=K₀(J)+b K₁,    K₀(J)=(J* a−a* J)/w,    K₁=(B* P−P* B)/w.

Here P is any fixed lowering matrix on the fresh and h recent sites. In its tensor expansion in I,Z,a,a* each word must have nonidentity fresh factor and at least one nonidentity recent factor. Coefficients may be complex. Use K₁=0 for t<h. The extension by identities ensures P commutes with B. No measurement of the older residual is used: it is a known operator of the recursively designed encoder.

## PT1986B · PROVED · Stability and the ideal update
All constants below may depend on h,P. Both generators preserve total excitation. For sufficiently small b the following estimates hold uniformly in depth:

    |r'−r|≤C b r,   z'≤(1+C b)z/2,   ||[L*,K₀(J)]||_ρ/r=O(b).

Here primes denote the next step. To justify the lag bounds, inductively suppose each previous adjoint thermal norm and each unscaled operator norm of J changed by relative amounts at most Cb. Then ||B*||_ρ≤2r and ||B||≤2||J|| once (1−Cb)^h≥1/2. Thus ||K||≤C₁ z and ||K||_ρ≤C₁ r/w by product factorization and thermal grading, with C₁ depending only on P. The commutator with X=w a*+W* costs at most C₂ r thermally and C₂||J|| in operator norm since ||X||≤2w and right multiplication costs at most s||X||, s=√((1−p)/p)≤2 near zero. Integrating the isometric flow closes both inductive bounds with C≥C₂ chosen before making b small. Hence z decays geometrically. The last estimate follows by the halving recurrence of 1984C with numerator U/2+2Cb and denominator 1−Cb, starting at zero.

Put Y=w a*+L*, T(J)=[L*,K₀(J)]. The deep-step expansion is

    J'*=(I−bZ)J* + b T(J) + b²[Y,K₁] + O_ρ(b z r).

Indeed replacing X by Y in the derivative costs O(zr) by the grade estimate. The integrated higher derivatives cost O(b²zr) as in 1985C. Both corrections after the ideal term are orthogonal to it exactly: T flips the fresh spin, and every commutator in [Y,K₁] remains traceless on that spin since the fresh coefficient either persists or becomes a commutator. The thermal density on that site times I−bZ is a scalar identity. In particular an O(b³r) correction inside the traceless sector only affects the cost at order b⁵.

## PT1986C · PROVED · Support reduction
Write o_t(1) for terms tending uniformly to zero with depth at fixed bias. From B the updated residual equals the ideal update up to O_ρ((b²+o_t(1))r). Consequently the recent-site expansion and the h=1 recurrence of 1985D remain valid: they require only this estimate, the norm ratios and the unchanged definition of T. In particular

    J*=(I−b Σ Z_j)B*+O_ρ((b²+o_t(1))r),
    ||T(J)||_ρ²/r²=(2/3)b²+O(b³)+o_t(1).

For the second equality explicitly, using one previous site gives the old squared ratio divided by four plus b²/2 from the previous flip, up to O(b³)+o_t(1) by orthogonality. Geometric summation gives the displayed value. Expanding the first equality in T gives

    T(J)=T(B)−2b Σ v_j a_j* (B* a−a* B)+O_ρ((b²+o_t(1))r).

The sign times T(B) terms cost O(b²r), since ||T(B)||_ρ/r=O(b) by relabeling the fresh spin and scaling by 2^(−h). Also [Y,K₁] may be replaced to O_ρ(br) by
[ a*+Σ v_j a_j*, B* P−P* B ]. Indeed the omitted deep commutators are [L_deep*,B*] and [L_deep*,B] divided by w. Each is O_ρ(br) since their squared norms enter ||T(B)||_ρ² with positive weights p and 1−p bounded away from zero, on distinct fresh flips.

In the squared norm of the order-b² correction we can use normalized trace on the fixed fresh and recent factors with error O(b⁵r²) after scaling. Their product density differs relatively from trace by O_h(b), and ||B*||_ρ/r=1+O_h(b), ||B||_ρ=||B*||_ρ/s. The two deep grades are orthogonal. Exact support sets in the tensor basis are orthogonal at trace, and a commutator with a one-site matrix preserves exact support or kills the term. Thus T(B), supported on the fresh spin alone among these sites, contributes (2/3)4^(−h) to the quartic cost. Higher supports of P contribute nonnegative squares independent of every pair. They cannot improve the pair minimum.

## PT1986D · PROVED · Pair minimization
At support {fresh,j} the lowering basis is a Z_j and Z a_j. Write their real coefficients x,y and v=v_j. Imaginary coefficients cannot help because in real matrix units the two deep grades contribute separate absolute squares and the forcing coefficients are real. The output of the pair including the forcing from C has four terms:

    −(x+v y) Z Z_j B*,
    2u a_j* a B*,     2y a* a_j B*,     −2(u+y) a* a_j* B,
    u=v(x−1).

The shared last output is crucial. Taking the trace on the pair gives

    (x+v y)²+u²+y²+(u+y)².

Its quadratic matrix has diagonal 1+2v², 2+v² and off-diagonal 2v, with determinant D=2+v²+2v⁴. Solving against (2v²,v) gives x=2v²(1+v²)/D and y=v(1−2v²)/D. The minimum is m(v) in A. Setting y=0 recovers the restricted minimum 2v²/(1+2v²) of 1985. The improvement is strict for each dyadic v≤1/2 by uniqueness.

## PT1986E · PROVED · Transfer
For the minimizing P the squared step ratio is
1−b²+b⁴ C_h+O_h(b⁵)+o_t(1), where C_h=(2/3)4^(−h)+Σ_{j≤h}m(v_j).
For any other fixed P its quartic cost is at least C_h by C–D. The normalized logarithm of terminal squared proxy error therefore gives a power with quartic coefficient 1/2−C_h for these minimizers, in natural-log scaling. As in 1985E, first take Cesàro means of log step ratios at fixed b (bounded away from zero by B), then expand at small b. The initial squared error is comparable to 4^(−n) on 2n input spins. The omitted tail contributes root error at most 2^(−2n), negligible for small b. The forward reports of 1975E transfer the achieved proxy exponent to a lower bound on β₋ with n=floor(log₂ d).

Since m(v)<2v², C_h decreases to the convergent sum in A. The limit of lower bounds is taken only after the memory and bias limits, with no uniformity in h required. Already h=6 gives 1/2−C₆>1/16 by the rational test. This cannot rule out a larger coefficient from other generators, readouts or memory architectures.

## PT1986F · NUMERICAL · Controls
[Checks](checks/control.py) verify the pair outputs, shared interference, stationary equations and cost comparison. [Output](experiments/control.txt). The limiting result is analytic.
