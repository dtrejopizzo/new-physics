# CLOSED · Short trains without replacing the joint experiment by independent shots
## Record check
[Screen](bibliography/). Reopen [1799](../phase-1799-local-parity-train/FINAL-MEMO.md) with G≤20. Keep its ports, two dots, fixed gate and readout, common nuisance and independent white dumps. The operator estimate, martingale cutoff and gaps were chosen during analysis. Priority OPEN.

## ST1800A · PROVED · Uniform conditional kernels
Work first with the exact swaps of 1799 C. Each slot has the two loaded rows of 1799 A, on [−1,0] and [0,1] relative to its center. Write P=G+2 for center spacing in units T. Let C denote their finite covariance, E its off-slot part, λ=.95, and L=λ(165/128)²/(499/192) where 165/128 is the raw spline integral. By [1798 B](../phase-1798-remote-parity/FINAL-MEMO.md) and the upper spline enclosure in the replay, the within-slot off-diagonal modulus is between
    l=λ·.273524 and H=λ(1.741/(2π)+1/300)
uniformly for 0≤Θ≤.01. Diagonals are 1/2. The thermal multiplier is a probability mixture of translated negative-frequency steps (mix with its negative derivative, or a point mass at zero). It suffices to bound E for each step. For slot difference k≠0, each kernel element between times x,y relative to the two centers has a phase factored into row and column phases, times a constant of modulus 1/(2π) divided by kP+x−y. Thus each loaded cross entry is bounded by a/|k|, a=L/(2πG).

A stronger norm estimate avoids a growing harmonic sum. Replace the denominator by kP. For each fixed x,y and step shift the matrix in slot indices is a diagonal unitary modulation of the finite compression of 1/k off diagonal. Its operator norm is at most π: multiplication by i(π−t) on the normalized Fourier circle has these nonzero Fourier coefficients by integration by parts and mean zero. The residual reciprocal error is ≤2/(k²PG). Summing both directions costs ≤20/(3PG), since Σ_{k≥1} k^−2 ≤ 5/3 by summing through 5 and bounding the remainder by 1/5. Integrate with the absolute pulse weights, include 1/(2π), and bound the two-by-two array of orientation blocks by twice the maximum block norm. Hence
    ‖E‖ ≤ B=2L[1/(2P)+20/(6πPG)].

For a past set S of observed occupation bits with diagonal pattern R, the conditional inclusion kernel on the next rows U is
    K=C_UU−C_US (C_SS−I+R)^−1 C_SU.
Indeed the probability of any further all-occupied subset divided by that of the past pattern is its principal minor of K by the signed pattern determinant of 1799 B and block elimination. The signs from past vacancies cancel. The past matrix differs from R−I/2 by at most H+B in norm, or B when at most one row per slot is revealed. Take H+B<1/2. For a chronological past, each new row has squared cross norm at most 2·(5/3)a² with both rows revealed per past slot, half that with one. Consequently the two-row correction has operator norm ≤b and the separate one-row probability shift is ≤m, where
    b=4(5/3)a²/(1/2−H−B),    m=(5/3)a²/(1/2−B).
These inequalities hold for every past pattern, without any assumption that the occupied dots in different slots are independent.

## ST1800B · PROVED · Joint direction concentration
Use the [1798 C](../phase-1798-remote-parity/FINAL-MEMO.md) product-direction statistic. In each group rotate coordinates for analysis so its ideal mean points along the positive real axis. Let s_b,s_f be the two occupation signs 2n−1. Given both occupation histories through the preceding slot, the new conditional mean of twice the recorded complex direction is proportional to
    exp(iγ/2)[cos(γ/2) E s_b + i sin(γ/2) E(s_b s_f)].
The proportionality factor has known group phase up to the common nuisance and magnitude in [.729,1] by the fixed independent contrast assumptions. A global reversal of phase convention conjugates the formula. By the two-row minors,
    E(s_b s_f)=4[(K_bb−1/2)(K_ff−1/2)−|K_bf|²].
