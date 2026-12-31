# CLOSED · Convert a four-body phase before attenuation

## Record check

[779](../phase-779-local-pair-minimax/FINAL-MEMO.md) LPM1–4 place access after loss. Here change only the processor before loss. Compare routes 167-1 and 431 on signs and port efficiencies. [Search limits](bibliography/README.md), [exact check](checks/loss.py), [receipt](experiments/loss.txt). The finite example, larger Lipschitz radius and control tolerance were selected during analysis. No priority or device claim.

## BAT1 · PROVED · Passive obstruction and general converse

Use the LPM1 source after its unknown common offset. Each attempt supplies four electrons on eight orthogonal aperture modes, with a fresh pair of classical settings. Permit a classically programmed number-preserving unitary on these modes before independent equal vacuum attenuation. No observation, protected memory coupling, herald or additional mode before loss. Past data may control the choice. After loss allow joint measurements and memory as in LPM3.

For passive one-particle U, the loss isometry W satisfies WU=(U⊕U)W. Taking exterior powers and tracing out the environment moves U after loss. This holds for every classical branch, hence LPM1 applies unchanged. In particular renaming the ports or coherently sorting wave packets cannot change the exponent.

For any allowed interacting unitary, total vacuum output has probability (1−η)⁴ independent of the input by the exterior-power expansion. Different surviving numbers have orthogonal environmental records. The whole experiment can be simulated by receiving the untouched packet pair with probability s=1−(1−η)⁴ and a flagged erasure otherwise. On success apply the desired unitary and the attenuation channel conditioned on nonvacuum, which is trace preserving after dividing by s on the four-particle space. On failure emit vacuum. For the independent offset average the simulated input thus has informative weight s/2 by DQ3. The purification argument and alternatives of LPM3–4 now apply with B=Ns at the efficiency floor. Since η≤s≤4η this forbids better minimax order than replacing Nη₀⁴ by Nη₀. The statement concerns classical programs with no input-dependent record escaping before attenuation.

## BAT2 · PROVED · Three interaction stages on the same modes

In each packet the logical bit x is encoded as |x⟩_A |x⟩_B, one electron per dual rail. For packet bits x,y the physical word is xxyy. Define each rail flip X by the sum of forward and reverse hopping bilinears, and P by occupation of rail one. The aperture-mode CAR operators are bounded and these even operators on disjoint dual rails commute. Fix creator order by dual rail. On the one-per-rail subspace hopping acts as a qubit matrix since both fermionic reordering signs cancel.

1. In parallel on both packets apply exp(−iπ P_A X_B/2). This maps xx to x0 with phase (−i)^x. These phases coincide for 01 and 10.
2. On the two A bits let L=|01⟩⟨10|, implemented by the product of their opposite directed hops. Apply exp[π(exp(iφ)L−exp(−iφ)L†)/4]. It fixes 00 and 11. In order 01,10 its first row is (1,exp(iφ))/√2 and second row (−exp(−iφ),1)/√2.
3. Undo stage one. All generators conserve particle number and require at most two-body terms. The combined operation rotates only the two complementary words on the code. For Hamiltonian terms of angular strength at most Ω per term, sequential square pulses with simultaneous disjoint controls take 5π/(4Ω). This is one sufficient duration, excluding switching time. It assumes a programmable exchange phase and ideal mode selectivity.

For input phase difference Δ=θ₁−θ₂ the restored words for 01 and 10 have probabilities (1±cos(Δ+φ))/4 and 00,11 each have probability 1/4. Common offset cancels. Count occupations after loss. On any nonempty outcome choose one surviving electron uniformly. Vote + for rail zero in packet one or rail one in packet two, − otherwise. For any fixed survival count above zero the selected input slot is uniform by exchangeability. Occupation detection after attenuation is diagonal in the restored words. Thus the mean vote given survival is cos(Δ+φ)/2, including the dilution by 00 and 11. This measures a chosen quadrature before attenuation without copying an unknown quantum state.

At quadrature the Fisher information of this ternary record for Δ is s/4 by differentiating the two active probabilities s(1±cos(Δ+φ)/2)/2. For the independently averaged offset the optimal passive value is η⁴/2 by the active pure qubit bound and DQ3. Their ratio is s/(2η⁴). This local comparison does not require simultaneous optimization at every Δ.

Choose φ=0 or −π/2 fairly and multiply the vote by 4 or 4i respectively. On activation the mean is exp(iΔ), squared modulus 16. LPM2 therefore applies with activation s and edge second moment ≤1+30/(ns) instead of 1+6/(nq). No knowledge of actual efficiency is needed. Following the same chain proves matching continuum minimax order

    min{1, (Nη₀)^(−2β/(2β+1)) + 1/(Nη₀ h²)}

for the unit Hölder class of LPM1. Changing the constant in the exponential affects only the comparison constants. This upper bound needs no phase alignment pilot, but assumes trusted dual-rail controls.

## BAT3 · CONDITIONAL · A common finite design and its control margin

For both strategies use circle fields of chord Lipschitz constant at most 2π per turn, full range h=1/2, N=25000 attempts (100000 electrons), η≥.035. Output unit fields and score expected integrated squared chord distance modulo global phase. These are chosen specifications, not experimental estimates.

For passive devices use the floor efficiency and the uniform prior on three orthonormal fields exp(2πimt), m=−1,0,1. Average independent offsets. With probability at least 1−Nη⁴/2 no active component of LPM2 ever arrives. Even adaptively this branch carries no field information since mixture weights are constant and the remainder is common. For any unit output field f the mean absolute overlap with the three fields is ≤1/√3 by Bessel and Cauchy–Schwarz. Conditional risk is at least 2−2/√3. The resulting worst risk exceeds .829149. This prior lower-bounds risk on the full continuous class.

For the interacting design compare each of ten bin centers to setting zero in n=2500 attempts per bin. Use BAT2 and project the average over active samples to the unit circle, taking a fixed unit value on empty bins. For active count C and z=(n+1)s, empty probability ≤1/z by the reciprocal moment in LPM2. For C≥1,

    1/C ≤ 1/(C+1) + 3/((C+1)(C+2)).

The second reciprocal product has expectation ≤1/((n+1)(n+2)s²) by shifting the binomial sum by two. The raw average with zero on empty bins has integrated risk ≤16/z+45/z²+40/(12·10²), using conditional variance 15/C and (2π)²<40. Projection costs at most four. Hence worst risk is below .327630.

Allow independent implementations differing from the programmed four-electron unitary by operator norm ≤.01 up to global phase within the same sector. Assume no correlated control noise across shots and offsets fixed before random settings. Conditional on nonvacuum the readout channel is trace preserving as in BAT1. The trace distance of the unitary outputs is at most the norm error by purifying the input and using the pure-vector distance bound. Each quadrature vote changes in mean by at most twice that error, hence the complex estimate has bias at most 4√2 times the error. Conditional on active indices use variance ≤16/C and add this bias to the root integrated bin error by triangle inequality. The check bounds projected risk by .436080 even with this perturbation. The comparison includes equal numbers of modes, electrons and attempts. It explicitly adds coherent interaction time and control to one side. It does not establish realistic availability of those operations, distributed losses during the pulses, or a comparison to every signal-plane benchmark.

Next put attenuation inside the interaction sequence. Determine when single-survivor contrast actually forms relative to loss and a finite control budget.
