# CLOSED · Local sensitivity of the train estimator

## Record check

[439-1](../phase-439-exchange-train/FINAL-MEMO.md) reopens with a different shortage rule and a loss-specific comparison. [Search](bibliography/). Priority OPEN. Grid selected after analysis.

## LTR1 · PROVED · Local comparison

Keep ETR1–3, including local reporting and fixed public schedule. Condition on all preparations and coins. Let F be any bounded real function of the reported gate records with coordinate oscillations b_i (maximum change holding every other record fixed). Then

    |E_train F − E_isolated F| ≤ (576+16/3)c Σ_i b_i.

Indeed each ETR2 pinch leaves the complementary marginal exactly unchanged by covariance compression, as does subtracting the foreign diagonal contribution at that gate. For each step subtract from F its infimum over the changed coordinate, a function of the other records alone. The finite output alphabet makes this measurable. The remaining range is [0,b_i], so the step costs b_i times its TV bound. Sum and average. This argument does not condition on observed neighboring clicks. A detector with cross-gate reset logic could change the complementary marginal and is excluded.

## LTR2 · PROVED · Local shortage handling

In [PCT4](../phase-437-pure-contrasts/FINAL-MEMO.md) replace global abort by filling each short signed list with zeros to its target length n₁ or n₃. Keep the divisors fixed and project the assembled Hermitian estimate onto the density matrices even on shortage. Under isolated sampling the success branch is identical and the failure loss still at most two, so NYX3 holds unchanged.

One gate edit in a fixed setting changes each capped sum by at most two. Inserting a sign displaces at most the last selected sign or a zero, deletion reverses this, and changing a selected sign costs at most two. Thus a single difference estimate moves by at most

    d = 2x/n₁ + 2y/n₃.

The matrix change has Hilbert–Schmidt norm at most d/√2 since the diagonal coefficient norm is √2/3 and a coherence coefficient norm is 1/√2. Convex projection cannot expand this norm (add the two projection variational inequalities and apply Cauchy–Schwarz). The sum of the two distances to truth is at most 2√2 by the density diameter, giving squared-loss oscillation ≤2d. Global abort lacks this argument since one shortage could erase all settings.

## LTR3 · PROVED · Period certificate

The additive risk allowance is therefore 2d N (576+16/3)c. For fixed positive quota fractions n_k/N this term is independent of total length. This statement concerns the exchange allowance alone, with a fixed design and stationary network. The [rational calculation](checks/) adapts ETR3. The [receipt](experiments/local.txt) first gives NYX3 then period and upper bounds on surcharge and risk in millionths. At N=49995 pairs and period 315T, risk ≤.124218. At 270T this estimate is inconclusive. Even a bound above one on summed TV costs can be used in LTR1, since oscillations apply before summation.

## OPEN

Can the control survive persistent detector memory? The comparison is for a prescribed source and receiver. It does not establish maximal information, a calibrated hardware speed or a separation from all signal-only strategies.
