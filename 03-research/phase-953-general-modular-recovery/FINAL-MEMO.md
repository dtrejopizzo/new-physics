# CLOSED · Common recovery without discrete modular spectra

## Record check

[952-1](../phase-952-biased-modular-recovery/FINAL-MEMO.md) required finite accessible matrices. Here the design uses a bounded strip and the Haagerup representation, without approximating the channel by state-dependent finite measurements. [Design](DESIGN.md), [sources](bibliography/). Priority unresolved.

## GMR1 · PROVED · Coupled modular recovery

Let L ⊂ K be any unital von Neumann inclusion and ω a faithful normal state with restriction ψ. Let ρ be a normal state dominated by Cω, and φ its restriction. Write α and β for the respective modular groups. Use the standard form notation of [951](../phase-951-modular-secant-recovery/FINAL-MEMO.md), with V the reference orbit inclusion and W=J V J_L. Then the normal unital completely positive map

    R(H)=∫ sech(πs) β_(s/3)(W* α_(−s)(H) W) ds

preserves the reference and satisfies

    f(ρ,φ composed with R) ≥ Tr(T^(3/2))/√C,
    r = d^(1/6) T d^(1/6),

where r,d are Haagerup densities of φ,ψ and T is positive in L_(3/2). Root fidelity is the infimum of finite measurement affinities. The trace symbol denotes the canonical L₁ pairing. Normality and preservation follow as in MSR1 by the faithful state test. Measurability follows from strong continuity of the implementing modular groups. All dependence on ρ below is in witnesses, never in R.

### Bounded strip in the accessible algebra

Use the standard Haagerup realization in the semifinite core of L. We use its defining calculus of measurable operators with dual-action degree 1/p for L_p, standard space L₂ with conjugation adjoint, modular action β_t implemented by d^(it), and cyclic L_p duality. Products of measurable operators mean closures. No trace is required on L.

There is a bounded positive a≤C in L with r=d^(1/2) a d^(1/2). Indeed apply the commutant orbit construction of MFC1 to obtain X₀ d^(1/2)=r^(1/2) with ||X₀||≤√C, then take a=X₀*X₀. Put

    T=d^(1/3) a d^(1/3),    a^(1/2) d^(1/3)=u √T,    Z=u* a^(1/2).

Here u is the polar partial isometry in L because dual scaling is positive scalar multiplication. The final support of u is the support of a by dense range of d^(1/3). Thus Z*Z=a, and

    Z d^(1/3)=√T=d^(1/3) Z*.

In particular the initially defined right product on Dom d^(1/3) has closure equal to the left multiplication by d^(1/3) after Z*, which is closed. This gives the intertwining relation on that domain. No inverse of a is used.

The orbit β_z(Z) extends boundedly to 0≤Im z≤1/3 with upper boundary β_s(Z*). To see this, compress d^(iz) Z d^(−iz) on both sides by the spectral projection of d on [1/n,n] in the core. These entire compressions are bounded on the strip for each n. On the lower boundary their norms are ≤||Z||, and on the upper boundary the intertwining identity gives the corresponding compressions of β_s(Z*) with the same bound. Three-lines and consistency under nested compression give bounded weak analytic values and weak continuity to the edges by dense spectral vectors. They lie in L by boundary uniqueness applied to normal functionals annihilating L. The reflected adjoint agrees by uniqueness, so Y=β_(i/6)(Z) is self-adjoint. Spectral cuts give

    d^(1/6) Y d^(1/6)=Z d^(1/3)=√T.

For domain detail, on compact spectral vectors the cut identities imply Y d^(1/6)v belongs to Dom d^(1/6) by boundedness of the cut output norms. Thus the difference of the two closed measurable products vanishes on the increasing union of compact spectral subspaces. Its kernel is closed and this union is dense, proving equality. Hence φ(Y)=Tr(T √T) by cyclicity.

### Real boundary and midpoint

