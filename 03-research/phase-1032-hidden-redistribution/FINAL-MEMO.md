# CLOSED · Final spectral transfer can hide the work of redistribution

## Record check

[1031](../phase-1031-thermal-hole-budget/FINAL-MEMO.md) route 1031-2 reopens under a gross final-diagonal cap. Use [1030 PRC1](../phase-1030-passive-redistribution-cost/FINAL-MEMO.md) for transport and [1028 TSR2](../phase-1028-thermal-source-rotation/FINAL-MEMO.md) for the positive comparator. [Design](DESIGN.md), [search](bibliography/), [checks](checks/restore.py), [receipt](experiments/restore.txt). The kernel error estimate, density refinement and replenishment convention were added during analysis. Priority OPEN.

## HDR1 · PROVED · Compensating continuum rotations

Use THB1–3 at fixed k>0, q of order 1/L as prescribed there, and ideal transmission. Require the same q and the same cap G=∫|x| |Δ_final(x)| dx ≤ e on the incident occupation change from the thermal line. This implies the net cap. The positive optimum of PRC4 still applies: its attaining TSR2 packet has Δ=(2dV−d²v)|f|²≥0 on positive energies for small d and thus G=e.

Choose the fixed negative band A=[−2,−1], unit f=1_A, v=∫_A V and the small rotation p=q/v, d=1−√(1−p) from THB2. Its occupation increase on A has mass q. Partition A into N equal cells and likewise partition B=[e/(4q),e/(2q)] into N cells. Denote the two families of normalized indicators by f_j and b_j and their mean thermal vacancies by a_j and c_j. The gap c_j−a_j≥1/2−V(−1)>0 is uniform in N,e for fixed k. After exchange each f_j has vacancy a_j−h_j with

    h_j=(2d a_j−d²v)/N > 0,       sum h_j=q.

This follows by expanding the port vacancy in TSR2 and using ⟨f_j,f⟩=1/√N. The b_j modes remain uncorrelated with A. Now rotate each f_j with b_j at intensity t_j=h_j/(c_j−a_j+h_j), using the small rotation. Their final vacancies are exactly a_j and c_j−h_j. Cross-cell correlations do not enter those diagonal entries. The memory is unchanged. Sum t_j=O(q) and the second rotation differs from identity in operator norm by O(√(q/N)). These are finite-rank operations on the physical continuum for every e.

To control the actual frequency diagonal, first replace V by its cell averages on A and B, leaving all else unchanged. The memory vacancy remains q. In this auxiliary model the occupation change vanishes pointwise on A and is h_j divided by cell length on each B cell. Indeed the orthogonal cell complements stay unchanged and different cell modes have disjoint supports. Restore the true V. Its uniform deviation from the stepped multiplier is ≤C_k/N by the bounded thermal slope. For the combined unitary I+K the vacancy change density is ∫(V(y)−V(x))|K(x,y)|²dy including the memory atom, by PRC1. Thus the L¹ error is at most 2C_k ||K||²_HS/N. This squared norm is O(q) uniformly by triangle inequality, since a small two-plane rotation of intensity t has squared norm difference 4(1−√(1−t))≤4t. The frequency weight is bounded by two. Choose N large enough that the weighted error is ≤e/8, for example N of order q/e with a sufficiently large fixed prefactor. Then G≤5e/8 and net energy lies in [e/8,5e/8]. Charge is exactly q by the original rotation and finite-rank conservation. The two strategies face the same caps, not identical expenditures.

## HDR2 · PROVED · Information survives diagonal restoration

Apply the unknown phase to memory after the two stages. For fixed normalized smooth aperture g put h=Q* g. Before restoration the occupation cross column equals √p(Vf−dvf) up to phase. Restoration changes it in norm by O(q/√N) by HDR1. The port covariance converges in operator norm to the original thermal covariance by the O(√q) unitary perturbation. Thus the one-charge sector weight tends to ⟨h,Vh⟩>0, and balanced quadrature information satisfies

    J_g/(4q) → |⟨h,Vf⟩|² / (v ⟨h,Vh⟩).

This follows from 4 times squared coherence divided by sector weight. By THB1 density in L²((1+|x|)V dx) the right side can be made arbitrarily close to one by a fixed g for any chosen tolerance. Normalize after approximation since the ratio is homogeneous. Such a g has finite RMS cost, possibly very large. At any fixed D≥π even the first sine mode on the shifted interval gives strictly positive ratio: the centered cosine πt is positive inside and its Fourier integral against each x in A has positive real part since |xt|≤1. The memory variance bound of THB3 proves the supremum is asymptotic to 4q for unrestricted or diverging D by first fixing tolerance and then taking e small. For fixed D we claim order q only. This separates the positive optimum even at the same fixed RMS cap. With stable common offset, fresh inputs and balanced paid pilots the sharp ideal risk is again asymptotic to 1/(N_trials q) for diverging D and N_trials q, by the same product bound and two-stage estimator as THB3. Fixed g has nonzero limiting sector weight. The tolerance limit applies to the minimax upper bound after taking each fixed-g limit.

## HDR3 · CONDITIONAL · A common reset convention

For a specific comparison discard the count record's side information for purposes of memory reset. After each destructive use, fully equilibrate the reusable single mode at zero level relative to the chemical potential with a fresh grand-canonical reservoir at dimensionless thermal energy τ>0. At this level equilibration costs no level-driving work. It deliberately forfeits any useful correlations. Reset to occupied by raising the vacancy cost z from zero to Z isothermally, using a Hamiltonian z times the empty-state projector, then isolating and quenching back to zero. Assume reversible equilibration, unrestricted time and a particle supply at the reference chemical potential. Average work in the same energy units is

    ∫₀^Z dz/(1+exp(z/τ)) − Z/(1+exp(Z/τ)) → τ log 2.

The first term integrates the equilibrium empty probability times the level increment. The last removes the residual empty-state energy. The increasing integral tends to τ log 2 by direct integration. Purity is a limit, not a finite-gap guarantee. For any finite trial budget the input trace distance per use from perfect occupation is 1/(1+exp(Z/τ)), hence total record TV changes by at most the sum of these errors by telescoping and contraction. The ideal comparison takes Z to infinity first. This protocol prices average memory supply for all trials including pilots. It is not a minimum work assertion, nor does it restore the measured port. No assumption that pre-readout memory entropy equals post-readout entropy is needed.

At equal trial counts this common limiting reset charge leaves the separation intact but dominates the vanishing incident cap. Information per positive fixed reset expenditure tends to zero. A finite peak level, bath recovery, source drive and trial duration are not priced.

## HDR4 · NO-GO · What G omits

Let G_path sum the same weighted absolute occupation changes separately over the two stages. Stage one costs between q and 2q because its occupation increase is supported on A. By reverse triangle inequality stage two costs at least q−G. Thus G_path≥2q−G and G_path/G diverges. The final diagonal loses the history of work extracted and reinvested. Even the paid reset comparison is not an equal total device cost result. The construction also uses increasingly fine spectral addressing with no source duration cap. Next test a cost defined from absolute transport between initial and final energy labels, including all redistribution, and check whether it survives changes of decomposition.