Thus for b<l/2, the real conditional mean is at least
    R₀=.729(1−1/8000000)·4[(l−b)²−b²],
and the perpendicular conditional mean has modulus at most .001 b. Here |γ−π|≤.001. Enlarging the history by previous readout randomness changes nothing because, conditional on the classical pattern, the independent rails and detector draws are local. This follows from diagonality as in 1799 B. The earlier count is used in the same slot, never included in its own past.

For either group of n=50000 consecutive trials, each directional projection has conditional second moment 2 by uniform X/Y choice and squared sign one. After subtracting conditional means the increments have mean zero, absolute value ≤4 and conditional variance ≤2. Therefore the perpendicular sample mean has root mean square ≤√(2/n)+.001 b by orthogonality and the triangle inequality. For a radial threshold c=.145 below R₀ put d=R₀−c. The probability the radial mean falls below c is bounded by
    p=exp[−nd²/(4+8d/3)].
Indeed for a centered increment, expanding the negative exponential and using j!≥2·3^(j−2) for j≥2 gives conditional moment at t in (0,3/4) at most exp[t²/(1−4t/3)]. Iterate and set t=d/(2+4d/3). The same bound works conditional on the preceding group. Normalize each mean and take the relative phase as in 1798. The good-event squared chord error is bounded by the squared perpendicular mean divided by c² and the bad-event loss by 4. The relative squared chord risk is at most
    4[(√(2/n)+.001 b)²/c²+4p].
No independence between reference and signal groups is needed.

## ST1800C · PROVED · What a separate receiver can learn
Keep the comparator of 1799 D. For each slot on a preassigned schedule retain either the electronic rail or the remote occupation, never both. For rail slots simulate the hidden dot bit and prepare the corresponding phase-rotated rail without disclosing that bit. For remote slots simulate only the remote bit. Tracing the other outputs makes this exact even for a collective rail measurement. The simulator's selected bits are not extra data for the receiver.

Against independent fair bits, the chain relative entropy in nats is ≤2Nm²/(1−4m²), N=100000. Factor the likelihood sequentially and take expectations. Each Bernoulli divergence from fairness at shift x has value and slope zero at zero and second derivative 4/(1−4x²), with |x|≤m by A. Total variation is at most q=√[Nm²/(1−4m²)]: grouping the positive likelihood differences into one event decreases divergence by convexity of u log u, and the resulting binary divergence has second derivative ≥4 in its first probability. Data processing transfers this distance to any final readout. Independent fair bits recover the product comparison of 1799 D, with risk at least 1.682 even granting all nuisance values and up to N signal slots. The loss ranges from zero to four, giving separate worst risk ≥1.682−4q. Conditioning on both rows in this step would unjustifiably expose same-slot phase information.

## ST1800D · NUMERICAL · A common short schedule
[Replay](checks/local.py) uses the 1798 spline log series with reversed weights for an upper bound, π>3.14, upward integer square roots and rational exponential lower sums. Add 4 times the reset distance 4N exp(−30) from 1799 C to the joint upper bound and subtract it from the separate lower bound. Initial G=7 gave a separate lower bound near .705, missing the target. That bound does not rule out the device. For G=9 the [output](experiments/local.txt) gives joint risk ≤.007622 and separate risk ≥1.11808. Center spacing is 11T and total schedule ≤1100000 T including a final gap, provided readout takes at most 7T and gate and dump each take T. Both bounds are uniform over the sharp and thermal range, with independent white reset ports and the 1799 electronic assumptions. They give a sufficient spacing, not a minimum.

The comparison excludes pairing both outcomes, access before the interaction, arbitrary extra bath modes, or bypassing the gate. A classical correlated flag still reproduces the observed statistics. The ideal unbounded-band reset resource remains a physical weakness. Next test finite-band reset correlations and occupancy bias under this same short schedule. No hardware or four-pillar closure.
