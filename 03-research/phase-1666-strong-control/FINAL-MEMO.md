# CLOSED · No pulse cap in the long-block law
## Record check
[Screen](bibliography/). Reopen [1665 C](../phase-1665-controlled-memory/FINAL-MEMO.md). The loss split, constants and extension to stopping times were selected during analysis. Priority OPEN.

## AC1666A · PROVED · Two purity budgets
Use the central half-power experiment of 1665 with fixed departing charge and Ly readout, arbitrary real controlled score angles and arbitrary path rotations chosen predictably from classical outcomes. One qubit persists, with no intermediate qubit instrument until terminal decoding. Write H=3/5. The [1664 table](../phase-1664-joint-ramsey/FINAL-MEMO.md) holds at all angles. After an outcome with negative a absorb a π rotation into the frame, changing both a and b in sign. Then a≥0, d=1−a², b²≤d. Conditional on history let μ=E d and C=E ab. The projection argument of 1664 gives C²≤Hμ because the sign adjustment preserves ab. Every row has probability ≥1/8, so d≤8μ even at a revival. The classical electronic record carries no X derivative. Along a fixed record the central Bloch maps are contractions D_i preserving axis n_i with transverse multiplier a_i. Tangents propagate by D_i with injection b_i n_i×P_i, using the preceding central vector P_i.

Take the backward unit-terminal test of 1665 A, with Q_i its pullback just after the current map, and m its final central mean. Orthogonal components below are relative to n_i. Telescoping gives
    Σ d_i |P_i⊥|² ≤ 1,     Σ d_i |Q_i⊥|² ≤ 1−m².
For the second bound the initial pulled-back test has norm at least |m|. For any partial tangent propagated from injections g_i n_i×P_i its terminal norm squared in the 1665 metric is at most
    Σ (g_i²/d_i) |P_i⊥|².
Indeed the triple product is bounded by |P_i⊥||Q_i⊥|. Apply Cauchy using the second budget before taking the supremum. Zero d terms have zero injections throughout. Pure endpoints follow by tangential tests. This estimate is uniform in the terminal decoding and the path.

Call steps strong when μ>1/16 and weak otherwise. These names refer to expected loss, allowing large angles in either class. Let S and W be expected forward budgets on the two classes, S+W≤1. Strong injections g=b have terminal root mean square norm ≤4√S: the pathwise bound costs at most Σ_strong |P_i⊥|² and its expectation is ≤16S by predictability. Thus even observing an almost transparent branch on a strongly dissipative pulse cannot produce unlimited accumulation.

## AC1666B · PROVED · Leading term and uniform remainder
On weak steps a≥1/√2. Set λ=C/E(ad), λ₀=C/μ, both zero for μ=0. Split b into λ₀d, (λ−λ₀)d and ξ=b−λd. All pieces propagate through all maps, including strong ones. Use the triangle inequality in the mean-square terminal tangent metric.

* Drift correction. For a*=.707, 1−a=d/(1+a)≤8μ/(1+a*), so |λ−λ₀|≤8√(Hμ)/[a*(1+a*)]≤K₁=2√H/[a*(1+a*)]. By A this costs ≤K₁√W in root mean square.
* Innovation. E(aξ)=0 and E ξ²≤(1+√(16H))² μ by conditional triangle inequality, E d²≤8μ² and λ²≤2H/μ. The new tangent is perpendicular to the outgoing central vector, so its metric cross term with the propagated residual is proportional to aξ with predictable coefficient. Taking conditional expectations and using contraction as in 1665 B costs at most K₂√W with K₂=1+√(16H). This works irrespective of the signs of b.
* Main drift. Put h_i equal to the smaller squared transverse sine for P_i,Q_i as in 1665 A, zero on strong slots. Put u_i=d_i h_i and T=Σ u_i. The projection and product argument there bounds the normalized terminal pairing by
      Σ_weak |λ₀| √d_i √u_i exp(−(T−u_i)/2).
  Replacing each exponential by exp(−T/2) gives at most sqrt(Σ λ₀² d_i / e) by Cauchy and T exp(−T)≤1/e. Its root mean square is ≤√(Hk/e) for k uses since λ₀² μ≤H. The excess from the replacement is at most
      √(8H) exp(−T/2+1/4) Σ u_i /2 ≤ √(8H) exp(−3/4).
  Here |λ₀|√d_i≤√(8H), √u_i≤1, u_i≤1/2 and 1−exp(−u_i/2)≤u_i/2. This bound survives the supremum over terminal tests even though h_i depends on that test.

Combining 4√S+(K₁+K₂)√W by Cauchy gives total X root information at most √(Hk/e)+K with K=√(16+(K₁+K₂)²)+√(8H) exp(−3/4)<8. The Y information is ≤kH by input score contraction. Hence every joint classical record obeys
    tr F/k ≤ H + (√(H/e)+8/√k)².

## AC1666C · PROVED · Sharp rate and sparse resets
The equal-path weak construction in 1665 C attains H(1+1/e) in the limit. Consequently this is the limit of the optimal per-use trace with no angle cap. The [rational check](checks/local.py) uses a lower sum for e and verifies exp(−3/4)<.48 by fourth powers. At k=50000 the [upper](experiments/local.txt) is .855626, below the pair certificate J of 1662. This does not rank the actual pair optimum.

More generally allow terminal measurements followed by fresh qubit preparations on at most M blocks within a deterministic total k. Each block may stop after observing its departing records. Conditional on the prior transcript, all arguments for X hold with k replaced by expected block length: pad stopped paths by identities, count a step only if started, and apply conditional expectations with predictable inclusion. The stopping record itself has zero conditional X score. Conditional Fisher energies add by centering. Summing squared bounds over blocks and using Cauchy for the square-root terms gives
    tr F/k ≤ H + (√(H/e)+8√(M/k))².
Y still obeys the global input bound. Hence sublinear resets preserve the limiting ceiling. A fixed positive asymptotic excess requires linearly many readouts in this model. No claim covers partial qubit readouts with residual quantum state, general source instruments, positive-density short resets or finite square risk. Next test intermediate weak readout. All gates OPEN.
