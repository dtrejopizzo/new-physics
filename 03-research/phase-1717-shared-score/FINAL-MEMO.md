# CLOSED · Pricing one shared classical record
## Record check
[Screen](bibliography/). Reopen [1716 A–B](../phase-1716-commutant-balance/FINAL-MEMO.md) by demanding simultaneous attainment. The matrix test and full Clifford region were selected during analysis. This is a one-copy statement, not an asymptotic collective bound. Priority OPEN.

## SS1717A · PROVED · The extra loss is another projection
Use the vector-state and zero-probability convention of 1716 for a unital von Neumann algebra M. Let x_j=2 Proj(K_M)v_j for finitely many horizontal tangents. The separate Fisher matrix H is their real Gram matrix, understood through directional optima. For a finite POVM E_a define the isometry Vh=(√E_a h)_a and the real subspace L spanned by the vectors supported on one outcome a with entry √E_a Ω. Their squared norms are the probabilities. The derivative in direction j is Re⟨x_j,E_a Ω⟩ by the real projection identity. Thus the classical Fisher matrix I is the real Gram matrix of y_j=Proj(L)Vx_j. The gap H−I is the real Gram matrix of the residuals Vx_j−y_j.

In particular, for any real linear combination v with corresponding x,y,
    4‖v‖² = F_{M′}(iv) + 4‖Rv‖² + ‖Vx−y‖² + I(v).
The first two terms are those of 1716 B. The third is the extra price of actually using this record. Weighted sums can be treated by real linear combinations of the tangent list. For general measurable POVMs define Fisher information by finite partitions. The same bounds pass to the supremum by common refinement: splitting outcomes increases every directional information by scalar Cauchy. Equivalently square-integrable likelihood scores are approximated by step functions in outcome L².

## SS1717B · PROVED · A joint commutant certificate
Write X for the column of x_j and Y for the column of y_j. Let D=I+B be a bounded block operator on the direct sum of m copies of the Hilbert space, strictly positive with bounded inverse. Require B_jj=0 and B_jk=−B_kj with each entry skew-adjoint in M′. Thus B as a block matrix is self-adjoint. Let tilde denote replication on the outcome register. Then
    Tr I ≤ ⟨X,D⁻¹ X⟩.
Indeed y_j has entries r_ja√E_a Ω with real r_ja. For each a the sum over j,k of r_ja r_ka B_jk is zero. Hence ⟨Y,tilde D Y⟩=‖Y‖². Also Re⟨VX,Y⟩=‖Y‖². Completing the square gives the exact slack
    ⟨X,D⁻¹ X⟩−Tr I = ‖tilde D^(1/2)Y−tilde D^(−1/2)VX‖²,
since every entry commutes with all √E_a and V intertwines the block operators. Equality for a fixed certificate and finite record is equivalent to tilde D Y=VX. No trace on M or spectral gap of the state is used. The certificate need not be optimal for arbitrary tuples.

## SS1717C · PROVED · Two directions and a faithful equality criterion
Put A=‖x₁‖²+‖x₂‖² and c=sup |Im⟨x₁,U x₂⟩| over self-adjoint unitaries U in M′. For A>0,
    Tr(H−I) ≥ (A−√(A²−4c²))/2.
Choose B₁₂=±itU for 0≤t<1 with sign giving a positive cross term. The two-by-two inverse gives the upper bound (A−2tc)/(1−t²) by taking a supremizing sequence. Here 2c≤A by Cauchy. Minimizing at t=2c/(A+√(A²−4c²)) gives the result, using a limit at t=1. A=0 is trivial.

Suppose Ω is separating for M and every x_j=L_j Ω for a bounded self-adjoint L_j in M. Then the infimum shared trace loss is zero if and only if all L_j commute. Indeed zero loss implies c=0 for each pair. Twice the imaginary part times i equals ⟨Ω,U[L_j,L_k]Ω⟩. Self-adjoint unitaries span a norm-dense linear subspace of M′ by spectral steps and 2P−1. The orbit M′Ω is dense since its closure projection belongs to M and its complement annihilates Ω. Hence [L_j,L_k]Ω=0 and separation proves commutation. Conversely joint spectral bins of mesh tending to zero approximate every L_j in operator norm, so A's residuals vanish by choosing the bin values as trial scores. This proves a supremum statement, not finite attainment for continuous spectra. The argument covers faithful states in their cyclic representation and does not extend necessity by fiat to nonfaithful inputs. In particular testing just U=I can miss all incompatibility at a tracial state.

## SS1717D · PROVED · Exact many-axis benchmark
Let Γ_j be traceless Hermitian unitaries anticommuting in pairs on a finite matrix algebra of dimension d acting on a d-level system. Use density (I+Σ θ_j Γ_j)/d for ‖θ‖<1, positive by squaring the sum. At the origin take the normalized identity vector in Hilbert–Schmidt space, with left multiplication as the observable algebra. Tensor with any fixed independent vector-state spectator, including a type III factor. Then x_j=Γ_j Ω by the square-root derivative, and H=I_m. Define U_j by right multiplication by Γ_j on the matrix factor. These self-adjoint unitaries belong to the commutant and anticommute. The block G_jk=U_j U_k is positive since it is a column times its adjoint, has identity diagonals and skew-adjoint antisymmetric off-diagonals. Moreover GX=mX since U_k x_k=Ω and U_j Ω=x_j. With D=(1−t)I+tG, B gives
    Tr I ≤ m/[1+(m−1)t] → 1.
This improves the m/2 obtained by adding the pairwise inequalities for m≥2. Indeed each pair has c=1 by choosing U proportional to iU_j U_k and the diagonal matrix I_m/2 satisfies all pairwise trace bounds, even in rotated axes. The factor m/2 can therefore grow without bound for that relaxation.

The entire attainable Fisher region at the origin consists of positive matrices of trace at most one. For a real unit vector u, measure the two spectral signs of Σ u_j Γ_j. Their probabilities are (1±u·θ)/2 by trace orthogonality, giving uuᵀ. Randomize with recorded labels using the spectral weights of the target information matrix, and use an uninformative output for the remainder. This proves sufficiency. For arbitrary m an explicit representation uses a string of j−1 Pauli Z factors followed by X and identities, on m qubits. No finite-dimension assumption enters A–C.

## SS1717E · NUMERICAL · Checks and decision
[Replay](experiments/local.txt) tests the signed permutations and block product identities for two through seven axes, and the two-direction stationary value on 99 rational inputs. These tests do not verify infinite-dimensional statements. The exact preparation/record split concerns directional Fisher information, not relative entropy recovery or a universal phase-space law. Next quantify how much of the commutant certificate remains after the joint charge channel on a passive bank. All gates OPEN.
