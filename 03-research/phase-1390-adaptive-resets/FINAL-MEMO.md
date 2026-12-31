# CLOSED · A stopped incompatibility inequality prices complete resets
## Record check
[Coverage](bibliography/). DERIVED. Extend [DC1389](../phase-1389-clock-converse/FINAL-MEMO.md) by allowing a complete measurement of the protected register and fresh preparation between slots, retaining arbitrary classical outcomes. Decisions inside a segment can use clock data but cannot use its transverse signs until the segment ends. All earlier segments may inform the next. The transfer correction is fixed and its labels discarded. Overflow ends the segment, with no further pairs that slot. Only the paired probes and momentum-diagonal controlled phases of DC1389 act within a segment. No other quantum carry. A cut occurs after slot processing. Instantaneous operations, perfect capture and PT1386 local transfer budget as before.

## AR1390A · PROVED · Stopped centralizer bound
Consider any instrument on fresh independent tracial spins stopped at a positive bounded length T. For each b the aggregate stop effect A_b on the first b inputs must have constant diagonal in the product Y basis. In this paragraph this is a hypothesis. With τ normalized trace on the corresponding prefix, p_b=τ(A_b). For simultaneous classical reports of the two local directions let l be the sum of expected length minus Fisher information in each direction. Then for an absolute c>0,

l ≥ c E√T.

To prove this, use the [CD1368B](../phase-1368-centralizer-depth/FINAL-MEMO.md) residual formula with the stopped effects. For each length b and refined record j write τ_j(B)=τ(E_j B), U=X_b−x_j and V=Z_b−z_j for Pauli sums minus classical scores. Then l=Σ τ_j(U²+V²). Indeed the sum of τ(A_b X_b²) over b equals E T: testing the instrument on independent fair X eigenstrings makes the squared partial sum minus length a martingale stopped by a causal randomized rule. Equivalently the cross terms vanish by independence of the next sign given survival to its arrival. The same holds for Z. Outcomes may be integrated instead of summed, using matrix densities against the trace measure.

Let H_b=sin(Y_b/√b). Since i[X_b,Z_b]=2Y_b, the constant diagonal hypothesis gives
     
Σ τ(A_b H_b 2Y_b) ≥ Σ p_b √b = S,

by sin(u)u≥u²−u⁴/6 and the fair sum fourth moment ≤3b² after scaling. Expand H_b[U,V] as U H_b V−V H_b U+[H_b,U]V−[H_b,V]U. Cauchy bounds the absolute sum by l+√(l R), where R is the sum over b of τ(A_b [H_b,W][H_b,W]*) for W=X_b,Z_b.

For clarity, exponentiating Y_b/√b rotates X_b,Z_b by angle 2/√b. Each commutator with the exponential is a linear combination of X_b and Z_b times that unitary on the right, with coefficient norm ≤2/√b. Taking the sine combination and using squared norm convexity gives R≤8 Σ τ(A_b (X_b²+Z_b²))/b. For W=X_b or Z_b,

τ(A_b W²)/b ≤ p_b √b + 2b exp(−√b/2).

Split the spectrum at |W|=b^(3/4), use A_b≤I on the tail and the fair-sign Chernoff estimate in CU1388B. The remainder sums to an absolute constant by grouping between consecutive squares. Hence R≤C S since S≥1. Dividing S≤l+√(CSl) by S proves the assertion. It would be unjustified to apply a fixed-length Fisher inequality conditioned on a data-dependent stop.

## AR1390B · PROVED · A long interval survives
In the clock model A_b has constant Y diagonal conditional on each starting history. For a Y eigenstring each transferred spin has fair Z populations (the first pointer populations after correction depend only on input Z by the PT1386 block formula, also for complex off-diagonals). Ignoring transverse outcomes leaves just a mixture of controlled phases determined by these populations. Clock-only events therefore have the same probability on every such string. This includes a forced horizon. For the last planned slot use the PT1386 attenuation and the same clock schedule, or work entirely before n as below.

Choose an early horizon t≥n/2 with summed deficit ≤24C√n if the larger expected fractional loss is ≤C/√n. Such a t<n exists by the gap weights in DC1389B. At t use the actual final decoder. Conditional classical scores from successive complete segments add with zero cross terms, since each fresh segment has conditionally centered score and only classical history survives. Include all reset outcomes, which can only increase information. Part A yields E Σ√T_j≤C'√n for segment lengths partitioning t. On paths with every length below δn the sum exceeds t/√(δn). Choosing a sufficiently small constant δ>0 gives probability at least 1/2 of some length ≥δn.

Partition into deterministic full intervals of length floor(δn/4), ignoring a possible remainder. For large n a long segment contains a full interval strictly inside. There are O_δ(1) intervals, so one fixed interval has probability ≥a>0 of no reset or overflow there. Starting at its left edge, count pairs only up to the first reset or overflow or interval end. The frozen second moment argument DC1389A gives expected count ≤(D+1)²/2 even from a random initial state.

## AR1390C · PROVED · Dimension and limits
Divide that interval into r=ceil(2(D+1)²/a) equal floor-length blocks, dropping leftover slots. If r exceeds half its length the desired bound is immediate. Otherwise some deterministic block of length b=Ω_C(n/D²) has probability ≤a/4 of any counted pair. Thus with probability ≥3a/4 there is neither a reset nor any probe pair inside this block. Use only this local event, without conditioning on absence of future resets.

Reveal all original Z labels outside the block. Until the first pair or reset, signs are independent fair coins on these diagonal inputs, and phases cannot affect the past. The event of no such intervention and the classical history up to the block end on that event are independent of the block labels given the outside labels. A reset measurement counts as intervention even if it produces no retained data. All later dependence on block labels passes through a D-dimensional state. By [SP1387B](../phase-1387-streaming-pointer/FINAL-MEMO.md) success within radius u on the event is at most D(floor(u)+1)√(2/b). The posterior mean for the whole sum has mean square error ≤24C√n. Choose u=√(1+96C/a) n^(1/4), so failure probability ≤a/4. Hence D(u+1)√(2/b)≥a/2 and D=Ω_C(n^(1/8)). CU1388 supplies the matching leading qubit coefficient 1/8 without resets.

The constant-diagonal condition matters. For example after a controlled phase exp(iθZ) with fixed momentum, an X sign on a Y eigenstate can have mean ±sin(2θ), so using signs for stopping can bias the Y diagonal. The untransferred example suffices to show the logical issue. Coherent momentum recycling and sign-dependent stopping are outside this converse. Next seek a stopped bound without diagonal blindness.
