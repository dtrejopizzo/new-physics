# A global certificate for the full signed design

## Record check
[Design](DESIGN.md), [screen](bibliography/), [experiment](../phase-3000-information-frontier/LAW.md), [convex reduction](../../05-meta-and-planning/42-MATCHED-AUDIT.md). Reopen 3000-7. The support points were located by exploratory floating-point stationarity equations. The final test uses only rational inputs and integer subdivision. Rounded constants and enclosure selected after exploration. The information loss from Bell compression has a close priority lead.

## GD3001A · CONDITIONAL · Scope
Use IF3000A with η=.97, p=.99 and μ=.98. Set q=(97/103)², K=k²=(.9802μ)²/2, M=μ² and C=12/13. Require expected signed mean at least q k C per accepted trial. Maximize the smaller eigenvalue of efficient local Fisher information for the two phase angles per accepted trial. Keep both settings, signed product and zeros. The settings are independent fair bits and the two analyzer angles are chosen before those bits as in IF3000. Allow predictable policies with fixed nominal phase point. No extension to arbitrary POVMs, unknown drift or finite-sample risk is intended.

## GD3001B · PROVED · Rational kernel
Let x,y be the cosines of the two residual angles (not the random setting bits). Write X=1−x², Y=1−y² and

    D=1−K(x²+MXY), R=D²−4K²Mx²XY, T=1−Ky².
    a=qK/2 [(X+Mx²Y)D−4KMx²XY]/R
    b=qK/2 [MXy²D/R+Y/T].

These are the known-nuisance Fisher diagonals. In the first setting branch the two means divided by k are x±μ sin A sin B. The first derivative divided by k is −sin A±μ x sin B, the second ±μ sin A y. Averaging their squares divided by one minus squared mean over the two signs gives the R terms by common denominator. The second branch contributes only Y/T. Both denominators are positive since |x±μ sin A sin B|≤√(1+M) by Cauchy and K(1+M)<1. Each diagonal is unchanged by taking absolute cosines, which can only increase the mean qk(x+y)/2. Thus the whole upper-bound search reduces to the unit square.

## GD3001C · PROVED · Global dual test
For any 0≤r≤1 and h≥0 a sufficient upper certificate U is

    r a + (1−r)b + h(x+y−2C) ≤ U

everywhere. Indeed nuisance projection can only decrease information, and the smaller eigenvalue is bounded by the indicated convex combination of diagonals. The expected constraint makes the added term nonnegative after averaging. Conditional scores are martingale differences since the action kernels are parameter independent given the history. This proves the same bound for adaptive policies by averaging over their histories, including stopped policies normalized by expected accepted count as in IF3000B. The two reflected-design construction below has diagonal efficient matrix by IF3000D's sign symmetries: reflection of one residual exchanges the second setting labels in the first branch only and reverses precisely one phase derivative. Averaging independent reflections cancels cross and nuisance terms. This works also at x=1 by relabeling the fair bit even when the reflected angle is unchanged.

## GD3001D · PROVED · Feasible design
Use the pair of cosines (x,y)=(.91673674136,.92394271208) with probability

    w=(1+z−2C)/(1+z−x−y)=398211639/843006047,

and (1,z) with z=.85105491248 otherwise. Independently reflect the offsets ±arccos at fixed nominal centers. The constraint holds with equality by substitution. Take the smaller of the two weighted diagonals. This is an achievable lower bound, not a claim that the rounded design is an exact maximizer. Compactness in the convex reduction guarantees an optimum. For unknown centers a diverging sublinear pilot as in IF3000C gives the limiting values at the stated nuisance point: the first configuration has nonzero cosines and sines, and its opposite sign cells identify both k and kμ locally. Their derivatives are linearly independent because the second branch has zero cross derivative and nonzero k derivative. The zero mass identifies q separately. Hence the nuisance block is nonsingular and the efficient limit follows by continuity. This gives a limiting constraint, not exact finite-budget calibration.

## GD3001E · NUMERICAL · Uniform polynomial certificate
[Exact replay](checks/control.py), [output](experiments/control.txt). Choose r=.19144155248, h=.46096971293. The optimum in inverse radians squared lies strictly between

    L=.09001282333 and U=.09001282335.

The script checks D against L. It multiplies the slack in C by RT to obtain a polynomial of bidegree (5,7). For power coefficients p_kl the degree (n,m) Bernstein coefficient at i,j is the sum of p_kl times binom(i,k)binom(j,l)/(binom(n,k)binom(m,l)) over k≤i,l≤j. This follows by expanding the binomial expectation of falling factorials. Since Bernstein basis functions are nonnegative and sum to one, positive coefficients suffice. Clear a common denominator, bisect by midpoint averaging, and transpose axes at each step. Each successive row of adjacent sums represents the corresponding midpoint averages times two to the row depth. Left and reversed right endpoints give child coefficients by splitting the binomial draws into the two half intervals. The bit shifts normalize every endpoint to the same positive factor 2 to the split degree. All 87 terminal rectangles pass, maximum depth 34. No mesh interpolation or numerical root assumption enters the bound.

The guaranteed smaller eigenvalue improves by 80.4–80.5 percent over the optimal compressed value and 17.7–17.8 percent over the symmetric full design. Multiply by [η(2−η)/2]² per attempted round, which costs two injected pairs. Ratios are unchanged.

## GD3001F · NO-GO · Symmetry of the design
Equal offsets at C with independent reflections are strictly suboptimal by E. Moreover any mixture supported only on equal positive cosines need not be assumed optimal by exchange symmetry: the first branch carries the transverse product and the second does not. Only the specific symmetric benchmark is excluded here. Gains in smaller eigenvalue need not improve both original full-record coordinates.

## GD3001G · OPEN · Remaining comparison
Determine which settings remain optimal with unknown visibility and a finite pilot budget. Compare against a broader measurement class and the complete 2610.16702 text before priority claims. No universal uncertainty theorem is inferred.
