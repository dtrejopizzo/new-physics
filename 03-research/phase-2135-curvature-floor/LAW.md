# A simultaneous derivative bound for batched quantum records
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TT2133C–D](../phase-2133-tail-tilt/LAW.md), [RE2134](../phase-2134-radial-equalizer/LAW.md). The tensor extension and shell weights were selected during analysis. Independent priority review pending, including higher-order information inequalities.

## CF2135A · CONDITIONAL · Scope
Take the nominal subexperiment of RE2134A with N=99600, B=83 independent batches of m=1200, the fixed balanced proper rotations, minimum-product bath and fixed gain multiplier. Write s for the three real Bloch coordinates, |s|≤R=100000^(−1/4). Conditional on an independent outer frame, each batch receives a product of affine output triples and yields a classical record by a fixed joint measurement. Arbitrary classical combination is allowed. The score argument requires no input-dependent settings between batches and no surviving quantum memory between them. The apparatus of TT2133 satisfies these conditions when additional faults are set to zero. The later full-record contamination lower bound concerns the two projected families only.

## CF2135B · PROVED · One batch, all derivative orders
For a faithful site state σ_i and real tangent D_i(v) define S_i(X)=(σ_i X+Xσ_i)/2. The squared symmetric score norm of a perturbation X is tr X S_i⁻¹(X). Its sandwiched counterpart is tr X σ_i^(−1/2) X σ_i^(−1/2). For Hermitian X the latter dominates the former by arithmetic-geometric mean in the eigenbasis. The sandwiched form factors on tensor products.

Let G_i be the real three-dimensional Gram matrix of the sandwiched form on D_i. Denote the symmetric score Gram by J_i. For any real v, eigenbasis Cauchy gives

    (vᵀG_i v)² ≤ (vᵀJ_i v) tr[D_i(v) σ_i⁻¹ D_i(v)].

Indeed the entry weights are 1/√(λ_a λ_b), 2/(λ_a+λ_b) and (λ_a+λ_b)/(2λ_aλ_b), respectively. For central state σ₀, positivity at opposite unit inputs implies −|v|σ₀≤D_i(v)≤|v|σ₀. Hence D_i(v)σ₀⁻¹D_i(v)≤|v|²σ₀ by squaring after whitening. Since σ_i≥(1−R)σ₀, the last trace is ≤|v|²/(1−R). By RE2134B and another Cauchy inequality,

    Σ J_i ≤ f I,    Σ G_i ≤ m L I,    f=F/B,   L²=f/[m(1−R)],

where sums are over one batch, F=A/R². The numerical A values below round the earlier bound upward.

Let T_j be arbitrary real symmetric order-j tensors on parameter space with Frobenius norm, and contract them with the ordinary jth derivative of the batch density (no factorial normalization). Terms on different subsets of differentiated sites are orthogonal for the symmetric score form: the inverse S of a term supported on subset U is the local inverse score on U tensored with identities elsewhere, by substitution in the anticommutator. A differentiated site outside U then gives trace zero. For nested subsets reverse the pairing. This includes distinct derivative orders. Order zero is the density itself with norm one.

For j≥2 the contracted derivative on a given j-site subset has factor j! by symmetry and affinity. Its squared score norm is bounded using the tensor product of the G_i on that subset. In the sum over subsets replace the unordered sum by 1/j! times the ordered distinct sum, valid on symmetric tensors. Adding repeated indices only adds positive semidefinite forms. The resulting bound is j! (m L)^j ‖T_j‖². For j=1 retain f instead. Define

    d₀=1,   d₁=f,   d_j=j! (m L)^j   (2≤j≤m).

After measurement the squared L² norm of the sum of the contracted probability derivatives divided by the nominal law is bounded by Σ d_j ‖T_j‖². Apply TT2133C's contraction once to the entire input perturbation, including the order-zero term. Individual classical derivatives need not be orthogonal.

## CF2135C · PROVED · Combining batches
Let P be the transcript law. With the usual contraction of all ordered indices define

    K_k = (k!)² [z^k] (Σ_{j=0}^m d_j z^j/(j!)²)^B.

For every finite list of symmetric tensors U_k of positive orders through N,

    E_P |Σ_k ⟨U_k, ∂^k P/P⟩|² ≤ Σ_k K_k ‖U_k‖².

To see this, scale each batch derivative map by 1/√d_j on its direct-sum input. B makes it a contraction. Their tensor product is contractive by diagonalizing the finite input Gram matrices, and the output space identifies with L² of the product law. On the block of orders (j₁,…,j_B) summing to k, reshape U_k in the indicated groups. Symmetry ensures it lies in the tensor product of symmetric spaces without changing its norm. Multiply by k! times the product of √d_j/j! for those groups. Leibniz's formula gives exactly the displayed derivative sum and the input norm gives K_k. Average over the independent observed frame with the same constants. This step would fail for arbitrary cross-batch quantum readout.

