# CLOSED · Which part of the correlation vector can a receiver use?

## Record check

[932](../phase-932-correlated-monitor-contrast/) optimizes over unrestricted POVMs and [933](../phase-933-quadratic-rail-collision/) permits orbital dispersion. Here measurement and preparation separability are separate restrictions. [Search](bibliography/), [algebra check](checks/readout.py), [receipt](experiments/readout.txt). No priority claim.

## IRRX1 · PROVED · Exact separable measurement support

Use CMGX1 with both tag marginals I/2 and a known joint rail density τ. Uniform independent target and nuisance phases are hidden. Write U=|⟨(X+iY)Z⟩| and W=|⟨Z(X+iY)⟩| in tag order A,B. For the unconditional first cosine score including pilot loss,

    S_sep measurement = √η max(U,W)/4,
    S_all measurements = √η √(U²+W²)/4.

The first class consists of fully separable POVM effects across pilot, A and B in the one-per-group rail model. It includes local adaptive measurements with classical communication but does not impose a separable preparation. The second line is CMGX1. No hidden orbital labels are supplied to the measurement.

For the first line restrict effects to the surviving pilot subspace since the vacuum contributes zero Fourier coefficient. With L=|0⟩⟨1| the tag harmonic F is a sum of L⊗Z and Z⊗L with complex coefficients of magnitudes U/4 and W/4, by the conditional coherence identity of 932. For normalized product vectors with tag Bloch vectors a,b the modulus of its expectation is at most

    max(U,W)(|a_perp| |b_z|+|a_z| |b_perp|)/8 ≤ max(U,W)/8.

The pilot off-diagonal matrix unit contributes at most 1/2. Thus on every positive separable effect E the modulus of Tr(HE) is at most √η max(U,W) Tr(E)/32, H as in 932. This extends by summation and closure. Integrate with unit-modulus angle weights using simple-function approximation and total trace eight. For attainment with U maximal, choose a local transverse axis on A aligned to u=⟨(X+iY)Z⟩ and measure Z on B. The sign product has conditional mean U cos φ. Measure pilot X, scoring the product of all signs as ±1 via estimates 0 or π. Pilot conditional mean with zero assigned to loss is √η cos(θ+φ). Integration gives √η U/4. Randomize the angle uniformly on losses. Exchange labels for W maximal.

## IRRX2 · PROVED · One monitor interaction suffices for every blind input

After encoding apply CZ=diag(1,1,1,−1) between the two tags. It commutes with phase imprinting and conjugates X+iY on either rail to that operator times the other Z. Thus the two local transverse means become u exp(iφ), w exp(iφ), where w=⟨Z(X+iY)⟩. Choose local axes aligned to arg u and arg w+π/2 respectively. Signs A,B now have means U cos φ and W sin φ. For pilot X sign P report

    exp(i estimate) = P (U A − i W B)/√(U²+W²).

Randomize on loss or zero denominator. This uses only commuting local counts after CZ and a single angle record. It requires no independence between tag signs. Averaging over θ first gives conditional score

    √η (U² cos² φ+W² sin² φ)/(2√(U²+W²)).

Average over φ to attain the unrestricted bound. A shared private shift of all analysis axes makes the nuisance average uniform for any fixed initial φ (shift the pilot axis by the same angle). For G the expression is already constant. A phase witness calibrated to G simply uses X,Y on the tags and equal weights. The improvement is strict exactly when both contrasts are nonzero.

The graph state saturates U=W=1. Separable blind preparations obey U+W≤1. Thus the optimum √η/(2√2) needs both nonseparable preparation and nonseparable readout under these rules. However CZ commutes with the encoding. Moving it before encoding changes G to |++⟩, which achieves the same score with local readout. If blindness is imposed only before freely adjustable preprocessing, that comparison fails. It must hold at the actual encoding surface. No advantage over the unrestricted product benchmark survives.

## IRRX3 · PROVED · Explicit finite-range two-stage realization

