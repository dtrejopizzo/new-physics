# Incidence costs for the missed projection

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DC](MIXING.md) with separate endpoint costs and a rank decomposition on connected components. [BR](HIGH-RATE.md) supplies the original high-rate line. A trial mixing coefficient .04 failed at the rank-one corner, and the first two-dimensional frame example had a singular site block. The corrected [replay](checks/incidence.py) uses another rotation and checks the [margins](experiments/incidence.txt). None of the spectral trials below is a measured Fisher value.

## AP1827DD · PROVED · Two local prices

Use the same directional mean F of the coupled local relaxation, missed block Q, trace t and B=Tr(Q−Q²) as in DB. Then

    F ≤ 1−t/6−3B/100.

If Q has rank at most one or operator norm at most 7/16, also

    F ≤ 5(4−t)/18−B/10.

The replay uses DB's tangent proof with targets C−st−pB for (C,s,p)=(1,1/6,.03) and (10/9,5/18,.1). Both decrease in every spectral coordinate. Use the exact origin tangent on boxes touching zero and the exact rank-one tangent on the equality corner. The same intermediate derivative bounds and quadratic Bernstein majorants apply. There is no large-eigenvalue shortcut here. The respective covers take 123 leaves for the first claim and 52 and 4 for the norm and rank cases of the second.

## AP1827DE · PROVED · Edge capacity and graph exclusion

Form the undirected graph of the missed projection R, joining different sites i,j with R_ij nonzero. Let h_i be the multiplicity of eigenvalue one in Q_i. Define A_i=I−Q_i. For each edge write C=R_ij, Z=A_i^{−1/2} C A_j^{−1/2} with inverses on support, and define

    c_ij=Tr(C* A_i⁺ C)+Tr(C A_j⁺ C*).

For each connected component with n sites and missed rank r,

    r = Σ_i h_i + Σ_edges c_ij,      0 < c_ij ≤ rank R_ij.

Indeed idempotence gives Σ_{j≠i} R_ij R_ji=A_i−A_i². Tracing against A_i⁺ gives t_i−h_i. The same identity implies C vanishes on the right kernel of A_j and has range in the support of A_i. Positivity of the two-site compression of I−R gives ||Z||≤1 by the Schur complement. Let P be the range projection of Z*. Then

    c_ij = Tr(Z*Z A_j)+Tr(Z* A_i Z).

The first term is at most Tr(P A_j). For the second, C*C≤A_j−A_j² implies Z* A_i Z≤I−A_j. The left side is supported on P, so its trace is at most Tr(P(I−A_j)). This proves the rank bound without requiring commutation. The replay checks the identity on a six-row rational isometry with noncommuting site effects, embedded by adding two wholly missed local orbitals per site.

Write M=Σ_i B_i within the component. Its contribution to NJ above the rank allocation 5(4n−r)/18 is bounded by

    (r−n)/9 − 3M/100
    ≤ (Σ h_i + Σ_edges rank R_ij − n)/9 − 3M/100.

This follows by summing DD before dividing by N. Therefore a positive component must have r>n+.27M. With rank-one edges, a tree with at most one fully missed local orbital in total, or a connected one-cycle graph with none, is excluded at every coupling strength. This includes trees with high-degree vertices. The conclusion applies component by component even with arbitrary collective readout by the additive upper relaxation. Whole omissions have zero excess exactly. In a component where every site has h_i≥1 use [CD](FULL-TRIPLES.md) instead. At half budget any global strict premium needs at least one component passing these tests. A complete graph of weak edges need not have large c_ij just because it has many edges.

## AP1827DF · PROVED · Which edges can carry a premium?

Partition each component in the following order. Assign the DD second-price sites with h_i=0 to C first, take E to be the remaining DC-eligible sites and put all other sites in O. The remaining O includes the triple sites. Write m(X,Y) for the sum of squared Frobenius norms of blocks across distinct classes, counting each edge once, and m(X,X) for internal edges also counted once.

Use [CH](REVERSE-CUT.md) for the triple sites and coupled local prices elsewhere. The excess above the rank line on this component is at most

    (Σ_E B_i − Σ_C B_i)/10
    = [2m(E,E)+m(E,O)−2m(C,C)−m(C,O)]/10.

Indeed B_i is the total incident squared mass. Each E–C link cancels between its endpoints. Sites in O cost at most the line by CH and DC. Thus even an extensively mixed network cannot gain if every edge incident on E leads to C. A global premium h requires at least 10Nh in the sum of 2m(E,E)+m(E,O) across components that pass DE. The argument uses adjacency and rank, not an assumption of weak coupling.

## AP1827DG · NO-GO · The scalar tests leave a four-site core

On four sites use distinct mutually orthogonal local orbitals for the three incident edges per site. On each edge of the directed four-cycle miss one unit vector with endpoint squared weights 31/32 at its tail and 1/32 at its head. On each of the two remaining edges miss an equal superposition. These six vectors are orthogonal. Each site has spectrum (31/32,1/2,1/32,0), no local omission and all six edges have rank one. Add one wholly omitted copy to attain rank ten on five sites. This example can be repeated at arbitrary batch multiples.

The padded mixing is 159/640. DE has r−n=2 in the active component and leaves a positive allowance. All four sites are in E. On their common spectrum the specific DB midpoint-free trial evaluated at the spectrum itself (BU base and best interpolation with the third direction) exceeds the local target 25/36 by more than .017, as checked exactly. Thus those scalar tests plus the graph inequalities leave this geometry undecided. This is neither a lower bound on the optimized relaxation nor a physical gain. The next test should retain the edge-resolved constraints on this core, including arbitrary orientation of each site's three incident vectors relative to the two input branches.
