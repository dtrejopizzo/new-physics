# Projection nearly equalizes the replacement penalty at a fixed target
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RR2129](../phase-2129-record-replacement/LAW.md), [FR2128](../phase-2128-finite-risk/LAW.md), [UB2127](../phase-2127-unknown-bath/LAW.md), [CS2105B](../phase-2105-collective-scores/LAW.md). The two-case antipode construction and symmetric prior bound were selected during analysis. Priority open.

## PR2130A · CONDITIONAL · Decision
Keep the RR2129 experiment, including paired phase errors, 30 persistent logical qubits, 99600 independent input copies, unknown stationary bath and multiplier. The baseline estimates with the average of (α+k H_{−i})Y_i and the joint family subtracts λT, with leave-out tag fraction H_{−i}, batch pointer average Y_i and average signed-axis mark T. Here both undo the frame and then project radially onto the promised ball of radius R=100000^(−1/4). This local prior restriction is stronger than membership in the unit Bloch ball.

Let Bε,Jε be minimax squared errors with fresh optimization in the two families under full-record TV radius ε=.00002. Subscript zero removes only that final contamination. Write W for the worst risk of a fixed projected fit before TV, including the other modeled errors. A fit is competitive here if W≤.015². This cutoff will be justified below.

## PR2130B · PROVED · A competitive fit cannot have two small channels
Write G=max(|α|,|α+k|). If G<.15 and |λ|≤1, take a boundary target, zero paired errors and nominal acquisition. By FR2128E, each coordinate has RMS ≤.065, so the pointer contribution has vector RMS at most .15√3·.065 by the triangle inequality. The oriented tag has squared RMS at most .1/N+.1²R²/9 for N=99600, by the independent Bernoulli tag law with h<.1 and mean h s/3 after rotation. Projection decreases the norm. The reverse triangle inequality gives error RMS strictly greater than .015. Hence either G≥.15 or |λ|>1 for every competitive fit. No coefficient upper bound is needed.

## PR2130C · PROVED · Antipodes from valid records
For any target of length r choose a unit direction v opposite it (arbitrary at zero) and an identity outer frame. We construct a report whose projected direction differs from v by at most .0002.

If G≥.15 choose the empty or full tag pattern attaining G, so T vanishes. In every batch round the vector .47 v times the gain sign to the nearest pointer labels. Their normalized spacing is below 10⁻¹², and the rounded report times G still has norm above R. Otherwise |λ|>1. Choose the signed count differences along the three axes by rounding −sign(λ)·.1 N v componentwise to integers. Each magnitude fits within N/6 available sites of the chosen sign. Choose pointer labels nearest zero in every batch. Then after dividing the estimate by |λ| its distance to .1 v is bounded by √3(1/(2N)+10⁻¹²), including all leave-out gains. The norm before projection again exceeds R. Normalizing a perturbation of a vector of norm a changes its direction by at most twice the perturbation norm divided by a, by the reverse triangle inequality. Both cases give the claimed angular chord bound.

Consequently the maximum squared loss M on syntactically valid records satisfies

    (R+r)² − η ≤ M ≤ (R+r)²,    η=4·10⁻⁸ R².

Indeed the deficit equals Rr times squared chord distance. The construction uses the full-record corruption model. It would require revision if trusted auxiliary data could not be modified.

## PR2130D · PROVED · Exact TV formula and radial reduction
At fixed target and nuisance, let L be the pre-TV loss random variable, F its CDF and m its mean. On this finite record space worst expected loss is

    m + εM − integral from 0 to ε of F⁻¹(t) dt.

To see this, remove the cheapest ε mass, splitting an atom if necessary, and put it at a maximum-loss record. No other move of that mass can improve either term. Moving less cannot help since the removed loss never exceeds M. Overlap of removed and restored mass is permitted. In particular, the lower-tail integral lies between zero and εm.

Let Zε be the infimum over fits of the supremum over pre-TV conditions of m+ε(R+r)² for either family. With Vε the corresponding actual minimax value,

    Zε − ε(.015²+η) ≤ Vε ≤ Zε.

Indeed C applies to every competitive fit with m≤.015². Noncompetitive fits have both objectives above .015² because the adversary can do nothing. Section F gives a feasible upper below that threshold for both objectives. This reduction has error below 4.501·10⁻⁹ and keeps the radial penalty inside the supremum. It does not assume the worst target is on the boundary.

