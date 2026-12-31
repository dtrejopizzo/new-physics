# CLOSED · Clock noise as an indistinguishable source channel

## Record check

[508-1](../phase-508-digital-gated-ports/FINAL-MEMO.md) reopens with a differential source clock. [Search](bibliography/). Priority OPEN. Symmetry, edge witnesses, trace completion and numerical tolerances are post-design. Time is in Nyquist units π/B for physical angular half-bandwidth B. Work in the envelope band [−π,π] after a common positive carrier shift.

## TSM1 · PROVED · Sharp trace cost of translation

Let U_t translate a wavefunction to ψ(x−t), and T_t denote conjugation by U_t. The frequency generator is bounded multiplication by angular frequency on the entire band Hilbert space. Define S(t)=sin(min(π|t|,π/2)). Then for trace distance D,

    sup_ρ D(T_t ρ,ρ) = S(t).

This also holds with an arbitrary idle ancilla. For |t|≤1/2 the purification overlap is an average of exp(−iωt), with real part at least cos(πt). Trace distance contracts under discarding the purifying system. For larger shifts use the unit bound. For sharpness take a normalized sum of equal orthogonal smooth spectral bumps narrowing around ±ω₀ inside the band, ω₀=min(π,π/(2|t|)) for nonzero t. At the boundary take a one-sided limit. The overlap tends to cos(ω₀ t). At zero shift every state attains zero. For 0<|t|≤1/2 attaining the nonzero bound requires endpoint spectral atoms, impossible for square-integrable packets. For |t|>1/2 equal translates of the same narrow bump at the two interior frequencies achieve zero overlap exactly.

It follows that on any Hermitian trace-class X,

    ‖(T_t−1)X‖₁ ≤ 2 S(t) ‖X‖₁,

by decomposing into positive and negative parts and normalizing each nonzero term.

## TSM2 · PROVED · Sharp symmetric jitter cost

Let J have a symmetric law with second moment at most σ², and Aρ=E T_J ρ. Then

    sup_{law,ρ} D(Aρ,ρ) = S(σ)².

For a symmetric two-point law at ±t use the exact superoperator factorization

    (T_t + T_{−t})/2 − 1 = (T_{t/2}−T_{−t/2})²/2.

The Hermitian trace norm bound in TSM1 applies twice, since the difference on the right is a translate of T_t−1. Thus the distance is at most S(t)². Mix over |J| and use Jensen: S(√x)² is increasing and concave on x≥0 because before saturation its derivative is π² sin(2π√x)/(2π√x), decreasing to zero by differentiating sin u/u on (0,π), with constant continuation of the function thereafter.

For σ≤1/2 take equal bumps approaching ±π and equiprobable shifts ±σ. On shrinking supports U_{±σ} differs from the corresponding constant phasors by a norm error bounded by σ times the maximal frequency displacement from the respective endpoint. In the two-bump limit the diagonal populations stay 1/2 and the off-diagonal 1/2 is multiplied by cos(2πσ). Half trace norm of the difference tends to (1−cos(2πσ))/2. For σ≥1/2 use the allowed law at ±1/2. At σ>1/2 the interior construction in TSM1 at t=σ also gives a mixture supported orthogonally to the original. For 0<σ≤1/2 the supremum cannot be attained: Jensen requires |J|=σ almost surely, and the first trace inequality in the factorization is strict for a normalized band state. This theorem compares a jittered state with its unshifted input, not two arbitrary unknown jitter laws.

## TSM3 · NO-GO · Exact record ambiguity

Keep the trusted probe clock fixed. Suppose the source tag is reported at x+τ+J before gating and binning, with |τ|≤β and independent fresh shifts of the same law for all source delays, ports and commands. First set the phase response constant in time. Then the full marked source law equals the law with an exact clock and source T_τ Aρ. Indeed all path kernels shift both arguments together and every probability is linear in ρ. Loss, digital clipping and adaptive scheduling preserve equality. Input energy observations are identical because translation leaves the spectral diagonal invariant. Separate reference trials cannot break this equality. It would be invalid to assume the trusted probe automatically samples the differential source error.

With fixed shift alone, opposing candidate shifts ±β can conceal source states separated by S(2β) in supremum: take the second source translated by 2β from the first. This is also the upper diameter if the complete effective density operator is known, since the relative shift is at most 2β. With symmetric jitter alone, an unknown pure packet and its random translation mixture give indistinguishable explanations with distance approaching S(σ)² by TSM2, one clock noisy and the other exact. Hence worst expected source error is at least half the respective separation by the triangle inequality even with arbitrarily many records in these models. These are unrestricted band lower bounds. For any fixed approximating pair and positive leakage tolerance a sufficiently long common window works by integrability. No sharp lower bound at four cells is asserted.

