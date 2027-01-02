# A quantitative blind calibration bound
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BS2455](../phase-2455-blind-shift/LAW.md) for rates. Use [PS2454B](../phase-2454-product-shift/LAW.md) as the previous supplied-test guarantee.

## BR2456A · CONDITIONAL · Scope
Keep BS2455A, with PA2420A shell order, two-particle cap and fixed efficiency floor. Write T=NI and α=2s/(4s+3/2). We bound the additional weighted calibration loss R E(η̂−η)² by
    C min(1,(log⁴(2+T)/T)^α).
At zero take the cap. The procedure uses neither T nor its ingredients except N. Constants may depend on s and the efficiency floor. This is an upper guarantee.

## BR2456B · PROVED · First-orbital noise
At scale L≥1 choose uniformly among the L star edges and the full clique on modes 1 through m with m(m−1)/2 the least triangular number ≥L. On star edges put the partner first, and on clique edges put the larger index first. Denote average first occupancy by Q and mean joint occupation by P. Each orbital appears first at most m times and m≤4√L. The total occupation is at most two. Thus
    P≤Q≤4/√L,    P≥(R−L^(−2s))/(4L).
The second inequality uses the vacuum minor, at most 4L edges, and inclusion of the first 2L entries. In the two-route experiment of BS2455E, V≤2Q(a₀+a₁), since the first orbital must be occupied. Thus a product test attaining a constant fraction of I gives
    h²=(√y₁−√y₀)² ≥ c P² I/Q
by Y=ηP(a₁−a₀) and h²≥Y²/(2V). Use this only for P I>0.

## BR2456C · PROVED · Finite training cost
With n trials per training axis, the probability of missing a constant-factor test among BS2455B–D's six by seven choices is ≤C min(1,1/(nPI)). Indeed the fixed rays suffice unless the small eigenvalue λ≥c I has gap ≥1/2 and an eigenray yielding the large term. In that case distance ≤c'√λ for sufficiently small constant c' suffices by BS2455C. Each hit count falls below half its mean with probability O(1/(nP)) by variance. Otherwise the Pauli coordinates have conditional total squared error O(1/(nP)), and the projected eigenvector equation of BS2455D plus Markov bounds failure by O(1/(nPλ)). This argument charges empty groups and requires no postselection oracle.

## BR2456D · PROVED · Blind selection
For k≥0 take L_k=2^k and n_k=floor(N/(400(k+1)²)). Include scales with L_k≤N and n_k≥1. Each uses three training groups and 84 fresh evaluation groups (two routes per test), each of size n_k. Since the inverse square sum is ≤2 these use less than half the budget. The remaining trials serve passive reconstruction. If no scales fit use a fixed estimate.

Set w_k=√N/(k+1)². Select the largest w_k times the empirical absolute root difference ĥ among all tests. Estimate η by the clipped ratio of empirical Z and Y differences, arbitrary in range at zero denominator. Let B be the maximum over all tests of w_k times the largest absolute error in the four square roots of y_t,z_t. Conditional on training, each root has mean squared error ≤1/n_k by dividing the squared frequency error by the true probability, with zero error at zero. Consequently E B²≤C Σ(k+1)^(−2)≤2C by summation, including the floor in n_k.

If a good test exists at scale k with true root gap h, the winning empirical weighted gap is ≥w_k h−2B. When B≤w_k h/8 it is ≥3w_k h/4. At the winning scale with weight w put e=B/w and let S be the sum of the two empirical y roots. Then S≥ĥ≥6e. Each empirical difference Y or Z differs from truth by at most C e S by factoring squares and using z_t≤y_t. The empirical denominator has magnitude S ĥ. Since Z=ηY, clipping gives error ≤C B/(w_k h). The same bound follows by bounded loss when B>w_k h/8. No independence of the winning index and score was assumed.

## BR2456E · PROVED · Uniform bound
At any included k with R≥2L_k^(−2s), combine C and D with B. The calibration loss is at most
    C R [1/(n_k P I) + Q/(w_k² P² I)]
    ≤ C (k+1)^4 L_k^(3/2)/(T R).
Here P≤Q and 1/n_k≤C/w_k². At smaller R use bounded loss. Thus for every included scale the same procedure costs at most
    C [L_k^(−2s)+(k+1)^4 L_k^(3/2+2s)/T].
For sufficiently large T choose in analysis the dyadic scale just below (T/log⁴(2+T))^(1/(4s+3/2)). It is included since T≤N and k=O(log T). This proves A with bounded T absorbed into constants. If T is supplied, spend a fixed fraction on a single scale of order T^(1/(4s+3/2)) with equal group sizes and unit selection weight. Then E B²=O(1/N) and the same argument gives O(T^(−α)) without knowing either ray.

## BR2456F · PROVED · Comparison
The PS2454B supplied-design calibration bound at j=I had exponent s/(1+2s), strictly smaller than α. Thus even the blind guarantee here is little-o of that earlier bound as T diverges. The improvement comes from B and is available to informed procedures too. It does not establish any penalty lower bound for adaptation. With passive signal recovery the total squared orbit risk is at most a constant times the capped sum of A's bound and
    N^(−s/(2s+1))+(Nb²)^(−2s/(6s+1))+1/(Mb²)+(Nb²)^(−4s/(8s+3))
by PS2454B. In particular at fixed positive I the calibration term is asymptotically smaller than the first term. Matching lower bounds in the weak regime remain open.

## BR2456G · NUMERICAL · Checks
[Exact checks](checks/control.py) test allocation, edge loads, selection inequalities and exponents. No empirical rate estimation.
