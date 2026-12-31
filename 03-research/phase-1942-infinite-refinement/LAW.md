# Protection without a normal norming state
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1941 A](../phase-1941-frame-criterion/LAW.md), [1939 A–B](../phase-1939-frame-separation/LAW.md). Reopen 1941-1. A refinement is a positive ultraweakly countably additive operator measure F with prescribed total X. Deletions are positive submeasures D≤F setwise with D(Ω)≤eI, 0<e<1. All physical labels remain available until deletion. No extra quantum memory. This is total operator calibration.

## IR1942A · PROVED · Single-effect equivalence
Let X be an effect on a separable Hilbert space with full B(H) access, ρ a normal state with p=ρ(X)>0. A refinement satisfying

    ρ(D(Ω)) ≤ ep for every admissible D

exists iff ‖X‖=1. The constant is sharp by D=eF. If ‖X‖<1 then D=min(1,e/‖X‖)F disproves the inequality.

If X has a unit eigenvector h at one, the trace-class operator √X ρ √X/p−|h⟩⟨h| (ρ identified with its density) has zero trace on supp X. It has a basis with zero diagonal: take a maximal orthonormal zero-expectation family by inclusion, using unions of chains. The compression to its orthogonal complement has zero trace by completing to a basis. If that complement is nonzero, either the compression vanishes or it has expectations of both signs and hence a zero expectation by continuity on a two-dimensional span. Either contradicts maximality. Use the basis v_j to form effects |√X v_j⟩⟨√X v_j|. Each deleted part is a scalar fraction, so its ρ mass equals p times its h expectation. Sum and apply the budget.

Now assume norm one without an eigenvector at one. Every normal state has expectation strictly below one by spectral integration. Choose unit h_k in spectral subspaces above 1−1/k, k≥2. Then h_k tends weakly to zero since these projections decrease strongly to zero. The vectors w_k=√X h_k also tend weakly to zero and their norms tend to one.

Diagonalize the positive trace-class T=√X ρ √X on supp X, completing its kernel, in a basis v_j. On the product space Ω of independent fair signs s_j with probability μ let U map v_j to s_j in L²(μ); this is an isometry on supp X. Set V=U√X and

    F(B)=V* 1_B V.

Its total is X and ρ(F(B))=p μ(B) by diagonalization and |s_j|=1. Every positive submeasure D is V*1_B f V for one measurable 0≤f≤1. Indeed, on sums of 1_B Vξ define the positive form by matrix entries ⟨ξ,D(B∩C)η⟩. Refining into disjoint cells bounds it above by the L² inner product in quadratic form order. It therefore descends to the span and extends continuously. The span is dense since ran √X is dense in its support and bounded indicator multiples of s₁ span a dense subspace. The representing positive contraction commutes with all indicators by intersection, hence is multiplication by its value on the constant one (test indicators to obtain 0≤f≤1). This proves the representation even for attacks not initially specified as scalar thinning.

For every fixed bounded f,

    ∫ f |U w_k|² dμ → ∫ f dμ.

For a bounded cylinder function on the first m signs, split at m. The first m coefficients vanish in the limit, the tail has conditional mean zero and conditional second moment equal to its squared coefficient norm, tending to one. For general f approximate in L² by cylinder functions (finite cylinders generate the product sigma algebra). Uniformity of this approximation error in k follows from ∫|U w|⁴≤3‖w‖⁴: expand finite sums, retain only paired indices and bound each of the three pairings by ‖w‖⁴, then use the same bound on differences to pass to L⁴ limits. Thus testing D(Ω) on h_k gives ∫f≤e, and ρ(D(Ω))=p∫f≤ep. The sequence is independent of the attack. No interchange of a limit with a supremum is needed.

## IR1942B · PROVED · Frame attainment and a limitation of countable compact refinements
Keep the finite tight frame, e and success S of 1941, with an arbitrary separable type I auxiliary and normal τ. Exact attainment of S is equivalent to existence of n norm-one effects summing to I with ρ_i(X_i)=p. Necessity follows by the individual attacks and equality in the local bound in 1941 A applied to the attaining design itself, without compactness. Sufficiency follows from A applied separately to each effect and its own state, followed by uniform fallback. Unlike 1941 the existence of a sequence approaching S need not imply attainment, by [1940 C](../phase-1940-mixed-ancilla/LAW.md).

