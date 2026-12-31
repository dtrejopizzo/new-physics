# CLOSED · Leakage under detuning and a common mixture obstruction

## Record check

[609-1](../phase-609-interaction-counter-depth/FINAL-MEMO.md) reopens with detuned interactions. [091](../phase-091-paired-mixture-witness/FINAL-MEMO.md) excludes a convex Gaussian explanation for a different source. [Search limits](bibliography/README.md). Sequential effects, heterogeneous phases and the 0.1 radian example were added after design. [Exact check](checks/leak.py) with [receipt](experiments/leak.txt) tests the transform and rational constants.

## DIL1 · PROVED · Low counter Fisher bound

Adopt ICD1 at r=0 so q=1/4. In the single branch the m spectator bits x are independent fair coins, independent also of the remaining exterior. Replace the signed relative pair phase by θ+arg z(x), where |z|=1. For density gates z=exp(i Σ α_j x_j) with signed differential interaction angles. Use ordinary local Fisher information per attempt for θ with fixed known channel. Write W_k for the sum of squared Walsh coefficients of z at degrees ≤k−1 in uniform probability normalization.

For k≥1 the maximal information satisfies

    F_k ≤ q min(1,2W_k).

Allow passive rotations including the full continuum, occupation records, independent ancillary modes in a fixed exterior state and adaptive passive rotations between up to k projective counts, with no reuse of the preparation across attempts. Here independent means product with the input and even. Grant the successful single branch label, since all other branches carry zero information. For each record y take its effect restricted to the one-particle pair, conditioned on mask x and contracted over the remaining exterior. Denote its positive two by two matrix by E_y(x). The off-diagonal b_y(x) has degree ≤k−1. Indeed a fixed history in the passive interaction picture uses projections on at most k one-particle vectors. Its effect lies in the gauge-invariant CAR of their span, so normal ordering needs at most k creations and k annihilations regardless of repeated factors. The pair transfer consumes one of each. Diagonal contraction on the mask leaves at most k−1 distinct occupied indices. This argument also covers no-click histories. Classical random seeds can be revealed.

Write w_y=average tr(E_y)/2 and c_y=average z b_y, choosing the off-diagonal orientation to give probability w_y+Re(exp(iθ)c_y). Positivity gives |c_y|≤w_y. For w_y>0 the Fisher term is at most 2|c_y|²/w_y since sin² t ≤ 2(1+v cos t) for 0≤v≤1. Zero probabilities give zero pointwise score contribution. Replace z in c_y by its low-degree projection u. By Cauchy–Schwarz with |b_y|≤tr(E_y)/2,

    |c_y|² ≤ w_y average(|u|² tr(E_y)/2).

Summing gives 2W_k, since the effects sum to identity. This proves the projected bound. The ceiling one within the branch follows from the pure phase bound with x revealed. This proof applies to arbitrary unit-modulus mask functions, without assuming a particular distribution of gate vectors.

## DIL2 · PROVED · Matching powers and loss of exact blindness

For the density gates put t_j=cos²(α_j/2). Expanding each binary factor into its average and sign part shows W_k is the probability of at most k−1 successes for independent Bernoulli variables of probabilities 1−t_j. Equivalently for k≤m at least l=m−k+1 failures are needed. Let P be the product of the l largest t_j. A union bound gives W_k≤binom(m,l)P.

Measure the k−1 bits outside this selected l-set and one balanced pair port. Conditional on the observed bits the remaining phase phasor has modulus √P by independence. On successful injection the no-click event at that port can only come from the single branch, because the double gives a certain click. Its probability conditional on the observed background bits, including the success factor, is q(1+√P cos t)/2 with t the shifted phase. Bit weights in this joint event are the original uniform weights. At a fixed nominal θ choose between two port axes separated by π/2 so that the average sin² t is at least 1/2. The no-click terms alone then give at least qP/8 since their conditional probabilities are ≤q and derivatives have magnitude q√P |sin t|/2. At a zero probability the corresponding sine is zero. Hence

    qP/8 ≤ F_k ≤ 2q binom(m,l) P.

Here the supremum allows unrestricted gates on the train. The lower construction can be approximated on growing windows by the DTR3 polar argument: nonzero event probabilities and derivatives converge in norm and zero terms can be dropped. For common detuning α=π+δ the order is |δ|^(2l) at fixed m,k by the elementary sine limit. Exact blind thresholds therefore count exactly tuned factors, not merely the number of interacting neighbors. This does not establish a uniform near-saturation gap at k=m+1.

## DIL3 · PROVED · Finite-window separation

With two mask bits and |α_j−π|≤1/10 modulo 2π, each t_j≤1/400. Thus W₂≤1/200 and F₂≤1/400 by DIL1, even with full access in the stated two-count model. For four counters keep the nominal parity score of ICD4. The ideal derivative is q times the mean cosine of the residual phase, at least q(1−1/50) by |residual|≤1/5. The second moment remains q. The [608](../phase-608-dispersive-train/FINAL-MEMO.md) dispersive train with h=1/4 and the ICD4 smooth gate construction with g=512, ε=1/1024 therefore give

    F₄ ≥ q²(1−1/50−24ε)²/(q+8ε) > 0.22.

The ratio exceeds 88 when F₂ is positive. The check uses the same ceiling. Both bounds concern local derivatives at fixed nuisance parameters. If gate angles are unknown the phase shift of the averaged signal may confound θ. No shot-budget or device claim follows.

## DIL4 · NO-GO · This source cannot exclude convex Gaussian mixtures

For any diagonal background occupation law of the train, condition before injection on the entire occupation configuration. A successful creation adds the normalized projection of the input orbital onto vacant sites, weighted by its squared norm. For an input on the designated pair this is a Slater state: either one orbital on an empty pair or the filled pair. Fixed exterior occupations turn the diagonal interaction into a one-particle phase shift on that orbital or a global phase. Subsequent passive transport preserves the Slater property. This argument extends to a filled independent sea via the corresponding orthogonal occupation projection on the continuum. Averaging with success weights gives a barycenter of gauge-invariant quasifree states, with the same ensemble for every readout setting at that input phase. Every finite mode restriction belongs to the closed convex Gaussian hull. The failure symbol is classical. The argument also allows correlated initial flags such as the 607 chain.

Consequently no witness separating this output from all convex Gaussian mixtures can succeed, even with multiple readout settings. This does not prove Bell locality for arbitrary partitions or independence of the measured counts. The hierarchy concerns restricted access to phase. It cannot by itself certify a resource outside that hull.

## OPEN

Replace diagonal spectators by coherent occupied superpositions before the interaction. Test whether a witness excluding the convex Gaussian hull and a costed phase advantage coexist on the same continuous family.
