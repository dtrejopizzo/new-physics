# CLOSED · Exact contrast shells

## Record check

[Class reduction](../phase-184-error-cosets/FINAL-MEMO.md), [earlier region](../phase-183-correlated-memory/FINAL-MEMO.md), [sources](bibliography/), [check](checks/). Route 184-1 reopens by evaluating its program for stable signs. Priority OPEN.

## CSH1 · PROVED · Counting and symmetrization

Use ECS1–2 with common c in [1/2,1], S=K consisting of the two constant sign histories, and sector dimension N. For a class g set j(g)=|Σ_i f_i(e)| for either representative. Let A_j count classes at score j. Form the Laurent polynomial

    B(x)=(x + (2N−2) + x^(−1))^n.

Then A_j is the coefficient of x^j for j>0 and half the constant coefficient for j=0. Indeed each slot has N possible joint label and bit shifts. The unchanged shift gives one positive and one negative score depending on z, and every other shift gives two zeros. The global phase-bit flip acts freely and negates the sum.

Every feasible class distribution has mean score at least n c, by applying the signed marginal constraints before taking mixtures. Conversely for any distribution of this mean or higher, choose representatives with nonnegative sum and uniformly permute slots. The resulting law has all marginal contrasts at least c, and averaging permutations cannot increase its largest class probability. Thus it suffices to impose the one mean constraint for the optimal cap. This does not characterize every feasible unsymmetrized distribution.

## CSH2 · PROVED · Closed formula

Write t for one minus the minimax error. Then

    t = max { 1/Σ A_j , max_{0≤l<n} (n c−l) / Σ_{j>l} (j−l) A_j }.

Normalization forces the first bound. At cap t the mean cannot exceed l plus the total capped excess above l, giving each remaining bound. Conversely at the displayed cap fill the highest classes first, each up to t until unit mass is assigned. If the last score used is l<n the resulting mean equals l plus that capped excess, hence is sufficient. If only score n is used the constraint holds directly. CSH1 and ECS2 transfer this scalar optimum back to arbitrary quantum strategies.

At n=2 the counts are A₂=1, A₁=4(N−1), A₀=2N²−4N+3. Normalization is dominated for c≥1/2, giving

    t = max(2c−1, c/(2N−1)).

The first term dominates exactly for c≥(2N−1)/(4N−3). For four rails N=6 the boundary is 11/21, below the earlier sufficient 2/3. At c=1/2 the certified component is 1/22 despite a zero union bound. Increasing N at fixed low contrast enlarges the space of possible incorrect shifts. This comparison changes the target load along with the sector. It does not show that an unused larger memory harms a fixed code.

The [receipt](experiments/shells.txt) tests 14 sector and length combinations by direct class enumeration against polynomial counts. It compares cap filling to the formula at 51 rational floors each, including the two-use branches. These are implementation checks. Next determine the asymptotic cost of protecting the growing algebra at fixed per-slot contrast.
