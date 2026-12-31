# CLOSED · The cost of disk risk differs from the cost of joint recovery
## Record check
[Screen](bibliography/). DERIVED. Reopen [1575](../phase-1575-interleaved-sufficiency/FINAL-MEMO.md). The ratio estimator, endpoint tree and interval subdivision are post-design. Keep the nominal independent uniform split slots of 1572 with assigned orthogonal quadratures in equal proportions (round either way), common unknown occupation detection efficiency η in [.90,1], no dark counts, and arbitrary interleaved classical bit access. Estimate z in the closed unit disk by squared Euclidean loss. No exact reconstruction of the detector record is required. Unit visibility, known port, axes and split distribution are essential.

## DE1576A · PROVED · Risk and the price of attaining it
Write R_N for worst disk risk over z and η and C_N for worst expected probes per supplied slot. The following first-order limits use the exact arithmetic in D. Even full records require

    liminf N R_N ≥ B = 79293952/6561.

If limsup N R_N ≤ B then liminf C_N ≥ C = 207420760367/62500000000. A fixed one-shot tree and a common estimator attain both limits. Thus joint recovery at 7.68790 probes in 1575 costs strictly more than preserving this minimax risk at 3.318732165872 probes. Neither constant counts source preparation, physical controlled exchanges or unconditioned injections.

Let H=1/400 and r(η)=a+b(1−η)+c(1−η)² with (a,b,c)=(31481/8000000,168299/2000000,7921/2000000). A signed valid result has probabilities (p±Hη⁴ z_j)/2 for the two signs when measuring coordinate j, p=η⁴r. Indeed requiring one click in every pair gives a factor η per pair and 2(1−η) per pre-loss double, with at most two doubles. The full conditional word inside each valid sign is uniform. All invalid probabilities are disk-independent by 1573 A. Full trace information per shot at center is I=H²η⁴/r. At η₀=.90, B=4/I.

## DE1576B · PROVED · Converse including interleaving
Fix η₀ and grant its value. Use a smooth prior supported in a small ball strictly inside the disk, centered at zero, with finite prior information J (for example a normalized squared smooth bump). For a bounded estimator, integrate the divergence of the estimation error times joint likelihood and prior. The expected dot product of error with joint parameter score is two. Cauchy–Schwarz therefore bounds integrated risk below by 4/(expected trace information + J), since likelihood score has conditional mean zero. Full trace per shot is I/[1−(H z_j/r)²], uniformly tending to I as the ball shrinks. Taking N to infinity first and then shrinking the ball proves the risk floor.

For any queried transcript including its independent seed the likelihood score is the conditional mean of the full score by differentiation of finite sums. The missing trace is the expected sum of conditional score variances per slot: by the [1575 rectangle argument](../phase-1575-interleaved-sufficiency/FINAL-MEMO.md) unread words are independent conditional on a transcript, even when queries interleave. Call a slot unresolved if its cylinder includes a valid word but is not a singleton. At η₀ every valid word has every one-bit neighbor in support. Thus such a cylinder contains an invalid neighbor of score zero and a valid word of nonzero score. Conditional variance is uniformly ≥κ>0 for all these cylinders on a fixed sufficiently small ball, by finiteness and continuity. The same κ works on smaller balls.

Fix other words and the seed and simulate their answers for free. Read all remaining bits of the chosen slot on unresolved leaves only. This repaired tree belongs to the known-efficiency class of 1573 C and costs at least C at center. At any z its expected depth differs by at most 8 times the one-slot TV distance from center, at most 4Hη₀⁴||z||. Integrate over other words at the same z and average slots. Thus along any subsequence with C_N≤C−γ for some γ>0, expected unresolved fraction is at least γ/16 throughout a sufficiently small ball. Missing trace per slot is then ≥κγ/16. Shrink the ball so the full information increase is less than half this amount. The prior bound now strictly exceeds B after scaling and taking limits, a contradiction. Ignoring private seeds cannot improve the bound.

## DE1576C · PROVED · Internal calibration at no extra probe cost
Use the 1573 known-efficiency dynamic program frozen at .90, with lowest-index tie breaks. Stop on invalidity or after all eight bits. This rule preserves the ternary sign including zero for every η, even though it need not preserve calibration information. Its first bit has mean mη with m=199/400 independent of z. Let E be the sample mean of that bit over all slots divided by m. Use the polynomial r(E) without clipping. In each coordinate take the sample mean of signs among valid shots only, setting the mean to zero if none. Multiply both means by r(E)/H and project onto the disk.

For a j-shot let V indicate validity, X be its signed score including zeros, and Y the first bit. Write μ_j=H z_j/r. Then X−μ_j V is centered with variance p(1−μ_j²). It is uncorrelated with Y: on valid words each first bit is fair even conditional on sign because half of each parity class has each first bit. Off that event the residual vanishes. The first-order error before projection is the vector of coordinate averages of these residuals times r/(Hp), plus z r'/r times (E−η). Hence the scaled risk is bounded above uniformly by

    4r/(H²η⁴) + ||z||² [(r'/r)² η(1−mη)/m − 2/p] + o(1).

For clarity, p is bounded below by .9⁴a. The event that either empirical valid fraction is below half its expectation has exponentially small probability by Hoeffding. On its complement the estimator before projection is a smooth function of bounded sample means with uniformly bounded second derivatives. Taylor remainders have second moment O(N⁻²) by the fourth moments of independent bounded averages (only paired or repeated indices survive). On the bad event even the unprojected estimator is bounded since E lies in [0,1/m] and conditional sign means are bounded. The cross remainder is O(N^(-3/2)) by Cauchy–Schwarz. Projection cannot increase squared error. D bounds the displayed leading term by B uniformly. This does not establish preservation of pointwise efficient information away from center, which can fail as in 1573 B.

## DE1576D · NUMERICAL · Uniform certificates
[Exact output](experiments/local.txt). The root probes the first output. The signed depth moment vanishes, so detector thinning leaves cost independent of z. Condition on the enabled mask at η=.90+.10u by forcing each bit enabled with probability u and otherwise enabling independently at .90. Conditional on the number of forced bits, the depth coefficients are decreasing by rational enumeration. Thus cost is maximal at .90. The coefficient enumeration also checks the first-bit baseline, the valid polynomial and the dynamic optimum.

For each grid cell [x,y] of width .001, bound the first risk term at x and the bracket above by

    (b+2c(1−x))²/(4m²r(y)²) − 2/(y⁴r(x)),

using Bernoulli variance ≤1/4. Adding its positive part never exceeds B in the [check](checks/). This certifies the asymptotic constant, not an error bound B/N for a specific sample size. Next test finite-budget disk risk and calibration when the split background is not exactly known. Priority and all four gates OPEN.