For norm one without eigenvalue one, no countable refinement consisting of compact effects can satisfy A. Take a finite partial sum Y with ρ(Y)>0, then 0≤Y≤X and Y is compact. For small t>0,

    ‖eX+tY‖ = e+o(t).

Indeed choose unit vectors within t² of the supremal expectation. Their X expectations tend to one and they tend weakly to zero: the projection onto X≤1−δ has vanishing mass for every δ>0 and the complementary spectral projections shrink strongly to zero as δ decreases. Compactness kills their Y expectations, proving the upper estimate, with lower bound by positivity. Delete fractions e+t on the finite set and e elsewhere, rescaling all fractions by e/‖eX+tY‖. These are admissible for t<1−e and yield mass ep+tρ(Y)+o(t)>ep. This does not exclude countable refinements with noncompact effects.

## IR1942C · PROVED · A fully occupied example
Take the two qubit Z and X bases together (n=4,d=2,p=1/2). On a countable ancillary basis put mass 3/5 at index zero and mass (1/5)2⁻ʲ at each of (j,+),(j,−), j≥1. Define diagonal B with values 1/2 at zero and 1/(j+2), 1−1/(j+2) on the pair. Both B and I−B have mean 1/2, norm one and no eigenvalue one. Give the Z projectors ancillary factor B, the X projectors I−B. These four effects sum to I, have correct probability 1/2, and A–B attain S with full operator access. This statement concerns that fixed coarse design. It does not exclude other optimal designs with eigenvectors.

## IR1942D · PROVED · Central calibration criterion and strict contrast
Instead allow only matrix fields over a standard probability space (Ω₀,τ), with inputs constant P_i and ancillary integration against τ. Calibration is on the entire field algebra. In the same small positive budget range, even the supremum equals S iff one can measurably assign to almost every sector an orthonormal basis selected from the frame such that each ray is selected with probability p.

For sufficiency measure the assigned projections within each sector and report their indices. These are global projections. Any deleted subeffect is ≤e times its projection by compression. For necessity take a sequence approaching S and its coarse effects X_i(z) as in B. By 1941 A the integrated correct probabilities tend to p, fallback to uniform and decoder impurities to zero. Write a_i(z)=Tr P_i X_i(z) and b_i(z)=‖X_i(z)‖. In addition to ordinary thinning use the attack with fraction

    e[1+(1−b_i(z))] x_i(y)

on record label y in sector z. It defines a submeasure by multiplying the integrated x_i-weighted measure by the central coefficient, which is ≤2e≤1. Its total is bounded by eI since b(2−b)≤1. In the success expression of 1939 B the extra loss is at least

    e[(1−q_i) ∫(1−b_i)a_i dτ − J_i].

As the ordinary attacked successes tend to S, the integral must tend to zero. Also Σ∫Tr[(I−P_i)X_i] tends to zero. On the compact space of finite matrix POVMs the sum of these nonnegative continuous defects vanishes precisely at basis selections. Indeed zero first forces each X_i to be a multiple of P_i by the complementary trace, then each nonzero multiple must be one. Summing to identity implies orthogonality by testing each selected ray. Thus distance to the finite set of selections tends to zero in probability by compactness (if empty, a positive minimum precludes convergence). Replace each field by a measurable nearest selection with deterministic tie breaking. The integrated inclusion probabilities still tend to p by boundedness.

Attainable inclusion vectors form a closed set: assign one of finitely many bases on each atom, giving a compact image of a countable product by uniform tail summability. On the nonatomic remainder all mixtures are attainable by splitting into sets of prescribed masses (equivalently use the continuous cumulative distribution on a real standard Borel representation). Add these compact sets. This proves exact selection from approximate equality. For C the atom of weight 3/5 exceeds p, making selection impossible. Thus even the optimized supremum on the central algebra is strictly below the factor optimum, for identical nominal coarse effects and inputs restricted to that algebra.

## IR1942E · NUMERICAL · Boundaries
[Script](checks/control.py), [output](experiments/control.txt) test sign moments and the atomic obstruction. This is not a finite simulation of the diffuse receiver. The proof requires operator domination on all states, an ideal measurable record, and the specified algebra. General non-type-I factor refinements and implementation costs remain open.