For any bounded vector estimator with mean μ, pair the centered estimator componentwise with this derivative sum. The derivative scores have zero mean. Taking the dual norm, or substituting each component's mean derivative divided by K_k, yields

    risk(s) ≥ |μ(s)−s|² + Σ_{k=1}^N ‖∂^k μ(s)‖²/K_k.

The norm sums over both output and input indices. Common support and finite polynomial dependence hold as in RE2134C. In particular K₁=F and K₂=2B(B−1)f²+2B(m L)². Simply adding separately proved variance bounds would not justify this conclusion.

## CF2135D · PROVED · Radial curvature
Keep the first two orders. Rotate and average the mean as in RE2134C. Convexity and simultaneous orthogonal invariance of the derivative squares preserve the worst-risk inequality. Write the resulting mean as R h(t)n for s=R t n, t∈[0,1], n unit. Then h(0)=0 and F times worst risk is at least the supremum of

    A(h−t)² + 2(h/t)² + h′² + β [h″² + 6(h′/t−h/t²)²],

where β may be any lower bound on F/(K₂ R²). At the first coordinate axis the axial second derivative is h″/R. The six entries with one axial index and two identical transverse indices equal (h′/t−h/t²)/R. All others vanish there. Continuity defines the origin values. The replay uses

    β = 1 / {2A[(B−1)/B + N X₊/(B A · .943)]}

with X₊≥R² and .943<1−R. This is conservative for both settings.

## CF2135E · PROVED · Shell certificate without a polynomial ansatz
On each interval [a,c] of length 1/n let I denote the shell average of h and use bars for uniform averages. Keep independent variables h_a,h′_a,I,h_c,h′_c. Jensen and Cauchy bound the average of the first three terms from below by

    A(I−bar t)² + 2 I²/bar(t²) + n²(h_c−h_a)².

For the transverse curvature, pair (th′−h)/t² with t² to obtain the lower term 6β[n(c h_c−a h_a)−2I]²/bar(t⁴). For h″ use the first three shifted Legendre polynomials 1, 2u−1, 6u²−6u+1, u=n(t−a). Their squared norms in the average are 1,1/3,1/5. Integration by parts gives the three pairings

    n(h′_c−h′_a),
    n(h′_c+h′_a)−2n²(h_c−h_a),
    n(h′_c−h′_a)−6n²(h_c+h_a−2I).

Add their squares weighted by β times 1,3,5 by orthogonal projection. This bound applies to the actual averaged mean without assuming piecewise polynomial behavior. Positive shell weights define a radial prior. A weighted average is below the supremum. Minimize its lower quadratic over all real shared endpoint values and derivatives, independent cell averages and h(0)=0. Enlarging this feasible set is safe for a converse.

## CF2135F · PROVED · Directed elimination
The [program](checks/control.py) constructs each six-dimensional matrix with an augmented constant coordinate at scale 10³⁸. Entry truncation has norm error at most six integer units by row sums, so subtract six diagonal units before applying the positive weight. Keep the three-coordinate right endpoint and constant as the forward message. For each eliminated pivot check positivity and take the Schur complement. The entrywise floor of the divided product induces another error of at most six units in operator norm. Subtract six diagonal units again. Each step bounds the minimum from below for every remaining argument. Replacing the first row and column by a decoupled positive pivot implements h(0)=0. The final scalar divided by scale and weight sum is a lower bound. Approximate back substitution only selects weights for the next trial. The replay recomputes the selected positive prior independently of the search history. No global optimality of that prior is needed.

## CF2135G · NUMERICAL · A strict price of curvature
[Output](experiments/control.txt). There are 192 shells and 180 deterministic prior updates. All losses are in trillionths of squared Bloch error. The first column is an upper witness for the old relaxation, not an achievable risk. Rounding A upward again can only decrease that old relaxed infimum in physical units.

| Capture | First-order witness | Nominal lower | Robust lower | Maximum projected relative saving |
|---|---:|---:|---:|---:|
| .9 | 164356013 | 165868256 | 165928184 | 14.08% |
| 1 | 144712526 | 145847214 | 145907543 | 13.51% |

The new nominal floors strictly exceed even the first-order upper witnesses. Thus mean profiles allowed by first derivatives alone miss a necessary cost in this finite experiment. The robust floor uses RE2134F's twenty ppm replacement attack on the projected families. The relative ceiling uses TT2133G's baseline upper and the common robust lower. It does not establish a positive saving.

## CF2135H · OPEN · Remaining structural question
The all-order inequality is available but only two derivative orders are priced in the numerical result. Determine whether the hierarchy has an attainable equality case under a shared record or a strictly positive measurement deficit. Distinguish losses at the symmetric score step, the tensor majorization and the final decision. Independent priority and the broader four-pillar synthesis remain open.
