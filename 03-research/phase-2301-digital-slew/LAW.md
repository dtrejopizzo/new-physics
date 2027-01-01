# Fixed slew, variable shapes and a unitary family of hidden coherences

## Record check
[2300](../phase-2300-fixed-tone-memory/LAW.md) imposes a fixed analytic tone range. [2296](../phase-2296-sea-contrast/LAW.md) gives matched subtraction. [Screen](bibliography/) remains incomplete. Exponents in the allocation are sufficient analytical choices. No priority assertion.

## DS2301A · CONDITIONAL · Experiment
Keep 2300A with B≥200 and η>0 fixed, n matched blocks, one empty Markov level per rail and terminal bits only. Replace its tone menu by any complex piecewise linear digital coupling with zero endpoints, fixed positive peak and Lipschitz ceilings, and integrated squared norm at most log(4/3). Settings for both rails are chosen before the block. Use independent fresh gauge-invariant negative-frequency backgrounds as there. The scalar capture vector v is the conjugate coupling times exp(−∫_t^1 |b|²/2), so ||v||≤1/2 and ||v'||₂ is uniformly bounded. Conversely the inverse formula of 2300A implements sufficiently small rows of uniformly bounded slope within strict slack. Time is in aperture units.

## DS2301B · PROVED · Sharp power
The minimax expected half trace loss for the gated orbital density is comparable to n^(−1/10). The upper construction uses O(n^(1/2)) clock intervals per pulse and O(log n) bits per complex sample. These are sufficient, not necessary. The converse even allows continuous Lipschitz drives under the same limits. This changes the shape class of 2300, not its theorem.

## DS2301C · PROVED · Boundary-corrected probes
For resolution R≥j≥1 and cosine indices k<2j, modify normalized Neumann cosine c_k only on each endpoint strip of length h=1/(8R). On the left subtract c_k(0) times w(t/h), with w(x)=1−4x+3x² on [0,1]. Use the reflected counterpart on the right with c_k(1). These functions vanish at the endpoints, have bounded amplitude and slope O(R). Their analysis map through index 2j−1 has bounded norm since the correction has Hilbert-Schmidt norm O(√(jh)). Its difference from cosine analysis on H¹ inputs is ≤C√j h^(3/2) ||f'||₂≤C||f'||₂/R, since w has zero integral and |f(t)−f(0)|≤√t ||f'||₂. This works with a Hilbert spectator. Tensoring and telescoping gives pair analysis error O(√B/R) in root mean square over a pure-state decomposition of the aperture density. Indeed the other axis has bounded analysis norm and commutes with differentiation on the first axis.

Use 2295 dyadic shells i≤j. The original shell amplitudes have root mean square ≤C√B/i and C√B/j by cosine energy. Thus the i,j block of the modified matrix has trace bias ≤C B/(iR), expanding the two outer factors and applying Cauchy-Schwarz to their norm products. This is a whole-block bound, not an entry estimate.

## DS2301D · PROVED · Digital statistics
For each block entry polarize as in 2300C using locally the sum of two modified probes with a fourth-root phase, scaled by γ/R for a sufficiently small fixed γ>0. Each ideal capture norm is O(1/R) with bounded slope. Take J=n^(1/10). For the resolutions below R≤J. Approximate the inverse coupling by linear interpolation on ceil(J⁵) equal intervals with real and imaginary nodal rounding to a grid of step at most J^−6, preserving zero endpoints. The sup error is O(J^−5), slope increases by O(1/J) and all ceilings hold for large J by slack. The forward exponential formula is Lipschitz in sup norm on bounded sets, so row error is O(J^−5). This requires O(log J) bits per component, assuming generation to the stated rounding tolerance.

The terminal bit probability is at most the squared capture norm by fermionic exclusion. For a pair of rails the joint probability is bounded by the product of those squared norms since normalized orthogonal annihilation modes have commuting occupation projections. Thus the second moment of the matched product is O(R^−4), also for cross-window terms by independence. After polarization with factor O(R⁴) the entry standard error from m repeats per setting is O(R²/√m). Rounding adds O(R J^−5) entry bias by telescoping four factors of norm O(1/R) before rescaling. With n_ij blocks shared evenly over at most C i²j² settings this yields expected trace error

    C i³ j² R² / √n_ij + C i² j R J^−5

by multiplying entry root mean square by O(ij) and square root of smaller rank O(i). The means follow by 2296B even for the rounded rows.

## DS2301E · PROVED · Summable allocation
Keep dyadic i≤j with t=j i^(15/16)/J≤1. Use R=J i^(−3/4) t^(1/4), which satisfies j≤R≤J. Assign floor(c n i^(−1/8) t^(1/4)) blocks with c small enough since the geometric sum of weights is bounded. Each allocation dominates the setting count for large n since i,j≤J and t≥1/J. Rounding down repeats loses at most a constant. The first error in D is at most C J^−1 i^(−5/16) t^(19/8), summable over dyadic j then i. The rounding error is at most C J^−5 J³ since i≤j, ij≤J i^(1/16) and i²j≤J². Summing over O(log² J) blocks is negligible. The bias in C is at most C B J^−1 i^(−1/4) t^(−1/4), which alone need not sum for small t.

