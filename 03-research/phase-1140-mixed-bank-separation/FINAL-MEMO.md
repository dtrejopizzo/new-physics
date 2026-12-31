# CLOSED · Full register exchange with separated cyclic banks

## Record check

Reopen [1139-2](../phase-1139-flagged-dual-stability/FINAL-MEMO.md) at extensive exchange. Combine [1138](../phase-1138-tetrahedral-dual-rigidity/FINAL-MEMO.md) with the conditional creation estimate of [1110](../phase-1110-correlated-side-ports/FINAL-MEMO.md). [Checks](checks/) test finite controls. [Search](bibliography/) incomplete.

## MBS1140A · PROVED · Scope

Use the equalized sharp-sea experiment of 1110. Split selected tails orthogonally into T_A and T_B. Require the collected sea covariance to reduce the banks

    A = heads plus T_A,    B = register plus T_B plus all side ports.

Side ports are any finite number orthogonal to all input banks as in 1110. Assume η=Tr G_A=o(1), with no trace condition on G_B. All internal correlations are allowed. There is no pure register invariance requirement. The optimal matched contrast Ω(δ) still requires S=Ω(M) and R_edge=Ω(log(1/δ)). With no side ports the split exists exactly when every spectral projection of G has zero head-to-register block: necessity follows by reduction and sufficiency by taking the span of all spectral images of heads as A. A zero block in G alone would not establish this test.

Remove the selected diagonal at O(δ²) and keep its coherent cross functional as in 1111. In the dephased comparison the remaining A moments tensor with the same normalized B state σ, the uniform incident register mixture. This follows by independent scalar attenuation on active modes and product residual states on the two reducing banks, with unused rails traced out. The A number sectors reduce all these moments. Let h denote the truncated dephased deficit. Positive linear contrast along near optimizers implies h=O(δ) by the original trace norm bound. Suppose for contradiction R_edge=o(L), L=log(1/δ). Then M=D²=O(R_edge) by [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md).

## MBS1140B · PROVED · Vacuum branch with arbitrary side observations

Let P be A vacuum. Its dephased mass is bounded below by the unselected component and its optimal constant report e is O(η): at vacuum residual the no-capture probability is independent of head direction and the signed weights cancel. Let E be a first moment or the squared-norm moment of the POVM, minus its constant value at e times identity. This subtraction does not change either cross functional by orthogonality. Quadratic deficit in the vacuum block and moment Cauchy–Schwarz for the bounded Lipschitz report functions give

    Tr [(vac_A tensor σ) E²] ≤ C h.

For any normalized register input d, its local state σ_d on both banks satisfies σ_d≤D (σ_A tensor σ) by completing d to an orthonormal basis. Thus Tr σ_d P E² P≤C D h.

Rotate the tail basis to the split, rotating the input modes in tandem. Write the [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) map as Σ_j |j⟩ tensor V_j. Then Σ V_j*V_j=Σ V_j V_j*=I and ||V_j||_HS²=D/M. For each register basis vector b the T_B ket is Σ_{j in T_B} a*(f_j) Ω_{V_j b}, with Ω linear in the incident electron. Put P on each Ω before taking commutators. The omitted norm is at most √η: the annihilators commute with P by zero A overlap and kill the incident states, so the squared norm sums diagonally with weights ||V_j b||². This step precedes all termwise bounds.

As in 1110C–D the head bra is killed by each a(f_j), hence use the commutator with the collected creation operator. Normalize each nonzero V_j b to d. At α=exp(−L/2) the projection of each collected wave onto the spectrum below α of the local covariance of Ω_d has norm at most ε_L with √M ε_L→0 by the interpolation formula in 1110C. Both spectral parts remain in B by reduction. The high creator commutes with P and its conjugated density is bounded by σ_d/α. The two commutator terms therefore cost O(√(Dh/α)) per normalized vector. Since Σ_j ||V_j b||≤√M, the normalized cross contribution is

    O(√η + √M ε_L + √(MDh/α)) = o(1).

This allows rotated tail matrices that need not be multiples of unitaries. The estimate is before multiplication by the signal strength t=δ/128.

## MBS1140C · PROVED · One-particle branch with a quantum spectator

For T_A replace only the A residual by vacuum at cost O(η) in the normalized cross functional. Its nonvacuum mixture weight is at most η/(1−p), and the input cross trace norm is bounded by the two contraction norms before the channel. On this branch both incident first particles lie in A. Losing the first particle kills the cross by orthogonality. On capture the common register channel Φ into B acts on the register legs, with Φ(I/D)=σ. These product-channel statements involve even local density blocks, since each side of the cross has one incident particle per bank.

Write V_A for the projection of V to T_A tensor register. The normalized tail density after register collection is

    ρ=(id tensor Φ)(V_A V_A*/D) ≤ I_A tensor σ.

Its first marginal is P_{T_A}/M. Thus each normalized cross pairing with a bounded report moment is controlled by the square root of Tr ρ Q up to absolute constants, by Cauchy–Schwarz on a channel dilation and the POVM moment inequalities. Here Q is the squared report moment on one A particle; one may use original reports in this branch.

Apply 1138A–D to A with spectator σ. This requires no lower eigenvalue for σ: the dual slack is integrated against σ itself since a product optimum is attained by ignoring B, and any joint record compresses by partial expectation in σ. Let g=min spec G_A≥exp(−C max(1,R_edge)) by [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md), because A contains only equalized active ports. For fixed ε below r²/2 and s=√δ, the integrated trace against I_A tensor σ on the region of centered squared radius ≥ε and reduced slack >s is O_ε(h/(gs)). On the remaining large-radius region the perpendicular trace against σ outside a common first space of dimension ≤12 is

    O_ε(h/g + s dim(A)/g²).

These are precisely the normalized slack and transport inequalities of 1138D with total trace measure dim(A) instead of a register dimension factor. Both vanish. The domination of ρ controls these integrals also after perpendicular projection, while its marginal puts ≤12/M mass in the common space. Splitting the square root of ρ by those projections yields Tr ρ Q=o(1) by letting ε decrease to zero and using the vanishing report translation.

Both branches therefore cost o(t), contradicting linear contrast. This proves A without a condition number bound on the register output or a comparison of η with δ.

## MBS1140D · PROVED · Full exchange stress

Use no side ports, M=D² and D≥8. Put D tails in B and pair each with a distinct register coordinate by collected covariance D⁻¹ times [[2,1],[1,2]]. Every register direction couples, no nonzero pure register subspace reduces G, and Tr G_B=4. On A take distinct collected eigenvalues 2^(−D−j) for j from 1 through dim A in a Fourier eigenbasis of the physical coordinates. The first head is cyclic on A and η tends to zero. The [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) interval construction applies since the minimum exceeds the initial leakage and the maximum vanishes. Neither isolated heads nor a nearly invariant bank of exact pure register modes is available.

## Next decision · OPEN

Can the separation be relaxed when the two cyclic spaces overlap through a low-dimensional common spectral channel? Arbitrary irreducible exchange, thermal implementation and independent priority remain open.
