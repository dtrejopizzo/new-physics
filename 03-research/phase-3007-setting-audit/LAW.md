# The setting record needed by the finite estimator

## Record check
[Design](DESIGN.md), [screen](bibliography/), [failure](../../05-meta-and-planning/42-MATCHED-AUDIT.md), [estimator](../phase-3005-observable-gain/LAW.md), [certificate](../phase-3006-issuance-power/LAW.md). Reopen 3006-7 for one specified failure: the archived y bit after signing. Conditional averaging and rate 160 are post-design choices. The reference input must precede any corruption.

## SA3007A · CONDITIONAL · Trust boundary
Use IP3006 with effective gain at least .655 and η≥.95 for the risk comparison. Keep x, signed H (including the modeled independent flips), pilot actions, counts, dither ε and sample order reliable. Permit arbitrary changes to archived y, even depending on all physical outcomes, frozen before private auditing. Provide either a trusted synchronous tap of the realized analyzer setting or an independently readable exact reference log of those bits. No additional electrons. Neither reference is inferred from the suspect log. Charge the extra classical access. The oracle comparator retains its original compressed data, not the tap or reference. Both designs below require information beyond that comparator.

## SA3007B · PROVED · One integer at acquisition
For each post-pilot nonzero outcome add

    W_i = I{x=0} (−1)^y ε (25H−17)/2

to a signed integer accumulator using the tap. Each increment is 0, ±4 or ±21. There are at most 50000−340 such outcomes, so every partial sum fits in 21 signed bits. This is only the extra memory carrying y information. The remaining record supplies W_i² without y. For the first phase OG3005B uses sine samples Z_i=4W_i/(25·.675·s), s=√(1−.897²). Compute the sine from their sum and replace the cosine by

    1 − ((sum Z_i)² − sum Z_i²)/(2n(n−1)).

Use the same shortage fallback. This is the average of the unprojected half-product estimate over uniform partitions of the observed n samples into the prescribed sizes. Each ordered distinct pair has probability n₁n₂/(n(n−1)) of landing in the indicated halves. The remaining phase needs no y at all. Conditional on the pilot and counts the observations are exchangeable. Jensen before projection therefore preserves the OG3005 unprojected risk bounds, and disk projection cannot increase loss. The .931 ratio bound survives with just the one additional accumulator, without consulting archived y. Neither the score nor the issuance rule changes. Equality of the trusted and archived sums certifies equivalence for this estimator, not integrity of every bit. This is not likelihood sufficiency.

## SA3007C · PROVED · Retrospective partial audit
Alternatively use the original two fixed halves and projected estimator. Denote the true first output by U and the archived version by V. For each relevant index x=0 in half h of size n_h draw an independent check with probability

    p_i = 160 · 4 |H_i−.68| / (.675 · .44 · n_h).

Here n_h≥4200 on usable streams and p_i<1. On shortage use the common origin without checks. If any mismatch is detected, read every relevant reference entry and compute U and Q, the product of 1−p_i over the actual mismatches. Otherwise return V. On detection return the disk projection of

    U + Q(U−V)/(1−Q).

Conditional on both complete records the miss probability is exactly Q. For Q<1 the mean before this last projection equals U and added mean squared error is Q‖U−V‖²/(1−Q). For Q=1 the outputs coincide. This correction is essential to the variance argument. Using U alone upon detection need not be unbiased around U.

## SA3007D · PROVED · Uniform perturbation bound
For half means a,b the first preprojection point in its pilot frame is

    (1−ab/2, τa+(1−τ)b),   τ=n₁/n.

Changing a affects the disk output with Lipschitz constant at most one, and likewise b. For fixed b the unprojected derivative norm is √(b²/4+τ²). The squared norm of the point is bounded below by the squared distance of its affine line from zero, namely (τ+(1−τ)b²/2)²/(τ²+b²/4). For τ=1/2 this suffices directly. For an odd split with τ>1/2 the inequality τ+(1−τ)b²/2 ≥ τ²+b²/4 need not hold at arbitrary b. However |τ−1/2|≤1/16800 and |b|≤2·1.68/(.675·.44)<12. Thus τ(1−τ)−(τ−1/2)b²/2>0 in either ordering. Radial projection outside the disk divides derivative norms by at least the radius, and inside the derivative is unchanged. Integration along the line proves the claim.

A flipped bit changes its half mean by at most p_i/160. With x the sum of mismatch probabilities, the triangle inequality gives ‖U−V‖≤x/160 and Q≤exp(−x). Since exp(x)−1≥x² for x≥0 (differentiate and use 1+x+x²/2>2x), the added risk is at most 1/160². Projection can only improve it. The phase B estimate is unchanged. This holds for every fixed corruption pattern, including outcome-dependent patterns.

## SA3007E · NUMERICAL · Audit budget and risk
[Exact checks](checks/control.py), [output](experiments/control.txt). OG3005's oracle lower bound is at least 1/(1+12500·.5(1−g²)/(2(1−.5g²))) with g=12/13. Adding the audit variance leaves a risk ratio below .963. For clean archives the expected number of queries is below 1210: each usable half contributes 160·2(1−.68 k m)/(.675·.44) by fair x and |H−.68|=1−.68H. Use m≥1−.01239 and k≥.655. This is an expectation over the signal and audit, not a deterministic cap. A corrupted archive can trigger a census of every post-pilot x=0 nonzero entry, at most 49660, with previously read entries reused. The independent log must remain available in full. The finite enumeration checks only the partition identity on small examples. B and D give the general proofs.

## SA3007F · NO-GO · Common cause
If the trusted record is also produced downstream of the same fair replacement of y, neither design detects that replacement. The resulting stream can be generated using the compressed experiment and independent coins, as in the setting-log failure. No comparison of duplicate downstream records can guarantee the strict gap. This is distinct from independent sign flips of H.

## SA3007G · OPEN · Physical boundary
Can a physically independent monitor of the actual analyzer, rather than a copy of the command, support this contract with bounded errors and cost? Differential readout and other source drift remain open. The issuance rule tests the gain regime only, not the reference hardware.
