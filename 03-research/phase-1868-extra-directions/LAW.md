# A strict many-direction separation throughout the interior at small cost
## Record check
[Design](DESIGN.md), [screen](bibliography/), [scalar optimum FB1857C](../phase-1857-fixed-budget/BUDGET.md), [binary chain BE1865B](../phase-1865-binary-envelope/LAW.md), [residual pricing ME1864Y](../phase-1864-modular-escape/ENDPOINT.md), [dual TC1860A](../phase-1860-tilted-columns/TILT.md).

## ED1868A · PROVED · Transfer with positive extra masses
Consider the same unrestricted quadratic stars. Let d=n+1≥3, m=M−L>0, 0<L<nm, u=(T−M)/m>0. Pick 0<x<1 and write

    y=(L/m−x²)/(d−2),  a=(1+x)/2,
    t=1+x²+u,  z=t(1+x)/(t+2x).

If u<1−x² and 0<y≤min(a,z²), then

    sup C ≥ T − m t²/(t+2x).

In BE1865B use binary error mx², binary mass m(1+x²), common cost mu. Work after repair and normalization. On the active rows write Y for the resulting seed of trace m. The two score covariances are B_± Y B_± with B_±=aI±(1−x)S/2. The common dual covariance D dominates z²Y_initial times the final normalization factor, by construction. Thus the positive part of z²Y−D has trace tending to zero by the vanishing repair trace (test the difference on its positive spectral projection). Enlarge D by that positive part, using zero-score columns. This preserves all residual products and gives D'≥z²Y with trace tending to mz².

On each additional edge use a score √(yY) equal to its dual column, then a zero score with dual column √(D'−yY). Thus every added residual product is zero, with strictly positive score mass my. Pad all columns and rows as in ME1864AA. The original sign classifier ignoring the extra labels still succeeds with mass m. In fact, with E_± the sign projections and J(Y)=Σ E_± Y E_±, the classifier dual

    Γ=Σ B_± Y B_± E_± = xY+(1−x)J(Y)

dominates both original covariances (subtracting either leaves (1−x²) times the opposite diagonal corner). Since 2J(Y)−Y=SYS≥0 it also dominates yY. Its trace m therefore bounds every classifier. Total mass is exactly M and error exactly L.

Keep the common density sequence from the binary construction. The summed similarity norm tends to b=m[z(1+x)−(1+x²)] and the summed residual trace has the same limit. ME1864Y applies unchanged to d blocks because its two positive matrices are direct sums and the dual allocation charges sum to Tr D' for any d. Choose faithful bottom densities with common cost mu exactly and residual charge tending to b²/(mu). This construction does not assign zero common cost to any nonzero score at a finite stage. It gives

    limsup F ≤ mz²+mu−2b+b²/(mu)=m t²/(t+2x).

Each approximant has the prescribed budgets and permits a genuine local affine neighborhood. The size of that neighborhood need not stay bounded below.

## ED1868B · PROVED · Strict separation for every interior error
Set x=√(L/(nm)). Then y=x²<a and z>x since t>2x². Write

    u₀=(1+√(1+8x))/2−1−x².

This is positive since (1+x²)²−(1+x²)−2x=x(x−1)(x²+x+2)<0. It is below 1−x² since x<1. For 0<u<u₀ one has t²<t+2x. Thus some faithful finite models have F<m, or C>T−m=L+mu. Every flagged scalar star has C≤T−m by measuring the largest bottom mass on each flag (its separate gain dominates that mass), also implied by FB1857C. The strict gap in suprema is at least m[1−t²/(t+2x)]. This is a larger unavoidable loss for the shared record, not an improvement in measurement precision. Tensoring by an independent faithful normal state preserves the separation by the slice argument of QG1858C.

## Limits
The gap need not be uniform as x approaches zero or one. This construction contains a binary active core. The extra labels affect the budgets, but the displayed classifier ignores them. The result neither establishes the sharp d-direction supremum nor resolves continuous electron reconstruction. In particular the upper bound on F is a sequence limit, not a certified finite detector specification.

## ED1868C · NUMERICAL · Controls
[Exact arithmetic](checks/extra.py) and [output](experiments/extra.txt) check 1782 ratios. At d=3, m=1, L=9/8, u=1/100 the analytic lower bound on the gap is 95959/491600. No chain matrices are simulated.
