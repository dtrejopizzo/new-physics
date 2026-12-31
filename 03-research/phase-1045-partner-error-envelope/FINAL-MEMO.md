# CLOSED · Robust partner advantage with unknown gain

## Record check

[1044](../phase-1044-common-filter-certificate/FINAL-MEMO.md) route 1044-2 reopens under asymmetric losses and coherent errors. Keep [1043](../phase-1043-thermal-partner-separation/FINAL-MEMO.md) input, phase labels and pre-processing loss convention. [Design](DESIGN.md), [search](bibliography/), [checks](checks/margin.py), [receipt](experiments/margin.txt). The numerical box, sample split and fixed gain were chosen during analysis. They are sufficient tolerances, not optimized thresholds. Priority OPEN.

## PEE1045A · PROVED · Simultaneous nuisance class

Use independent vacuum attenuations m,t in [0.75,0.80] for the released memory and selected line mode. They may differ between the signal and pilot arms but are constant within each arm. No calibration of their values is supplied to the partner estimator. Keep the source ideal as in 1044. In the full output line plus terminal auxiliary let l be the partner and z its unit orthogonal complement inside span(g,j'). Allow the selected vector before taper to be

    λ l + exp(iψ) √(1−λ²) z,     0.98≤λ≤1.

λ is constant per arm. The spectator phase ψ is arbitrary. The implemented vector is the normalized tapered projection of this vector as in 1044. The memory phase in slot i is the corresponding arm angle α (θ+δ or δ) plus an arbitrary drift ε_i with |ε_i|≤0.0015 radians. This includes residual phase of the overlap after a common offset. The nuisance sequences are fixed before data collection. Analyzer settings can adapt to prior counts. This is a two-direction misalignment model, not arbitrary leakage into unboundedly many unobserved modes.

The control certificate of 1044 holds uniformly: any unit combination of g and j' pulls back through the source to a unit vector in span(s,a,b), since m,g,j' span the image of those three inputs. Its line input is a combination of a,b with coefficient norm ≤1. The envelope bound √12 times √2 and the same derivative factors as CFC1044C are below 5, 5000 and 5000000. Thus the raw source-column bounds apply without the factor 1.42. The auxiliary tail bound uses initial total norm one. The receiver inverse design inequalities remain sufficient at capture probability t≤0.8. Equivalently fixed 0.8 capture followed by additional vacuum loss implements the range. No knowledge of m,t,λ or ψ is needed by the angle decoder. The error model describes realized channels and does not assert that arbitrary actuator deviations remain in this class.

## PEE1045B · PROVED · Reduced record and matched comparator

In the pure reference of TPS1043B the m-mode (memory) and l contain a single electron of occupation weights 3/4 and 1/4 and z is independently filled. For clarity m in formulas below denotes memory transmission. The selected pair has occupations 3m/4 and t(1−3λ²/4), and off-diagonal modulus √(3mt)λ/4. The balanced difference Z at setting β has

    E Z=A cos(α+ε_i−β),    A=√(3mt)λ/2,
    E Z²=3m/4+t/4+(3t/4)(1−λ²)(1−2m) ≤ 0.8.

The second identity subtracts twice the double count, the determinant 3mt(1−λ²)/4. Thus A≥0.636 and |A/0.665−1|≤0.044. The reference is a product across disjoint slots. The combined thermal and taper TV error is at most 2·10^−15 by 1043–1044, including all adaptive classical processing.

Grant a matched emitted-plane decoder the exact drift schedule, exact nuisance values and the untapered emitted direction at 0.8 transmission on both modes. It can apply the drift unitaries or undo them and synthesize the lower efficiencies by extra vacuum attenuation. The common offset remains unknown. Its collective minimax lower bound >0.000139 holds by TPS1043C for every fixed nuisance schedule independent of the unknown phase (and hence for the worst case). The tiny taper correction for matched g is covered by the strict numerical margin there. This comparator does not get to rotate g toward j'. If such rotations were freely available to it, the partner itself would lie in that enlarged class.

## PEE1045C · PROVED · Global estimator and finite gap

For each arm use 5000 differences per rough quadrature, normalize their two sample means and call the resulting angle β₀ (any fallback at zero). Use the remaining 40000 settings at β₀+π/2. Add their mean divided by A₀=0.665 to β₀, without fitting a gain. Subtract the two corrected angles and report the corresponding unit vector. This consumes exactly 100000 slots, half of them pilots.

For analysis divide the rough vector by its true A. Its expectation is within √2·0.0015 of the unit direction by the Lipschitz bound for sine and cosine. The probability that the vector misses by more than 0.21 is ≤4 exp(−5000·0.636²(0.21−0.0022)²/4)<4·10^−9 by Hoeffding on [−1,1]. On success the residual angle u=α−β₀ is acute with |sin u|≤0.21 and hence |u|≤0.22. The perpendicular coordinate of the normalized-for-analysis vector has second moment at most

    0.8/(5000·0.636²)+2·0.0015² < 0.0202²,

since the rough groups are independent in the reference. Its parallel coordinate is at least 0.79 on success. By the arctangent inequality the L² norm of u times the success indicator is at most 0.0202/0.79.

Condition on both rough records. Each final mean correction has variance ≤v=0.8/(40000 A₀²). Its conditional angular bias on success is bounded by

    |u−(A/A₀) sin u| + 1.044·0.0015
    ≤ 0.0525 |u| + 1.044·0.0015,

using |u−sin u|≤|u|³/6. Thus its bias times the good-event indicator has L² norm at most b=0.0525·0.0202/0.79+1.044·0.0015. On simultaneous success, conditional independence of the two final records bounds the integrated squared difference error by 2v+4b². Chord loss never exceeds four and is bounded by squared unwrapped error. Union bounding failures and restoring the physical stream gives

    risk ≤ 2v+4b²+8·(4·10^−9)+8·10^−15 < 0.000126.

This is over 9 percent below the strict matched lower bound, even with its genie information. The attenuation and rotation assumptions can hold simultaneously. The result is about expected loss under the model, not a measurement of device accuracy.

## PEE1045D · NO-GO · Offset ambiguity

For deterministic signal and pilot labels and allowed independent drift radius r≤π/4, take θ=2r, δ=−r, drift −r on signals and +r on pilots. Reverse all signs for the second model. Every physical phase is zero in both cases, including when probing the entire quantum output. The average chord loss of any unit estimate over the two hypotheses is at least 2−2 cos(2r), by maximizing its projection on the mean target. At r=0.006 radians this exceeds 0.000139 by cos x≤1−x²/2+x⁴/24. This excludes a uniform guarantee below that particular target for arbitrary label-dependent drift at that radius. It does not establish equality of the two receiver risks or rule out a better reference design.

The next test is to interleave private pilot labels against drift committed before each label, without assuming a stable arm-specific calibration. Source errors outside the two-mode rotation, actuator noise, resource matching and priority remain open.
