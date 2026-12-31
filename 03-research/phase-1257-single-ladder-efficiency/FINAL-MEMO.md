# CLOSED · Efficient circular inference with one nondegenerate ladder

## Record check

[Design](DESIGN.md), [screen](bibliography/), [Fourier loading](../phase-901-homogeneous-clock-learning/FINAL-MEMO.md), [stationary estimates](../phase-1254-stationary-stream/FINAL-MEMO.md), [ideal law](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Same independent equatorial probes, fixed flagged survival p>0 and one d-level sine reference, d/√N→λ in (0,∞). Charge is relative rail weight. No other asymmetric resource. W is the maximum weight of a nondegenerate ladder. Assume ideal invariant instruments, sharp weight supplies and classical storage. We show the optimal leading coefficient for **any** W/√N→∞, including arbitrarily slowly diverging ratios. Fixed ratios are addressed separately.

## SL1257A · PROVED · Moment comparison without coherent labels

Use h_z=[z(W+2−z)]² and u_z=(h_{z+1},h_z)/√(h_{z+1}²+h_z²) as in SS1254A. For W≥4d translate the sine ladder uniformly among consecutive d-site intervals inside [floor(W/4),floor(3W/4)], forgetting the offset. This covariant mixture preserves the Fourier density. Its diagonal is bounded by 4/W since there are at least W/4 placements. On this interior π_q=h_{q+1}²/Σ h_i²≥c₀/W for an absolute c₀>0 by direct comparison of powers. Thus the initial diagonal is dominated by a constant times the stationary law. No sharp supply remains coherent across shots.

At each survivor map the input basis q,x (x=0,1) to

    Σ_{y=0,1} Σ_{b=0}^{M−1} u_{q+x}(y) exp(−ixφ_b) |q+x−y,y,b⟩ / √M,
    φ_b=2πb/M.

Omit zero terms. The outgoing electron carries y, b is neutral and M≥3. The map preserves weight and is isometric by root orthogonality for the two parent bits. Measure b and discard y. Erasures leave the memory untouched. Only the ladder persists.

Compare with the bilateral instrument replacing u by constant (1,0) on the integer line. By multiplying Fourier amplitudes as in HCLK1, ideal records are conditionally independent given t=θ+φ, where φ has normalized Haar density |Σ_l r_l exp(ilφ)|² for the original sine amplitudes r_l. Each survivor reports b with probability [1+cos(t−φ_b)]/M. This is an outcome representation, not a hidden-state assumption.

For any product of bounded complex functions (modulus ≤1) of at most k reported slots, conditional on the flags, the difference of the two expectations is at most

    C 2^k (k+2)^4 N / W⁴

for an absolute C. Here are details. Expand the two input bit histories in the Born rule. At all unmarked slots summing b forces the same bit on both sides. At marked slots each Fourier coefficient of the test function has modulus ≤1. Equality of final ladder indices requires the initial indices to differ by the negative of the final cumulative bit difference, since y is common. For each fixed marked bit pair and common unmarked bits, phases and pointer coefficients are independent of y. The sole change from the bilateral result is the overlap of the two emission-path distributions instead of one. On a common history the two combined weights differ by at most k (the remaining bit difference). The tree overlap deficit telescopes into prefix geometric means times 1−u_z·u_z' as in SS1254B. Include the initial matrix entry in that geometric mean using positivity, then bound by the arithmetic mean of the two diagonal prefix masses.

For either endpoint put m=max(1,min(z,W+1−z)). The local deficit is ≤C(k+2)^4/m⁴: when m≤2k+2 use one, otherwise telescope the angle derivative estimate of SS1254B over at most k neighboring edges, all at distance at least m/2. Extend each nonnegative endpoint bound to all histories of that endpoint. For each fixed endpoint bit string there are at most 2^k partner strings, each fixing at most one partner initial index per endpoint index. The input amplitudes contribute 2^(−n) for n survivors, so after summing, each endpoint is averaged over fair bits with the actual diagonal start. Stationarity domination bounds the combined-weight probability by C(m+1)⁴/W⁵ using SS1254A's normalization. Summing over z gives O(W⁻⁴) for the expected reciprocal fourth power. Summing steps proves the bound. It does not assert small total variation of the entire record.

## SL1257B · PROVED · An efficient polynomial report

Use the first n₀=ceil(N^(3/4)) launches for a pilot. On each launch set X_j=exp(iφ_b) on survival and zero otherwise. For integer K≥1 choose M=2K+4. Let P be the pilot average of 2X_j/p, and T_k the remaining sample average of X_j^k/p. Define

    b_k=(−1)^(k+1)(K+1−k)/K,   1≤k≤K,
    Z=P + iP · 2 Σ_k b_k Im(T_k conjugate(P)^k).

Report arg Z with any convention at zero. On ideal records given t, write u=exp(it). Then E P=u, E T_1=u/2 and higher means vanish by grid orthogonality. The tangent correction at P=u has mean zero and per-launch variance (1+1/K)/p. Indeed the real score 2Σ b_k sin(k(φ_b−t)) on survivors has average square 2Σ b_k²+2Σ b_k b_{k+1}=1+1/K by the grid law, taking b_{K+1}=0. The grid excludes aliases up to degree 2K+1.

For fixed K, expansion around those means gives

    Z = u + u Re((P−u) conjugate(u)) + iu Y + E₂,

where Y is the main-sample mean of that score divided by p, zero on erasures. The pilot tangent cancels since 2 Im((u/2) conjugate(P)) is its negative. The remainder has L² norm O_K(N^(−3/4)) and Z−u has fourth moment O_K(N^(−3/2)). Indeed all variables are bounded by constants depending on p, the polynomial remainder is bounded by a constant times the squared Euclidean deviation, and fourth moments of centered bounded sample means are O(sample size⁻²) by expanding independent products. Constants here and below are at most exp(O_p(K)) where the subscript denotes dependence on fixed p: summing monomial coefficients and their first two derivative bounds on the fixed input box costs a polynomial in K times a fixed base to power K.

At truth θ rotate Z by exp(−iθ), writing the result as 1+D. The sine reference has E|exp(iφ)−1|²=2−2cos(π/(d+1)) and fourth moment O(d⁻³). For the latter apply Parseval to the second difference of the zero-extended sine amplitudes: interior second differences are O(d⁻²) times the amplitudes, and the two exterior terms are O(d⁻³ᐟ²) each. The ideal tangent Im D thus has squared mean in the sense of second moment at most

    2−2cos(π/(d+1)) + (1+1/K)/[p(N−n₀)] + exp(O_p(K)) O(N^(−5/4)).

Indeed its linear terms are sin φ, sin φ times the centered pilot radial error, and cos φ times Y. Their cross expectations vanish by conditional independence and centering. The pilot variance contribution is O(N⁻¹/n₀), and the remainder cross term follows by Cauchy-Schwarz. Also E|D|⁴≤exp(O_p(K)) O(N^(−3/2)).

Both quantities are polynomial expectations of the records. Expanding the averages costs no factor of N in absolute coefficient sum. The degree is ≤4(K+2) and the sum of absolute coefficients is ≤exp(O_p(K)) using |X_j|≤1 and bounded normalization. Group repeated indices as one bounded slot function. SL1257A therefore adds at most exp(O_p(K)) N/W⁴ to each bound.

Let g=W/√N→∞ and choose K=max(1,floor(√log(min(g,N)))) eventually. Then the second moment correction is o(1/N), and E|D|⁴=o(1/N). On |D|≤δ<1 the squared chord error is at most (Im D)²/(1−δ)² since the real part is positive and the angle is bounded by the absolute tangent. Outside, use 4 E|D|⁴/δ⁴ for the contribution. Take limsup after multiplying by N and then δ down to zero. The resulting upper bound π²/λ²+1/p is also necessary by SR1241B. All estimates are uniform in θ.

## SL1257C · PROVED · Resource implications

Choosing g=log log N eventually gives persistent quantum dimension W+1=O(√N log log N), with no separate reference after initialization. Only two histograms of M bins and launch counts are required, O(K log N) classical bits excluding computation workspace. For any fixed positive coefficient tolerance one may instead first fix δ small, then K large, then a sufficiently large fixed g to make the displayed transferred second and fourth moment costs smaller than the remaining tolerance after division by δ⁴. This proves arbitrary fixed tolerance at square-root dimension. Exact equality for one fixed g remains open. The [finite checks](checks/ladder.py) cover score identities and interior multiplicities only, with [receipt](experiments/ladder.txt). No finite-device fidelity or pulse precision follows. Priority pending.
