# A sharp finite-menu obstruction on a continuum family
## Record check
[GS](bibliography/), [PW2634F](../phase-2634-packet-windows/LAW.md), [moment convention](../phase-601-moment-minimax/FINAL-MEMO.md). Reopen qualitative invisibility with a quantitative minimax diameter. Priority open.

## HD2659A · CONDITIONAL · Domain
On the detuning band [−1,1] use real even Dirichlet modes e_j(ξ)=cos((2j+1)πξ/2), j≥0. They form an orthonormal basis of the even subspace by the Dirichlet sine expansion after translation. Let λ_j=((2j+1)π/2)². Use unit packets

    ψ± = a e₀ ± i v,   a=√(1−p),   p=||v||²,

with real even v perpendicular to e₀, v in H¹₀, and ||ψ′||²≤M², M≥π/2. This is a continuous infinite-dimensional family. The partners have identical incident time and energy densities because both real even components have real Fourier transforms after carrier removal. Use PW2634's conditioned injection with real L≥l>0, sharp or thermal. At fixed menu measure the supremal incident trace distance (half trace norm) between these conjugates with identical laws. Minimize this supremum over menus giving m scalar event probabilities on independent accepted packets, without a count of herald failures. The upper construction uses an ideal unmodulated sea and unrestricted passive modes in any nonempty open time interval.

## HD2659B · PROVED · Lower bound
The common success denominator has no cross term because L is real. Each event numerator is a bounded Hermitian quadratic form in the incident packet by PW2634B or direct linearity of the unnormalized injection. The difference is proportional to a times one real linear functional of v. In span(e₁,…,e_{m+1}) a real unit vector survives all m constraints. Scale it to squared norm

    q=min(1/2,(M²−λ₀)/(λ_{m+1}−λ₀)).

The derivative form is diagonal, so λ₀+q(λ_{m+1}−λ₀)≤M². The inner product is 1−2q. Diagonalizing the traceless difference of the two pure projectors on their span gives eigenvalues ±√(1−(1−2q)²). Thus every menu leaves distance at least 2√(q(1−q)). This applies also to fixed intervening channels. A finite adaptive tree using fresh single copies inherits the lower bound when m counts all independent branch constraints across the tree: conditional probabilities agree node by node. Counting only settings on one path would be invalid.

## HD2659C · PROVED · Local upper construction
Let T map a band amplitude to the windowed Fourier transform of L times that amplitude. It is bounded and injective by analyticity of the compact-band transform and L≥l. Hence ran T* is dense. For j=1,…,m choose a mode g_j with ||T*g_j−(e₀+i e_j)||≤δ, then count occupation in g_j/||g_j|| on separate trials. The background cancels and the excess probability is |〈T*g_j,ψ〉|² divided by the common injection denominator and ||g_j||². Equality is invariant under that normalization.

For h=T*g_j, equality with a>0 forces Im(conj(〈h,e₀〉)〈h,v〉)=0. At the target vector this expression is −〈e_j,v〉. Perturbing h changes it by at most (2δ+δ²)||v|| by orthogonality and Cauchy–Schwarz. Consequently the first m coefficients carry squared mass at most m(2δ+δ²)². The remaining mass costs at least λ_{m+1}−λ₀ per unit above baseline, hence

    p ≤ (M²−λ₀)/(λ_{m+1}−λ₀) + m(2δ+δ²)².

When a=0 distance is zero. Otherwise maximize 2√(p(1−p)) up to this bound and let δ decrease to zero. Together with B this proves the infimum equals 2√(q(1−q)), including m=0. No assertion of attainment by a finite-norm exact inverse.

## HD2659D · PROVED · Repetition limit
For any estimator of the incident density and identical transcript distributions, the triangle inequality followed by Jensen bounds worst squared trace-distance risk below by q(1−q), irrespective of repetitions of the chosen menu. For fixed M>π/2 the diameter multiplied by m tends to 2√(M²−π²/4)/π by the exact formula. Thus even exact marginal side information cannot remove the finite-menu ambiguity on this family.

## HD2659E · NUMERICAL · Examples
[Script](checks/), [output](experiments/control.txt). At M=3π/2 and m=2 the squared diameter is 5/9. The arithmetic checks do not prove density of the range.

## HD2659F · NO-GO · Scope
A fixed finite menu cannot recover this unrestricted family for M>π/2. This does not contradict [2658](../phase-2658-passive-contrast/LAW.md) on a fixed disk. The upper construction prices exact probabilities only. Mode norms before normalization can diverge, suppressing the observed contrast. No uniform sample efficiency, interacting upper bound or optimal diameter for arbitrary pairs follows.