The vector J_L β_(−s/3)(Z) ξψ represents the rotated input φ composed with β_(s/3), since its L₂ density product is d^(1/2) β_(−s/3)(a) d^(1/2). Lift it by W and the full rotation. With ξ the full reference vector and Xξ the full signal cone vector, ||X||≤√C, set h=X*X ξ. The commutant contraction JXJ/√C and outcome Cauchy–Schwarz from BMR1 give a lower bound on root fidelity of 1/√C times the sech-weighted real part of

    F(s)=〈h, Δ^(is) β_(−s/3)(Z) ξ〉.

Here Δ is the full reference modular operator. Extend to −1≤Im z≤0. Put B_z=β_(−z/3)(Z). At z=s−iv the scalar is interpreted as a form

    〈Δ^(v/2) h, Δ^(is) Δ^(v/2) B_z ξ〉.

Both half-power norms are bounded uniformly by Tomita on bounded elements, since Δ^(1/2) B_z ξ=J B_z* ξ. Intermediate powers are bounded by spectral interpolation. To verify analyticity insert reciprocal spectral cutoffs for Δ next to h in the original scalar. These bounded-spectrum expressions are analytic inside and continuous on the edges. The errors tend uniformly to zero by the form bound on the second vector and the vanishing tails of h and Δ^(1/2)h. No modular analyticity of the full signal is assumed.

At v=1 the boundary equals the conjugate of F(s), since Δ^(1/2)h=Jh, B_(s−i)=B_s* and J commutes with Δ^(is). At the midpoint the value is 〈h,JYξ〉=ρ(Y), using self-adjointness and commutation of JYJ with X. The strip mean value formula now gives

    ρ(Y)=∫ sech(πs) Re F(s) ds.

Indeed exp(πz) maps the strip to the lower half plane with midpoint −i. The Poisson density there is 1/[π(1+x²)] on the real line, giving half the displayed weight on each edge. This completes the certificate.

## GMR2 · PROVED · Sharp balanced two-query law

For every finite projection partition of L, p_i=φ(P_i), q_i=ψ(P_i), omit zero projections. Then

    Tr(T^(3/2)) ≥ Σ p_i^(3/2)/√q_i.

CITED input. Use [Jenčová II](bibliography/), Theorem 5(i) and the data processing inequality before (4) at order 3/2 for the normal measurement channel. The Kosaki norm of r is ||T||_(3/2) by the symmetric embedding above. Thus the divergence is twice the log of the left moment, and its classical image gives twice the log of the right moment. This use of data processing does not supply GMR1.

Take K=M₂ tensor M and L=M₂ tensor N for arbitrary unital N ⊂ M. Use the tracial trusted qubit reference times a fixed faithful memory marginal. Then C=4 by Pauli domination and R acts identically on the trusted factor by tensor factorization. For two equiprobable orthogonal Pauli questions with optimal delayed prediction bias at least t, a single memory channel achieves root fidelity at least B(t) of [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md). Indeed form S as in [942](../phase-942-two-axis-recovery-frontier/FINAL-MEMO.md). On finite spectral partitions approximate S in norm by step values s_i and apply the CRF1 tangent at p_i/(4q_i) with v_i=a+b s_i. Pass to uniform limits for the cubic to obtain

    f ≥ (3/2)(a+bφ(S)) − 2ψ((a+bS)_+³) ≥ B(t)

by CRF2. These partitions certify the score and do not enter the channel. The worst best common squared fidelity over all such families is exactly B(t)² by CRF3. The same infimum holds with a common type III factor spectator on both sides by appending and discarding it. This does not assert sharpness for every individual inclusion.

## Limits

This resolves the balanced two-query recovery problem at fixed faithful memory, including continuous modular spectra. It does not solve arbitrary measurement games, calibration, interacting dynamics or hardware. Next determine whether a channel-independent converse for unequal weights and nonorthogonal axes matches the spectral cubic bound. Audit priority and the core-domain proof independently.
