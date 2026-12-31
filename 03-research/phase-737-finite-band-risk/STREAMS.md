# Full nonlinear risk from potential count streams

## Record check

[Strip law](STRIP.md) gives a prior independent of the receiver. [Potential streams](HORIZON.md) previously compared optimal policies at a tiny spread. Here both pulses depend on both latent variables and no independence of posterior coordinates is used. [Search](bibliography/README.md), [certificate](checks/streams.py), [receipt](experiments/streams.txt). The exploratory two-count polynomial fits through degree 12 produced floating point matrix warnings and no reliable exclusion. Frequency, rows, caps and clipping ranges are post-exploration. Priority OPEN.

## FBR42 · PROVED · A nonlinear and adaptive exclusion

Under FBR40, every 100000-trial policy at detuning 8.75 using only rows 0 and 2, with at most 51000 trials each on every path, has integrated squared error above .01779. This exceeds the [switching upper bound](FOUR.md). The prior supplies a lower bound on worst-case risk. This does not price the two unused pulses, arbitrary allocations or the full band.

First project onto the disk. Replace the prior by FBR41 at cost below 1e-8 on this original horizon. Only then augment the record. Generate two conditionally independent streams of 51000 Bernoulli trials each. Revealing their two counts suffices to simulate every allowed policy by independent uniform permutations and a private seed. Thus even optimizing an unrestricted estimate on the two counts gives a lower bound. There is no assumption that the actual adaptive terminal counts have a product binomial distribution.

### Positive quadrature certificate

For clarity let P_j be the Legendre polynomials with P₀=1, P₁=x and jP_j=(2j−1)xP_{j−1}−(j−1)P_{j−2}. The code brackets all 161 roots by exact opposite signs, using j! H^j P_j(X/H) with H=10²². Decimal Newton steps only propose centers.

Here are details for the weight enclosure. Summing the recurrence after multiplication by u^{j−1} gives (1−2xu+u²)G_u=(x−u)G for the generating series, hence G=(1−2xu+u²)^{-1/2}. Differentiating this expression gives ((1−x²)G_x)_x=−(u²G_u)_u and (1−u²)G_x=u(2uG_u+G). The first identity gives orthogonality by integrating the cross-subtracted eigenvalue equations, with zero boundary flux. Symmetry of multiplication by x in the recurrence then gives squared norms 1/(2j+1) for uniform probability by induction from 1. The energy P_j²+(1−x²)(P'_j)²/[j(j+1)] has derivative 2x(P'_j)²/[j(j+1)] for j positive. Its endpoint values are one by G at ±1, so |P_j|≤1. The second series identity bounds |P'_j| by j² by summing the preceding odd coefficients.

In the square evaluation matrix of the first 161 orthonormal polynomials at the roots, scale each row by the square root of its Gaussian weight. Exactness makes columns orthonormal, hence rows too. Each conditional weight is therefore the reciprocal of Σ(2j+1)P_j² over j=0,…,160. The integer calculation enlarges each absolute center value by at least 1e-14, covering the root displacement. It rounds the resulting lower mass including sign probability down in units 1e-14.

### Positive likelihood certificate

For each node the target translated by (1,1) is rounded down in units 1e-10. The Euclidean perturbation including root displacement is below 2e-10. Against disk decisions this changes squared loss by less than 1e-9. Use the rounded targets and relax the final decision to the plane.

FBR7 nominal rows give absolute probability error at most 3 times 4e-7. The radius .00000121 includes root displacement and evaluation rounding. For each retained count the binomial mass is log concave in probability, so take the smaller endpoint mass. All other counts may be discarded by nonnegativity. At 48 significant decimal digits the first mass uses an exact integer binomial coefficient and integer powers. Even charging 1e-45 relative per operation and propagating base errors through 51000 factors, then through 351 recurrence steps, gives relative error below 1e-38 (all products and ratios positive, decimal exponents well inside range). Subtracting one unit after flooring in units 1e-12 covers this. Zero is always admissible.

At each count pair pack total weight p, weighted coordinates x,y and weighted squared norm q in base 2²²⁴. No field carries since 322·10³⁸·8·10²⁰ is smaller than that base. Minimizing the retained quadratic gives q−(x²+y²)/p, rounded downward, in units 1e-58. Summation certifies at least .017794 before the two error allowances. Neither omitted tail masses nor discarded fractional weights are renormalized.

### Consequence for exceptional histories

A disk-valued policy at this frequency can be coupled to a capped one until its first forbidden action, then completed with legal draws. Consequently a policy with integrated risk at most .017022 must exit the caps or use another pulse with prior probability greater than (.01779−.017022)/4=.000192 by bounded loss. This weak necessary condition leaves ordinary imbalanced schedules open.
