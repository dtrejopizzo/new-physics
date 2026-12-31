# CLOSED · Feedback advantage on the same collected electron state

## Record check

[1107](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) changed the source. [1104 OAB3](../phase-1104-occupied-aperture-bound/FINAL-MEMO.md) compares with a full baseline. Here both receivers see exactly the same finite list of captured modes, including sea contamination. [Search](bibliography/) incomplete. [Checks](checks/) cover scalar budgets. Priority open.

## SCS1108A · PROVED · Separation

Use the [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) source and scaling of 1107, with a filled sea below zero and one positive band of width W. Write K=M+3+D, L=log(1/δ). There exist an embedding and a common collector of K orthonormal temporal modes in one interval such that

    TW/(2πℏ) = O(M),    E_center T/(2πℏ) = O(M+L).

On the unchanged source, the adaptive passive receiver with one additional electron of [1105 AEI2](../phase-1105-adaptive-exchange-instrument/FINAL-MEMO.md) beats the best fixed global passive mixer and occupation array with the same auxiliary budget by Ω(δ) in summed explained payoff. Even o(√D) independent filled Slater ports plus arbitrary empty ports on the fixed side suffice for the converse. Both receive only the common collector output. No claim against a fixed array free to collect other modes of the interval, unlimited filled supplies, or arbitrary active interactions. The collector and memory are ideal. For L=O(M) a sufficiently high fixed ratio E_center/W suffices. Otherwise the construction pays a growing ratio. This does not settle the fixed-band gap of 1107.

## SCS1108B · PROVED · A flat central interval with a controllable negative-frequency tail

Use dimensionless time u=t/T and Fourier frequency ν=ET/(2πℏ) with kernel exp(−2πiνu). Let k=ceil(8(K+L)), and let w be the indicator of [−3/8,3/8] convolved with k probability boxes of width 1/(4k). It lies in [0,1], equals one on [−1/4,1/4] and vanishes outside [−1/2,1/2]. Take the span of

    w(u) exp(2πi(C+2j)u),   0≤j<K,    C=32K+8k.

The central half gives squared norm at least half the squared coefficient norm by orthogonality. The full interval bounds it above by that coefficient norm. Use band [C−32K,C+32K]. The window transform has modulus at most

    min(1,1/(π|ν|)) min(1,4k/(π|ν|))^k.

For a unit vector the sum of absolute coefficients is at most √(2K). Outside the band the distance to the nearest carrier starts at ≥30K on each side. Integrating the squared envelope bounds leakage by 4K/(30π²K)<1/2. For negative frequencies alone the distance starts at C≥8k, giving leakage at most 2K 4^(−k)/(π² C) ≤ 4^(−k). Both bounds hold on the entire span.

Diagonalize the band compression on this temporal span. Its orthonormal eigenmodes g_i have mutually orthogonal band projections of squared lengths λ_i≥1/2. Let b_i be the normalized projections. Choose orthonormal fillers d_i inside the band orthogonal to all b_i. For p=1/4 take the K source modes

    f_i = √(p/λ_i) b_i + √(1−p/λ_i) d_i.

Assign them to the three head, M first selected rails and D register modes. The remaining finite input modes fit in the infinite band space perpendicular to all b_i,d_i. Thus ⟨g_i,f_j⟩=√p δ_ij and all unused modes have zero collector overlap. They are deliberately unobserved in both arms.

Write g_i=√p f_i+√(1−p) v_i. The v_i are orthonormal and orthogonal to all bank modes. Their joint expected sea count is ≤K 4^(−k)/(1−p). The restriction of the independent gauge-invariant sea to these modes is diagonal in a rotated occupation basis by diagonalizing its covariance and expanding Wick determinants. Its probability of nonvacuum is bounded by this mean. The input on bank modes factors from these ports, so replacing them by vacuum changes every bounded payoff by O(K 4^(−k))=o(δ), uniformly over receivers. No truncation of the sea in the physical model is assumed.

## SCS1108C · PROVED · Same-input upper and lower bounds

After this replacement the collector is uniform independent attenuation on active modes and complete loss on unused modes. Label-independent survival flags for each bank on the active two-electron subspace may be disclosed to the fixed receiver for an upper bound. More precisely, the reduced state is block diagonal in the two collected bank numbers: the lost complements are orthogonal by bank and unused directions. Terms involving unused selected rails in the head-tail block vanish. All selected diagonal changes cost O(M/n)=O(δ²). Unselected sectors lose A and have zero signed rail moments after tracing it. On the head, absence of A also leaves zero signed moments. Their remaining report costs are nonpositive.

For A present but B lost, the head contributes at most its mass times P=4c²/3, c=1/8. The cross term costs O(t/√M), t=δ/128, by the normalized Weyl traces. With both present, subtract the head baseline and denote its nonnegative slack by g including the head weight a=3/4 before attenuation. Apply the proof of OAB3 using just this head slack: its first inequality uses only the head contribution and all later estimates use only the head and selected cross block. The missing selected rails can be padded by empty modes, since projection onto the first rail simply inserts that projection on the tail side of R and can only decrease its norm and Lipschitz bound. Equivalently extend the array to the omitted modes by counting them in separate ports. Thus the conditional block before multiplying by p² contributes at most

    aP − g + O(t/√M + t √(g+(r+1)/√D) + δ²),

with r occupied laboratory auxiliaries. Maximizing over g and summing blocks bounds every fixed payoff by apP+o(δ) for r+1=o(√D). Flags here only separate a mixture for bounding the payoff of the original fixed measurement, without any intermediate measurement of a coherent branch.

AEI2 with the absent-bank rules of 1107 earns at least

    apP + p² (1/π) 8c²t/9 − O(δ²+t/√M).

In particular Alice checks total count at the end, with a zero report when A was absent. With B absent she uses a dummy reply, harmless on the head. Both bounds survive the uniform sea replacement error. This proves the separation without discarding trials. The small coefficient does not establish a macroscopic effect.

## Next decision · OPEN

Determine whether one can avoid the growing carrier price at fixed positive band by exploiting the actual sea rather than replacing it by vacuum. Compare the required sea suppression against the best fixed readout on the same noisy input. The unrestricted fixed-supply problem and calibrated finite-shot gate remain open.
