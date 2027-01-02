# A thermally occupied loss port can replenish the selected mode
## Record check
[GS bound](bibliography/), [RL2743](../phase-2743-reduced-loss/LAW.md), [pulses](../phase-2742-lossy-release/LAW.md). Reopen 2743-5. Keep the controlled refill in the comparison rather than charging its entire size as an error.

## ER2744A · CONDITIONAL · Resources
Retain LR2742 with equal lanes, independent thermal inputs, constant lost fraction 0≤ε≤0.1 and identical storage survival 0.95≤u≤1. For the destination packet h write f=〈h,Fh〉 and σ²=〈h,F²h〉−f². Work at f=1/2, σ≤10⁻⁴. This is the spectral variation of the occupation multiplier, not the variance of the occupation bit, which is 1/4.

## ER2744B · PROVED · Keep the refill
For a memory bit m the exact aligned conditional covariance in RL2743B has selected entry (1−ε)m+εf. Compare to its block diagonal part across h and its complement. The off-diagonal difference has singular values εσ twice by rank one of each cross block. The [mixed Gaussian bound](../phase-2743-reduced-loss/LAW.md) applies separately for every word. The comparison exterior remains independent of the word. Total half distance before additions is at most

    D=0.000014+8εσ ≤0.000094.

The diagonal comparison channel on an original source bit i has occupied probability εf+wi, w=u(1−ε), independently across lanes conditional on the original word.

## ER2744C · PROVED · Full information weights
Let b=1−εf−w/2 denote output vacancy per orbital. Proper bit marginals remain products. Full vacuum probability is b⁴±w⁴/32: sum the original parity distribution against the four vacancy factors 1−εf−wi. Joint success is b² since any two marginals factor and the injected spinors are in distinct arms. As in SF2741D only initial vacuum retains transverse dependence under common hidden phase. Thus the two comparison directional informations on the full field are

    t_±=b²/2 ± w⁴/(64b²).

At half filling b=1/2+(1−ε)(1−u)/2≥1/2. Dropping refill would change both the normalization and the flag probabilities.

## ER2744D · PROVED · Bounded aperture comparison
Use the same accepted-pair X criterion and τ=0.99 as LR2742. The plus signed statistic has slope τ²t_+ and second moment ≤t_++4(1−τ) by the bit replacement bound. The independent spectator needs no calibration for this information inequality. Actual endpoint scores are bounded as in LT2739D since the arm number symmetries persist. With P=12·0.000094/(1/4−0.000094) the actual directional ratio is at least

    [τ⁴t_+²/(t_++0.04)−P]/(t_−+P) > 1.12.

The [exact check](checks/) covers the closed rectangle with 5000 boxes of side 0.001. It uses the minimum of w and maximum of b for the contrast term, then the lower b for the plus baseline and upper b for minus. The numerator increases with t_+, and all lower numerators are positive. The minus oracle sees the entire emitted field but no loss port.

## ER2744E · PROVED · Simultaneous scale conditions
Let Ω_T=k_B Θ/ℏ be thermal angular frequency. Choose the real sin³² envelope of LR2742 with a symmetric spectral taper and place its carrier at μ/ℏ=68π/T in the chosen energy coordinates. The frequency probability density is even about the chemical potential, so Fermi symmetry gives f=1/2 exactly. This requires energy alignment, not an unknown-edge theorem.

For the untapered unit envelope, the squared derivative norm is (32π)²/63 in dimensionless time, by the ratio of integrals of sin⁶² and sin⁶⁴. The taper is bounded by one and retains squared norm ≥1−2⁻⁶⁴. Thus the angular rms detuning is below 13/T. The global Fermi slope is ≤1/(4Ω_T), hence σ≤13/(4Ω_T T). It suffices that Ω_T T≥32500. Together with the LR2742 peak K, laboratory slew S, hold H and constant pre-release decay λ this requires for our certificate

    max{32500/Ω_T,(41/K)²,(52000/S)^(2/3)} ≤ T ≤ 0.04/λ−H.

For example take H=T and the minimum thermal duration with caps large enough. Then λ/Ω_T≤1/1625000 suffices. This dimensionless scale example is not evidence of laboratory availability. At fixed chemical potential and energy convention the carrier relation must also be met.

## ER2744F · PROVED · Boundary
The sufficient bound prices spectral spread, not mean occupancy alone. Two narrow frequency lobes far on opposite sides of μ can have f=1/2 by reflection but σ approaching 1/2 as their distances in thermal units grow, directly from the Fermi limits. Thus the half-filled result cannot be inferred from the mean without a spread hypothesis. This is a limitation of the certificate, not a no-go for broadband packets.

## ER2744G · NUMERICAL · Replay
[Rational margins](checks/) include the interval comparison, packet moment and direct word sums. B–F DERIVED. Priority open.
