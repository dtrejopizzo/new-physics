# CLOSED · A two-orbital separation and its charge-flag obstruction
## Record check
[Screen](bibliography/). DERIVED. Reopen 1551-3 with explicit record restrictions. The balanced redesign, midpoint gain, prior width and comparison classes are post-design. Use the [1471 disk](../phase-1471-joint-disk/FINAL-MEMO.md), [1467 continuum ports](../phase-1467-continuum-margin/FINAL-MEMO.md) and [1535 collection model](../phase-1535-private-audit/FINAL-MEMO.md). In each of N=100000 slots the source is the same mixed two-electron input without a preparation label. The four matched collected orbitals each have source and bath intensity coefficients 2/5 with residual vacuum. Use the private bath symmetrization of 1471 A and the same possible iid gauge-invariant baths. Hidden dynamics preserve the spectator and D charge, with the 1535 action condition ensuring average predictable slope G≥.98 on every history. This is a trusted cap, not inferred from the data. Identity is admissible. Private controls, twirls, no bypass and no setting leak are assumed. The observed parameter is the complex first harmonic z in the unit disk. Loss is squared Euclidean error.

## CB1552A · PROVED · A lower-cost design when a gain floor is trusted
Use the balanced first mixer and four equiprobable signed quadratures in the equator of [1537 A](../phase-1537-late-mixer/FINAL-MEMO.md), with no pilot. The second mixer needs only half-angle π/4 at a north-pole preset. It fits any 1551 scalar budget with m≥π/4 by scaling the waveform. These are fixed public and privately chosen passive settings followed by private F. On collected charge two use X=(−1)^{N_R}, otherwise X=0. Record U_i=X σ e_j/H with H=1/25, sign σ and chosen axis j. The conditional parity mean given j,σ is a common intercept plus 2H g_i σ z_j by [1524 D](../phase-1524-transfer-budget/FINAL-MEMO.md). Thus E_i U_i=g_i z and E_i |U_i|²≤C/H²=286, C=572/1250. The score uses all zeros. Let U be the average.

For a rigorous bound with predictable drift, write Z=U−Gz. Then E Z=0 and E|Z|²≤286/N by martingale orthogonality. With arbitrary memory G can correlate with Z, so the midpoint estimator alone cannot assume a vanishing cross term. Use the following two guarantees:

* For a deterministic G (including stationary independent channels), project U/.99 onto the disk. The risk is ≤(286/N+.01²)/.99².
* For arbitrary predictable G in [.98,1], project U/.99 and use the bound (√(286/N)+.01)²/.99² by the triangle inequality in RMS.

Neither estimator needs the actual gain. All trials are counted. The cap cannot be dropped. At larger N this fixed midpoint need not be consistent.

## CB1552B · PROVED · Oracle bound for any two collected orbitals
Take the identity hidden device and the isotropic bath of exactly three occupied incident orbitals, independent each shot. This allowed nuisance choice alone lower bounds worst risk. Grant the receiver this choice, arbitrary passive four-rail input rotations, any pair of collected orbitals in their span and arbitrary measurements of that two-mode restriction, with classical feedback across copies. No external charge record, no before-loss measurement and no additional signal-bearing modes. The bound also permits choosing the second orthogonal counted mode after the first count. Single-mode records are blind at this nuisance point since the one-body matrix is I/2 before and after collection. For such one-mode strategies the minimax disk risk is one by opposite endpoints and the zero estimator.

For a pair the collected one-body matrix is I/2 because (2/5)(1/2+3/4)=1/2. Its double-occupation probability is

    p=(2/5)² [d+1/2+3/4]=1/5+(4/25)d,

where d is the input probability of the corresponding normalized two-orbital determinant. Indeed the isotropic bath double occupation is 1/2, the two cross terms each give (1/2)(3/4), off-diagonal exchange terms vanish by bath isotropy, and vacuum terms vanish in normal order. The restricted density is diagonal with probabilities p,1/2−p,1/2−p,p in occupation order: charge coherence vanishes and the one-body off-diagonal is zero. Every POVM on that pair is therefore simulated by both counts. This also allows collective readout of predetermined pairs on independent copies by classical processing.

For determinant overlaps of moduli s,t with the two complementary input words, s+t≤1 by the principal angle argument of [1528 A](../phase-1528-disk-memory/FINAL-MEMO.md). The only changing density entry is z/4 and its conjugate, so |∇d|=st/2≤1/8. Also 0≤d≤1/2 by the disk eigenvalues. Hence 1/5≤p≤7/25 and |∇p|≤1/50. The Fisher trace of both counts is bounded by

    (1/50)² max_p [2/p+2/(1/2−p)] = 1/150.

The maximum is at 1/5 by convexity and endpoint comparison. For sequential counting the first count is fair and the two possible conditional Bernoulli laws have this same trace bound separately, even for different second modes. Conditional scores add by orthogonality across shots. This excludes adaptive switching between arbitrary fixed-pair POVMs across shots, but makes no claim about general adaptive quantum networks accessing more modes.

Take independent coordinate priors cos²(πt/(2d₀))/d₀ on [−d₀,d₀] with d₀=.7. The square lies in the disk. The joint prior Fisher trace is 2π²/d₀²<20/d₀². Integrating by parts against the full joint score gives expected inner product with estimation error two (zero prior boundary). Cauchy–Schwarz yields worst risk at least 4/(N/150+20/d₀²). This bound allows biased estimators and grants more orbital control than the protected implementation.

## CB1552C · PROVED · The matched flag eliminates the separation
Grant two counters in the plane R plus a bit saying whether total collected charge equals two. Then X is exactly that bit times the parity of those counters on every occupation string. This is an eventwise identity for every bath, hidden memory, setting and input. No assumption of independence between the bit and the counters is allowed or needed. With the same hardware one obtains the bit by coarse-graining the same four counts, with identical switching and shot costs. Equivalently on charge two the positive outcome is membership in the span of the two complementary same-plane words. Outside that plane the charge-two score is negative. An unflagged null outcome does not encode that distinction.

For the untouched disk the one-body difference is zero, the many-body coherence plane is span(A,B), and its one-orbital support uses all four rails. These lead to different benchmarks. If the comparison allows the same four rail counts or two plus the charge flag, the parity protocol itself belongs to that class. No strict advantage over every matched signal receiver follows. The unflagged pair is a genuinely restricted record even if all four physical ports exist.

## CB1552D · NUMERICAL · Finite comparison
[Arithmetic](experiments/local.txt) enumerates total charge-two probabilities as in 1470 and checks the rational bounds. For deterministic average gain the upper bound is 148/49005, below .00303. For the oracle pair the lower bound is 147/26000, above .00565. The lower-to-upper ratio exceeds 1.87. With arbitrary predictable drift the upper bound is below .00413, still strictly separated. These are inequalities for minimax risks of different readout classes. They are not empirical success probabilities.

## Decision
The useful resource here is the charge-conditioned correlation. Next determine whether access outside the actual signal support can give an advantage against the fully flagged receiver on the same hardware. Keep thermal, calibration, bandwidth and shot costs matched. No gate closes, and hardware and priority remain OPEN.
