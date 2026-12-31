# CLOSED · A strict retrospective advantage on a continuous local family

## Record check

[Design](DESIGN.md), [sources](bibliography/), [certificate](checks/filter.py), [receipt](experiments/filter.txt). [1050](../phase-1050-adaptive-partner-access/FINAL-MEMO.md) route 2 reopens with a physical-state lower construction rather than a converse for all stored trees. Filter strength, rank and prior width chosen during analysis. Priority OPEN.

## RCF1051A · CONDITIONAL · Matched task

Keep the [1049](../phase-1049-continuum-partner-rank/FINAL-MEMO.md) continuum experiment with N=100000 slots, fixed attenuation d=4/5 and preset balanced labels. Set arm phases to t and −t, with t uniform on [−h,h], h=2·10^−10 radians. The midpoint is known. Estimate t by squared error with output in [−Nh²/3,Nh²/3]. This local action constraint keeps the transfer uniform. Both sides have all planes and spectators. Compare APA1050B fresh blocks against stored access, with at most k=93600 partner directions on every path, each direction confined to one label bank. No comparison to coherent cross-label queries. Allow number-conserving charge filters and ideal quantum storage. Price rank and slots only.

In the projected experiment the fresh classical Fisher information at zero is at most

    F = N·2/7 + k(3/5−2/7) < 58000

by APA1050B with no label splitting. The strict result below concerns actual mean square loss, not continuity of Fisher information under thermal perturbations.

## RCF1051B · PROVED · A charge filter beats the fresh score

On each plane let B project onto double occupation. Use success Kraus operator I−(1−√c)B and failure √(1−c)B with c=4/5. Their squares sum to identity. Retain the successful planes coherently. Request the individual partner for the first k successes or all successes if fewer. Ignore other cells. This operation is local to each plane before the grant and commutes with memory phase. In the projected reference, flags are independent of t and independent across cells.

At zero phase the two occupied one-particle directions before attenuation are s=(m+g)/√2 and a=(u+j′)/√2 up to rephasing j′, with u=(m−g)/√2. The orthogonal empty direction is (u−j′)/√2. After loss the two occupied directions have independent occupation d. The vacuum carries no score. The one-particle sector is d(1−d) times the occupied projection and unaffected by filtering. Its score variance contribution is d(1−d)·3/4 by the projection derivative in CPR1049B (the memory weights in occupied and empty spaces are 3/4 and 1/4).

The two-particle vector is s wedged with a. Its plane-double component has weight 1/2 with memory filled. The remaining s wedged with j′ component has weight 1/2 with memory probability 1/2. The filter reduces the first weight to c/2. Hence the successful normalized two-particle vector has memory probability (c+1/2)/(1+c). Four times its Bernoulli variance multiplied by d²(1+c)/2 gives its weighted phase information. In total the success probability and unnormalized information are

    p=1−d²(1−c)/2=117/125,
    J=d(1−d)·3/4+d²(c+1/2)/(1+c)=131/225.

Measure the symmetric logarithmic derivative at zero on each granted successful triple with the appropriate arm sign. On the one-charge block this is twice the derivative of the occupied projection and on the two-charge block twice the derivative of the normalized pure projector, zero elsewhere. Differentiating idempotence verifies the score equation. Spectral measurement therefore yields a centered score whose derivative of expectation equals its second moment J/p (multiply the equation by the score and trace). Each eigenvalue has modulus at most one since twice the off-diagonal generator norm is at most one for a projection generator, by subtracting half the identity. Sum the measured scores to obtain A, bounded by N.

For success count X, E X=Np=k and E(X−k)₊=E|X−k|/2≤√(Np(1−p))/2<39. Conditioning on flags and adding independent centered scores gives

    ∂ₜ E_t A at zero = E₀ A² = E min(X,k) J/p > (k−39) J/p.

Failing and overflowing cells contribute zero. The gain comes from reducing the weight of the double-occupation sector without resolving it on success. This explicitly defeats extrapolation of the fresh within-label coefficient to stored selection.

## RCF1051C · PROVED · Continuous bounded decision transfer

For any reported estimate h²A/3 with |A|≤N the reduction from the zero estimate in prior mean square loss is h⁴/9 times

    G = E[6t A/h² − A²].

In the projected family the signed sum of memory occupations has spectral diameter N. Centering it gives norm N/2. Each commutator thus costs at most N in operator norm. For fixed measurement moments the third derivative of E_t A is bounded by N⁴ and the second derivative of E_t A² by N⁴. These bounds apply to adaptive records because their effects are fixed independently of t. Integrating Taylor remainders and using prior symmetry gives

    |G − (2 ∂ₜ E_t A at zero − E₀ A²)| ≤ N⁴ h² (1/5 + 1/6).

For fresh records the central expression is at most F by completing the square against the classical score (zero-probability leaves have zero derivative). For the stored protocol it equals its score variance. CPR1049B transfers G to the thermal experiment with error at most (6N/h+N²)·10^−15 using payoff range at each t. The combined error per strategy is below 4.47. Thus stored G exceeds 58180 and fresh G is below 58000. The actual mean square advantage exceeds 3.2·10^−38 rad². This is a tiny certified separation, not a macroscopic effect.

## RCF1051D · PROVED · Unrestricted squared error with a localized Gaussian prior

Post-design strengthening. Replace the uniform prior by a centered Gaussian of scale h truncated at ±20h. Permit every real estimate, clipping to the support without loss. First sharpen the continuum transfer. In TPS1043A split at angular distance 2π·100 from the carrier instead of 2π·64. On the near band wrong occupation is at most exp(−56π²)<2^−504. On the far band use the exact 32nd derivative moment of the normalized pulse. Expanding sin(πt)^32 into integer harmonics j−16 gives squared weights binom(32,j)²/binom(64,32) by orthogonality and the binomial convolution. No boundary distribution occurs through derivative 32. Plancherel and Markov bound the tail by the weighted mean of ((j−16)/100)^64. The check verifies that the union bound over 2N modes is below 10^−60. The projected vector argument thus gives distance below 10^−30, without a pulse change.

Write the estimate as h²A and the prior gain in units h⁴ as E[2tA/h²−A²]. With density f, integration by parts replaces the first term by twice the average derivative of E_t A minus twice the endpoint difference of f E_t A. Each endpoint density is below 10^−80/h since the normalizing integral exceeds h and exp(200)>10^80. Thus fresh gain is at most F+80·10^−80/h² by |A|≤20/h and the pointwise score inequality. For stored use the same bounded score sum A as before. Its endpoint penalty is at most 4N·10^−80/h. Taylor expansion of the derivative and second moment about zero costs at most 3N⁴h²/2 by symmetry and truncated variance at most h² (conditioning removes only larger squares). The check includes slack for the endpoint penalty. Finally the clipped squared loss has range at most (40h)². Transfer costs at most 1600·10^−30/h² in gain units. The same strict 58180 versus 58000 comparison follows. Unrestricted MSE separation exceeds 180h⁴ = 2.88·10^−37 rad².

This high-rank local result leaves broad priors, mixed-label directions, low-rank cross terms, hardware cost and contextuality unresolved. The strong prior is an input, not a calibration result.
