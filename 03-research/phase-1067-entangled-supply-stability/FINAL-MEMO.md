# CLOSED · Entangled auxiliary supplies with a mean charge budget

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/charge.py), [receipt](experiments/charge.txt). Reopen [1066](../phase-1066-finite-reservoir-stability/FINAL-MEMO.md) route 2. Replace finite orbital dimension by total incident particle number in both the branch weighting and the vacancy estimate. Priority OPEN.

## ECS1067A · PROVED · Uniform statement

Fix N projected triples at the common origin, 0<d<1, and probability at least s>0 of terminal rank below N. With independent auxiliary input of mean particle number at most H, passive rotations, classical feedforward, arbitrary vacuum ports and destructive single-mode counts, the deficit from 3Nd/4 is bounded below by a positive function of N,d,s,H. It is uniform over arbitrary entanglement within the supply, orbital dimension and finite tree depth. The entire supply is prepared independently before the experiment. Used electrons cannot be returned. No coherent address or interacting gate is allowed. The claim does not cover an infinite filled sea or the physical thermal Fisher matrix.

First take a pure auxiliary vector ψ of charge j. Put m₀=3N, M=m₀+j, and let I embed the full signal Fock space by adjoining ψ and all vacuum ports. All input vectors then have at most M particles. The embedding includes the empty-bank directions needed to apply the score. Use the notation of FRS1066B–D with effects compressed by I. Fix a classical seed.

## ECS1067B · PROVED · Weights that survive conditioning

Pull measured orbitals back to orthonormal rows on each branch. For any subset S of past clicked rows write A_S for their annihilator product in chronological application order and w_S for the product of their previously assigned weights. At the current unit row v choose

    t = max( ‖projection_signal v‖², max_S ‖a(v) A_S I‖² / w_S ).

The empty product is included. Here a(v) is the CAR annihilator. Inductively all ratios are at most one and ‖A_S I‖≤√w_S. A zero weight row cannot click and may be ignored on that path. It is orthogonal to the signal and annihilates every initial vector, so along orthogonal rows its vacancy projection acts identically.

On a no-click chain the past clicked rows are fixed. For any S, summing the squared operator norms in its numerator over the chain is bounded by the sum of squared Hilbert–Schmidt norms. On every input basis vector Bessel's inequality for occupation numbers gives at most M times the squared norm after A_S. Summing over 2^m₀ basis vectors bounds the sum by M 2^m₀ w_S. Thus on each no-click chain

    Σ t ≤ T = m₀ + 2^M M 2^m₀.

There are at most M clicks on a positive path. In particular this bound does not count all orbitals in ψ. The subset maximum is needed because removing a previous clicked row in a perturbation can change the conditional probability of the next click. The receipt checks an equal superposition of disjoint occupied pairs: a partner's weight rises from 1/r to one after its mate clicks even at unbounded Slater rank r.

Let w be the product of actual click weights. For vacancy projection Q onto the span of prior vacant rows and A the clicked annihilator product, the compressed prefix effect is

    F = (A I)* Γ(1−Q) (A I),

where Γ takes direct sums of exterior powers. This follows by commuting the orthogonal vacancy tests past the annihilators and projecting all remaining particles off the vacant rows. In particular p_F≤w. The FRS1066B antichain argument now gives exceptional mass at most τ W₀+δ/ε with W₀=Σ_{l=0}^M T^l. On every retained path p_F≥τw and descendant deficit δ_F≤εw. No upper bound on the number of empty tests is used.

## ECS1067C · PROVED · Dimension-free perturbation of a prefix

Fix a hidden direction on a retained deficient path, with u the accessible orbital and hidden partner orthogonal to every counted row. For each prior row v set α=|⟨u,v⟩|/√t≤1. Put h=1 for a click and h=t for a vacancy. Define U=Σ hα² over prior rows. In particular U≤M+1 by orthogonality on vacancies. For the next row use α without a subscript. Interpolate prior rows by applying D_z=1−(1−z)|u⟩⟨u| for 0≤z≤1.

For the normalized parent or occupied child let C_z be the product of clicked annihilators on I divided by the square root of their weight product. In the child keep the next clicked row fixed initially. Then ‖C₁‖≤1 and C_z is affine: two replacements by a(u) give zero by anticommutation. Its slope norm is at most Σ_click α_i ≤ √(M U), since after deleting any clicked factor the remaining product obeys the subset bound, including the next click when present. Move a(u) to the output to see this estimate. For a child term replacing the next annihilator by a(u) with its normalized coefficient stripped off, the norm is at most one and the slope is zero.

