# CLOSED · The cost of imposing blind output ports

## Record check

[1011](../phase-1011-blind-family-ceiling/FINAL-MEMO.md) route 1011-2 reopens with unrestricted profiles and coherent output mixing. [1010](../phase-1010-blind-plane-separation/FINAL-MEMO.md) BPS1 gives the cell law and BPS3 a feasible informative pair. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/gap.py), [receipt](experiments/gap.txt). The interval and conservative gap were selected after deriving the sufficient condition. An attempted lower certificate of 10⁻¹² failed for the chosen estimates. The check uses 10⁻¹⁵. Independent review and priority remain open.

## CRG1 · PROVED · A shape-independent loss of local information

Keep the continuous one-electron family, stationary filled sea and aperture of BPS1. Both arms have identical known efficiency 0<η<1. Disclose all apparatus and background parameters. Allow any passive two-port capture (two orthonormal rows after vacuum completion), including coherent loading. A blind pair has constant individual count means on the family. Compare a receiver allowed the same captures followed by any lossless two-port unitary before counting. Equal loss commutes with this unitary, since rotating both vacuum loss inputs leaves their state unchanged. This prices the two arms and shots equally but grants a phase-stable output mixer. It is not a signal-plane restriction.

For any blind pair with detected double slope g≠0, a suitable output rotation gives strictly greater classical Fisher information at each known design point t satisfying

    |t| ≤ a < 1,    δ = 1 − [2η/(1+η) + aη/(2(1−η))]/(1−a) > 0.

The improvement is at least 4g²δ²/η². This is an existence result at each design point. The finite decision result below needs no knowledge of the true t.

Rephase the rows as in BPS1. Write the pre-loss one-body matrix as C(t)=B+S(t) with constant diagonal c₁,c₂ and off-diagonal z(t)=z₀−it d, where d=J/2 is real, b=Im z₀=Im B₁₂. Then g=2η²bd. Both C and I−C are positive. Write p(t) for the pre-loss double probability. By BPS1,

    p(t)=det C(t)−det S(t) ≤ c₁c₂−|z(t)|².

In the one-particle sector the unnormalized density matrix in the corresponding mode convention is R(t)=ηC(t)−η²p(t)I, because the double sector contributes η²p to each diagonal and nothing off diagonal. A transpose convention conjugates all matrices together. Its diagonal m_i(t) has derivative −g. Since p≤c_i, m_i≥η(1−η)c_i>0 for g≠0. The empty and double probabilities are unchanged by rotation.

Put D=R'(t) and H=diag(−g/m_i(t)). The old single-sector information is 2 Tr(DH)−Tr(RH²). For any Hermitian L, counting in its eigenbasis gives at least 2 Tr(DL)−Tr(RL²), by completing each scalar square for the probabilities in that basis. Take L=H+E with E off diagonal. The residual off diagonal is

    Z = D₁₂ − (H₁₁+H₂₂)R₁₂/2.

The gain lower bound is 4 Re(conj(E₁₂)Z)−Tr(R)|E₁₂|², attained as a quadratic maximum at E₁₂=2Z/Tr(R). Hence the available gain is at least 4|Z|²/Tr(R). Zero-probability cells at interior points have zero derivative by affinity and positivity and contribute zero.

## CRG2 · PROVED · Why the residual cannot vanish near the midpoint

Define x_i=c_i(1−η c_j) for j different from i. Positivity at zero gives c₁c₂≥b² and (1−c₁)(1−c₂)≥b². Thus x₁x₂≥b⁴ and m_i(0)≥η(x_i+η b²). Consequently

    η² b² Σ_i 1/m_i(0) ≤ 2η/(1+η).

An unsuccessful first bound used u_i=x_i/b². The product is at least one. Decrease one argument to make the product one, then (u₁+u₂+2η)/(1+η(u₁+u₂)+η²) increases with u₁+u₂ for η<1. This last observation requires care: its upper limit is 1/η, not 2/(1+η). The product estimate alone is insufficient. Use instead the stronger identity below.

