# CLOSED · Correlations touching the head

## Record check

[1110 CSP1110B](../phase-1110-correlated-side-ports/FINAL-MEMO.md) used a zero posterior on the head vacuum. Here that posterior need not vanish. We use a smaller sector and subtract its optimal reports individually. [Search](bibliography/) incomplete. [Checks](checks/) concern finite identities. This extends the dilute case of [1109](../phase-1109-false-tail-floor/FINAL-MEMO.md), not all of 1110.

## CHC1111A · PROVED · Assumptions

Use the K equalized collector of 1109 with no extra observations. The residual gauge-invariant quasifree covariance has total trace η=o(1). Allow any orthogonal split within the M selected first-rail modes and within the D register modes. One invariant residual cluster contains all three head modes, m=o(M) selected directions and d=o(D) register directions. It may have arbitrary internal correlations, including head-tail and head-register. The remaining tail and remaining register are two separately invariant blocks, arbitrary within each. The same basis changes on the corresponding signal and residual coordinates preserve the scalar collection amplitude. Diagonalize the two remaining blocks, called good below. There is no assumption comparing η to δ.

For optimal source coherence contrast as in 1109, Ω(δ) requires S=Ω(M) and R=Ω(log(1/δ)). The order M+log(1/δ) for fixed band is attained in this class by 1109E. This does not assume the direction of a tail in the cluster coincides with a Weyl index.

## CHC1111B · PROVED · Small rather than zero posterior

Let P select vacuum on the cluster, one good tail j and one good register b. Write P_jb for each individual output configuration. A symmetry check is needed before pinching these lines. In the dephased experiment the head and unselected sectors have uniform register, and the selected first rail after tracing unused rails has mean proportional to a scalar plus the range projection VV* on tail and register, which can break this symmetry. We therefore **remove the entire selected diagonal** in both payoff calculations before using this assertion. Its total mass is O(M/n)=O(δ²), so every bounded-report payoff changes by O(δ²) uniformly. Retain the signed head-tail perturbation separately as a linear functional, without asserting positivity of the truncated coherent model. For the remaining dephased functional separate good-mode phases and total cluster number are exact symmetries by number-preserving attenuation. The mean and signed moments are therefore diagonal on these lines with no connections to the complement.

Let w_jb be the remaining dephased mass on P_jb and x_jb its signed first-label vector divided by w_jb. For residual eigenvalue λ_j of the good tail put u_j=(1−p)λ_j. The unselected sector of mass at least 1/8 alone gives

    w_jb ≥ (1−η) p u_j/(8D).

Indeed take incoming register b, just residual j occupied, and capture both. The good tail port factor u_j is common to the head and unselected sectors, since both have empty good tail inputs. In the head sector the incoming register is a mixture of basis vectors inside or outside the cluster. Even a register electron inside the cluster can be missed. The good register output law depends on the input register index but is identical in the head and unselected sectors. For each such index the unselected cluster vacuum probability is at least (1−η)(1−p), since at most one register particle enters there. The signed head contribution to cluster vacuum is O(η) uniformly: replacing the residual cluster by vacuum costs at most a constant times η by the occupation mixture, and with vacuum residuals the no-capture probability is (1−p) to the power of the incoming cluster count, independent of rail. The head scores are traceless. Multiplying by the identical outside probabilities and summing the register mixture proves sup |x_jb|=O(η).

For any report POVM F the truncated dephased optimum exceeds its payoff by at least

    g = Σ_jb w_jb ∫ |x−x_jb|² ⟨jb|F(dx)|jb⟩.

Pinch these individual lines and set each report to its own conditional mean. This charges only deviations from the possibly biased posterior.

## CHC1111C · PROVED · Coherent term

For a first or squared report moment E with scalar integrand f, let Z be diagonal on P with entries f(x_jb), zero outside. POVM Cauchy–Schwarz gives

    ||P(E−Z)||_HS² ≤ C Dg/λ_min,

where λ_min is the least good tail occupation. Indeed apply the moment inequality to f minus the corresponding constant separately on each line and use the uniform Lipschitz bound on the cube. Also ||Z||=O(η).

As in 1109D the nonvacuum residuals cost O(tη) on the cross functional and loss of the register costs O(t/√M). On joint capture its blocks are proportional to V/D times bounded rail matrices. The normalized squared Hilbert–Schmidt mass of V outside the good tail times good register output is at most

    ||(I−P)V||_HS²/D ≤ m/M+d/D,

identifying the selected output with its two-electron sector. This follows from the partial traces in [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) and the union bound for commuting projections. Rank at most D converts the omitted part to trace norm at most √(m/M+d/D) after dividing by D. Pair the retained part with E−Z by Hilbert–Schmidt and Z by operator norm. Maximizing against −g proves an upper bound on optimal contrast of

    O(δ² + t(η + 1/√M + √(m/M+d/D)) + t²/λ_min).

Each good eigenmode still has band mass at least p, since its active overlap is √p. The interpolation floor of 1109B gives λ_min≥exp(−C max(1,R)). This implies the R bound. The S bound follows independently from [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md).

## Next decision · OPEN

A low-rank off-diagonal head block need not have a small invariant cluster. Test extensive mixing without this reducing subspace, or prove a quantitative stability criterion for approximate reduction. Arbitrary side observations with head correlations and non-dilute noise are also open.
