# CLOSED · A hidden assignment is not a storage certificate

## Record check

[Tap](../phase-147-destructive-probe/FINAL-MEMO.md), [passive spreading](../phase-146-passive-rail-code/FINAL-MEMO.md), [sources](bibliography/), [check](checks/). Route 147-2 reopens by giving the storage apparatus its entire local input, excluding private labels. Priority OPEN.

## HRP1 · PROVED · Leakage and concealment

At the TAP1 storage boundary a pilot has one fewer particle with probability m relative to its incoming total. The incoming probability of charge two is ≥0.98 and higher charge has probability ≤0.02. Hence the data probability of at least two particles exceeds the pilot probability by at least m−0.04≥0.455: a drop through that threshold occurs whenever the tap is occupied and the initial charge is two. The exceptional initial charges actually have total probability ≤0.02, so the stronger bound m−0.02≥0.475 holds. This lower bounds trace distance even if the empty path is subsequently mixed. At equal priors a threshold test succeeds with probability at least 0.7375.

Instead measure occupation of mode one nondestructively and keep the bit private. On probes mix modes one and two on a balanced splitter with the first mode noisy, then undo it and count. Data use PRC2 as before. The unconditioned local four-mode state is a scalar on every charge sector. The private projection averaged over its results and either passive encoding preserve it exactly. Thus no measurement of that local input alone can update the prior assignment probabilities, including with an independent ancilla. This excludes the second input, source purification, timing and control leakage.

## HRP2 · CONDITIONAL · Probe law and risk

On a pilot score a click if the two measured paths sum to one and the final first occupation differs from the private bit. Given single occupancy, the initial bit identifies the input string on these paths. Hence the click probability equals ℓ(1−g_i)/2 with ℓ the single-occupancy probability. Conditional on the original uniform two-electron string, different output occupations are independent with means b+λ n_j in TCF1 notation. Distinct initial occupations have covariance 1/6−1/4=−1/12. Thus ℓ=2m(1−m)+λ²/6 lies in [0.6633,2/3].

Keep TAP2 assumptions including the one-noisy-orbital model. Use p=0.07, ℓ₀=0.665 and L_i=K_i/(pℓ₀) with the new click. Take G=1−average L_i. Now the predictable drift of the combined score V_i+D² h L_i away from D²h averaged over trials has norm ≤0.05|ℓ/ℓ₀−1|<0.00013. Its centered martingale average has mean squared norm bounded by

    [144(1/6+0.02²)/(1−p) + (2/3)/(20 p ℓ₀²)]/50000 < 0.0234².

Return zero if G<0.92. The threshold is 50000 p ℓ₀·0.08 clicks and the predictable mean sum is at most 50000 p(2/3)/20. The TAP2 exponential argument bounds failure by exp(−15)<2^(−20). The private projection preserves charge. Using the same B estimate, division and disk projection gives risk below (0.02513/(0.92·0.99⁴))²+2^(−20)<0.00083. This version trades the reset for one repeatable occupation measurement per pilot.

## HRP3 · NO-GO · Undetectable loss of quantum storage on the pilots

At the storage boundary measure the complete occupation string in the basis obtained by applying the pilot splitter to the original occupation basis. Reprepare that basis vector. The same instrument is used on every run. On each private bit branch the reduced pilot is diagonal in that basis. Even conditioned on second total charge, the first state before tagging is diagonal because all parameter-dependent terms are off diagonal on the second copy. Thus the attack reproduces every pilot statistic used here for a perfect channel. Yet the data pass through an entanglement-breaking memory, hence admit the FMG1 classical simulation. The attack can change the data records. It refutes certification by pilot agreement alone and violates the assumed phase-only noise law.

Next require incompatible hidden tests of the stored channel itself and a quantitative classical bound on their joint performance.
