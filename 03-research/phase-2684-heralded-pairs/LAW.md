# Finite minimax separation with stored successful captures
## Record check
[GS screen](bibliography/), [disk](../phase-2678-complement-disk/LAW.md), [inverse](../phase-2679-rotation-calibration/LAW.md), [attenuation](../phase-2682-orbital-attenuation/LAW.md), [pair POVM](../phase-2683-disk-holevo/LAW.md). Route 1827-272 also used a triplet measurement, with a different teleported signal. Reopen DH2683F with paid standards, random flags and biased competitors. Priority open.

## HP2684A · CONDITIONAL · Matched task
Use CD2678 at WT=2000, z=v₁+i v₂, |z|≤b=0.1. Independently attenuate each of the four incident orbitals into vacuum with the same unknown particle transmission η∈[0.8,1]. Write q=η². The independent gauge-invariant spectator is arbitrary and fixed. Phase fluctuations on orbital one rotate z with common unknown complex mean phasor a, 1≥|a|≥g=0.995 (sufficient RMS about an unknown phase 0.1 rad by the cosine inequality). Fluctuations are independent between trials with the same law for the 92000 unknown copies and 8000 standards of fixed coordinate w, |w|≤1, |w−1|≤0.01. All source attempts count. Loss, jitter and spectator do not otherwise depend on the setting. Loss is before windowing.

Permit ideal nondestructive measurement of total occupation of the four aperture modes L, storage of one successful copy until its partner arrives, and the joint even POVM below. No memory decay or output faults. The rival can access the full transmitted field one copy at a time with arbitrary POVMs, classical adaptation and all channel parameters supplied, but no quantum carryover. No changes to the incident encoding beyond phase rotations. Compare squared Euclidean worst risk, including biased estimators, at each fixed η. The proposed estimator does not use η.

## HP2684B · PROVED · Separate lower bound
Even remove phase jitter for the rival (it can simulate the random phase). DH2683B–C gives J=q and trace Fisher information ≤q/(1−b²) everywhere by rotating the radial axis. This includes arbitrary independent ancillary states. Conditional scores add since the past is classical. The radial prior 3(1−|z|²/b²)²/(πb²) vanishes on the boundary and has score trace 24/b² as in CD2678E. Integration by parts against the joint score gives expected error-score inner product two; bounded estimates after projection and the uniform score bound justify integration. Cauchy–Schwarz gives separate minimax risk at least

    L(q)=4/[100000 q/(1−b²)+2400].

The rival gets all 100000 trials as unknown copies. Giving it the exact nuisance parameters makes separate standards unnecessary.

## HP2684C · PROVED · Finite-window flag contamination
Compare the four-mode state on L with the ideal transmitted state on F, identifying labels. In CD2678D the positive matrix F*L is diagonalizable with eigenvalues cos θ_i, θ_i∈[0,π/2], and Σ sin² θ_i≤δ=1/25000 by the trace tail bound. Rotate both lists by the same diagonalizing matrix. Each new L mode is cos θ_i times its F partner plus sin θ_i times an orthogonal spectator mode. Zero angles need no partner. Hence the reduced state is obtained by a unitary generated up to sign by H=Σ θ_i H_i, where H_i=i(f_i†e_i−e_i†f_i) in annihilation notation for signal and spectator. This follows by the two-mode rotation on single occupation, identity elsewhere. Only these eight modes enter.

For their initial product density ρ the partial trace of [H,ρ] over the spectator vanishes by evenness. Also H_i² projects onto single occupation of the pair, and ⟨H_i H_j⟩=0 for i≠j since the signal anomalous moments vanish and its one-body matrix is scalar ηI/2. Thus with S=Σθ_i²≤δ/(1−δ) by the arcsine derivative bound, Tr ρH²≤S and ||H||≤2√S. The double commutator has trace norm ≤2||H²ρ||₁+2 Tr ρH²≤6S by Hilbert–Schmidt Cauchy–Schwarz and Tr ρH⁴≤||H||² Tr ρH². Integrating the second derivative with weight 1−t over [0,1] and contracting the partial trace bounds the four-mode trace norm error by 3S<ε=0.000121. Unitary conjugation preserves the double-commutator norm.

