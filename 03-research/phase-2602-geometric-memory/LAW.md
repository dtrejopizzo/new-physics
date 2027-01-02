# How many rows buy a phase under geometric memory?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RM2601](../phase-2601-recurrence-memory/LAW.md), [HC2600](../phase-2600-hidden-coherence/LAW.md). Reopen 2601-3 for random dwell times. The scan below replaces planned validation by simultaneous concentration, avoiding assumptions about persistence into a validation period.

## GM2602A · CONDITIONAL · Experiment and target
Keep RM2601A. The initial column is uniform. Independently at every row boundary refresh with probability δ in [0,1], drawing a fresh uniform column, possibly the same one. This changes locations only. All latent phases are fresh as specified in RM2601A. Put v=W², X=Gv, ℓ=log(2L), τ=min(1,δ/v). For planning grant the scales v,δ and the fixed sea and visibility bounds. Let G* be the least row count with worst squared chord risk ≤1/16, averaging over the specified memory, target exp(iz). Each row costs 2L six-electron shots including standards. The result is

    log(2+G* v) = Θ(log(2+ℓ) + τ ℓ).

Constants depend only on the visibility cap and sea gap. Equivalently the theorem matches logarithms, not the exponent coefficient in a power of L. With near-zero refresh G*v is of order ℓ when δℓ/v is bounded. At sufficiently fast refresh δ≥C₀v it is of order L.

## GM2602B · PROVED · Revealing the refresh coins
Use the angle-independent simulator base at fixed d of RM2601B and write C≥1 for its overlap constant. Even if the refresh coins are revealed at the start, conditional on them the runs of lengths b have independent uniform columns. Therefore the conditional chi-square divergence is at most

    product_b [1+((1+Cv)^b−1)/L] − 1
    ≤ exp[(Cv/L) Σ_b b exp(Cvb)] − 1.

The product is also ≤1+((1+Cv)^G−1)/L before subtracting one, since combining two positive lengths increases the expression by the nonnegative cross term with coefficient 1/L−1/L². As in RM2601B this forces X≥cℓ for the target risk.

For a stronger bound take L large enough that h=floor(log L/(2Cv))≥log L/(4Cv). The chance of a run longer than h is at most (1+Gδ)exp(−δh) by counting the initial start and subsequent refreshes followed by h nonrefreshes. On the complementary event the conditional exponent is ≤CX/√L. Write y=τ log L. When δ≤v and X≤ε exp(y/(16C)), the bad probability is ≤(1+ε exp(y/(16C)))exp(−y/(4C)). For y above a fixed constant this is ≤1/8 for small ε, and the good exponent can be made ≤log(1+1/16). Thus total variation from base is ≤1/8+1/8=1/4 even with the coins. Opposite phases force risk ≥1/4. For δ>v the same argument uses a subdivision: generate independent mandatory refreshes at rate v, then independent extra refreshes of probability (δ−v)/(1−v) at remaining boundaries. Actual runs only subdivide mandatory runs. Use the bad-event estimate at rate v and the same conditional product bound. Here v<1 by the visibility cap. Bounded y or bounded L is covered by the first lower bound after decreasing constants. This proves the claimed logarithmic lower order.

For δ≥4Cv a sharper argument avoids the longest-run cutoff. At any row the run containing it has length dominated by 1+U+V with independent numbers of failures before success of parameter δ on the two sides. Hence E exp(Cv b)≤exp(Cv)[δ/(1−(1−δ)exp(Cv))]²≤8, using exp(Cv)≤1+2Cv. Summing over rows bounds the mean conditional exponent by 8CX/L. If X≤cL for sufficiently small c, Markov gives probability ≤1/8 of exceeding log(1+1/16), so the same testing bound applies. This fast regime need not exist for every fixed visibility.

## GM2602C · PROVED · A receiver without change-point information
Use the complex pair products of RM2601C, mean c² exp(iz) in the active column and zero elsewhere, second moment 16q², J²=(c²/q)² comparable to v. Here c denotes the score amplitude. Conditional on the whole path all products are independent. Summing every product has mean Gc² exp(iz) and variance ≤16GLq², giving risk ≤64L/(GJ²) by normalization. This suffices whenever τ exceeds a fixed small positive constant for the logarithmic claim and proves the fast upper bound.

For smaller δ/v take disjoint windows of b=ceil(Aℓ/v) rows. For each window and column average its products. The conditional mean is c² exp(iz) times its occupancy fraction. For an error tolerance ε₀=1/32, RM2601C's component moment bound with threshold ε₀c²/2 and exponential parameter ε₀c²/(64q²) gives complex error probability ≤4 exp(−b ε₀² J²/256) per average, also for nonidentical means. Choose A≥1 large enough that the exponent is at least 10ℓ. Take N=ceil(12 exp(2δb)) windows. Restrict δ/v≤1/[8(A+2)] so δ≤1/2 and 2δb≤ℓ/4. The independent no-refresh events within windows have probabilities ≥exp(−2δb). Thus the probability no window is constant is ≤exp(−12). By union bound the chance of any large error is ≤52 L exp(−9.75ℓ). For L=1 bypass the scan and use the known column directly. For L≥2 the sum of failure probabilities is below 1/1000.

Choose the largest empirical modulus and normalize it. On success its population modulus is at least (1−2ε₀)c² since one window is constant. Its chord error is ≤2ε₀/(1−2ε₀). Even charging four on failure gives risk below 1/16. Thus G*v≤C₁ℓ exp(C₂δℓ/v) in this regime. Together with the all-column bound and B this proves A. The estimator never infers a reset time or requires an origin label.

## GM2602D · NUMERICAL · Check
The [exact calculation](checks/control.py) compares the overlap moment from two independent Markov paths with the moment conditional on a shared refresh schedule. Revealing the coins changes the coupling of replicas and can strictly enlarge the bound.

## GM2602E · NO-GO · Mean dwell is not a hard cutoff
Fix admissible v and δ/v=1/√ℓ for growing L. Mean time between refreshes is √ℓ/v, negligible relative to ℓ/v, yet the scan reaches fixed accuracy with Gv≤C₁ℓ exp(C₂√ℓ)=o(L), since log ℓ and √ℓ are o(log L). The independent-column linear cost does not follow merely from a short mean run compared to localization time. Conversely B excludes any fixed polynomial in ℓ for Gv in this example.

## GM2602F · NUMERICAL · Replay
[Receipt](experiments/control.txt) checks small rational cases only. Sharp intermediate powers, unknown refresh law, physical implementation and priority remain open.
