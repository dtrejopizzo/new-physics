# Finite departures and a partition-free bound

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827L](EQUALITY.md) with exact two-derivative costs, using both orientations of the coherence. The [finite audit](checks/wedge.py) tests signs and coefficients, independently of the arbitrary-batch argument. Thresholds below were selected after the estimates.

## AP1827M · PROVED · Separable envelope
In the fixed half-budget experiment of AP1827L allow arbitrary N. On each site put δ=Tr K_local and t=4−δ. Use the costs c and D of [TRACE](TRACE.md) and [paired weights](PAIR-TRACES.md). Define

    W(δ) = δ² [(71/25)² + 17δ/2]/16.

Each directional quantum information divided by η² is at most the sum over sites of

    min { 1−t²/(2c),  2/(2+D),  W(δ) }.

Use 1 for either first-order bound at t=0 and zero for the second at infinite D. The minimum can be chosen separately on each site despite collective decoding.

### Raw rows
Use the two graded derivatives of AP1827L. For input pair A and opposite pair B the oriented functional before taking real parts is the test of the vacuum-to-A column with the nested derivatives along the two projected B orbitals, weighted by h and spectator probabilities. It agrees with h times the B,A entry averaged over spectators on retained tests. The conjugate orientation gives the same real tangent after reversing the phase. Each orientation separately needs a factor two in taking the real part.

The two derivatives alternate by CAR, so expand in coordinate wedges i<j. Use full complex columns with state norm and normalize squared row costs by h. For donor orbitals among i,j let n count those belonging to A. The row costs are

| Locations | Cost |
|---|---|
| both donor | 1+4n+8·1[n=2] |
| one donor | (1+4n)·71/25 |
| two different spectators | (71/25)² |
| same spectator, same branch | 181/25 |
| same spectator, different branches | 5 |

For a donor derivative the left term creates on the vacuum bra with unit cost. A right term deletes from A, with input weight ratio 4 for one deletion or 8 for both. Separate spectator sites factor. A single spectator creation on an initial word x has raw coefficient magnitude p(x)+p(x+i), with forbidden weights zero and index i vacant. The two orders add by CAR. Summing its square divided by p(x) gives (.04+.08)²/.04+(.08+.32)²/.08+2·.08+.32=71/25. For two creations on the same spectator the four orders add after anticommuting into a common order, giving the sum of the weights of x, x+i, x+j, x+i+j. Divide its square by p(x) and sum over supported words with both indices vacant. Same branch gives .52²/.04+2·.08+.32, opposite branches give .20²/.04+2·.40²/.08. All decimals are exact.

The tested entry identifies the set of derivative indices from the change of occupation relative to the initial pair-to-vacuum change. For opposite orientations an overlap requires the wedge to be A for input A and B for input B. Only the vacuum diagonal can coincide because the input must be a subset of both disjoint pairs. Its normalized cost is 8. Thus the two local diagonal rows have joint Gram bounded by 25 times identity, using 17+8. The remaining entries are orthogonal. The [replay](experiments/wedge.txt) checks both orientations and all placements on a donor and two spectator sites.

### Exterior mass
Let x be the sum of retained squared norms of the two B orbitals and let P be their 2 by 2 compression of K. The squared norm of the projected wedge is det P≤x²/4. If nonzero, the expected number of donor indices in its squared coordinate weights after normalization equals the trace of the donor projection on the span of the projected vectors. Indeed orthonormalize their column matrix V by V P^(-1/2) and sum squared minors containing each index, which gives the corresponding row norm squared by orthonormality. For donor projection E, V*EV need not equal P² because the donor includes A too. The trace is bounded by δ since the span projection is at most K.

Consequently, with a=(71/25)², the row costs including the joint Gram correction are bounded by a plus 17/2 per donor index. This uses a+17/2≥5·71/25 and a+17≥25. The squared oriented cost is therefore at most h(a+17δ/2)x²/4. Combine orientations with real weights summing to one. Minimizing the weighted squared sum gives the harmonic parallel sum of x² and (δ−x)², at most δ²/8 by convexity of the inverse square, with zero cost if either vanishes. Including the factor two and dividing by 2h gives the bound δ²(a+17δ/2)/16.

### Sharpening the donor count
For the two spans individually the preceding trace estimate can be sharpened in the cost **after multiplying by the determinant**. Write V*EV=P²+Z*Z with Z the cross block between A and B. The unnormalized donor mass is x det P + Tr(adj(P) Z*Z). This additional nonnegative term prevents simply substituting x for δ. We retain δ. The attempted replacement by x is unjustified, for instance when K locally projects onto the equal sum of one orbital from each branch and an additional B orbital. Then P has eigenvalues 1/2 and 1 and the extra term is 1/4.

### Why costs add
Across donors using wedges, distinct negative charge sites and centered local terms are orthogonal as in AP1827L. Across sites using first-order representatives the wrong-branch rule of TRACE applies, also with separate donor weights. For a cross term only a one-external-index wedge can match the reverse of a first-order transfer. At the first-order donor the reversed transition would have to create an intact pair from a single in the opposite branch. The wedge spectator transition adds just one orbital and cannot change that single. Hence even this overlap vanishes, including after Hermitian projection of the first-order representative. Centered local terms on distinct sites are orthogonal. This proves the stated minimum with W.

## AP1827N · PROVED · Finite redistribution
For the partition and active trace interval of AP1827L allow δ≤1/5 on every formerly omitted site. Then

    I(K)/η² ≤ 5N/9 − (1/8−W(1/5)/(1/5)) d.

Indeed use the affine active estimate unchanged and sum W using increasing W(δ)/δ. The coefficient is positive since (8.0656+1.7)/80<1/8. Thus the operator norm neighborhood can be taken to have radius 1/5, independently of N. At that distance from independent equality each formerly omitted trace is at most 4/25, and every active missed trace lies between 1−1/25 and 1+3/25 by testing the original omitted and retained basis vectors. Equality at 5/9 still requires independent balanced triples by AP1827L's active equality argument.

## Open boundary
The minimum is only sufficient. A global improvement must escape these neighborhoods and fail the summed envelope. In particular the intermediate active trace regime near paired traces (1,0) can still frustrate first-order tests when too many sites are active. Next test the two-derivative representation against the first-order one on the same site rather than choosing one.
