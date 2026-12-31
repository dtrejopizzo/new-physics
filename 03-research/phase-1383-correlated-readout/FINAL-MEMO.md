# CLOSED · Correlated linear readout
## Record check
[Coverage](bibliography/). DERIVED, priority OPEN. Reopen PC1382C with actual second moments.

## CR1383A · PROVED · Exact linear deficit
Use [UC1381](../phase-1381-unwarned-checkpoints/FINAL-MEMO.md) at perfect capture. Each arrival has density (I+xX+zZ)/2 near zero. Stop at the first independent destructive cut with gap probability 1/n or planned end n. Allow any finite deterministic sequence of unit-variance Gaussian Lüders readings of real weighted sums of arrived spins, one axis X or Z per reading. Weights can vary by site and time. Only classical readings survive. Given stop t, maximize twice the directional derivative of a linear report minus its null variance, separately per axis. Subtract this maximum from t. This measures squared score projection loss relative to input, bounding the full Fisher loss from above.

For X, the following auxiliary linear process reproduces all needed moments. Start independent unit variance site variables with means x. At X reading j report their dot product with weights a_j plus fresh independent unit noise. At Z reading j update each variable by multiplication by h_ji=exp(−a_ji²/2) plus independent centered noise of variance 1−h_ji². Interchange axes for Z. The two record blocks are uncorrelated at zero with zero cross derivatives.

Indeed for observable H the Kraus density amplitude is (2π)^(−1/4) exp(−(y−H)²/4). The null is invariant on averaging. Integrating the first moment against the null inserts H times the normalized identity, and the second gives normalized trace of H² plus one. Between two insertions averaging multiplies matrix elements in the H basis by exp(−(λ−μ)²/8) by completing the square. A transverse single-site Pauli flips that site, hence gets precisely h, while longitudinal insertions persist. Trace orthogonality yields the asserted pair moments and tangent responses. This does not reproduce higher moments.

For any decoder d on X readings, propagate coefficients c backwards from zero at stop. Add d_j a_j at X and multiply componentwise by h_j at Z. Write c⁺ for the value just after a probe in forward time, before processing it backwards. Expanding in the independent innovations gives exact deficit for that trial report

||1−c_initial||² + ||d||² + Σ_{j in Z,i}(1−h_ji²)(c⁺_ji)²,

on arrived sites. The minimum exists by coercivity. In particular redundant readings after all useful X reports incur zero X disturbance charge if ignored.

## CR1383B · PROVED · Matching first-run order
Let E be the expected sum of both optimized deficits. Then E=Θ(√n log n) at the optimal schedule as n grows. For the upper bound use UC1381B–C with B rounded up from √n and w=√n. Its disjoint trial reports are linear, with the planned sharp X obtainable as a limit of large weights (or use variance one at extra cost one). For the converse assume E≤C√n log n, since larger costs already suffice. Each prefix t<n has probability at least 1/(4n), and n has probability at least 1/4. Thus terminal summed deficit R≤4E and summed prefix deficits ≤4nE.

Partition the first n−1 slots into full blocks of length m=floor(n^(3/4)), dropping the remainder. Use the terminal decoders for the following selection only. Discard sites where either initial c differs from one by more than 1/4, costing ≤16R sites. For each other site follow both c forward from arrival up to block end. Opposite probes divide by h and so increase a positive coefficient. Own probes subtract d_j a_ji. Mark the site bad if either coefficient first falls below 1/2 in this block. Up to and including that crossing every probe on this site charges the opposite decoder at least (exp(a_ji²)−1)/4 ≥ a_ji²/4 by part A. For a crossing the sum of absolute own decrements is at least 1/4. Hence in block b with k_b bad sites,

k_b/4 ≤ √(k_b D_b W_b),

by Cauchy, where D_b sums both terminal decoder squared weights issued in b and W_b sums squared probe weights on these bad sites through their crossings. Since ΣD_b≤R and ΣW_b≤4R, summing k_b≤4√(m D_b W_b) gives at most 8√m R=o(n) bad sites. On remaining good sites total within-block squared weights are ≤4R by the same disturbance argument.

Keep blocks with at least m/2 good sites. They contain n−o(n) good sites because discarded full blocks have more than half their sites excluded. In each kept block restrict both prefix endpoints and input columns to its g good sites in time order. The X initial coefficient matrix for these prefixes factors as DA: D uses their optimal X decoder rows restricted to this block, zero after each endpoint, and A contains X probe weights multiplied per site by all prior Z attenuations since arrival. Earlier blocks cannot touch these sites. Thus across blocks Σ||A||²_F≤4R, Σ||D||²_F≤4nE and Σ||L_g−DA||²_F≤4nE by part A, with L_g the lower triangle of ones.

Consequently the total [PC1382A](../phase-1382-prefix-cost/FINAL-MEMO.md) charge with p=1/n is ≤24E. Yet its singular-value proof gives at least

(g/(π√n)) Σ_{i≤floor(g/(π√n))} 1/i

per block, since s_i≥g/(πi). As g≥m/2 this sums to Ω(√n log n). This proves the converse. Expected duration is between n/4 and n, so per expected launch the order is log(n)/√n. Taking the larger directional loss changes at most a factor two.

## Limits and next dependency
The theorem concerns a fresh run with planned horizon n and fixed Gaussian probing. It excludes improvement by linear processing of overlapping reports in this class. It gives no lower bound on unrestricted Fisher loss. Even a single noisy X reading of weight a≠0 has score tanh(ay) by the two shifted normal densities, strictly outside the linear span. Next test whether nonlinear score projection changes the order. No hardware or general-algebra closure follows.
