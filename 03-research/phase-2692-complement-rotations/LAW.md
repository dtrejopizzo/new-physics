# A fixed number-preserving receiver beyond labeled passive two-counter measurements
## Record check
[GS comparison](bibliography/), [simulation](../phase-2691-passive-simulation/LAW.md), [qubit blocks](../phase-2683-disk-holevo/LAW.md), [passive oracle](../phase-2679-rotation-calibration/LAW.md). Reopen PS2691F by interleaving density interactions with passive rotations. This uses no superconducting reference, ancillary occupied modes, number flag or coherent storage between copies. Independent priority open.

## CR2692A · CONDITIONAL · Contract
Use the same CD2678 continuous positive-band disk |z|≤0.1 at WT=4000 with independent copies, no incident loss, ideal final counts and a common independent gauge-invariant spectator. Each copy undergoes a random first-orbital phase with common unknown mean phasor a, 0.995≤|a|≤1. Use 92000 signals and 8000 standards at unknown fixed coordinate w with |w−1|≤0.01, |w|≤1. Permit four captured modes and a fixed circuit of passive unitaries and density phases exp(iθ n_i n_j), reading only two occupations. Compare every schedule of passive two-mode occupations on fresh copies, unlimited labeled settings, classical inter-copy adaptation and even full-line access. The rival may optimize its modes, including the aperture choice; it does not get extra interactions, coherent carryover or within-copy intermediate measurements. No switching or control-energy price is equated. The gain tests the added interaction resource, not a device at equal energy.

## CR2692B · PROVED · A three-block readout
Initially work on the incident four-mode code. Split into complementary pairs I=1j,J=kl with k<l as in [2688](../phase-2688-passive-trine/LAW.md). Let O=X on j=2 and O=Y on j=3,4. Write h=⟨J|O|I⟩, equal to the sign (−1,+1,−1) respectively times 1 for X and −i for Y. On the ordered pair use the rotation

    V = (1/√2) [[1, conjugate(h)], [−h, 1]].

It obeys V* diag(1,−1) V=O. Count orbitals 1 and 2. For u+iv=az the word probabilities 11,00,10,01 are (1+u)/6,(1−u)/6,(1+v)/3,(1−v)/3. The complex output T takes values 3,−3,3i/2,−3i/2 respectively. Thus E T=az and E|T|²=9/2 for every disk point, including standards throughout the unit disk. The ideal center Fisher matrix in transmitted coordinates is diag(1/3,2/3), trace one. DH2683C bounds that trace for every individual-copy measurement by one, while RC2679B limits passive two-counter choices to 1/2. Trace saturation does not imply optimal isotropic risk.

## CR2692C · PROVED · Density implementation
For each pair condition a swap j↔k on occupation of 1. On the pair this takes I to 1k and fixes J; there is no ordering sign since 1 stays first. Next, conditioned on occupation of k, rotate orbitals 1,l. In the basis (1k,kl) the orbital matrix W acts as S W S, S=diag(1,−1), because l∧k=−k∧l. Set W=S V S. On the two-particle sector the controlled operation is identity elsewhere: either k is absent or the other particle is j. Undo the controlled swap. Thus this subcircuit implements V only on the designated pair, and the three subcircuits compose without cross terms.

A controlled swap costs one π density phase in the antisymmetric orbital after passive diagonalization. A controlled W costs phases ±π/4 in its eigenbasis since det W=1 and trace W=√2. In the full Fock space these gates extend unitarily by second quantization conditional on the disjoint control mode. Total at most twelve density phases with summed absolute angles 15π/2. Other sectors need no prescribed action. A total operator-norm gate error ξ suffices below. A sum of elementary operator-norm errors ≤ξ implies it by telescoping, including passive gates. For an isolated phase error use |exp(iΔ)−1|≤|Δ|.

## CR2692D · PROVED · Window and implementation errors
Use the even taper χ of [2690](../phase-2690-finite-carriers/LAW.md) and the subspace spanned by χF. Let P be its projection. Choose the window isometry L=PF(F*PF)^{-1/2}. The sum of squared sines of principal angles is tr F*(I−P)F≤||F−χF||²_HS≤64π²/(WT)²≤1/25000 by the time-tail estimate. In particular the inverse exists. For any unit superposition of L, the coefficient vector in χF has norm ≤1/√(1−1/25000) by the same tail bound for I−χ². Thus every normalized row has RMS frequency ≤(9W+4/T)/√(1−1/25000)<10W and zero endpoint traces.

HP2684C's rotation argument applies since F*L is positive, the signal one-body density is scalar, and the spectator is independent and even. The four-mode trace norm discrepancy is <0.000121. The ideal code measurement extends by the circuit to every number sector. With ξ≤0.0002 the output trace norm discrepancy from the ideal experiment is bounded by ε=0.000121+2ξ, by expanding the two unitary factors. Hence |E T−az|≤3ε and E|T|²≤9/2+9ε. This remains true for the standard with z replaced by w. The leakage bound covers the occupied sea; it does not provide a means to synthesize arbitrary capture modes.

## CR2692E · PROVED · Strict paid comparison
Let Y,Z be sample averages on signals and standards. Project Y conjugate(Z)/max(g²,|Z|²) to the disk, g=0.995. By RC2679D and independence, centering signal noise first and using the mean-square triangle inequality, the paired-orbital circuit risk is at most

    U=[V/92000+(3ε+0.1√(V/8000+(0.01+3ε)²))²]/g²,   V=9/2+9ε.

This is a single-copy circuit. No two-copy triplet measurement enters. For the passive rival fix a=1, give all nuisance parameters and 100000 signal copies. RC2679F's radial prior bound applies to all biased or unbiased estimates and all adaptive schedules: at radius r the conditional trace is at most f(r)=[1/(1−r)+1/(2+r)]/3, whose prior mean is at most [f(0)+f(0.1)]/2 by convexity and the prior mean radius bound. Hence

    L=4/[2400+50000(f(0)+f(0.1))]=189/2544650.

The strict gap persists even without calibration uncertainty: fix a=w=1 and use the same bound U. Thus even a labeled random passive measurement cannot exactly simulate this circuit on the whole signal disk by a parameter-independent stochastic map. Otherwise simulate the signal trials and supply the known reference distribution as classical randomness, contradicting L.

## CR2692F · NUMERICAL · Checks
[Code](checks/control.py), [results](experiments/control.txt). Exact Gaussian-integer checks of the two-particle action and rational comparisons give U/L<0.79 for ξ=0 and <0.91 at ξ=0.0002. These are worst-risk bounds on the stated disk. The angle-error budget is a sufficient control assumption, not a measured tolerance.

## CR2692G · NO-GO · Removing the converter
For purely passive processing the unknown coordinate changes only one coincidence slope per setting. RC2679B controls even the random labeled menu; it cannot reach the ideal trace one at center. PS2691's simulable gate and the present circuit have different controls and different capture rows. The result neither attributes the improvement to the earlier two density phases nor rules out passive readouts with more simultaneous counters.
