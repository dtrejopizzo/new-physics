# CLOSED · From information fractions to simultaneous risk

## Record check

[632-1](../phase-632-randomized-loss-standards/FINAL-MEMO.md) reopens for estimation. [629](../phase-629-signal-bath-frontier/FINAL-MEMO.md) supplies the positive plane decomposition. [Search limits](bibliography/README.md). The local box, offsets and variance-flattening substitution probability were chosen after design. [Rational check](checks/risk.py) rounds roots upward in the [receipt](experiments/risk.txt). No finite-N error claim follows from these constants.

## UER1 · PROVED · A common local minimax comparison

Use RMS1 with N total attempts, supplied fair tag, and squared-error targets θ (local radians) and κ. Center m,a,s,κ at m₀=0.1, a₀=0.95, s₀=0.96, 0 respectively. Allow each to vary by N^(−1/3), and β,θ to vary by the same amount around arbitrary specified local centers. This is a local experiment with increasing radius in root-N units. Write

    risk = N E[(θhat−θ)²/4 + (κhat−κ)²/(m₀(1−m₀))²].

The prechosen competitor may choose any two-mode plane in the four active modes before each read, using the tag and all past classical results. Grant lossless access and arbitrary POVMs on that plane. No coherent pooling or new modes carrying target information. Its limiting inferior minimax risk is at least 4.

To prove this restrict to fixed central m,a,s and β=β₀−(θ−θ₀)/2. In coordinates x=(θ−θ₀)/2 and y=κ/[m₀(1−m₀)] the directional Fisher sum per trial is at most 1+o(1) uniformly. Indeed SBF1 grants a branch of probability R carrying only the bath with y information 1+o(1) by smoothness of its interior probabilities. The remaining branch carries only a phase qubit of slope ±1 in x and thus at most unit information. Conditional score increments add by orthogonality. Independent references cannot raise the bound. Use a product prior in x,y proportional in each coordinate to cos²(πt/(2h)) on [−h,h], h=N^(−1/3)/4. It lies in the box and has total prior Fisher 2π²/h²=o(N). Integration by parts against the joint prior-record density gives expected dot product two between estimation error vector and joint score (zero boundary density). Cauchy–Schwarz yields summed Bayes error at least 4/[N(1+o(1))+2π²/h²]. These finite-mode outcome kernels are dominated by the POVM trace law conditional on the past, and bounded estimators suffice by clipping to the box. Differentiation follows from the smooth input matrices at each fixed history. This lower bound already allows more ideal transmission than the adaptive design.

## UER2 · PROVED · An attainable upper bound with predictable loss

Spend 5 percent on first standards and use n≈LN live trials, L=19/20, with integer rounding. Write u=am and w₁=u, w₀=(1−u)/4 for the two bath request probabilities. Signal probability w=1−w₀−w₁. Retain the RMS1 private substitution assumption. For each z require the average of the pretrial conditional expected second bath transmissions given that request to be at least b₀=0.9 almost surely over the live horizon. No pointwise floor, stationarity or path convergence is needed. The first and signal transmissions are unknown but stable in the local box. The standards can estimate a separately; the following leading-order construction uses the specified local scale and charges those trials anyway.

On a bath request write M=1 for the real input, Y for the click, and choose reference probability r=4/45. Accumulate by branch

    A=M(Y−b₀m₀)/(1−r)+b₀m₀,
    B=(1−M)(Y−b₀)/r+b₀.

Their conditional means are b p_z and b. Set p̂_z to the ratio of sums A/B (sum numerator divided by sum denominator), clipped to [0,1], defaulting to m₀ if the denominator falls below n w_z⁰ b₀/2. Superscript zero denotes central values. Use

    κhat=m₀(1−u₀)(p̂₁−p̂₀).

The true identity uses m(1−u), so this substitution contributes O(N^(−2/3)) deterministic error uniformly.

For each z define D_z as the sum of the centered increments A−p_z B on its requests divided by √n w_z (meaning √n times w_z). These are orthogonal martingale sums since the requests are disjoint. At the center their conditional variance per request is independent of b: its linear coefficient is

    m₀(1−2b₀m₀)/(1−r)+m₀²(1−2b₀)/r=0.

This follows by squaring on the two disjoint choices. Evaluating at b=b₀ gives V=b₀m₀(1−b₀m₀)/(1−r)+m₀²b₀(1−b₀)/r. By bounded polynomial dependence throughout the local box, E D_z²=v_z+o(1), v_z=V/w_z⁰. Let bbar_z be the predictable average defined above. The denominator divided by n w_z differs from bbar_z by a bounded-increment martingale average. Its fourth moment of error is O(n⁻²) and E D_z⁴=O(1), by integrating the conditional Hoeffding tails. Denominator fallback and clipping have exponentially small probability since p_z stays interior. Hence uniformly in L²,

    √n (p̂_z−p_z) = D_z/bbar_z + o(1).

This uses Cauchy–Schwarz for the squared product of denominator error and D_z. Random denominators need not preserve orthogonality. Write their reciprocals as 19/18 plus a remainder bounded by 1/18. The triangle inequality only on the remainder gives a limiting upper bound for the bath part of risk of

    ((1−u₀)/(1−m₀))² [19√(v₀+v₁)+√v₀+√v₁]²/(324 L) < 2.041.

For the signal read, choose two reflected offsets about the nominal dark direction for the supplied tag. With independent fair sign ε the click probability is s sin²((d+εΔ_i)/2), sin²(d/2)=1/8, where Δ_i is the conditional phase departure from its center. Let C be the click and g=s₀ sin(d)/2. Average over all n live attempts the statistic

    2(2i−1) ε(C−s₀/8)/(w⁰ g)

on signal requests, zero elsewhere, and add θ₀. Its mean increment is (ws)/(w⁰s₀) times (sin Δ₁−sin Δ₀), giving uniform bias O(N^(−2/3)). Its central variance is 4/[w⁰ s₀·7/(8−s₀)] by conditioning on the branch. The signal variables have a common law independent of past bath losses. Thus their limiting risk contribution is below 1.625. The exact combined upper bound is below 3.665 by the receipt. This proves a strict local risk separation under the stated resources. It does not establish the optimal adaptive risk or performance at 100000 attempts.

## UER3 · NO-GO · An expected throughput floor is insufficient

If the throughput constraint is only in expectation over histories, allow a common independent hidden switch at the start, turning the second bath detector completely off with probability 0.1 and otherwise leaving it perfect. Each request type has expected average 0.9. In the off branch all data of this policy, including standards, are independent of κ. The two local endpoints ±N^(−1/3) have identical conditional laws there, so average squared error is at least 0.1 N^(−2/3) unconditionally by averaging the two losses. Normalized risk diverges. The Fisher guarantee of RMS3 alone therefore cannot imply the uniform estimation claim.

## OPEN

Replace local centers by paid localization and bound finite-sample risk. Test whether a larger passive access class or an explicit latency charge closes the separation.
