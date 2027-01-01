# Positive frequencies and the cost of a finite aperture

## Record check
[2294 D–F](../phase-2294-delay-minimax/LAW.md) use exactly compact cells. Replace them at the source, retaining compact surrogates only in a statistical comparison. [Screen](bibliography/) is not a priority audit. The incident-state obstruction and choice of constants were developed during analysis.

## PA2295A · CONDITIONAL · Source and target
Use the trusted two-rail pair and adaptive two-path readout of 2294A. Measure time in aperture lengths. On each incident line allow only ω>0 with synthesis exp(iωt), choosing this Fourier sign as convention. The physical energy scale per dimensionless angular frequency is ℏ/T. Bound the expectation of ω₁²+ω₂² by B≥200, counting all carriers. Frequency multiplication has maximal square-integrability domain for the multiplier, and this expectation uses its quadratic form. Take independent erasure with survival η on each rail before the gate. Split each survivor by restriction to I=(0,1) and its complement, tracing the latter as a lost port. Record every trial. For orbital density ρ let Q restrict to I², p=Tr QρQ*≥1/2 and τ=QρQ*/p. N=nη² counts expected pairs before gating. No noise after gating, no Fermi background and no price yet for the switching edge. This is a positive-frequency pair model, not a material Hamiltonian.

## PA2295B · PROVED · Conditional target rate
Expected half trace norm minimax risk for τ is comparable with absolute constants to min(1,B^(3/5) N^(−1/5)), taking one as scale for N=0. For the upper bound the coincidence count is binomial with mean pN. Conditional on both transmissions the readout is exactly 2293A with input τ and no further loss. By Plancherel and restriction the mean squared gradient on the open square is at most B/p. No derivative of the zero extension is taken. Expand instead in products of normalized Neumann cosines numbered from zero. Even reflection and periodic Parseval give mean k²+l² ≤ B/(pπ²) (first for each pure component, then by summation). Shells indexed by i≤max(1,k,l)<2i retain the rank and sup bounds of 2294C and have mass ≤2B/i² including the constant shell. Its block proof applies verbatim with 2B and mean pN. Neither η nor p is required to select blocks given the observed count. This does not transfer the zero-extension timestamp estimate of 2294G.

## PA2295C · PROVED · Orthogonal positive packets
Choose a real smooth bump b supported inside (1,20) strictly positive on [3,16]. Set

    φ̂(ω)= b(ω) / sqrt(2π Σ_k b(ω+2πk)²)

in unitary Fourier convention. The denominator is periodic and bounded below since the positive interval exceeds one period. Periodizing the squared modulus gives 1/(2π), hence integrating its integer Fourier coefficients gives orthonormal integer translates of φ. Repeated integration by parts gives arbitrary polynomial decay.

Use A=(1/16,2/16), C=(6/16,7/16), s=64L for integer L. In each interval starting at a choose L packets √s φ(st−j) with j=sa+L+u, u=0,...,L−1. Centers stay at least L scaled units from either boundary. All translates together are orthonormal. In A² and C² form D=L² tensor products per group, understood as labels by center, without cutting. Their whole span costs at most 2(20s)² in squared frequency by support. The sum of absolute packet values at any point is ≤const √s per axis by summable translate decay, hence ≤const L per rectangle.

For comparison cut each one-dimensional group to its own interval. The synthesis operator changes in norm by O_M(L^−M) for every fixed M, by summing squared tail norms over L columns and choosing the decay order sufficiently high. Its Gram matrix differs from identity by the same order. Right multiply by its inverse square root for large L. Spectral calculus on [1/2,3/2] changes synthesis by the same order. The pointwise row one-norm grows by at most the original one-norm times √L times the inverse-square-root correction norm in addition to the original bound. Thus orthonormal compact surrogates preserve the order of the pointwise bound. Tensoring preserves arbitrary polynomial accuracy by telescoping.