## PR2130E · PROVED · Collective calibration-independent floor
Fix bath factors (1/2,9/80), no additional faults and the prescribed filters. Use the central output density ρ and its three Bloch derivatives D_j in the block convention of UB2127. Define Sρ(X)=(ρX+Xρ)/2. The central trace information is I₀=Σ tr D_j Sρ⁻¹(D_j). It bounds classical trace information by the effectwise Cauchy inequality of CS2105B. Product scores add because each score is centered. Loader rotations preserve the trace. Conditioning on the independent frame is allowed.

For target s the affine perturbation D(s) satisfies −rρ≤D(s)≤rρ by positivity at opposite unit inputs. In Hilbert–Schmidt space, A=Sρ^(−1/2) S_{D(s)} Sρ^(−1/2) has spectrum in [−r,r] by the same order comparison for left and right multiplication. Averaging opposite inputs replaces (I+A)⁻¹ by (I−A²)⁻¹≤I/(1−r²). Thus an even prior gives integrated trace information at most N I₀/(1−R²) for this fixed acquisition, including collective processing. The argument uses fixed loaders independent of the unknown target.

Take prior density proportional to ψ² on the ball with ψ=sin(πr/R)/r continuously extended at zero. Its trace Fisher information is 4π²/R² by integrating |∇ψ|² and using the radial Laplacian equation with zero boundary values. Integrate the joint score against estimate minus target. Integration by parts gives 3 and the cross term of prior and conditional scores vanishes. Cauchy yields the lower bound

    L₀ = 9 / [N I₀/(1−R²)+4π²/R²].

The [check](checks/control.py) solves the central equations exactly for the rational block data. Imaginary entries store their imaginary coefficients, so the Hilbert–Schmidt pairing uses the real dot product. The central block has no rounded roots and is checked above 10⁻⁸ I by elimination. Rounding square roots at 110 decimals changes each derivative entry by less than 10⁻¹⁰⁸. The inverse has norm below 10⁸, each derivative has Hilbert–Schmidt norm below 2, hence the trace allowance 10⁻⁹⁰ suffices. Use π<22/7 and outward radius bounds.

## PR2130F · PROVED · Reoptimization
Use the baseline UB2127F fits and their finite nominal upper bounds in [FR2128G output](../phase-2128-finite-risk/experiments/control.txt). Both gains have magnitude below 31, so FR2128F with both gain bounds set to 31 prices paired errors. Projection only lowers clean loss. Denote this computed upper by U₀. Even U₀+4εR² is below .015². The joint family contains the baseline. For either family, taking infima of the bounds (1−ε)W+ε(R²−η) and W+4εR² gives

    l=ε(R²−η−U₀) ≤ Vε−V₀ ≤ u=4εR².

In particular the absolute advantage B−J changes by at most u−l. Write p=J₀/B₀ in [L₀/U₀,1]. The change in relative advantage 1−J/B equals (p ΔB−ΔJ)/Bε, hence has magnitude at most (u−l L₀/U₀)/L₀. These are refitted bounds, independent of whether the optimizers exist.

## PR2130G · NUMERICAL · What contamination can explain
[Exact arithmetic](experiments/control.txt). The first two columns after capture bracket either family's squared risk in trillionths. The next bounds the absolute change of the difference in the same units. The last is in percentage points.

| Capture | Pre-TV interval | With TV | Gap change at most | Relative advantage change at most |
|---|---:|---:|---:|---:|
| .9 | 150692966–194994325 | 150752311–195247315 | 193645 | 0.1375 |
| 1 | 134388645–170477485 | 134448480–170730475 | 193155 | 0.1532 |

Thus if orientation has zero projected advantage before contamination, this TV budget alone cannot produce the multi-percentage-point savings seen in the raw comparison. The same reasoning allows a pre-existing projected advantage. These overlapping intervals do not determine its size.

## PR2130H · OPEN · Remaining decision
Resolve the pre-TV projected risk near the boundary. Its correction to raw loss for estimate y outside the ball is (|y|−R)(|y|+R−2 s·y/|y|) by direct expansion, and zero inside. This needs joint radial and directional tails. A covariance matrix alone is insufficient: at zero target compare a symmetric ±R scalar with a variable zero with probability 3/4 and symmetric ±2R otherwise. Both have variance R² but projected second moments R² and R²/4. This counterexample concerns moment sufficiency, not realizability by the specific receiver.
