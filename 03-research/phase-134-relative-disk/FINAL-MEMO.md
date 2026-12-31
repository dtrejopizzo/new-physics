# CLOSED · Relative overlap without a known input state

## Record check

[PRI2](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [TCF2](../phase-131-thermal-charge-flag/FINAL-MEMO.md), [UFD2](../phase-132-unflagged-disk/FINAL-MEMO.md), [sources](bibliography/), [exact check](checks/). The second input is now an unknown preparation. Priority OPEN.

## RDI1 · PROVED · Relative coordinates

Let t,u be independent source parameters in the sense that the joint state is a product at any fixed pair of disk points. Write z(t)=t₁+i t₂ and target h=conj(z(t))z(u). Require the same stationary TCF1 channel on both copies with λ≥0.99. Shared per-rail phases may vary arbitrarily between trials. Use 25000 pairs with identity and 25000 with a known rotation of the second disk by −π/2 on its first rail (the number phase sending X to −Y). These commute with common phase shifts. The only surviving joint off-diagonals are again opposite complement flips. Contracting with the exchange gives D² times tr[(t₁X+t₂Y)(u₁X+u₂Y)]/36=D² Re h/6 by the Clifford relations. Rotation therefore yields D² Im h/6. The second moment remains R. The two inputs cost 100000 preparations total. No estimate of the individual radii is required.

All surviving opposite-flip products depend only on h or its conjugate: in each complementary pair Y has matrix element ±i times that of X by the first-rail phase action. Thus for fixed channel a single paired twirled experiment identifies precisely h. Separate repeated same-source pairs would supply the two diagonal Gram entries by PRI1. For a family of sources the full complex Gram matrix fixes all disk points up to a common rotation by choosing any nonzero anchor real and positive. This larger survey has a separate shot cost.

## RDI2 · PROVED · Same-record calibration and risk

Assume independent source pairs and ideal number counters. Put D=λ², d=0.99². Let V be six times the two sign means. Since the initial charge is two, conditional on a string the chance of any changed occupation is at most 4(1−λ)≤0.04 by a union bound. Hence the off-two charge probability is at most 0.04 and R≤1/6+0.04² by PRI2. The root mean squared error of V about D²h is at most √(72R/25000)<0.0221.

Total output count T is preserved by the mixers. It is the sum of two independent charges with mean 4m each and variance 4m(1−m)−D each. Pair the 50000 records consecutively into 25000 disjoint groups. With x,y the two T values centered at four, use

    K=1+7xy/16−(x²+y²)/4.

Its mean is 1−(E T−4)²/16−Var(T)/2=D. The 81 values lie in [−14,1]. Clip the average to [d,1] giving B. Then E(B−D)²≤15(1−d)/25000 since (1−K)²≤15(1−K). Consequently the root mean squared error of B² is below 0.007. Project V/B² onto the complex unit disk. By nonexpansiveness and the triangle inequality in L² the squared risk is below

    ((0.0221+0.007)/d²)² < 0.001.

This permits dependence between calibration and sign estimates. The UFD2 finite-aperture inputs on parallel lines realize the channel assumption. The receiver requires simultaneous mode matching and differential phase control. Small overlap makes angle estimation ill-conditioned. This risk concerns the complex product only.

## RDI3 · NO-GO · A differential phase is a gauge ambiguity

An unknown fixed additional phase α on rail one of the second input replaces h by exp(iα)h in every paired record, including the quarter-turn setting. Opposite unit products with α differing by π can give identical observations even before measurement. Their minimax squared risk is one by antipodal averaging and the zero estimator. Common shifts do not help distinguish them. Next test closed products across several sources for cancellation of a fixed instrumental phase and falsify the model with nonfactorizing drifts.
