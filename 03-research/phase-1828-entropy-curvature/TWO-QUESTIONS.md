# Two incompatible questions suffice for the full-access supremum

## Record check

[Design AI](DESIGN.md), [AD pencil](CLASSICAL-LABEL.md), [AH dual certificate](OPTIMAL-FACTOR.md), [AE comparison](FULL-ACCESS.md), [source check](bibliography/). Reopen 1828-34 with fixed list length two. Searches for circle reports and regular polygon recovery in research and context did not locate this comparison. Replace the growing simplex by a regular polygon. The low-weight reference eigenvector and near-neighbor exclusion are material to the proof. Priority open.

## EC1828AI · PROVED · Sharp two-question coefficient

For exactly two noncommuting bounded centered symmetric scores, full access and a shared Fisher-trace-maximizing readout, the least uniform coefficient in

    I ≤ C (K−F)

is C_* of AD, including if only type III factors are allowed. Here I is the integrated squared score error with the recovery rotation retained, F the attained classical Fisher trace and K the summed entropy curvature. AD already gives the upper estimate for arbitrary finite-curvature velocities. We prove sharpness with finite faithful models of growing dimension and then lift them. We do not fix the number of outcomes or demand a uniform positive lower bound on K−F.

### Parameters and reports

Fix an interior maximizing u of AD. With its g,v,h put

    r=exp(−2u),   a=(C_*−v)/(C_*−h),   α=(a−1)(1+r).

Then 0<r<1, a>1 and 0<α<1. Indeed with z=tanh²u, the series g=Σ z^j/(2j+1) gives 3g<2+1/(1−z) by comparison from degree two onward. Thus 2(h−v)<1−h, and α=(1+r)(h−v)/(C_*−h)<1.

Take n≥3 equally spaced unit vectors q_i on the circle and diagonal Y_l with entries q_il for l=1,2. Let p be the uniform unit column, P=pp*, S=1+(r−1)P, Z=Tr S=n−1+r. Use the reference S/Z and the tangent matrices of AH's common dual certificate with

    B_ij = α(q_i+q_j)/(2n) if cyclic index distance exceeds m=⌈n^(3/4)⌉,
           zero otherwise.

This is a vector of two entries. The edge condition follows from equal radii. Each Y_l has zero reference mean, and each B_l has zero diagonal. The scores x_l=Y_l+J_S⁻¹ B_l with J_S X=(SX+XS)/2 are centered. The two-parameter affine model exists on a neighborhood of zero by faithfulness. The coordinate PVM returns predictions Y_l, and F=1 since every report has unit length.

### Uniform dual positivity for every report

For b∈R² not a vertex put R=|b|, d_i=|q_i−b|, G_ij=(q_i−b)·(q_j−b)/(d_i d_j), H_ij=(1−R²)/(d_i d_j). Use subscripts far and near to zero out the complementary entries under the above cutoff, including the diagonal in near. After dividing AH's D(b) by d_i and d_j its matrix is exactly

    1 + (r−1+α)G/n − α G_near/n + α H_far/n.

Indeed (q_i+q_j)·(q_i−b)=(q_i−b)·(q_j−b)+1−R². The Gram matrix G is positive of trace n, and the absolute row sums of G_near are at most 2m+1.

We claim ||H_far||≤n+o(n) uniformly. Remove the first point on each side of the direction of b in angular order, assigning points to half circles with disjoint endpoints. For R=0 choose any direction. For R=1 the matrix is zero. Otherwise

    f(θ)=|1−R²|/(1+R²−2R cos θ)

is decreasing on [0,π] and has integral π there. For R>1 invert R, then use the geometric Fourier series 1+2Σ_{j≥1}R^j cos(jθ) for R<1. On each side the remaining sample values times 2π/n are bounded in sum by the integral, using the preceding angular mesh interval for each. Thus on the remaining indices Σ f_i≤n. The absolute entries of H_far there are dominated by √f_i √f_j, giving operator norm at most n by Cauchy–Schwarz.

For an omitted index i and a far neighbor j the angular distance of j from the direction of b is at least 2π m/n for all sufficiently large n, since i is within one mesh interval. Now |1−R²|/d_i≤1+R. If R≤1/2 or R≥2 then (1+R)/d_j≤3. Otherwise d_j²=(1−R)²+4R sin²(θ_j/2) gives (1+R)/d_j=O(n/m) uniformly by the chord bound on [0,π]. Hence all omitted rows and columns together have Frobenius norm O(n^(3/2)/m)=o(n). This proves the claim without exchanging limits at a vertex.

The scaled dual matrix is consequently bounded below by

    [1+min(0,r−1+α)−α−o(1)] 1 = [min(r,1−α)−o(1)] 1.

For all sufficiently large n this is strictly positive uniformly. Undo the scaling and use continuity to include the vertices. The certificate in AH proves global optimality over arbitrary POVMs. In fact the unscaled lower bound is a positive constant times diag(d_i²), so every optimal measurement refines the coordinate PVM up to null events.

### Scores, incompatibility and ratio

Use the unnormalized symmetric norm Tr S X² for squared lengths here. Write QX=PX(1−P)+(1−P)XP. Since p*Y_l p=0, the uncut B_l is α QY_l/2. The squared Hilbert–Schmidt error summed over l from deleting nearby entries is at most α²(2m+1)/n by counting entries. Since S≤1 and J_S≥r on Hilbert–Schmidt space,

    x_l = Y_l+(a−1)QY_l+e_l,    Σ ||e_l||_HS² ≤ α²(2m+1)/(nr²) → 0.

For v_l=Y_l p the two vectors are orthogonal with squared norms 1/2 by the first two circle harmonics. Relative to p and its complement the ideal scores scale only the off-diagonal blocks of Y_l by a. The complementary block of their commutator is therefore

    (a²−1)(v₁v₂*−v₂v₁*),

since the original Y_l commute. Its operator norm is (a²−1)/2. The actual commutator differs by o(1) in operator norm by the Hilbert–Schmidt bound and uniform boundedness of the ideal scores. Thus incompatibility persists in operator norm. If the scores commuted, their joint spectral measurement would attain W. Here the sharper numerical distinction follows directly from the score residual below.

The modular frequencies are zero and ±u in half-log units. The sum of squared QY_l lengths is 1+r. The prediction operator for the PVM is a real orthogonal projection, so AD gives exactly the two quadratic forms A and B for K−F and I with no additional defect. On the zero sector both are squared differences, hence o(1) before normalization. On Q the pair approaches (a QY_l,QY_l) in summed norm. Consequently with w=(a,1)ᵀ,

    Z(K−F) → (1+r) wᵀ A w > 0,
    Z I     → (1+r) wᵀ B w,
    Z(W−F) → (1+r)(a−1)².

The last equality uses the projection residual. The quotient tends to C_* by the eigenvector equation. Tensoring each instance with an unchanged faithful type III factor and taking the tensor readout preserves all costs, optimality by slicing and the commutator norm, as in AF. This proves the claimed supremum.

## Scope and next audit

The operator commutator stays large on a sector of vanishing probability. In fact the reference is real symmetric and both scores are real symmetric, so the expected commutator is exactly zero by transposition. Neither the canonical commutation relation nor a fixed nonzero normalized mean commutator is realized. The construction settles the number of questions, not physical contrast. The next distinction is between algebraic noncommutation and a preparation constraint priced in the reference state.