Use the scaled quadratic dynamics of QRCX2. Initially f(x+4)f(y−4) times the carrier and |++⟩. Replace the repulsion by

    [V(x−y+4)+V(x−y−4)] |11⟩⟨11|,

where V(z)=π(1+cos πz) on |z|≤1 and zero outside. The two positive shells are disjoint, with total range five. Use the same H² domain and finite initial mean K+π²/(3K). At times 0,4,8 the translated relative supports are [−10,−6], [−2,2], [6,10]. Thus in the linear comparison each branch crosses one shell per stage, implementing exactly one CZ per stage. At time 4 optionally apply a forgotten uniform stabilizer from 932 to enforce exact blindness, then the common phase. At time 8 measure the rails and independent pilot as above. The midpoint operations are ideal rail rotations. The forgotten twirl is independent of the phases and inaccessible thereafter.

For either segment starting with its ideal translated envelope and any rail vector, the derivative bounds of QRCX2 hold unchanged: the potential and derivative suprema did not increase. The vector error per segment is at most 152/K by that proof, including for rail vectors entangled with a spectator. Contractivity through the midpoint and triangle inequality give final trace distance at most 304/K from the ideal output, even after ignoring all orbital coordinates. Hence the achieved score is at least √η/(2√2)−608/K. More sharply, on ideal pilot and equal-weight axes it equals √η/(4√2) times the sum of final X expectations after factoring out the common phase (the exact evolution also commutes with it). Each wrong-X probability is ≤(304/K)² since the ideal comparison output is |++⟩ up to a branch phase, and vector errors telescope separately for each twirl choice. Thus

    S ≥ √η (1−2(304/K)²)/(2√2).

For K=2000 this exceeds √η/4. This direct comparison uses no measurement of the orbitals. To bound a possible orbital side channel in an alternative receiver, the midpoint state is within 152/K of an ideal product of orbitals with G and hence within 304/K of those orbitals times its actual reduced rail state. For any identical receiver replacing the actual input by this last product changes a bounded score by at most 608/K. Consequently even the reduced rail POVM induced by supplying the fixed ideal midpoint orbital attains at least

    √η (1−2(304/K)²)/(2√2) − 608/K

on the actual blind rail state. At η≥0.9 and K=20000 this exceeds √η/4. This certifies a nonseparable effective rail measurement in the fixed-orbital comparison. An arbitrary competing preparation leaking the setting through its orbitals is not covered. The actual decoder uniform error on an ideal midpoint orbital times any rail state is ≤304/K in score by the single-stage bound.

## IRRX4 · PROVED · Finite-duration midpoint controls

In the comparison motion the support at time t is [−10+2t,−6+2t], disjoint from both shells in the open interval (3.5,4.5). Use the first half of that interval for the stabilizer, the second for phases. Each chosen single-rail unitary has a Hermitian logarithm with eigenvalues in [−π,π] under exp(−i·), by diagonalization. Multiply it by 2 sin²(πs/τ)/τ for elapsed s in a half interval of length τ=1/2. This gives generator norm ≤4π and derivative norm ≤8π² per group in scaled units. The operations are spatially uniform on each guide. In the linear comparison the spins factor from the translated envelope throughout the gap. Spatial derivative bounds therefore persist, and the same integrated residual proof works by using the exact propagator including the identical bounded time-dependent controls. For common diagonal phase gates their placement after the midpoint commutes with the exact shell and kinetic Hamiltonians, so the sharper score estimate still holds. Final axes can be implemented after switching off the interaction at time 8 in the model or by assuming the specified local measurement directly. Spatially uniform pulses and exact timing are still idealizations.

## Scope

The two shells are engineered repulsive potentials in a model with addressable distinguishable guides. They are not a measured Coulomb profile. Integrated drift, synchronization of the pilot, detector loss outside the stated pilot loss and bandwidth of rail control remain open. The continuum example is a continuous phase score benchmark, not a full reconstruction theorem or a hardware-certified 100000-shot protocol. Next test simpler interactions and longitudinally localized control.
