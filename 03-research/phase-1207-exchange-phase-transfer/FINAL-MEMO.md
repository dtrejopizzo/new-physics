# CLOSED · Continuous phase as an exchange probe

## Record check

[Design](DESIGN.md), [screen](bibliography/), [Gaussian fidelity proof GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md), [prior analyzer](../phase-773-loss-witness/FINAL-MEMO.md), [randomized control](../phase-1206-correlated-blind-threshold/FINAL-MEMO.md). The Bell fidelity ingredient is inherited. Here a separate unknown signal drives an exchange measurement. The operational comparison fixes the entire receiver and scoring rule.

## EP1207A · PROVED · Exact fixed-receiver score

Three independent pairs of rails are labeled S,A,B (A and B may share a state). In S inject one electron (|0>+exp(iθ)|1>)/√2 independent of AB. Initially take perfect capture. In any rail pair put X=c0* c1+c1* c0 and Y=−i(c0* c1−c1* c0), zero outside singles. Let w=(cos θ,sin θ). Mix S_i with A_i on a balanced real splitter and record both occupations for each i. Their difference is D_i=S_i* A_i+A_i* S_i. Independently choose j=X or Y fairly and record both eigenports on B with difference B_j. All three differences commute at each setting. Individual output means are blind to θ because S has fixed diagonal and zero odd means. Use every string, reporting vector R=−D_0 D_1 B_j e_j with e_j the corresponding real coordinate vector.

With uniform θ define the transfer score H=E[w·R]. Expanding D_0 D_1 and averaging over S kills pair creation and annihilation, leaving

    −⟨S_0* S_1⟩ A_1* A_0 − ⟨S_1* S_0⟩ A_0* A_1
      = −(w_X A_X+w_Y A_Y)/2.

Hence E[R|θ]=T w/4, T_ji=⟨A_i B_j⟩, and H=(T_XX+T_YY)/8. This is a directional correlation score, not an information entropy. The same average follows for four equally spaced quadrature phases in an audit.

On the whole AB Fock space XX+YY equals twice the difference of projectors onto Ψ±=(|01>±|10>)/√2. GW1 applies to Ψ+ by a local rail swap and phase change preserving Gaussianity. Thus

    H ≤ 1/8 for every convex fermionic Gaussian AB state,
    H ≤ 1/4 for arbitrary AB, attained by Ψ+.

The first bound is sharp even with two electrons and the same one-body matrix I/2 as Ψ+. Mix equal signs of the product of two identical X eigenstates (half ++ and half −−). This gives T=diag(1,0), while Ψ+ gives T=I. Both have one electron per side. More generally all real orthogonal transformations of either equatorial basis can be implemented by local phase changes and swaps. Applying the bound in the singular vector bases gives ||T||₁≤1 (sum of singular values) for every Gaussian mixture. Thus even the best worst-direction response min_{||w||=1}||E[R|w]|| is at most 1/8 for this class, attained by mixing the X control equally with its Y counterpart. The coherent response is 1/4 in every direction. Both coordinates are recovered by averaging across settings and copies. No alternative-decoder optimum is claimed.

## EP1207B · PROVED · Coherent preparation and finite window

From the Slater state |01> use the number-conserving two-body interaction

    H_int = i ℏ g (|10><01| − |01><10|)

extended by zero outside joint singles. The first transition is A_1* A_0 B_0* B_1 and the other its adjoint. The generator rotates |01> toward |10>, giving Ψ+ at gt=π/4. This bounded packet-selective Hamiltonian is a model assumption, not a derived local Coulomb coupling.

In six independent chiral channels with the sharp sea take the same unit temporal gate h(t)=√(2/T₀) sin(πt/T₀) exp(iΩt) on (0,T₀), zero elsewhere. Its RMS derivative is √(Ω²+π²/T₀²). With unitary negative-exponential Fourier convention choose each physical packet as the normalized projection of h onto (0,2Ω) in its own channel. The squared overlap p satisfies

    1−p ≤ π²/(Ω T₀)²

by the spectral second moment about Ω of the zero-extended H¹ gate. Each captured annihilator is √p times its packet operator plus an orthogonal residual. Residual channels are independent, gauge invariant, identical and independent of the prepared positive-band packets. Thus cross-rail bilinears acquire p and differences of diagonal means acquire p because the residual offsets cancel. The S contraction above is multiplied by p, and the AB correlators by p² since each side appears only once as a bilinear. With independent common click thinning η the three differences on disjoint ports supply η³. Consequently the coherent H is (pη)³/4. For arbitrary convex Gaussian AB at capture, independent of S, the bound is pη³/8 by the same argument even without modeling AB attenuation. Under identical packet channels it is (pη)³/8. No discarded events, synchronized setting-dependent losses or extra phase reference in the input are assumed.

## EP1207C · PROVED · Finite audit under trusted controls

Take ΩT₀=10π and η≥9/10. Then pη≥891/1000>89/100, so the coherent score exceeds 7/40 by cubing. The Gaussian ceiling remains at most 1/8 even allowing ideal transmission. Test at 3/20 on 100000 independent trials with uniform quadrature probes, independent settings and unchanged source. Both margins are at least 1/40. Since |w·R|≤1, each one-sided error is at most 1600/100000 by Chebyshev. This uses all shots for validation, with no estimated parameters. Trusted signal states, interferometers, source independence and common thinning are assumptions. The lower efficiency bound is used for power only.

An independent nonclassicality control is necessary. An unrestricted classical simulator given θ and j can draw the complete observed string. The score excludes mixtures of Gaussian backgrounds in the specified apparatus; it alone cannot exclude every local hidden-variable description. The control is stronger than comparing a single Slater determinant but does not establish a contextuality violation. The result is independent of phase 1206's dimension threshold.

## OPEN

Test whether the advantage survives optimization over all classical decoders and matched alternative signal measurements. Audit a physical interaction, leakage, thermal drifts and calibration under a shared shot budget before any device verdict.
