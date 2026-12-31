# The fixed-port floor fails under two separate control extensions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SB2101B–G](../phase-2101-state-budget/LAW.md), [CACT1](../phase-085-capture-action/FINAL-MEMO.md). Reopen 2101-4 with programmable loading or paid probes. The radial prior, allocation and error tolerance were chosen during analysis. Priority open.

## RL2102A · NO-GO · Scope of the earlier advantage
Keep the entire incident mixed ball, splitter η=1/2, loader L=.99, known common terminal capture power e, first bath vacuum, sign visibility g in [1/2,1] and correlated bath box of SB2101C. Loss remains RMS trace norm without a half. The original-port receiver can attain the following upper bounds at N=100000 under either separate extension:

| e | programmable loader | fixed loader with coherent pilots | alternate upper bound in 2101 |
|---|---:|---:|---:|
| .4 | .028620 | .121633 | .208392 |
| .9 | .017722 | .077107 | .120852 |

Both extensions falsify a .25 floor for the enlarged comparator. Comparing upper bounds cannot establish an ordering of optimized receivers. The original indistinguishability test survives only with its stated restrictions. In particular these figures do not establish the Pillar IV advantage.

## RL2102B · PROVED · Rotation cost in the stated loader
Let K be the two-row loading kernel of SB2101B, realized with zero register Hamiltonian, column drive b(t), terminal propagator W(t) and K(t)=W(t)b(t). For any constant unitary U on the two register coordinates use b_U(t)=U b(t). The propagator U W(t) U* has the same terminal identity and obeys the transformed equation by direct differentiation. Hence K_U=UK, with the same duration, integrated action, pointwise Euclidean drive norm, and Euclidean derivative norm. No sequential mixer pulse is needed. The Gram margin is unchanged. A bank with independently programmable complex drive components and bounds on these norms can therefore choose any first row in the incident plane at this resource price. A fixed lithographic orientation or separate tighter per-wire bounds need not allow this. Use independent shots and set controls between resets. No claim about reset speed is assumed.

## RL2102C · PROVED · One original count suffices
Write the incident state as (I+s·σ)/2 with |s|≤1 in the two specified packet modes. Trace norm between states equals Euclidean distance of their Bloch vectors by diagonalizing the traceless difference. Choose the first row to project on the positive eigenvector along unit axis n. The first port bypasses the collision. Its bath input is vacuum, so the retained first occupation has detection probability
    P(click | n)=t(1+n·s)/2,    t=eηL.
All downstream operations on the other ports disappear under partial trace, including their sign and the uncertain bath coherence. The density interaction commutes with the first occupation even when the two source modes are coherent. This equation is independent of the incoming Bloch vector except for the chosen projection.
Take N_i=33334,33334,33332 along three orthogonal axes, half of each along each sign. Use the difference of positive and negative click frequencies divided by t for coordinate i. The estimator is unbiased with variance (2/t−1−s_i²)/N_i from the two Bernoulli variances. Euclidean projection onto the unit ball cannot increase error. Thus worst squared risk is bounded by
    (2/t−1) Σ_i 1/N_i.
The full input density is recovered, including imaginary coherence. The detector has the original output filters throughout. This construction uses the calibrated transmission t already granted to both receivers in 2101.

## RL2102D · PROVED · Lower check and asymptotic optimum
Restrict only here to one such binary first-port read per copy, allowing arbitrary adaptive axes. At s the conditional Fisher trace is t/[(1+n·s)(2−t(1+n·s))] by direct differentiation. On the ball |s|≤R<1 it is bounded by J=t/[(1−R)(2−t(1−R))] since t≤.495 and the denominator is increasing over the interval. Use prior density proportional to (1−|s|²/R²)² inside the ball, zero outside. Its score has expected squared length 42/R² by the radial integral ratio
    (16/R²) ∫₀¹ u⁴ du / ∫₀¹ u²(1−u²)² du.
