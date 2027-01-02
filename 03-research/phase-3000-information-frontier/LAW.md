# A sharp local information frontier for a compressed Bell record

## Record check
[Design](DESIGN.md), [priority lead](bibliography/), [online protocol](../phase-2999-online-angles/LAW.md), [sorter](../phase-2995-relational-sorter/LAW.md), [visibility](../phase-2996-hidden-modes/LAW.md), [graph](../phase-2633-repulsive-witness/LAW.md). Reopen 2999-7. The general link to Bell metrology and compression is already described in the cached abstract of 2610.16702. The specific example uses the earlier 12/13 dither. No priority claim.

## IF3000A · CONDITIONAL · Experiment
Use the continuum graph and simultaneous pilots at π with ideal flags and working final detectors. Keep independent whole-electron losses η before sorting, common fixed overlap μ at both stations and bath contrast λ=p²+(1−p)². Set u=η(2−η)/2, q=(η/(2−η))² and k=λμ/√2. A paired round succeeds with probability u². Given success the signed score H is nonzero with probability q. Retain all zeros. Assume 0<η≤1 and 0<μ≤1 with k<1/√2 for regularity. Unknown constant q,k and cross amplitude kμ may be fitted as nuisance parameters.

Choose both analyzer angles predictably with recorded randomization before independent fair bits x,y. Let A,B be true phase minus analyzer angle. The full signed record keeps angles,x,y,H. The compressed one computes H before deleting y, including from controller memory. Given a nonzero score its binary mean in the full record is

    x=0: k(cos A + (−1)^y μ sin A sin B)
    x=1: k cos B.

Indeed aligned graph stabilizers XZ, ZX and YY have expectation one, the other transverse products and ZZ vanish. Dephasing costs μ per transverse factor. The signed product cancels the y sign for x=1. Erasing y removes exactly the sine product. This model excludes general drifting masks. The criterion is mean witness strength, not a fixed rejection probability.

## IF3000B · PROVED · Adaptive upper bound
For a required mean H at least w per accepted trial, 0≤w≤qk, put c=w/(qk). The largest possible smaller eigenvalue of the efficient phase Fisher matrix per accepted trial in the compressed experiment, locally at a specified phase point, is

    q k² (1−c²) / (2(1−k² c²)).

For a binary mean m, summing the two squared log derivatives gives gradient outer product divided by 1−m². Thus with nuisances fixed each conditional matrix is diagonal with entries q f(cos A)/2 and q f(cos B)/2, where f(t)=k²(1−t²)/(1−k²t²). The conditional scores have mean zero and therefore add in Fisher information even for adaptive settings. Differentiate at fixed realized histories, with parameter-independent action kernels. Nuisance projection cannot increase information. The smaller eigenvalue is at most half the trace. Average over both axes, trials and histories and apply Jensen since

    f''(t)=−2k²(1−k²)(1+3k²t²)/(1−k²t²)³.

The pooled mean cosine is at least c and f decreases on [0,1]. This proves the bound. For a fixed number of attempted paired rounds use u² times the information and u²w as the mean constraint with failure score zero. The same proof weights eligible histories by success. For a capped stopped schedule use expected number of accepted trials and ratio of expected total score to expected accepted count. No conditioning on eventual completion is implied.

## IF3000C · PROVED · Attainment and cost
At the nominal phase point take independent equiprobable offsets ±arccos c on both axes. Diagonal entries coincide and all cosines equal c. Reflection of either residual together with relabeling its sign leaves compressed means invariant and reverses that phase derivative. Nuisance scores are even, so projection costs nothing. Scores absent from the likelihood contribute zero nuisance span. This proves local attainment, including the endpoints as score identities. With an unknown phase point, a growing sublinear pilot block using the two orthogonal quadratures of each stabilizer estimates the directions consistently for positive visibility by bounded sample means. Freeze the remaining axes at the estimated centers with fixed offsets. Bounded continuity gives convergence of the known-nuisance average Fisher matrix and mean. For interior c the identifiable compressed amplitude has positive limiting information, cross terms tend to zero, and the zero probability score is orthogonal. Thus the efficient limit also follows. This asymptotic implementation assumes a chosen dither, with its corresponding limiting w. It does not guarantee the exact constraint at finite budget. A disjoint mixture of full alignment and quadrature at the same average cosine is strictly worse in trace by strict concavity for 0<c<1.

## IF3000D · PROVED · Keeping y improves both directions
At the same symmetric design with 0<c<1 the full efficient information exceeds the entire compressed smaller-eigenvalue frontier in both directions. Reflect A and interchange y at x=0. This preserves the distribution under reindexing at the nominal design while reversing only the A derivative. Similarly for B. Thus both phase scores are nuisance-orthogonal and mutually orthogonal in the full record as well.

The chain rule adds the information of y given H,x and offsets. At x=0 and H=h in {−1,1}, the conditional mean of (−1)^y is

    h L/(1+h M),   L=kμ sin A sin B,   M=k cos A.

A direction losing no information must annul its derivative for both signs. Hence (1±M)dL∓L dM=0, giving dL=dM=0. Since L≠0, sin A≠0 and cos B≠0 these equations force both angular increments to vanish. All cells have positive probability. The gain is therefore positive definite, with identical physical measurements, expected witness and attempt costs. No statement of full-record optimality follows.

## IF3000E · NUMERICAL · Matched instance
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). At η=.97, p=.99, μ=.98 and c=12/13, mean H is between .556 and .557. Per accepted trial in inverse radians squared, the compressed optimum lies between .049870 and .049871. Keeping y gives diagonal entries between .076462 and .076463 and between .093195 and .093196. Ratios lie in (1.533233,1.533234) and (1.868759,1.868760). Per paired attempt the smaller eigenvalue rises from about .01245 to .01908 after counting failures. One attempt uses two injected pairs. These are local information values, not finite-sample accuracy gains.

## IF3000F · NO-GO · Maximal score
At w=qk both cosines must be one almost surely. Even the cross term has zero first derivatives. Under regularity neither signed record has first-order phase information there. This does not exclude higher-order inference or general measurements.

## IF3000G · OPEN · Full frontier
Optimize the y-retaining design globally, with calibration and the same expected witness. Audit 2610.16702 in full. No independent novelty, hardware or universal uncertainty conclusion follows.
