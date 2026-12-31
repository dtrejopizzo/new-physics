# CLOSED · Exact measurement concurrence with vacuum bypass
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1482-4. The result prices a resource, leaving conversion to strict statistical advantage open. The 1471 collected four modes enter a passive isometry into any finite number of orbitals with extra vacuum. Write V for the four-dimensional image and P for its orthogonal projection. The two orthonormal gate orbitals are a,b. A controlled sign is followed by occupation signs with probabilities p_j on four labels. Define

    τ=||Pa ∧ Pb||,     t=max(0,2 max_j p_j−1).

Thus τ is the product of the two singular values of the projected endpoint frame, and t is twice the passive distance of the uncompressed gate by 1477 A. Allow arbitrary complete simple-wedge refinements on the expanded two-particle space after the gate, including fresh Slater ancillas and passive feedback. No initially occupied bypass modes. All claims are per copy and at known channel law.

## VB1483A · PROVED · Diagonal wedge pairing
For a positive operator E on the two-particle code define its homogeneous concurrence as the infimum of Σ|B(y_i,y_i)| over E=Σ y_i y_i*, where B is the bilinear wedge pairing in a fixed unit volume on V. Its trace is not normalized. Take a unit Slater output effect word w, initially ignoring its scalar weight. Let x_j be w pulled back by the j-th unitary then projected to the code by the exterior square of P. Thus E=Σ p_j x_j x_j*. The gate acts by reflection in a∧b. For τ>0 choose orthonormal c,d spanning the complement of Pa,Pb inside V. They are orthogonal to a,b even in the expanded space. Set

    D_w=4τ |〈a∧b,w〉 〈c∧d,w〉|.

Each projected sign-only word is simple or zero. The reflection subtracts twice its endpoint coefficient times Pa∧Pb. Squaring under B leaves only the cross term, giving |B(x_j,x_j)|=D_w independently of j. If τ=0 all these diagonal pairings vanish.

For labels differing in one flip, the sum and difference select vacant and occupied branches of that endpoint. Each is simple before projection since the remaining conditional operation is a one-body phase. For labels differing by both flips the combinations with coefficients 1 and ±i are simple: after factoring common signs the controlled sign times (I±i times the double flip) is proportional to a common orbital phase of ∓π/2 on both endpoints. Projection preserves simplicity. Subtracting the two quadratic identities in each case yields B(x_j,x_k)=0 for j≠k.

## VB1483B · PROVED · Exact convex roof and total
The concurrence of E is t D_w. For D_w=0 use the displayed ensemble. Otherwise the four x_j are independent by their diagonal nonsingular pairing. Any other factorization has columns y_i=Σ_j √p_j x_j U_ji on positive labels with UU*=I, by applying a left inverse to both factorizations. The triangle inequality retaining the largest term in each column gives the lower bound t D_w. For attainment, use a four-column normalized real Hadamard matrix with row phases chosen so the squared phases times the diagonal pairings give vectors of lengths p_j D_w after weighting. Their resultant can have length t D_w: align all smaller terms against a dominant term, or close a quadrilateral when no side dominates (the two possible diagonal-length intervals overlap by the polygon inequalities). Each column contributes one quarter of this length.

Integrating over refined effects with weights W gives the exact maximum

    sup Σ W concurrence(E) = 4 τ t.

Indeed completeness and Cauchy-Schwarz bound the integrated absolute coefficient product by one. Attain it by counting in the basis mixing a with c and b with d on balanced splitters, completing arbitrarily. Four relevant words each have both coefficient magnitudes 1/2. For τ=0 the maximum is zero. Coarsening cannot increase the sum by concatenating ensembles. The [receipt](experiments/local.txt) tests the pairing and saturation for full, partial and zero area. No measured sign label is assumed.

## VB1483C · PROVED · An information ceiling
At the worst bath of 1482 let Q=87/1250, C=199/1250, κ=25/199 and H=1/25. Write m=tr E and l₁≥l₂ for the eigenvalues of its real compression to the two-dimensional disk plane. For any unit real direction ξ in this plane,

    2〈ξ,Eξ〉 ≤ m + concurrence(E).

In signed-complement real coordinates a column y has |B(y,y)|=|Σ y_j²|. Choose ξ as first axis and apply reverse triangle inequality, then sum and minimize. Thus 2l₁−m≤concurrence(E). For p=l₁+l₂, the effect contributes H²(l₁−l₂)²/[Qm+Cκp] to the Fisher trace. Drop l₂ from the numerator difference and denominator to upper bound this by H² l₁²/[Qm+Cκl₁]. After dividing by H²/C the excess over l₁ is

    (1−κ)l₁(2l₁−m)/[(1−κ)m+2κl₁].

Since l₁≤m this is at most (1−κ)/(1+κ) times concurrence(E), with zero effects omitted. Completeness gives Σ W l₁≤2. The trace ratio to the passive 4/199 is therefore at most

    1 + 2τt (1−κ)/(1+κ).

The shrinking-prior argument of 1482 gives a corresponding leading minimax lower bound of 199 divided by this ceiling for fixed τ, also for adaptive settings with τ bounded above. Other input charges are parameter blind and can be disclosed to upper bound information. At τ=0 no gain is possible. No general tightness of the ceiling is asserted.

## VB1483D · PROVED · Failure of scalar sufficiency
At τ=1, V contains both endpoints. Vacuum modes outside V can be deferred until readout since the interaction preserves V. Hence 1482 applies to the symmetric s=.4 law. It has t=.1 and optimal leading constant 199. The equally costly (.55,.45,0,0) law at τ=1 has the same maximum concurrence .4 yet admits leading constant at most 1319825/6683. Even the optimized measurement concurrence is insufficient to predict disk gain. The proof uses the same continuum collection in both cases. It does not claim equal performance after optimizing the embedding itself. Next test whether 0<τ<1 can activate the symmetric law, for which this ceiling alone cannot decide strictness.
