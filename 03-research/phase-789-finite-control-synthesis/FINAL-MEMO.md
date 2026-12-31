# CLOSED · Finite synthesis without a lower eigenvalue assumption

## Record check

[788](../phase-788-adaptive-harmonic-readout/FINAL-MEMO.md) treats a finite upstream library. Here compare with the continuous supremum from [787](../phase-787-harmonic-information/FINAL-MEMO.md) in the [782](../phase-782-survivor-frontier/FINAL-MEMO.md) slot dynamics, allowing [786](../phase-786-mask-information/FINAL-MEMO.md) masks even at zero reset. [Search limits](bibliography/README.md), [check](checks/mesh.py), [receipt](experiments/mesh.txt). The vacuum-pilot alternative was added during analysis. The numerical example is a conservative upper construction, not a gate-count minimum.

## FCS1 · PROVED · A root information continuity bound

For an upstream program write R=√λ_max(G) with G from HIN1 for the full downstream record algebra. Suppose every input phase admits a common coupling of two implementations such that the output purifications differ in vector norm by at most δ. A final known rotation within each reported block is immaterial if the downstream algebra is preserved. Then |R−R'|≤2δ.

Indeed for a fixed direction use the two antipodal states with probabilities u_i² and v_i² on any common partition. Their square-root vectors each change by at most δ by the reverse triangle inequality applied to the square roots of the effects on the purifications. The directional score norm is the Euclidean length of coordinates

    f(u,v)=(u²−v²)/√(2(u²+v²)),    f(0,0)=0.

With z=u²/(u²+v²), the gradient squared is [4−3(2z−1)²]/2≤2. Continuity extends the Lipschitz bound through zero. Combine the two vectors and take suprema over measurements and directions. This avoids differentiating an inverse at a changing support.

## FCS2 · PROVED · A finite constrained mesh

Normalize time to [0,1]. Put L=ΛT and S equal to the physical slew limit times T². Work with sums of operator norms over the six slot pairs, not entrywise budgets. Terms vanish when either slot has died. Pair drives start at zero and are absolutely continuous. Consider two classes separately.

* In the fully bounded class include the four single-slot terms in both budgets and enforce the same initial condition. There are D=112 real Pauli coefficients (six times sixteen plus four times four).
* In the SVF class D=96 pair coefficients have those budgets. Local rotations are free, including ideal instantaneous changes of frame. Only pair terms in the laboratory frame are slew constrained. The construction below counts the extra local frame changes explicitly.

Let B be the supremum of R² for one of these classes. For each integer n≥2 there is a finite sublibrary with optimum B_n satisfying

    0 ≤ √B−√B_n ≤ 2C/n,      C=20L+4S+L².

For positive L,S choose coefficient spacing Δ=min(L/n,S/(2n²))/D and K=2 ceil(L/Δ)+1. Include every piecewise linear laboratory drive on n equal cells with knot coefficients on this grid, first knot zero, satisfying the original norm and derivative limits. At most K^(D n) lists are needed. For existence shrink any admissible drive by 1−1/n and round each knot toward zero. Each Pauli coefficient is bounded by its term norm by normalized trace. The total rounding error is ≤DΔ per knot, so amplitude is ≤(1−1/n)L+DΔ and slew ≤(1−1/n)S+2nDΔ. Convexity covers interiors. At all times the norm error is ≤(2L+S)/n by interpolation. For zero L or S use zero bounded drives. These elementary estimates prove the fully bounded result by unitary variation of constants, conditional on every removal history. In particular no discontinuous control is needed in that class.

For the free-local class pass to the interaction picture of the four local unitaries. Removal traces commute with local rotations on removed slots. One can equivalently keep removed slots inert for all pair terms until tracing them at the end. Their subsequent local frames are irrelevant. Final survivor rotations are undone on every reported slot, which also preserves maximally mixed fills and commutes with rail resets. Thus the remaining action is conjugation of each laboratory pair term by a product frame.

First replace the laboratory terms by the slew-feasible list above. In a cell freeze these rounded coefficients at its left endpoint for analysis only. The sum of errors from freezing and later unfreezing costs ≤2S/n in integrated norm. For frozen terms, the time average of the entire tuple of rotated matrices belongs to the convex hull of their compact product-frame orbit. At most 97 frames suffice: any larger finite convex combination has affinely dependent points in dimension 96, so shifting weights along that dependence removes one point while retaining the mean. The resulting set of short combinations is compact and contains limits of simple averages.