## TSM4 · PROVED · Paid digital risk with phase before reporting

Now allow the GTP response q_d to be Λ-Lipschitz on the entire true-time range contributing to the gate, with identical physical response on probes and sources. Clock displacement occurs after port selection. Outside events are assigned null according to reported times only. Keep the calibrated probe timing, gate weights, independent gain trials and all other [GTP](../phase-508-digital-gated-ports/FINAL-MEMO.md) assumptions. Write Y=τ+J and ρ'=T_τ Aρ. The unsigned source law uses ρ'. The signed positive-lag density after removing gain is

    E[q_d(x−Y) f_d(x−Y)],    f_d(x)=ρ(x,x−d).

Multiplication by the conjugate expected probe cell phase differs from perfect correction by at most Λ(h+|Y|) pointwise as a multiplier inside this expectation. Minkowski over shifts and the signed-lag slice bound in DPC2 give combined L² residual ≤Λ(h+β+σ), since translation preserves the slice bound. The diagonal is unsigned. The oracle mean squared Frobenius bound one still holds by contraction and Jensen over shifts. All second moments in GTP3 still use at most unit total tag mass. The effective source remains band limited, so GTP2 applies to its unmodulated slices. This gives the same noise quantity W and gain bound v.

Do not assume ρ' has the original concentration. For the random cardinal projection P_U complete the compression of any state ξ by

    C_U(ξ)=P_U ξ P_U + tr((1−P_U)ξ) I_N/N.

This is a trace-preserving quantum channel to the span, implemented by projection and replacement on failure. It contracts trace distance. Projecting a Hermitian estimate in Frobenius norm onto densities is invariant under addition of any real scalar identity, since the difference in squared objectives is constant on trace one. Thus in comparing to C_U(ρ') one can add the unknown scalar completion to the raw estimate for analysis only. Nonexpansiveness then charges only the reconstruction error relative to the raw compression. Compare C_U(ρ') to C_U(ρ) at cost ≤S(β)+S(σ)², and C_U(ρ) to ρ at expected cost ≤√ε+ε/2 by DLY3. The resulting expected trace distance is at most

    √ε + ε/2 + S(β) + S(σ)²
      + √N/2 [N/(π²P²) + 4h² + Λ(h+β+σ)
          + √((1+4√v/η₀⁵)W + 4v/η₀⁶)].

The pure translation cost is dimension independent. The phase mismatch term can still grow with aperture. In particular symmetric jitter alone need not give quadratic risk for an arbitrary Lipschitz phase response.

## TSM5 · PROVED · Combined finite example

For the 240-cell GTP4 setup the [check](checks/smear.py) and [receipt](experiments/smear.txt) give expected trace distance below .449339 for β=.010, σ=.050 in normalized time units, with 100000 total attempts. These equal one fifth and one full clock cell respectively. Rows report shift and RMS ceilings in thousandths and risk ceilings in millionths. The check uses S(x)≤πx. These are sufficient bounds with exact input weights, not measured hardware limits.

## TSM6 · PROVED · Smooth phase and the cusp obstruction

If q_d has derivative of modulus ≤Λ and derivative Lipschitz constant M uniformly on the line, replace Λ(h+β+σ) in TSM4 by

    Λ(h+β) + (M/2 + 2πΛ) σ².

Indeed at u=x−τ expand q_d(u−J) around u with remainder ≤MJ²/2. The constant term pays Λ(h+β). In the linear term subtract f_d(u) from f_d(u−J) because E J=0. Its joint signed-lag L² difference is at most 2π|J| by the slice band and Plancherel. The probe multiplier has modulus at most one. This argument needs only centering for the phase term, while TSM2 uses symmetry.

A mere Lipschitz bound cannot yield a uniform quadratic pointwise correction. Take q(x)=exp(iΛ|x|), τ=0 and shifts ±σ. At x=0 the exact-phase discrepancy before binning is (exp(iΛσ)−1) times the average of f_d(±σ). For a packet with f_d(0) nonzero (for example a sufficiently narrow-band sinc centered at zero) its modulus divided by σ tends to Λ|f_d(0)|. This is a pointwise obstruction only, not a lower bound on integrated risk.

## OPEN

Which phase and clock diagnostics can distinguish actual state mixing from timing noise?
