# A scale-free bound under score domination and its obstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [regular limit](ESCAPE.md), [filter](FILTER.md). Reopen 1864-5 and 6 with actual classifiers. Distinguish the regular limit of an approaching sequence from estimates on a single high-loss model.

## ME1864G · PROVED · State-sensitive estimate
Keep the ultralimit of A. Write w=W/(7/2), a state on bounded sequences. Its restriction to the regular algebra need not be invariant. In contrast H=ν on that algebra is an invariant state. For R=S_r and x=m_t(R) as in D define

    B(x) = max{ w(x*x), w(xx*) }^(1/2).

Then for 0<t≤1 and r>0,

    1+(21/2)D(r) B(x) ≥ (12/7)[1−(7/2)(D(r)+D(t)+r/t)].

Indeed the two replacement errors before coefficients are bounded by (7/2)D(r) times the corresponding weighted norm by Schwarz on the positive summands 9Y and 5SYS, first on each summand then on their sum. The rest of E is unchanged. Moreover H(x*x),H(xx*)≤4, since in the invariant GNS space xΩ and x*Ω are the multipliers m_t(λ) and m_t(−λ) on RΩ, respectively, and both scalar responses have modulus at most two. This argument uses no operator norm estimate for the unshifted filter.

Suppose w≤Kν for K≥1 on the regular algebra. It suffices to impose the comparison just on those two positive squares for all r,t. Then B(x)≤2√K and

    liminf_{r↓0} D(r) ≥ 1/(100√K).

Otherwise take widths tending to zero with D below this threshold and choose two of them with r/t≤1/100. The left side is at most 1.21, whereas the right side is at least (12/7)(1−3.5·0.03)>1.21. In particular if the component states obey w_n≤Kν_n uniformly, the same floor holds for liminf at small r of limsup_n d_n(r), using any free ultrafilter. No common anchor or operator dimension enters. More generally, for any η≤1/100 with D(r),D(t)≤η and r/t≤1/100, the necessary weighted cost is

    B(x) ≥ 1/(20η).

Indeed the right side of the first inequality is at least (12/7)·0.895, exceeding 1+21/40. Thus low displacements at separated scales force a large ratio on a specific positive test: either w is positive where ν vanishes or one square has w/ν at least 1/(1600η²).

## ME1864H · PROVED · The norm obstruction survives actual classification
Any finite matrix symmetry S with both signs and any faithful common modular dynamics can occur at the fixed budgets, with the allocation equality Y₁=Y₂ of [1863](../phase-1863-modular-defect/DEFECT.md) and with a freely chosen faithful classifier state w commuting with S. Take Y=w/4 in density notation and

    ω_j=(3I±S)Y(3I±S),   A_j=√ω_j.

Their difference is 12SY, so the positive support yields exactly S without ties. The total mass is 5, with correct mass 4 and incorrect mass 1, and W=14Y. Choose any positive definite P implementing the desired modular group and set both bottom densities before normalization to qI with q=Σ Tr(Pω_j). Then Σ Tr(P A_j A_j*)/q=1 as required. Normalize all blocks by the same total trace. Use score upper blocks A_j times the inverse square root of the corresponding normalized bottom density and the symmetrized velocities as in [1860](../phase-1860-tilted-columns/TILT.md). This supplies a faithful differentiable model and realizes the prescribed data exactly.

In particular use the doubled symmetry and modular dynamics in F with a unit vector v in its first corner (the constant Fourier vector). Let p be the projection on span{v,Sv}. It commutes with S. Choose w=p/(2 Tr p)+I/(2 Tr I), which dominates vv*/4. Hence the norm B_n(m_t(S)) is at least half the modulus of the expectation on v. By F this grows at least logarithmically in N for t=N⁻². The same applies to the actual test m_t(S_r) by taking r=t and using F with effective width 2t and c=12/(7 exp(2)). The allocation contact, budgets, faithful state and optimal classifier alone cannot bound this weighted cost. This family has scalar bottom weights and therefore C≤9/4 by BF1859C. It cannot by itself refute regular-limit domination at the endpoint.

## ME1864I · PROVED · A moving-scale obstruction at arbitrarily high loss
Conditionally on existence of any approaching sequence, one can construct another with weighted costs unbounded at prescribed increasing rates along shrinking widths. Take the direct sum of the nth original star and a block H with visible weights 1−ε_n and ε_n tending to 1 and 0 respectively, both positive. More precisely the second block is the construction in ME1864H. The state and velocities carry the same flag probabilities. Classifier support projections, modular actions and filters split by central blocks. The score states and both budgets add with the flag weights, as does the optimal loss by reading the flag and using conditional records. Thus the budgets remain exact, and the loss still tends to 12/5 since the losses are bounded.

The mixed weighted norm dominates √ε_n times the corresponding second-block norm. Choose N_n increasing sufficiently fast in H to exceed any prescribed finite target at t_n=r_n=N_n⁻². The construction also works at r_n=t_n/100 by using effective width 1.01t_n. Yet for any fixed positive widths the added contribution to each weighted square tends to zero by D, as does its contribution to displacement squared by contraction. Thus a uniform-in-model filter bound at moving scales would be false if an approaching sequence exists. This does not refute the fixed-width ultralimit hypothesis of G. It shows why controlling that order of limits is necessary.

## Next test · OPEN
Decide whether exact regular-limit constraints force bounded comparison on the two filtered squares, or whether an intrinsic counterexample persists after all vanishing-weight flags disappear. The conditional floor is not a uniform positive constant over arbitrary families.
