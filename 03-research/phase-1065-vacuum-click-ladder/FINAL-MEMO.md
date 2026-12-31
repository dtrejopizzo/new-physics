# CLOSED · A depth-independent passive obstruction with vacuum ports

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/ladder.py), [receipt](experiments/ladder.txt). Reopen [1064](../phase-1064-stable-passive-access/FINAL-MEMO.md) route 2 by replacing the depth bound with a resource condition. Priority OPEN.

## VCL1065A · CONDITIONAL · Vacuum model

Use the projected common phase of [1063](../phase-1063-passive-access-rigidity/FINAL-MEMO.md) on M=3N input modes, 0<d<1. The K=2N occupied-bank orbitals have independent occupation d. Add arbitrary vacuum modes, passive rotations and destructive individual counts with classical feedback. A clicked electron is removed permanently. Do not inject occupied ancillas, draw on external spectators or reuse detected electrons. Permit any finite depth with no common depth cap. Count partner rank as the dimension granted along the path. This is a subclass of 1064.

## VCL1065B · PROVED · A tree indexed by electrons rather than time steps

Fix the seed and retain all elementary outcomes. At termination refine by counting all remaining modes except one hidden partner j′_D on deficient paths (open the other directions if necessary), and all on full paths. Mark the original deficiency. Along each path pull the measured orbitals back to the initial input plus vacuum. They are orthonormal: a removed output can be parked and future rotations act on its complement. Thus on a deficient path all counted orbitals are orthogonal to its chosen j′_D. No fixed D across paths is assumed.

Project each clicked orbital to the M input modes and write it as length times unit vector v_i. Zero lengths give impossible clicks and may be dropped. Let w_j be the product of squared lengths through click j. Between clicks the successive possible first-hit orbitals follow one no-hit path and are orthonormal. Their squared projected lengths sum to at most M by Bessel. Consequently total w_j at level j is at most M^j, and below any fixed node the corresponding continuation weights sum to at most M per further level. There is at most one terminal no-more-clicks path per node. More than K clicks have zero probability.

At a node just after j clicks restrict its prefix effect to input charge j. It equals w_j times the outer product of v₁∧...∧v_j: all electrons have been consumed, so all earlier vacancies and any unmeasured modes are automatically empty in this sector. Equivalently take the overlap determinant with the orthonormal clicked orbitals before vacuum compression. This identity also holds at a marked terminal with j clicks. Write X_j for that normalized-row wedge projected to occupied-bank Fock space (not renormalized), Y_j for the projection after applying the common symmetric score L to the wedge. Thus X_j is the wedge of occupied projections x_i of v_i, and Y_j replaces one x_i at a time by the occupied projection y_i of the one-body score applied to v_i and sums. Both row norms are at most one.

Choose real l_j minimizing ‖R_j‖ with R_j=Y_j−l_j X_j (zero coefficient at X_j=0). At each fixed level

    Σ_nodes w_j ‖R_j‖² ≤ δ/μ,    μ=min(d,1−d)^K,

where δ is the full information minus refined transcript information. Indeed the charge-j input support density is scalar at least μ. Descendant effects on that sector sum to a rank-one operator, hence are nonnegative multiples of it. Their contributions to the squared score residual of OSS1054A are bounded below in sum by μ w_j ‖R_j‖² even if each uses its own real coefficient. Nodes at fixed level are disjoint. The root has X₀=1, R₀=0 and l₀=0.

## VCL1065C · PROVED · A hidden contraction cannot build up freely

At a marked terminal with k clicks the projected probability is

    w_k (λ_k ‖X_k‖² + λ_(k+1) ‖X_k ∧ a_D‖²/2),

where λ_j=d^j(1−d)^(K−j) up to K and zero above. This includes the possible electron in the untouched direction, whose occupied projection is a_D/√2. The expression is at most w_k ‖X_k‖² since λ_k+λ_(k+1)≤1. In particular terminals with ‖X_k‖<τ cost at most Wτ² in total, W=Σ_{j=0}^K M^j.

On the other terminals all prefix norms are at least τ by wedge contraction. Hence |l_j|≤K/τ. Write H_j=‖ι_a X_j‖ for contraction by a=a_D, with H₀=0. Because j′_D is absent, the components of v_j on a_D and b_D coincide. The one-body score thus gives

    ⟨a,y_j⟩ = −i ⟨a,x_j⟩/2.

This uses common-phase invariance under rotating the chosen hidden direction to a coordinate. Now

    R_j=R_(j−1)∧x_j + X_(j−1)∧(y_j−(l_j−l_(j−1))x_j).

Contract with a. The last scalar term has magnitude at least |⟨a,x_j⟩| ‖X_(j−1)‖/2 since the score difference is real. Using the triangle inequality and the contraction identity for X_j gives

    H_j ≤ B H_(j−1) + 2(‖R_j‖+‖R_(j−1)‖),    B=1+2(1+2K/τ).

Thus H_k²≤16 K B^(2K) Σ_{j=1}^k ‖R_j‖². When summing with terminal weights, descendants of a level j node across all later levels cost at most w_j Σ_{i=0}^{K−j} M^i. To avoid counting these tails K times, sum over j first at fixed terminal level k: the multiplier is Σ_{j=1}^k M^(k−j)≤M^k since M≥3. Summing k gives the bound 16 K B^(2K) W δ/μ on the weighted H_k² sum.

## VCL1065D · PROVED · Uniform modulus and limits

For c=c_D let Q=I−n(c). By the leaf commutator bound of [1055](../phase-1055-collective-hole-bound/FINAL-MEMO.md), keeping just charge k, the marked terminals satisfy Σ w_k ‖Q X_k‖² ≤ δ/(b μ) for any positive b up to C(d) there. Furthermore

    ‖X_k‖² ≤ 6 H_k² + 7 ‖Q X_k‖².

Indeed on the c-occupied part, contraction by a has norm at least 1/√3 times the vector norm (project n(a) to the c-filled subspace). Subtract the contribution of the c-empty part and square. Combining all estimates for deficiency probability s gives

    s ≤ W τ² + (96 K B^(2K) W + 7/b) δ/μ.

The same inequality holds after averaging seeds and replacing δ by the original, possibly larger, deficit. It depends on no count-depth bound. At fixed N and positive s choose Wτ²<s. For N=2, d=4/5, mean rank at most 1.64 gives s≥0.18. With b=1/4 and τ=1/150 the exact receipt certifies a deficit above 10^−37. A trial floor of 10^−35 failed. The scale is not experimentally useful.

Thus arbitrarily many weak vacuum taps cannot approach full common information at fixed positive saving in this model. The proof specifically uses exhaustion of all electrons on the charge-j sector. With filled auxiliary inputs early clicks need not come from the signal. General occupied resources and repeated nondestructive counts remain open. No projected Fisher bound is asserted for the actual thermal state.
