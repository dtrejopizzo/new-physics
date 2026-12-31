# What an energy-basis partition must lose
## Record check
[Protocol](DESIGN.md), [1965 C](../phase-1965-modular-inversion/LAW.md), [1966 A](../phase-1966-shannon-price/LAW.md), [1967](../phase-1967-thermal-coding/LAW.md), [coverage](bibliography/). Throughout fix 0<p=(1−b)/2<1/2 and λ=uc>0 with 2√R λ≤1/6 as in 1967. Information loss is in nats, source exponents use base two. Comparisons are to the full accessible oracle at that p.

## CC1968A · PROVED · Uniform single-flip matrix elements
Write T for either optimal posterior and w_j=2^(−j). On any energy prefix of length N≥j take strings x,y differing exactly at j. Let E_N average the tail in the product state, keeping the prefix. For x_j=0,y_j=1 and the corresponding Pauli P we have

    |E_N(T)_xy − λ w_j P_{01}| ≤ γ λ w_j,

with the adjoint for the reverse orientation. This estimate is for a tail-state slice because the unsliced operator entry can itself carry nonzero modular grade. In 1965C the paired series U+G has only words of grade 1 modulo 4 and its adjoint only grade −1 modulo 4. The map E_N intertwines simultaneous diagonal spin rotations. The sliced matrix entry of a grade g word is zero unless g=1 for this orientation, by testing all rotation angles. Deleting site j from U leaves a series with zero entry. The paired nonlinear difference has norm at most γλ w_j by 1965C, and slicing is contractive. Taking the real or imaginary component with the conventions T_X=T_pair+T_pair* and T_Y=(T_pair−T_pair*)/i proves the sliced estimate. In ordinary operator norm deleting site j changes T by at most 2(1+γ)λw_j < 4λw_j.

For z in [32,33] put R_T=(zI±T)⁻¹. The sliced flip entry has absolute value at least λw_j/(10 z²). In the norm-convergent inverse series the linear term contributes at least (1−γ)λw_j/z². For higher powers subtract the series with j deleted, whose flip entry vanishes. Both targets have norm ≤1/5. Telescoping shows that the total higher error in units λw_j/z² is at most

    4 Σ_{k≥2} k (1/(5z))^(k−1) ≤ 4((1−1/160)^(−2)−1) < 1−γ−1/10.

## CC1968B · PROVED · Missing-edge price
Consider any effective input POVM whose effects are block diagonal across specified cells of the first N energy strings (arbitrary tail operators within a cell). Let A be its posterior first moment. For either question A has norm at most 1/5 and its resolvent preserves the blocks. The actual information is at most the log reward of A by 1964A. Apply 1966A to A with identity storage. The integrand is

    (R_A−R_T) R_A^(-1) (R_A−R_T),

by the resolvent identity, with R_A=(zI±A)⁻¹ and z=1+t. On [32,33] this dominates the square of the difference. Both sign states dominate (4/5)s. By Schwarz for E_N and the diagonal baseline on the prefix, each question's regret therefore satisfies

    g ≥ C λ² Σ_{j=1}^N 4^(−j) Pr_p(cell(X) ≠ cell(X flipped at j)),
    C=(4/5)/(100·33^4).

Indeed the trace of the sliced square against the prefix baseline is bounded below by the sum over input columns of their squared sliced missing entries times the column probabilities. Distinct j in a column give distinct rows. A cell restriction imposed by the encoder persists under arbitrary later measurements. This argument also applies to a subset of deleted edges if additional entries are lost.

## CC1968C · PROVED · Exact optimized cutoff exponent
Define Δ_cut(d) by minimizing the average loss over the 1967 codes: retain all strings of an n-site prefix of weight at most l, erase the rest into one flag and discard the tail. Allow 0≤l≤n, arbitrary downstream readout and dimension 1+Σ_{i≤l} binom(n,i)≤d. A redundant flag does not affect the rate. Write h(q)=h₂(q), K(q)=D₂(Bern(q)||Bern(p)) where D₂ here denotes ordinary relative entropy in bits.