For the joint score of parameter and full transcript, each successive observation score has zero conditional mean, so cross terms with the prior and past scores vanish. Random setting seeds add no score. Thus expected squared joint score is at most NJ+42/R². Integrating each coordinate derivative of the joint density against the corresponding estimation error gives one, since the estimate is fixed for a given transcript and the density vanishes at the boundary. Summing and applying Cauchy gives worst squared risk at least 9/(NJ+42/R²). The argument also covers arbitrary randomized policies by first conditioning on external seeds.
At R=.2 the lower RMS bounds are .024922 and .016051 respectively, rounded down. Taking R=N^(−1/4) and balanced counts proves that N times minimax squared risk tends to 9(2/t−1) for fixed t in this one-counter experiment. These lower bounds do not apply to the original triple or to a hybrid record.

## RL2102E · PROVED · Independent pilot control without reorientation
Alternatively freeze the loader and use the original retained shape h. Give n=30000 known input copies with real coherence 1/2 and equal populations, m=30000 unknown copies for each quadrature, and j=10000 unknown copies for first occupation. All 100000 pass the same path. The extra resource is preparation of known coherent copies with stable phase. No observation of the bath is required.
The original port retains the second source packet precisely on the vacant spectator sector of probability 1/2. Thus a balanced difference on ports 1 and 2 has mean t g c_i for the selected real component of coherence, and t g/2 for the real pilot. The bath first port is vacuum. The moment bound E difference²≤.75e follows exactly as in SB2101F with vacancy replacing occupation, since both probabilities are 1/2. Divide unknown means by t to get a vector Z estimating g c. Divide the pilot mean by t/2 and clip to [1/2,1] to get G. Let the coherence estimate be Z/G. The population estimate is one minus first click frequency divided by t. Using independence and zero mean of Z−gc, the cross term in E|Z−Gc|² vanishes even after clipping G. Since G≥1/2 and |c|≤1/2,
    E|Z/G−c|² ≤ 4(.75e/t²)(2/m+1/n).
Add population MSE ≤1/(4jt²), multiply the sum by four for trace norm squared and project onto the density ball. This proves the pilot column of A without assuming g known. Independent gain drift between pilot and signal would invalidate the bound.

## RL2102F · CONDITIONAL · Tolerance to axis error
Suppose each implemented signed Bloch axis is within Euclidean distance δ of its target, with t unchanged. For independent trials with fixed possibly unequal axis errors the coordinate bias is at most δ by the triangle inequality on the two signs. Each variance is bounded by 1/(t² N_i) using the Bernoulli ceiling 1/4. Thus squared risk is at most 3δ²+Σ_i 1/(t² N_i). At δ=.01 this gives RMS below .050948 and .027450. This is a control tolerance, not a measured error. It does not assume independent gain pilots.

## RL2102G · PROVED · Stronger decision-theoretic boundary
If unrestricted instruments on the loaded register itself are granted, no fixed downstream receiver supplied with parameter-independent ancillary states and controls can beat the best such instrument for any loss when those states and channels are known and available to the emulator. For a channel Λ and record POVM M, take effects Λ*(M(B)). Positivity, normalization and countable additivity follow from complete positivity, trace preservation and finite-dimensional duality on the register. They give identical outcome probabilities for every input. The same pullback applies to a whole adaptive experiment on several registers when the joint channel is fixed. This observation does not license a parameter-dependent emulator under unknown nuisance, or free implementation of arbitrary effects. C already bypasses the specific unknown nuisance without such a grant. A defensible operational advantage needs a physically justified access constraint, an upstream interaction carrying independent information, or a priced control difference.

## RL2102H · NUMERICAL · Replay
[Control](checks/control.py), [output](experiments/control.txt). Rational squared bounds and integer outward roots in millionths. The first two lines give capture power, lower one-counter RMS, upper one-counter RMS and pilot upper RMS. The last two are axis-error upper bounds. Independent priority and hardware audit open.