Split x_i=ηc_i(1−c_j)+(1−η)c_i. Since c_i≥b², we have m_i(0)≥η b²(1+η v_i) with v_i=c_i(1−c_j)/b² and v₁v₂≥1. Now decrease to product one. The required sum is at most η(2+ηs)/(1+ηs+η²) with s=v₁+v₂≥2 after the decrease. This expression decreases in s and gives the asserted bound at two. The earlier unsplit route is retained to record the failed shortcut.

Also |b|≤√(B₁₁B₂₂) and |d|≤√(S₁₁S₂₂) by positivity at the two endpoints. Thus |bd|≤c₁c₂/4 and

    η² |bd| Σ_i 1/m_i(0) ≤ η/[2(1−η)]

by the elementary loss floor. Affinity and positivity imply m_i(t)≥(1−a)m_i(0). Taking just the imaginary part in Z, its leading term has magnitude η|d|, while the correction divided by that magnitude is bounded by η²|b|(|b|+a|d|)Σ_i 1/m_i(t) ≤ 1−δ. Therefore |Z|≥η|d|δ≥|g|δ/η since |b|≤1/2 by positivity of C and its complement. Use Tr(R)≤1 to conclude CRG1.

## CRG3 · PROVED · Strict finite minimax order without an oracle for the parameter

Set η=0.8 and a=1/32 so δ=5/279. Let the blind class include the BPS3 example and otherwise allow arbitrary blind captures, with classical adaptation on fresh copies. The larger class also permits output mixing. Let R_b and R_c denote minimax squared risks over [−a,a] for N≥1 finite trials, allowing randomized policies. Then

    R_c ≤ R_b − κ R_b² < R_b,    κ=88209/16777216000000000000.

The tiny certified coefficient establishes strictness only. It is independent of the aperture profiles and N.

First, uniformly in the design point, every blind action is improvable by at least κ in Fisher information, possibly by switching captures. Indeed the BPS3 example has absolute slope above g₀=0.0009. Its four derivatives have this common magnitude or larger, so by Cauchy–Schwarz its information exceeds F=16g₀². A blind action with |g|≤F(1−a²)/8 has information at most F/2 by BFC1. Use the example instead. Otherwise use CRG1. The minimum of F/2 and the CRG1 bound at this cutoff gives κ.

For any prior on the interval and any final history let t,V be the posterior mean and variance before the last shot. An affine cell law p_i(θ) gives posterior mean t+V p_i'/p_i(t) on observing i, by direct integration. Thus the reduction in expected squared loss from one observation is exactly V² times its Fisher information at t. Optimize the terminal decision by posterior mean. Replacing only the last action of a blind policy reduces expected Bayes loss by at least κ E[V²]. This does not program the unknown θ into the mixer. It uses the prior and observed history. For the blind Bayes infimum B, every policy's expected prefinal variance is at least B because the last observation may be ignored. Jensen therefore gives coherent Bayes infimum ≤B−κB² by applying the replacement to near-optimal blind policies.

For clarity the minimax exchange needs no compact pulse class. Clip outputs to the interval. For every policy the risk is continuous in θ, since a finite tree has affine transition probabilities, and all risks are uniformly equicontinuous: transcript variation is at most N|θ−θ'|/2 by the mixture representation, and loss is bounded and uniformly Lipschitz. On a finite parameter net take the closed convex hull of risk vectors. Separation from the open orthant strictly below the minimax level yields a nonnegative supporting normal, normalized to a prior, since the orthant extends to minus infinity in each coordinate. Thus minimax equals the supremal Bayes infimum on the net. Let the mesh tend to zero using equicontinuity. This proves the exchange for both classes. Since B≤R_b≤a² and x−κx² is increasing there, CRG3 follows. Finally R_b>0 because even revealing all N independent mixture labels leaves overlap at least (1−a)^N between endpoint laws, forcing squared risk at least a²(1−a)^N.

## OPEN · Scope

The proof works for arbitrary finite N, including 100000, on the stated local interval. It does not prove strict order on the entire signed interval, give a macroscopic gain, compare against all nonblind plane receivers, or charge the mixer and unknown phase calibration. The determinant inequality uses the independent single excitation and quasifree sea. Connected positive double excess can invalidate that step. Next determine how large such a cumulant must be to remove the remix gap and whether a physical background can supply it.
