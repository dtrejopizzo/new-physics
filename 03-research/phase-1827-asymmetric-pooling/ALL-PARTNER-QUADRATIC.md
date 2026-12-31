# Receiver dependence and a ceiling for both network families

## Record check
[Design](DESIGN.md), [screen](bibliography/), [FG](CHARGE-GAP.md), [EV](DIRECTIONAL.md), [DT](FREE-FLAGS.md), [DN](SPECTRAL-LIFTS.md), [AB](TRACE-REPAIR.md). Reopen DN by keeping every available count and optimizing the statistic before spectral measurement. The Fourier support was chosen after examining difference multiplicities. Priority OPEN. These results separate questions about a readout from the phase's rank-constrained pooling question.

## AP1827FH · PROVED · Finite-radius stress test
For the ET arms with adjacent flags the optimal pointwise EV weighted trace U_ET at β=.28 obeys, throughout 0<r≤1/2,

    .228 < (U_ET(r)−I)/r² − .28 I < .305.

At r=1/2 the lower bound improves to .301. Thus this feasible family cannot refute FG's proposed .6 upper bound. It does rule out extending the .237 near-center coefficient unchanged to that radius, even as an upper bound for the full receiver. The extension of .6 to all mixed planes remains OPEN.

Use EV and EW, with x=r² and u=c+Lx. Subtract the center value i=2s/c in each flag class before dividing by x. The common term is 4L²[1/(t−Lx)+1/(z−Lx)]. The two exclusive terms after subtraction and division have numerators

    8uL²−6Ls−i[L(c+u)−s],
    8L²+2sβ(2+βx)−iL,

over u²−sx and u respectively. These are identities by multiplication, valid continuously at zero. Maximize per class, subtract βi and average. The [replay](checks/half_probe.py) repeats ET with its error pads and covers 256 closed cells in x. [Output](experiments/half_probe.txt). This uses a pointwise choice of phase, not a protocol that knows an unknown signal.

## AP1827FI · PROVED · An exact rank law for conditional quadratic readout

### Experiment and objective
Take the same disk origin and transmission .8 as DO, 16 active inputs and four discarded copies. Read every h flag. On the remaining 24 retained partner modes allow a flag-dependent passive unitary and all occupation counts. For one fixed unit parameter direction optimize the squared derivative of the statistic mean divided by its center variance over statistics linear in these counts with arbitrary flag-dependent real weights and offsets. This is the information of the best linear estimating function conditional on the flags. Nonlinear functions of the counts might carry more. Directional settings may differ, so the two directional optima are not asserted simultaneously.

Write K for the retained partner projection and assume its local blocks are diag(5/8,7/8). For family-preserving K=V⊕G the exact optimum is

    I_quad = (8/9) Tr f(H),    H_ij=V_ij conjugate(G_ij),
    f(s)=s/(1+2s/3).

Among all such projections, arbitrary complex entries allowed, the maximum is **188/33**. Equality holds precisely when the twelve nonzero eigenvalues of H−I/2 are all 1/16. A Fourier design attaining it omits frequencies 0,2,4,7,9,11 on v and 0,1 on g. This equality condition includes the rank requirement.

### Derivation
Use the center partner state conditional on the flags from [BZ](PARTNER-ODDS.md). Each site independently has probabilities 1/5,2/5,2/5 for vacuum and the two singles. In the chosen direction the density derivative on singles is p λ_i times a phased swap, with independent centered λ_i of variance 2/3, p=.4. Let D take a Hermitian matrix B=KBK to its local blocks. Its adjoint compresses the direct sum by K. Use the real Hilbert–Schmidt inner product. Every allowed statistic up to an offset is the number-conserving quadratic observable with matrix B by spectral diagonalization. Subtract p Tr B conditional on the flags. Any residual flag-only offset adds no derivative and cannot improve the variance.

