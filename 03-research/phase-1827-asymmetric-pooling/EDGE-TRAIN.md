# Sharp Fermi edge and long-range record memory

## Record check

[Design](DESIGN.md), routes 239–240, [ID–IE](SHARED-SEA.md), [HZ](MIXED-STORAGE.md), [HH](SWITCHED-COUNTS.md), [screen](bibliography/). Replace the thermal multiplier by the negative-frequency projection. Periods, clipping and filter order selected after analysis. Priority OPEN.

Keep IE's 50000 pairs, mandatory uniform .8 transmission, independent comparison and preparation by global swaps. All slots have unit capture duration. No cross-slot quantum resource beyond the field is allowed. Independent readout effects must respect local total fermion parity, as occurs for even instruments with local parity-invariant apparatus. Each classical history fixes local effects. A shared parity reference allowing odd local effects is excluded.

## AP1827IF · PROVED · Quadratic deletion cost

First use the strictly time-supported comparison packets h of IE (or the variant below). The field record effects before these local swaps are even in each slot because the registers are even states and the swaps preserve parity. Consider deleting all covariance blocks between the first slot and the remaining slots, then iterate. Write this off-diagonal perturbation as X with both directions included. Along the line from the deleted covariance to the true one, the first derivative at zero vanishes for every such effect by reversing the sign of all fields in the first slot.

The second derivative is bounded in magnitude by 2||X||₁². In finite compression diagonalize X and differentiate the quasifree determinant twice as in ID. Repeated directions give zero. Each ordered pair of distinct directions gives the mixed difference of the four occupied/empty expectations with the current compressed complement. Its magnitude is at most two. Sum absolute eigenvalue products and integrate with weight 1−t. Slotwise finite compressions and even projection by sign averaging extend the resulting bound ||X||₁² to local CAR effects. Equivalently take finite measurement trees first and pass to limits of record probabilities. For continuous classical histories the same sign cancellation holds for the integrated event effect in the normal local representation, by bounded strong approximation with sign averaging (or finite-mode instrument approximation). The norm comparison extends to the common bidual by normal extension of the states.

At positive lag s the off-diagonal kernel is i/(2πs), by damping negative frequencies and passing to the limit. On one line expand 1/(kP+y−x) in x about zero for centered slot coordinates |x|,|y|≤1/2 and future index k≥1. Order j is rank one across the entire cut with nuclear norm at most

    (1/6) 2^(−j) (P−1/2)^(−j−1) sqrt(Σ k^(−2j−2)).

The square root is ≤2 by integral comparison. Summing, counting eight lines and both directions gives ||X||₁≤16/[3(P−1)]. Thus total variation against independent slots is at most n times the square of this expression. This estimate uses no spectral gap.

## AP1827IG · CONDITIONAL · Finite risk with unrestricted temporal shapes

Use the band packets below with swap cost s₀. Let D be the IF total bound plus s₀. Suppose a strategy achieves scaled worst risk ≤3.94 on the shared field. In the independent h experiment the prior expectation U of min(n||error||²,L²) is then ≤3.94+L²D. Apply HH's integration by parts to the error projected onto the ball of radius L/√n. Its negative parameter divergence is two inside and nonnegative outside, so its expected value is at least 2(1−U/L²). The projection is Lipschitz, and the sphere has zero joint mass by the smooth prior and dominated likelihood in the independent experiment. Cauchy-Schwarz with HH's unchanged score bound gives

    U ≥ (10125/2546)(1−U/L²)²

when U<L². At P=500000 and L²=2000 this contradicts the upper bound with strict slack, excluding even a sequence tending to 3.94. This spacing is costly and only sufficient. The controlled h receiver sees exactly its swapped modes regardless of all residual correlations, so HZ transfers with cost at most 4n s₀ alone.

## AP1827IH · CONDITIONAL · Short spacing with a common spectral zero

Require every available temporal row on each rail to be orthogonal to polynomials of degrees zero through six on its slot. This is an additional physical restriction on both parties. In the expansion of 1/(kP+y−x) in (x−y)/(kP), each monomial of total degree below 14 vanishes after the two projections. At degree j the sum of rank-one norms before projection is bounded by 2^(−j)Σ binom(j,l)=1 times (kP)^(−j−1). Consequently ID gives full record distance before packet approximation at most

    16n·2/[6(P−1)P^14]

by summing the geometric series and Σ k^(−15)≤2. The projected space contains the local swap modes constructed next, so no omitted field access enters. At P=12 the scaled transfer cost including packet approximation is below .001. Independent risk exceeds 3.97 and controlled risk is below 3.931. The same short-period upper bound holds without filtering. The unrestricted short-period converse is OPEN.

### Common packet and response budget

Let g be normalized sin^32(πt) on [0,1], zero elsewhere. Normalize the seventh derivative of exp(−2048it)g divided by 2048^7 to obtain h. Integration by parts gives the seven vanishing moments. Before normalization its norm is at least one by Jensen on the fourteenth spectral moment (mean 2048). Outside [1024,3072], with z=|ω−2048|≥1024, one has |ω|/2048≤3z/2048. Parseval and ||g^(32)||≤101^32 therefore bound the tail norm by

    (101/1024)^25 (303/2048)^7 ≤ τ=(101/1024)^25 (1125/2048)^7.

Apply IE folding on this band and its swap comparison s₀=32nτ. At zero temperature these positive-band modes are initially empty. Exact packet preparation remains an assumption.

The rotating envelope has absolute Fourier coefficient sum at most sqrt(2^64/binom(64,32))·(2149/2048)^7 <5 by the binomial expansion. Its first two derivatives are bounded by 5·101 and 5·101². Use IC's complex coupling in the appropriate conjugate convention, with H defined by squared modulus. The derivative bounds follow by |(|g|²)'|≤2|g||g'| applied to the new envelope. The [check](checks/edge_train.py) gives command below 32 and slew below 7000 at pole time .01. The tentative 6000 slew test failed the derivative majorant. See [receipt](experiments/edge_train.txt). These are ideal rotating-frame controls and omit source synthesis, carrier generation and validation of the HZ store.
