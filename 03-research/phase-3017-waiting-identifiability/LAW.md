# What survives forgetting the slot labels?

## Record check
[Design](DESIGN.md), [screen](bibliography/), [3016](../phase-3016-symmetric-wrappers/LAW.md), [3014](../phase-3014-exchange-fold/LAW.md), [3010](../phase-3010-distributed-reference/LAW.md). Reopen 3016-7 using explicit arrival order. The identifiability and risk contracts differ.

## WI3017A · CONDITIONAL · Timing
Condition on flags, with M surviving probes. Ranks 1 and 2 start immediately. Rank i waits 5h max(i−2,0) before its wrapper. Add deterministic occupation phases β_i with |β_i|≤5ε max(i−2,0), where ε bounds integrated absolute idle angular frequency per h for a bounded rate ε/h. Allow dependence on survivor rank and flags, independent of signal, graph and private signs. Waiting rotations commute past earlier operations and diagonal noise since their bits have not yet been addressed. Equivalently apply them to the input after erasure. Keep all 3016 active and diffusive assumptions for the risk calculation. For the identifiability test take the noiseless submodel and record the final grid estimate, flags and optionally success, without the failure location. Use a uniform grid answer on failure.

## WI3017B · PROVED · Label loss
Write α_i=δ+β_i for the phase seen by each survivor. For every erased string the conditional input has nonnegative weight amplitudes c_j before phase encoding (allow unnormalized vectors). The accepted register amplitude at j is

    c_j × average_{|S|=j} exp(i sum_{i in S} α_i).

Indeed the bra mapping weight j to accepted path j is the normalized symmetric bra: it has norm at most one and unit overlap on the normalized Dicke vector by the ideal recursion. Other weights cannot contribute by charge conservation. Thus the entire compressed law, including success probability, is invariant under arbitrary permutations of α. This conclusion also holds after summing erased strings.

In contrast, at the input the labeled single-slot coherence is a positive constant times exp(iα_i) up to choice of matrix entry. The constant is positive since adjacent weight amplitudes in the 3010 five-percent design are strictly positive (the tridiagonal edges are positive from the no-loss event, and a zero minimizing nonnegative component forces both neighbors zero by the eigenvector equation). Tracing other slots retains sums of positive products. Hence a labeled anchor identifies δ modulo 2π at the level of exact probabilities, by measuring both transverse quadratures on repeated preparations. No free such measurements enter the budget.

## WI3017C · NO-GO · Two anchors do not suffice
For M≥4 and 0<γ≤min(5ε,π/2), take δ=0 with α=(0,0,γ,γ,0,…,0), or δ=γ with α=(γ,γ,0,0,0,…,0). Both obey A. They coincide as multisets, so B yields identical compressed data. Any unit estimate has worst expected squared chord error at least 2−2 cos(γ/2) by averaging these two hypotheses and maximizing the real projection onto their mean. With random flags and flag-dependent nuisance choices multiply this bound by Pr(M≥4), choosing zero drift for smaller M. This is a reference-only lower bound. It does not cover time-resolved failure logs, or assert exact equality for nonzero diffusion.

More generally if q slots are anchored and every other slot allows ±γ, disjoint sets of q occurrences allow this permutation construction whenever 2q≤M. If 2q>M, two different anchor values cannot both have multiplicity q in one multiset. This blocks that construction alone.

## WI3017D · PROVED · Centered drift penalty
For M≥2 write μ=mean β and x_i=β_i−μ. First remove μ. For adjacent j,j+1 the Fourier first moment multiplier by B is E exp(iY) up to conjugation, Y the difference of centered sums on independent uniform subsets of sizes j,j+1. The failure answer contributes zero. E Y=0. For size k, inclusion probabilities k/M and k(k−1)/(M(M−1)) give variance k(M−k) sum x_i²/(M(M−1)). Hence

    |E exp(iY)−1| ≤ E Y²/2 ≤ M sum β_i²/(4(M−1)).

The first bound follows by integrating the exponential remainder twice. Adjacent coefficient products sum to at most one including erased-string weights. Disk risk therefore increases by at most M sum β_i²/(2(M−1)), even if this moment is complex, since both disk radii are at most one. No increase for M≤1.

## WI3017E · PROVED · Transfer through the driven circuit
The ideal centered comparison in D can use the same additive error charges as 3016. In 3014D each input weight now has phases on its strings. Its prefix subtotal probabilities before operations are unchanged. Along the ideal accepted prefix each past projection is contractive and preserves the subtotal including the incoming bit, so the squared norms in each subtotal are bounded above by the original hypergeometric masses. In the fourth-moment argument use subnormalized vectors directly, never divide by success. The triangle bound and rank-one expansion are unchanged for norms at most one. The common attenuation moves a complex moment by at most 499×5h D_c since its magnitude is at most one. The remaining trace-norm comparisons are input independent. Thus D adds to 3016E for the centered model.

To restore μ, absorb it into the effective reference angle δ+μ, leaving the graph unchanged. The previous comparison applies uniformly if the output angle is mathematically corrected by μ, since the harmonic relative to δ+μ is independent of that angle before the uniform trace-norm bounds. This is only a comparison estimator. The actual estimate omits that correction. Its disk displacement is at most |μ|. By the L² triangle inequality across all flags its root risk increases by at most max |μ|. No phase oracle or extra probes are used.

## WI3017F · NUMERICAL · Sufficient idle rate
At the 3016E parameters, including five percent independent loss, set ε=7×10⁻⁸ radians. The [replay](checks/control.py) bounds |μ| by 0.0000869757 and the centered risk increment by 4054799/1600000000000 over every survivor count. Starting at .001592939 the centered root risk is below .04. The [result](experiments/control.txt) is below .001602439 after restoring μ, against .001604. This post-design sufficient idle rate is much tighter than the active-bit allowance. The replay also checks the alias polynomials up to 14 survivors.

## WI3017G · OPEN · Readout
Determine whether continuing on the remaining probes after a located failure can separate the alias at the same budget. Characterize the full instrument rather than assuming that discarded labels are inaccessible.

### Post-design check on the location log
PROVED · The specific pair in C also matches the first failure location for the ideal stop-on-failure instrument. Indeed survival through t is the expectation of the symmetric projection on the first t bits by the same accepted-bra argument. For each initial weight, tracing the suffix gives a mixture over prefix weights, since distinct suffix weights are orthogonal. Cross terms between initial weights cannot contribute to the charge-preserving survival event. Conditional on prefix weight k the survival factor is the squared modulus of the prefix subset average in B. Through t=4 the two prefixes are related entrywise by α′=γ−α, so their averages are complex conjugates times exp(ikγ). For t≥4 the prefix multisets agree. Every survival probability thus agrees, and successive differences give the first failure probabilities. The joint successful output law already agrees by B. This resolves the location-only part of G. Continuing on unused probes or modifying the circuit remains OPEN.