For J acting blockwise by J(X)=X−Tr(X)I, the exact conditional variance operator is

    Vop = pq I + p² D* J D,    q=1−p.

Indeed the same-site variance is p Tr(B_ii²)−p²(Tr B_ii)² by the single sector. Each ordered off-site transfer contributes pq times its squared matrix norm by independence and the canonical anticommutator. Only reverse transfers contract, since every site conserves number. Adding gives the displayed expression. J has eigenvalues ±1, D is contractive and pq>p², so inversion is regular. The derivative functional is represented by p D*L where L is the local list of λ_i times the swap. Cauchy in the direct sum over flag words gives the optimum p² E⟨L,D Vop⁻¹ D*L⟩, attained by conditional matrices Vop⁻¹ D*L up to a common scalar. No flags or outcomes are discarded.

On local off-diagonal Hermitian blocks, identified by their upper entries, DD* acts by H and J is identity. Consequently Vop D*=pq D*(I+2H/3) there. Insert the inverse, use the factor two in the real block trace and average the independent weights to obtain the formula. The same proof applies whenever the off-diagonal block space is invariant with this complex-linear action.

### Rank, attainment and ranking reversal
Put P=I−V and Q=I−G. Then H=I/2+P∘conjugate(Q) by the fixed diagonals, where ∘ denotes entrywise multiplication. The remainder is the Gram matrix of tensor products of projected site vectors. It has rank at most 6·2 and trace 16·(3/8)(1/8)=3/4. Pad its nonnegative spectrum to twelve terms with zeros, leaving four further zeros fixed. Strict concavity of f gives the maximum and equality condition above. For Fourier projections the tensor products split by frequency difference, giving eigenvalues of H equal to retained difference multiplicities divided by 16. The proposed omitted v set has no cyclic neighbors, so the twelve omitted differences are distinct.

For shifted B, use the two-site sums missed in DN. Diagonal site blocks are as above. Within each pair the off-site block is diag(−3/8,−1/8). Across pairs each nonzero block has just one entry since the eight-pair shift has no two-cycle. Such a block transports no local off-diagonal matrix under X ↦ K_ij X K_ij*. Thus DD* preserves the same local space, with eight two-by-two blocks of diagonal 35/64 and off-diagonal 3/64.

| Network | Eigenvalues of 16H with multiplicity | I_quad |
|---|---|---|
| Original Fourier | 8 × 9, 9 × 2, 10 × 5 | 3191/561 |
| Shifted pairs | 8 × 8, 9.5 × 8 | 1144/201 |
| Optimal Fourier example | 8 × 4, 9 × 12 | 188/33 |

The [exact enumeration](checks/all_partner_quadratic.py) verifies the values and 64 maximizers among 3136 parity-balanced Fourier sets with g fixed. [Output](experiments/all_partner_quadratic.txt). DT puts shifted B strictly ahead of every such Fourier design for two flags and one partner count, also after ED's common rescaling. The design ordering reverses for the specified all-count linear statistic. Both networks use the same resources within each comparison. This does not order their unrestricted Fisher information.

### Phase closure audit
Both DN constructions already miss one balanced local orbital per active site. Even granting full collective decoding, AB with partner eigenvalues 3/8 and 1/8, no missed flag, and zero diagonal swap component gives saving at least t/B per active site in units g. Here t=1/2, m=5/16, z=1/8 and B=1.3−.3m−z/2=183/160. Therefore

    J ≤ (16/20)(4/15)/(.8²) · (2−t/B) = 286/549 = 5/9−19/549.

This holds for arbitrary partner routing with those local blocks. It does not use the conditional quadratic restriction. Improving a risk comparison within this class cannot witness a strict pooling premium. The relevant next test for the phase is a full-site component without an exactly missed local orbital, subject to [CE](HYBRID-SITES.md) and [DF](INCIDENCE.md). The finite mixed-plane comparison remains a separate open benchmark for calibration.
