# CLOSED · Conditional replication with all Coulomb pairs on

## Record check

[756](../phase-756-confined-collisions/FINAL-MEMO.md) requires individually screened pairs. Keep its confined continuum domain, six registers, common loss and discarded random output labels. Replace programmable pair potentials by one fixed array. The selective Rabi drive, taper, geometry tolerance and self-normalized estimator are post-design choices. [Search limitations](bibliography/README.md), [check](checks/array.py), [receipt](experiments/array.txt). No priority claim.

## SPA1 · CONDITIONAL · Static spectators can drive the desired transition

Put register j and rail b at transverse coordinates D(j,b), j,b=0,...,5, with longitudinal box coordinate x in (0,w), w/D≤.004. One electron per register as in CCG1. In units of E equal to the pair repulsion at D and time ℏ/E the always-on potential for every pair i<j on rails a,b is

    [(i−j)²+(a−b)²+((x_i−x_j)/D)²]^(−1/2).

Use all fifteen terms. The orbital kinetic operator is unchanged from CCG1 with its stated domain. The interactions and rail controls are bounded self-adjoint matrix multipliers. A common constant can make the instantaneous energy positive. The reference Hamiltonian drops only the longitudinal difference in the potential, writing the remaining coefficient as K(i,j,a,b). Its free orbital evolution factors out. Assume no uncontrolled tunneling and access to a static bias on each used rail and a complex hopping between rails 0 and j within register j. These are logical couplings, including long transverse hops. No layout for the couplers is assumed.

Initially all labels are zero except the signal on rails 0 and 1 of register 1. Set the static energy shift of rail 1 there to cancel its relative Coulomb energy with all others at zero. Drive that doublet for π/2 at Hamiltonian σ_x/2 or σ_y/2 with sign chosen to map the desired circular or real eigenbasis to the two labels s=0,1. These rotations are exact in the square-pulse reference since other labels are fixed. Keep register 0 on zero throughout.

For j=2 through 5 in order, the ideal earlier labels are i s for 1≤i<j and all later labels remain zero. Define B_j as the energy difference between target rails j and 0 when all others are zero, summing K over all five neighbors with their actual register indices. The extra difference for s=1 is

    Δ_j=Σ_{i=1}^{j−1}[K(i,j,i,j)−K(i,j,i,0)−K(i,j,0,j)+K(i,j,0,0)].

Each summand is positive: the first exceeds the third and the fourth exceeds the second by strict transverse distance comparisons. The rational bounds give .55<Δ_j<3. Set a permanent bias −B_j−Δ_j on target rail j. This does not affect earlier transitions because that rail is then empty. Later it contributes only a branch phase. In each branch all inactive register labels are fixed. The target Hamiltonian up to a scalar has transverse term Ω_j σ_x/2 with Ω_j=Δ_j/√3 and detuning zero for s=1 or −Δ_j for s=0 (choose σ_z positive on rail j). Apply for π/Ω_j. The first branch flips, the second has rotation frequency 2Ω_j and returns to its initial rail. This proves by induction that the output patterns are all zero or (0,1,2,3,4,5) up to phases. Their disjoint supports remove relative phase from the count law. The scheme uses the field of earlier targets in addition to the signal field. Omitting those terms would mistune the pulses.

## SPA2 · PROVED · Stability for the stated control model

The five reference pulses take total time T=π/2+Σ π√3/Δ_j<30 in the chosen units. Each hopping Hamiltonian has norm below one. Replace its rectangular envelope by linear rise and fall of duration .0005 each inside the same slot with unit plateau. Each slot is longer than both ramps combined since Ω_j<2. Integrated norm error per slot is at most .0005 and hopping slew at most 2000 in units E²/ℏ almost everywhere. Bias magnitudes are bounded by 8E using five terms in B_j and Δ_j<3. They remain static throughout. The spatial perturbation per pair is at most (.004)²/2 by differentiation in squared displacement. Duhamel comparison on the common kinetic domain gives operator norm error

    δ ≤ 15 T (.004)²/2 + 5(.0005) < .01.

This estimate includes spectator evolution during the ramps. For any input, trace distance after evolution is at most δ by purification and the vector norm bound. No strict frequency cutoff is proved. Absolute timing, length, orbital preparation and bias accuracy have not been validated.

## SPA3 · PROVED · Blind reported labels, unknown uniform transmission

As in [755](../phase-755-collision-frontier/FINAL-MEMO.md), count one occupied rail per register with independent transmission q in [.09,.094]. Apply a common uniform random cyclic relabeling to reported rail labels and discard the offset. This commutes in law with equal thinning. Each reported rail mean is q/6. Physical pre-mask occupations can be informative. This result concerns restricted records, not intrinsic blindness of each bare sensor. The decoder needs only equality of labels. The passive ceiling below .037 of CCG3 uses the same averaged blindness, full routing, exactly six particles and no extra record. A comparison granting unmasked singles to one side would be invalid.

Call two or more survivors a success. Its probability L=1−(1−q)^6−6q(1−q)^5 is independent of the ideal rail string even with orbital errors. Conditional on success the subset is sampled independently of that string. Thus conditional label statistics are a stochastic map of the unthinned pattern and the distance bound δ still applies without division by L. Score +1 for all equal and −1 otherwise. For either chosen coordinate t the ideal conditional mean is t, hence the actual mean differs by at most 2δ uniformly on the disk. On its diameter the mean is affine by linearity, with slope at least 1−2δ by comparing endpoints. The unconditional score set to zero on failure has second moment L, giving central information ≥L(1−2δ)²>.091 for fixed apparatus by score Cauchy–Schwarz. This is not a nuisance-adjusted Fisher bound.

Use 50000 independent trials per coordinate, average the successful signs separately, put zero for an empty sample and project onto the disk. This requires no estimate of q. The guarantee assumes the stipulated control tolerances and independent readout, without drift calibration. For K successes in N trials, conditional variance for K>0 is at most 1/K, and squared bias at most 4δ². The empty event costs at most one per coordinate. By 1/K≤2/(K+1) for positive K and binomial integration E[1/(K+1)]=[1−(1−L)^(N+1)]/[(N+1)L]. With L₀=L(.09), total squared risk is at most

    2[2/(50001 L₀)+4δ²+(1−L₀)^50000] < .0017.

This counts 600000 electrons. The aperture is a finite control interval followed by ideal instantaneous readout of the confined rails. The exact arithmetic check rounds each reciprocal square root down by integer square root at scale 10¹² and encloses every signed sum before bounding duration.

## Limits and next dependency

After the first pulse no term changes the signal label. Dephasing that label then gives the identical final count law since every subsequent operation and final effect is block diagonal in it. A classical label alone need not specify the conditional orbital state after an imperfect first pulse. In the reference circuit a perfect early basis read and classical routing reproduce all records. Neither a contextuality witness nor superiority over unrestricted direct measurements follows. Unlike the incident packets of phase 720 the unknown disk is already encoded in two degenerate rails. Next test whether the advantage survives nearest-neighbor control and physical detector restrictions, with explicit comparison to direct access.
