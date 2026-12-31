# CLOSED · A relative modular certificate for common recovery

## Record check

[945-1](../phase-945-centralizer-fidelity/FINAL-MEMO.md) used a centralizing density twice. Replace both uses with a bounded left multiplier and a resolvent test. [Design](DESIGN.md), [search](bibliography/). Analytic argument, no priority claim.

## MFC1 · PROVED · State-dependent certificate for a state-independent channel

Keep the fixed faithful memory σ, tracial trusted qubit and normal σ-preserving conditional expectation from 945. Use E also for its amplification. Set ω=τ tensor σ, ψ=ω restricted to the accessible algebra L=M₂ tensor N and φ=ρ restricted to L. No density in the centralizer is required. For every finite projection partition P_i in L the root fidelity satisfies

    f(ρ,φ composed with E) ≥ (1/2) 〈ξψ,Δ_(φ,ψ)^(3/2) ξψ〉
                           ≥ (1/2) Σ φ(P_i)^(3/2) / √ψ(P_i).

Omit zero projections. The middle expression denotes a spectral moment, not an assertion of membership in the operator domain of the power. The same E works for all states. In fact the proof works with 1/√C replacing 1/2 whenever ρ≤Cω, with E preserving ω. Here ρ≤4ω by summing the four Pauli conjugates as in [944](../phase-944-fixed-memory-entropy/FINAL-MEMO.md).

### Lifting the accessible state

In standard form of L let ξ=ξψ and η=ξφ be its natural cone unit vectors, fixed by the standard conjugation J. The rule y′ξ ↦ y′η for y′ in the commutant is bounded by √C because the commutant vector states inherit domination via J (apply it to y′*y′). Since ξ is cyclic for the commutant, this extends to X in L by the bicommutant identity. Thus Xξ=η. For each full effect H,

    ρ(X* H X) ≤ C ω(X* H X) = C ψ(X* E(H) X) = C φ(E(H)).

Here both bimodularity and preservation are essential to this proof. Cauchy–Schwarz on each effect of any finite POVM bounds the root affinity below by Σ |ρ(H X)|/√C ≥ |φ(X)|/√C. Take the infimum over POVMs. X is only a proof witness, never an input to the recovery.

### Identifying the moment

Define T by closing the linear map xξ ↦ J x*η for x in L. It is well defined by separation and closable since if x_n ξ tends to zero and x_n*η converges, its limit pairs to zero with every y′ξ by commuting x_n past y′. Put Δ=T*T, positive self-adjoint with form domain Dom T. This is the relative modular operator by its defining quadratic form, also when φ has a kernel. The initial map is positive since 〈xξ,Jx*η〉=〈(JxJ)xξ,η〉≥0 by cone invariance and self-duality. It is symmetric by polarization. We need only a moment comparison.

### Direct moment bound

For s>0, the variational formula for the inverse of Δ+s gives

    〈ξ,(Δ+s)^(-1)ξ〉 ≥ Σ ψ(P_i)^2 / (φ(P_i)+s ψ(P_i)).

Indeed maximize 2 Re〈ξ,v〉−||Tv||²−s||v||² over the form domain by completing the square, then restrict to v=Σ c_i P_i ξ. Use u²/(u+s)=u−s+s²/(u+s) and the first moment ||Tξ||²=1. Integration against ds/(π√s) gives the desired comparison of the 3/2 moments by scalar substitution and Tonelli.

To justify the other direction without assuming essential self-adjointness, let B be the positive Friedrichs extension of the initial symmetric operator. On Dom T it agrees with T. Thus B² has the larger form domain Dom B and the same form on Dom T. Consequently its inverse resolvent is larger by the same variational formula. Its first moment at ξ is again one. The preceding integral shows that the Δ moment is bounded above by the B² moment, which is 〈Bξ,B²ξ〉=〈η,JX*η〉=φ(X) (inner product linear in the second slot, using Jη=η). This is finite since ξ and η both lie in the initial domain. This proves both inequalities regardless of the polar decomposition.

## MFC2 · PROVED · Exact balanced frontier

For the equal X,Z score S in 942 take finite spectral step approximations with values s_i and spectral projections P_i. Put u_i=φ(P_i)/(4ψ(P_i)), v_i=a+b s_i for the nonnegative coefficients at threshold t in CRF1. The bound in MFC1 is 4 Σ ψ(P_i) u_i^(3/2). Apply the scalar tangent inequality of CRF1 and pass to uniform limits on the right side to obtain

    f ≥ (3/2)(a+bφ(S)) − 2 ψ((a+bS)_+³) ≥ B(t).

The last step uses φ(S)≥t and the qubit partial trace convexity calculation in CRF2, which uses only the product reference. CRF3 still supplies the matching worst families. Thus the sharp worst common squared fidelity is B(t)² throughout the enlarged class, including type III spectator realizations. This is a threshold minimax result, not equality for each family.

## MFC3 · PROVED · Scope controls

For an explicit strict enlargement let σ_N=diag(3/4,1/4) and ρ_N denote the joint accessible density I/2 tensor σ_N plus X_Pauli tensor X_Pauli divided by 16. The smallest eigenvalue is at least 1/8−1/16>0 by the perturbation norm. Both marginals are unchanged, yet the density fails to commute with the reference. Append an independent faithful hidden bit and average it for E. The centralizer hypothesis of 945 fails, while MFC1 applies.

The remaining expectation hypothesis is substantive. For the inclusion of the first matrix factor into two memory qubits, bimodularity forces E(I tensor y) to be scalar by commutation with every first-factor matrix. Preservation would force a product reference. A diagonal memory distribution (3,1,1,3)/8 is faithful and correlated, ruling this out. This obstructs the proof, not necessarily the frontier. Next test nonproduct references against general channels with no bimodule property.
