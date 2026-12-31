# CLOSED · A laboratory slew price for the square ladder

## Record check

[1092 CES2](../phase-1092-clock-energy-separation/FINAL-MEMO.md) obstructs short spectral support and [1093 MCL4](../phase-1093-mixed-clock-law/FINAL-MEMO.md) supplies the variable-width code. [903](../phase-903-swept-clock-interface/) addresses another interface. Here even exponentially small propagation matters. [Search](bibliography/) incomplete. [Checks](checks/) concern finite identities only.

## SLC1 · PROVED · Scope and time law

Keep MCL1, L=log(1/δ), σ=b L^(−3/2) with fixed sufficiently small b>0 and p=O(δ L^(3/4)). Start storage preparation in a fixed number J≥4 of lowest levels after any local instrument with classical branches. During preparation permit unitary evolution on the waiting ladder with Hamiltonian, in angular frequency units,

    H(t)=H₀+V(t),   H₀|j⟩=ω j²|j⟩,   ω=E₁/ℏ>0.

The domain is the square ladder domain of FEP3. V is Hermitian tridiagonal with independently addressable complex links and real diagonal. All entries have magnitude ≤g and Lipschitz constant ≤s in laboratory time, for fixed g,s>0. Parallel drives are allowed. Use a common worst-case duration bound, no relabelling, intermediate injection, unpriced coherent bypass or postselection. The random wait follows preparation. Control stages are noiseless, with known deterministic phases. Free classical data do not bypass the one-wait protocol.

The necessary and sufficient order of preparation time for a fixed positive fraction of δ in gain is L². Necessity allows arbitrary decoding. Sufficiency also implements the storage decoding rotations within O(L²) time, assuming level-resolved detection. Constants depend on ω,g,s and the clock coefficient. The cost excludes the FTS5 source, the initial instrument, communication and detection time.

## SLC2 · PROVED · Exponential propagation estimate

For a large integer N let m=floor(N/2)>J. Fix any β>0 and let W be diagonal with w_j=exp(β min(max(j−m,0),N−m)). On the ramp links define a Hermitian correction

    C_ij = −V_ij (w_j−w_i)/(ω(i²−j²)),

zero elsewhere including the diagonal. Then [H₀,C]=−[V,W]. The relative norm ||W^(−1/2) C W^(−1/2)||≤c_β/N follows by row sums: each normalized difference is 2 sinh(β/2) and each denominator at least ω(2m+1). The derivative obeys the same estimate with s replacing g almost everywhere. Also ||W^(1/2) V W^(−1/2)||≤3g exp(β/2) by row and column sums. Hence

    W/2 ≤ W+C ≤ 3W/2,
    ||W^(−1/2) (C' + i[V,C]) W^(−1/2)|| ≤ c'β/N

for N sufficiently large, where c'β denotes a constant depending on the fixed parameters and β. For a unit input supported below m, differentiation cancels the potentially large first commutator and Gronwall yields

    ||1_{j≥N} ψ(T)||² ≤ 2 exp(−β(N−m)+2c'β T/N).

This is uniform in the number of driven links. For domain justification first work on finite truncations above N. The bounded perturbations have norm ≤3g and converge strongly after truncation. In the interaction picture the time-ordered series converges absolutely on every finite time interval by the exponential series, with strong convergence termwise by dominated convergence. This passes the bound to the full ladder and its tensor extension by an untouched reference. Only the finitely many ramp entries need differentiation.

## SLC3 · PROVED · From tiny amplitudes to a time converse

Suppose along a subsequence T=o(L²). Put N=floor(η L) for a small fixed η>0. The proof of CES2 applied at this fixed fraction gives a Gram lower eigenvalue at least

    exp(−C_b N (1+log(L/N))−O(log N))

provided b η^(3/2)≤1. Choose η small enough that this exceeds exp(−L/2) eventually. The Gram upper norm is ≤N. Thus CCT3 gives o(δ) gain on the first N levels, even with ideal decoding and after adding independent noise (simulate it locally). This use of a small fixed fraction precedes choosing β.

Take β>12/η in SLC2. The omitted amplitude is o(δ) uniformly since T/N=o(L) even for this fixed large β. Project the prepared state onto j<N, replacing failures by the ground level and forgetting the flag. For a pure input with any reference the trace distance is at most the omitted amplitude plus its square by splitting the vector into its two components. Convexity extends this to the classical branches. Subsequent noise and decoding are contractive, and summed squared loss is bounded by 12. The replacement therefore preserves any gain of fixed positive linear order, contradicting the finite-support result. This proves the lower order without assuming a hard cutoff on the original encoder.

## SLC4 · PROVED · A pulse implementation

The MCL3 code has support through K=O(L) with one normalized vector per disjoint residue group. Each group begins at one of 1,2,3,4 and successive members differ by at most nine. Descending two-level Givens rotations reduce each vector to its first entry: combine the current last amplitude with its predecessor and zero the last entry. Each such rotation uses at most eight adjacent swaps, one rotation, and the inverse swaps (choose phases consistently). Intermediate levels are restored, so the other groups are unaffected. This gives O(K) adjacent gates for the inverse code and by reversal for preparation. Rotations can be taken real because the code amplitudes are nonnegative. Fixed four-level basis changes and phases cost a bounded number of additional gates by the same elimination. After inverse coding, levels above four identify the fallback group, while the first four implement the coherent decoder. A block-diagonal rotation on those four followed by level detection implements both in one readout.

For a link j,j+1 choose laboratory entry equal to a fixed phase times

    A_j sin²(π t_local/T_j) exp(i ω(2j+1)t),

with its conjugate reverse. In the interaction picture the carrier cancels exactly. For rotation magnitude θ≤π set A_j=2θ/T_j, absorbing the sign into phase. Magnitude is ≤2π/T_j and derivative bounded by (2π/T_j)(π/T_j+ω(2j+1)). Thus T_j=C(1+j) with sufficiently large fixed time constant meets both constraints, with zero endpoint value and derivative. Real diagonal phases use the same envelope without carrier. Deterministic free phases are tracked in the pulse frame, and can alternatively be reset by waiting to a multiple of the period 2π/ω. The pulses induce exactly the desired gates without a rotating-wave approximation. Total time is O(K²). This preserves the stated waiting energy bounds, not necessarily the mean energy throughout synthesis.

## Limits and next decision

Laboratory slew bounds the derivative of the actual complex link, including the carrier. It is not a hard Fourier cutoff. Peak carrier frequency here grows as O(ω L). Independently addressable level couplings need not arise from a single local electrostatic potential. Next test whether a spatially local drive with a fixed number of waveforms can reach the same order. Priority and device feasibility remain OPEN.
