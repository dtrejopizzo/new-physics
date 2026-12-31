# CLOSED · Coupled modular times remove the visible bias restriction

## Record check

[951](../phase-951-modular-secant-recovery/FINAL-MEMO.md) used accessible centrality to obtain a self-adjoint multiplier. Here a shifted multiplier and an input rotation replace that assumption for every finite-dimensional accessible algebra. [Design](DESIGN.md), [search](bibliography/). No priority claim.

## BMR1 · PROVED · Common sandwiched recovery certificate

Use the standard forms of MSR1 for a finite-dimensional unital accessible algebra L inside an arbitrary von Neumann algebra K. Let ω be faithful normal, ψ its restriction, ρ≤Cω a normal state and φ its restriction. Write d>0 and r≥0 for the densities of ψ and φ for the ordinary sum of matrix traces. Put T=d^(−1/6) r d^(−1/6). There is one normal recovery R in Heisenberg notation with

    f(ρ, φ composed with R) ≥ Tr(T^(3/2))/√C.

Here f is root fidelity. The right side is a sandwiched moment, not its logarithm. No commutation of d and r is assumed.

### Channel and vectors

Use ξ,J,Δ,α_s,V,W from MSR1 and write β_s(n)=d^(is) n d^(−is). Set

    R(H)=∫ sech(πs) β_(s/3)(W* α_(−s)(H) W) ds.

As in MSR1 the map is unital completely positive, reference preserving and normal. It acts identically on any common tracial tensor factor of the reference. In particular no test-dependent choice of channel is involved.

Set Y=d^(−1/6) √T d^(−1/6) and

    Z_s=d^(1/6−is/3) Y d^(−1/6+is/3).

Since Y d^(1/3) Y=d^(−1/3) r d^(−1/3), direct multiplication gives

    √d Z_s* Z_s √d = d^(−is/3) r d^(is/3).

Thus in the accessible Hilbert–Schmidt form the vector J_L Z_s √d = √d Z_s* represents the input branch φ composed with β_(s/3). Its lift after W and the full rotation is J Δ^(is) Z_s ξ. This choice of vector depends on r only in the proof.

Let η=Xξ be the full cone vector for ρ with ||X||≤√C as in MFC1, and h=X*X ξ. The same commutant contraction J X J /√C as in MSR1 bounds the root fidelity below by

    (1/√C) ∫ sech(πs) Re〈h, Δ^(is) Z_s ξ〉 ds.

Indeed apply effectwise Cauchy–Schwarz with this contraction to each branch, then concavity of the square root to the outcome mixture. The calculation uses Jη=η and does not require Z_s self-adjoint.

### Spectral cancellation

Group the blocks of Y by log eigenvalue difference y=log d_i−log d_j in an eigenbasis of d. Then Y=Σ Y_y, Y_y*=Y_(−y), z_y=Y_y ξ and J z_y=Δ^(1/2) z_(−y) by Tomita. Also Jh=Δ^(1/2)h. Fourier integration from MSR1 gives the unscaled integral as

    Σ_y Re〈h, g_y(Δ) z_y〉,
    g_y(x)=exp(y/6) sech((log x−y/3)/2).

Applying J to both vectors and relabeling y by −y gives the same real sum with multiplier x g_(−y)(1/x) in quadratic form sense. Their arithmetic mean is exactly

    [g_y(x)+x g_(−y)(1/x)]/2 = √x.

All sums are finite. Each vector lies in the half-power domain because its defining algebra element is bounded. The form calculation can first use reciprocal spectral cutoffs [1/n,n] and then converge by Cauchy–Schwarz on the half-power vectors. No gap or inverse bound on the full modular operator enters.

Consequently the integral is Re〈h,JYξ〉=ρ(Y) since JYJ commutes with X and Jη=η. Cyclicity on L gives Tr(rY)=Tr(T^(3/2)). This proves the claim, including singular signal densities. The factor one third aligns the spectral shift with the two sixth powers in the sandwiched moment.

## BMR2 · PROVED · Measurement comparison

For every projection partition P_i in L, omit zero terms and write p_i=φ(P_i), q_i=ψ(P_i). Then

    Tr(T^(3/2)) ≥ Σ p_i^(3/2)/√q_i.

Here is a finite trace proof. For positive D, Schatten Hölder gives

    Tr(rD) ≤ (Tr T^(3/2))^(2/3) [Tr (d^(1/6) D d^(1/6))³]^(1/3).

The trace in brackets is at most Tr(d D³). To see this for invertible D interpolate F(z)=D^(3z/2) d^(z/2) on the unit strip. Its operator norm at real part zero is one and its Hilbert–Schmidt norm at real part one is M=√Tr(d D³) by unitary invariance. For explicit scalar three-lines interpolation write F(1/3)=U diag(b_i) V* by singular value decomposition and choose nonnegative a_i with Σ a_i^(6/5)=1 maximizing Σ a_i b_i. Apply the three-lines theorem to Tr[diag(a_i^((6/5)(1−z/2))) U* F(z) V], omitting zero weights. The diagonal weights have trace norm one on the left and Hilbert–Schmidt norm one on the right. Thus ||F(1/3)||_6≤M^(1/3), giving the desired cubic inequality after taking sixth powers. Continuity handles singular D. Set D=Σ√(p_i/q_i) P_i and cancel the common scalar power to finish.

## BMR3 · PROVED · Sharp balanced frontier with arbitrary finite visible memory

Let L be the trusted qubit times any finite-dimensional visible memory N, K the qubit times any larger memory. Fix a faithful full memory marginal σ and tracial trusted marginal. Take ω=τ tensor σ and C=4 by Pauli domination. For two equiprobable perpendicular Pauli queries, if the optimal delayed bias is at least t, the common memory channel above satisfies

    f ≥ B(t).

Indeed take the spectral partition of S from [942](../phase-942-two-axis-recovery-frontier/FINAL-MEMO.md). With eigenvalues s_i, apply BMR2 and the [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md) scalar tangent to u_i=p_i/(4q_i), v_i=a+b s_i. The result is

    f ≥ (3/2)(a+bφ(S)) − 2ψ((a+bS)_+³) ≥ B(t).

The last step uses CRF2 paired cubic convexity under the tracial trusted factor alone. The channel is independent of axes, score and family member. A prediction score can still require state-specific optimal signs. CRF3 supplies the matching infimum B(t)² in squared fidelity over instances.

Even if visible qubit bias must be strictly nonzero the infimum is unchanged for 0<t<1. Take CRF3 instances with rational proportions at b>t tending to t. Mix with weight ε=1−t/b the product of the trusted tracial state, a fixed faithful polarized visible state and the uniform hidden slot law. This preserves a common faithful memory across assignments, introduces nonzero polarization and scales each signed norm to t. The new input is simulated from the old by replacing the visible qubit with that polarized state with probability ε. Every target outcome affinity to its old target is at least √(1−ε). The chord argument of MSR2 therefore bounds the new worst root fidelity by B(b)+√(2−2√(1−ε)). This proves sharpness in the limit, not for a prescribed nonzero polarization.

## Scope

The finite-dimensional restriction applies to the accessible algebra, not the ambient one. The remaining obstacle is a single common channel proof for arbitrary accessible type III algebras. Approximating the two signs separately for each state does not alone produce such a channel. Next test modular smoothing of the input vector and common recovery for increasing accessible subalgebras. No detector or general uncertainty reformulation is claimed.
