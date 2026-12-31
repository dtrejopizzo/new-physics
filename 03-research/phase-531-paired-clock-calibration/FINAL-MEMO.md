# CLOSED · Random-order paired calibration under large clock offsets

## Record check

[530-1](../phase-530-masked-arrival/FINAL-MEMO.md) reopens to remove the known-curve assumption. [Search](bibliography/). Priority OPEN. Pair schedule, budgets, drift class and confidence thresholds chosen after design. This is an analytic coverage guarantee, not experimental data.

## PCC1 · PROVED · Real contrast from an unknown complex response

Keep MAR1–3, including the passive sorter, finite timer and eight-bit index with independent seven-bit rounding seed. Consider 14000 pairs of attempted shots. In each pair send one known relative phase 0 and one unknown fixed phase θ, in fresh fair random order. This requires a source capable of bypassing the unknown phase while retaining the rest of the preparation. Allow an arbitrary common phase origin γ per pair, so the actual phases are γ and γ+θ. Each preparation independently draws its hidden sector. Both shots have fresh references and flagged losses as in MAR. Count every failure. Shots are isolated with fresh electronics, with no claim about wall time.

Conditional on past pairs the two slots may have an arbitrary joint nuisance law fixed before the order coin. Replace s in MAR by t−u+ε+λ with |λ|≤10⁸ per slot and rms(λ₂−λ₁)≤11. Each reference u has rms ≤1 and each residual error ε has rms ≤1/2. Write η=λ+ε−u. Then rms(η₂−η₁)≤14. All rms bounds are conditional on the past. The nuisance variables may be correlated within a pair but are independent of its order and fresh signal randomness. Assume independent signal preparations conditional on nuisances, independent seeds and independent survival across rails and shots. The apparatus can adapt between pairs. No estimate of γ, clock origin or jitter distribution enters the decoder.

For each k in {1,2,4,8,16,32,64}, take Z_k=exp(ikφ) for the decoded grid angle on survival, zero on flagged loss. Use the same shots for all seven harmonics. Temporarily remove the window. The conditional mean at input phase α given the slot nuisance is

    a_k exp(ik(α+δη)),   a_k=(16/25)(1−k/d) sinc(k/d) Σ_b m_b exp(−ikβ_b).

Indeed the folded density of MAR2 has Fourier degree d−1, and the rounding-grid sum of MAR4 remains exact since d−1+k<128d. Here m_b denotes the probability of sorter displacement b. Thus |a_k|≥A=(16/25)(3/4)(1−(π/4)²/6)(1−2ρ), with ρ=π²/(12·64) as in MAR2.

Form X_k=Z_k(data) conjugate(Z_k(pilot)). Averaging the two orders converts the relative phase error into a cosine, since both orders have the same nuisance law. Common γ cancels. The ideal conditional mean given the past is exp(ikθ) times the real number

    |a_k|² E cos(kδ(η₂−η₁)) ≥ A²(1−(64δ·14)²/2) > 0.1086.

The MAR3 second-moment argument now leaves 9·10⁸ units of half-window after the bounded offset. Thus each slot misses with probability at most b=((π/w+πd/δ+3/2)/(9·10⁸))². Restoring the finite window changes the pair mean by at most 4b by a union bound and modulus one. No conditioning on detected pairs occurs.

## PCC2 · PROVED · Simultaneous coverage and phase unwrapping

For each real or imaginary coordinate, subtract its conditional mean given the past. The centered increment has conditional range of length at most two. Its conditional log moment generating function has value and derivative zero at the origin and second derivative at most one, since this derivative is a tilted variance on the same interval (bound the second moment about the midpoint). Integration and iteration therefore bound the moment generating function of the sum by exp(nz²/2) at argument z. Applying Markov at ±t yields two-sided mean error probability ≤2 exp(−nt²/2). Union over fourteen coordinates with t=1/25 and n=14000 gives failure ≤28 exp(−nt²/2)<0.0004. No independence between harmonics is used.

On this event the empirical mean at each k lies within 1.5t+4b<0.0603 of a point on the true ray with modulus above 0.1086. This is less than 0.1086 sin(0.6) using the cubic lower bound. The tangent from the origin to the error disk therefore bounds the argument error by 0.6 radians. Start with the argument at k=1. At each doubling take the root phase of the next empirical direction nearest the preceding estimate on the circle. The correct root lies within (2·0.6+0.6)/k of that estimate, less than half the 2π/k spacing. Induction gives final circular error below 0.6/64=3/320 radians, strictly inside π/256. Define any fixed output for zero empirical means or ties outside the good event.

The [standard-library check](checks/pairs.py) uses 3<π<22/7 and a positive order-24 exponential partial sum to upper bound failure. The [receipt](experiments/pairs.txt) charges 28000 attempts including 14000 pilots. This repeated-trial precision cannot be compared directly with the one-shot MAR3 score. Under identical independent hidden-sector sampling, bare time or energy per fresh copy remains uninformative even given the schedule and pilot labels.

## PCC3 · NO-GO · An unpriced data-only phase

Allow a further unknown constant source shift χ only when the unknown arm is used. Worlds (θ,χ) and (θ+a,χ−a) have identical actual input states in both slots on every history. Induction gives identical laws for every adaptive receiver and sample size. For a separation exceeding twice the tolerance, at least one of the two success probabilities is at most one half by disjointness. With completely free χ the full-circle minimax score is exactly 1/d by averaging θ with χ=−θ and using a uniform guess. This obstruction concerns an unknown differential source phase, not arbitrary timing errors in isolation.

## OPEN · Experimental dependency

The certificate prices pilot shots and tolerates specified clock drift. It assumes a trusted differential phase reference, accurate sorter paths, nonoverlapping long records and exogenous slot noise. It does not certify these assumptions from single-device data. Next determine which differential preparation errors can be bounded by a reciprocal control or an independently calibrated standard without assuming the phase being measured.