**Correction to this provisional allocation.** A decreasing R at small t is unnecessary for statistical summability. Instead use R=J i^(−3/4) throughout. The statistical t power becomes 15/8 but the boundary sum still has a logarithm. To remove it, retain this latter R and use one common modified analysis for the entire horizontal strip at each i, through its largest j. Treat its bias as one rectangular matrix. The error from the left factor times the full right strip is O(B/(iR)) since the strip starts at i, with total squared mass ≤C B/i² by the geometric sum. The right factor error times the left obeys the same bound by C applied through the largest j. The strip error is therefore summable in i. Reflect strictly upper blocks and hermitize diagonals (subtracting a diagonal block costs at most the strip norm again). Omitted blocks cost ≤C B/J by summing B/(ij) for j>J/i^(15/16), then summing i^(−1/16). Positive normalization as in 2296D proves the upper rate. The corrected R is used for every implementation claim.

## DS2301F · PROVED · Hidden unitary family
For integer m take the 2300E disjoint-band construction with 8m bands of width 100. There is a subspace of dimension at least 4m with aperture squared norm at least half on every unit vector by the same outside trace bound. Impose orthogonality to baseline g on the line and inside the gate, and aperture orthogonality to the first m Neumann cosines. At least m dimensions remain for m≥1. Choose an orthonormal line basis h₁,…,h_m of such an m-plane. All derivatives in its unit ball cost at most 800m in norm. For every allowed row v the vector of overlaps with these packets has norm ≤C/m by Bessel applied after removing the first m aperture cosines from v and using its derivative bound.

For U in U(m) put H_U=Σ U_ab h_a⊗h_b/√m and prepare

    ψ_U=(g⊗g+α H_U)/√(1+α²),   α=1/(4000m).

This unit vector has joint derivative norm ≤10+√2·800mα, so B≥200 suffices. Pair transmission exceeds one half by 2300E and gated orthogonality. Both one-rail marginals are independent of U. Half trace distance between normalized gated targets is ≥c α ||U−V||_F/√m. Indeed for unit pure vectors the half trace distance dominates the norm of one projected off the other. Before normalization subtract their common baseline. On the orthogonal signal subspace that projection contracts norms by at most a factor loss given by the baseline fraction (the retained norm is at least the baseline norm divided by the total norm by Cauchy-Schwarz). The restricted tensor basis has minimum singular value ≥1/2. All normalization factors are bounded.

## DS2301G · PROVED · Adaptive information bound
At fixed settings each bit effect on the positive one-particle sector equals a common scalar background times identity plus η times the rank-one aperture row effect, by 2296B. It is bounded by I/4. Thus only the joint click probability p depends on U, through a nonnegative term η² |z|² with z the overlap of ψ_U with the two capture rows. Other terms are constant and nonnegative. The other three probabilities have derivatives ±dp and are each ≥p since p≤one quarter of either marginal. With left tangent generators X in a real Frobenius-orthonormal basis of skew-Hermitian matrices,

    Σ_X |∂_X z|² ≤ C α² ||a||² ||b||²/m ≤ C m^−7,

where a,b are the two overlap vectors of F. Indeed XU is a real orthonormal family, so Bessel on real and imaginary parts of the rank-one functional gives the inequality. As p≥η²|z|², the sum of squared log derivatives averaged over outcomes (Fisher trace) is ≤C m^−7 by differentiating |z|². Zero probabilities have zero derivative and are omitted. Blank settings supply no additional information. Conditional score increments have zero mean and hence total Fisher trace ≤C n m^−7 even with adaptive choices. The bound holds with the same filled background throughout.

## DS2301H · PROVED · Group converse and scope
Use Haar U. Decode any output density by nearest target in F (compactness, or use a countable dense approximate minimizer with tolerance tending to zero), yielding unitary V. For history likelihood L and left derivatives ∂_X, Haar invariance gives integral of ∂_X(L ⟨V,XU⟩)=0 with real Frobenius pairing, holding the history fixed. Sum over X and histories. Since Σ X²=−mI (use imaginary diagonal units and the real antisymmetric and imaginary symmetric off-diagonal units divided by √2),

    m E⟨V,U⟩ = E Σ_X (∂_X log L) ⟨V,XU⟩ ≤ √(C n m^−7 · m).

The last inequality uses Bessel and ||V||_F²=m. Randomization can be conditioned on a parameter-independent seed, leaving finite bit histories and smooth likelihoods. For m=ceil(K n^(1/10)) with K sufficiently large the expected pairing is at most m/2. Hence E||V−U||_F²≥m and E||V−U||_F≥√m/2 since the distance is at most 2√m. Nearest decoding and F give the lower order 1/m. This proves B. The proof permits no through-port data or cross-rail interferometer.

## DS2301I · OPEN · Clock tradeoff
The [exact checks](checks/control.py) address exponent arithmetic only. The clock and bit budgets are sufficient. Determine the sharp rate with a fixed update period, or the minimum clock growth for this power. Slew alone is not a bandwidth cap.