Each code obeys the lower bound

    g ≥ Cλ² max{4^(−n−1), Pr_p(Bin(n−1,p)≥l)/4}.

For the first term all edges at n+1 are absent. For the second use j=1: if the remaining n−1 bits contain at least l excitations, either the edge crosses the boundary or both endpoints are erased. Erased strings can be treated as separate singleton cells since their coherence is lost. The case n=0 simply uses the first term.

Consequently the following limit exists:

    lim_{d→∞} −log₂ Δ_cut(d)/log₂ d
      = max{2, sup_{p<q<1/2} min(2,K(q))/h(q)}.

Achievability uses 1967C and literal prefixes. For the converse take any sequence tending to zero loss and pass to a subsequence with l/n→q. The tail-bit bound forces n→∞. For q<p the erasure probability tends to one by the weak law, impossible. For q≥1/2 the dimension has log at least n(1−o(1)) from the binomial coefficient at min(l,floor(n/2)), so the first bound suffices. For p≤q<1/2 the rank has log at least n(h(q)−o(1)). The single weight l in n−1 trials gives probability at least 2^(−n(K(q)+o(1))). Both estimates follow from binom(N,k)≥2^(N h(k/N))/(N+1), since k is a mode under parameter k/N. Thus the upper exponent holds along every such subsequence, including q=p. Near-infima within factor two suffice.

On (p,1/2), K/h increases strictly. Indeed K+h=A+Bq with B=log₂((1−p)/p)>0, A=−log₂(1−p), and the numerator B h−(A+Bq)h' of its ratio derivative is zero at p with positive derivative −(A+Bq)h''. Meanwhile 2/h decreases. Hence the optimum exponent is exactly two if p(1−p)≥1/64. Otherwise it is 2/h(q*) at the unique q* in (p,1/2) satisfying K(q*)=2. This is an exponent transition for this coding family only. At equality the rate statement does not exclude logarithmic factors.

## CC1968D · PROVED · Converse for more general energy partitions
Allow any finite prefix length, partition its strings into cells of at most d strings, measure the cell label and retain coherence within it, with arbitrary further processing. Write Δ_part(d) for the infimal deficit. For every p≤q≤1/2,

    limsup_{d→∞} −log₂ Δ_part(d)/log₂ d ≤ (2+K(q))/h(q).

Fix ε>0 and take N=ceil((1+ε)log₂ d/h(q)). If the coded prefix is shorter, extend its cells by specifying all missing bits separately. If longer, fix its suffix beyond N temporarily and restrict the partition to the first N bits. In either case cell cardinalities are at most d. In the longer case apply B on the full coded prefix, keeping only the first N edge terms and averaging the suffix under its original law.

Under independent Bernoulli(q) bits on these N sites and any such fixed partition with label L, H(L)≥Nh(q)−log₂ d. Also H(L)≤Σ_j H(L|X_except_j) by the chain rule for independent inputs: expand I(L;X) and add the remaining independent bits to each conditioning set. Each term equals h(q) times the probability of a cut j-edge. Thus the mean fraction of cut neighbors is bounded below by ε/(1+ε). With q-probability tending to one the likelihood ratio of q to p on the prefix is at most 2^(N(K(q)+ε)), by the law of large numbers. Since the fraction is bounded by one, its p-expectation is at least 2^(−N(K(q)+ε)) times ε/(2(1+ε)) for all sufficiently large N, uniformly in the suffix and partition. Use B with 4^(−j)≥4^(−N), then let ε decrease to zero.

For p=1/4096 take q=1/4. Using h>4/5 and −log₂(1−p)<1/100 gives (2+K)/h<5.27, compared to the unrestricted upper bound on the loss exponent of 13 from 1966. The latter remains the applicable converse for unrestricted memory. Coherent encoders need not delete any particular energy edge, so B cannot be applied without the partition hypothesis.

## CC1968E · NUMERICAL · Controls
[Checks](checks/control.py) test the series margin, threshold examples and an exact polynomial equivalent of the tilted entropy bound for small cubes. The exponent theorem is analytic.
