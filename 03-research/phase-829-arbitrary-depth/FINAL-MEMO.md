# CLOSED · No positive power even along one increasing access sequence

## Record check

Use the quadratic definitions and excess identity of [824](../phase-824-bayes-restriction/FINAL-MEMO.md), the qualitative continuity theorem of [825](../phase-825-uniform-bayes-stability/FINAL-MEMO.md) and the robust obstruction MOT1 of [828](../phase-828-motzkin-obstruction/FINAL-MEMO.md). The difference from MOT2 is that only the aggregate scalar moments must be classical. An orthogonal sector can ensure that while every accessible record still incurs a cost on the obstructed sector. [Search limits](bibliography/). Priority open.

## DEP1 · PROVED · Arbitrary finite matching with a protected obstruction

Fix an integer d≥2. Extend the MOT1 functional through degree 2(d+2) by repeating the Schur complement step in MOT2: at stage j from 4 through d+2 set degree 2j−1 to zero and degree 2j to a sufficiently large multiple of uniform circle integration. The degree j homogeneous Gram block is then a multiple of a positive definite matrix, since vanishing on the unit circle implies vanishing identically by homogeneity. All cross blocks are fixed. This gives strict positivity on squares through polynomial degree d+2 and preserves both sign symmetries.

On the resulting polynomial space H₀ through degree d+2 use self-adjoint a₀,b₀ acting by multiplication on degrees through d+1, completing by adjoint off-diagonal blocks and zero complementary diagonal. They are odd under simultaneous sign reversal. Use D₀=P_S/6 with S the space through degree two. Any word of length ≤d acts on S by ordinary multiplication. Thus Gram entries of such words in D₀ are given by a real signed moment functional m through degree 2d, explicitly m(f)=sum_e ℓ(|e|² f)/6 for an orthonormal basis of S. It has mass one and is sign invariant. MOT1 gives a constant κ>0 for the sum of the two squared readout errors on D₀, independent of d: compress effects to the original degree-three subspace, which contains S and both images of S. No extension of a measurement outside that subspace changes these tests.

Take the grid G={−d,…,d}² with uniform weights u_g. Evaluation on it is injective on polynomials of total degree ≤2d by applying the univariate root bound along both axes. Its real transpose is surjective, so m has signed weights v_g there. Average weights over the sign group without changing m. Choose fixed 0<λ<1 sufficiently small that p_g=(1−λ)u_g+λv_g>0 for every point. All constants may depend on d.

On H=H₀ direct sum ℂ^G put a,b equal to the preceding pair plus diagonal grid coordinates on the second summand. Use D=λD₀ direct sum (1−λ)diag(u). Its word Gram entries through length d agree with those of the positive grid law p. Yet for any H-valued POVM the squared readout error Q_D from MOT1 is at least λκ. Indeed compressing the effects to each summand splits the cost exactly because both test operators and D are block diagonal. This argument allows arbitrary coherent measurements between sectors.

## DEP2 · PROVED · Commuting full scores at depth d

Purify D to Ω in H tensor an ancilla of dimension rank D. Lift a,b by identity. The map from polynomials through degree d in the grid space L²(p) to their action on Ω is isometric by DEP1. Extend it to an isometry of the entire grid space into the product, possible by dimension. Transport the two coordinate multipliers and extend by zero on the unused complement, giving commuting self-adjoint A,B. On the image of polynomials of degree ≤d−1 these coincide with a,b respectively.

Let P_j for 0≤j<d project onto the successive orthogonal polynomial layers (degrees ≤j minus degrees ≤j−1), and P_d onto everything remaining. In particular P₀ projects onto Ω. Both full operators have blocks only between layers differing by at most one by degree growth and self-adjointness. Each layer trace of each is zero: simultaneous grid reflection preserves every layer, extending by identity on the unused complement, and negates both operators.

For 0<t<1 define

    Z = sum_j t^(2j) rank P_j,     W = sum_j t^(2j) P_j / Z,
    Hθ = A cos θ + B sin θ,        δ = t/[4(d+1)²(1+||A||+||B||)],
    ρθ = W + δ {W,Hθ}.

Here braces denote the anticommutator. The states have trace one. Conjugation of Hθ by W to powers ±1/2 costs at most (d+1)²(||A||+||B||)/t by the block support. Thus the perturbation after congruence by W inverse square root has norm ≤1/2. Every state is faithful. The full scores for uniform angle and cosine/sine targets are δA,δB by averaging, and commute. The restricted algebra is the first tensor factor. Its angle family is identifiable for small t since the coefficient matrix of expectations of a,b divided by 2δ tends to the positive definite grid second moment matrix as W tends to P₀.

Write L_d,J_d for the BRS1 costs. Separate reporting with δa,δb gives

    L_d ≤ δ² t^(2d) tr[P_d ((A−a)²+(B−b)²)] / Z

because all earlier layers agree. For any shared record rescale its reports by 1/δ. Retaining only the P₀ term in the positive squared full excess gives at least δ² λκ/Z by agreement on Ω, partial trace and DEP1. Hence L_d+J_d is at least this large. Zero reporting bounds the same sum by δ²(||A||²+||B||²). For each fixed d and sufficiently small t,

    0 < L_d ≤ C_d t^(2d+2),       c_d t² ≤ J_d ≤ C_d t²

for positive finite constants. Zero L_d would place both full scores in the restricted algebra by faithfulness and force zero penalty. Therefore any proposed exponent α>0 fails upon fixing d with α(d+1)>1 and then taking t to zero. No estimate uniform in d was used.

## DEP3 · PROVED · One fixed family and increasing accessible algebras

Use the countable von Neumann direct product of the full matrix blocks for d≥2 with observed central label of probability w_d=2^(1−d), independent of θ. Recursively choose a fixed small t_d in each block. Write l_d=w_d L_d and j_d=w_d J_d. Impose

    l_d ≤ 2^(−d),     l_d ≤ l_(d−1)/2 for d>2,
    j_d ≥ d (2 l_d)^(1/d).

These are feasible by DEP2 since (d+1)/d>1. This fixes one experiment. The normal state family is smooth in predual norm since its only angular coefficients multiply cosine and sine and their block norms are summable after weighting (each coefficient is a half difference of states). Its mean is faithful. Its full bounded commuting scores are the block scores by the normal equations; boundedness also follows directly from δ. For access N_k retain full blocks d<k and restricted first factors for d≥k. The algebras increase and their union is strongly dense by finite truncation in the direct sum representation.

Both costs add with block probabilities. Indeed each POVM projects to a POVM in every block and conversely a sequence of cube POVMs defines one by coordinatewise assembly, with normal countable additivity by summability against predual elements. Separate and joint risks thus minimize blockwise. Therefore

    0 < L(N_k) ≤ 2 l_k,      J(N_k) ≥ j_k ≥ k L(N_k)^(1/k).

For every fixed α>0 the ratio J(N_k)/L(N_k)^α diverges, since eventually 1/k<α and L(N_k)<1. Both costs still vanish by bounded loss and the vanishing tail weight. The full explained square is fixed and positive. The hard part of the signal is confined to increasingly rare blocks. This is consistent with qualitative stability and does not give a finite discontinuity.

Tensoring everything with an unchanged sigma-finite type III factor in a faithful state preserves all laws and costs by adjoining or slicing the spectator as in 827. The direct product retains its center. This does not assert a factor exhaustion with physical local dynamics.

## OPEN

Find a useful non-power upper modulus, or a resource constraint restoring a power law. The construction prices neither electronic control nor thermal preparation. It resolves a uniform obstruction for two-target classical records only. No independent priority, continuum device or general recovery theorem follows.