## PA2295D · PROVED · Packing with a paid carrier
Use the 2294D sign packing in the positive packet basis with weight

    α=min(1/4, (B−100)/(2(20s)²)).

Replace its common ground by g⊗g where g(t)=√(a/π)/(a−i(t−1/2)), a=1/10. The exponential integral gives positive spectrum with density 2a exp(−2aω) on ω>0 and pair second moment 1/a²=100. The pair aperture probability p₀=(2 arctan(5)/π)² exceeds 3/4 since arctan(1/5)<1/5 and π>3. Thus p≥(1−α)p₀>1/2. The convex mixture satisfies the budget even without orthogonality to the common component.

In the surrogate experiment only the packet basis changes. Before the gate each density changes in half trace norm by O_M(α L^−M), by expanding the difference of the two isometric embeddings of the same trace-one block. Restriction followed by normalization costs at most a factor four by contraction, the trace difference bound and p≥1/2. Surrogate pair transmission is common since the block lies inside the aperture. Surrogate gated separation is at least α/512 by 2294D divided by transmission. Consequently true gated targets are separated by at least α/1024 for all sufficiently large L.

## PA2295E · PROVED · Adaptive transfer including rare survival
For a lower bound reveal the pre-gate erasure flags. On histories where fewer than two survive the input reduction is label independent because the cross block joins orthogonal packet families in each rail. In the comparison experiment retain the true law on these flags. Only when both survive substitute the surrogate. This defines a statistical experiment even though it need not arise from one common state. Its full transcript differs in total variation from the true one by at most C_M N α L^−M. Indeed condition on identical pasts, use trace contraction for any chosen measurement and sum the one-step discrepancies weighted by η² via telescoping. No lower bound on η is needed.

Against the zero-sign reference in this comparison, only both-surviving, both-transmitted outputs differ, since surrogate cross terms are supported wholly inside the gate. The density change is bounded by const α/√D using the two pointwise row sums of order L from C times the entry bound α/(16D√D), with at most four corners per output. A changed record requires an A point and a C point on each axis. The common amplitude has modulus bounded below by the product of the two reverse-triangle gaps divided by four, since inf_C |g| exceeds sup_A |g| (use the infimum for the open interval). Thus 2294E's squared-density argument bounds transcript divergence by const N α²/D.

Set L=ceil(K max(√B,(NB²)^(1/10))). As in 2294F, the divergence divided by log packing size is at most const NB²/L^10. Take K large to force decoding error at least one half in comparison. Since N≤L^10, choosing M=12 and increasing K makes total variation at most one quarter uniformly. Any true decoder therefore errs with probability at least one quarter under the uniform prior. Nearest-target decoding and D give risk at least α/8192, of the asserted order since B−100≥B/2. This proves B without requiring an exactly compact positive-frequency state.

## PA2295F · NO-GO · Incident target
For the whole incident state the minimax risk stays at least 1/8 at every finite n. Mix the same common pair with weight 3/4 and a translated copy with weight 1/4, translating both rails by R or 2R. The budget and transmission floor still hold. The two translated vectors have overlap tending to zero by L² approximation by compact functions. Hence incident half trace separation tends to 1/4 by the pure-state formula (diagonalize the two-dimensional difference). For either translation the probability that even one translated electron enters I tends to zero by the integrable tails. Replacing that component by empty records costs vanishing transcript variation for fixed n by the union bound, uniformly over policies. Integrating the triangle inequality over the common part of the two record laws gives the stated lower bound in the limit. This concerns uniform stability, not analytic uniqueness.

## PA2295G · NUMERICAL · Scope of controls
The [script](checks/control.py) checks finite integer center margins, weight accounting and elementary scale inequalities. It does not estimate the unspecified decay constants or certify a finite hardware budget.

## PA2295H · OPEN · Next
Can a calibrated filled background preserve the gated rate when actual observed coincidences contain sea electrons? The empty ancillary ports and clean pair identification here do not establish that conclusion.
