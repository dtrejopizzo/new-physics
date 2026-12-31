# CLOSED · Independent phase noise changes the redundancy law

## Record check

[1089 FEP1–4](../phase-1089-feedback-energy-price/FINAL-MEMO.md) use uniform pinching. [1088 FDT1–2](../phase-1088-feedback-dephasing-threshold/FINAL-MEMO.md) define the row mismatch and small return correction. Use the same FTS5 ensemble, one unflagged wait, and no coherent bypass. [Search](bibliography/) incomplete. [Checks](checks/) test finite algebra only.

## SDL1 · PROVED · Threshold theorem

Use the FEP3 Dirichlet ladder E_j=E₁j² and a mean budget E≥16E₁. Include the case of no cap by setting E infinite. During storage apply independent centered Gaussian phases of variances λ j^γ in radians squared, γ>0 fixed, λ>0 possibly varying with δ. The channel has Kraus operators V=diag(v_j) and √p_j |j⟩⟨j|, where v_j=exp(−λj^γ/2), p_j=1−v_j². Indeed the Gaussian characteristic function factors for distinct indices, and diagonal entries are unchanged. The countable sum preserves trace by diagonal summation. No access to the phases is assumed.

Set R=√(E/E₁), H_γ(x)=Σ_{1≤j≤x} j^(−γ). As δ→0 with M=ceil(nδ²)→∞, gain at least a fixed positive fraction of δ is possible iff

    λ = O(δ H_γ(R))    and    λ = O(δ H_γ(max(1,λ^(−1/γ)))).

The first condition at infinite R is vacuous for divergent sums. Equivalently the following simultaneous conditions apply, with constants allowed to depend on γ and the desired nonzero fraction in necessity.

| Exponent | Budget condition | Even without a cap |
|---|---|---|
| 0<γ<1 | λ=O(δ R^(1−γ)) | λ=O(δ^γ) |
| γ=1 | λ=O(δ log(1+R)) | λ=O(δ log(1/δ)) |
| γ>1 | λ=O(δ) | λ=O(δ) |

Integral comparisons give the table. At γ=1 split necessity at λ=δ. Conversely λ≤Cδ log(1/δ) implies log(1/λ)≥log(1/δ)/2 eventually. At zero noise four levels suffice directly. The noise assumptions concern absolute level indices, not a common uncertain clock.

## SDL2 · PROVED · Weighted converse

In FDT1 notation write l_j for the contribution of row j to l, summed over branches, and L=Σ p_j l_j. The head loss is at least L/4 by applying the pointer estimate to each resolved Kraus component. The V component has nonnegative head loss by positivity of RQM2's L(x) even for subnormalized effects (the reference payoff is allocated by input head mass).

For any of the finitely many report moments f let Z be its operator before pulling through the noise, and D the diagonal proxy with entries f(x_j) as in FDT1, tensored with register identity. The pulled-back difference is

    V(Z−D)V + Π(diag(p_j)(Z−D)),

where Π keeps pointer diagonal blocks. For the second term the summed squared action on head columns is at most Lip(f)² L by the row variance bound and p_j²≤p_j. For the first term restricted to input rows j≤K, triangle inequality over rows in the direct sum of branch Hilbert–Schmidt spaces gives at most

    Lip(f) Σ_{j≤K} v_j √l_j ≤ Lip(f) √(L S_K),
    S_K=Σ_{j≤K} 1/(exp(λj^γ)−1).

For later rows the norm costs at most a constant times min(R/(K+1),v_(K+1)) by FEP3's head tail estimate and the operator norm of V on that tail. This bound also covers infinite R by using the second argument. No row count is multiplied into the tail term.

Pair against the coupled tail maps as in FDT1 and optimize over L≥0. The diagonal proxy still costs O(δ/√M). Thus for every positive integer K,

    gain ≤ C [δ²(1+S_K) + δ/√M + δ min(R/(K+1),v_(K+1))].

Choosing K=ceil(A R) at finite budget and independently K=ceil(A max(1,λ^(−1/γ))) makes the last term smaller than half any required fraction for sufficiently large fixed A. Since S_K≤H_γ(K)/λ and multiplying a cutoff by a fixed constant increases the decreasing sum by at most a constant factor, both necessities follow.

## SDL3 · PROVED · Weighted encoding without postselection

The conditions imply λ→0. Let N=floor(min(R,λ^(−1/γ))/4), eventually at least one. Use four disjoint groups with one level each in every consecutive quartet through 4N. Equalize the four amplitudes in quartet j to u_j=exp(−λ(4j)^γ/2) by additional independent phase randomization after the wait, adding the nonnegative variance difference. The resulting channel has the same diagonal Kraus form. Define

    H=H_γ(N),    w_j=j^(−γ)/H,    s=Σ w_j u_j² ≥ exp(−1).

The two conditions give λ/H=O(δ) by monotonicity and the constant-factor cutoff comparison. In the tetrahedral pointer basis of FEP2 encode each symbol as amplitudes √w_j on its group. This uses at most E even at peak. At return project onto the span of four disjoint matched vectors with amplitudes u_j√w_j/√s. On success decode and apply the FDT2 sign rotation. On failure report the group without rotation.

The V branch passes exactly and preserves the logical state with weight s. A resolved row j in a group passes with probability u_j² w_j/s. The total passed resolved weight per logical input is consequently

    h=Σ (1−u_j²) u_j² w_j²/s ≤ e λ 4^γ/H = O(δ).

The failed resolved weight preserves the group label. All weights are independent of the encoded state. The same sign-independent transition probabilities and initial phases as FEP2 give zero resolved cross payoff, and loss from the resolved head is at most 12 h β². The coherent term supplies at least c₁ s δ β for 0<β≤1, up to O(δ²) tail costs. Taking a sufficiently small fixed β gives the claim without discarding any trial.

## SDL4 · CONDITIONAL · Energy interpretation

If the variance is Γ T (E_j/E₁)^ν with Γ in inverse time and T the waiting duration, then γ=2ν and λ=Γ T. For variance proportional to energy (ν=1), even unlimited levels require Γ T=O(δ). Four suffice in that regime. At ν=1/2 the sum grows only logarithmically. Below that exponent, increasing the mean budget can permit parametrically longer waits up to the second column of constraints. These are scaling statements for independent phases, not a measurement of Γ or a general electron decoherence law. Next test correlated phase noise from a single random timing offset, for which the diagonal Kraus decomposition used above need not hold. No priority or implementation claim.