Approximate each single-slot frame up to phase by a normalized unit quaternion from the coordinate grid of mesh 1/(4n) in [−1,1]^4. Rounding and normalization give operator error ≤1/n by the quaternion representation of SU(2), in which the norm difference equals Euclidean quaternion distance. Hence the pair conjugation error is ≤4L/n. Round the weights down to multiples of 1/(97n), assigning the residual to one entry, with total absolute error ≤2/n. Use these frames for the corresponding consecutive fractions of the cell, with the actual continuous laboratory drive. A library size bound is

    K^(96 n) [ (8n+1)^16 (97n+1) ]^(97 n).

There are at most 97n product-frame changes, excluding final measurement basis choice. For a cell free of removals the active pairs are a fixed subset. Their first integrals agree up to the frame and weight errors above times cell length. Each unitary differs from identity minus i times its first integral by ≤L²/(2n²), by integrating the unitary equation twice. Thus the cumulative noncommuting remainder costs ≤L²/n. At most four cells contain removals. Discard the averaging comparison in those cells and use 2L/n per cell. Summing the errors by telescoping gives the stated C/n bound on vector distance for each history. The frame sequence is chosen from the nominal control, never from a realized loss history.

The clock law is program independent. Purify with common history flags, including the original offset average, and apply the same downstream isometry for tracing, resets and fills. The vector bound survives. FCS1 yields the claim. In the amplitude-only pair class one can instead average the rotated pair tuples directly on each cell, shrink and round with Δ=L/(nD). Convexity preserves amplitude. Piecewise constant controls with jumps are now allowed. The same removal and unitary remainders give C=20L+L². No slew guarantee is implied in this last variant.

## FCS3 · CONDITIONAL · Relative precision and the cost of selecting a program

Assume the four-electron harmonic source, known lower survival η_* >0, rail resets ≤1/2 and independent maximally mixed bits conditional on any false mask. A passive zero-drive complementary quadrature on full reports has norm at most one and mean amplitude η⁴(1−ε)⁴/2. False bits annihilate the off-diagonal. HIN1 therefore gives √B≥η_*⁴/32 regardless of mask law. Taking

    n=max(2,ceil(128 C/η_*⁴))

gives B_n≥B/4. For L=1, S=2 and η_*=.1 this bound uses 37120000 cells. It establishes finiteness and gives no useful practical size at that specification. AHR3 applies at fixed library size if its shift and analyzer assumptions hold, but has library-dependent calibration costs.

There is a stronger statistical conclusion when all internal dynamics, including survival and reset, are known and only the stationary false-mask law is unknown. Assume the HIN2 shifts are available. Spend floor(N/4) attempts on vacuum, for which the reported set is exactly the false mask. If μ̂ is its histogram, E H²(μ̂,μ)≤16/floor(N/4) by MSI4. For every program and phase, purify the conditional mask outputs identically with amplitudes √μ_F or √μ̂_F on orthogonal flags. The norm distance is H, simultaneously for every program. FCS1 therefore controls every predicted root score by 2H with no union bound or dependence on the library size.

Select a modeled root score within η_*⁴/256 of its finite-library maximum. On H≤√B/32 the true selected score is at least √B/2−4H−√B/8≥√B/4. The exceptional probability is O(1/(NB)). Apply AHR3 to this one chosen program with fresh attempts. Its dimension-dependent calibration and reconstruction constants are independent of the original library length. The diameter bound on exceptions proves HIN2 order for the continuous control optimum with paid mask uncertainty. This argument prices shots, not the classical cost of optimizing or solving the forward model. It assumes score evaluation to the stated tolerance. No large library was enumerated here.

If the bounded single-slot class requires extra physical input phase shifts, their availability is a separate resource for that last statistical conclusion. The deterministic approximation concerns a fixed twirled harmonic experiment. Neither it nor the pilot argument certifies an actual device, and the mask-only argument does not grant a known clock rate when that is itself the nuisance.

Next determine whether survival-rate uncertainty can be learned at a cost proportional to the accessible harmonic energy rather than the much larger precision suggested by a worst-case global channel bound.
