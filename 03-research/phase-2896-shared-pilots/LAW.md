# A sharp shared pilot budget for two local tasks
## Record check
[Design](DESIGN.md), [screen](bibliography/), [pair ceiling](../phase-2895-binary-ceiling/LAW.md), [access](../phase-2894-adaptive-affinity/LAW.md), [target](../phase-2887-null-routing/LAW.md). Reopen 2895-7 with a continuous local experiment. This is a necessary information test for exact simulation, not a replacement for approximate transcript comparison.

## SP2896A · CONDITIONAL · Coordinates
Keep AA2894A's unrestricted classical feedback and joint decoding. Take N identical independent signal inputs ρ=diag(1−p,p)+cP/2 where P is the transverse unit Pauli axis of NR2887A. Evaluate at c=0, with both p and c unknown and log survival l=log η an additional unknown. Let τ=.195, r=τη, M weak pilots, μ=M/N. All information is divided by N. For tangent (u,v) define efficient information by minimizing the three-coordinate Fisher quadratic over the nuisance component w in (u,v,w). Write I_p,I_c for its two diagonal entries. Target word probabilities do not depend on l. Compare the best attainable local information matrix at a specified operating point, allowing fixed settings tuned to that nominal point. No oracle for the realized local perturbation is allowed.

## SP2896B · PROVED · A shared bound for all controllers
For 0<p<1/2 define

    a=√[p(1−rp)], b=√[(1−p)(1−r(1−p))],
    L=bp+a(1−p), k=(b−a)/L, λ=1/[p(1−p)].

Then

    I_p + λ I_c ≤ r/L² + μ k² r/(1−r).

To prove it evaluate the population direction at w=−k and the coherence direction at w=0. This upper bounds the two minima. Refine any click POVM to a random trace-τ binary effect by drawing the effect index in proportion to its trace, filling leftover weight with a sure null. Spectral splitting permits pure effects. These refinements preserve the original law after forgetting settings. For a normalized rank-one axis with first diagonal t, the nominal click probability is rf with f=p+(1−2p)t. The population derivative along the chosen direction is r(1−2t−kf), the coherence derivative has magnitude at most r√(t(1−t)), attained by real axes in the P convention. The algebraic identity

    (1−2t−kf)²+λt(1−t) = f(1−rf)/L²

holds at t=0,1 by 1−kp=a/L and 1+k(1−p)=b/L. At t=1/2 use (2−r)−(b−a)²=L²/[p(1−p)] by expansion. Both sides are quadratic. Dividing by the Bernoulli variance with the derivative factors gives r/L². A maximal pilot adds k²r/(1−r) to the first direction and zero to the second. Along adaptive histories conditional scores have zero conditional mean, so their cross terms vanish upon summation. Private settings can be logged and any subsequent block decoding only decreases directional information by conditional expectation. This proves the claim even if the optimal nuisance directions of the two coordinates differ.

## SP2896C · PROVED · Attaining the supporting line
Use maximal pilots. Mix the two orbital axes t=0,1 and the two opposite equatorial axes t=1/2, giving total weight w to the equator split equally. Log settings. Coherence is orthogonal in Fisher information to population and nuisance by sign symmetry, so I_c=w r/(2−r). For the population minimum to occur at −k the cross information with the nuisance must vanish. After division by r this requires the weighted average of

    A₀=(1−kp)/(1−rp),
    A₁=(−1−k(1−p))/(1−r(1−p)),
    Aₘ=−k/(2−r)

to equal μk/(1−r). Since A₁<0<A₀ and Aₘ<0, the remaining weights exist whenever (1−w)A₀+w Aₘ≥μk/(1−r). Then equality in B holds and the efficient matrix is diagonal. This uses recorded randomization per copy, not fractional deterministic counts. Each axis is a single weak row with norm squared τ, feasible by OC2889G.

## SP2896D · PROVED · Filled target and threshold
Let b₀,e₀,T denote the actual double, vacuum and single masses at c=0. The two single probabilities are equal because P is transverse and tr(AP)=0. The coherence derivative vanishes on both scalar sectors since tr(adj(A) B P B*)=0 with B the physical diagonal transfer. The signed single derivative is √.00095. Population derivatives of both singles coincide. Hence the target Fisher matrix is diagonal with entries

    J=(b₀')²/b₀+(e₀')²/e₀+(T')²/T,   Y=.00095/T.

Primes mean p derivatives. The nominal masses are .1501p, .205−.0349p, .795−.1152p. The error per mass is ≤3·10⁻⁹ and derivative error ≤6·10⁻⁹ by differencing the two endpoint errors. Define

    μ* = (J+λY−r/L²)(1−r)/(k²r).

For μ<μ* no permitted controller can dominate the target Fisher matrix. This already follows from the diagonal entries. When C is feasible at w=Y(2−r)/r and μ=μ*, the target is matched exactly there. For higher available pilot counts one can keep that information by thinning or discarding pilots. For noninteger Nμ* it suffices to randomize inclusion of the last pilot with a logged coin. Equality concerns local expected Fisher information, not a finite estimator's risk.

## SP2896E · NUMERICAL · Nontrivial separation
The [rational certificate](checks/control.py) checks the full rectangle p∈[.129,.131], η∈[.994,.996] with 4000 closed boxes. It encloses square roots by integer floors with one unit of padding at 10⁻¹⁵, bounds positive products and quotients outward, and uses 1<k<1.3. The derivative bounds in D enclose J and Y. For C it verifies even twice the required equatorial weight is below .024 and lower bounds A₀ by 1−kp. Throughout the rectangle .263328<μ*<.276200. At μ=.25 the w=0 design reaches I_p>J by the supporting bound with equality, and the equator alone exceeds Y for coherence. Nevertheless no single acquisition matches both. If both parameters must be locally identifiable even in the population-only comparison, the strict slack permits a small positive w by continuity.

At p=.13, η=.995 the [output](experiments/control.txt) gives .269738378<μ*<.269740023 including all admitted leakage. For 80000 signals the minimum integer pilot count for this pointwise information comparison is 21580. That exceeds the 20000 pilots available under the current split.

## SP2896F · NO-GO · Implication for exact local simulation
Any one controller exactly reproducing target laws throughout an open neighborhood of the operating point, including survival variation, would have the target scores after decoding. In B the bound applies also to those scores. At μ=.25 this is impossible even though each diagonal target is separately affordable. Changing the measurement according to the task invalidates the common-budget premise. The result neither assumes nor demonstrates that the efficient score can be evaluated from an unknown true parameter without localization.

## SP2896G · OPEN · Finite tolerance
A TV bound without derivative control does not imply closeness of Fisher matrices. The direct-pilot threshold .003845 remains unresolved for adaptive classical control. Next turn the two competing directions into a finite multi-input decision witness with bounded payoffs, retaining one acquisition for all inputs.