Flag total number two. In the ideal signal this has probability q and leaves the disk with coordinate az (or aw), since both electrons survived. In the aperture the probability p satisfies |p−q|≤ε/2 and p≥c q, c=0.9999. The normalized conditional state differs from the ideal conditional state in trace norm by at most 2ε/p. More precisely for the flag-restricted Pauli triple X,Y,−iXY, the conditional Bloch vector differs in Euclidean norm by at most (1+|z|)ε/(cq), by testing all unit Pauli directions on the unnormalized block and correcting its mass. Use bounds e_s=0.00021 on the signal and e_c=0.0004 on standards. This argument permits different flag probabilities in the two batches.

## HP2684D · PROVED · Random pairing
Pair consecutive successes within each batch. Conditional on the flag record the successes are independent copies of the same conditional state. On the flagged sector X,Y,−iXY are Pauli matrices with multiplicity three. Ignore multiplicity. Apply the four-phase triplet plus singlet POVM of DH2683F to each pair. For conditional Bloch vector (u,v,t), its complex output has mean μ=u+iv and squared fluctuation (3+t²−|μ|²)/2. Hence twice the fluctuation is at most V_s=3.001 for signals and V_c=2.04 for standards using |μ_c|≥0.99g−e_c and |t|≤e_c.

For M attempts K is binomial (M,p). Use the pair average, zero if K<2. For K≥2,

    1/(2 floor(K/2)) ≤ 1/(K+1)+6/[(K+1)(K+2)].

Clearing denominators gives a nonnegative difference for even K≥2 and odd K≥3. The expectations on the right without truncation are bounded by 1/[(M+1)p] and 6/[(M+1)(M+2)p²] by shifting the binomial coefficients. The failure probability is below 10⁻¹² by p>1/2 and M≥8000. Thus q times the mean squared deviation from μ is at most

    V(M,V₀)=V₀[1/((M+1)c)+6/((M+1)(M+2)c²·0.64)]+10⁻¹².

For the next step separate centered sampling noise (zero on failure) from the missing mean on failure. Their cross term vanishes conditionally.

## HP2684E · PROVED · Calibration and finite risk
Let Y,Z denote the two averages and use Y h(Z), projected to the disk, with h(Z)=conj(Z)/max(g²,|Z|²). RC2679D gives |h|≤1/g and |1−a h|≤|a−Z|/g. Conditional on signal success K≥2, the systematic part of the error is bounded by (e_s+b|a−Z|)/g. On failure the estimator is zero and squared error ≤b², covered by the failure allowance of V_s. The reference satisfies

    q E|a−Z|² ≤ V(8000,V_c)+(0.01+e_c)² < 0.0192²

by conditional centering on success and |a|≤1 on failure. Independence between batches, conditional centering of signal noise and the triangle inequality in mean square now give

    q risk ≤ [V(92000,V_s)+(e_s+b·0.0192)²]/g².

This controls the entire disk, with neither a known response phase nor a guaranteed number of successes. The flag and the two-copy measurement are additional physical requirements. The proof does not assert that they are available in present devices.

## HP2684F · NUMERICAL · Strict separation
[Exact control](checks/control.py), [results](experiments/control.txt). For all allowed η, q times paired worst risk is below 0.00003754, whereas qL(q)>0.00003818. The ratio is below 0.984, also after taking worst cases in η since the estimator is common. These bounds give a guaranteed reduction, not an exact optimum. The 2683 local 24.9 percent comparison had a different contract.

## HP2684G · NO-GO · Untrusted reference
If the standard orientation is unrestricted, choose opposite unknown points z and −z on the radius-b circle and opposite standards w and −w. Shift the common phase by π in the second experiment. Then all incident states after rotation coincide, so every joint record law agrees even without loss. Averaging squared distances to the two points gives worst risk at least b². An absolute phase convention or equivalent external information is indispensable for this coordinate loss.