Set G_z=Γ(1−D_z Q D_z) on sectors up to M. This is a contraction even away from the physical endpoint. Since ‖Q u‖²≤U, the first and second one-body derivative norms are at most 2√U and 2U. Differentiate each tensor factor before restricting to exterior powers to get

    ‖G′_z‖ ≤ 2M√U,     ‖G″_z‖ ≤ 4M² U.

The normalized effects at z=1 equal C₁*G₁C₁. At z=0 use the same expression with interpolated rows, defining a positive rest-only parent F₀. Interpolated rows need not be orthogonal: these expressions are algebraic interpolants, not asserted instruments. With L₀=4(M+1), all product norms ‖C_z‖ are ≤L₀, also if the next row is stripped of its u component. By the product rule every such bilinear expression C_z*G_z C̃_z has first and second derivative norms bounded respectively by

    J√U and J U,     J=32(M+1)² L₀².

These bounds include different clicked products on the two sides when expanding the next row. In particular ‖F/w−F₀‖≤J√U.

Use W,V for the local difference and vacuum commutator tests of SPA1064B. The occupied child's normalized expression at z=0 splits into the rest-only next insertion, two mixed terms, and α² n(u) F₀. W kills the rest and mixed terms. Its value on the last term is α²(V(F₀)+i Tr ρ F₀)/2. Here ρ is the signal state. For the first derivative at zero of the rest-only insertion, W also vanishes: a derivative of a clicked row gives one local field, and a derivative of Γ inserts a one-body cross term between u and the rest. Explicitly 1−D₀QD₀ is block diagonal and identity on the local plane spanned by u and the missing partner. Differentiating its exterior powers replaces exactly one factor by a map from u to the rest or back. On the local exterior algebra these are one annihilation or creation tensored with rest operators, up to parity. This can also be seen by normal ordering the finite-rank vacancy expansion, where one replaced field is the only local field. The local parity cancellation is exactly that of PAR1063A. The fixed-charge auxiliary compression preserves even parity.

Taylor remainder for that term costs at most 2NJ U under W. The mixed and pure next terms cost at most 12NJ α√U beyond their zero-order values. Restoring the parent in V and its expectation costs at most (2N+1)J α√U. Therefore FRS1066C's prefix estimate holds with C=32(N+1)J:

    |W(F₊/(wt)) − α² V(F/w)/2 − i α² p_F/(2w)| ≤ C(U+α√U).

This step is where a dimension-dependent count of auxiliary orbitals would otherwise enter.

## ECS1067D · PROVED · Closure and charge truncation

Write η=√(δ_F/w), η₊=√(δ_F₊/(wt)), m=min(d,1−d). The prefix residual argument of FRS1066C yields

    α² ≤ B(U+η+η₊),    B=32 C²/(m τ²).

Along the path Σ h≤Z=M+(M+1)T. On vacant chains Σ t η₊²≤ε by summing disjoint occupied alternatives and dividing by the chain start weight. On actual clicks the next prefix is retained. Hence iteration of U_next=U+hα² gives

    U_final ≤ B exp(BZ) (Z+M+(M+1)√T) √ε.

At a retained deficient leaf use the [1055](../phase-1055-collective-hole-bound/FINAL-MEMO.md) hidden bound with any allowed b>0 and r=(1−d)/3. The positive F₀ ignores both local modes. Tracing out their initial occupations as in FRS1066D gives

    ε/b ≥ r τ − (1+r) J √U_final.

For fixed τ>0 this fails at sufficiently small positive ε, uniformly over orbital dimension. Thus deficient paths lie in the exceptional mass.

Finally dephase the independent supply by particle number (all effects preserve total charge and the signal is gauge invariant), resolve each sector into pure components and condition also on classical seeds. Revealing labels only improves Fisher information and preserves average deficiency probability. Charges above ceil(2H/s) have probability at most s/2. Use the largest M through this cutoff, τ=s/(4W₀) and a common sufficiently small ε. Averaging the exceptional bound gives Δ≥εs/4 for the original record. The proof also works for a trace-class supply on countably many orbitals by finite charge spectral decomposition and the same contraction bounds.

This rules out bounded mean auxiliary charge as a route to saturation in the destructive model. The constants do not establish an experimentally useful gap. Reusing a counted occupied mode or using an instrument that does not resolve individual occupations changes the resource argument. Next determine whether a nondestructive count is equivalent to paying for a fresh electron on each occupied outcome.
