# CLOSED · Which memory direction controls reconstruction?
## Record check
[Screen](bibliography/). Reopen [1674](../phase-1674-coherence-law/FINAL-MEMO.md) for independent unital gaps. The static counterexample and finite checks were chosen during analysis. Priority OPEN.

Keep the calibrated square and architecture of 1674. Each gap applies the same independent unital qubit channel with real Bloch matrix G, singular values 1≥s₁≥s₂≥s₃≥0. Allow noiseless rotations before and after each gap. No uncounted memory instruments between arrivals. For the construction assume known oriented singular frames. Let T=1/(1−s₂²), infinite at s₂=1. This is a contraction scale in arrival intervals.

## UL1675A · PROVED · An angular information budget
Fix gain one and y=0. Condition on any departing history between two counted memory readings. It has no x score by the [1664 table](../phase-1664-joint-ramsey/FINAL-MEMO.md). Work at any |x|≤R=.09. In moving frames each signal map A fixes an axis n and acts transversely by multiplication by a+i b x, up to sign convention. Absorb a possible half-turn to ensure a≥0. Since a²+b²≤1 by endpoint positivity, writing d=1−a²−b²x² gives
    b²≤d/(1−R²),   |(Aᵀ−I)Q|²≤K d |Q⊥|²,   K=(1+R²)/(1−R²)
for ⊥ relative to n. This uses (1−a)²≤1−a². The derivative on input P is b n×P.

Use the tangent norm of [1665 A](../phase-1665-controlled-memory/FINAL-MEMO.md). Pull a final unit test back by transposes. At each signal let P be the arriving central Bloch vector (at the chosen x), Q the test immediately after that signal, B=AᵀQ the test before it, q=|Q|. Write q₀ for the backward norm at block entry. Skip zero Q terms. Telescoping backward lengths gives
    Σ d |Q⊥|²/q ≤ 2(1−q₀)
since the numerator is q²−|B|². The accumulated signal derivative in the test is the sum of b Q·(n×P). Its square is bounded by
    2(1−q₀)/(1−R²) · Σ |P×Q|²/q.
Indeed the triple product is at most |Q⊥| |P×Q|/q by projection perpendicular to Q.

For each signal except the first use a leading left singular axis e of its preceding gap in the arriving frame. Denote perpendicular projections to this axis by a subscript e. Forward squared losses give Σ |P_e|²≤T since the gap input perpendicular components lose at least a fraction 1−s₂² and their output length cannot increase. Backward linear losses similarly give Σ |B_e|²/q≤2T: the preceding transpose gap loses at least |B_e|²/T in squared norm and its entering backward length is |B|≤q. Orthogonal controls just rotate these frames. Now
    |P×Q| ≤ q |P_e| + |B_e| + |Q−B|.
This follows by splitting P along e and replacing the transverse part of Q by that of B plus the difference. The first signal costs at most one in the sum of squared areas divided by q. Squaring the remaining terms and using the previous losses gives
    Σ |P×Q|²/q ≤ 1 + 3(T+2T+2K).
In particular protection of one line alone cannot preserve the angular response indefinitely.

Let m be the pairing of the final test with the outgoing Bloch vector. Its transported input tangent contribution is bounded by √(q₀²−m²) times the incoming tangent norm. The added signal contribution is bounded by √(1−q₀²) times √(37T), using 2(10+6K)/(1−R²)<37. Cauchy on these two terms and division by √(1−m²) give
    I_out ≤ I_in + 37T
for scalar symmetric score information, pathwise, including adaptive stopping. At pure outputs use tangential tests as in 1665. For s₂=1 this bound is vacuous. The estimate permits partial readings by the instrument inequality of 1674 between blocks. The classical transcript therefore has Fisher information ≤37MT. The same prior as 1674 gives risk ≥1/(37MT+π²/R²).

## UL1675B · PROVED · Matching order
With pilot count proportional to signal count n, the necessary and sufficient order of binary memory readings for uniform O(1/n) summed risk is
    Θ(log n + n(1−s₂²)).
Necessity combines A with the [1672](../phase-1672-calibrated-register/FINAL-MEMO.md) silent-line floor. For sufficiency choose proper rotations putting G in diagonal form (s₁,s₂,±s₃), placing any orientation reversal on the last direction. Randomly conjugate independently by identity or a quarter turn around the third axis with equal probabilities, forgetting the seed. The averaged equatorial action is scalar η=(s₁+s₂)/2≥s₂≥1−1/T. Prepare equatorial probes, control about the third axis, and use the [1674 B](../phase-1674-coherence-law/FINAL-MEMO.md) protocol. Ignoring departing readouts for phase estimation, all relevant states are equatorial, so the same visibility bound applies. For Y estimation both paths still have the same conditional mean. Thus that construction applies without needing the third multiplier. At infinite T one may use the noiseless construction. No claim of optimal constants or unknown-frame tracking follows.

## UL1675C · NO-GO · Identical one-gap channels need not imply identical rates
Consider an independent fair choice of I or Z in each gap versus one fair choice reused for the entire run. Both marginal channels have singular values (1,0,0). Independent choices require order n readings. For the frozen choice set the controlled coupling to zero over a test gap, prepare the +X memory and measure X after the gap. The one binary result identifies the choice exactly. Use the corresponding inverse after each subsequent gap. This costs at most two signal slots and one extra reading and restores the logarithmic order by 1673. The silent-line lower still applies by conditioning on the independent hidden choice. Consequently any rule based only on the one-gap channel fails for general correlated environments.

[Checks](experiments/local.txt) cover the constant, simple Pauli channels and short hidden-sign histories. This law assumes a fixed electronic interaction and trusted fast control. It is not a general uncertainty relation. Next test finite correlation time between the frozen and independent limits. All gates OPEN.
